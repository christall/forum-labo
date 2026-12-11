"""Complétion mécanique des notes (23/11/2026, échec 047)."""
import unittest

import forum


class TestNotesContributions(unittest.TestCase):
    def test_extraction(self):
        contributions = [
            {"texte": "bla"},
            {"texte": "## Notes de vérification\n- exp 212 relue par graine\n- exp 213 relue\n\n## Autre section\nx"},
        ]
        notes = forum._extraire_notes_contributions(contributions)
        self.assertIn("exp 212", notes)
        self.assertNotIn("Autre section", notes)

    def test_prend_la_plus_longue(self):
        contributions = [
            {"texte": "**Notes de vérification** : court."},
            {"texte": "**Notes de vérification** : plus longue et détaillée, avec plusieurs éléments."},
        ]
        notes = forum._extraire_notes_contributions(contributions)
        self.assertIn("plus longue", notes)

    def test_absente(self):
        self.assertEqual(forum._extraire_notes_contributions(
            [{"texte": "rien"}]),
            "" if not forum._extraire_notes_contributions([{"texte": "rien"}]) else None)


if __name__ == "__main__":
    unittest.main(verbosity=2)
