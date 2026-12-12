"""runner.py — exécuteur d'évaluation du prototype (OPÉRATEUR, jamais les
agents). Générique sur l'interface canonique de code.py :

  creer(dim_entree, dim_sortie) -> proto
  apprendre(proto, exemples, rng) -> None
  repondre(proto, entree) -> sortie (tableau)
  etat_vers(proto) -> dict {str: ndarray}
  etat_depuis(etat) -> proto

Usage (dans le dossier d'exécution, où code.py a été écrit par le backend) :
  python3 runner.py                          # apprentissage complet
  python3 runner.py --sauver-etat etat.npz   # + sauvegarde de l'état final
  python3 runner.py --reprise etat.npz       # repart d'un état appris
  python3 runner.py --jusqua N               # s'arrêter après N étapes

Sorties (cwd) :
  resultats.json   courbe d'apprentissage (par étape) + final + protocole
  etat.npz         si --sauver-etat : l'état appris final

Protocole (protocole.json, versionné) :
  - dim, n_taches, motifs_par_tache, pas_par_tache, bruit_bits, seeds ;
  - motifs_correles (bool) + flips_intra_tache : motifs corrélés (base ±1
    par tâche + flips) — p002 ;
  - capacite : valeur posée dans MEMOIRE_TEST_CAPACITE AVANT l'import du
    code (variable d'étude des versions bornées) ;
  - rejeu_plan : liste de (etape, tache_source) — au début de l'étape,
    ré-apprendre les motifs de la tâche source (simule la répétition ;
    c'est la compétence « conserver ce qui se répète » de p002) ;
  - metrique_retention_tache : tâche dont la rétention est suivie EN PLUS
    des moyennes (ex. 1 — la tâche répétée).
La génération des données est déterministe à protocole fixé.
"""
import argparse
import json
import os
import sys

import numpy as np

# Import DIFFÉRÉ : la capacité est posée dans l'environnement AVANT
# l'import du module (les versions bornées la lisent au niveau module).
sys.path.insert(0, ".")


def charger_protocole():
    with open("protocole.json", encoding="utf-8") as f:
        return json.load(f)


def precision(proto, paires, rng, bruit_bits):
    """Précision : la réponse de repondre est-elle le motif propre ?"""
    ok = 0
    for entree, cible in paires:
        entree_bruitee = bruiter(rng, entree, bruit_bits)
        sortie = np.asarray(code.repondre(proto, entree_bruitee)).ravel()
        if sortie.shape != cible.shape:
            continue
        ok += int(np.all(np.round(sortie) == np.round(cible)))
    return ok / len(paires)


def bruiter(rng, motif, bits):
    v = np.asarray(motif).copy()
    idx = rng.choice(len(v), size=bits, replace=False)
    v[idx] = 1.0 - v[idx] if v[idx].min() >= 0 else -v[idx]
    return v


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sauver-etat")
    p.add_argument("--reprise")
    p.add_argument("--jusqua", type=int, default=0)
    args = p.parse_args()
    proto_conf = charger_protocole()
    if proto_conf.get("capacite"):
        os.environ["MEMOIRE_TEST_CAPACITE"] = str(proto_conf["capacite"])
    global code  # noqa: PLW0603
    import code  # noqa: E402 — après la pose de l'environnement

    dim = int(proto_conf["dim"])
    n_taches = int(proto_conf["n_taches"])
    motifs_par_tache = int(proto_conf["motifs_par_tache"])
    bruit_bits = int(proto_conf["bruit_bits"])
    pas_par_tache = int(proto_conf["pas_par_tache"])
    seeds = proto_conf["seeds"]
    correles = bool(proto_conf.get("motifs_correles"))
    flips = int(proto_conf.get("flips_intra_tache", 4))
    rejeu_plan = proto_conf.get("rejeu_plan") or []
    tache_suivie = int(proto_conf.get("metrique_retention_tache", 1))

    rng_donnees = np.random.default_rng(20261209)
    taches = []
    for t in range(n_taches):
        if correles:
            base = np.where(rng_donnees.integers(0, 2, size=dim) == 0,
                            -1.0, 1.0)
            appris = []
            for _ in range(motifs_par_tache):
                m = base.copy()
                idx = rng_donnees.choice(dim, size=flips, replace=False)
                m[idx] = -m[idx]
                appris.append(m)
        else:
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
    if reprise_etape:
        # Reconstruction EXACTE du coût des étapes sautées : tâches + rejeux
        # planifiés (une reprise doit publier le même coût qu'un apprentissage
        # continu — sinon la métrique cout du protocole diffère après reprise).
        exemples_vus = reprise_etape * pas_par_tache * motifs_par_tache
        for (etape_rejeu, tache_source) in rejeu_plan:
            if int(etape_rejeu) <= reprise_etape \
                    and 1 <= int(tache_source) < int(etape_rejeu):
                exemples_vus += pas_par_tache * motifs_par_tache
    for etape in range(1, n_taches + 1):
        if etape <= reprise_etape:
            continue
        if args.jusqua and etape > args.jusqua:
            break
        rng_app = np.random.default_rng(1000 * etape + seeds[0])
        # REJEU PLANIFIÉ : ré-apprendre les motifs d'anciennes tâches au
        # début de l'étape (répétition — la consolidation se joue ici).
        for (etape_rejeu, tache_source) in rejeu_plan:
            if int(etape_rejeu) == etape and 1 <= int(tache_source) < etape:
                for pas in range(pas_par_tache):
                    code.apprendre(proto,
                                   [(m, m) for m in taches[int(tache_source) - 1]],
                                   rng_app)
                    exemples_vus += motifs_par_tache
        appris = taches[etape - 1]
        for pas in range(pas_par_tache):
            code.apprendre(proto, [(m, m) for m in appris], rng_app)
            exemples_vus += len(appris)
        rng_acq = np.random.default_rng(2000 * etape + seeds[0])
        rng_gen = np.random.default_rng(3000 * etape + seeds[0])
        acquisition = precision(proto, [(m, m) for m in appris],
                                rng_acq, bruit_bits)
        generalisation = precision(proto, [(m, m) for m in appris],
                                   rng_gen, bruit_bits)
        anciennes = [(m, m) for t in range(0, etape - 1) for m in taches[t]]
        retention = precision(proto, anciennes, rng_acq, bruit_bits) \
            if anciennes else None
        suivie = precision(proto, [(m, m) for m in taches[tache_suivie - 1]],
                           rng_acq, bruit_bits) \
            if tache_suivie < etape else None
        courbe.append({"etape": etape, "acquisition": acquisition,
                       "retention": retention,
                       "retention_tache_suivie": suivie,
                       "generalisation": generalisation,
                       "exemples_vus": exemples_vus})

    final = {}
    for cle in ("acquisition", "generalisation"):
        final[cle] = float(np.mean([c[cle] for c in courbe]))
    rets = [c["retention"] for c in courbe if c["retention"] is not None]
    suivis = [c["retention_tache_suivie"] for c in courbe
              if c["retention_tache_suivie"] is not None]
    final["retention"] = float(np.mean(rets)) if rets else None
    final["retention_tache_suivie"] = float(np.mean(suivis)) if suivis else None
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
