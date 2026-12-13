# -*- coding: utf-8 -*-
"""
Memoire associative a rappel doux (Hopfield moderne, une iteration).

Interface canonique :
    creer(dim_entree, dim_sortie) -> proto
    apprendre(proto, exemples, rng) -> None
    repondre(proto, entree) -> ndarray (dim_sortie,)
    etat_vers(proto) -> dict[str, ndarray]
    etat_depuis(etat) -> proto

Principe : les motifs d'entree sont stockes tels quels dans une matrice
X (K x dim_entree), associes a une cible. Le rappel applique UNE seule
iteration de la regle d'attention softmax :

    xi_new = X^T . softmax(BETA . X . xi)

avec BETA = 2.0 (constante). La sortie est binarisee composante par
composante au seuil 0.5, puis mappee vers la cible du motif stocke le
plus proche (distance de Hamming) de cette sortie binaire.

Dependance : numpy uniquement.
"""

import numpy as np

# --- Constantes ---
CAPACITE = 12        # nombre maximal de motifs stockes
BETA = 2.0           # inverse de temperature du softmax (regle de rappel)
SEUIL_HAMMING = 1    # distance de Hamming sous laquelle un motif est deja stocke
CONVENTION_BITS = 0  # convention de bits des motifs : 0 => {0, 1}
SEUIL_BINAIRE = 0.5  # seuil de binarisation composante par composante


def _binariser(vec):
    """Convertit un vecteur reel vers la convention binaire {0, 1}."""
    return (np.asarray(vec, dtype=np.float64) >= SEUIL_BINAIRE).astype(np.float64)


def _decoder_exemple(ex):
    """Extrait (entree, cible) depuis un exemple (tuple/liste de 2 ou dict)."""
    if isinstance(ex, dict):
        entree = None
        for k in ("entree", "entrée", "x", "input"):
            if k in ex:
                entree = ex[k]
                break
        if entree is None and len(ex):
            entree = ex[next(iter(ex))]
        cible = None
        for k in ("cible", "sortie", "y", "target", "output"):
            if k in ex:
                cible = ex[k]
                break
        return entree, cible
    return ex[0], ex[1]


def creer(dim_entree, dim_sortie):
    """Cree un proto (etat mutable) pour une tache de dimension donnee."""
    return {
        "dim_entree": int(dim_entree),
        "dim_sortie": int(dim_sortie),
        "X": np.empty((0, int(dim_entree)), dtype=np.float64),
        "cibles": np.empty((0, int(dim_sortie)), dtype=np.float64),
        "entropies": [],  # entropies des poids d'attention, une par appel repondre
    }


def apprendre(proto, exemples, rng):
    """
    Ecriture additive : pour chaque exemple, si le motif d'entree n'est pas
    deja stocke (distance de Hamming min >= SEUIL_HAMMING), l'ajouter avec
    sa cible. Si la capacite est atteinte, remplacement FIFO (motif le plus
    ancien evince). rng est accepte pour compatibilite d'interface ; aucune
    composante aleatoire n'est requise par l'ecriture additive.
    """
    dim_entree = proto["dim_entree"]
    dim_sortie = proto["dim_sortie"]
    X = proto["X"]
    cibles = proto["cibles"]

    for ex in exemples:
        entree, cible = _decoder_exemple(ex)
        motif = np.asarray(entree, dtype=np.float64).reshape(-1)
        cible_v = np.asarray(cible, dtype=np.float64).reshape(-1)
        if motif.shape[0] != dim_entree:
            raise ValueError("taille d'entree incompatible dans apprendre")
        if cible_v.shape[0] != dim_sortie:
            raise ValueError("taille de cible incompatible dans apprendre")

        motif_bin = _binariser(motif)

        if X.shape[0] > 0:
            dist = np.sum(X != motif_bin, axis=1)
            if dist.min() < SEUIL_HAMMING:
                continue  # motif deja present, pas de doublon

        if X.shape[0] < CAPACITE:
            proto["X"] = np.vstack([X, motif_bin])
            proto["cibles"] = np.vstack([cibles, cible_v])
        else:
            # capacite atteinte : eviction FIFO du motif le plus ancien (ligne 0)
            proto["X"] = np.vstack([X[1:], motif_bin])
            proto["cibles"] = np.vstack([cibles[1:], cible_v])

        X = proto["X"]
        cibles = proto["cibles"]


def repondre(proto, entree):
    """
    Rappel en une iteration de la regle softmax sur les motifs stockes.
    Retourne la cible associee au motif stocke le plus proche de la sortie
    binarisee.
    """
    X = proto["X"]
    dim_sortie = proto["dim_sortie"]
    K = X.shape[0]

    if K == 0:
        proto["entropies"].append(0.0)
        return np.zeros(dim_sortie, dtype=np.float64)

    xi = np.asarray(entree, dtype=np.float64).reshape(-1)

    scores = X @ xi
    scores = scores - scores.max()  # stabilisation numerique du softmax
    a = np.exp(BETA * scores)
    a = a / a.sum()

    # entropie (nats) des poids d'attention effectivement appliques
    entropie = 0.0
    if a.size > 0:
        entropie = -float(np.sum(a[a > 0.0] * np.log(a[a > 0.0])))
    proto["entropies"].append(entropie)

    xi_new = X.T @ a  # combinaison convexe des motifs stockes (simplexe)

    sortie_bin = (xi_new >= SEUIL_BINAIRE).astype(np.float64)

    dist = np.sum(X != sortie_bin, axis=1)
    j = int(np.argmin(dist))

    return proto["cibles"][j].copy()


def etat_vers(proto):
    """Serialise l'etat courant et les controles de non-degenerescence."""
    X = proto["X"]
    K = X.shape[0]

    entropies = np.asarray(proto["entropies"], dtype=np.float64)
    entropie_moy = float(entropies.mean()) if entropies.size > 0 else 0.0

    if K >= 2:
        dots = np.array(
            [float(np.dot(X[i], X[j])) for i in range(K) for j in range(i + 1, K)],
            dtype=np.float64,
        )
        spectre = np.array(
            [float(dots.mean()), float(dots.std()), float(dots.min()), float(dots.max())]
        )
    else:
        spectre = np.array([0.0, 0.0, 0.0, 0.0])

    return {
        "dim_entree": np.array([proto["dim_entree"]], dtype=np.int64),
        "dim_sortie": np.array([proto["dim_sortie"]], dtype=np.int64),
        "capacite": np.array([CAPACITE], dtype=np.int64),
        "X": X.copy(),
        "cibles": proto["cibles"].copy(),
        "nb_motifs_stockes": np.array([K], dtype=np.int64),
        "beta_effectif": np.array([BETA], dtype=np.float64),
        "convention_bits": np.array([CONVENTION_BITS], dtype=np.int64),
        "seuil_hamming": np.array([SEUIL_HAMMING], dtype=np.int64),
        "entropie_moyenne": np.array([entropie_moy], dtype=np.float64),
        "entropies": entropies.copy(),
        "spectre_produits_scalaires": spectre,
    }


def etat_depuis(etat):
    """Reconstruit un proto depuis un etat serialise (round-trip)."""
    return {
        "dim_entree": int(etat["dim_entree"][0]),
        "dim_sortie": int(etat["dim_sortie"][0]),
        "X": np.array(etat["X"], dtype=np.float64),
        "cibles": np.array(etat["cibles"], dtype=np.float64),
        "entropies": list(np.asarray(etat["entropies"], dtype=np.float64)),
    }


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    dim_entree, dim_sortie = 16, 4
    proto = creer(dim_entree, dim_sortie)

    exemples = []
    for i in range(15):
        entree = (rng.random(dim_entree) > 0.5).astype(float)
        cible = (rng.random(dim_sortie) > 0.5).astype(float)
        exemples.append((entree, cible))

    apprendre(proto, exemples, rng)

    etat = etat_vers(proto)
    assert etat["nb_motifs_stockes"][0] == CAPACITE

    # rappel exact sur les motifs encore en memoire (les 12 plus recents, FIFO)
    for entree, cible in exemples[-CAPACITE:]:
        sortie = repondre(proto, entree)
        assert np.array_equal(sortie, cible), "rappel incorrect"

    # un motif evince ne doit pas casser l'interface
    sortie = repondre(proto, exemples[0][0])
    assert sortie.shape == (dim_sortie,)

    etat = etat_vers(proto)
    proto2 = etat_depuis(etat)
    assert np.array_equal(proto2["X"], proto["X"])
    assert np.array_equal(proto2["cibles"], proto["cibles"])
    assert proto2["dim_entree"] == proto["dim_entree"]
    assert proto2["dim_sortie"] == proto["dim_sortie"]

    for k, v in etat.items():
        print(k, np.asarray(v).ravel()[:8])
    print("OK round-trip + rappel exact")
