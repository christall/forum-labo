"""Correctif 015-B — attribution des statuts expérimentaux par CLAUSE.

Quatre cas exigés : la phrase exacte du faux positif 015-B, une
contradiction explicite, une contradiction sur liste, une formulation
ambiguë. Plus : le faux positif ne doit PAS se retrouver dans les raisons
du gate (ce que lit la synthèse de réconciliation)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import model_canonique as mc  # noqa: E402

STATUTS = {66: "EXPERIMENT_VALID", 67: "EXPERIMENT_VALID",
           68: "EXPERIMENT_VALID", 69: "EXPERIMENT_VALID",
           65: "EXPERIMENT_INVALID", 64: "EXPERIMENT_INVALID"}
VALIDES = [66, 67, 68, 69]


def couv(texte, lectures=None):
    contributions = [{"agent": "Critique", "texte": texte}]
    return mc.verifier_couverture_preuves(
        contributions, VALIDES, lectures or {}, STATUTS)


class TestAttributionStatuts(unittest.TestCase):
    def test_phrase_exacte_015B_aucun_statut_perime(self):
        """« seules 66, 67, 68, 69 sont EXPERIMENT_VALID. 65 et 64 sont
        EXPERIMENT_INVALID » : VALID qualifie 66-69, INVALID qualifie 65/64 —
        aucune contradiction avec le registre, aucune alerte sur 66."""
        r = couv("seules 66, 67, 68, 69 sont EXPERIMENT_VALID. "
                 "65 et 64 sont EXPERIMENT_INVALID")
        self.assertEqual(r["statuts_perimes"], [])
        self.assertEqual(r["statuts_ambigus"], [])

    def test_contradiction_explicite_detectee(self):
        r = couv("L'expérience 66 est invalide : son protocole ne teste rien.")
        self.assertEqual([s["experience_id"] for s in r["statuts_perimes"]], [66])
        self.assertEqual(r["statuts_ambigus"], [])

    def test_contradiction_sur_liste_detectee_pour_les_valides_seuls(self):
        """« 66 et 67 sont invalides » : les deux sont VALID au registre →
        deux contradictions. « 65 et 64 sont invalides » : conformes."""
        r = couv("Les expériences 66 et 67 sont invalides.")
        self.assertEqual(sorted(s["experience_id"] for s in r["statuts_perimes"]),
                         [66, 67])
        r2 = couv("Les expériences 65 et 64 sont invalides.")
        self.assertEqual(r2["statuts_perimes"], [])
        self.assertEqual(r2["statuts_ambigus"], [])

    def test_formulation_ambigue_sans_identifiant(self):
        """Marqueur sans identifiant rattachable → ambiguïté signalée,
        jamais une contradiction."""
        r = couv("Certaines expériences sont invalides.")
        self.assertEqual(r["statuts_perimes"], [])
        self.assertEqual(len(r["statuts_ambigus"]), 1)

    def test_formulation_ambigue_modalisateur(self):
        """« 66 est peut-être invalide » → ambiguïté (incertitude), pas de
        contradiction établie."""
        r = couv("L'expérience 66 est peut-être invalide.")
        self.assertEqual(r["statuts_perimes"], [])
        self.assertEqual(len(r["statuts_ambigus"]), 1)

    def test_le_gate_ne_propage_pas_le_faux_motif(self):
        """Le faux positif 015-B ne doit pas apparaître dans les raisons du
        gate (c'est ce que lit la synthèse de réconciliation)."""
        r = couv("seules 66, 67, 68, 69 sont EXPERIMENT_VALID. "
                 "65 et 64 sont EXPERIMENT_INVALID")
        etat = {"config": {"forum": {"outils_experimentaux": True},
                           "integrite_modele": {"gate": {"propositions": ["P1"]}}},
                "modele_canonique": mc.modele_vide(),
                "mission_conflit": [], "question_active": "Q",
                "arbitrage_integrite": {}, "controle_livrable": {},
                "registre_inferences": [], "seo_demand_status": None,
                "couverture_preuves": r}
        gate = mc.composants_gate(etat, [])
        for raison in gate.get("raisons", []):
            self.assertNotIn("contredit par le registre", raison)
            self.assertNotIn("déclarée invalide", raison)
        comp = gate["composants"]["couverture_preuves"]
        self.assertNotEqual(comp["statut"], "REJECTED")

    def test_ambiguite_du_gate_est_un_hold_non_confirmatif(self):
        r = couv("Certaines expériences sont invalides.")
        etat = {"config": {"forum": {"outils_experimentaux": True},
                           "integrite_modele": {"gate": {"propositions": ["P1"]}}},
                "modele_canonique": mc.modele_vide(),
                "mission_conflit": [], "question_active": "Q",
                "arbitrage_integrite": {}, "controle_livrable": {},
                "registre_inferences": [], "seo_demand_status": None,
                "couverture_preuves": r}
        gate = mc.composants_gate(etat, [])
        comp = gate["composants"]["couverture_preuves"]
        self.assertEqual(comp["statut"], "HOLD")
        self.assertIn("ambigu", comp["detail"].lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
