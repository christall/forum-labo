import numpy as np


GRAINE_JEU_GELE = 283001  # graine publique, I8

CAPACITE = 12
N_JEU_GELE = 16


def creer(dim_entree, dim_sortie):
    dim_entree = int(dim_entree)
    dim_sortie = int(dim_sortie)
    proto = {
        'dim_entree': dim_entree,
        'dim_sortie': dim_sortie,
        'capacite': CAPACITE,
        'cles': [],
        'ages': [],
        'graine_jeu_gele': int(GRAINE_JEU_GELE),
        'jeu_gele': _tirer_jeu_gele(dim_entree),
        'compteur_precedent': 0.0,
        'n_appels_etat_vers': 0,
        'n_appels_apprendre': 0,
    }
    return proto


def _tirer_jeu_gele(dim_entree, graine=GRAINE_JEU_GELE):
    rng = np.random.default_rng(int(graine))
    return rng.integers(0, 2, size=(N_JEU_GELE, int(dim_entree))).astype(bool)


def _index_motif(proto, motif):
    for i, cle in enumerate(proto['cles']):
        if np.array_equal(cle, motif):
            return i
    return None


def _evincer(proto):
    i = int(np.argmin(np.asarray(proto['ages'], dtype=int)))
    del proto['cles'][i]
    del proto['ages'][i]


def apprendre(proto, exemples, rng):
    proto['n_appels_apprendre'] += 1
    for ex in exemples:
        cible = np.asarray(ex[1], dtype=bool).reshape(-1)
        idx = _index_motif(proto, cible)
        if idx is not None:
            proto['ages'][idx] = proto['n_appels_apprendre']
            continue
        if len(proto['cles']) >= proto['capacite']:
            _evincer(proto)
        proto['cles'].append(cible.copy())
        proto['ages'].append(proto['n_appels_apprendre'])


def repondre(proto, entree):
    entree = np.asarray(entree, dtype=bool).reshape(-1)
    if len(proto['cles']) == 0:
        return entree.copy()
    meilleur = 0
    meilleur_d = None
    for i, cle in enumerate(proto['cles']):
        d = int(np.count_nonzero(cle != entree))
        if meilleur_d is None or d < meilleur_d:
            meilleur_d = d
            meilleur = i
    return proto['cles'][meilleur].copy()


def _compteur_gele(proto):
    jeu = proto['jeu_gele']
    correct = 0
    for i in range(jeu.shape[0]):
        if np.array_equal(repondre(proto, jeu[i]), jeu[i]):
            correct += 1
    return float(correct) / float(jeu.shape[0])


def _recouvrement(proto):
    jeu = proto['jeu_gele']
    cles = proto['cles']
    if len(cles) == 0:
        return 0.0, 0.0
    distances = []
    for m in jeu:
        for cle in cles:
            distances.append(float(np.count_nonzero(m != cle)))
    return float(min(distances)), float(np.mean(distances))


def _jeu_gele_vers_str(jeu):
    return '|'.join(''.join('1' if b else '0' for b in ligne) for ligne in jeu)


def etat_vers(proto):
    proto['n_appels_etat_vers'] += 1
    courant = _compteur_gele(proto)
    precedent = float(proto.get('compteur_precedent', 0.0))
    rec_min, rec_moy = _recouvrement(proto)
    n = len(proto['cles'])
    dim = proto['dim_entree']
    cles = np.zeros((n, dim), dtype=bool)
    ages = np.zeros((n,), dtype=int)
    for i in range(n):
        cles[i] = proto['cles'][i]
        ages[i] = proto['ages'][i]
    etat = {
        'cles': cles,
        'ages': ages,
        'dim_entree': int(proto['dim_entree']),
        'dim_sortie': int(proto['dim_sortie']),
        'compteur_gele_courant': courant,
        'compteur_gele_precedent': precedent,
        'n_appels_etat_vers': int(proto['n_appels_etat_vers']),
        'etape_courante': int(proto['n_appels_apprendre']),
        'jeu_gele_liste': _jeu_gele_vers_str(proto['jeu_gele']),
        'recouvrement_min': rec_min,
        'recouvrement_moyen': rec_moy,
    }
    proto['compteur_precedent'] = courant
    return etat


def etat_depuis(etat):
    dim_entree = int(etat.get('dim_entree', 1))
    dim_sortie = int(etat.get('dim_sortie', dim_entree))
    cles = np.asarray(etat.get('cles', np.zeros((0, dim_entree), dtype=bool)), dtype=bool)
    ages = np.asarray(etat.get('ages', np.zeros((0,), dtype=int)), dtype=int)
    if cles.shape[0] > 0:
        dim_entree = int(cles.shape[1])
    graine = int(etat.get('graine_jeu_gele', GRAINE_JEU_GELE))
    proto = {
        'dim_entree': dim_entree,
        'dim_sortie': dim_sortie,
        'capacite': CAPACITE,
        'cles': [cles[i].copy() for i in range(cles.shape[0])],
        'ages': [int(ages[i]) for i in range(ages.shape[0])],
        'graine_jeu_gele': graine,
        'jeu_gele': _tirer_jeu_gele(dim_entree, graine),
        'compteur_precedent': float(etat.get('compteur_precedent', 0.0)),
        'n_appels_etat_vers': int(etat.get('n_appels_etat_vers', 0)),
        'n_appels_apprendre': int(etat.get('n_appels_apprendre', 0)),
    }
    if etat.get('jeu_gele') is not None:
        proto['jeu_gele'] = np.asarray(etat['jeu_gele'], dtype=bool)
    return proto
