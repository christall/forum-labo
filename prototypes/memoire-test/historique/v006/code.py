import numpy as np

CAPACITE_RESERVE = 6
CAPACITE_POOL = 6

if '_labo' not in globals():
    try:
        import _labo
    except Exception:
        _labo = None


def _cible_cle(cible):
    return np.asarray(cible).tobytes()


def _empiler(liste, dim):
    if len(liste) == 0:
        return np.zeros((0, dim), dtype=np.float64)
    return np.vstack([np.array(x, dtype=np.float64, copy=True).reshape(dim) for x in liste])


def _liste_depuis(arr, dim):
    a = np.asarray(arr, dtype=np.float64)
    if a.size == 0:
        return []
    if a.ndim == 1:
        a = a.reshape(-1, dim)
    return [a[i].reshape(dim) for i in range(a.shape[0])]


def _decouper_exemples(exemples):
    if isinstance(exemples, (tuple, list)) and len(exemples) == 2:
        a0 = np.asarray(exemples[0])
        b1 = np.asarray(exemples[1])
        if a0.ndim == 2 and b1.ndim >= 1 and a0.shape[0] == b1.shape[0]:
            n = a0.shape[0]
            return [a0[i] for i in range(n)], [b1[i] for i in range(n)]
    entrees = []
    cibles = []
    for e in exemples:
        entrees.append(np.array(e[0], dtype=np.float64, copy=True).reshape(-1))
        cibles.append(np.array(e[1], dtype=np.float64, copy=True).reshape(-1))
    return entrees, cibles


def _inserer(cles, valeurs, cle, valeur, capacite):
    cles.insert(0, np.array(cle, dtype=np.float64, copy=True).reshape(-1))
    valeurs.insert(0, np.array(valeur, dtype=np.float64, copy=True).reshape(-1))
    if len(cles) > capacite:
        cles.pop()
        valeurs.pop()


def creer(dim_entree, dim_sortie):
    return {
        'dim_entree': int(dim_entree),
        'dim_sortie': int(dim_sortie),
        'tache_courante': 0,
        'reserve_cles': [],
        'reserve_valeurs': [],
        'pool_cles': [],
        'pool_valeurs': [],
        'cibles_tache1_keys': set(),
        'cibles_tache1_vecs': [],
        'seen_non_tache1': False,
        'rejeu_recu_tache1': 0,
        'rts_avant_rejeu': -1.0,
        'rts_avant_rejeu_calcule': False,
    }


def _retention_autocontrole(proto):
    cles = proto['reserve_cles']
    valeurs = proto['reserve_valeurs']
    n = len(cles)
    if n == 0:
        return 0.0
    ok = 0
    for cle, valeur in zip(cles, valeurs):
        if np.array_equal(repondre(proto, cle), valeur):
            ok += 1
    return ok / float(n)


def _cles_tache1_dans_pool(proto):
    n = 0
    for v in proto['pool_valeurs']:
        if _cible_cle(v) in proto['cibles_tache1_keys']:
            n += 1
    return n


def _journaliser_metriques(proto):
    if _labo is None:
        return
    f = getattr(_labo, 'metrique', None)
    if f is None:
        return
    metriques = {
        'capacite_totale_effective_fin': len(proto['reserve_cles']) + len(proto['pool_cles']),
        'cles_tache1_dans_pool': _cles_tache1_dans_pool(proto),
        'reserve_taille_effective': len(proto['reserve_cles']),
        'rejeu_recu_tache1': proto['rejeu_recu_tache1'],
        'rts_avant_rejeu': proto['rts_avant_rejeu'],
    }
    try:
        f(metriques)
    except TypeError:
        for nom, valeur in metriques.items():
            try:
                f(nom, valeur)
            except Exception:
                pass


def apprendre(proto, exemples, rng):
    entrees, cibles = _decouper_exemples(exemples)
    proto['tache_courante'] += 1

    if proto['tache_courante'] == 1:
        for cible in cibles:
            ck = _cible_cle(cible)
            if ck not in proto['cibles_tache1_keys']:
                proto['cibles_tache1_keys'].add(ck)
                proto['cibles_tache1_vecs'].append(
                    np.array(cible, dtype=np.float64, copy=True).reshape(-1))

    est_tache1 = [(_cible_cle(c) in proto['cibles_tache1_keys']) for c in cibles]

    if (not proto['rts_avant_rejeu_calcule']) and proto['seen_non_tache1'] and any(est_tache1):
        proto['rts_avant_rejeu'] = _retention_autocontrole(proto)
        proto['rts_avant_rejeu_calcule'] = True

    for entree, cible, t1 in zip(entrees, cibles, est_tache1):
        if t1:
            _inserer(proto['reserve_cles'], proto['reserve_valeurs'],
                     entree, cible, CAPACITE_RESERVE)
            if proto['seen_non_tache1']:
                proto['rejeu_recu_tache1'] += 1
        else:
            _inserer(proto['pool_cles'], proto['pool_valeurs'],
                     entree, cible, CAPACITE_POOL)
            proto['seen_non_tache1'] = True

    _journaliser_metriques(proto)
    return proto


def repondre(proto, entree):
    entree = np.asarray(entree, dtype=np.float64).reshape(-1)
    meilleure_valeur = None
    meilleure_dist = None
    for cles, valeurs in ((proto['reserve_cles'], proto['reserve_valeurs']),
                          (proto['pool_cles'], proto['pool_valeurs'])):
        for cle, valeur in zip(cles, valeurs):
            d = int(np.sum(cle != entree))
            if meilleure_dist is None or d < meilleure_dist:
                meilleure_dist = d
                meilleure_valeur = valeur
    if meilleure_valeur is None:
        return np.zeros(proto['dim_sortie'], dtype=np.float64)
    return np.array(meilleure_valeur, dtype=np.float64, copy=True)


def etat_vers(proto):
    dim_e = proto['dim_entree']
    dim_s = proto['dim_sortie']
    return {
        'dim_entree': np.array([dim_e]),
        'dim_sortie': np.array([dim_s]),
        'tache_courante': np.array([proto['tache_courante']]),
        'reserve_cles': _empiler(proto['reserve_cles'], dim_e),
        'reserve_valeurs': _empiler(proto['reserve_valeurs'], dim_s),
        'pool_cles': _empiler(proto['pool_cles'], dim_e),
        'pool_valeurs': _empiler(proto['pool_valeurs'], dim_s),
        'cibles_tache1': _empiler(proto['cibles_tache1_vecs'], dim_s),
        'seen_non_tache1': np.array([1 if proto['seen_non_tache1'] else 0]),
        'rejeu_recu_tache1': np.array([proto['rejeu_recu_tache1']]),
        'rts_avant_rejeu': np.array([proto['rts_avant_rejeu']]),
        'rts_avant_rejeu_calcule': np.array([1 if proto['rts_avant_rejeu_calcule'] else 0]),
    }


def etat_depuis(etat):
    dim_e = int(np.asarray(etat['dim_entree']).reshape(-1)[0])
    dim_s = int(np.asarray(etat['dim_sortie']).reshape(-1)[0])
    proto = {
        'dim_entree': dim_e,
        'dim_sortie': dim_s,
        'tache_courante': int(np.asarray(etat['tache_courante']).reshape(-1)[0]),
        'reserve_cles': _liste_depuis(etat['reserve_cles'], dim_e),
        'reserve_valeurs': _liste_depuis(etat['reserve_valeurs'], dim_s),
        'pool_cles': _liste_depuis(etat['pool_cles'], dim_e),
        'pool_valeurs': _liste_depuis(etat['pool_valeurs'], dim_s),
        'cibles_tache1_vecs': _liste_depuis(etat['cibles_tache1'], dim_s),
        'seen_non_tache1': bool(np.asarray(etat['seen_non_tache1']).reshape(-1)[0]),
        'rejeu_recu_tache1': int(np.asarray(etat['rejeu_recu_tache1']).reshape(-1)[0]),
        'rts_avant_rejeu': float(np.asarray(etat['rts_avant_rejeu']).reshape(-1)[0]),
        'rts_avant_rejeu_calcule': bool(np.asarray(etat['rts_avant_rejeu_calcule']).reshape(-1)[0]),
    }
    proto['cibles_tache1_keys'] = set(_cible_cle(v) for v in proto['cibles_tache1_vecs'])
    return proto
