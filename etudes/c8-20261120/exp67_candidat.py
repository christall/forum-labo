#!/usr/bin/env python3
"""memory_protection_experiment.py — expérience 65.

Question : une mémoire externe clé→valeur, écrite APRÈS la phase 1, gelée, lue
par noyau gaussien de largeur sigma_mem et fusionnée (lambda) avec la sortie du
réseau linéaire (4→2), réduit-elle l'oubli des connaissances anciennes (old_mse)
après l'apprentissage de nouvelles connaissances interférentes, comparé à cinq
témoins appariés ? Et ce gain décroît-il avec le taux de recouvrement a ?

Modèle : réseau linéaire 4 → 2 (poids W, sortie y = W @ x). Deux tâches
associatives successives :
  - anciens  : cue0=[1,0,0,0] -> [0.5,0] ; cue1=[0,1,0,0] -> [0,0.5]
  - nouveaux : cue2=[a,0,b,0] -> [0,0.5] ; cue3=[0,a,0,b] -> [0.5,0]
    avec b = sqrt(1-a²). Les cibles nouvelles sont ÉCHANGÉES par rapport aux
    anciennes : plus a est grand, plus l'apprentissage nouveau interfère.

Phases réelles (attestées via _labo.phase dans l'ordre) :
  1. phase1     : apprentissage RÉEL sur les associations anciennes.
  2. memoire    : table clé→valeur distincte des poids, écrite après la phase 1,
                  puis GELÉE (hash identique avant/après la phase 2).
  3. phase2     : apprentissage RÉEL sur les associations nouvelles interférentes.
  4. evaluation : rétention (old_mse) et acquisition (new_mse) mesurées APRÈS
                  la phase 2, mémoire toujours gelée.

Cinq témoins appariés (même passe, mêmes graines, mêmes données) :
    vraie           mémoire des exemples anciens (condition principale)
    sans_memoire    lambda = 0 (aucune mémoire externe — ligne de base)
    permutee        même table, valeurs permutées
    non_selective   noyau non sélectif (sigma_mem = 1e6)
    nouveaux        mémoire construite sur les exemples nouveaux

Le paramètre a est lu par argparse (--a, alias --recouvrement) et contrôle
réellement le recouvrement des cues nouveaux dans cues_et_cibles(a). Le témoin
est lu par argparse (--temoin). L'exécution principale est lancée SANS argument :
chaque --x a un default et le script boucle lui-même sur sa grille
(5 témoins × 3 valeurs de a × 12 graines = 180 conditions).

Protocole d'évidence : import _labo, puis _labo.phase / _labo.metrique /
_labo.graine / _labo.parametre. Chaque métrique est écrite aussi dans
metrics.json (chemin littéral, répertoire courant).
"""

import argparse
import hashlib
import json
import sys

import numpy as np

import _labo


# ---------------------------------------------------------------------------
# Identifiant d'hypothèse et grilles internes (l'exécution principale boucle
# dessus sans argument ; témoins et valeurs contrastées sont fixés par le plan).
# ---------------------------------------------------------------------------
EXPERIMENT_ID = 65
A_VALUES = [0.0, 0.5, 1.0]
SEEDS = list(range(12))
TEMOINS = ["vraie", "sans_memoire", "permutee", "non_selective", "nouveaux"]

SIGMA_MEM_DEFAUT = 0.1
SIGMA_MEM_NON_SELECTIVE = 1e6
LAMBDA_FUSION_DEFAUT = 0.5
LR = 0.01
EPOCHS_PHASE1 = 200
EPOCHS_PHASE2 = 200


# ---------------------------------------------------------------------------
# Tâches associatives (recouvrement a)
# ---------------------------------------------------------------------------
def cues_et_cibles(a):
    """Cues anciens (lignes 0,1) et nouveaux (lignes 2,3) avec recouvrement a.

    b = sqrt(1 - a²). cue2 = [a,0,b,0], cue3 = [0,a,0,b]. Les cibles des cues
    nouveaux sont échangées par rapport aux anciens (interférence croissante
    avec a)."""
    b = float(np.sqrt(1.0 - a * a))
    cues = np.eye(4, dtype=float)
    cues[2] = [a, 0.0, b, 0.0]
    cues[3] = [0.0, a, 0.0, b]
    cibles = np.array([[0.5, 0.0], [0.0, 0.5], [0.0, 0.5], [0.5, 0.0]])
    return cues, cibles


def reseau_forward(W, X):
    """Prédiction linéaire par lot : y = W @ x pour chaque ligne de X."""
    return X @ W.T


def mse(pred, vrai):
    """Erreur quadratique moyenne."""
    return float(np.mean((pred - vrai) ** 2))


def gradient_mse(W, X, y):
    """Gradient de l'erreur quadratique moyenne par rapport à W."""
    n = X.shape[0]
    erreur = reseau_forward(W, X) - y
    dW = (2.0 / n) * (erreur.T @ X)
    return dW


def lire_memoire(cles, valeurs, x, sigma_mem):
    """Lecture de la table clé→valeur par noyau gaussien de largeur sigma_mem.

    k_i = exp(-||x - cle_i||² / (2 sigma_mem²)) ; m = somme(k_i * v_i) /
    somme(k_i). Si aucune clé n'est proche (somme ~ 0), renvoie le vecteur nul.
    sigma_mem très grand -> lecture non sélective (moyenne plate des valeurs)."""
    if cles.shape[0] == 0:
        return np.zeros(valeurs.shape[1])
    diff = x - cles
    dist2 = np.sum(diff * diff, axis=1)
    poids = np.exp(-dist2 / (2.0 * sigma_mem * sigma_mem))
    somme = float(poids.sum())
    if somme <= 1e-12:
        return np.zeros(valeurs.shape[1])
    return (poids @ valeurs) / somme


# ---------------------------------------------------------------------------
# Analyseur d'arguments : chaque variable manipulée / témoin en --<nom>,
# tous avec default (l'exécution principale est lancée SANS argument).
# ---------------------------------------------------------------------------
def construire_analyseur():
    p = argparse.ArgumentParser(
        description="Mémoire externe clé→valeur gelée (expérience 65) : "
                    "réseau linéaire 4→2, deux phases d'apprentissage, cinq "
                    "témoins appariés, recouvrement a.")
    p.add_argument("--a", "--recouvrement", type=float, default=0.5,
                   help="Taux de recouvrement des cues nouveaux "
                        "(default 0.5 ; alias --recouvrement).")
    p.add_argument("--temoin", type=str, default="vraie", choices=TEMOINS,
                   help="Témoin à exécuter (default vraie).")
    return p


# ---------------------------------------------------------------------------
# Exécution d'une condition (a, témoin, seed) — ordre réel attesté par _labo.
# ---------------------------------------------------------------------------
def executer_condition(a, temoin, seed):
    _labo.graine(seed)

    rng = np.random.default_rng(seed)
    cues, cibles = cues_et_cibles(a)
    X_anciens = cues[:2].copy()
    y_anciens = cibles[:2].copy()
    X_nouveaux = cues[2:].copy()
    y_nouveaux = cibles[2:].copy()

    # --- Paramètres effectifs du témoin ------------------------------------
    if temoin == "sans_memoire":
        lambda_eff = 0.0
        sigma_eff = SIGMA_MEM_DEFAUT
        source_memoire = "aucune"
    elif temoin == "non_selective":
        lambda_eff = LAMBDA_FUSION_DEFAUT
        sigma_eff = SIGMA_MEM_NON_SELECTIVE
        source_memoire = "anciens"
    elif temoin == "nouveaux":
        lambda_eff = LAMBDA_FUSION_DEFAUT
        sigma_eff = SIGMA_MEM_DEFAUT
        source_memoire = "nouveaux"
    elif temoin == "permutee":
        lambda_eff = LAMBDA_FUSION_DEFAUT
        sigma_eff = SIGMA_MEM_DEFAUT
        source_memoire = "anciens_permutee"
    else:  # vraie
        lambda_eff = LAMBDA_FUSION_DEFAUT
        sigma_eff = SIGMA_MEM_DEFAUT
        source_memoire = "anciens"

    _labo.parametre("a", a)
    _labo.parametre("seed", seed)
    _labo.parametre("temoin", temoin)
    _labo.parametre("lambda_fusion", lambda_eff)
    _labo.parametre("sigma_mem", sigma_eff)

    # --- Initialisation des poids (graine dépendante) ----------------------
    W = rng.standard_normal((2, 4)) * 0.1
    W_avant_phase1 = W.copy()

    # --- Phase 1 : apprentissage réel sur les associations anciennes -------
    _labo.phase("phase1")
    for _ in range(EPOCHS_PHASE1):
        dW = gradient_mse(W, X_anciens, y_anciens)
        W -= LR * dW
    old_mse_phase1 = mse(reseau_forward(W, X_anciens), y_anciens)
    _labo.metrique("old_mse_phase1", old_mse_phase1)
    _labo.metrique("poids_changes_phase1",
                   float(np.linalg.norm(W - W_avant_phase1)))

    # --- Mémoire : table clé→valeur distincte des poids, gelée ------------
    _labo.phase("memoire")
    if source_memoire == "anciens":
        cles_memoire = X_anciens.copy()
        valeurs_memoire = reseau_forward(W, X_anciens).copy()
    elif source_memoire == "anciens_permutee":
        cles_memoire = X_anciens.copy()
        valeurs_memoire = reseau_forward(W, X_anciens).copy()
        valeurs_memoire = valeurs_memoire[::-1].copy()
    elif source_memoire == "nouveaux":
        cles_memoire = X_nouveaux.copy()
        valeurs_memoire = reseau_forward(W, X_nouveaux).copy()
    else:  # aucune
        cles_memoire = np.zeros((0, 4))
        valeurs_memoire = np.zeros((0, 2))

    memory_cost = int(cles_memoire.shape[0])
    _labo.metrique("memory_cost", memory_cost)

    mem_hash_avant = hashlib.sha256(
        cles_memoire.tobytes() + valeurs_memoire.tobytes()).hexdigest()
    W_avant_phase2 = W.copy()

    # --- Phase 2 : apprentissage réel sur les associations nouvelles -------
    _labo.phase("phase2")
    for _ in range(EPOCHS_PHASE2):
        dW = gradient_mse(W, X_nouveaux, y_nouveaux)
        W -= LR * dW
    _labo.metrique("poids_changes_phase2",
                   float(np.linalg.norm(W - W_avant_phase2)))

    # Preuve de gel : le hash de la table est inchangé après la phase 2.
    mem_hash_apres = hashlib.sha256(
        cles_memoire.tobytes() + valeurs_memoire.tobytes()).hexdigest()
    _labo.metrique("memoire_gelee", int(mem_hash_avant == mem_hash_apres))

    # --- Évaluation APRÈS la phase 2 (mémoire toujours gelée) --------------
    def sortie_fusionnee(X):
        net = reseau_forward(W, X)
        if lambda_eff == 0.0 or cles_memoire.shape[0] == 0:
            return net
        mem = np.array([lire_memoire(cles_memoire, valeurs_memoire, x, sigma_eff)
                        for x in X])
        return (1.0 - lambda_eff) * net + lambda_eff * mem

    old_mse_val = mse(sortie_fusionnee(X_anciens), y_anciens)
    new_mse_val = mse(sortie_fusionnee(X_nouveaux), y_nouveaux)
    _labo.metrique("old_mse", old_mse_val)
    _labo.metrique("new_mse", new_mse_val)

    _labo.phase("evaluation")

    return {
        "experiment_id": EXPERIMENT_ID,
        "seed": seed,
        "a": a,
        "temoin": temoin,
        "old_mse_phase1": old_mse_phase1,
        "old_mse": old_mse_val,
        "new_mse": new_mse_val,
        "cost": memory_cost,
    }


# ---------------------------------------------------------------------------
# Programme principal
# ---------------------------------------------------------------------------
def main():
    args = construire_analyseur().parse_args()

    # Lire réellement les arguments déclarés (protocole de preuve).
    a_arg = args.a
    temoin_arg = args.temoin

    # Distinguer « exécution principale (aucun argument) » des exécutions de
    # témoins/contrastes (un seul paramètre transmis) : la présence du flag
    # dans sys.argv est la vérité, car les defaults sont les mêmes que
    # certaines valeurs contrastées.
    a_explicite = "--a" in sys.argv or "--recouvrement" in sys.argv
    temoin_explicite = "--temoin" in sys.argv

    a_liste = [a_arg] if a_explicite else list(A_VALUES)
    temoins = [temoin_arg] if temoin_explicite else list(TEMOINS)

    _labo.parametre("a", a_arg)
    _labo.parametre("temoin", temoin_arg)

    records = []
    for temoin in temoins:
        for a in a_liste:
            for seed in SEEDS:
                records.append(executer_condition(a, temoin, seed))

    # metrics.json : dictionnaire dont chaque nom de métrique est une clé
    # (lecture par le vérificateur mécanique ET par les agents). Chemin
    # littéral dans le répertoire courant (contrainte du contrôle statique).
    metriques = {
        "experiment_id": EXPERIMENT_ID,
        "old_mse_phase1": [r["old_mse_phase1"] for r in records],
        "old_mse": [r["old_mse"] for r in records],
        "new_mse": [r["new_mse"] for r in records],
        "memory_cost": [r["cost"] for r in records],
        "a": [r["a"] for r in records],
        "seed": [r["seed"] for r in records],
        "temoin": [r["temoin"] for r in records],
        "records": records,
    }
    with open("metrics.json", "w", encoding="utf-8") as f:
        json.dump(metriques, f, ensure_ascii=False, indent=2)

    print(f"{len(records)} conditions consignées dans metrics.json.")


if __name__ == "__main__":
    main()
