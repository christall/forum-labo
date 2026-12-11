"""Tests du déclencheur de méta-évaluation avec CLÔTURE STRATÉGIQUE
(09/12/2026, décision Christophe). Qualification exigée : déclenchement par
clôture stratégique SANS objectif scientifique atteint ; idempotence ;
arrêt effectif avant la stratégie suivante ; conservation du verdict
scientifique de l'étape (la grille n'est jamais réécrite) ; distinction des
motifs OBJECTIF_ATTEINT / CLOTURE_STRATEGIQUE / INTERRUPTION /
ECHEC_INSTRUMENTAL ; contexte de clôture injecté dans la mission méta."""
import json
import pathlib
import shutil
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent
                       / "serie"))
import enchainer_serie as enc

GABARIT_META = pathlib.Path(__file__).resolve().parent.parent / "serie" \
    / "mission-meta-evaluation.md"

GRILLE_BASE = """phase: "étape 2 — protection DANS les poids (programme désigné par le labo en 052)"
objectif_experiences: 120
objectif_etape: "L'étape 2 est atteinte quand N compositions sont TRANCHÉES (verdict enregistré) — fixé par le labo en 218"
axes:
  - nom: "Question 002 — Composition KV × rejeu"
    type: question
    statut: ouvert
    verdict: "BORNÉE : I_kr = +0.0104, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE"
  - nom: "201-F — banc séparant les trois mécanismes confondus ?"
    statut: ouvert
    verdict: "NON TESTÉ"
"""

CONFIG_META = """forum:
  meta:
    actif: true
"""


class TestClotureStrategique(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.theme = pathlib.Path(self._tmp.name)
        (self.theme / "serie").mkdir()
        self.gab = self.theme / "serie" / "mission-meta-evaluation.md"
        shutil.copy(GABARIT_META, self.gab)
        self.cfg = self.theme / "config.yaml"
        self.cfg.write_text(CONFIG_META)
        self.grille = self.theme / "serie" / "programme-avancement.yaml"
        self._patch_lancer = None

    def tearDown(self):
        if self._patch_lancer:
            self._patch_lancer.stop()
        self._tmp.cleanup()

    def _grille(self, extra=""):
        self.grille.write_text(GRILLE_BASE + extra, encoding="utf-8")

    def _lire_etat_meta(self):
        return json.loads(
            (self.theme / "serie" / "etat-meta.json").read_text())

    def test_cloture_strategique_sans_objectif_atteint(self):
        # EXIGENCE : la méta se déclenche par CLÔTURE STRATÉGIQUE alors
        # qu'AUCUN objectif scientifique n'est atteint.
        self._grille("""
cloture_strategique:
  motif: "0 composition tranchée sur 3 questions bornées"
  decidee_par: operateur
""")
        avant = self.grille.read_text()
        action, meta_id = enc.declencher_meta_fin_etape(
            self.theme, "228", {}, {})
        self.assertEqual(action, "lancer")
        self.assertEqual(meta_id, "229")
        etat = self._lire_etat_meta()
        self.assertEqual(etat["type_cloture"], "cloture_strategique")
        self.assertEqual(etat["statut"], "en_cours")
        mission = (self.theme / "serie" / "mission-229-meta.md").read_text()
        self.assertIn("0 composition tranchée", mission)
        self.assertIn("L'étape 2 est atteinte quand N compositions",
                      mission)
        self.assertIn("NON CONCLUANTE", mission)  # état réel des axes
        # Le verdict scientifique n'est PAS modifié : la grille est lue,
        # jamais réécrite par le déclencheur.
        self.assertEqual(self.grille.read_text(), avant)

    def test_idempotence(self):
        self._grille("""
cloture_strategique:
  motif: "test"
""")
        a1, m1 = enc.declencher_meta_fin_etape(self.theme, "228", {}, {})
        self.assertEqual(a1, "lancer")
        a2, m2 = enc.declencher_meta_fin_etape(self.theme, "228", {}, {})
        self.assertEqual(a2, "deja_traitee")
        self.assertEqual(m2, m1)

    def test_objectif_atteint_seul_toujours_supporte(self):
        self._grille("""
objectif_atteint: true
""")
        action, _ = enc.declencher_meta_fin_etape(self.theme, "228", {}, {})
        self.assertEqual(action, "lancer")
        self.assertEqual(self._lire_etat_meta()["type_cloture"],
                         "objectif_atteint")

    def test_interruption_sans_meta(self):
        # INTERRUPTION : pas de méta automatique, motif consigné.
        self._grille("""
interruption:
  motif: "panne matérielle"
""")
        avant = self.grille.read_text()
        action, meta_id = enc.declencher_meta_fin_etape(
            self.theme, "228", {}, {})
        self.assertEqual(action, "arreter")
        self.assertIsNone(meta_id)
        etat = self._lire_etat_meta()
        self.assertEqual(etat["statut"], "arretee")
        self.assertEqual(etat["type_cloture"], "interruption")
        self.assertFalse((self.theme / "serie" / "mission-229-meta.md")
                         .is_file())
        self.assertEqual(self.grille.read_text(), avant)

    def test_echec_instrumental_sans_meta(self):
        self._grille("""
echec_instrumental:
  motif: "bancs hors service"
""")
        action, _ = enc.declencher_meta_fin_etape(self.theme, "228", {}, {})
        self.assertEqual(action, "arreter")
        self.assertEqual(self._lire_etat_meta()["type_cloture"],
                         "echec_instrumental")

    def test_interruption_prioritaire_sur_objectif(self):
        # Une grille qui porterait les DEUX doit s'arrêter, pas célébrer.
        self._grille("""
objectif_atteint: true
interruption:
  motif: "état dégradé"
""")
        action, _ = enc.declencher_meta_fin_etape(self.theme, "228", {}, {})
        self.assertEqual(action, "arreter")

    def test_meta_inactive(self):
        self.cfg.write_text("forum:\n  meta:\n    actif: false\n")
        self._grille("""
cloture_strategique:
  motif: "test"
""")
        action, _ = enc.declencher_meta_fin_etape(self.theme, "228", {}, {})
        self.assertEqual(action, "inactive")

    def test_traiter_meta_arrete_apres_meta(self):
        # EXIGENCE « arrêt effectif avant la stratégie suivante » :
        # traiter_meta lance la méta PUIS rend la main (code 0) — la
        # stratégie suivante ne part que par une action d'opérateur.
        self._grille("""
cloture_strategique:
  motif: "test"
""")
        self._patch_lancer = mock.patch.object(
            enc, "lancer_mission",
            return_value=({"rapport": "x", "status": "LIVRABLE_OK"}, "r"))
        self._patch_lancer.start()
        code, action = enc.traiter_meta(self.theme, "228", {}, {})
        self.assertEqual(code, 0)
        self.assertEqual(action, "meta_lancee")
        etat = self._lire_etat_meta()
        self.assertEqual(etat["statut"], "terminee")
        self.assertEqual(etat["type_cloture"], "cloture_strategique")

    def test_traiter_meta_sans_motif_ne_lance_rien(self):
        self._grille("")  # aucune clé de clôture
        code, action = enc.traiter_meta(self.theme, "228", {}, {})
        self.assertIsNone(code)
        self.assertEqual(action, "arreter")
        self.assertFalse((self.theme / "serie" / "etat-meta.json").is_file())


if __name__ == "__main__":
    unittest.main()
