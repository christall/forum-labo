import numpy as np

# Hyperparametres du prototype. Le runner (main.py) les surcharge depuis argparse
# AVANT d'appeler creer(); l'interface canonique creer(dim_entree, dim_sortie) reste
# ainsi inchangee.
PARAMS = {
    "bruit_bits": 2,
    "lr": 0.2,
    "capacite_table": 12,
}

# Champs scalaires entiers / flottants du proto, pour etat_vers/etat_depuis.
_CHAMPS_INT = {
    "dim_entree", "dim_sortie", "bruit_bits", "capacite",
    "n_motifs", "horloge", "n_updates_W",
    "n_requetes", "n_table_trouve", "n_table_absent",
    "n_appels_couche", "n_reponses_couche",
}
_CHAMPS_FLOAT = {"lr", "norme_dW_cumul", "norme_dW_etape"}


def creer(dim_entree, dim_sortie):
    capacite = int(PARAMS["capacite_table"])
    return {
        "dim_entree": int(dim_entree),
        "dim_sortie": int(dim_sortie),
        "bruit_bits": int(PARAMS["bruit_bits"]),
        "lr": float(PARAMS["lr"]),
        "capacite": capacite,
        # --- TABLE DE MOTIFS DE v007 (table d'eviction INTACTE) ---
        "table_entrees": np.zeros((capacite, int(dim_entree)), dtype=np.float64),
        "table_sorties": np.zeros((capacite, int(dim_sortie)), dtype=np.float64),
        "table_recence": np.full(capacite, -1, dtype=np.int64),
        "n_motifs": 0,
        "horloge": 0,
        # --- COUCHE LINEAIRE EN LIGNE (v011) ---
        "W": np.zeros((int(dim_sortie), int(dim_entree)), dtype=np.float64),
        "b": np.zeros((int(dim_sortie),), dtype=np.float64),
        "n_updates_W": 0,
        # --- INSTRUMENTATION ---
        "n_requetes": 0,
        "n_table_trouve": 0,
        "n_table_absent": 0,
        "n_appels_couche": 0,
        "n_reponses_couche": 0,
        "norme_dW_cumul": 0.0,
        "norme_dW_etape": 0.0,
    }


def apprendre(proto, exemples, rng):
    proto["norme_dW_etape"] = 0.0
    for entree, sortie in exemples:
        e = np.asarray(entree, dtype=np.float64).reshape(-1)
        s = np.asarray(sortie, dtype=np.float64).reshape(-1)
        _table_ajoute(proto, e, s)
        _couche_maj(proto, e, s)
    return proto


def repondre(proto, entree):
    e = np.asarray(entree, dtype=np.float64).reshape(-1)
    proto["n_requetes"] += 1

    # I4 (priorite stricte) : la table tranche d'abord.
    idx = _table_trouve(proto, e)
    if idx is not None:
        proto["n_table_trouve"] += 1
        proto["table_recence"][idx] = proto["horloge"]
        proto["horloge"] += 1
        return proto["table_sorties"][idx].copy()

    proto["n_table_absent"] += 1
    proto["n_appels_couche"] += 1

    # La couche n'est sollicitee que si la table est absente.
    r = _couche_repondre(proto, e)
    if r is not None:
        if r.shape == (proto["dim_sortie"],):
            proto["n_reponses_couche"] += 1
            return r
        # forme incorrecte -> on repasse par la table (correction 2).

    # Degradation gracieuse (correction 1) : jamais de vecteur nul.
    return _table_plus_proche(proto, e)


def etat_vers(proto):
    etat = {}
    for k, v in proto.items():
        if isinstance(v, np.ndarray):
            etat[k] = v.copy()
        else:
            etat[k] = np.asarray(v)
    return etat


def etat_depuis(etat):
    proto = {}
    for k, v in etat.items():
        if k in _CHAMPS_INT:
            proto[k] = int(np.asarray(v).item())
        elif k in _CHAMPS_FLOAT:
            proto[k] = float(np.asarray(v).item())
        else:
            proto[k] = np.asarray(v)
    return proto


# ---------------------------------------------------------------------------
# TABLE DE MOTIFS (v007) — non modifiee.
# ---------------------------------------------------------------------------

def _table_trouve(proto, e):
    n = proto["n_motifs"]
    if n == 0:
        return None
    d = np.abs(proto["table_entrees"][:n] - e).sum(axis=1)
    d = np.where(d <= proto["bruit_bits"], d, np.inf)
    if np.all(np.isinf(d)):
        return None
    return int(np.argmin(d))


def _table_plus_proche(proto, e):
    n = proto["n_motifs"]
    if n == 0:
        return _sortie_defaut(proto)
    d = np.abs(proto["table_entrees"][:n] - e).sum(axis=1)
    return proto["table_sorties"][int(np.argmin(d))].copy()


def _table_ajoute(proto, e, s):
    n = proto["n_motifs"]
    if n < proto["capacite"]:
        proto["table_entrees"][n] = e
        proto["table_sorties"][n] = s
        proto["table_recence"][n] = proto["horloge"]
        proto["n_motifs"] = n + 1
    else:
        i = int(np.argmin(proto["table_recence"]))
        proto["table_entrees"][i] = e
        proto["table_sorties"][i] = s
        proto["table_recence"][i] = proto["horloge"]
    proto["horloge"] += 1


def _sortie_defaut(proto):
    b = proto["b"]
    k = int(np.argmax(b)) if b.size else 0
    out = np.zeros(proto["dim_sortie"], dtype=np.float64)
    out[k] = 1.0
    return out


# ---------------------------------------------------------------------------
# COUCHE LINEAIRE EN LIGNE (v011 corrigee).
# ---------------------------------------------------------------------------

def _couche_repondre(proto, e):
    # Degradation gracieuse : couche non entrainee -> None (la table repond).
    if proto["n_updates_W"] == 0 or np.linalg.norm(proto["W"]) == 0.0:
        return None
    logits = proto["W"] @ e + proto["b"]
    k = int(np.argmax(logits))
    out = np.zeros(proto["dim_sortie"], dtype=np.float64)
    out[k] = 1.0
    return out


def _couche_maj(proto, e, s):
    # Gradient a chaque exemple, sans frontiere de tache.
    logits = proto["W"] @ e + proto["b"]
    logits = logits - logits.max()
    p = np.exp(logits)
    p = p / p.sum()
    g = p - s
    dW = np.outer(g, e)
    proto["W"] = proto["W"] - proto["lr"] * dW
    proto["b"] = proto["b"] - proto["lr"] * g
    proto["n_updates_W"] += 1
    nd = float(np.linalg.norm(dW))
    proto["norme_dW_cumul"] += nd
    proto["norme_dW_etape"] += nd
