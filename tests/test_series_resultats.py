"""Option series de lire_resultats (23/11/2026, série 025-027) : relit
_labo_series.jsonl — l'identité des prédictions doit être relisible, une
MSE agrégée ne suffit jamais (I5)."""
import json
import tempfile
import unittest
from pathlib import Path

import forum


class TestLireResultatsSeries(unittest.TestCase):
    def setUp(self):
        self._dossier_original = forum.DOSSIER
        self.tmp = tempfile.mkdtemp()
        forum.DOSSIER = Path(self.tmp)

    def tearDown(self):
        forum.DOSSIER = self._dossier_original

    def etat_serie(self):
        return {"config": {"forum": {"outils_experimentaux": True,
                                     "lire_resultats": True}}}

    def _poser_serie(self, dossier):
        run = forum.DOSSIER / "experiences_labo" / dossier
        run.mkdir(parents=True)
        (run / "metrics.json").write_text(json.dumps({"old_mse": [1.0]}))
        (run / "_labo_series.jsonl").write_text(
            json.dumps({"type": "serie", "nom": "predictions",
                        "valeurs": [[0.9, -0.8], [0.1, 0.2]],
                        "cibles": [[1.0, -1.0], [-1.0, 1.0]]})
            + "\n" +
            json.dumps({"type": "serie", "nom": "predictions_anciens",
                        "valeurs": [[0.5, -0.5]]}) + "\n")

    def test_series_predictions_relues_avec_cibles(self):
        self._poser_serie("neuro-20261123-090000-000001")
        r = forum.executer_outil(
            "lire_resultats",
            {"dossier": "experiences_labo/neuro-20261123-090000-000001",
             "series": "predictions"},
            self.etat_serie(), {"nom": "T"}, 1)
        self.assertIn("[SÉRIES ARCHIVÉES RELUES]", r)
        self.assertIn("nom=predictions", r)
        self.assertIn("cibles=[[1.0, -1.0]", r)
        self.assertNotIn("predictions_anciens", r)

    def test_serie_absente_erreur_propre(self):
        self._poser_serie("neuro-20261123-090000-000002")
        r = forum.executer_outil(
            "lire_resultats",
            {"dossier": "experiences_labo/neuro-20261123-090000-000002",
             "series": "inexistante"},
            self.etat_serie(), {"nom": "T"}, 1)
        self.assertTrue(r.startswith("ERREUR : aucune série nommée"))

    def test_dossier_sans_series_erreur_propre(self):
        run = forum.DOSSIER / "experiences_labo" / "neuro-sans-serie"
        run.mkdir(parents=True)
        (run / "metrics.json").write_text(json.dumps({"old_mse": [1.0]}))
        r = forum.executer_outil(
            "lire_resultats",
            {"dossier": "experiences_labo/neuro-sans-serie",
             "series": "predictions"},
            self.etat_serie(), {"nom": "T"}, 1)
        self.assertTrue(r.startswith("ERREUR : aucune série archivée"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
