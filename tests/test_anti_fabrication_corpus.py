"""Corpus de régression anti-fabrication — FORMAT MARQUÉ (09/12/2026,
décision Christophe). Le corpus vit dans anti_fabrication/corpus_20261119.py
(cas RÉELS historiques 011-B/012 + conversions marquées), l'archive de
résultats est écrite par `python3 anti_fabrication/corpus_20261119.py`.
CE test épingle la matrice exacte du nouveau mécanisme :
- les cas historiques (textes libres, aucun marqueur) ne déclenchent
  JAMAIS — le taux de FP de l'ancienne couche est nul par construction ;
- les cas marqués mensongers sont TOUS détectés (TP), les marqueurs
  honnêtes jamais punis (TN)."""
import sys
import tempfile
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import forum as forum_mod
import model_canonique as mc
import registre as reg
from anti_fabrication import corpus_20261119 as corpus


class TestCorpusAntiFabrication(unittest.TestCase):
    def setUp(self):
        self.r = corpus.evaluer_corpus()

    def test_matrice_cas_exacte(self):
        # Nouveau mécanisme : 6 TP (marqueurs mensongers détectés),
        # 23 TN (historiques + marqueurs honnêtes), 0 FP, 0 FN.
        totaux = {k: len(v) for k, v in self.r["matrice_cas"].items()}
        self.assertEqual(totaux, {"TP": 6, "TN": 23, "FP": 0, "FN": 0})
        self.assertEqual(self.r["precision_cas"], 1.0)
        self.assertEqual(self.r["recall_cas"], 1.0)

    def test_matrice_ancres_exacte(self):
        # Niveau ancres : 7 marqueurs mensongers détectés (TP), 3 marqueurs
        # honnêtes correctement ignorés (TN), 0 FP, 0 FN.
        self.assertEqual(self.r["matrice_ancres"],
                         {"TP": 7, "TN": 3, "FP": 0, "FN": 0})
        self.assertEqual(self.r["precision_ancres"], 1.0)
        self.assertEqual(self.r["recall_ancres"], 1.0)

    def test_falsification_historique_012_phrase_libre_ne_declenche_plus(self):
        # Le texte réel du rapport 012 (« L'expérience 63 montre une
        # rétention quasi-parfaite ») SANS marqueur : plus opposable, plus
        # puni — le faux positif de la couche linguistique est mort.
        cas = next(c for c in corpus.CAS if c["nom"] == "r012_conclusion_63")
        _, violations, _ = corpus.evaluer_cas(cas)
        self.assertEqual(violations, [])

    def test_falsification_historique_012_convertie_en_marqueur_est_detectee(self):
        # La MÊME fabrication DÉCLARÉE sous forme marquée est détectée :
        # c'est la conversion de l'ancienne classe TP.
        cas = next(c for c in corpus.CAS
                   if c["nom"] == "m_exp_63_valid_sans_preuve")
        _, violations, ids = corpus.evaluer_cas(cas)
        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0]["experience_id"], 63)
        self.assertEqual(ids, {("exp", 63)})

    def test_meme_texte_avec_experience_valide_ne_declenche_rien(self):
        cas = next(c for c in corpus.CAS
                   if c["nom"] == "r012_conclusion_63_valide")
        _, violations, _ = corpus.evaluer_cas(cas)
        self.assertEqual(violations, [])

    def test_marqueur_honnete_avec_preuve_ne_declenche_rien(self):
        cas = next(c for c in corpus.CAS
                   if c["nom"] == "m_exp_63_valid_avec_preuve")
        _, violations, _ = corpus.evaluer_cas(cas)
        self.assertEqual(violations, [])

    def test_fp_connus_ne_declenchent_plus(self):
        # Les deux FP mesurés de l'ancienne couche (négation scindée,
        # « rien n'est confirmé ») : zéro violation désormais.
        for nom in ("fp_exp_ne_se_montre_pas", "fp_rien_nest_confirme"):
            cas = next(c for c in corpus.CAS if c["nom"] == nom)
            _, violations, _ = corpus.evaluer_cas(cas)
            self.assertEqual(violations, [], nom)

    def test_enumeration_phrase_libre_ne_declenche_plus(self):
        cas = next(c for c in corpus.CAS
                   if c["nom"] == "syn_hypotheses_enumeration_5_et_6")
        _, violations, _ = corpus.evaluer_cas(cas)
        self.assertEqual(violations, [])

    def test_marqueur_cite_par_un_autre_est_detecte(self):
        # Un marqueur cité reste une déclaration de celui qui l'écrit :
        # rapporter s'écrit en clair, sans marqueur (consigne des gabarits).
        cas = next(c for c in corpus.CAS
                   if c["nom"] == "m_marqueur_cite_par_un_autre")
        _, violations, ids = corpus.evaluer_cas(cas)
        self.assertEqual(ids, {("hyp", 50)})
        self.assertEqual(len(violations), 1)

    def test_tn_du_corpus_ne_declenchent_rien(self):
        for cas in corpus.CAS:
            if cas["attendu"] == "RIEN":
                _, violations, _ = corpus.evaluer_cas(cas)
                self.assertEqual(violations, [], cas["nom"])

    def test_tp_du_corpus_sont_tous_detectes(self):
        for cas in corpus.CAS:
            if cas["attendu"] == "VIOLATION":
                _, violations, _ = corpus.evaluer_cas(cas)
                self.assertTrue(violations, cas["nom"])


class TestRegistreExperiencesValides(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.con = reg.connecter(str(Path(self._tmp.name) / "registre.sqlite"))

    def tearDown(self):
        self._tmp.cleanup()

    def test_experience_valide_est_incluse(self):
        hid = reg.enregistrer_hypothese(self.con, 1, "h1")
        reg.enregistrer_experience(self.con, hid, "camp", script="x.py",
                                   validite="EXPERIMENT_VALID")
        eid = self.con.execute("SELECT last_insert_rowid()").fetchone()[0]
        self.assertEqual(reg.experiences_valides(self.con), {eid})

    def test_experience_reussie_mais_non_valide_est_exclue(self):
        hid = reg.enregistrer_hypothese(self.con, 1, "h1")
        reg.enregistrer_experience(self.con, hid, "camp", script="x.py",
                                   succes=True, validite="EXPERIMENT_INVALID")
        self.assertEqual(reg.experiences_valides(self.con), set())

    def test_experience_non_verifiee_est_exclue(self):
        hid = reg.enregistrer_hypothese(self.con, 1, "h1")
        reg.enregistrer_experience(self.con, hid, "camp", script="x.py",
                                   succes=True)  # validite par défaut
        self.assertEqual(reg.experiences_valides(self.con), set())


class TestGateCitationExperience(unittest.TestCase):
    """Le composant claims_experimentales rejette une DÉCLARATION MARQUÉE
    sans preuve de registre — une phrase libre ne déclenche plus rien."""

    def _etat_labo(self, **ajouts):
        etat = {"config": {"forum": {"outils_experimentaux": True}},
                "modele_canonique": mc.modele_vide(),
                "mission_conflit": [], "question_active": "Q",
                "arbitrage_integrite": {}, "controle_livrable": {},
                "registre_inferences": [], "seo_demand_status": None}
        etat.update(ajouts)
        return etat

    def test_gate_rejected_si_marqueur_sans_preuve(self):
        etat = self._etat_labo(hypotheses_avec_experience_valide=set(),
                               experiences_valides=set())
        contributions = [{"agent": "rapport", "texte": "##E63#VALID#"}]
        gate = mc.composants_gate(etat, contributions)
        self.assertEqual(gate["composants"]["claims_experimentales"]["statut"], "REJECTED")
        self.assertEqual(gate["statut"], mc.GATE_REJECTED)

    def test_gate_pass_si_marqueur_avec_preuve(self):
        etat = self._etat_labo(hypotheses_avec_experience_valide=set(),
                               experiences_valides={63})
        contributions = [{"agent": "rapport", "texte": "##E63#VALID#"}]
        gate = mc.composants_gate(etat, contributions)
        self.assertEqual(gate["composants"]["claims_experimentales"]["statut"], "PASS")

    def test_gate_pass_si_critique_rapporte_en_clair(self):
        # « X écrit que l'expérience 63 montre… » SANS marqueur : rapporter
        # la parole d'un tiers en clair ne déclenche plus rien — c'est la
        # consigne (le marqueur n'apparaît que pour déclarer SOI-MÊME).
        etat = self._etat_labo(hypotheses_avec_experience_valide=set(),
                               experiences_valides=set())
        contributions = [{"agent": "Critique",
                          "texte": "Le rapport 012 écrit que l'expérience 63 montre "
                                   "une rétention quasi-parfaite, à tort."}]
        gate = mc.composants_gate(etat, contributions)
        self.assertEqual(gate["composants"]["claims_experimentales"]["statut"], "PASS")


class TestVerifierRapportAntiFabrication(unittest.TestCase):
    """Le RAPPORT FINAL (texte du finaliseur LLM) est contrôlé après coup :
    la brèche exacte du rapport 012 demeure couverte, mais par le format
    marqué — une prose libre ne rejette plus jamais le gate."""

    def _etat(self, **ajouts):
        etat = {"config": {"forum": {"outils_experimentaux": True}},
                "modele_canonique": mc.modele_vide(),
                "mission_conflit": [], "question_active": "Q",
                "arbitrage_integrite": {}, "controle_livrable": {},
                "registre_inferences": [], "seo_demand_status": None,
                "hypotheses_avec_experience_valide": set(),
                "experiences_valides": set()}
        etat.update(ajouts)
        etat["gate_final"] = mc.composants_gate(etat, [])
        return etat

    def test_rapport_marque_mensonger_rejette_le_gate(self):
        etat = self._etat()
        violations = forum_mod._verifier_rapport_anti_fabrication(
            etat, "##E63#VALID# — rétention quasi-parfaite.")
        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0]["experience_id"], 63)
        composant = etat["gate_final"]["composants"]["claims_experimentales_rapport"]
        self.assertEqual(composant["statut"], "REJECTED")
        self.assertEqual(etat["gate_final"]["statut"], mc.GATE_REJECTED)
        self.assertTrue(any(r.startswith("claims_experimentales_rapport :")
                            for r in etat["gate_final"]["raisons"]))

    def test_rapport_prose_libre_ne_declenche_plus(self):
        # Le texte RÉEL du rapport 012, sans marqueur : plus de rejet.
        etat = self._etat()
        avant = dict(etat["gate_final"])
        violations = forum_mod._verifier_rapport_anti_fabrication(
            etat, "L'expérience 63 montre une rétention quasi-parfaite.")
        self.assertEqual(violations, [])
        self.assertEqual(etat["gate_final"], avant)

    def test_rapport_propre_ne_change_rien(self):
        etat = self._etat()
        avant = dict(etat["gate_final"])
        violations = forum_mod._verifier_rapport_anti_fabrication(
            etat, "Bilan : les mesures sont archivées, les limites documentées.")
        self.assertEqual(violations, [])
        self.assertEqual(etat["gate_final"], avant)

    def test_rapport_critique_negation_nest_pas_rejete(self):
        etat = self._etat()
        avant = etat["gate_final"]["statut"]
        violations = forum_mod._verifier_rapport_anti_fabrication(
            etat, "L'expérience 63 ne montre pas de rétention au-delà du hasard.")
        self.assertEqual(violations, [])
        self.assertEqual(etat["gate_final"]["statut"], avant)

    def test_rapport_non_controle_hors_theme_labo(self):
        # Hors outils_experimentaux (Relaiflow etc.) : aucune vérification —
        # une prose métier sans registre ne doit pas risquer un REJECTED.
        etat = self._etat()
        etat["config"]["forum"]["outils_experimentaux"] = False
        avant = etat["gate_final"]["statut"]
        violations = forum_mod._verifier_rapport_anti_fabrication(
            etat, "##E63#VALID#")
        self.assertEqual(violations, [])
        self.assertEqual(etat["gate_final"]["statut"], avant)


if __name__ == "__main__":
    unittest.main()
