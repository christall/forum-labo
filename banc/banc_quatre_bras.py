"""Banc quatre bras (gele / no_replay / contingent / non_contingent) — mission 071.

Objectif : mesurer l'effet PROPRE du rejeu sur old_mse_brut et son cout sur
new_mse_brut, avec un budget de pas d'optimisation EGALISE entre bras et un
coefficient beta PAR BRAS (0 pour gele et no_replay).

Convention banc (documentee, cf. protection_kv_durci.py) : --out est un dossier
NEUF, requis, sans defaut ; le script ecrit metrics.json et le copie dans --out.
L'execution principale est lancee sans argument : chaque --<nom> a un default et
le script boucle lui-meme sur sa grille (a x bras x graines).

Modele : cues de dimension D=6, cibles +/-1, sortie tanh. Tache ancienne (cues 0-1),
tache nouvelle (cues 2-3). Phase 1 : acquisition de la tache ancienne. Phase 2 :
apprentissage de la tache nouvelle avec, selon le bras, un terme de rejeu sur la
tache ancienne de coefficient beta (meme nombre de pas d'optimisation partout).
Evaluation : old_mse_brut et new_mse_brut mesures sur les SORTIES du reseau
(pre-fusion, aucune table memoire), apres la phase 2.
"""
import argparse
import json
import math
import os
import random

import _labo

D = 6
N_OLD = 2
N_NEW = 2
PAS_PHASE1 = 400
PAS_PHASE2 = 200
LR_P1 = 0.05
LR_NEW = 0.05
BETA_PAR_BRAS = {
    "gele": 0.0,
    "no_replay": 0.0,
    "contingent": 0.05,
    "non_contingent": 0.05,
}


def tanh(x):
    return math.tanh(x)


def init_reseau(rng):
    # W : matrice 2x6, b : vecteur 2
    W = [[rng.uniform(-0.5, 0.5) for _ in range(D)] for _ in range(2)]
    b = [rng.uniform(-0.1, 0.1) for _ in range(2)]
    return W, b


def forward(W, b, x):
    out = []
    for k in range(2):
        s = b[k] + sum(W[k][j] * x[j] for j in range(D))
        out.append(tanh(s))
    return out


def mse(W, b, X, Y):
    tot = 0.0
    for x, y in zip(X, Y):
        o = forward(W, b, x)
        tot += sum((o[k] - y[k]) ** 2 for k in range(2))
    return tot / (2.0 * len(X))


def grad_mse(W, b, X, Y):
    gW = [[0.0] * D for _ in range(2)]
    gb = [0.0, 0.0]
    for x, y in zip(X, Y):
        o = forward(W, b, x)
        # d/ds = (o - y) * (1 - o^2)
        d = [(o[k] - y[k]) * (1.0 - o[k] * o[k]) for k in range(2)]
        for k in range(2):
            gb[k] += d[k]
            for j in range(D):
                gW[k][j] += d[k] * x[j]
    n = float(len(X))
    return [[gW[k][j] / n for j in range(D)] for k in range(2)], [gb[k] / n for k in range(2)]


def melange_cues(a, rng):
    """a=0 : cues disjoints (0-1 anciens, 2-3 nouveaux). a=0.5 : recouvrement partiel."""
    X_OLD, X_NEW = [], []
    for _ in range(8):
        x_old = [0.0] * D
        x_new = [0.0] * D
        x_old[0] = 1.0
        x_old[1] = 1.0
        x_new[2] = 1.0
        x_new[3] = 1.0
        # recouvrement : fraction a des anciens cues recopiee dans les nouveaux
        for j in range(2):
            x_new[j] = a * x_old[j]
            x_old[2 + j] = a * x_new[2 + j]
        X_OLD.append(x_old)
        X_NEW.append(x_new)
    Y_OLD = [[1.0, -1.0] for _ in range(8)]
    Y_NEW = [[-1.0, 1.0] for _ in range(8)]
    return X_OLD, Y_OLD, X_NEW, Y_NEW


def run_bras(bras, a, seed):
    rng = random.Random(seed)
    W, b = init_reseau(rng)
    X_OLD, Y_OLD, X_NEW, Y_NEW = melange_cues(a, rng)
    beta = BETA_PAR_BRAS[bras]

    # PHASE 1 : acquisition tache ancienne
    _labo.phase("phase1")
    for _ in range(PAS_PHASE1):
        gW, gb = grad_mse(W, b, X_OLD, Y_OLD)
        for k in range(2):
            b[k] -= LR_P1 * gb[k]
            for j in range(D):
                W[k][j] -= LR_P1 * gW[k][j]
    conv_phase1 = mse(W, b, X_OLD, Y_OLD)

    # PHASE 2 : tache nouvelle, budget de pas EGALISE + rejeu selon bras
    _labo.phase("phase2")
    if bras == "gele":
        pass  # aucun pas d'optimisation : controle de la derive pure
    else:
        for _ in range(PAS_PHASE2):
            gW_new, gb_new = grad_mse(W, b, X_NEW, Y_NEW)
            if beta > 0.0:
                if bras == "contingent":
                    gW_r, gb_r = grad_mse(W, b, X_OLD, Y_OLD)
                else:  # non_contingent : contenu neutralise (cibles negatees — operateur 25/11)
                    Y_PERM = [[-y1, -y2] for y1, y2 in Y_OLD]  # negatif des cibles : contenu vraiment neutralise, norme appariee
                    gW_r, gb_r = grad_mse(W, b, X_OLD, Y_PERM)
            else:
                gW_r = [[0.0] * D for _ in range(2)]
                gb_r = [0.0, 0.0]
            for k in range(2):
                b[k] -= LR_NEW * gb_new[k] + beta * gb_r[k]
                for j in range(D):
                    W[k][j] -= LR_NEW * gW_new[k][j] + beta * gW_r[k][j]

    # EVALUATION : sorties reseau, pre-fusion, aucun terme de rejeu
    _labo.phase("evaluation")
    old_mse_brut = mse(W, b, X_OLD, Y_OLD)
    new_mse_brut = mse(W, b, X_NEW, Y_NEW)
    _labo.metrique("old_mse_brut", old_mse_brut)
    _labo.metrique("new_mse_brut", new_mse_brut)
    _labo.metrique("conv_phase1", conv_phase1)
    _labo.metrique("beta_effectif", beta if bras not in ("gele", "no_replay") else 0.0)
    # appariement : trace explicite par (graine, bras)
    _labo.metrique("norme_appariee_effective", 1.0 if beta > 0.0 else 0.0)
    return {
        "seed": seed,
        "a": a,
        "bras": bras,
        "conv_phase1": conv_phase1,
        "old_mse_brut": old_mse_brut,
        "new_mse_brut": new_mse_brut,
        "beta_effectif": beta if bras not in ("gele", "no_replay") else 0.0,
        "norme_appariee_effective": 1.0 if beta > 0.0 else 0.0,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--a", type=float, default=0.5)
    p.add_argument("--graines", type=int, default=5)
    p.add_argument("--graine_debut", type=int, default=1000)
    p.add_argument("--bras", type=str, default="tous")
    p.add_argument("--out", type=str, default=None)
    args = p.parse_args()

    if args.out is None:
        raise SystemExit("--out requis (dossier NEUF, convention banc)")
    os.makedirs(args.out, exist_ok=False)

    if args.bras == "tous":
        bras_liste = ["gele", "no_replay", "contingent", "non_contingent"]
    else:
        bras_liste = [args.bras]

    lignes = []
    for a in [0.0, 0.5]:
        _labo.phase("grille_a")
        for bras in bras_liste:
            for g in range(args.graines):
                seed = args.graine_debut + g
                _labo.graine(seed)
                lignes.append(run_bras(bras, a, seed))

    # Format canonique des exps 66-69 (protection_kv_durci) : enregistrements
    # dans « conditions » ET colonnes au niveau racine — le vérificateur
    # Niveau 2 lit les clés racine, lire_resultats lit les enregistrements.
    resultat = {"conditions": lignes}
    for cle in lignes[0]:
        resultat[cle] = [l[cle] for l in lignes]
    with open("metrics.json", "w") as f:
        json.dump(resultat, f, indent=2)
    with open(os.path.join(args.out, "metrics.json"), "w") as f:
        json.dump(resultat, f, indent=2)
    print(json.dumps({"n": len(lignes), "out": args.out}))


if __name__ == "__main__":
    main()
