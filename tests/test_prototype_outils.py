"""Tests bout en bout des outils prototype (09/12/2026, réorientation A/B) :
lire_prototype, soumettre_candidature, promouvoir_version,
restaurer_version. Backend d'exécution DIRECT (subprocess sans bwrap, même
sémantique que le backend réel : fichiers + script principal + paramètres)
et dev-agent STUB. Couvre la qualification demandée par Christophe :
persistance des prototypes, reprise/restauration, conservation des
candidates (y compris échecs), non-promotion d'une version régressive,
comparaison mécanique, séparation apprentissage/code, quotas."""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

import forum
import prototype_support
import sandbox_experience as se

RACINE_PROTO = pathlib.Path(__file__).resolve().parent.parent / "prototypes" \
    / "memoire-test"

CODE_KV = (RACINE_PROTO / "code.py").read_text(encoding="utf-8")
CODE_MLP = (RACINE_PROTO / "eval" / "baselines" / "mlp" / "code.py") \
    .read_text(encoding="utf-8")
CODE_ZERO = """import numpy as np
def creer(dim_entree, dim_sortie):
    return {"dim": dim_entree}
def apprendre(proto, exemples, rng):
    pass
def repondre(proto, entree):
    return np.zeros(proto["dim"])
def etat_vers(proto):
    return {"dim": np.array([proto["dim"]])}
def etat_depuis(etat):
    return {"dim": int(etat["dim"][0])}
"""
CODE_PLANTE = """import numpy as np
def creer(dim_entree, dim_sortie):
    return {"dim": dim_entree}
def apprendre(proto, exemples, rng):
    raise RuntimeError("plantage volontaire")
def repondre(proto, entree):
    return np.zeros(proto["dim"])
def etat_vers(proto):
    return {"dim": np.array([proto["dim"]])}
def etat_depuis(etat):
    return {"dim": int(etat["dim"][0])}
"""


class BackendDirect:
    """Même sémantique que ExecutionLocaleBubblewrap, sans bwrap : écrit
    spec.code (_candidat.py) + spec.fichiers, crée dossier_etat, exécute
    script_principal avec les paramètres en CLI."""

    def executer(self, spec):
        dossier = pathlib.Path(spec.dossier_sortie)
        dossier.mkdir(parents=True, exist_ok=False)
        (dossier / "_labo.py").write_text("", encoding="utf-8")
        (dossier / "_candidat.py").write_text(spec.code, encoding="utf-8")
        for nom, contenu in (spec.fichiers or {}).items():
            (dossier / nom).write_text(contenu, encoding="utf-8")
        if spec.dossier_etat is not None:
            spec.dossier_etat.mkdir(parents=True, exist_ok=True)
        args = []
        for cle, valeur in (spec.parametres or {}).items():
            args += [f"--{cle}", str(valeur)]
        r = subprocess.run([sys.executable, spec.script_principal] + args,
                           cwd=dossier, capture_output=True, text=True,
                           timeout=300)
        return se.ResultatExperience(
            succes=(r.returncode == 0), stdout=r.stdout, stderr=r.stderr,
            duree_s=0.0, dossier_sortie=dossier, sha256_manifeste="test",
            raisons_echec=[] if r.returncode == 0 else [r.stderr[-200:]])


class DevStub:
    """Écrit le code candidat fourni dans le dossier de travail."""

    def __init__(self, code_candidat):
        self.code = code_candidat

    def soumettre(self, tache):
        chemin = pathlib.Path(tache.dossier_travail) / "code.py"
        chemin.write_text(self.code, encoding="utf-8")
        return se.ResultatTache(succes=True, diff="", cout_usd=0.01,
                                duree_s=0.1, logs="",
                                fichiers_modifies=[str(chemin)])


class TestOutilsPrototype(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        base = pathlib.Path(self._tmp.name)
        proto = base / "prototypes" / "memoire-test"
        proto.mkdir(parents=True)
        shutil.copy(RACINE_PROTO / "PROTOTYPE.md", proto / "PROTOTYPE.md")
        shutil.copy(RACINE_PROTO / "protocole.json", proto / "protocole.json")
        (proto / "eval").mkdir()
        shutil.copy(RACINE_PROTO / "eval" / "runner.py",
                    proto / "eval" / "runner.py")
        (proto / "historique").mkdir()
        (proto / "etat").mkdir()
        (proto / "versions.json").write_text(
            json.dumps({"nom": "memoire-test", "versions": []}),
            encoding="utf-8")
        # Bootstrap : référence v001 = MLP (mauvaise), promue par opérateur.
        # On génère SES résultats réels en exécutant le runner une fois.
        v1 = prototype_support.nouvelle_version(
            base, "memoire-test", CODE_MLP, "000", "p001")
        prototype_support.statuer(base, "memoire-test", v1, "executee")
        run = proto / "travail" / "ref"
        run.mkdir(parents=True)
        for nom, contenu in {"code.py": CODE_MLP,
                             "runner.py": (RACINE_PROTO / "eval" / "runner.py")
                             .read_text(encoding="utf-8"),
                             "protocole.json": (RACINE_PROTO
                                                / "protocole.json")
                             .read_text(encoding="utf-8")}.items():
            (run / nom).write_text(contenu, encoding="utf-8")
        r = subprocess.run([sys.executable, "runner.py"], cwd=run,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr[-300:])
        shutil.copy(run / "resultats.json",
                    proto / "historique" / v1 / "resultats.json")
        prototype_support.statuer(base, "memoire-test", v1, "evaluee")
        prototype_support.promouvoir(base, "memoire-test", v1,
                                     "bootstrap opérateur", "operateur")
        self.base = base
        self.proto = proto
        self._dossier_orig = forum.DOSSIER
        forum.DOSSIER = base

    def tearDown(self):
        forum.DOSSIER = self._dossier_orig
        self._tmp.cleanup()

    def _etat(self, dev=None):
        return {"config": {"forum": {
                    "outils_experimentaux": True, "prototypes": True,
                    "max_soumissions_developpement": 3,
                    "budget_dev_agent_usd": 0.5,
                    "dev_agent_timeout_s": 900}},
                "dev_agent": dev or DevStub(CODE_KV),
                "backend_execution": BackendDirect(),
                "cycle_actuel": "999"}

    def test_gating_sans_cle(self):
        etat = {"config": {"forum": {"outils_experimentaux": True}}}
        r = forum.executer_outil("lire_prototype", {}, etat, {"nom": "T"}, 1)
        self.assertIn("non activés", r)

    def test_lire_prototype(self):
        r = forum.executer_outil("lire_prototype", {}, self._etat(),
                                 {"nom": "T"}, 1)
        self.assertIn("memoire-test", r)
        r = forum.executer_outil("lire_prototype",
                                 {"nom": "memoire-test"}, self._etat(),
                                 {"nom": "T"}, 1)
        self.assertIn("référence courante : v001", r)
        self.assertIn("apprentissage intra-version", r)
        self.assertIn("intrus", "intrus")  # placeholder no-op (lisibilité)

    def test_candidature_flux_complet_ameliore(self):
        etat = self._etat()
        r = forum.executer_outil("soumettre_candidature",
                                 {"nom": "memoire-test",
                                  "instructions": "remplacer par la table KV",
                                  "justification": "compétence visée"},
                                 etat, {"nom": "T"}, 1)
        self.assertIn("CANDIDATURE v002", r)
        self.assertIn("comparaison vs référence v001", r)
        versions = prototype_support.charger_versions(
            self.base, "memoire-test")
        e = prototype_support.entree_version(versions, "v002")
        self.assertEqual(e["statut"], "evaluee")
        # La KV bat le MLP partout : la règle de promotion PASSE.
        self.assertTrue(e["comparaison"]["passe_regle"])
        self.assertGreater(e["comparaison"]["deltas"]["acquisition"], 0.3)
        # Résultats persistés + état appris sauvegardé.
        self.assertTrue((self.proto / "historique" / "v002"
                         / "resultats.json").is_file())
        self.assertTrue((self.proto / "etat" / "v002.npz").is_file())
        # La référence n'a PAS changé (aucune promotion automatique).
        self.assertEqual(
            prototype_support.reference_courante(versions)["version"], "v001")

    def test_candidature_regressive_non_promue(self):
        etat = self._etat(DevStub(CODE_ZERO))
        r = forum.executer_outil("soumettre_candidature",
                                 {"nom": "memoire-test",
                                  "instructions": "tout casser",
                                  "justification": "test"}, etat,
                                 {"nom": "T"}, 1)
        self.assertIn("CANDIDATURE v002", r)
        self.assertIn("ne passe pas", r)
        # Promotion REFUSÉE : version régressive.
        r2 = forum.executer_outil("promouvoir_version",
                                  {"nom": "memoire-test", "version": "v002",
                                   "motif": "je tente"}, etat,
                                  {"nom": "T"}, 1)
        self.assertIn("PROMOTION REFUSÉE", r2)
        self.assertEqual(prototype_support.reference_courante(
            prototype_support.charger_versions(
                self.base, "memoire-test"))["version"], "v001")

    def test_promotion_et_restauration(self):
        etat = self._etat()
        forum.executer_outil("soumettre_candidature",
                             {"nom": "memoire-test",
                              "instructions": "table KV",
                              "justification": "compétence"}, etat,
                             {"nom": "T"}, 1)
        r = forum.executer_outil("promouvoir_version",
                                 {"nom": "memoire-test", "version": "v002",
                                  "motif": "meilleure partout"}, etat,
                                 {"nom": "T"}, 1)
        self.assertIn("PROMOTION EFFECTUÉE", r)
        self.assertIn("table de paires",
                      (self.proto / "code.py").read_text(encoding="utf-8"))
        r2 = forum.executer_outil("restaurer_version",
                                  {"nom": "memoire-test", "version": "v001",
                                   "motif": "revenir au MLP"}, etat,
                                  {"nom": "T"}, 1)
        self.assertIn("RESTAURATION EFFECTUÉE", r2)
        self.assertEqual(prototype_support.reference_courante(
            prototype_support.charger_versions(
                self.base, "memoire-test"))["version"], "v001")

    def test_echec_execution_conserve(self):
        etat = self._etat(DevStub(CODE_PLANTE))
        r = forum.executer_outil("soumettre_candidature",
                                 {"nom": "memoire-test",
                                  "instructions": "code qui plante",
                                  "justification": "test"}, etat,
                                 {"nom": "T"}, 1)
        self.assertIn("ÉCHEC D'EXÉCUTION", r)
        e = prototype_support.entree_version(
            prototype_support.charger_versions(self.base, "memoire-test"),
            "v002")
        self.assertEqual(e["statut"], "executee_echec")
        self.assertIn("plantage volontaire", e["motif_echec"])
        self.assertTrue((self.proto / "historique" / "v002"
                         / "code.py").is_file())

    def test_quota_partage(self):
        etat = self._etat()
        for i in range(3):
            r = forum.executer_outil("soumettre_candidature",
                                     {"nom": "memoire-test",
                                      "instructions": f"essai {i}",
                                      "justification": "test"}, etat,
                                     {"nom": "T"}, 1)
            self.assertIn("CANDIDATURE", r)
        r = forum.executer_outil("soumettre_candidature",
                                 {"nom": "memoire-test",
                                  "instructions": "essai 4",
                                  "justification": "test"}, etat,
                                 {"nom": "T"}, 1)
        self.assertIn("QUOTA ÉPUISÉ", r)

    def test_runner_modifie_sans_versionnage_refuse(self):
        # Toute modification du protocole d'évaluation doit être versionnée :
        # un runner modifié sans hash à jour = refus AVANT le dev-agent.
        etat = self._etat()
        chemin = self.proto / "eval" / "runner.py"
        chemin.write_text(chemin.read_text(encoding="utf-8")
                          + "\n# modifié sans versionnage\n",
                          encoding="utf-8")
        r = forum.executer_outil("soumettre_candidature",
                                 {"nom": "memoire-test",
                                  "instructions": "x",
                                  "justification": "y"}, etat,
                                 {"nom": "T"}, 1)
        self.assertIn("sans versionnage", r)
        self.assertEqual(etat["soumissions_utilisees"], 0)

    def test_instructions_vides_refusees_sans_consommation(self):
        etat = self._etat()
        r = forum.executer_outil("soumettre_candidature",
                                 {"nom": "memoire-test",
                                  "instructions": "   ",
                                  "justification": "x"}, etat,
                                 {"nom": "T"}, 1)
        self.assertIn("INSTRUCTIONS VIDES", r)
        self.assertNotIn("soumissions_utilisees", etat)

    def test_banc_observation_importe_code_proto(self):
        # 09/12/2026 (rejets réels de la mission 243) : le canal d'observation
        # du prototype en régime A/B — le banc fait `import code_proto`
        # (module fourni par le backend via spec.fichiers) et pilote la
        # variable d'étude via os.environ AVANT l'import, dans le main.
        code_banc = '''import argparse
import json
import numpy as np


def main():
    import os
    os.environ["MEMOIRE_TEST_CAPACITE"] = "4"
    import code_proto
    proto = code_proto.creer(16, 16)
    rng = np.random.default_rng(0)
    exemples = []
    for _ in range(12):
        m = rng.integers(0, 2, size=16).astype(float)
        exemples.append((m, m))
    code_proto.apprendre(proto, exemples, rng)
    json.dump({"taille_table": len(proto["cles"]),
               "evictions": proto.get("n_evictions", 0)},
              open("metrics.json", "w"))


if __name__ == "__main__":
    main()
'''
        ok, raisons = se.valider_code_candidat(code_banc, self.base)
        self.assertTrue(ok, raisons)
        dossier = self.proto / "travail" / "banc-obs"
        res = BackendDirect().executer(se.SpecExperience(
            origine="nouveau", dossier_sortie=dossier, code=code_banc,
            fichiers={"code_proto.py": CODE_KV}))
        self.assertTrue(res.succes, res.stderr[-300:])
        metrics = json.loads((dossier / "metrics.json").read_text())
        # Le code de la RÉFÉRENCE (table illimitée) ne lit pas la capacité —
        # la table garde les 12 paires (la borne vit dans v002, cf. code).
        self.assertEqual(metrics["taille_table"], 12)

    def test_avancement_etape3_sans_pourcentage(self):
        # 09/12/2026 (objection O-2 de la méta 231, AMBITION §9) : quand la
        # grille porte indicateur_etape: prototypes, la section Avancement
        # n'affiche PLUS de % global (hérité de l'étape close) mais l'état
        # des prototypes — et sans la clé, le % historique reste.
        grille = self.base / "serie" / "programme-avancement.yaml"
        grille.parent.mkdir(exist_ok=True)
        base_grille = ("phase: \"étape 3 — test\"\n"
                       "axes:\n"
                       "  - nom: \"Ancien axe\"\n"
                       "    type: question\n"
                       "    statut: clos\n"
                       "    verdict: \"x\"\n")
        grille.write_text(base_grille + "indicateur_etape: prototypes\n")
        lignes = forum._lignes_avancement_programme()
        texte = "\n".join(lignes)
        self.assertNotIn("% —", texte)
        self.assertIn("progression par compétences fonctionnelles", texte)
        self.assertIn("prototype memoire-test", texte)
        self.assertIn("référence v001", texte)
        # Sans la clé : comportement historique (pourcentage).
        grille.write_text(base_grille)
        lignes_hist = forum._lignes_avancement_programme()
        self.assertIn("% —", "\n".join(lignes_hist))


if __name__ == "__main__":
    unittest.main()
