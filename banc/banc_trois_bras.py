"""GABARIT de banc à trois bras — fourni par l'opérateur (24/11/2026),
à COMPLÉTER et VÉRIFIER par le labo avant soumission (voir_code obligatoire).

Spécification : mission 053 (version finale) — un terme de gradient de
rejeu de norme L2 appariée par pas, entrant dans les POIDS pendant la
phase 2, réduit-il old_mse_brut (après phase 2, AVANT fusion) face à un
contenu NON contingent de même norme ?
Bras : gele (W gelé, weight_delta = 0 EXACTEMENT), contingent (rejeu des
exemples de A avec leurs cibles), non_contingent (même norme L2 par pas,
contenu permuté, tirage isotrope).
Attestations : _labo.phase dans l'ordre réel ; old_mse_brut AVANT fusion ;
grad_norm_ratio calculé sur gradients BRUTS PRÉ-NORMALISATION (un chemin
où != 1 est atteignable, sinon l'attestation est tautologique).

POIDS DU RÉSEAU (noms EXACTS à déclarer dans le contrat, clé
poids_concernes — le vérificateur compte les écritures par nom) :
- « W » : matrice 2×6, initialisée en début de phase 1, modifiée par
  W -= lr * (...) en phase 1 ET en phase 2 (bras contingent/non_contingent).
- « b » : biais (2), modifié de même en phase 1 et phase 2.
Le bras « gele » ne modifie NI W NI b en phase 2 (weight_delta = 0).
"""
import argparse
import json

import numpy as np
import _labo  # noqa: F401 — attestations

parser = argparse.ArgumentParser()
parser.add_argument("--bras", choices=["gele", "contingent", "non_contingent"],
                    default="contingent")
parser.add_argument("--graines", type=int, default=5)
parser.add_argument("--graine_debut", type=int, default=1000)
parser.add_argument("--a", type=float, default=0.0)  # poids de fusion (0 = hors fusion)
parser.add_argument("--norme_appariee", type=lambda s: s.lower() == "true",
                    default=True)  # réelle lecture, sérialisée 0/1 par _labo
parser.add_argument("--beta", type=float, default=1.0)  # force du terme de rejeu
parser.add_argument("--lr", type=float, default=0.05)
args = parser.parse_args()

_labo.parametre("bras", args.bras)
_labo.parametre("norme_appariee", 1 if args.norme_appariee else 0)
_labo.parametre("a", args.a)

rng = np.random.default_rng(0)
D_IN, D_OUT = 6, 2
N_A = 300
X_A = rng.normal(0.0, 1.0, (N_A, D_IN))
W_A_gen = rng.normal(0.0, 0.8, (D_OUT, D_IN))
Y_A = np.tanh(X_A @ W_A_gen.T) * 0.8
X_B = rng.normal(0.0, 1.0, (N_A, D_IN))
W_B_gen = rng.normal(0.0, 0.8, (D_OUT, D_IN))
Y_B = np.tanh(X_B @ W_B_gen.T) * 0.8

# Table clé->valeur remplie avec les paires de A (comme protection_kv_durci).
KV = list(zip(X_A, Y_A))


def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def fusion(u, W, b, sigma=1.0, lamb=0.0):
    h = np.tanh(u @ W.T + b)
    sim = u @ np.array([x for x, _ in KV]).T / sigma
    m = softmax(sim) @ np.array([y for _, y in KV])
    return (1.0 - lamb) * h + lamb * m


def loss(y, t):
    return float(np.mean((y - t) ** 2))


for g_i, graine in enumerate(range(args.graine_debut, args.graine_debut + args.graines)):
    rng = np.random.default_rng(graine)
    _labo.graine(graine)
    _labo.phase("phase1")
    W = rng.normal(0.0, 0.5, (D_OUT, D_IN))
    b = np.zeros(D_OUT)
    for _ in range(300):
        i = rng.integers(0, N_A)
        u, t = X_A[i], Y_A[i]
        gW, gb = 2 * (fusion(u, W, b, lamb=0.0) - t)
        W -= args.lr * np.outer(gW, u)
        b -= args.lr * gb
    conv_phase1 = loss(fusion(X_A, W, b, lamb=0.0), Y_A)
    _labo.metrique("conv_phase1", conv_phase1)
    W_avant = W.copy()

    _labo.phase("phase2")
    grad_ratios = []
    for etape in range(200):
        i = rng.integers(0, N_A)
        u, t = X_B[i], Y_B[i]
        gW_brut = 2 * (fusion(u, W, b, lamb=0.0) - t)
        # Terme de rejeu dans les POIDS (cœur du contraste) — correctif 24/11
        # (audit du labo en 060) : l'appariement ne doit PAS écraser le
        # contenu. Le bras CONTINGENT garde son terme NATUREL ; le bras
        # NON_CONTINGENT (contenu permuté) est mis à la norme du contingent
        # par pas. grad_norm_ratio = ratio BRUT PRÉ-NORMALISATION.
        j = rng.integers(0, N_A)
        u_r, t_r = X_A[j], Y_A[j]
        if args.bras == "non_contingent":
            t_r = Y_A[rng.permutation(N_A)[j]]
        gR = 2 * (fusion(u_r, W, b, lamb=0.0) - t_r)
        if args.bras == "non_contingent" and args.norme_appariee:
            gR_c = 2 * (fusion(u_r, W, b, lamb=0.0) - Y_A[j])
            n_c = np.linalg.norm(np.outer(gR_c, u_r))
            n_r = np.linalg.norm(np.outer(gR, u_r))
            grad_ratios.append(float(n_c / max(n_r, 1e-12)))
            if n_r > 1e-12:
                gR *= n_c / max(n_r, 1e-12)
        if args.bras == "gele":
            continue  # W gelé : weight_delta = 0 EXACTEMENT
        W -= args.lr * (np.outer(gW_brut, u) + args.beta * np.outer(gR, u_r))
        b -= args.lr * (gW_brut + args.beta * gR)

    # MÉTRIQUES PRÉ-FUSION : après la phase 2, AVANT tout appel à fusion(lamb>0).
    old_mse_brut = loss(fusion(X_A, W, b, lamb=0.0), Y_A)
    new_mse_brut = loss(fusion(X_B, W, b, lamb=0.0), Y_B)
    _labo.metrique("old_mse_brut", old_mse_brut)
    _labo.metrique("new_mse_brut", new_mse_brut)
    weight_delta = float(np.linalg.norm(W - W_avant))
    _labo.metrique("weight_delta", weight_delta)
    _labo.metrique("grad_norm_ratio", float(np.mean(grad_ratios)) if grad_ratios else 0.0)
    _labo.metrique("saturation_frac",
                   float(np.mean(np.abs(fusion(X_A, W, b, lamb=0.0)) > 0.95)))
    _labo.phase("metriques_post_fusion")

    with open("metrics.json", "w", encoding="utf-8") as f:
        json.dump({"bras": args.bras, "graine": graine,
                   "conv_phase1": conv_phase1,
                   "old_mse_brut": old_mse_brut,
                   "new_mse_brut": new_mse_brut,
                   "weight_delta": weight_delta,
                   "grad_norm_ratio": float(np.mean(grad_ratios)) if grad_ratios else 0.0,
                   "saturation_frac": float(
                       np.mean(np.abs(fusion(X_A, W, b, lamb=0.0)) > 0.95))}, f)
print("GABARIT exécuté :", args.bras, graine, old_mse_brut, new_mse_brut)
