import numpy as np


CAPACITE = 12


def creer(dim_entree, dim_sortie):
    dim_entree = int(dim_entree)
    dim_sortie = int(dim_sortie)
    return {
        'dim_entree': dim_entree,
        'dim_sortie': dim_sortie,
        'cles': np.zeros((CAPACITE, dim_entree), dtype=np.float64),
        'cibles': np.zeros((CAPACITE, dim_sortie), dtype=np.float64),
        'n': 0,
        'suivant': 0,
    }


def _extraire(example):
    if isinstance(example, dict):
        entree = example.get('entree', example.get('input', example.get('x')))
        sortie = example.get('sortie',
                             example.get('cible',
                                         example.get('target',
                                                     example.get('output',
                                                                 example.get('y')))))
    else:
        entree = example[0]
        sortie = example[1]
    return (np.asarray(entree, dtype=np.float64).reshape(-1),
            np.asarray(sortie, dtype=np.float64).reshape(-1))


def _cle(entree):
    return np.asarray(entree, dtype=np.float64).reshape(-1)


def _trouver(proto, cle):
    n = proto['n']
    for i in range(n):
        if np.array_equal(proto['cles'][i], cle):
            return i
    return -1


def apprendre(proto, exemples, rng):
    for ex in exemples:
        entree, sortie = _extraire(ex)
        cle = _cle(entree)
        idx = _trouver(proto, cle)
        if idx >= 0:
            proto['cibles'][idx] = sortie
        else:
            slot = proto['suivant']
            proto['cles'][slot] = cle
            proto['cibles'][slot] = sortie
            proto['suivant'] = (slot + 1) % CAPACITE
            if proto['n'] < CAPACITE:
                proto['n'] += 1


def repondre(proto, entree):
    entree = np.asarray(entree, dtype=np.float64).reshape(-1)
    n = proto['n']
    if n == 0:
        return np.zeros(proto['dim_sortie'], dtype=np.float64)
    cles = proto['cles'][:n]
    dists = np.sum((cles - entree) ** 2, axis=1)
    i = int(np.argmin(dists))
    return proto['cibles'][i].copy()


def etat_vers(proto):
    return {
        'cles': proto['cles'].copy(),
        'cibles': proto['cibles'].copy(),
        'n': np.asarray([proto['n']], dtype=np.int64),
        'suivant': np.asarray([proto['suivant']], dtype=np.int64),
        'dim_entree': np.asarray([proto['dim_entree']], dtype=np.int64),
        'dim_sortie': np.asarray([proto['dim_sortie']], dtype=np.int64),
    }


def etat_depuis(etat):
    return {
        'dim_entree': int(etat['dim_entree'][0]),
        'dim_sortie': int(etat['dim_sortie'][0]),
        'cles': etat['cles'].copy(),
        'cibles': etat['cibles'].copy(),
        'n': int(etat['n'][0]),
        'suivant': int(etat['suivant'][0]),
    }
