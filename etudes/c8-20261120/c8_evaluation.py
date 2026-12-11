"""c8_evaluation.py — évaluation C8 (anomalie d'acquisition à a=0), module
local isolé. N'EXÉCUTE PAS les 12 graines : fournit l'évaluation par graine,
l'archive demandée et la règle de décision fixée AVANT calcul.

Conventions reprises du protocole 67 (mêmes poids finaux, exemples et
cibles) : réseau linéaire 4→2 (W de forme (2,4), y = W@x), phase 1 sur les
cues anciens puis phase 2 sur les cues nouveaux, a=0 (cues nouveaux
orthogonaux aux anciens), λ=0.5, σ_mem=0.1, lr=0.01, 200 epochs par phase,
W initialisé par rng.standard_normal((2,4))*0.1 seedé par la graine.
Mémoire « vraie » : clés = cues anciens, valeurs = h = W_phase1@x_anciens,
gelée entre les phases.

Trois évaluations SUR LES MÊMES poids finaux, exemples et cibles :
  L_z   = MSE(z, y)            réseau seul, z = W@x
  L_att = MSE((1-λ)z, y)       sortie atténuée, lecture forcée à zéro
  L_fus = MSE((1-λ)z + λm, y)  fusion complète au même λ
Deux contrastes par graine :
  C_lecture     = L_fus − L_att   (effet de la lecture à λ fixé)
  C_attenuation = L_att − L_z     (effet de l'atténuation seule)
NOTE : L_att n'est PAS (1-λ)²·L_z (la cible reste inchangée) — la fiche
C8 corrigée le démontre ; l'attribution de l'écart à λ²·L_m seul est
retirée : l'interprétation passe par C_lecture et C_attenuation.

Règles de décision FIXÉES AVANT CALCUL (aucune calibration a posteriori) :
  ε = 0.01 (marge pratique) ;
  effet AU-DELÀ de la marge si l'IC bootstrap 95 % (rééchantillonnage des
  graines appariées, percentiles 2.5/97.5 de la médiane) est entièrement
  > +ε ou entièrement < −ε ;
  effet DANS la marge si l'IC est entièrement compris entre −ε et +ε ;
  INDÉTERMINÉ dans les autres cas, ou si moins de 8 graines appariées sont
  exploitables (chaque exclusion est consignée avec sa cause).
"""
import argparse
import json

import numpy as np

EPS = 0.01          # marge pratique, fixée avant calcul
N_GRAINES_MIN = 8   # graines appariées exploitables minimales
BOOTSTRAP = 2000    # rééchantillonnages
ALPHA = 0.05        # IC 95 %
A_VALEUR = 0.0
LAMBDA = 0.5
SIGMA_MEM = 0.1
LR = 0.01
EPOCHS = 200
N, D = 16, 8        # non utilisés ici : le protocole 67 est 4→2, 2+2 exemples


def cues_et_cibles(a):
    """Convention 67 : cue0=[1,0,0,0], cue1=[0,1,0,0] (anciens) ;
    cue2=[a,0,b,0], cue3=[0,a,0,b] avec b=sqrt(1-a²) (nouveaux) ;
    cibles [[.5,0],[0,.5],[0,.5],[.5,0]] (nouvelles échangées)."""
    b = float(np.sqrt(1.0 - a * a))
    cues = np.eye(4, dtype=float)
    cues[2] = [a, 0.0, b, 0.0]
    cues[3] = [0.0, a, 0.0, b]
    cibles = np.array([[0.5, 0.0], [0.0, 0.5], [0.0, 0.5], [0.5, 0.0]])
    return cues, cibles


def forward(W, X):
    return X @ W.T


def mse(pred, vrai):
    return float(np.mean((pred - vrai) ** 2))


def gradient_mse(W, X, y):
    n = X.shape[0]
    erreur = forward(W, X) - y
    return (2.0 / n) * (erreur.T @ X)


def lire_memoire(cles, valeurs, x, sigma):
    """Noyau gaussien normalisé (convention 66/67) ; m = 0 si aucune clé
    n'est proche (somme des poids <= 1e-12)."""
    if cles.shape[0] == 0:
        return np.zeros(valeurs.shape[1])
    diff = x - cles
    dist2 = np.sum(diff * diff, axis=1)
    poids = np.exp(-dist2 / (2.0 * sigma * sigma))
    somme = float(poids.sum())
    if somme <= 1e-12:
        return np.zeros(valeurs.shape[1])
    return (poids @ valeurs) / somme


def evaluer_graine(graine, a=A_VALEUR, lam=LAMBDA, sigma=SIGMA_MEM,
                   lr=LR, epochs=EPOCHS):
    """Une graine complète : apprentissage phase1+phase2, mémoire gelée,
    puis les trois évaluations sur les MÊMES poids finaux/exemples/cibles.
    Renvoie un dict avec les trois pertes, les deux contrastes et les
    archives z/m/y par exemple (exemples nouveaux : l'anomalie est une
    anomalie d'acquisition ; anciens archivés aussi pour traçabilité)."""
    rng = np.random.default_rng(graine)
    cues, cibles = cues_et_cibles(a)
    X_anciens, y_anciens = cues[:2].copy(), cibles[:2].copy()
    X_nouveaux, y_nouveaux = cues[2:].copy(), cibles[2:].copy()

    W = rng.standard_normal((2, 4)) * 0.1
    for _ in range(epochs):                      # phase 1
        W = W - lr * gradient_mse(W, X_anciens, y_anciens)
    cles = X_anciens.copy()                      # mémoire « vraie », gelée
    valeurs = forward(W, X_anciens).copy()
    for _ in range(epochs):                      # phase 2
        W = W - lr * gradient_mse(W, X_nouveaux, y_nouveaux)

    # --- trois évaluations, mêmes poids finaux, mêmes exemples/cibles ---
    archives = {"exemples_nouveaux": [], "exemples_anciens": []}
    sorties = {"nouveaux": [], "anciens": []}

    def mesurer(X, y, cle_archive):
        z = forward(W, X)
        m_vect = np.array([lire_memoire(cles, valeurs, x, sigma) for x in X])
        for i in range(X.shape[0]):
            archives[cle_archive].append({
                "exemple": i,
                "z": z[i].tolist(), "m": m_vect[i].tolist(), "y": y[i].tolist()})
        att = (1.0 - lam) * z
        fus = (1.0 - lam) * z + lam * m_vect
        return (mse(z, y), mse(att, y), mse(fus, y),
                z.tolist(), m_vect.tolist(), y.tolist())

    L_z_n, L_att_n, L_fus_n, z_n, m_n, y_n = mesurer(
        X_nouveaux, y_nouveaux, "exemples_nouveaux")
    L_z_a, L_att_a, L_fus_a, _, _, _ = mesurer(
        X_anciens, y_anciens, "exemples_anciens")

    return {"graine": graine,
            "L_z": L_z_n, "L_att": L_att_n, "L_fus": L_fus_n,
            "C_lecture": L_fus_n - L_att_n,
            "C_attenuation": L_att_n - L_z_n,
            "pertes_anciens": {"L_z": L_z_a, "L_att": L_att_a, "L_fus": L_fus_a},
            "archives": archives,
            "exclue": False, "cause_exclusion": None}


def analyser(resultats):
    """Règle de décision fixée avant calcul, sur les graines exploitables.
    Exclusions consignées avec leur cause. Renvoie le rapport complet."""
    exploitables = [r for r in resultats if not r.get("exclue")]
    exclus = [{"graine": r["graine"], "cause": r.get("cause_exclusion")}
              for r in resultats if r.get("exclue")]
    if len(exploitables) < N_GRAINES_MIN:
        return {"decision": "indéterminé",
                "raison": f"moins de {N_GRAINES_MIN} graines exploitables "
                          f"({len(exploitables)})",
                "exclusions": exclus, "n": len(exploitables)}
    rapport = {"exclusions": exclus, "n": len(exploitables)}
    for nom, cle in (("C_lecture", "C_lecture"),
                     ("C_attenuation", "C_attenuation")):
        valeurs = np.array([r[cle] for r in exploitables], dtype=float)
        med = float(np.median(valeurs))
        rng = np.random.default_rng(0)  # graine de bootstrap FIXE (reproductible)
        mediaines_boot = []
        for _ in range(BOOTSTRAP):
            echantillon = rng.choice(valeurs, size=len(valeurs), replace=True)
            mediaines_boot.append(np.median(echantillon))
        lo, hi = (float(np.percentile(mediaines_boot, 100 * ALPHA / 2)),
                  float(np.percentile(mediaines_boot, 100 * (1 - ALPHA / 2))))
        if lo > EPS:
            decision = "au-delà de la marge (+)"
        elif hi < -EPS:
            decision = "au-delà de la marge (−)"
        elif -EPS <= lo and hi <= EPS:
            decision = "dans la marge"
        else:
            decision = "indéterminé"
        rapport[nom] = {"mediane": med, "IC95": [lo, hi],
                        "decision": decision, "epsilon": EPS}
    return rapport


def main():
    ap = argparse.ArgumentParser(
        description="Évaluation C8 — commande prévue pour les 12 graines "
                    "(NON exécutée : --graines 12 reste à lancer sur décision).")
    ap.add_argument("--graines", type=int, default=12)
    ap.add_argument("--sortie", default="c8_resultats.json")
    args = ap.parse_args()
    resultats = [evaluer_graine(g) for g in range(args.graines)]
    rapport = analyser(resultats)
    with open(args.sortie, "w", encoding="utf-8") as f:
        json.dump({"graines": resultats, "rapport": rapport}, f,
                  ensure_ascii=False, indent=2)
    print(json.dumps(rapport, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
