"""Mission 018 — flux de résolution durci : périmètre déclaré, niveau de
preuve, garde d'identité, contestation avec réouverture. Cas 015-D rejoué
sur copie. Exécuté contre les copies de l'espace isolé uniquement."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import model_canonique as mc  # noqa: E402


def inference_015D():
    """L'inférence réelle de 015-D : identité des prédictions après fusion
    avec la mémoire « vraie », à a=0, sur les cues ANCIENS."""
    return {"id": "inf-4-Concepteur-1", "agent": "Concepteur", "tour": 4,
            "statut": "INFERENCE_PROPOSED",
            "conclusion": ("à a=0, la fusion avec la mémoire vraie est "
                           "numériquement l'identité sur les cues anciens"),
            "premises": ["P1", "P2"], "convergence": "INDEPENDANT"}


class TestRefutationMalEtayee(unittest.TestCase):
    def test_refutee_sans_perimetre_refusee(self):
        """Sans périmètre déclaré, une réfutation ne passe plus."""
        reg = [inference_015D()]
        ok, motif = mc.resoudre_inference(reg, "inf-4-Concepteur-1", "refutee",
                                          "écart mesuré",
                                          preuves_contraires=["exp 66"])
        self.assertFalse(ok)
        self.assertIn("périmètre", motif)
        self.assertEqual(reg[0]["statut"], "INFERENCE_PROPOSED")

    def test_garde_identite_exige_preuve_par_exemples(self):
        """L'énoncé affirme une identité des prédictions : une preuve de
        niveau agrégé est refusée (l'égalité de MSE agrégées ne suffit pas)."""
        reg = [inference_015D()]
        ok, motif = mc.resoudre_inference(
            reg, "inf-4-Concepteur-1", "refutee", "écart mesuré",
            preuves_contraires=["exp 66, agrégat"],
            perimetre="exp 66, a=0, nouveaux vs non_selective, new_mse agrégée",
            niveau_preuve="agrege")
        self.assertFalse(ok)
        self.assertIn("identité", motif)

    def test_refutation_sur_bonne_condition_acceptee(self):
        """Véritable contradiction, sur la BONNE condition et les BONS
        exemples, avec preuve par exemples : acceptée."""
        reg = [inference_015D()]
        ok, entree = mc.resoudre_inference(
            reg, "inf-4-Concepteur-1", "refutee",
            "les valeurs par exemple diffèrent entre la fusion et la sortie seule",
            preuves_contraires=["exp 66, a=0, vraie vs sans_memoire, "
                                "old_mse par graine"],
            perimetre="exp 66, a=0, condition vraie, cues anciens, "
                      "old_mse par graine",
            niveau_preuve="exemples", agent="Critique")
        self.assertTrue(ok)
        self.assertEqual(mc.etat_inference(entree), "refutee")
        self.assertEqual(entree["resolution_perimetre"][:7], "exp 66,")

    def test_contestation_recevable_rouvre_et_conserve_historique(self):
        """Cas 015-D exact : la réfutation a été enregistrée avec un périmètre
        déclaré (la mauvaise condition) ; le Concepteur conteste avec une
        preuve → réouverture, historique conservé, état courant = ouverte."""
        reg = [inference_015D()]
        ok, _ = mc.resoudre_inference(
            reg, "inf-4-Concepteur-1", "refutee", "écart mesuré",
            preuves_contraires=["exp 66, nouveaux vs non_selective"],
            perimetre="exp 66, a=0, nouveaux vs non_selective, new_mse agrégée",
            niveau_preuve="exemples", agent="Documentaliste")
        self.assertTrue(ok)
        self.assertEqual(mc.etat_inference(reg[0]), "refutee")
        # contestation du Concepteur (dernier tour)
        ok2, entree = mc.resoudre_inference(
            reg, "inf-4-Concepteur-1", "ouverte",
            "la réfutation porte sur nouveaux vs non_selective — la mauvaise "
            "condition ; l'inférence porte sur vraie, cues anciens",
            preuves=["exp 66, a=0, vraie ≡ sans_memoire en old_mse (0,002095)"],
            agent="Concepteur")
        self.assertTrue(ok2)
        self.assertEqual(mc.etat_inference(entree), "ouverte")
        self.assertEqual(entree["statut"], "INFERENCE_UNRESOLVED")
        self.assertEqual(entree["reouvert_par"], "Concepteur")
        hist = entree["historique_resolutions"]
        self.assertEqual([h["etat"] for h in hist], ["refutee", "ouverte"])
        self.assertEqual(hist[0]["agent"], "Documentaliste")

    def test_contestation_sans_preuve_refusee(self):
        reg = [inference_015D()]
        mc.resoudre_inference(reg, "inf-4-Concepteur-1", "refutee", "r",
                              preuves_contraires=["p"],
                              perimetre="exp 66, condition vraie",
                              niveau_preuve="exemples", agent="X")
        ok, motif = mc.resoudre_inference(reg, "inf-4-Concepteur-1", "ouverte",
                                          "contester sans preuve")
        self.assertFalse(ok)
        self.assertIn("preuve", motif)
        self.assertEqual(mc.etat_inference(reg[0]), "refutee")

    def test_verifiee_d_identite_avec_preuve_exemples_acceptee(self):
        reg = [inference_015D()]
        ok, _ = mc.resoudre_inference(
            reg, "inf-4-Concepteur-1", "verifiee",
            "les valeurs par exemple coïncident",
            preuves=["exp 66, a=0, vraie, anciens, par graine"],
            perimetre="exp 66, a=0, vraie, anciens, old_mse par graine",
            niveau_preuve="exemples", agent="Concepteur")
        self.assertTrue(ok)


if __name__ == "__main__":
    unittest.main(verbosity=2)
