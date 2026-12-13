#!/usr/bin/env python3
"""Banc opérateur de la mission 279 (12/12/2026) — vérification v007 vs v002
hors runner, réplication FIDÈLE de la boucle d'entraînement de eval/runner.py
(source de vérité p002). Métrique : retention_t1_fixe sur 12 essais FIXES
(4 motifs de la tâche 1 × 3 bruitages fixes distincts, bruit_bits=2),
mesurée après chaque étape et en final, graines 0,1,2.

Validation interne de fidélité : la graine 0 doit reproduire les
resultats.json historiques (v002 retention_tache_suivie=0.75,
v007=0.875).
"""
import importlib.util
import json

import numpy as np

ROOT = "/home/ubuntu/forum-themes/labo-autonome/prototypes/memoire-test"


def charger_protocole():
    with open(f"{ROOT}/protocole.json", encoding="utf-8") as f:
        return json.load(f)


def charger_code(version):
    chemin = f"{ROOT}/historique/{version}/code.py"
    spec = importlib.util.spec_from_file_location(f"code_{version}", chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def bruiter_fixe(motif, positions):
    v = np.asarray(motif).copy()
    for i in positions:
        v[i] = -v[i] if v.min() < 0 else 1.0 - v[i]
    return v


def precision_fixe(proto, essais, code):
    ok = 0
    for entree, cible in essais:
        sortie = np.asarray(code.repondre(proto, entree)).ravel()
        if sortie.shape != cible.shape:
            print("  ! forme inattendue:", sortie.shape, "vs", cible.shape)
            continue
        ok += int(np.all(np.round(sortie) == np.round(cible)))
    return ok, len(essais)


def generer_taches(conf):
    dim = int(conf["dim"])
    n_taches = int(conf["n_taches"])
    mpt = int(conf["motifs_par_tache"])
    correles = bool(conf.get("motifs_correles"))
    flips = int(conf.get("flips_intra_tache", 4))
    rng_donnees = np.random.default_rng(20261209)
    taches = []
    for _ in range(n_taches):
        if correles:
            base = np.where(rng_donnees.integers(0, 2, size=dim) == 0,
                            -1.0, 1.0)
            appris = []
            for _ in range(mpt):
                m = base.copy()
                idx = rng_donnees.choice(dim, size=flips, replace=False)
                m[idx] = -m[idx]
                appris.append(m)
        else:
            appris = [rng_donnees.integers(0, 2, size=dim).astype(float)
                      for _ in range(mpt)]
        taches.append(appris)
    return taches


def boucle(conf, code, seed, essais_fixes):
    """Réplique exacte de main() de eval/runner.py (génération exclue,
    passée en argument) ; renvoie proto final, courbe_fixe, rts."""
    dim = int(conf["dim"])
    n_taches = int(conf["n_taches"])
    mpt = int(conf["motifs_par_tache"])
    bruit = int(conf["bruit_bits"])
    ppt = int(conf["pas_par_tache"])
    rejeu = conf.get("rejeu_plan") or []
    suivie = int(conf.get("metrique_retention_tache", 1))
    taches = generer_taches(conf)
    proto = code.creer(dim, dim)
    exemples_vus = 0
    suivis = []
    courbe_fixe = []
    for etape in range(1, n_taches + 1):
        rng_app = np.random.default_rng(1000 * etape + seed)
        for (er, ts) in rejeu:
            if int(er) == etape and 1 <= int(ts) < etape:
                for _ in range(ppt):
                    code.apprendre(proto,
                                   [(m, m) for m in taches[int(ts) - 1]],
                                   rng_app)
                    exemples_vus += mpt
        appris = taches[etape - 1]
        for _ in range(ppt):
            code.apprendre(proto, [(m, m) for m in appris], rng_app)
            exemples_vus += len(appris)
        rng_acq = np.random.default_rng(2000 * etape + seed)
        if suivie < etape:
            ok_s = 0
            for e, c in [(m, m) for m in taches[suivie - 1]]:
                v = np.asarray(e).copy()
                idx = rng_acq.choice(len(v), size=bruit, replace=False)
                v[idx] = 1.0 - v[idx] if v[idx].min() >= 0 else -v[idx]
                s = np.asarray(code.repondre(proto, v)).ravel()
                if s.shape == c.shape:
                    ok_s += int(np.all(np.round(s) == np.round(c)))
            suivis.append(ok_s / mpt)
        ok, n = precision_fixe(proto, essais_fixes, code)
        courbe_fixe.append({"etape": etape,
                            "retention_t1_fixe": ok / n,
                            "ok": ok, "denominateur": n})
    rts = float(np.mean(suivis)) if suivis else None
    return proto, courbe_fixe, rts, exemples_vus


def main():
    conf = charger_protocole()
    v002 = charger_code("v002")
    v007 = charger_code("v007")
    dim = int(conf["dim"])

    print("=== ÉCHELON 0 (I3) : interface canonique ===")
    for nom, code in (("v002", v002), ("v007", v007)):
        manquants = [f for f in ("creer", "apprendre", "repondre",
                                 "etat_vers", "etat_depuis")
                     if not hasattr(code, f)]
        p = code.creer(dim, dim)
        rng = np.random.default_rng(42)
        code.apprendre(p, [(np.ones(dim), np.ones(dim))], rng)
        s = np.asarray(code.repondre(p, np.ones(dim))).ravel()
        etat = code.etat_vers(p)
        p2 = code.etat_depuis(etat)
        print(f"{nom}: manquants={manquants or 'aucun'} | sortie repondre "
              f"shape={s.shape} | roundtrip etat ok={p2 is not None}")

    print("\n=== ESSAIS FIXES (12) ===")
    taches = generer_taches(conf)
    essais = []
    for mi, m in enumerate(taches[0]):
        for (a, b) in ((0, 1), (2, 3), (4, 5)):
            essais.append((bruiter_fixe(m, (a, b)), m))
    assert len(essais) == 12
    print("4 motifs × 3 bruitages fixes =", len(essais), "essais")

    print("\n=== TÉMOIN sans_memoire (I4-iii) ===")
    sans = {}
    for nom, code in (("v002", v002), ("v007", v007)):
        p = code.creer(dim, dim)
        sortie_vide = np.asarray(code.repondre(p, essais[0][0])).ravel()
        ok, n = precision_fixe(p, essais, code)
        sans[nom] = ok / n
        print(f"{nom}: table vide -> repondre={sortie_vide.tolist()[:6]}... "
              f"| sans_memoire={ok}/{n}")
    # hasard calculé : motif ±1 vs sortie nulle -> 0 ; vérifions que la
    # sortie vide est bien le vecteur nul pour les deux versions.
    for nom, code in (("v002", v002), ("v007", v007)):
        p = code.creer(dim, dim)
        z = np.asarray(code.repondre(p, np.ones(dim))).ravel()
        hasard = 0.0 if not np.any(np.round(z)) else None
        print(f"{nom}: hasard calculé = {hasard} "
              f"({'sortie nulle' if hasard == 0 else 'À RECALCULER'})")

    print("\n=== COURBES retention_t1_fixe (graines 0,1,2) ===")
    resultats = {"protocole": conf["version"],
                 "essais_fixes": {"motifs": [m.tolist() for m in taches[0]],
                                  "bruitages": [[0, 1], [2, 3], [4, 5]],
                                  "denominateur": 12},
                 "versions": {}}
    for nom, code in (("v002", v002), ("v007", v007)):
        resultats["versions"][nom] = {"graines": {}}
        for seed in (0, 1, 2):
            proto, courbe, rts, cout = boucle(conf, code, seed, essais)
            resultats["versions"][nom]["graines"][str(seed)] = {
                "courbe": courbe, "rts_runner_replique": rts,
                "cout": cout}
            fin = courbe[-1]
            print(f"{nom} graine {seed}: rts(réplique runner)={rts} | "
                  f"final retention_t1_fixe={fin['retention_t1_fixe']:.4f} "
                  f"({fin['ok']}/{fin['denominateur']}) | cout={cout}")
    resultats["sans_memoire"] = sans

    print("\n=== VERDICT I6 ===")
    finals = {nom: [resultats["versions"][nom]["graines"][str(s)]
                    ["courbe"][-1]["retention_t1_fixe"] for s in (0, 1, 2)]
              for nom in ("v002", "v007")}
    moy = {nom: float(np.mean(v)) for nom, v in finals.items()}
    delta = moy["v007"] - moy["v002"]
    v002_final = moy["v002"]
    conformes = all(abs(sans[nom] - 0.0) <= 1 / 12
                    for nom in ("v002", "v007"))
    censure = v002_final >= 11 / 12
    positif = (delta >= 1 / 12) and (v002_final < 11 / 12) and conformes
    print(f"final par graine v002={finals['v002']}")
    print(f"final par graine v007={finals['v007']}")
    print(f"moyenne v002={moy['v002']:.4f}  v007={moy['v007']:.4f}  "
          f"delta={delta:+.4f} (seuil +1/12={1/12:.4f})")
    print(f"sans_memoire conforme (écart <= 1/12) : {conformes}")
    print(f"censure v002 >= 11/12 : {censure}")
    verdict = "POSITIF — rétention v007 établie hors runner" if positif \
        else ("CENSURE (I5) — tâche trop facile" if censure
              else "NÉGATIF — artefact de quantification plausible")
    print(f"VERDICT I6 : {verdict}")
    resultats["verdict_i6"] = {"finals": finals, "moyennes": moy,
                               "delta": delta, "censure": censure,
                               "positif": bool(positif), "verdict": verdict}
    with open(f"{ROOT}/verif-279-operateur/metrics.json", "w",
              encoding="utf-8") as f:
        json.dump(resultats, f, indent=2, ensure_ascii=False)
    print("\nmetrics.json écrit dans verif-279-operateur/")


if __name__ == "__main__":
    main()
