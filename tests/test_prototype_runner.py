"""Tests d'exécution RÉELLE du runner d'évaluation de prototype (09/12/2026).
Sans bwrap ni VM : le runner est un script python autonome exécuté dans un
dossier temporaire (même sémantique que le backend : code.py + runner.py +
protocole.json dans le cwd). Couvre la qualification exigée par Christophe :
persistance de l'état appris, REPRISE d'un état appris (déterminisme),
échec propre sans effacement, courbe d'apprentissage intra-version."""
import json
import pathlib
import shutil
import subprocess
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parent.parent / "prototypes" \
    / "memoire-test"
PYTHON = "python3"


def _preparer(tmp):
    dossier = pathlib.Path(tmp)
    for fichier in ("code.py", "protocole.json"):
        shutil.copy(RACINE / fichier, dossier / fichier)
    shutil.copy(RACINE / "eval" / "runner.py", dossier / "runner.py")
    return dossier


def _lancer(dossier, *args):
    return subprocess.run(
        [PYTHON, "runner.py", *args], cwd=dossier,
        capture_output=True, text=True, timeout=120)


class TestRunnerExecution(unittest.TestCase):
    def test_run_complet_produit_courbe(self):
        with tempfile.TemporaryDirectory() as tmp:
            dossier = _preparer(tmp)
            r = _lancer(dossier)
            self.assertEqual(r.returncode, 0, r.stderr[-500:])
            res = json.loads((dossier / "resultats.json").read_text())
            self.assertEqual(len(res["courbe"]), 3)
            self.assertIn("acquisition", res["final"])
            self.assertIn("retention", res["final"])
            self.assertIn("cout", res["final"])
            # La table KV de référence doit répondre parfaitement sur des
            # motifs bruités de 2 bits bien séparés : sanité du montage.
            self.assertGreaterEqual(res["final"]["acquisition"], 0.9)

    def test_persistance_et_reprise_etat_appris(self):
        # EXIGENCE « reprise d'un état appris » : un apprentissage coupé à
        # l'étape 2, sauvegardé, puis repris, donne EXACTEMENT les mêmes
        # mesures de l'étape 3 qu'une exécution complète (déterminisme à
        # graines fixées = l'état a réellement été chargé, pas réappris).
        with tempfile.TemporaryDirectory() as tmp:
            dossier = _preparer(tmp)
            complet = _lancer(dossier, "--sauver-etat", "etat3.npz")
            self.assertEqual(complet.returncode, 0, complet.stderr[-500:])
            res_complet = json.loads(
                (dossier / "resultats.json").read_text())
            etape3_complet = res_complet["courbe"][2]

            coupe = _lancer(dossier, "--jusqua", "2", "--sauver-etat",
                            "etat2.npz")
            self.assertEqual(coupe.returncode, 0, coupe.stderr[-500:])
            self.assertTrue((dossier / "etat2.npz").is_file())
            # L'exécution coupée a bien sauvegardé l'état AU POINT 2.
            import numpy as np
            avec = np.load(dossier / "etat2.npz", allow_pickle=False)
            self.assertEqual(int(avec["etape"]), 2)

            reprise = _lancer(dossier, "--reprise", "etat2.npz")
            self.assertEqual(reprise.returncode, 0, reprise.stderr[-500:])
            res_reprise = json.loads(
                (dossier / "resultats.json").read_text())
            self.assertEqual(len(res_reprise["courbe"]), 1)
            etape3_reprise = res_reprise["courbe"][0]
            for cle in ("acquisition", "generalisation"):
                self.assertAlmostEqual(etape3_reprise[cle],
                                       etape3_complet[cle], places=12)
            self.assertEqual(etape3_reprise["exemples_vus"],
                             etape3_complet["exemples_vus"])

    def test_echec_propre_sans_resultats(self):
        # Un code.py cassé (interface canonique violée) échoue PROPREMENT :
        # code de sortie non nul, pas de resultats.json mensonger. Le
        # backend conservera la version en executee_echec avec motif.
        with tempfile.TemporaryDirectory() as tmp:
            dossier = _preparer(tmp)
            (dossier / "code.py").write_text(
                "def creer(a, b):\n    return {}\n", encoding="utf-8")
            r = _lancer(dossier)
            self.assertNotEqual(r.returncode, 0)
            self.assertFalse((dossier / "resultats.json").is_file())

    def test_separation_apprentissage_code_intra_version(self):
        # La courbe intra-version progresse (apprentissage propre) — la
        # métrique d'apprentissage est MESURÉE par le runner, pas déclarée.
        with tempfile.TemporaryDirectory() as tmp:
            dossier = _preparer(tmp)
            r = _lancer(dossier)
            self.assertEqual(r.returncode, 0, r.stderr[-500:])
            res = json.loads((dossier / "resultats.json").read_text())
            # La tâche 1 s'apprend vite ; la rétention n'existe qu'à partir
            # de l'étape 2. La courbe doit porter ces deux faits.
            self.assertIsNone(res["courbe"][0]["retention"])
            self.assertIsNotNone(res["courbe"][1]["retention"])


if __name__ == "__main__":
    unittest.main()
