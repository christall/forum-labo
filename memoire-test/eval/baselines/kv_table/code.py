"""code.py — version de RÉFÉRENCE initiale du prototype « mémoire
associative de séquences » : une table de paires apprises avec réponse par
plus proche voisin (baseline la plus simple — l'opérateur la pose comme
référence v0 ; le laboratoire proposera des versions candidates qui
l'améliorent ou la remplacent).

Interface canonique (voir eval/runner.py) :
  creer / apprendre / repondre / etat_vers / etat_depuis
"""
import numpy as np


def creer(dim_entree, dim_sortie):
    return {"dim": dim_entree, "cles": [], "valeurs": []}


def apprendre(proto, exemples, rng):
    for entree, cible in exemples:
        cle = np.asarray(entree, dtype=float)
        # Mémorisation simple : une paire apprise n'est pas dupliquée.
        if not any(np.array_equal(cle, c) for c in proto["cles"]):
            proto["cles"].append(cle)
            proto["valeurs"].append(np.asarray(cible, dtype=float))


def repondre(proto, entree):
    entree = np.asarray(entree, dtype=float)
    if not proto["cles"]:
        return np.zeros(proto["dim"])
    distances = [np.sum((cle - entree) ** 2) for cle in proto["cles"]]
    return proto["valeurs"][int(np.argmin(distances))]


def etat_vers(proto):
    return {"cles": np.array(proto["cles"]),
            "valeurs": np.array(proto["valeurs"])}


def etat_depuis(etat):
    return {"dim": int(etat["cles"].shape[1]), "cles": list(etat["cles"]),
            "valeurs": list(etat["valeurs"])}
