"""Reference memoire-test — candidate v005.

Table de paires bornee (capacite), a eviction hybride recence x frequence
a decroissance (levier a) et insertion froide avec promotion (levier b).

Interface canonique (protocole p002, inchauge) :
    creer(dim_entree, dim_sortie) -> proto
    apprendre(proto, exemples, rng)
    repondre(proto, entree) -> sortie
    etat_vers(proto) -> dict de ndarray
    etat_depuis(etat) -> proto

Contraintes : numpy uniquement, pas d'ecriture/lecture de fichier,
pas d'argparse, pas de reseau. Deterministe a graine fixee.
"""

import os

import numpy as np

DECROISSANCE = 0.9
capacite = 12

ALPHA_ENV = "MEMOIRE_TEST_ALPHA"
ALPHA_DEFAUT = "0.5"


def _coerce_entree(proto, entree):
    a = np.asarray(entree, dtype=np.float64).ravel()
    if a.shape[0] != proto["dim_entree"]:
        raise ValueError("dimension entree invalide")
    return a


def _coerce_sortie(proto, sortie):
    a = np.asarray(sortie, dtype=np.float64).ravel()
    if a.shape[0] != proto["dim_sortie"]:
        raise ValueError("dimension sortie invalide")
    return a


def _trouver_cle(proto, entree):
    for i in np.flatnonzero(proto["occupe"]):
        if np.array_equal(proto["cles"][i], entree):
            return int(i)
    return -1


def _slot_libre(proto):
    idx = np.flatnonzero(~proto["occupe"])
    return int(idx[0]) if idx.size else -1


def _scores_eviction(proto):
    n = proto["capacite"]
    occ = proto["occupe"]
    scores = np.full(n, -np.inf, dtype=np.float64)
    if not occ.any():
        return scores
    pas = proto["pas_courant"]
    dernier = proto["dernier_pas"].astype(np.float64)
    freq = proto["freq"].astype(np.float64)
    max_freq = float(np.max(freq[occ]))
    denom_pas = float(max(1, pas))
    recence = (pas - dernier) / denom_pas
    freq_norm = freq / max(1.0, max_freq)
    alpha = proto["alpha_lu"]
    scores[occ] = recence[occ] + alpha * (1.0 - freq_norm[occ])
    return scores


def _evincer(proto):
    return int(np.argmax(_scores_eviction(proto)))


def _iterer_exemples(proto, exemples):
    de = proto["dim_entree"]
    ds = proto["dim_sortie"]
    ex = exemples
    if isinstance(ex, (tuple, list)) and len(ex) == 2:
        a = np.asarray(ex[0], dtype=np.float64)
        b = np.asarray(ex[1], dtype=np.float64)
        if (
            a.ndim == 2
            and b.ndim == 2
            and a.shape[0] == b.shape[0]
            and a.shape[1] == de
            and b.shape[1] == ds
        ):
            for i in range(a.shape[0]):
                yield (a[i].copy(), b[i].copy())
            return
    arr = np.asarray(ex, dtype=np.float64)
    if arr.ndim == 2 and arr.shape[1] == de + ds:
        for i in range(arr.shape[0]):
            yield (arr[i, :de].copy(), arr[i, de:].copy())
        return
    for item in ex:
        entree, sortie = item
        yield (entree, sortie)


def creer(dim_entree, dim_sortie):
    dim_entree = int(dim_entree)
    dim_sortie = int(dim_sortie)
    alpha_lu = float(os.environ.get(ALPHA_ENV, ALPHA_DEFAUT))
    return {
        "dim_entree": dim_entree,
        "dim_sortie": dim_sortie,
        "capacite": int(capacite),
        "cles": np.full((capacite, dim_entree), np.nan, dtype=np.float64),
        "valeurs": np.zeros((capacite, dim_sortie), dtype=np.float64),
        "occupe": np.zeros(capacite, dtype=bool),
        "freq": np.zeros(capacite, dtype=np.float64),
        "dernier_pas": np.zeros(capacite, dtype=np.int64),
        "froid": np.zeros(capacite, dtype=bool),
        "pas_courant": 0,
        "n_evictions": 0,
        "n_evictions_par_etape": [],
        "alpha_lu": alpha_lu,
    }


def apprendre(proto, exemples, rng=None):
    proto["pas_courant"] += 1
    proto["n_evictions_par_etape"].append(0)

    proto["freq"] *= DECROISSANCE

    for entree, sortie in _iterer_exemples(proto, exemples):
        entree = _coerce_entree(proto, entree)
        sortie = _coerce_sortie(proto, sortie)

        slot = _trouver_cle(proto, entree)
        if slot >= 0:
            proto["freq"][slot] += 1.0
            proto["dernier_pas"][slot] = proto["pas_courant"]
            proto["valeurs"][slot] = sortie
            proto["froid"][slot] = False
        else:
            if proto["occupe"].all():
                slot = _evincer(proto)
                proto["occupe"][slot] = False
                proto["n_evictions"] += 1
                proto["n_evictions_par_etape"][-1] += 1
            else:
                slot = _slot_libre(proto)
            proto["cles"][slot] = entree
            proto["valeurs"][slot] = sortie
            proto["freq"][slot] = 1.0
            proto["dernier_pas"][slot] = 0
            proto["froid"][slot] = True
            proto["occupe"][slot] = True


def repondre(proto, entree):
    entree = _coerce_entree(proto, entree)
    if not proto["occupe"].any():
        return np.zeros(proto["dim_sortie"], dtype=np.float64)
    idx = np.flatnonzero(proto["occupe"])
    d = np.linalg.norm(proto["cles"][idx] - entree, axis=1)
    nearest = int(idx[int(np.argmin(d))])
    return proto["valeurs"][nearest].copy()


def _cle_vers_str(cle):
    return cle.astype(np.float64).tobytes().hex()


def _str_vers_cle(s, dim_entree):
    b = bytes.fromhex(s)
    return np.frombuffer(b, dtype=np.float64).reshape(dim_entree).copy()


def etat_vers(proto):
    de = proto["dim_entree"]
    n = proto["capacite"]
    cles_str = []
    for i in range(n):
        if proto["occupe"][i]:
            cles_str.append(_cle_vers_str(proto["cles"][i]))
        else:
            cles_str.append("")
    largeur = max(1, 2 * 8 * de)
    return {
        "dim_entree": np.asarray(proto["dim_entree"], dtype=np.int64),
        "dim_sortie": np.asarray(proto["dim_sortie"], dtype=np.int64),
        "cles": np.array(cles_str, dtype="U%d" % largeur),
        "valeurs": proto["valeurs"].copy(),
        "freq": proto["freq"].copy(),
        "dernier_pas": proto["dernier_pas"].copy(),
        "froid": proto["froid"].copy(),
        "n_evictions": np.asarray(proto["n_evictions"], dtype=np.int64),
        "pas_courant": np.asarray(proto["pas_courant"], dtype=np.int64),
        "alpha_lu": np.asarray(proto["alpha_lu"], dtype=np.float64),
        "n_evictions_par_etape": np.asarray(
            proto["n_evictions_par_etape"], dtype=np.int64
        ),
    }


def etat_depuis(etat):
    de = int(etat["dim_entree"])
    ds = int(etat["dim_sortie"])
    cap = int(etat["cles"].shape[0])
    cles = np.full((cap, de), np.nan, dtype=np.float64)
    occupe = np.zeros(cap, dtype=bool)
    for i in range(cap):
        s = str(etat["cles"][i])
        if s:
            cles[i] = _str_vers_cle(s, de)
            occupe[i] = True
    return {
        "dim_entree": de,
        "dim_sortie": ds,
        "capacite": cap,
        "cles": cles,
        "valeurs": np.asarray(etat["valeurs"], dtype=np.float64).reshape(cap, ds),
        "occupe": occupe,
        "freq": np.asarray(etat["freq"], dtype=np.float64).reshape(cap),
        "dernier_pas": np.asarray(etat["dernier_pas"], dtype=np.int64).reshape(cap),
        "froid": np.asarray(etat["froid"], dtype=bool).reshape(cap),
        "pas_courant": int(etat["pas_courant"]),
        "n_evictions": int(etat["n_evictions"]),
        "n_evictions_par_etape": [
            int(x)
            for x in np.asarray(etat["n_evictions_par_etape"], dtype=np.int64)
            .ravel()
            .tolist()
        ],
        "alpha_lu": float(etat["alpha_lu"]),
    }
