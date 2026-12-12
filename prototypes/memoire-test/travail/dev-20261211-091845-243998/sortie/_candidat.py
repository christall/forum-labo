"""memoire-test — v004 — éviction hybride (récence normalisée + lambda * fréquence âgée).

Prototype candidat : table bornée de `CAPACITE` paires (entrée, cible).
Chaque entrée porte `t_last` (étape de dernière écriture) et `f` (fréquence âgée,
décroissance `GAMMA` par étape). À saturation, on évince l'entrée de score
minimal `récence + lambda * f`, avec `récence = exp(-(t_courant - t_last) / TAU)`.

Deux valeurs de lambda sont exécutées dans le même run : deux tables
indépendantes (LAMBDA_LENT et LAMBDA_RAPIDE), alimentées par les mêmes exemples
et le même rng. `repondre` cherche la meilleure correspondance (distance de
Hamming minimale) sur l'union des deux tables.

Interface canonique : creer / apprendre / repondre / etat_vers / etat_depuis.
numpy uniquement, aucune lecture/écriture de fichier, pas de réseau.
"""

import numpy as np

LAMBDA_LENT = 0.25
LAMBDA_RAPIDE = 4.0
GAMMA = 0.7
TAU = 2.0
CAPACITE = 12


def _nouvelle_table(dim_entree, dim_sortie):
    return {
        'entrees': np.zeros((CAPACITE, dim_entree), dtype=np.float64),
        'cibles': np.zeros((CAPACITE, dim_sortie), dtype=np.float64),
        't_last': np.full(CAPACITE, -1, dtype=np.int64),
        'f': np.zeros(CAPACITE, dtype=np.float64),
        'occupees': np.zeros(CAPACITE, dtype=bool),
        'n_evictions': 0,
    }


def creer(dim_entree, dim_sortie):
    """Construit un proto avec deux tables indépendantes (lambda lent / rapide)."""
    return {
        'dim_entree': int(dim_entree),
        'dim_sortie': int(dim_sortie),
        'capacite': CAPACITE,
        'lambdas': np.array([LAMBDA_LENT, LAMBDA_RAPIDE], dtype=np.float64),
        'gamma_utilise': float(GAMMA),
        'tau_utilise': float(TAU),
        'etape_courante': 0,
        'n_evictions_cumulees': 0,
        'compteurs_distincts_avant': [],
        'compteurs_distincts_apres': [],
        'tables': [
            _nouvelle_table(dim_entree, dim_sortie),
            _nouvelle_table(dim_entree, dim_sortie),
        ],
    }


def _decoder_exemples(exemples):
    if isinstance(exemples, dict):
        items = list(exemples.items())
    else:
        items = list(exemples)
    out = []
    for it in items:
        if isinstance(it, dict):
            e = it.get('entree', it.get('entrees', it.get('x')))
            c = it.get('cible', it.get('cibles', it.get('y', it.get('sortie'))))
            if e is None:
                continue
            if c is None:
                c = e
            out.append((np.asarray(e, dtype=np.float64).reshape(-1),
                        np.asarray(c, dtype=np.float64).reshape(-1)))
            continue
        if isinstance(it, (tuple, list)) and len(it) == 2:
            e = np.asarray(it[0], dtype=np.float64)
            c = np.asarray(it[1], dtype=np.float64)
            if e.ndim >= 1 and c.ndim >= 1:
                out.append((e.reshape(-1), c.reshape(-1)))
                continue
        a = np.asarray(it, dtype=np.float64)
        if a.ndim >= 1:
            out.append((a.reshape(-1), a.reshape(-1)))
    return out


def _ecrire(proto, table, lam, entree, cible, t_courant):
    occ = table['occupees']
    if np.any(occ):
        match = occ & np.all(table['entrees'] == entree, axis=1)
        if np.any(match):
            idx = int(np.flatnonzero(match)[0])
            table['f'][idx] = GAMMA * table['f'][idx] + 1.0
            table['t_last'][idx] = t_courant
            table['cibles'][idx] = cible
            return

    if int(np.sum(occ)) < proto['capacite']:
        idx = int(np.flatnonzero(~occ)[0])
        table['entrees'][idx] = entree
        table['cibles'][idx] = cible
        table['f'][idx] = 1.0
        table['t_last'][idx] = t_courant
        table['occupees'][idx] = True
        return

    occ_idx = np.flatnonzero(occ)
    ages = t_courant - table['t_last'][occ_idx]
    recence = np.exp(-ages.astype(np.float64) / TAU)
    scores = recence + lam * table['f'][occ_idx]

    proto['compteurs_distincts_avant'].append(
        int(np.unique(table['f'][occ_idx]).size))
    victime = occ_idx[int(np.argmin(scores))]

    table['entrees'][victime] = entree
    table['cibles'][victime] = cible
    table['f'][victime] = 1.0
    table['t_last'][victime] = t_courant

    proto['compteurs_distincts_apres'].append(
        int(np.unique(table['f'][occ_idx]).size))
    table['n_evictions'] += 1
    proto['n_evictions_cumulees'] += 1


def apprendre(proto, exemples, rng):
    """Un pas d'apprentissage : décroissance GAMMA, puis écritures dans les deux tables."""
    proto['etape_courante'] += 1
    t_courant = proto['etape_courante']

    for table in proto['tables']:
        table['f'] = GAMMA * table['f']

    for entree, cible in _decoder_exemples(exemples):
        for k, table in enumerate(proto['tables']):
            _ecrire(proto, table, proto['lambdas'][k], entree, cible, t_courant)


def repondre(proto, entree):
    """Meilleure correspondance (distance de Hamming minimale) sur l'union des tables."""
    entree = np.asarray(entree, dtype=np.float64).reshape(-1)
    best = None
    for table in proto['tables']:
        if not np.any(table['occupees']):
            continue
        for i in np.flatnonzero(table['occupees']):
            d = int(np.sum(table['entrees'][i] != entree))
            if best is None or d < best[0]:
                best = (d, table['cibles'][i].copy())
    if best is None:
        return np.zeros(proto['dim_sortie'], dtype=np.float64)
    return best[1]


def etat_vers(proto):
    """Sérialise l'état en dict de ndarray / scalaires."""
    tables = proto['tables']
    return {
        'dim_entree': int(proto['dim_entree']),
        'dim_sortie': int(proto['dim_sortie']),
        'capacite': int(proto['capacite']),
        'lambda_utilise': np.asarray(proto['lambdas'], dtype=np.float64),
        'gamma_utilise': float(proto['gamma_utilise']),
        'tau_utilise': float(proto['tau_utilise']),
        'etape_courante': int(proto['etape_courante']),
        'n_evictions_cumulees': int(proto['n_evictions_cumulees']),
        're_ecritures_par_motif': np.concatenate([t['f'] for t in tables]),
        'compteurs_distincts_avant': np.asarray(
            proto['compteurs_distincts_avant'], dtype=np.int64),
        'compteurs_distincts_apres': np.asarray(
            proto['compteurs_distincts_apres'], dtype=np.int64),
        'entrees': np.stack([t['entrees'] for t in tables]),
        'cibles': np.stack([t['cibles'] for t in tables]),
        't_last': np.stack([t['t_last'] for t in tables]),
        'f': np.stack([t['f'] for t in tables]),
        'occupees': np.stack([t['occupees'] for t in tables]),
        'n_evictions_par_table': np.asarray(
            [t['n_evictions'] for t in tables], dtype=np.int64),
    }


def etat_depuis(etat):
    """Reconstruit un proto fonctionnel depuis l'état sérialisé."""
    tables = []
    n_tables = int(etat['entrees'].shape[0])
    for k in range(n_tables):
        tables.append({
            'entrees': np.asarray(etat['entrees'][k], dtype=np.float64),
            'cibles': np.asarray(etat['cibles'][k], dtype=np.float64),
            't_last': np.asarray(etat['t_last'][k], dtype=np.int64),
            'f': np.asarray(etat['f'][k], dtype=np.float64),
            'occupees': np.asarray(etat['occupees'][k], dtype=bool),
            'n_evictions': int(etat['n_evictions_par_table'][k]),
        })
    return {
        'dim_entree': int(etat['dim_entree']),
        'dim_sortie': int(etat['dim_sortie']),
        'capacite': int(etat['capacite']),
        'lambdas': np.asarray(etat['lambda_utilise'], dtype=np.float64),
        'gamma_utilise': float(etat['gamma_utilise']),
        'tau_utilise': float(etat['tau_utilise']),
        'etape_courante': int(etat['etape_courante']),
        'n_evictions_cumulees': int(etat['n_evictions_cumulees']),
        'compteurs_distincts_avant': list(np.asarray(
            etat['compteurs_distincts_avant']).ravel()),
        'compteurs_distincts_apres': list(np.asarray(
            etat['compteurs_distincts_apres']).ravel()),
        'tables': tables,
    }


if __name__ == "__main__":
    pass
