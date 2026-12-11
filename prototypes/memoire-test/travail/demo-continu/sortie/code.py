"""code.py — version candidate v003 du prototype « mémoire associative de
séquences » : table de paires à CAPACITÉ BORNÉE avec éviction par
FRÉQUENCE DE RÉ-ÉCRITURE (cascade de persistance simplifiée — cf. Fusi,
Drew & Abbott 2005 : la consolidation privilégie ce qui se RÉPÈTE, pas ce
qui est récent ; Benna & Fusi 2016 pour la généralisation).

Interface canonique (inchangée, voir eval/runner.py) :
  creer / apprendre / repondre / etat_vers / etat_depuis

Mécanisme (v003) :
  - chaque paire porte un COMPTEUR de ré-écritures (incrémenté à chaque
    ré-apprentissage de la même clé) ;
  - quand la table dépasse `capacite` (env MEMOIRE_TEST_CAPACITE, défaut
    12 — même variable d'étude que v002), la paire de compteur MINIMAL est
    évincée (tie-break : la plus anciennement insérée) ;
  - `repondre` : plus proche voisin de Hamming parmi les clés présentes ;
  - COMPÉTENCE VISÉE (p002) : à capacité bornée, conserver les associations
    RÉPÉTÉES (rejouées) quand les récentes-éphémères les chasseraient — le
    LRU de v002 perd structurellement la tâche répétée ancienne, v003 la
    conserve. C'est le « ce qui se répète se consolide » de l'ambition
    (Ebbinghaus / consolidation).
"""
import os

import numpy as np


capacite = int(os.environ.get("MEMOIRE_TEST_CAPACITE", 12))


def creer(dim_entree, dim_sortie):
    # compteurs[i] = nombre de ré-écritures de la paire i ; insertion[i]
    # = numéro d'insertion (tie-break d'ancienneté pour le compteur minimal).
    return {"dim": dim_entree, "cles": [], "valeurs": [],
            "compteurs": [], "insertion": [], "n_evictions": 0}


def apprendre(proto, exemples, rng):
    for entree, cible in exemples:
        cle = np.asarray(entree, dtype=float)
        val = np.asarray(cible, dtype=float)
        for i in range(len(proto["cles"])):
            if np.array_equal(np.round(cle), np.round(proto["cles"][i])):
                proto["compteurs"][i] += 1
                break
        else:
            proto["cles"].append(cle)
            proto["valeurs"].append(val)
            proto["compteurs"].append(1)
            proto["insertion"].append(len(proto["insertion"]))
        if len(proto["cles"]) > capacite:
            evincer_la_moins_consolidee(proto)


def evincer_la_moins_consolidee(proto):
    # Compteur minimal ; tie-break : la plus ancienne insertion. PAS
    # d'exception : si aucune éviction n'a lieu, n_evictions reste 0.
    i_min = 0
    for i in range(1, len(proto["cles"])):
        if (proto["compteurs"][i], -proto["insertion"][i]) < \
                (proto["compteurs"][i_min], -proto["insertion"][i_min]):
            i_min = i
    for liste in (proto["cles"], proto["valeurs"], proto["compteurs"],
                  proto["insertion"]):
        liste.pop(i_min)
    proto["n_evictions"] += 1


def repondre(proto, entree):
    entree = np.asarray(entree, dtype=float)
    if not proto["cles"]:
        return np.zeros(proto["dim"])
    hamming = [np.sum(np.round(cle) != np.round(entree))
               for cle in proto["cles"]]
    return proto["valeurs"][int(np.argmin(hamming))]


def etat_vers(proto):
    return {"cles": np.array(proto["cles"]),
            "valeurs": np.array(proto["valeurs"]),
            "compteurs": np.array(proto["compteurs"]),
            "insertion": np.array(proto["insertion"]),
            "n_evictions": np.array([int(proto["n_evictions"])])}


def etat_depuis(etat):
    cles = etat["cles"]
    dim = int(cles.shape[1]) if cles.size else 0
    return {"dim": dim, "cles": list(cles), "valeurs": list(etat["valeurs"]),
            "compteurs": list(etat["compteurs"]),
            "insertion": list(etat["insertion"]),
            "n_evictions": int(np.asarray(etat["n_evictions"]).ravel()[0])}
