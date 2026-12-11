"""code.py — version candidate v001 du prototype « mémoire associative de
séquences ».

Interface canonique (inchangée, voir eval/runner.py) :
  creer / apprendre / repondre / etat_vers / etat_depuis

Mécanisme (v001) :
  - mémoire associative = table de paires (clé binaire -> cible binaire) ;
  - `apprendre` insère les exemples de la passe dans la table (sans
    dédoublonnage : une même clé peut apparaître plusieurs fois) ;
  - `consolider(proto)` est appelée explicitement à la fin de chaque passe
    (donc au plus tard à la fin de chaque tâche, avant la tâche suivante) :
    elle réécrit/compacte la table — dédoublonnage des clés, conservation de
    la dernière cible vue par clé, aucun autre effet ;
  - `repondre` fait d'abord une recherche exacte ; si la clé (bruitée) est
    absente, un plus proche voisin par distance de Hamming sur les clés
    stockées ; renvoie la cible associée ;
  - `etat_vers`/`etat_depuis` sérialisent et reconstruisent la table
    (clés + cibles) sans perte.
"""
import numpy as np


def creer(dim_entree, dim_sortie):
    return {"dim": dim_entree, "cles": [], "valeurs": []}


def apprendre(proto, exemples, rng):
    for entree, cible in exemples:
        proto["cles"].append(np.asarray(entree, dtype=float))
        proto["valeurs"].append(np.asarray(cible, dtype=float))
    consolider(proto)


def consolider(proto):
    if not proto["cles"]:
        return
    dernier = {}
    ordre = []
    for i, cle in enumerate(proto["cles"]):
        k = tuple(cle)
        if k not in dernier:
            ordre.append(k)
        dernier[k] = i
    proto["cles"] = [proto["cles"][dernier[k]] for k in ordre]
    proto["valeurs"] = [proto["valeurs"][dernier[k]] for k in ordre]


def repondre(proto, entree):
    entree = np.asarray(entree, dtype=float)
    if not proto["cles"]:
        return np.zeros(proto["dim"])
    for i, cle in enumerate(proto["cles"]):
        if np.array_equal(entree, cle):
            return proto["valeurs"][i]
    hamming = [np.sum(cle != entree) for cle in proto["cles"]]
    return proto["valeurs"][int(np.argmin(hamming))]


def etat_vers(proto):
    return {"cles": np.array(proto["cles"]),
            "valeurs": np.array(proto["valeurs"])}


def etat_depuis(etat):
    cles = etat["cles"]
    dim = int(cles.shape[1]) if cles.size else 0
    return {"dim": dim, "cles": list(cles),
            "valeurs": list(etat["valeurs"])}
