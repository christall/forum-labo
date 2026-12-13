"""
Prototype permanent — table de motifs (v007) + couche linéaire en ligne.

Version candidate : on ajoute à la table de motifs de v007 une couche
linéaire (matrice W de forme [dim_entree, dim_sortie], biais b) mise à jour
par descente de gradient en ligne, sans frontière de tâche, et combinée à la
table par priorité.

La table de motifs de v007 (éviction, capacité, rejeu) est conservée
intégralement. La couche linéaire est entraînée sur exactement les mêmes
exemples que la table (aucune donnée supplémentaire : le coût reste identique
à v007).

Interface canonique (inchangée) :
    creer(dim_entree, dim_sortie)   -> proto
    apprendre(proto, exemples, rng) -> None
    repondre(proto, entree)         -> sortie
    etat_vers(proto)                -> dict[str, ndarray]
    etat_depuis(etat)               -> proto
"""

import numpy as np


# --- Paramètres de reconstruction v007 (ajustables) -------------------------
CAPACITE = 64      # capacité maximale de la table (nombre de motifs stockés)
BRUIT_BITS = 1     # rayon d'appariement : distance de Hamming <= bruit_bits
REJEU = True       # rejeu des motifs stockés (rafraîchissement anti-éviction)
TAUX = 0.1         # pas de descente de gradient de la couche linéaire


def creer(dim_entree, dim_sortie):
    """Construit un prototype : table de motifs vide + couche linéaire nulle.

    W et b sont initialisés à zéro ; W_initial / b_initial sont capturés ici
    pour permettre le calcul de delta_norme_W = ||W_final - W_initial||.
    """
    dim_entree = int(dim_entree)
    dim_sortie = int(dim_sortie)
    proto = {
        'dim_entree': dim_entree,
        'dim_sortie': dim_sortie,
        'capacite': int(CAPACITE),
        'bruit_bits': int(BRUIT_BITS),
        'taux': float(TAUX),
        'rejeu': bool(REJEU),
        # --- table de motifs (v007) ---
        'table_motifs': np.empty((0, dim_entree), dtype=np.int8),
        'table_sorties': np.empty((0,), dtype=np.float64),
        'table_age': np.empty((0,), dtype=np.int64),
        'compteur': 0,
        # --- couche linéaire ---
        'W': np.zeros((dim_entree, dim_sortie), dtype=np.float64),
        'b': np.zeros((dim_sortie,), dtype=np.float64),
        'W_initial': np.zeros((dim_entree, dim_sortie), dtype=np.float64),
        'b_initial': np.zeros((dim_sortie,), dtype=np.float64),
        # --- diagnostics ---
        'n_appels_couche': 0,
        'n_couche_seule': 0,
        'n_couche_seule_correct': 0,
        'n_retention_table': 0,
        'n_retention_table_correct': 0,
        'n_retention_couche': 0,
        'n_retention_couche_correct': 0,
        'pas_courant': 0,
        'pas_retention_table': [],
        'pas_retention_couche': [],
        # historique des motifs (diagnostic de rétention, hors table active)
        'motifs_histo': np.empty((0, dim_entree), dtype=np.int8),
        'sorties_histo': np.empty((0,), dtype=np.float64),
        'motifs_histo_pas': np.empty((0,), dtype=np.int64),
    }
    return proto


# --- utilitaires -----------------------------------------------------------

def _entree_int8(entree):
    """Normalise une entrée en vecteur binaire int8 de taille dim_entree."""
    return np.asarray(entree, dtype=np.int8).reshape(-1)


def _sortie_table(cible, dim_sortie):
    """Réduit une cible à la valeur stockée dans la table (étiquette ou scalaire)."""
    c = np.asarray(cible).reshape(-1)
    if dim_sortie == 1:
        return float(c[0])
    if c.size == dim_sortie:
        return float(np.argmax(c))
    return float(c[0])


def _cible_couche(cible, dim_sortie):
    """Vecteur de cible pour la couche : one-hot (classification) ou scalaire."""
    c = np.asarray(cible).reshape(-1)
    if dim_sortie == 1:
        return float(c[0])
    if c.size == dim_sortie:
        return c.astype(np.float64)
    y = np.zeros(dim_sortie, dtype=np.float64)
    y[int(c[0])] = 1.0
    return y


def _softmax(z):
    zz = z - np.max(z)
    e = np.exp(zz)
    return e / np.sum(e)


def _trouver_motif(proto, entree):
    """Indice du motif stocké apparié (Hamming <= bruit_bits), sinon -1.

    Parmi les candidats, on choisit le plus proche ; en cas d'égalité, le plus
    récemment utilisé (âge maximal).
    """
    table = proto['table_motifs']
    if table.shape[0] == 0:
        return -1
    d = np.count_nonzero(table != entree, axis=1)
    masque = d <= proto['bruit_bits']
    if not np.any(masque):
        return -1
    candidats = np.where(masque)[0]
    d_cand = d[candidats]
    age_cand = proto['table_age'][candidats]
    ordre = np.lexsort((-age_cand, d_cand))
    return int(candidats[ordre[0]])


def _eviction(proto):
    """Éviction (v007, conservée) : retire le motif le moins récemment utilisé."""
    idx = int(np.argmin(proto['table_age']))
    proto['table_motifs'] = np.delete(proto['table_motifs'], idx, axis=0)
    proto['table_sorties'] = np.delete(proto['table_sorties'], idx)
    proto['table_age'] = np.delete(proto['table_age'], idx)


def _predire_couche(proto, entree):
    """Sortie de la couche linéaire : argmax (classification) ou scalaire (régression)."""
    x = np.asarray(entree, dtype=np.float64).reshape(-1)
    z = x @ proto['W'] + proto['b']
    if proto['dim_sortie'] == 1:
        return float(z[0])
    return int(np.argmax(z))


def _est_correcte(pred, cible, dim_sortie):
    """Compare une prédiction à une cible connue."""
    c = np.asarray(cible).reshape(-1)
    if dim_sortie == 1:
        return bool(abs(float(pred) - float(c[0])) < 1e-9)
    if c.size == dim_sortie:
        return int(np.argmax(c)) == int(pred)
    return int(c[0]) == int(pred)


def _entrainer_couche(proto, entree, cible):
    """Une étape SGD sur la couche linéaire.

    Perte : erreur quadratique si dim_sortie == 1, sinon entropie croisée.
    """
    x = np.asarray(entree, dtype=np.float64).reshape(-1)
    z = x @ proto['W'] + proto['b']
    if proto['dim_sortie'] == 1:
        y = float(np.asarray(cible).reshape(-1)[0])
        grad_z = z[0] - y
        gW = np.outer(x, grad_z.reshape(1))
        gb = grad_z
    else:
        y = _cible_couche(cible, proto['dim_sortie'])
        grad_z = _softmax(z) - y
        gW = np.outer(x, grad_z)
        gb = grad_z
    proto['W'] -= proto['taux'] * gW
    proto['b'] -= proto['taux'] * gb


def _apprendre_nouvel_exemple(proto, entree, cible, pas):
    """Apprentissage d'un exemple neuf : table (v007) puis couche (même exemple)."""
    x = _entree_int8(entree)
    proto['compteur'] += 1
    idx = _trouver_motif(proto, x)
    if idx >= 0:
        # apparié : rafraîchissement d'âge (la table tranche)
        proto['table_age'][idx] = proto['compteur']
    else:
        # nouveau motif : la couche serait consultée à ce stade (diagnostic)
        proto['n_couche_seule'] += 1
        if _est_correcte(_predire_couche(proto, x), cible, proto['dim_sortie']):
            proto['n_couche_seule_correct'] += 1
        # ajout au besoin avec éviction si la capacité est atteinte
        if proto['table_motifs'].shape[0] >= proto['capacite']:
            _eviction(proto)
        proto['table_motifs'] = np.vstack([proto['table_motifs'], x])
        proto['table_sorties'] = np.append(
            proto['table_sorties'], _sortie_table(cible, proto['dim_sortie']))
        proto['table_age'] = np.append(proto['table_age'], proto['compteur'])
        # historique (diagnostic de rétention, indépendant de la table active)
        proto['motifs_histo'] = np.vstack([proto['motifs_histo'], x])
        proto['sorties_histo'] = np.append(
            proto['sorties_histo'], _sortie_table(cible, proto['dim_sortie']))
        proto['motifs_histo_pas'] = np.append(proto['motifs_histo_pas'], pas)
    # couche entraînée sur exactement le même exemple que la table
    _entrainer_couche(proto, x, cible)


def _rejeu(proto):
    """Rejeu (v007) : représentation des motifs stockés.

    Rafraîchit l'âge des motifs stockés (anti-éviction) et entraîne la couche
    sur ces mêmes motifs (aucune donnée externe supplémentaire).
    """
    n = proto['table_motifs'].shape[0]
    for i in range(n):
        proto['compteur'] += 1
        proto['table_age'][i] = proto['compteur']
        _entrainer_couche(proto, proto['table_motifs'][i], proto['table_sorties'][i])


def _mesurer_retention(proto, pas):
    """Rétention sur les motifs des étapes précédentes, décomposée par origine.

    Pour chaque motif historique antérieur à l'étape courante, on applique la
    règle de priorité : si la table apparierait le motif, l'origine est la
    table ; sinon la couche. On mesure la justesse contre la sortie connue.
    """
    anciens = proto['motifs_histo_pas'] < pas
    n_tab = n_tab_c = 0
    n_couche = n_couche_c = 0
    for motif, sortie in zip(proto['motifs_histo'][anciens],
                             proto['sorties_histo'][anciens]):
        idx = _trouver_motif(proto, motif)
        if idx >= 0:
            n_tab += 1
            if _est_correcte(proto['table_sorties'][idx], sortie,
                             proto['dim_sortie']):
                n_tab_c += 1
        else:
            n_couche += 1
            if _est_correcte(_predire_couche(proto, motif), sortie,
                             proto['dim_sortie']):
                n_couche_c += 1
    proto['n_retention_table'] += n_tab
    proto['n_retention_table_correct'] += n_tab_c
    proto['n_retention_couche'] += n_couche
    proto['n_retention_couche_correct'] += n_couche_c
    proto['pas_retention_table'].append(n_tab_c / n_tab if n_tab else float('nan'))
    proto['pas_retention_couche'].append(n_couche_c / n_couche if n_couche else float('nan'))


# --- interface canonique ----------------------------------------------------

def apprendre(proto, exemples, rng):
    """Apprentissage : table (v007) et couche linéaire sur les mêmes exemples.

    Pour chaque exemple neuf, la table est mise à jour (appariement / ajout /
    éviction) puis la couche effectue une étape SGD sur ce même exemple. Le
    rejeu des motifs stockés est ensuite appliqué (anti-éviction) et la couche
    est entraînée sur ces mêmes motifs. `rng` est accepté pour compatibilité.
    """
    proto['pas_courant'] += 1
    pas = proto['pas_courant']
    for entree, cible in exemples:
        _apprendre_nouvel_exemple(proto, entree, cible, pas)
    if proto['rejeu']:
        _rejeu(proto)
    _mesurer_retention(proto, pas)


def repondre(proto, entree):
    """Répond selon la règle de combinaison I4 (table d'abord, couche sinon).

    RÈGLE DE COMBINAISON (I4) :
    - On cherche d'abord un motif de la table à distance de Hamming
      <= bruit_bits. S'il existe, la table tranche et la couche n'est PAS
      consultée (n_appels_couche n'est pas incrémenté).
    - Sinon, la couche linéaire produit la sortie et n_appels_couche est
      incrémenté de 1.
    """
    x = _entree_int8(entree)
    idx = _trouver_motif(proto, x)
    if idx >= 0:
        s = proto['table_sorties'][idx]
        return int(s) if proto['dim_sortie'] > 1 else float(s)
    proto['n_appels_couche'] += 1
    return _predire_couche(proto, x)


def etat_vers(proto):
    """Sérialise l'état complet (table, couche, diagnostics) en dict de ndarray."""
    delta_norme_W = float(np.linalg.norm(proto['W'] - proto['W_initial']))
    precision_couche_seule = (
        float(proto['n_couche_seule_correct'] / proto['n_couche_seule'])
        if proto['n_couche_seule'] > 0 else float('nan'))
    retention_table_tranchee = (
        float(proto['n_retention_table_correct'] / proto['n_retention_table'])
        if proto['n_retention_table'] > 0 else float('nan'))
    retention_couche_tranchee = (
        float(proto['n_retention_couche_correct'] / proto['n_retention_couche'])
        if proto['n_retention_couche'] > 0 else float('nan'))

    etat = {
        'dim_entree': np.asarray(proto['dim_entree']),
        'dim_sortie': np.asarray(proto['dim_sortie']),
        'capacite': np.asarray(proto['capacite']),
        'bruit_bits': np.asarray(proto['bruit_bits']),
        'taux': np.asarray(proto['taux']),
        'rejeu': np.asarray(proto['rejeu']),
        'table_motifs': np.asarray(proto['table_motifs']),
        'table_sorties': np.asarray(proto['table_sorties']),
        'table_age': np.asarray(proto['table_age']),
        'compteur': np.asarray(proto['compteur']),
        'W': np.asarray(proto['W']),
        'b': np.asarray(proto['b']),
        'W_initial': np.asarray(proto['W_initial']),
        'b_initial': np.asarray(proto['b_initial']),
        'n_appels_couche': np.asarray(proto['n_appels_couche']),
        'n_couche_seule': np.asarray(proto['n_couche_seule']),
        'n_couche_seule_correct': np.asarray(proto['n_couche_seule_correct']),
        'n_retention_table': np.asarray(proto['n_retention_table']),
        'n_retention_table_correct': np.asarray(proto['n_retention_table_correct']),
        'n_retention_couche': np.asarray(proto['n_retention_couche']),
        'n_retention_couche_correct': np.asarray(proto['n_retention_couche_correct']),
        'pas_courant': np.asarray(proto['pas_courant']),
        'pas_retention_table': np.asarray(proto['pas_retention_table'], dtype=float),
        'pas_retention_couche': np.asarray(proto['pas_retention_couche'], dtype=float),
        'motifs_histo': np.asarray(proto['motifs_histo']),
        'sorties_histo': np.asarray(proto['sorties_histo']),
        'motifs_histo_pas': np.asarray(proto['motifs_histo_pas']),
        'delta_norme_W': np.asarray(delta_norme_W),
        'precision_couche_seule': np.asarray(precision_couche_seule),
        'retention_table_tranchee': np.asarray(retention_table_tranchee),
        'retention_couche_tranchee': np.asarray(retention_couche_tranchee),
    }
    return etat


def etat_depuis(etat):
    """Reconstruit un prototype à partir d'un dict d'état (inverse de etat_vers)."""
    def _scalaire_int(cle):
        return int(np.asarray(etat[cle]).reshape(-1)[0])

    def _scalaire_float(cle):
        return float(np.asarray(etat[cle]).reshape(-1)[0])

    proto = {
        'dim_entree': _scalaire_int('dim_entree'),
        'dim_sortie': _scalaire_int('dim_sortie'),
        'capacite': _scalaire_int('capacite'),
        'bruit_bits': _scalaire_int('bruit_bits'),
        'taux': _scalaire_float('taux'),
        'rejeu': bool(np.asarray(etat['rejeu']).reshape(-1)[0]),
        'table_motifs': np.asarray(etat['table_motifs']).astype(np.int8),
        'table_sorties': np.asarray(etat['table_sorties']).astype(np.float64),
        'table_age': np.asarray(etat['table_age']).astype(np.int64),
        'compteur': _scalaire_int('compteur'),
        'W': np.asarray(etat['W']).astype(np.float64),
        'b': np.asarray(etat['b']).astype(np.float64),
        'W_initial': np.asarray(etat['W_initial']).astype(np.float64),
        'b_initial': np.asarray(etat['b_initial']).astype(np.float64),
        'n_appels_couche': _scalaire_int('n_appels_couche'),
        'n_couche_seule': _scalaire_int('n_couche_seule'),
        'n_couche_seule_correct': _scalaire_int('n_couche_seule_correct'),
        'n_retention_table': _scalaire_int('n_retention_table'),
        'n_retention_table_correct': _scalaire_int('n_retention_table_correct'),
        'n_retention_couche': _scalaire_int('n_retention_couche'),
        'n_retention_couche_correct': _scalaire_int('n_retention_couche_correct'),
        'pas_courant': _scalaire_int('pas_courant'),
        'pas_retention_table': list(np.asarray(etat['pas_retention_table'], dtype=float)),
        'pas_retention_couche': list(np.asarray(etat['pas_retention_couche'], dtype=float)),
        'motifs_histo': np.asarray(etat['motifs_histo']).astype(np.int8),
        'sorties_histo': np.asarray(etat['sorties_histo']).astype(np.float64),
        'motifs_histo_pas': np.asarray(etat['motifs_histo_pas']).astype(np.int64),
    }
    return proto
