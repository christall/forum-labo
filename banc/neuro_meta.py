"""neuro_meta.py — banc neuro-inspiré : coefficient de plasticité APPRIS par
méta-gradient (différences finies) vs coefficient RÉGLÉ, à budget égal
(23/11/2026, série 025-027, axe B).

Question cible : « un coefficient de plasticité appris par méta-gradient
bat-il un coefficient réglé, à nombre d'opérations de règle égal ? » —
positionnée contre Miconi et al. 2018 (differentiable plasticity) et
Miconi et al. 2021/2022 (méta-méta-apprentissage). Ici le méta-gradient est
par DIFFÉRENCES FINIES (précédent : méta_apprendre du pilote C) — c'est une
version très appauvrie de Miconi 2018, et la contribution attendue est
négative et méthodologique.

Même réservoir LIF que neuro_assemblee.py (64 neurones, éligibilité, deux
tâches A puis B). Le coefficient de plasticité global m est le paramètre
méta-appris (ou réglé).

BUDGET ÉGAL PAR CONSTRUCTION : chaque bras dépense exactement
B = B_EXTRA + 2×ms_phase pas de plasticité (B_EXTRA = 1600 par défaut) :
- meta_coeff : B_EXTRA en K=20 méta-pas × 2 rollouts × ms_meta=40, puis les
  deux phases standard ;
- grille_iso : B_EXTRA en validation sur grille (5 candidats × 1 rollout de
  320 pas), puis les deux phases standard ;
- fixe_iso : m=0,5 fixe, B_EXTRA ajoutés à la phase 1 (phase1 allongée),
  phase 2 standard.

Convention du backend : --out <dossier neuf> ; metrics.json en colonnes
racine + conditions ; _labo.serie pour les prédictions.
"""
import argparse
import json
from pathlib import Path

import numpy as np

import _labo

N, N_IN, N_OUT = 64, 12, 2
TAU_V, SEUIL = 0.9, 1.0
TAU_TRACE = 0.9
TAU_E = 0.9
ETA_LECTURE = 0.5
ETA_PLAST = 0.005
M_INIT, M_MIN, M_MAX = 0.5, 0.05, 3.0
K_META = 20          # méta-pas (meta_coeff)
MS_META = 40         # pas par rollout méta
N_EVAL = 2           # rollouts moyennés par évaluation (bruit du gradient)
EPS_META = 0.1       # pas de différence finie
ETA_META = 0.3       # taux d'apprentissage du méta-gradient
GRILLE = (0.1, 0.25, 0.5, 1.0, 2.0)
B_EXTRA = 2 * K_META * MS_META * N_EVAL   # 3200 — budget des 3 bras
CIBLES = np.array([[1.0, -1.0], [-1.0, 1.0]])


def _entrainer(W_in, W_rec, W_out, patterns, ms, M, seed):
    """Apprentissage LIF + éligibilité (même boucle stabilisée que
    neuro_assemblee) ; modifie W_rec/W_out EN PLACE."""
    V = np.zeros(N)
    elig = np.zeros((N, N))
    rng_local = np.random.default_rng(seed + 1)
    trace = np.zeros(N)
    pre_suivant = np.zeros(N)
    for t in range(ms):
        pat = patterns[t % 2]
        courant = (W_in.T @ pat + 0.02 * (W_rec @ pre_suivant)
                   + 0.02 * rng_local.normal(0, 1, N))
        V = np.clip(TAU_V * V + courant, -3.0, 3.0)
        pre = (V > SEUIL).astype(float)
        V[pre > 0] = 0.0
        trace = TAU_TRACE * trace + pre
        elig = TAU_E * elig + np.outer(pre, np.ones(N))
        np.clip(elig, 0.0, 5.0, out=elig)
        if M > 0:
            W_rec += (M * ETA_PLAST) * elig * np.outer(pre, pre)
            W_rec *= 0.999
            np.clip(W_rec, -1.0, 1.0, out=W_rec)
        y = W_out @ trace
        err = CIBLES[t % 2] - y
        pas = ETA_LECTURE / (1.0 + float(trace @ trace))
        W_out += pas * np.outer(err, trace)
        np.clip(W_out, -2.0, 2.0, out=W_out)
        pre_suivant = pre


def _taux(W_in, W_rec, W_out, patterns, ms):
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


def _perte_entrainement(W_in, patterns, ms, M, seed):
    """Perte de phase 1 après entraînement complet avec le coefficient M,
    moyennée sur N_EVAL sous-graines (réseau réinitialisé à chaque
    évaluation — le méta-gradient mesure l'effet de M seul)."""
    pertes = []
    for s in range(N_EVAL):
        sous = seed + 1000 * (s + 1)
        rng = np.random.default_rng(sous)
        W_rec = rng.normal(0.0, 0.08, (N, N)) * (rng.random((N, N)) < 0.1)
        W_out = rng.normal(0.0, 0.05, (N_OUT, N))
        _entrainer(W_in, W_rec, W_out, patterns, ms, M, sous)
        pertes.append(_evaluer(W_in, W_rec, W_out, patterns, ms))
    return float(np.mean(pertes))


def main():
    p = argparse.ArgumentParser(description="Coefficient de plasticité "
                                            "méta-appris vs réglé (budget "
                                            "égal)")
    p.add_argument("--out", required=True)
    p.add_argument("--temoin", default="meta_coeff",
                   choices=["meta_coeff", "grille_iso", "fixe_iso"])
    p.add_argument("--graines", type=int, default=5)
    p.add_argument("--graine_debut", type=int, default=1000,
                   help="première graine — appariement VÉRIFIABLE (audit 031)")
    p.add_argument("--ms_phase", type=int, default=200)
    args = p.parse_args()

    out = Path(args.out)
    out.mkdir(exist_ok=False)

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
        m = M_INIT

        # Phase « réglage » du coefficient (budget B_EXTRA dans les 3 bras).
        _labo.phase("reglage")
        if args.temoin == "meta_coeff":
            for _ in range(K_META):
                plus = _perte_entrainement(W_in, P_A, MS_META, m + EPS_META, seed)
                moins = _perte_entrainement(W_in, P_A, MS_META, m - EPS_META, seed)
                m = float(np.clip(m - ETA_META * (plus - moins) / (2 * EPS_META),
                                  M_MIN, M_MAX))
        elif args.temoin == "grille_iso":
            meilleur, meilleure_perte = M_INIT, float("inf")
            ms_grille = B_EXTRA // len(GRILLE)  # 320 pas par candidat
            for cand in GRILLE:
                perte = _perte_entrainement(W_in, P_A, ms_grille, cand, seed)
                if perte < meilleure_perte:
                    meilleure_perte, meilleur = perte, cand
            m = meilleur
        # fixe_iso : m reste M_INIT, B_EXTRA reportés sur la phase 1.
        ms_phase1 = args.ms_phase + (B_EXTRA if args.temoin == "fixe_iso" else 0)

        # Phase 1 : tâche A.
        _labo.phase("phase1")
        W_rec_1 = rng.normal(0.0, 0.08, (N, N)) * (rng.random((N, N)) < 0.1)
        W_out_1 = rng.normal(0.0, 0.05, (N_OUT, N))
        _entrainer(W_in, W_rec_1, W_out_1, P_A, ms_phase1, m, seed)
        old1 = _evaluer(W_in, W_rec_1, W_out_1, P_A, args.ms_phase)
        _labo.metrique("conv_phase1", old1)

        # Phase 2 : tâche B.
        _labo.phase("phase2")
        _entrainer(W_in, W_rec_1, W_out_1, P_B, args.ms_phase, m, seed)

        # 23/11/2026 (audit 031) : PAS de fusion dans ce banc — les métriques
        # s'appellent old_mse/new_mse, sans suffixe « brut » qui laissait
        # croire à une fusion (112/113 : les deux colonnes étaient identiques).
        _labo.phase("evaluation")
        taux_A = _taux(W_in, W_rec_1, W_out_1, P_A, args.ms_phase)
        taux_B = _taux(W_in, W_rec_1, W_out_1, P_B, args.ms_phase)
        old_mse = float(np.mean((taux_A - CIBLES) ** 2))
        new_mse = float(np.mean((taux_B - CIBLES) ** 2))
        _labo.metrique("m_final", float(m))
        _labo.metrique("old_mse", old_mse)
        _labo.metrique("new_mse", new_mse)
        _labo.serie("predictions", taux_B.tolist(), cibles=CIBLES.tolist())
        _labo.serie("predictions_anciens", taux_A.tolist(), cibles=CIBLES.tolist())

        conditions.append({"temoin": args.temoin, "seed": seed,
                           "m_final": float(m),
                           "conv_phase1": old1,
                           "old_mse": old_mse, "new_mse": new_mse})

    resultat = {"conditions": conditions}
    for cle in ("temoin", "seed", "m_final", "conv_phase1",
                "old_mse", "new_mse"):
        resultat[cle] = [c[cle] for c in conditions]
    json.dump(resultat, open("metrics.json", "w"))
    json.dump(resultat, open(out / "metrics.json", "w"))


if __name__ == "__main__":
    main()
