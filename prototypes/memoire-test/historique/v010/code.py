import numpy as np

CAPACITE = 12
SEED_GELE_PUBLIQUE = 777
N_GELES = 12
NB_BITS_BRUIT = 5
MAX_ITER_RAPPEL = 20


def _maj_hebb(W, motif, signe):
    contrib = np.outer(motif, motif)
    np.fill_diagonal(contrib, 0.0)
    return W + signe * contrib


def _rejeu(proto):
    W = np.zeros((proto['dim_entree'], proto['dim_entree']), dtype=np.float64)
    for m in proto['motifs']:
        contrib = np.outer(m, m)
        np.fill_diagonal(contrib, 0.0)
        W += contrib
    return W


def creer(dim_entree, dim_sortie):
    proto = {}
    proto['dim_entree'] = int(dim_entree)
    proto['dim_sortie'] = int(dim_sortie)
    proto['capacite'] = CAPACITE
    proto['W'] = np.zeros((int(dim_entree), int(dim_entree)), dtype=np.float64)
    proto['motifs'] = np.zeros((0, int(dim_entree)), dtype=np.int8)
    rng_gele = np.random.default_rng(SEED_GELE_PUBLIQUE)
    proto['motifs_geles'] = (
        rng_gele.integers(0, 2, size=(N_GELES, int(dim_entree))) * 2 - 1
    ).astype(np.int8)
    proto['rappel_jeu_gele'] = 0.0
    return proto


def apprendre(proto, exemples, rng):
    arr = np.asarray(exemples)
    if arr.ndim == 1:
        arr = arr.reshape(1, -1)
    for m in arr:
        motif = np.asarray(m, dtype=np.int8).reshape(-1).copy()
        if proto['motifs'].shape[0] >= proto['capacite']:
            proto['motifs'] = proto['motifs'][1:]
        proto['motifs'] = np.vstack([proto['motifs'], motif[None, :]])
    proto['W'] = _rejeu(proto)
    proto['rappel_jeu_gele'] = rappel_gele(proto, rng)


def repondre(proto, entree):
    x = np.asarray(entree, dtype=np.int8).reshape(-1).copy()
    for _ in range(MAX_ITER_RAPPEL):
        y = np.sign(proto['W'] @ x.astype(np.float64))
        y = np.where(y == 0.0, x, y).astype(np.int8)
        if np.array_equal(y, x):
            break
        x = y
    return x


def rappel_gele(proto, rng):
    n_geles = proto['motifs_geles'].shape[0]
    if n_geles == 0:
        return 0.0
    bon = 0
    dim = proto['dim_entree']
    for i in range(n_geles):
        motif = proto['motifs_geles'][i]
        bruite = motif.copy()
        idx = rng.choice(dim, size=NB_BITS_BRUIT, replace=False)
        bruite[idx] = -bruite[idx]
        sortie = repondre(proto, bruite)
        if np.array_equal(sortie, motif):
            bon += 1
    return bon / n_geles


def etat_vers(proto):
    etat = {}
    etat['dim_entree'] = np.array([proto['dim_entree']], dtype=np.int64)
    etat['dim_sortie'] = np.array([proto['dim_sortie']], dtype=np.int64)
    etat['W'] = np.asarray(proto['W'], dtype=np.float64)
    etat['motifs'] = np.asarray(proto['motifs'], dtype=np.int8)
    etat['rappel_jeu_gele'] = float(proto['rappel_jeu_gele'])
    etat['motifs_geles_liste'] = proto['motifs_geles'].astype(np.int8).reshape(-1).tolist()
    return etat


def etat_depuis(etat):
    proto = {}
    proto['dim_entree'] = int(np.asarray(etat['dim_entree']).reshape(-1)[0])
    proto['dim_sortie'] = int(np.asarray(etat['dim_sortie']).reshape(-1)[0])
    proto['capacite'] = CAPACITE
    proto['W'] = np.asarray(etat['W'], dtype=np.float64)
    proto['motifs'] = np.asarray(etat['motifs'], dtype=np.int8)
    liste = np.asarray(etat['motifs_geles_liste'], dtype=np.int8).reshape(-1)
    proto['motifs_geles'] = liste.reshape(N_GELES, proto['dim_entree'])
    proto['rappel_jeu_gele'] = float(etat['rappel_jeu_gele'])
    return proto
