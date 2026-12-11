"""Autonomie d'arrêt (23/11/2026) : DECISION ARRET + santé de session."""
import unittest

import forum
import model_canonique as mc


class TestSanteSession(unittest.TestCase):
    def test_saine(self):
        etat = {"compteur": {"appels": 10, "echecs": 0}, "incidents": []}
        ligne = forum._ligne_sante_session(etat)
        self.assertIn("0/10 appels en échec (0 %)", ligne)
        self.assertIn("DRIFT_NONE", ligne)
        self.assertNotIn("Session dégradée", ligne)

    def test_degradee_propose_arret(self):
        etat = {"compteur": {"appels": 10, "echecs": 4},
                "incidents": ["a", "b", "c"],
                "niveau_derive_cumul": "DRIFT_MINOR"}
        ligne = forum._ligne_sante_session(etat)
        self.assertIn("40 %", ligne)
        self.assertIn("3 incident(s)", ligne)
        self.assertIn("DRIFT_MINOR", ligne)
        self.assertIn("DECISION ARRET", ligne)

    def test_compteur_vide(self):
        ligne = forum._ligne_sante_session({})
        self.assertIn("0/0 appels", ligne)


class TestDecisionArret(unittest.TestCase):
    def test_derniere_compte(self):
        contributions = [
            {"texte": "DECISION ARRET : technique — santé dégradée"},
            {"texte": "je retire mon arrêt, la santé est revenue"},
            {"texte": "DECISION ARRET : données insuffisantes"},
        ]
        self.assertEqual(mc.extraire_decision_arret(contributions),
                         "données insuffisantes")

    def test_absente(self):
        contributions = [{"texte": "DECISION P1 : SOUTENUE — ..."}]
        self.assertIsNone(mc.extraire_decision_arret(contributions))

    def test_formats_variants(self):
        self.assertEqual(
            mc.extraire_decision_arret([{"texte": "DECISION ARRET — motif"}]),
            "motif")
        self.assertEqual(
            mc.extraire_decision_arret([{"texte": "DECISION ARRET= motif"}]),
            "motif")


if __name__ == "__main__":
    unittest.main(verbosity=2)
