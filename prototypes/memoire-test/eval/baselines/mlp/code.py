"""Baseline « réseau neuronal conventionnel » : perceptron 2 couches
entraîné par SGD sur la tâche courante, SANS protection contre l'oubli —
référence simple exigée par la réorientation (comparer le prototype à des
références pertinentes, jamais à lui-même)."""
import numpy as np


def creer(dim_entree, dim_sortie):
    rng = np.random.default_rng(0)
    W1 = rng.normal(0, 0.1, (dim_entree, 32))
    W2 = rng.normal(0, 0.1, (32, dim_sortie))
    return {"W1": W1, "W2": W2, "lr": 0.1}


def _avant(proto, x):
    h = np.tanh(x @ proto["W1"])
    return np.tanh(h @ proto["W2"])


def apprendre(proto, exemples, rng):
    for entree, cible in exemples:
        x = np.asarray(entree, dtype=float)
        y = np.asarray(cible, dtype=float)
        h = np.tanh(x @ proto["W1"])
        o = np.tanh(h @ proto["W2"])
        d2 = (1 - o ** 2) * (o - y)
        d1 = (1 - h ** 2) * (d2 @ proto["W2"].T)
        proto["W2"] -= proto["lr"] * np.outer(h, d2)
        proto["W1"] -= proto["lr"] * np.outer(x, d1)


def repondre(proto, entree):
    return _avant(proto, np.asarray(entree, dtype=float))


def etat_vers(proto):
    return {"W1": proto["W1"], "W2": proto["W2"]}


def etat_depuis(etat):
    return {"W1": etat["W1"].copy(), "W2": etat["W2"].copy(), "lr": 0.1}
