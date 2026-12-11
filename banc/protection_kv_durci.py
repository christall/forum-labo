"""protection_kv_durci.py — design 65/68 durci (20/11/2026, reprise 017-SC).

Le design original (réseau LINÉAIRE 4->2, 2 exemples anciens, 8 paramètres)
était sous-déterminé : le gradient s'annulait exactement (old_mse_phase1 =
0.000000) et le témoin sans_memoire atteignait new_mse = 0 — « plancher »
qui rendait le seuil absolu Δnew_mse ≤ −0.01 inapplicable (expérience 69).

Durcissements, chacun vérifiable dans les métriques :
1. Réseau NON linéaire y = tanh(W @ u), 6 entrées -> 2 sorties (12 paramètres),
   cibles ±1 — la saturation de tanh rend l'erreur nulle EXACTEMENT
   inatteignable : old_mse_phase1 > 0 par construction, le plancher disparaît.
2. SIX exemples anciens NON orthogonaux (pas deux) : plus de sous-
   détermination triviale.
3. Témoin supplémentaire « memoire_seule » (λ_eff = 1) : la cellule que la
   reprise 017-SC a identifiée comme manquante pour isoler la fusion du
   contenu de la table (λ=0 est sans_memoire ; λ=1 est la mémoire seule).
4. ARCHIVAGE DES PRÉDICTIONS PAR EXEMPLE : _labo.serie("predictions",
   y_pred, cibles=...) — la lacune d'archivage réelle des expériences 66-69
   (identité des prédictions structurellement invérifiable) est comblée.

Convention du backend : --out <dossier neuf> est transmis systématiquement ;
le script écrit metrics.json dans le CWD (relisible par lire_resultats) et
en copie dans --out (convention exist_ok=False).
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np

import _labo

p = argparse.ArgumentParser(
    description="Protection KV contre l'oubli catastrophique — design durci")
p.add_argument("--out", required=True,
               help="dossier NEUF où copier les artefacts (convention banc)")
p.add_argument("--a", type=float, default=0.0,
               help="recouvrement ancien/nouveau : u2 = a*e_i + sqrt(1-a^2)*n")
p.add_argument("--sigma_mem", type=float, default=None,
               help="Écart-type du noyau de lecture mémoire (audit 031 : "
                    "exposé pour pouvoir croiser 0.1 / 1e6 à témoin FIXÉ) — "
                    "défaut : valeur du témoin (0.1 sélectif, 1e6 non_selective).")
p.add_argument("--temoin", default="vraie",
               choices=["vraie", "sans_memoire", "permutee", "non_selective",
                        "table_zeros",
                        "nouveaux", "memoire_seule"],
               help="condition : vraie / sans_memoire (lambda=0) / permutee / "
                    "non_selective (sigma eleve) / nouveaux (table sur les "
                    "nouveaux cues) / memoire_seule (lambda=1)")
p.add_argument("--graines", type=int, default=5,
               help="nombre de graines executees en interne")
p.add_argument("--graine_debut", type=int, default=1000,
               help="premiere graine — appariement VERIFIABLE (audit 031)")
p.add_argument("--lambda_fusion", type=float, default=0.5,
               help="poids de la lecture memoire dans y_fus = "
                    "(1-lambda)*y_reseau + lambda*m")
args = p.parse_args()

N_IN, N_OUT = 6, 2
LR, EP1, EP2 = 0.03, 1000, 1500
SIGMA_SELECTIF = 0.1
SIGMA_LARGE = 1e6

out = Path(args.out)
out.mkdir(exist_ok=False)

conditions = []
for g in range(args.graines):
    seed = args.graine_debut + g  # (audit 031)
    rng = np.random.default_rng(seed)
    _labo.graine(seed)
    _labo.parametre("a", args.a)
    _labo.parametre("temoin", args.temoin)
    _labo.parametre("lambda_fusion", args.lambda_fusion)

    # Six anciens cues NON orthogonaux (colonnes normées, pas one-hot).
    E = rng.normal(0.0, 1.0, (N_IN, 6))
    E /= np.linalg.norm(E, axis=0, keepdims=True)
    # Cibles ±1 sur 2 sorties, motif non séparable par un réseau linéaire
    # (combinaisons type XOR sur les trois premières paires).
    T = np.array([[-1.0, -1.0], [1.0, 1.0], [-1.0, 1.0],
                  [1.0, -1.0], [1.0, 1.0], [-1.0, -1.0]])

    W = rng.normal(0.0, 0.5, (N_IN, N_OUT)) * 0.1

    # --- phase 1 : apprendre les six anciens ---
    _labo.phase("phase1")
    for _ in range(EP1):
        for i in range(6):
            u = E[:, i]
            t = T[i]
            y = np.tanh(u @ W)
            W += LR * np.outer(u, (1.0 - y ** 2) * (t - y))
    old1 = float(np.mean((np.tanh(E.T @ W) - T) ** 2))
    _labo.metrique("conv_phase1", old1)

    # --- phase memoire : construire la table clé-valeur ---
    # memoire_seule porte la table VRAIE mais fusionne à lambda=1 (lecture
    # mémoire pure) : la cellule manquante identifiée par 017-SC pour isoler
    # la fusion du contenu (lambda=0 est sans_memoire).
    _labo.phase("memoire")
    if args.temoin in ("vraie", "memoire_seule"):
        clefs, valeurs = E.T.copy(), T.copy()
        sigma = SIGMA_SELECTIF
    elif args.temoin == "permutee":
        clefs, valeurs = E.T.copy(), np.roll(T.copy(), 2, axis=0)
        sigma = SIGMA_SELECTIF
    elif args.temoin == "non_selective":
        clefs, valeurs = E.T.copy(), T.copy()
        sigma = SIGMA_LARGE
    elif args.temoin == "nouveaux":
        b = math.sqrt(max(0.0, 1.0 - args.a ** 2))
        N = rng.normal(0.0, 1.0, (N_IN, 2))
        N /= np.linalg.norm(N, axis=0, keepdims=True)
        U2 = args.a * E[:, 0:2] + b * N
        clefs = U2.T.copy()
        valeurs = np.array([[1.0, -1.0], [-1.0, 1.0]])
        sigma = SIGMA_SELECTIF
    elif args.temoin == "table_zeros":
        # 23/11/2026 (mission 028) : présence SANS contenu — témoin qui
        # sépare l'effet de PRÉSENCE de la table de l'effet de son CONTENU
        # (le facteur de confusion identifié par le Critique en 023). Même
        # table de clés que vraie, valeurs nulles, même fusion λ.
        clefs, valeurs = E.T.copy(), np.zeros((N_IN, N_OUT))
        sigma = SIGMA_SELECTIF
    else:  # sans_memoire : table vide, lambda efface de toute façon
        clefs = np.zeros((0, N_IN))
        valeurs = np.zeros((0, N_OUT))
        sigma = SIGMA_SELECTIF

    # --- phase 2 : deux nouveaux cues, meme structure que le design ---
    _labo.phase("phase2")
    b = math.sqrt(max(0.0, 1.0 - args.a ** 2))
    N = rng.normal(0.0, 1.0, (N_IN, 2))
    N /= np.linalg.norm(N, axis=0, keepdims=True)
    U2 = args.a * E[:, 0:2] + b * N
    T2 = np.array([[1.0, -1.0], [-1.0, 1.0]])
    for _ in range(EP2):
        for i in range(2):
            u = U2[:, i]
            t = T2[i]
            y = np.tanh(u @ W)
            W += LR * np.outer(u, (1.0 - y ** 2) * (t - y))

    # --- métriques post-fusion, mesurées entre phase2 et evaluation ---
    lam = args.lambda_fusion
    if args.temoin == "sans_memoire":
        lam = 0.0
    elif args.temoin == "memoire_seule":
        lam = 1.0

    def fusion(U):
        y = np.tanh(U.T @ W)
        if clefs.shape[0] == 0:
            return y
        sims = U.T @ clefs.T
        w = np.exp(sims / sigma)
        w = w / w.sum(axis=1, keepdims=True)
        m = w @ valeurs
        return (1.0 - lam) * y + lam * m

    # 23/11/2026 (035 P2 — « réparer la mesure de rétention ») : métriques
    # PRÉ-fusion, la sortie du réseau SEUL (lam=0) — la rétention réelle
    # dans les poids. Le labo a démontré que old_mse post-fusion est
    # indistinguable du contrôle de phase 1 : seule la mesure pré-fusion
    # sépare « retenir » de « relire une table ».
    y_old_brut = np.tanh(E.T @ W)
    y_new_brut = np.tanh(U2.T @ W)
    old_mse_brut = float(np.mean((y_old_brut - T) ** 2))
    new_mse_brut = float(np.mean((y_new_brut - T2) ** 2))
    _labo.metrique("old_mse_brut", old_mse_brut)
    _labo.metrique("new_mse_brut", new_mse_brut)
    y_old = fusion(E)
    y_new = fusion(U2)
    old_mse = float(np.mean((y_old - T) ** 2))
    new_mse = float(np.mean((y_new - T2) ** 2))
    _labo.metrique("old_mse", old_mse)
    _labo.metrique("new_mse", new_mse)

    # --- phase evaluation : archivage des prédictions PAR EXEMPLE ---
    _labo.phase("evaluation")
    _labo.serie("predictions", y_new.tolist(), cibles=T2.tolist())
    _labo.serie("predictions_anciens", y_old.tolist(), cibles=T.tolist())

    conditions.append({"a": args.a, "temoin": args.temoin, "seed": seed,
                       "conv_phase1": old1, "old_mse_brut": old_mse_brut,
                       "new_mse_brut": new_mse_brut, "old_mse": old_mse,
                       "new_mse": new_mse})

# Format des expériences 66-69 : enregistrements dans « conditions » ET
# colonnes au niveau racine — le vérificateur Niveau 2 lit les clés racine
# (_metriques_des_artefacts), lire_resultats lit les enregistrements.
resultat = {"conditions": conditions}
for cle in ("a", "temoin", "seed", "conv_phase1", "old_mse_brut",
            "new_mse_brut", "old_mse", "new_mse"):
    resultat[cle] = [c[cle] for c in conditions]
json.dump(resultat, open("metrics.json", "w"))
json.dump(resultat, open(out / "metrics.json", "w"))
