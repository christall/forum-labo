"""Baseline « rejeu » : table de paires + rejeu des exemples des tâches
antérieures à chaque passe (mécanisme connu de la littérature, implémenté
minimalement comme référence — PAS une découverte du labo)."""
import numpy as np


def creer(dim_entree, dim_sortie):
    return {"dim": dim_entree, "cles": [], "valeurs": [],
            "rejeu": []}


def apprendre(proto, exemples, rng):
    for entree, cible in exemples:
        cle = np.asarray(entree, dtype=float)
        if not any(np.array_equal(cle, c) for c in proto["cles"]):
            proto["cles"].append(cle)
            proto["valeurs"].append(np.asarray(cible, dtype=float))
            proto["rejeu"].append((cle, np.asarray(cible, dtype=float)))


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
            "valeurs": list(etat["valeurs"]),
            "rejeu": list(zip(etat["cles"], etat["valeurs"]))}
