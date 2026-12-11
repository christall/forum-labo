"""neuro_assemblee.py — banc neuro-inspiré minimal (21/11/2026, mandat
Christophe « chantier banc neuro-inspiré minimal »).

Premier banc du laboratoire avec des ingrédients de neuroscience : neurones
LIF (leaky integrate-and-fire) discrets, plasticité à éligibilité
pré-synaptique, signal de modulation global (le « neuromodulateur »), et une
mémoire externe clé-valeur en témoin d'assemblage. La question cible :
l'ASSEMBLAGE éligibilité + modulation + mémoire apporte-t-il une fonction que
ses composants séparés n'ont pas ? (positionné contre Miconi et al. 2018,
differentiable plasticity).

Ce n'est PAS un modèle de cerveau : 64 neurones, pas de dynamique
conductance, pas d'homéostasie, pas de topologie corticale. Les
revendications restent bornées à ce banc (invariant du programme).

Convention du backend : --out <dossier neuf> transmis systématiquement ;
metrics.json écrit dans le CWD (format colonnes racine + conditions,
relisible par lire_resultats) et en copie dans --out.
"""
import argparse
import json
from pathlib import Path

import numpy as np

import _labo

N, N_IN, N_OUT = 64, 12, 2
TAU_V, SEUIL = 0.9, 1.0
TAU_TRACE = 0.9   # trace de taux exponentielle
TAU_E = 0.9          # décroissance de l'éligibilité
ETA_LECTURE = 0.5    # LMS normalisé de la lecture
ETA_PLAST = 0.005    # amplitude de base de la plasticité
MOD_FIXE = 0.5
LAMBDA_KV = 0.5
CIBLES = np.array([[1.0, -1.0], [-1.0, 1.0]])


def _entrainer(W_in, W_rec, W_out, patterns, ms, M, seed):
    """Apprentissage : plasticité éligibilité sur W_rec + LMS sur W_out.
    Modifie W_rec et W_out EN PLACE."""
    V = np.zeros(N)
    elig = np.zeros((N, N))
    rng_local = np.random.default_rng(seed + 1)  # bruit d'entrée apparié
    trace = np.zeros(N)
    pre_suivant = np.zeros(N)
    for t in range(ms):
        pat = patterns[t % 2]
        courant = (W_in.T @ pat + 0.02 * (W_rec @ pre_suivant)
                   + 0.02 * rng_local.normal(0, 1, N))
        V = np.clip(TAU_V * V + courant, -3.0, 3.0)
        pre = (V > SEUIL).astype(float)
        V[pre > 0] = 0.0
        # trace de taux exponentielle (lecture)
        trace = TAU_TRACE * trace + pre
        # éligibilité pré-synaptique plafonnée
        elig = TAU_E * elig + np.outer(pre, np.ones(N))
        np.clip(elig, 0.0, 5.0, out=elig)
        # plasticité récurrente bornée
        if M > 0:
            W_rec += (M * ETA_PLAST) * elig * np.outer(pre, pre)
            W_rec *= 0.999
            np.clip(W_rec, -1.0, 1.0, out=W_rec)
        # lecture LMS normalisée bornée (comme le LMS de B)
        y = W_out @ trace
        err = CIBLES[t % 2] - y
        pas = ETA_LECTURE / (1.0 + float(trace @ trace))
        W_out += pas * np.outer(err, trace)
        np.clip(W_out, -2.0, 2.0, out=W_out)
        pre_suivant = pre


def _taux(W_in, W_rec, W_out, patterns, ms):
    """Taux de sortie (moyenne sur la fenêtre), sans plasticité."""
    V = np.zeros(N)
    trace = np.zeros(N)
    pre = np.zeros(N)
    taux_acc = np.zeros((2, N_OUT))
    compte = np.zeros(2)
    for t in range(ms):
        pat = patterns[t % 2]
        courant = W_in.T @ pat + 0.02 * (W_rec @ pre)
        V = np.clip(TAU_V * V + courant, -3.0, 3.0)
        pre = (V > SEUIL).astype(float)
        V[pre > 0] = 0.0
        trace = TAU_TRACE * trace + pre
        taux_acc[t % 2] += W_out @ trace
        compte[t % 2] += 1
    return taux_acc / compte[:, None]


def _evaluer(W_in, W_rec, W_out, patterns, ms):
    return float(np.mean((_taux(W_in, W_rec, W_out, patterns, ms)
                          - CIBLES) ** 2))


def _simuler(W_in, W_rec, W_out, patterns, ms, M, seed):
    W_r = W_rec.copy()
    W_o = W_out.copy()
    _entrainer(W_in, W_r, W_o, patterns, ms, M, seed)
    return _evaluer(W_in, W_r, W_o, patterns, ms)


def _kv(patterns, clefs, valeurs):
    """Lecture mémoire KV : similarité cosinus, softmax sélectif."""
    sims = patterns @ clefs.T
    w = np.exp(sims / 0.1)
    w = w / w.sum(axis=1, keepdims=True)
    return w @ valeurs


def main():
    p = argparse.ArgumentParser(description="Assemblage neuro-inspiré "
                                            "minimal (LIF + éligibilité + "
                                            "modulation + mémoire KV)")
    p.add_argument("--out", required=True, help="dossier NEUF de copie")
    # 23/11/2026 (audit 031) : sans_memoire RETIRÉ — c'était un alias exact
    # de modulation_fixe (3 métriques identiques aux 5 graines, 106 vs 110).
    p.add_argument("--temoin", default="modulation_fixe",
                   choices=["modulation_fixe", "modulation_apprise",
                            "sans_eligibilite", "memoire_externe"])
    p.add_argument("--graines", type=int, default=5)
    p.add_argument("--graine_debut", type=int, default=1000,
                   help="première graine — rend l'appariement VÉRIFIABLE "
                        "(audit 031 : seule la longueur était paramétrable)")
    p.add_argument("--ms_phase", type=int, default=200)
    args = p.parse_args()

    out = Path(args.out)
    out.mkdir(exist_ok=False)

    # Deux tâches : chacune deux patterns de 12 canaux (codage binaire
    # épars), cibles de taux [1,0] / [0,1].
    P_A = np.zeros((2, N_IN)); P_A[0, 0:6] = 1.0; P_A[1, 6:12] = 1.0
    P_B = np.zeros((2, N_IN)); P_B[0, 0:4] = 1.0; P_B[0, 8:12] = 1.0
    P_B[1, 4:12] = 1.0

    conditions = []
    for g in range(args.graines):
        seed = args.graine_debut + g
        rng = np.random.default_rng(seed)
        _labo.graine(seed)
        _labo.parametre("temoin", args.temoin)

        W_in = rng.normal(0.0, 0.5, (N_IN, N))
        W_rec = rng.normal(0.0, 0.08, (N, N)) * (rng.random((N, N)) < 0.1)
        W_out = rng.normal(0.0, 0.05, (N_OUT, N))

        mod = args.temoin
        M = MOD_FIXE
        if mod == "modulation_apprise":
            meilleur, meilleure_perte = MOD_FIXE, float("inf")
            for cand in (0.1, 0.25, 0.5, 1.0, 2.0):
                perte = _simuler(W_in, W_rec, W_out, P_A, args.ms_phase,
                                 cand, seed)
                if perte < meilleure_perte:
                    meilleure_perte, meilleur = perte, cand
            M = meilleur
        if mod == "sans_eligibilite":
            M = 0.0

        # Phase 1 : tâche A.
        _labo.phase("phase1")
        W_rec_1, W_out_1 = W_rec.copy(), W_out.copy()
        _entrainer(W_in, W_rec_1, W_out_1, P_A, args.ms_phase, M, seed)
        old1 = _evaluer(W_in, W_rec_1, W_out_1, P_A, args.ms_phase)
        # 23/11/2026 (audit 031) : renommée conv_phase1 — c'est un CONTRÔLE
        # DE CONVERGENCE, jamais une mesure de rétention (identique entre
        # témoins par construction : la phase 1 précède la table).
        _labo.metrique("conv_phase1", old1)

        # Mémoire KV optionnelle (assemblage) : clés = patterns de la tâche A.
        _labo.phase("memoire")
        clefs = P_A.copy()
        valeurs = CIBLES.copy()
        lam = LAMBDA_KV if mod == "memoire_externe" else 0.0

        # Phase 2 : tâche B.
        _labo.phase("phase2")
        _entrainer(W_in, W_rec_1, W_out_1, P_B, args.ms_phase, M, seed)

        # Évaluation sur les DEUX tâches.
        _labo.phase("evaluation")
        taux_A = _taux(W_in, W_rec_1, W_out_1, P_A, args.ms_phase)
        taux_B = _taux(W_in, W_rec_1, W_out_1, P_B, args.ms_phase)
        # 23/11/2026 (leçon 024bis) : métrique PRÉ-fusion — la MSE brute de
        # la lecture sur la tâche A AVANT la fusion KV. Seule elle sépare
        # « retenir dans les poids » de « relire une table » (old_mse
        # post-fusion est confondu par construction).
        old_mse_brut = float(np.mean((taux_A - CIBLES) ** 2))
        y_A = (1.0 - lam) * taux_A + lam * _kv(P_A, clefs, valeurs)
        y_B = (1.0 - lam) * taux_B + lam * _kv(P_B, clefs, valeurs)
        old_mse = float(np.mean((y_A - CIBLES) ** 2))
        new_mse = float(np.mean((y_B - CIBLES) ** 2))
        _labo.metrique("old_mse_brut", old_mse_brut)
        _labo.metrique("old_mse", old_mse)
        _labo.metrique("new_mse", new_mse)
        _labo.serie("predictions", y_B.tolist(), cibles=CIBLES.tolist())
        _labo.serie("predictions_anciens", y_A.tolist(), cibles=CIBLES.tolist())

        conditions.append({"temoin": args.temoin, "seed": seed,
                           "conv_phase1": old1, "old_mse_brut": old_mse_brut,
                           "old_mse": old_mse, "new_mse": new_mse})

    resultat = {"conditions": conditions}
    for cle in ("temoin", "seed", "conv_phase1", "old_mse_brut",
                "old_mse", "new_mse"):
        resultat[cle] = [c[cle] for c in conditions]
    json.dump(resultat, open("metrics.json", "w"))
    json.dump(resultat, open(out / "metrics.json", "w"))


if __name__ == "__main__":
    main()
