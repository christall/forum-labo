"""Outil lire_archives (23/11/2026, certification 8/8) : lecture seule des
documents de pieces-labo/, anti-traversée, liste, troncature."""
import tempfile
import unittest
from pathlib import Path

import forum


class TestLireArchives(unittest.TestCase):
    def setUp(self):
        self._dossier_original = forum.DOSSIER
        self.tmp = tempfile.mkdtemp()
        forum.DOSSIER = Path(self.tmp)
        (forum.DOSSIER / "pieces-labo").mkdir()

    def tearDown(self):
        forum.DOSSIER = self._dossier_original

    def etat_archives(self):
        return {"config": {"forum": {"outils_experimentaux": True,
                                     "lire_archives": True}}}

    def test_liste(self):
        (forum.DOSSIER / "pieces-labo" / "RESULTATS-B.md").write_text("x")
        r = forum.executer_outil("lire_archives", {}, self.etat_archives(),
                                 {"nom": "T"}, 1)
        self.assertIn("[ARCHIVES DISPONIBLES]", r)
        self.assertIn("RESULTATS-B.md", r)

    def test_lecture_et_decalage(self):
        (forum.DOSSIER / "pieces-labo" / "R.md").write_text("a" * 40000)
        r = forum.executer_outil("lire_archives", {"fichier": "R.md"},
                                 self.etat_archives(), {"nom": "T"}, 1)
        self.assertIn("[ARCHIVE RELUE — SOURCE CITABLE]", r)
        self.assertIn("caractères restants", r)
        r2 = forum.executer_outil("lire_archives",
                                  {"fichier": "R.md", "decalage": 30000},
                                  self.etat_archives(), {"nom": "T"}, 1)
        self.assertIn("à partir du caractère 30000", r2)

    def test_anti_traversee(self):
        (forum.DOSSIER / "secret.md").write_text("x")
        for nom in ("../secret.md", "/etc/passwd"):
            r = forum.executer_outil("lire_archives", {"fichier": nom},
                                     self.etat_archives(), {"nom": "T"}, 1)
            self.assertTrue(r.startswith("ERREUR"), r[:80])

    def test_desactive_sans_flag(self):
        r = forum.executer_outil(
            "lire_archives", {},
            {"config": {"forum": {"outils_experimentaux": True}}},
            {"nom": "T"}, 1)
        self.assertIn("non activée", r)


if __name__ == "__main__":
    unittest.main(verbosity=2)
