"""runner.py — exécuteur d'évaluation du prototype (OPÉRATEUR, jamais les
agents). Générique sur l'interface canonique de code.py :

  creer(dim_entree, dim_sortie) -> proto
  apprendre(proto, exemples, rng) -> None      (une passe, exemples = liste
                                                de tableaux (entree, cible))
  repondre(proto, entree) -> sortie (tableau)
  etat_vers(proto) -> dict {str: ndarray}
  etat_depuis(etat) -> proto

Usage (dans le dossier d'exécution, où code.py a été écrit par le backend) :
  python3 runner.py                          # apprentissage complet
  python3 runner.py --sauver-etat etat.npz   # + sauvegarde de l'état final
  python3 runner.py --reprise etat.npz       # repart d'un état appris
                                             # (apprentissage PROLONGÉ)

Sorties (cwd) :
  resultats.json   courbe d'apprentissage (par étape) + final + protocole
  etat.npz         si --sauver-etat : l'état appris final (reprise possible)

Tâche de démonstration : mémoire associative sur motifs binaires. Chaque
étape mémorise des motifs ; on mesure l'acquisition (motifs de la tâche
courante, versions bruitées), la rétention (motifs des étapes antérieures,
versions bruitées) et la généralisation (bruitage tiré avec une graine de
test DIFFÉRENTE — jamais vu en apprentissage). Le coût = exemples vus
cumulés. Les données sont générées ici, déterministes à protocole fixé.
"""
import argparse
import json
import sys

import numpy as np

# Importé du cwd (le backend y écrit code.py avant d'exécuter ce runner).
sys.path.insert(0, ".")
import code  # noqa: E402


def charger_protocole():
    with open("protocole.json", encoding="utf-8") as f:
        return json.load(f)


def motifs(proto, rng, n, dim, pas):
    """n motifs binaires de dimension dim, un par pas d'apprentissage."""
    return [rng.integers(0, 2, size=dim).astype(float) for _ in range(n)]


def bruiter(rng, motif, bits):
    v = motif.copy()
    idx = rng.choice(len(v), size=bits, replace=False)
    v[idx] = 1.0 - v[idx]
    return v


def precision(proto, paires, rng, bruit_bits):
    """Précision : la réponse de repondre est-elle le motif propre ?"""
    ok = 0
    for entree, cible in paires:
        entree_bruitee = bruiter(rng, entree, bruit_bits)
        sortie = np.asarray(code.repondre(proto, entree_bruitee)).ravel()
        if sortie.shape != cible.shape:
            continue
        ok += int(np.all(sortie.round() == cible))
    return ok / len(paires)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sauver-etat")
    p.add_argument("--reprise")
    p.add_argument("--jusqua", type=int, default=0,
                   help="s'arrêter après N étapes (0 = toutes) — pour "
                        "tester la reprise partielle d'un état appris")
    args = p.parse_args()
    proto_conf = charger_protocole()
    dim = int(proto_conf["dim"])
    n_taches = int(proto_conf["n_taches"])
    motifs_par_tache = int(proto_conf["motifs_par_tache"])
    bruit_bits = int(proto_conf["bruit_bits"])
    pas_par_tache = int(proto_conf["pas_par_tache"])
    seeds = proto_conf["seeds"]

    rng_donnees = np.random.default_rng(20261209)
    taches = []
    for t in range(n_taches):
        appris = [rng_donnees.integers(0, 2, size=dim).astype(float)
                  for _ in range(motifs_par_tache)]
        taches.append(appris)

    proto = code.creer(dim, dim)
    reprise_etape = 0
    if args.reprise:
        avec = np.load(args.reprise, allow_pickle=False)
        etat = {k: avec[k] for k in avec.files if k != "etape"}
        proto = code.etat_depuis(etat)
        reprise_etape = int(avec["etape"])

    courbe = []
    exemples_vus = 0
    for etape in range(1, n_taches + 1):
        if etape <= reprise_etape:
            # Reprise : on ne réapprend pas les étapes déjà faites. Le coût
            # cumulé est reconstruit depuis le protocole (déterministe).
            exemples_vus = reprise_etape * pas_par_tache * motifs_par_tache
            continue
        if args.jusqua and etape > args.jusqua:
            break
        rng_app = np.random.default_rng(1000 * etape + seeds[0])
        appris = taches[etape - 1]
        for pas in range(pas_par_tache):
            exemples = [(m, m) for m in appris]
            code.apprendre(proto, exemples, rng_app)
            exemples_vus += len(exemples)
        rng_acq = np.random.default_rng(2000 * etape + seeds[0])
        rng_gen = np.random.default_rng(3000 * etape + seeds[0])  # jamais vu
        acquisition = precision(proto, [(m, m) for m in appris],
                                rng_acq, bruit_bits)
        generalisation = precision(proto, [(m, m) for m in appris],
                                   rng_gen, bruit_bits)
        anciennes = [(m, m) for t in range(0, etape - 1) for m in taches[t]]
        retention = precision(proto, anciennes, rng_acq, bruit_bits) \
            if anciennes else None
        courbe.append({"etape": etape, "acquisition": acquisition,
                       "retention": retention,
                       "generalisation": generalisation,
                       "exemples_vus": exemples_vus})

    final = {}
    for cle in ("acquisition", "generalisation"):
        final[cle] = float(np.mean([c[cle] for c in courbe]))
    rets = [c["retention"] for c in courbe if c["retention"] is not None]
    final["retention"] = float(np.mean(rets)) if rets else None
    final["cout"] = float(exemples_vus)

    resultats = {"protocole": proto_conf["version"],
                 "seeds": seeds,
                 "reprise": (args.reprise, reprise_etape),
                 "courbe": courbe,
                 "final": final}
    with open("resultats.json", "w", encoding="utf-8") as f:
        json.dump(resultats, f, indent=2)

    if args.sauver_etat:
        etat = code.etat_vers(proto)
        etape_finale = args.jusqua or n_taches
        np.savez(args.sauver_etat, etape=np.array(etape_finale), **etat)


if __name__ == "__main__":
    main()
