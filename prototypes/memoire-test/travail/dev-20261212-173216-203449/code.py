import numpy as np

__all__ = [
    "creer",
    "apprendre",
    "repondre",
    "etat_vers",
    "etat_depuis",
    "retention_fixe",
]


def creer(dim_entree, dim_sortie):
    return {
        "dim_entree": int(dim_entree),
        "dim_sortie": int(dim_sortie),
        "W": np.zeros((int(dim_sortie), int(dim_entree)), dtype=float),
    }


def apprendre(proto, exemples, rng):
    for entree, cible in exemples:
        e = 2.0 * np.asarray(entree, dtype=float) - 1.0
        c = 2.0 * np.asarray(cible, dtype=float) - 1.0
        proto["W"] += np.outer(c, e)
    return proto


def repondre(proto, entree):
    e = 2.0 * np.asarray(entree, dtype=float) - 1.0
    out = proto["W"] @ e
    return (out >= 0.0).astype(int)


def etat_vers(proto):
    return {
        "dim_entree": int(proto["dim_entree"]),
        "dim_sortie": int(proto["dim_sortie"]),
        "W": np.asarray(proto["W"]).copy(),
    }


def etat_depuis(etat):
    return {
        "dim_entree": int(etat["dim_entree"]),
        "dim_sortie": int(etat["dim_sortie"]),
        "W": np.asarray(etat["W"]).copy(),
    }


def retention_fixe(proto, taches_anterieures, rng=None):
    if not taches_anterieures:
        return 0.0
    total = 0.0
    for tache in taches_anterieures:
        if not tache:
            continue
        correct = 0
        for motif_bruite, motif_propre in tache:
            if np.array_equal(
                np.asarray(repondre(proto, motif_bruite)),
                np.asarray(motif_propre),
            ):
                correct += 1
        total += correct / len(tache)
    return total / len(taches_anterieures)
