"""Sections « Avancement du programme » et « Coûts cumulés du laboratoire »
du rapport (23/11/2026, demande Christophe) — lues dans des fichiers tenus
par l'opérateur, jamais inventées par le modèle."""
import json
import tempfile
import unittest
from pathlib import Path

import forum


class TestEtatProgramme(unittest.TestCase):
    def setUp(self):
        self._dossier_original = forum.DOSSIER
        self.tmp = tempfile.mkdtemp()
        forum.DOSSIER = Path(self.tmp)

    def tearDown(self):
        forum.DOSSIER = self._dossier_original

    def _poser(self):
        serie = forum.DOSSIER / "serie"
        serie.mkdir(parents=True)
        (serie / "programme-avancement.yaml").write_text(
            "phase: structures élémentaires\n"
            "axes:\n"
            "  - nom: Axe clos\n    statut: clos\n    verdict: refutee\n"
            "  - nom: Axe ouvert\n    statut: ouvert\n    verdict: à mesurer\n"
            "  - nom: Axe clos 2\n    statut: clos\n    verdict: abandon\n")
        (serie / "couts-cumules.json").write_text(json.dumps(
            {"total_usd": 1.2345, "sessions": [{"mission": "025"}]}))

    def test_avancement_calcule_et_liste(self):
        self._poser()
        lignes = forum._lignes_avancement_programme()
        self.assertIsNotNone(lignes)
        self.assertTrue(lignes[0].startswith("2 axe(s)/sous-axe(s) clos sur 3 (66.7 %)"))
        self.assertIn("- clos — Axe clos : refutee", lignes)
        self.assertIn("- ouvert — Axe ouvert : à mesurer", lignes)

    def test_couts_cumules_lus(self):
        self._poser()
        lignes = forum._lignes_couts_cumules()
        self.assertIsNotNone(lignes)
        self.assertIn("**1.2345 USD** sur 1 session(s)", lignes[0])

    def test_absents_renvoient_none(self):
        forum.DOSSIER = Path(self.tmp) / "vide"
        self.assertIsNone(forum._lignes_avancement_programme())
        self.assertIsNone(forum._lignes_couts_cumules())


if __name__ == "__main__":
    unittest.main(verbosity=2)
