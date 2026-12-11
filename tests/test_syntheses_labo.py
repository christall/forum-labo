"""Outil mettre_a_jour_synthese (24/11/2026) : le labo tient ses synthèses."""
import tempfile
import unittest
from pathlib import Path

import forum


class TestSynthesesLabo(unittest.TestCase):
    def setUp(self):
        self._dossier_original = forum.DOSSIER
        self.tmp = tempfile.mkdtemp()
        forum.DOSSIER = Path(self.tmp)
        (forum.DOSSIER / "pieces-labo").mkdir()

    def tearDown(self):
        forum.DOSSIER = self._dossier_original

    def etat(self):
        return {"config": {"forum": {"outils_experimentaux": True,
                                     "mettre_a_jour_synthese": True}}}

    def test_technique_ecrite_et_structure(self):
        contenu = ("# S\n\n**Structure et fonctionnement.** " + "x" * 80
                   + "\n\n**Possède (établi).** " + "y" * 80
                   + "\n\n**Ne possède PAS.** " + "z" * 80)
        r = forum.executer_outil(
            "mettre_a_jour_synthese", {"type": "technique", "contenu": contenu},
            self.etat(), {"nom": "T"}, 1)
        self.assertIn("[SYNTHÈSE MISE À JOUR]", r)
        fichier = forum.DOSSIER / "pieces-labo" / "SYNTHESE-TECHNIQUE.md"
        self.assertTrue(fichier.is_file())
        self.assertIn("Structure et fonctionnement", fichier.read_text())

    def test_structure_incomplete_refusee(self):
        r = forum.executer_outil(
            "mettre_a_jour_synthese", {"type": "technique", "contenu": "court"},
            self.etat(), {"nom": "T"}, 1)
        self.assertTrue(r.startswith("ERREUR"), r[:80])

    def test_banalisee(self):
        contenu = ("Ce qu'on a testé : " + "x" * 80 + ".\n\n"
                   "Ce qu'on a établi : " + "y" * 80 + ".\n\n"
                   "Ce qui reste ouvert : " + "z" * 80 + ".")
        r = forum.executer_outil(
            "mettre_a_jour_synthese", {"type": "banalisee", "contenu": contenu},
            self.etat(), {"nom": "T"}, 1)
        self.assertIn("[SYNTHÈSE MISE À JOUR]", r)
        self.assertTrue((forum.DOSSIER / "pieces-labo"
                         / "SYNTHESE-BANALISEE.md").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
