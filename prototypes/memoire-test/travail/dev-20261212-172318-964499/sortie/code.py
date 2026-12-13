import numpy as np


def creer(dim_entree, dim_sortie):
    """Cree un proto (memoire associative 1-PPV) vide."""
    dim_entree = int(dim_entree)
    dim_sortie = int(dim_sortie)
    capacite = dim_entree
    return {
        'dim_entree': np.array([dim_entree], dtype=np.int64),
        'dim_sortie': np.array([dim_sortie], dtype=np.int64),
        'capacite': np.array([capacite], dtype=np.int64),
        'motifs': np.zeros((0, dim_entree)),
    }


def apprendre(proto, exemples, rng):
    """Memorise les motifs de la tache courante (FIFO, eviction du plus ancien)."""
    ex = np.asarray(exemples)
    if ex.ndim == 1:
        ex = ex.reshape(1, -1)
    ex = ex.astype(float)
    cap = int(proto['capacite'][0])
    motifs = proto['motifs']
    for ligne in ex:
        ligne = ligne.reshape(1, -1)
        if motifs.shape[0] >= cap:
            motifs = motifs[1:]
        motifs = np.vstack([motifs, ligne])
    proto['motifs'] = motifs
    return proto


def repondre(proto, entree):
    """Regle 1-PPV : renvoie le motif stocke le plus proche de l'entree."""
    motifs = proto['motifs']
    e = np.asarray(entree).astype(float)
    if motifs.shape[0] == 0:
        return e.copy()
    dist = np.sum((motifs - e) ** 2, axis=1)
    i = int(np.argmin(dist))
    return np.asarray(motifs[i]).copy()


def etat_vers(proto):
    """Serialise l'etat du proto en dict de ndarray."""
    return {k: np.array(v, copy=True) for k, v in proto.items()}


def etat_depuis(etat):
    """Reconstruit un proto depuis un etat serialise."""
    return {k: np.array(v, copy=True) for k, v in etat.items()}


def _bruiter(m, rng, bruit_bits):
    x = np.asarray(m).astype(float).copy()
    d = x.size
    nb = min(int(bruit_bits), d)
    if nb > 0:
        idx = rng.choice(d, size=nb, replace=False)
        x[idx] = 1.0 - x[idx]
    return x


def retention_fixe(proto, motifs_par_tache, graine, bruit_bits=2):
    """Mesure de retention a denominateur fixe, pure et reproductible.

    Pour chaque tache k et chaque motif m : bruite m (bruit_bits bits) avec un
    RNG local reproductible, rappelle via la regle 1-PPV, et compare la
    reponse au motif original (egalite exacte de tableaux). Le denominateur est
    la somme des tailles des taches fournies, independant de l'etape courante.
    """
    n_motifs_par_tache = [int(len(mots)) for mots in motifs_par_tache]
    denominateur = int(sum(n_motifs_par_tache))
    par_tache = []
    total_correct = 0
    for k, motifs in enumerate(motifs_par_tache):
        rng = np.random.default_rng([int(graine), int(k), 7])
        nk = len(motifs)
        correct = 0
        for m in motifs:
            m_bruite = _bruiter(m, rng, bruit_bits)
            rep = repondre(proto, m_bruite)
            if np.array_equal(np.asarray(rep), np.asarray(m)):
                correct += 1
        total_correct += correct
        par_tache.append(correct / nk if nk > 0 else 0.0)
    retention = total_correct / denominateur if denominateur > 0 else 0.0
    return {
        'retention_fixe': float(retention),
        'denominateur': denominateur,
        'par_tache': par_tache,
        'graine': graine,
        'bruit_bits': bruit_bits,
        'n_motifs_par_tache': n_motifs_par_tache,
    }
