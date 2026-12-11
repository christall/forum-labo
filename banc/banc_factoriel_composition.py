"""Banc factoriel de COMPOSITION — plan 2×2 (+ extensions) des mécanismes
certifiés (opérateur, 08/12/2026, demandé par Christophe).

Réseau tanh 6→2, deux tâches séquentielles A puis B (cibles ±1, 8 exemplaires
identiques par tâche — leçon 164). Six bras, UN banc pour toute la matrice
de la feuille de route 173 :
  - nul        : apprentissage de B sans protection (témoin plancher) ;
  - rejeu      : rejeu contingent de A dans les POIDS pendant B ;
  - si         : consolidation synaptique SI (importance ∝ gradients² de A) ;
  - kv         : mémoire externe KV de A fusionnée à la SORTIE (λ=0.5) ;
  - rejeu_si   : composition 1 — rejeu (poids) × SI (poids) ;
  - rejeu_kv   : composition 2 — rejeu (poids) + KV (sortie).

BUDGET D'ÉTAT COMPTÉ : chaque bras émet `n_scalaires_etat` (rejeu =
taille_tampon × 8 scalaires par exemplaire ; kv = taille_table × 8 ; si =
nombre de paramètres du réseau ; compositions = somme). Le contraste à
budget égal entre bras est le SUJET du contrat — ce banc le rend possible,
il ne le décide pas.

SIGNATURE CAUSALE (observation O3) : `norme_terme_importance` = norme du
terme SI réellement ajouté à la mise à jour pendant B — > 0 si et
seulement si le canal SI agit au moment mesuré ; `kv_active` = 1 si la
fusion λ > 0.

MÉTRIQUES (moments exacts, attestés _labo) :
  old_mse_brut      — erreur sur A dans les POIDS, APRÈS l'apprentissage
                      de B, AVANT fusion (la rétention réelle) ;
  old_mse_fusionne  — erreur sur A APRÈS fusion KV (ce que le système
                      affiche) — n'est PAS la rétention ;
  new_mse_brut      — erreur sur B après B (l'acquisition, O4) ;
  conv_phase1       — erreur finale sur A à la fin de la phase A
                      (contrôle de convergence, jamais une rétention).

ARGUMENTS (tous lus, defaults) : --bras (défaut nul), --graines (défaut 5),
--graine_debut (défaut 0), --taille_tampon (défaut 8, exemplaires de A
rejoués par lot), --taille_table (défaut 8, entrées KV), --lambda (défaut
0.5), --lr (défaut 0.5), --pas (défaut 400, pas SGD par tâche).
"""
import argparse
import json
import math
import random
from pathlib import Path

import numpy as np

from _labo import graine, parametre, phase
from _labo import metrique as _metrique_labo

_METRIQUES_COURANTES = {}


def metrique(nom, valeur):
    """Atteste dans _labo ET dans metrics.json (leçon R : même nom)."""
    _metrique_labo(nom, valeur)
    _METRIQUES_COURANTES[nom] = valeur

# ------------------------------------------------------------------ données
N_ENTREES, N_SORTIES = 6, 2
N_PARAMS = N_ENTREES * N_SORTIES + N_SORTIES  # W (6×2) + b (2) = 14
C1, C2 = 1.0, -1.0  # cibles ±1


def _taches():
    """Tâche A = pattern 1, tâche B = pattern 2 (exemples répétés 8×)."""
    a = np.zeros((8, N_ENTREES))
    a[:, 0] = 1.0
    b = np.zeros((8, N_ENTREES))
    b[:, 1] = 1.0
    y_a = np.full((8, N_SORTIES), C1)
    y_b = np.full((8, N_SORTIES), C2)
    return (a, y_a), (b, y_b)


def _avant(x, w, b):
    return np.tanh(x @ w + b)


def _mse(sortie, y):
    return float(np.mean((sortie - y) ** 2))


# --------------------------------------------------------------- mécanismes
def _construire_kv(tache_a, taille_table):
    """Table KV : clés = exemplaires de A, valeurs = cibles de A (λ fusion)."""
    x_a, y_a = tache_a
    n = min(taille_table, len(x_a))
    return x_a[:n].copy(), y_a[:n].copy()


def _fusion_kv(sortie, x, k, v, lam):
    """Sortie fusionnée : (1−λ)·réseau + λ·valeur de la clé la plus proche."""
    if lam <= 0 or len(k) == 0:
        return sortie
    scores = x @ k.T
    idx = np.argmax(scores, axis=1)
    return (1.0 - lam) * sortie + lam * v[idx]


def _importance_si(tache_a, w, b, lr, pas, taille_tampon):
    """Importance SI : somme des gradients² accumulés sur la tâche A
    (passe avant sur A, comme l'apprentissage réel)."""
    (x_a, y_a), _ = tache_a
    omega_w = np.zeros_like(w)
    omega_b = np.zeros_like(b)
    for _ in range(pas):
        s = _avant(x_a, w, b)
        e = s - y_a
        grad_w = (x_a.T @ (e * (1 - s ** 2))) / len(x_a)
        grad_b = np.mean(e * (1 - s ** 2), axis=0)
        omega_w += grad_w ** 2
        omega_b += grad_b ** 2
        w -= lr * grad_w
        b -= lr * grad_b
    return omega_w, omega_b


# ------------------------------------------------------------------ run
def _run_un(args):
    (x_a, y_a), (x_b, y_b) = args["taches"]
    bras = args["bras"]
    lam = args["lambda"] if bras in ("kv", "rejeu_kv") else 0.0
    tampon = args["taille_tampon"]
    table = args["taille_table"]

    rng = np.random.default_rng(args["graine_debut"])
    w = rng.normal(0.0, 0.1, (N_ENTREES, N_SORTIES))
    b = rng.normal(0.0, 0.1, (N_SORTIES,))

    # ---- phase A : apprentissage de la tâche A
    phase("apprentissage_A")
    for _ in range(args["pas"]):
        s = _avant(x_a, w, b)
        e = s - y_a
        w -= args["lr"] * (x_a.T @ (e * (1 - s ** 2))) / len(x_a)
        b -= args["lr"] * np.mean(e * (1 - s ** 2), axis=0)
    metrique("conv_phase1", _mse(_avant(x_a, w, b), y_a))

    # SI : importance accumulée sur A (canal gelé pendant B)
    omega_w = omega_b = None
    if bras in ("si", "rejeu_si"):
        parametre("importance", "gradients2_sur_A")
        omega_w, omega_b = _importance_si(
            ((x_a, y_a), (x_b, y_b)), w.copy(), b.copy(),
            args["lr"], args["pas"], tampon)

    # KV : table construite sur A (figée pendant B)
    kv = None
    if lam > 0:
        parametre("kv", "table_sur_A")
        kv = _construire_kv((x_a, y_a), table)

    # ---- phase B : apprentissage de la tâche B, mécanismes actifs
    phase("apprentissage_B")
    w_a = w.copy()
    b_a = b.copy()
    n_scalaires = 0
    for _ in range(args["pas"]):
        s = _avant(x_b, w, b)
        e = s - y_b
        g_w = (x_b.T @ (e * (1 - s ** 2))) / len(x_b)
        g_b = np.mean(e * (1 - s ** 2), axis=0)
        terme_si = 0.0
        accum_terme_si = 0.0
        if bras in ("si", "rejeu_si"):
            dw = (w - w_a)
            db = (b - b_a)
            terme_si = (omega_w * dw).sum() + (omega_b * db).sum()
            accum_terme_si += abs(terme_si)
            g_w = g_w + args["lr"] * omega_w * dw
            g_b = g_b + args["lr"] * omega_b * db
        w -= args["lr"] * g_w
        b -= args["lr"] * g_b
        if bras in ("rejeu", "rejeu_si", "rejeu_kv"):
            idx = np.arange(len(x_a))
            choix = idx[:tampon] if tampon <= len(x_a) else idx
            s_r = _avant(x_a[choix], w, b)
            e_r = s_r - y_a[choix]
            w -= args["lr"] * (x_a[choix].T @ (e_r * (1 - s_r ** 2))) / len(choix)
            b -= args["lr"] * np.mean(e_r * (1 - s_r ** 2), axis=0)
            n_scalaires += int(len(choix)) * (N_ENTREES + N_SORTIES)
    if bras in ("si", "rejeu_si"):
        metrique("norme_terme_importance",
                 float(accum_terme_si))  # signature causale : >0 si canal a agi
        n_scalaires += N_PARAMS
    if lam > 0:
        metrique("kv_active", 1.0)
        n_scalaires += int(len(kv[0])) * (N_ENTREES + N_SORTIES)
    metrique("n_scalaires_etat", n_scalaires)

    # ---- évaluation : la rétention est mesurée ICI, pré-fusion
    phase("evaluation")
    sortie_a = _avant(x_a, w, b)
    metrique("old_mse_brut", _mse(sortie_a, y_a))
    if lam > 0:
        metrique("old_mse_fusionne",
                 _mse(_fusion_kv(sortie_a, x_a, kv[0], kv[1], lam), y_a))
    metrique("new_mse_brut", _mse(_avant(x_b, w, b), y_b))

    # metrics.json (ligne par condition, lisible par lire_resultats)
    ligne = {"bras": bras, "graine": args["graine_debut"],
             "taille_tampon": tampon, "taille_table": table,
             "lambda": lam}
    ligne.update(_METRIQUES_COURANTES)
    _METRIQUES_COURANTES.clear()
    return ligne


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bras", default="nul",
                    choices=["nul", "rejeu", "si", "kv", "rejeu_si",
                             "rejeu_kv"])
    ap.add_argument("--graines", type=int, default=5)
    ap.add_argument("--graine_debut", type=int, default=0)
    ap.add_argument("--taille_tampon", type=int, default=8)
    ap.add_argument("--taille_table", type=int, default=8)
    ap.add_argument("--lam", type=float, default=0.5,
                    help="force de fusion KV (mot-clé lambda interdit comme nom d'option)")
    ap.add_argument("--lr", type=float, default=0.5)
    ap.add_argument("--pas", type=int, default=400)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    lignes = []
    taches = _taches()
    for g in range(args.graine_debut, args.graine_debut + args.graines):
        graine(g)
        parametre("bras", args.bras)
        lignes.append(_run_un({
            "taches": taches, "bras": args.bras, "lambda": args.lam,
            "taille_tampon": args.taille_tampon,
            "taille_table": args.taille_table,
            "graine_debut": g, "lr": args.lr, "pas": args.pas}))
    sortie = Path(args.out)
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / "metrics.json").write_text(
        json.dumps({"conditions": ["bras", "graine"], "colonnes": [
            c for c in lignes[0]] if lignes else [], "lignes": lignes},
            indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
