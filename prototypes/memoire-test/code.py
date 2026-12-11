"""code.py — version candidate du prototype « mémoire associative de
séquences » : table de paires (entrée -> cible propre) à CAPACITÉ BORNÉE,
avec éviction LRU sur l'écriture.

Interface canonique (inchangée, voir eval/runner.py) :
  creer / apprendre / repondre / etat_vers / etat_depuis

Modification unique, contrastée et appariée :
  - la table mémorise des paires (clé binaire -> cible propre) ;
  - sa taille est BORNÉE par `capacite`, lue à l'exécution (variable
    d'environnement MEMOIRE_TEST_CAPACITE, défaut explicite dans le code) ;
  - quand la capacité est dépassée à l'écriture, la paire la moins récemment
    ÉCRITE (tête de la liste ordonnée) est évincée : LRU sur l'écriture
    uniquement — la lecture ne rafraîchit jamais la recency ;
  - la seule différence entre les deux régimes d'étude est `capacite`
    (∈ {4, 12}) ; le pilotage des exemples reste au runner (les deux régimes
    consomment exactement les mêmes exemples).

Aucune métrique n'est écrite ici : `cout` est une métrique de protocole
(I2) calculée par le runner.
"""
import os

import numpy as np


# Capacité bornée de la table, RÉELLEMENT lue à l'exécution via la variable
# d'environnement MEMOIRE_TEST_CAPACITE (défaut explicite = 12). C'est la
# variable d'étude : les deux régimes A/B ne diffèrent que par cette valeur.
capacite = int(os.environ.get("MEMOIRE_TEST_CAPACITE", 12))


def creer(dim_entree, dim_sortie):
    # "cles"/"valeurs" sont des listes ordonnées : l'ordre d'insertion est
    # conservé, la tête (index 0) est la paire la moins récemment écrite.
    return {"dim": dim_entree, "cles": [], "valeurs": [],
            "n_evictions": 0}


def apprendre(proto, exemples, rng):
    for entree, cible in exemples:
        cle = np.asarray(entree, dtype=float)
        val = np.asarray(cible, dtype=float)
        # Ré-écrire une clé déjà présente la rafraîchit (recency) : on la
        # retire puis on la ré-insère en fin de liste. LRU sur l'écriture
        # uniquement — la lecture ne modifie jamais l'ordre d'insertion.
        for i in range(len(proto["cles"])):
            if np.array_equal(cle, proto["cles"][i]):
                proto["cles"].pop(i)
                proto["valeurs"].pop(i)
                break
        proto["cles"].append(cle)
        proto["valeurs"].append(val)
        # Éviction à l'écriture : borne stricte de capacité.
        if len(proto["cles"]) > capacite:
            evincer_le_plus_ancien(proto)


def evincer_le_plus_ancien(proto):
    # Évince la paire la moins récemment ÉCRITE (tête de la liste ordonnée).
    # Pas d'auto-contrôle : si aucune éviction n'a lieu, n_evictions reste 0
    # et le lecteur le constate (jamais d'exception levée).
    proto["cles"].pop(0)
    proto["valeurs"].pop(0)
    proto["n_evictions"] += 1


def repondre(proto, entree):
    entree = np.asarray(entree, dtype=float)
    # Motif absent de la table : répondre par la cible de la paire la plus
    # proche au sens de Hamming parmi les clés présentes ; si la table est
    # vide, renvoyer le vecteur nul. Ne lève jamais.
    if not proto["cles"]:
        return np.zeros(proto["dim"])
    hamming = [np.sum(cle != entree) for cle in proto["cles"]]
    return proto["valeurs"][int(np.argmin(hamming))]


def etat_vers(proto):
    # dict {str: ndarray} : les clés de la table, les cibles correspondantes,
    # et le compteur d'évictions stocké comme np.array([int]) (ndarray, pas
    # int nu).
    return {"cles": np.array(proto["cles"]),
            "valeurs": np.array(proto["valeurs"]),
            "n_evictions": np.array([int(proto["n_evictions"])])}


def etat_depuis(etat):
    # Reconstruit la table (l'ordre des tableaux conserve l'ordre d'insertion)
    # ET le compteur d'évictions.
    cles = etat["cles"]
    valeurs = etat["valeurs"]
    dim = int(cles.shape[1]) if cles.size else 0
    n_evictions = int(np.asarray(etat["n_evictions"]).ravel()[0])
    return {"dim": dim, "cles": list(cles), "valeurs": list(valeurs),
            "n_evictions": n_evictions}
