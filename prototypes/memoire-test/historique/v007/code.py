import numpy as np

CAPACITE = 12


def creer(dim_entree, dim_sortie):
    return {
        'dim_entree': int(dim_entree),
        'dim_sortie': int(dim_sortie),
        'capacite': int(CAPACITE),
        'cles': [],
        'valeurs': [],
        'freq': {},
        'tick': {},
        'tick_courant': 0,
        'n_evictions': 0,
    }


def _cle(entree):
    return np.asarray(entree, dtype=np.float64).reshape(-1).tobytes()


def _trouver(proto, entree):
    kb = _cle(entree)
    for i, c in enumerate(proto['cles']):
        if _cle(c) == kb:
            return i
    return None


def _score(proto, kb):
    f = proto['freq'].get(kb, 0)
    t = proto['tick'].get(kb, 0)
    return f - 0.5 * (proto['tick_courant'] - t)


def _choisir_eviction(proto):
    best_i = None
    best_score = None
    best_t = None
    for i, c in enumerate(proto['cles']):
        kb = _cle(c)
        s = _score(proto, kb)
        t = proto['tick'].get(kb, 0)
        if best_i is None or s < best_score or (s == best_score and t < best_t):
            best_i = i
            best_score = s
            best_t = t
    return best_i


def _evincer(proto, idx):
    kb = _cle(proto['cles'][idx])
    del proto['cles'][idx]
    del proto['valeurs'][idx]
    proto['freq'].pop(kb, None)
    proto['tick'].pop(kb, None)


def _iterer_exemples(exemples):
    if isinstance(exemples, tuple) and len(exemples) == 2:
        xa = np.asarray(exemples[0])
        ya = np.asarray(exemples[1])
        if xa.ndim == 2 and ya.ndim == 2 and xa.shape[0] == ya.shape[0]:
            return [(xa[i], ya[i]) for i in range(xa.shape[0])]
        if xa.ndim == 1 and ya.ndim == 1:
            return [(xa, ya)]
    return [(np.asarray(e[0]), np.asarray(e[1])) for e in exemples]


def apprendre(proto, exemples, rng):
    for entree, sortie in _iterer_exemples(exemples):
        entree = np.asarray(entree, dtype=np.float64).reshape(-1)
        sortie = np.asarray(sortie).reshape(-1)
        proto['tick_courant'] += 1
        idx = _trouver(proto, entree)
        if idx is not None:
            proto['valeurs'][idx] = sortie
            kb = _cle(entree)
            proto['freq'][kb] = proto['freq'].get(kb, 0) + 1
            proto['tick'][kb] = proto['tick_courant']
        else:
            if len(proto['cles']) >= proto['capacite']:
                idx = _choisir_eviction(proto)
                _evincer(proto, idx)
                proto['n_evictions'] += 1
            kb = _cle(entree)
            proto['cles'].append(entree)
            proto['valeurs'].append(sortie)
            proto['freq'][kb] = 0
            proto['tick'][kb] = proto['tick_courant']


def repondre(proto, entree):
    if not proto['cles']:
        return np.zeros(int(proto['dim_sortie']))
    entree = np.asarray(entree, dtype=np.float64).reshape(-1)
    best_i = 0
    best_d = np.inf
    for i, c in enumerate(proto['cles']):
        d = float(np.linalg.norm(np.asarray(c, dtype=np.float64) - entree))
        if d < best_d:
            best_d = d
            best_i = i
    return proto['valeurs'][best_i].copy()


def etat_vers(proto):
    n = len(proto['cles'])
    dim_e = int(proto['dim_entree'])
    dim_s = int(proto['dim_sortie'])
    if n > 0:
        cles = np.array([np.asarray(c, dtype=np.float64).reshape(-1) for c in proto['cles']])
        valeurs = np.array([np.asarray(v).reshape(-1) for v in proto['valeurs']])
    else:
        cles = np.zeros((0, dim_e), dtype=np.float64)
        valeurs = np.zeros((0, dim_s))
    freq = np.zeros(n, dtype=np.int64)
    tick = np.zeros(n, dtype=np.int64)
    for i in range(n):
        kb = _cle(proto['cles'][i])
        freq[i] = proto['freq'].get(kb, 0)
        tick[i] = proto['tick'].get(kb, 0)
    return {
        'cles': cles,
        'valeurs': valeurs,
        'freq': freq,
        'tick': tick,
        'tick_courant': np.array([proto['tick_courant']], dtype=np.int64),
        'n_evictions': np.array([proto['n_evictions']], dtype=np.int64),
        'n_cles_table': np.array([n], dtype=np.int64),
        'dim_entree': np.array([dim_e], dtype=np.int64),
        'dim_sortie': np.array([dim_s], dtype=np.int64),
        'capacite': np.array([int(proto['capacite'])], dtype=np.int64),
    }


def etat_depuis(etat):
    cles = etat['cles']
    valeurs = etat['valeurs']
    freq = etat['freq']
    tick = etat['tick']
    proto = {
        'dim_entree': int(np.asarray(etat['dim_entree']).reshape(-1)[0]),
        'dim_sortie': int(np.asarray(etat['dim_sortie']).reshape(-1)[0]),
        'capacite': int(np.asarray(etat['capacite']).reshape(-1)[0]),
        'cles': [cles[i].copy() for i in range(len(cles))],
        'valeurs': [valeurs[i].copy() for i in range(len(valeurs))],
        'freq': {},
        'tick': {},
        'tick_courant': int(np.asarray(etat['tick_courant']).reshape(-1)[0]),
        'n_evictions': int(np.asarray(etat['n_evictions']).reshape(-1)[0]),
    }
    for i in range(len(proto['cles'])):
        kb = _cle(proto['cles'][i])
        proto['freq'][kb] = int(freq[i])
        proto['tick'][kb] = int(tick[i])
    return proto
