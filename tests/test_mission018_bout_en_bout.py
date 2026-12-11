"""Mission 018bis — vérification de bout en bout, du chemin normal de
l'outil (forum.outil_resoudre_inference) jusqu'au gate et au rendu du
rapport. Modèle simulé : aucun appel API. Exécuté contre les copies de
l'espace isolé uniquement."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import forum  # noqa: E402
import model_canonique as mc  # noqa: E402


def etat_015D():
    return {"config": {"forum": {"outils_experimentaux": True,
                                 "resoudre_inference": True}},
            "registre_inferences": [{
                "id": "inf-4-Concepteur-1", "agent": "Concepteur", "tour": 4,
                "statut": "INFERENCE_PROPOSED",
                "conclusion": ("à a=0, la fusion avec la mémoire vraie est "
                               "numériquement l'identité sur les cues anciens"),
                "premises": ["P1", "P2"], "convergence": "INDEPENDANT",
                "impact": "OPERATIONAL"}],
            "evenements_fichier": None}


class TestBoutEnBout018(unittest.TestCase):
    def test_chemin_normal_outil_refutation_puis_contestation(self):
        """Cas 015-D par le chemin NORMAL de l'outil : la réfutation cite
        nouveaux/non_selective (mauvaise condition), la contestation arrive
        au dernier tour par l'outil — l'état courant redevient « ouverte »,
        l'historique conserve la réfutation initiale, la preuve et la
        contestation."""
        etat = etat_015D()
        r1 = forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "refutee",
             "raison": "les métriques brutes montrent des écarts",
             "preuves_contraires": ["exp 66, a=0, nouveaux vs non_selective"],
             "perimetre": "exp 66, a=0, nouveaux vs non_selective, new_mse",
             "niveau_preuve": "exemples"},
            etat, {"nom": "Documentaliste"}, 5)
        self.assertIn("INFÉRENCE RÉSOLUE", r1)
        inf = etat["registre_inferences"][0]
        self.assertEqual(mc.etat_inference(inf), "refutee")
        # contestation au dernier tour, par l'outil
        r2 = forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "ouverte",
             "raison": ("la réfutation cite la mauvaise condition "
                        "(nouveaux vs non_selective) ; l'énoncé porte sur "
                        "vraie, a=0, anciens"),
             "preuves": ["exp 66, a=0, vraie ≡ sans_memoire en old_mse"]},
            etat, {"nom": "Concepteur"}, 5)
        self.assertIn("INFÉRENCE RÉSOLUE", r2)
        self.assertEqual(mc.etat_inference(inf), "ouverte")
        self.assertEqual(inf["statut"], "INFERENCE_UNRESOLVED")
        hist = inf["historique_resolutions"]
        self.assertEqual([h["etat"] for h in hist], ["refutee", "ouverte"])
        self.assertEqual(hist[0]["agent"], "Documentaliste")
        self.assertEqual(hist[0]["perimetre"],
                         "exp 66, a=0, nouveaux vs non_selective, new_mse")
        self.assertIn("exp 66, a=0, nouveaux vs non_selective",
                      hist[0]["preuves_contraires"][0])

    def test_gate_lit_letat_rouvert(self):
        """L'inférence rouvert est bloquante : le gate la lit comme ouverte
        (HOLD), la consigne d'inférences ouvertes la montre, la synthèse
        reçoit son état « ouverte »."""
        etat = etat_015D()
        forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "refutee",
             "raison": "écarts mesurés",
             "preuves_contraires": ["p"],
             "perimetre": "exp 66, mauvais témoins",
             "niveau_preuve": "exemples"},
            etat, {"nom": "Documentaliste"}, 5)
        forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "ouverte",
             "raison": "mauvaise condition",
             "preuves": ["exp 66, vraie"]},
            etat, {"nom": "Concepteur"}, 5)
        bloquantes = mc._inferences_bloquantes({}, etat["registre_inferences"])
        self.assertEqual([i["id"] for i in bloquantes],
                         ["inf-4-Concepteur-1"])
        consigne = forum._consigne_inferences_ouvertes(etat["registre_inferences"])
        self.assertIn("inf-4-Concepteur-1", consigne)

    def test_rapport_presente_la_refutation_comme_historique_contestee(self):
        """Le rendu du rapport montre l'état courant (ouverte), la
        RÉOUVERTE et l'historique complet — la réfutation initiale reste
        visible comme décision historique contestée."""
        etat = etat_015D()
        forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "refutee",
             "raison": "écarts mesurés",
             "preuves_contraires": ["exp 66, nouveaux vs non_selective"],
             "perimetre": "exp 66, a=0, nouveaux vs non_selective",
             "niveau_preuve": "exemples"},
            etat, {"nom": "Documentaliste"}, 5)
        forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "ouverte",
             "raison": "mauvaise condition citée",
             "preuves": ["exp 66, vraie, anciens"]},
            etat, {"nom": "Concepteur"}, 5)
        lignes = forum._lignes_inferences(etat["registre_inferences"])
        texte = "\n".join(lignes)
        self.assertIn("état : ouverte", texte)
        self.assertIn("RÉOUVERTE par Concepteur", texte)
        self.assertIn("Historique des résolutions : refutee (Documentaliste) ; "
                      "ouverte (Concepteur)", texte)
        self.assertIn("INFERENCE_UNRESOLVED", texte)

    def test_refutation_valide_bonne_condition(self):
        """Réfutation appuyée sur la BONNE condition et les BONS exemples :
        acceptée, et le gate ne bloque plus."""
        etat = etat_015D()
        r = forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "refutee",
             "raison": "les valeurs par exemple diffèrent",
             "preuves_contraires": ["exp 66, a=0, vraie vs sans_memoire, "
                                    "old_mse par graine"],
             "perimetre": "exp 66, a=0, vraie, anciens, par graine",
             "niveau_preuve": "exemples"},
            etat, {"nom": "Critique"}, 5)
        self.assertIn("INFÉRENCE RÉSOLUE", r)
        self.assertEqual(mc.etat_inference(etat["registre_inferences"][0]),
                         "refutee")
        self.assertEqual(mc._inferences_bloquantes({},
                          etat["registre_inferences"]), [])

    def test_egalite_mse_agregee_ne_conclut_pas_une_identite(self):
        """Ce que le code vérifie (mécanique) : une inférence d'identité
        résolue avec une preuve agrégée est REFUSÉE. Ce qui relève du
        jugement des agents : la correspondance entre le périmètre déclaré
        et l'énoncé (tranchée par la contestation, pas mécaniquement)."""
        etat = etat_015D()
        r = forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "refutee",
             "raison": "les MSE agrégées diffèrent",
             "preuves_contraires": ["exp 66, agrégats"],
             "perimetre": "exp 66, agrégats",
             "niveau_preuve": "agrege"},
            etat, {"nom": "Documentaliste"}, 5)
        self.assertIn("RÉSOLUTION REFUSÉE", r)
        self.assertIn("identité", r)


if __name__ == "__main__":
    unittest.main(verbosity=2)


class TestIdentitePredictions(unittest.TestCase):
    """Mission 018bis point 1 : la réfutation d'une identité des prédictions
    doit MONTRER les prédictions sur un même exemple, dans la bonne
    condition — et une preuve de MSE agrégées par graine est refusée."""

    def test_refutation_avec_predictions_sur_meme_exemple_acceptee(self):
        etat = etat_015D()
        preuve = ("exp 66, a=0, vraie, anciens, exemple 0 : fusion=[0.501, "
                  "0.002] vs réseau seul=[0.498, 0.001] — les prédictions "
                  "diffèrent sur le même exemple")
        r = forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "refutee",
             "raison": "les prédictions diffèrent exemple par exemple",
             "preuves_contraires": [preuve],
             "perimetre": "exp 66, a=0, vraie, anciens, exemple 0, sorties",
             "niveau_preuve": "exemples"},
            etat, {"nom": "Critique"}, 5)
        self.assertIn("INFÉRENCE RÉSOLUE", r)
        self.assertEqual(mc.etat_inference(etat["registre_inferences"][0]),
                         "refutee")
        self.assertIn("exemple 0",
                      etat["registre_inferences"][0]["preuves_contraires"][0])

    def test_mse_agregees_par_graine_refusees_pour_une_identite(self):
        """Cas négatif : des MSE agrégées PAR GRAINE restent des agrégats —
        elles ne montrent pas les prédictions exemple par exemple, et la
        garde d'identité les refuse."""
        etat = etat_015D()
        r = forum.outil_resoudre_inference(
            {"inference_id": "inf-4-Concepteur-1", "etat": "refutee",
             "raison": "les MSE par graine diffèrent",
             "preuves_contraires": ["exp 66, a=0, vraie : old_mse par graine "
                                    "= [0.0021, 0.0020, ...]"],
             "perimetre": "exp 66, a=0, vraie, anciens, old_mse par graine",
             "niveau_preuve": "agrege"},
            etat, {"nom": "Documentaliste"}, 5)
        self.assertIn("RÉSOLUTION REFUSÉE", r)
        self.assertIn("identité", r)
        self.assertEqual(mc.etat_inference(etat["registre_inferences"][0]),
                         "ouverte")
