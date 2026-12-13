# -*- coding: utf-8 -*-
"""
Candidat : instrumentation interne de rétention à DÉNOMINATEUR FIXE par tâche.

Référence : v007 (interface canonique creer/apprendre/repondre/etat_vers/etat_depuis
STRICTEMENT conservée, aucune signature modifiée).

NOTE DE RECONSTRUCTION (v007 non lisible dans le fichier de contexte) :
La règle d'apprentissage est reproduite d'après la documentation (v003 / p002) :
  - mémoire associative à clés (récupération = plus proche voisin par distance de
    Hamming) ;
  - capacité bornée `capacite` (p002 : 12) ;
  - ÉVICTION PAR FRÉQUENCE DE RÉ-ÉCRITURE (cf. v003) : quand la mémoire est pleine,
    la clé la moins fréquemment ré-écrite est évincée ; en cas d'égalité, la plus
    ancienne (indice le plus faible) est évincée (choix déterministe, déclaré ici).
    La fréquence s'incrémente lorsqu'une clé déjà présente est re-présentée
    (ré-écriture). Dans le protocole p002, chaque tâche présente des motifs
    distincts une seule fois, donc fréquence ~1 et l'éviction se réduit à un
    ordre FIFO (plus ancienne d'abord).
  - `repondre` sur mémoire vide renvoie le vecteur nul (contrôle I4-iii : le
    plafond vierge vaut alors 0, attestant que la mémoire n'a rien pré-appris).
  - « rejeu » (replay) : dans cette reconstruction à clés, la récupération est un
    simple lookup exact, donc aucun rejeu de poids n'est nécessaire ; la dynamique
    d'apprentissage n'est PAS modifiée (même capacité, même règle d'éviction,
    même rejeu).

La rétention interne est une OBSERVATION : elle n'est jamais un signal
d'apprentissage. Les métriques publiées (préfixes `ret_int_`, `plafond_`, `hash_`,
`n_cles_etape`, `cout_etape`) sont stockées dans proto['metriques'] (liste par
étape) et dans la variable globale METRIQUES (aplati), pour que le runner puisse
les écrire dans metrics.json. Le code ne lit/écrit AUCUN fichier (le runner gère
fichiers et état). numpy uniquement, pas d'argparse, pas de réseau.
"""

import os
import hashlib

import numpy as np


# ---------------------------------------------------------------------------
# Paramètres d'environnement (lus au moment de creer, jamais codés en dur)
# ---------------------------------------------------------------------------
def _env_int(nom, defaut):
    v = os.environ.get(nom)
    if v is None:
        return defaut
    try:
        return int(v)
    except (TypeError, ValueError):
        return defaut


# Métriques internes aplaties, publiées pour le runner (metrics.json).
METRIQUES = {}


def _publier(nom, valeur):
    """Enregistre une métrique interne pour publication (scalaire ou chaîne)."""
    METRIQUES[nom] = valeur


# ---------------------------------------------------------------------------
# Génération déterministe des ensembles de test GELÉS
# ---------------------------------------------------------------------------
def _generer_brut(graine, j, n_motifs, dim):
    """Motifs BRUTS de la tâche j : rng indépendant graine*1000 + j."""
    rng = np.random.default_rng(graine * 1000 + j)
    return rng.integers(0, 2, size=(n_motifs, dim)).astype(np.float64)


def _generer_bruite(brut, graine, j, bruit_bits, dim):
    """Motifs BRUITÉS : bruit tiré UNE SEULE FOIS (rng graine*1000+500+j) et
    réutilisé à toutes les étapes (jamais ré-échantillonné — cf. R304)."""
    rng = np.random.default_rng(graine * 1000 + 500 + j)
    bruite = brut.copy()
    for i in range(bruite.shape[0]):
        pos = rng.choice(dim, size=bruit_bits, replace=False)
        bruite[i, pos] = 1.0 - bruite[i, pos]
    return bruite


# ---------------------------------------------------------------------------
# Hashs (attestation)
# ---------------------------------------------------------------------------
def _hash_ndarrays(etat):
    h = hashlib.sha256()
    for k in sorted(etat.keys()):
        h.update(k.encode('utf-8'))
        v = etat[k]
        if isinstance(v, np.ndarray):
            h.update(np.ascontiguousarray(v).tobytes())
        else:
            h.update(repr(v).encode('utf-8'))
    return h.hexdigest()


def _hash_test(proto):
    h = hashlib.sha256()
    for j in range(1, proto['n_taches'] + 1):
        h.update(('brut%d' % j).encode('utf-8'))
        h.update(np.ascontiguousarray(proto['tests_brut'][j]).tobytes())
        h.update(('bruite%d' % j).encode('utf-8'))
        h.update(np.ascontiguousarray(proto['tests_bruite'][j]).tobytes())
    return h.hexdigest()


# ---------------------------------------------------------------------------
# Interface canonique
# ---------------------------------------------------------------------------
def creer(dim_entree, dim_sortie):
    graine = _env_int('MEMOIRE_TEST_GRAINE', 0)
    n_taches = _env_int('MEMOIRE_TEST_N_TACHES', 6)
    bruit_bits = _env_int('MEMOIRE_TEST_BRUIT_BITS', 2)
    capacite = _env_int('MEMOIRE_TEST_CAPACITE', 12)
    motifs_par_tache = _env_int('MEMOIRE_TEST_MOTIFS_PAR_TACHE', 4)
    dim = int(dim_entree) if dim_entree else _env_int('MEMOIRE_TEST_DIM', 32)

    proto = {
        'dim': dim,
        'capacite': capacite,
        'graine': graine,
        'n_taches': n_taches,
        'bruit_bits': bruit_bits,
        'motifs_par_tache': motifs_par_tache,
        'cles': np.zeros((0, dim), dtype=np.float64),
        'freq': np.zeros((0,), dtype=np.float64),
        'n_cles': 0,
        'cout': 0,
        'etape': 0,
        'metriques': [],
        'tests_brut': {},
        'tests_bruite': {},
    }

    # Ensembles de test GELÉS par graine et par tâche (tirés UNE SEULE FOIS).
    for j in range(1, n_taches + 1):
        brut = _generer_brut(graine, j, motifs_par_tache, dim)
        proto['tests_brut'][j] = brut
        proto['tests_bruite'][j] = _generer_bruite(brut, graine, j, bruit_bits, dim)

    # Contrôle I4-iii : plafond vierge (exactitude de repondre sur l'état VIERGE).
    for j in range(1, n_taches + 1):
        _publier('plafond_vierge_brut_tache%d' % j,
                 _exactitude(proto, proto['tests_brut'][j], proto['tests_brut'][j]))
        _publier('plafond_vierge_bruite_tache%d' % j,
                 _exactitude(proto, proto['tests_bruite'][j], proto['tests_brut'][j]))

    # Attestation de non-ré-échantillonnage de l'ensemble de test.
    _publier('hash_test_fige', _hash_test(proto))

    # Identité de l'ensemble (déclarée dans chaque enregistrement).
    _publier('graine', float(graine))
    _publier('bruit_bits', float(bruit_bits))
    _publier('motifs_par_tache', float(motifs_par_tache))
    _publier('n_exemples_evalues', float(motifs_par_tache))
    _publier('version_test_brut', 'brut')
    _publier('version_test_bruitee', 'bruitee')

    return proto


def _extraire_motifs(exemples, dim):
    """Normalise le conteneur d'exemples vers une liste de motifs 1D."""
    if isinstance(exemples, dict):
        for k in ('motifs', 'entrees', 'x', 'patterns', 'exemples', 'inputs'):
            if k in exemples:
                exemples = exemples[k]
                break
    if isinstance(exemples, np.ndarray):
        if exemples.ndim == 1:
            return [exemples]
        return [exemples[i] for i in range(exemples.shape[0])]
    return list(exemples)


def _inserer(proto, m):
    """Stockage d'un motif (règle v007 conservée : fréquence de ré-écriture)."""
    cles = proto['cles']
    n = cles.shape[0]
    if n > 0:
        eg = np.all(cles == m, axis=1)
        if np.any(eg):
            idx = int(np.argmax(eg))
            proto['freq'][idx] += 1.0  # ré-écriture : fréquence++
            proto['cout'] += 1
            return
    if n >= proto['capacite']:
        # Éviction par fréquence de ré-écriture (v003) ; égalité -> plus ancien.
        i_ev = int(np.argmin(proto['freq']))
        cles = np.delete(cles, i_ev, axis=0)
        freq = np.delete(proto['freq'], i_ev)
    else:
        freq = proto['freq']
    proto['cles'] = np.vstack([cles, m])
    proto['freq'] = np.append(freq, 1.0)
    proto['n_cles'] = proto['cles'].shape[0]
    proto['cout'] += 1


def apprendre(proto, exemples, rng):
    # NOTE : l'apprentissage est déterministe dans cette reconstruction ; `rng`
    # est accepté pour compatibilité d'interface mais non utilisé (aucun tirage
    # aléatoire dans l'éviction/le rejeu). La dynamique v007 est inchangée.
    proto['etape'] += 1
    t = proto['etape']

    for m in _extraire_motifs(exemples, proto['dim']):
        _inserer(proto, np.asarray(m, dtype=np.float64).reshape(-1))

    # --- Instrumentation (observation pure, jamais signal d'apprentissage) ---
    _mesurer_etape(proto, t)
    return proto


def repondre(proto, entree):
    e = np.asarray(entree, dtype=np.float64).reshape(-1)
    cles = proto['cles']
    if cles.shape[0] == 0:
        return np.zeros_like(e)
    dists = np.sum(cles != e, axis=1)
    i = int(np.argmin(dists))
    return cles[i].copy()


def etat_vers(proto):
    """Sérialise l'état (dict de ndarray), y compris les ensembles de test gelés."""
    out = {}
    for k in ('dim', 'capacite', 'graine', 'n_taches', 'bruit_bits',
              'motifs_par_tache', 'n_cles', 'cout', 'etape'):
        out[k] = np.asarray(proto[k])
    out['cles'] = np.asarray(proto['cles'])
    out['freq'] = np.asarray(proto['freq'])
    for j in range(1, proto['n_taches'] + 1):
        out['tests_brut_tache%d' % j] = np.asarray(proto['tests_brut'][j])
        out['tests_bruite_tache%d' % j] = np.asarray(proto['tests_bruite'][j])
    return out


def etat_depuis(etat):
    """Reconstruit le proto depuis l'état sérialisé (restitue les tests à l'identique)."""
    dim = int(etat['dim'])
    n_taches = int(etat['n_taches'])
    proto = {
        'dim': dim,
        'capacite': int(etat['capacite']),
        'graine': int(etat['graine']),
        'n_taches': n_taches,
        'bruit_bits': int(etat['bruit_bits']),
        'motifs_par_tache': int(etat['motifs_par_tache']),
        'cles': np.asarray(etat['cles'], dtype=np.float64),
        'freq': np.asarray(etat['freq'], dtype=np.float64),
        'n_cles': int(etat['n_cles']),
        'cout': int(etat['cout']),
        'etape': int(etat['etape']),
        'metriques': [],
        'tests_brut': {},
        'tests_bruite': {},
    }
    for j in range(1, n_taches + 1):
        proto['tests_brut'][j] = np.asarray(etat['tests_brut_tache%d' % j], dtype=np.float64)
        proto['tests_bruite'][j] = np.asarray(etat['tests_bruite_tache%d' % j], dtype=np.float64)
    return proto


# ---------------------------------------------------------------------------
# Instrumentation interne (dénominateur fixe par tâche)
# ---------------------------------------------------------------------------
def _exactitude(proto, entrees, cibles):
    """Fraction des motifs exactement rappelés (dénominateur = nombre de motifs)."""
    n = entrees.shape[0]
    ok = 0
    for i in range(n):
        if np.array_equal(repondre(proto, entrees[i]), cibles[i]):
            ok += 1
    return ok / n


def _mesurer_etape(proto, t):
    rec = {}
    brut_sum = 0.0
    bruite_sum = 0.0
    n_prev = 0
    for j in range(1, t):  # j = 1 .. t-1 (tâches déjà apprises)
        brut = proto['tests_brut'][j]
        bruite = proto['tests_bruite'][j]
        acc_b = _exactitude(proto, brut, brut)
        acc_n = _exactitude(proto, bruite, brut)
        rec['ret_int_brut_tache%d_etape%d' % (j, t)] = acc_b
        rec['ret_int_bruite_tache%d_etape%d' % (j, t)] = acc_n
        brut_sum += acc_b
        bruite_sum += acc_n
        n_prev += 1
    if n_prev > 0:
        rec['ret_int_moy_brut_etape%d' % t] = brut_sum / n_prev
        rec['ret_int_moy_bruite_etape%d' % t] = bruite_sum / n_prev
    # Tâche 1 suivie (t = 2..5), dénominateur 4, brut et bruité.
    if 2 <= t <= 5:
        b1 = proto['tests_brut'][1]
        n1 = proto['tests_bruite'][1]
        rec['ret_int_tache1_etape%d' % t] = _exactitude(proto, b1, b1)
        rec['ret_int_tache1_bruite_etape%d' % t] = _exactitude(proto, n1, b1)
    # n_cles et cout joints à chaque mesure.
    rec['n_cles_etape%d' % t] = float(proto['n_cles'])
    rec['cout_etape%d' % t] = float(proto['cout'])

    proto['metriques'].append(rec)
    for k, v in rec.items():
        _publier(k, v)

    # Round-trip etat_depuis(etat_vers(p)) APRÈS apprentissage (n_cles > 0 exigé).
    if proto['n_cles'] > 0:
        _verifier_roundtrip(proto)


def _verifier_roundtrip(proto):
    etat = etat_vers(proto)
    hash_avant = _hash_ndarrays(etat)
    p2 = etat_depuis(etat)
    hash_apres = _hash_ndarrays(etat_vers(p2))
    _publier('hash_p2_avant', hash_avant)
    _publier('hash_p2_apres', hash_apres)
    _publier('n_cles_rechargees', float(p2['n_cles']))
    c1 = proto['cles']
    c2 = p2['cles']
    n1 = c1.shape[0]
    n2 = c2.shape[0]
    desaccord = 0.0
    for i in range(min(n1, n2)):
        desaccord += float(np.sum(c1[i] != c2[i]))
    desaccord += abs(n1 - n2) * proto['dim']
    _publier('desaccord_p2_p2prime_par_motif', desaccord)
