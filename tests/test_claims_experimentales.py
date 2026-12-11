"""Anti-fabrication par FORMAT MARQUÉ (09/12/2026, décision Christophe).

L'ancienne couche linguistique (fenêtres de proximité, négations,
attributions, conditionnels) a produit 12 faux positifs en conditions
réelles (18/11 → 09/12) pour ZÉRO vraie fabrication détectée. Elle est
remplacée par un format DÉCLARATIF : une affirmation de résultat n'est
lue par le gate QUE sous la forme ##H<id>#CONFIRMEE#/REFUTEE# ou
##E<id>#VALID#/INVALID# ; le FAIT est vérifié par l'appelant (sets issus
du registre). Ce fichier couvre :
- les marqueurs honnêtes/mensongers (violations) ;
- la NON-RÉGRESSION des 12 faux positifs réels : leurs phrases originales
  (sans marqueur) ne déclenchent plus rien, par construction ;
- le registre (inchangé) et l'intégration au gate (marqueurs)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import model_canonique as mc
import registre as reg


class TestVerifierClaimsMarqueurs(unittest.TestCase):
    def test_hypothese_confirmee_sans_experience_est_une_violation(self):
        violations = mc.verifier_claims_experimentales(
            [{"agent": "Concepteur", "texte": "##H27#CONFIRMEE#"}],
            hypotheses_avec_experience_valide=set())
        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0]["hypothese_id"], 27)
        self.assertEqual(violations[0]["agent"], "Concepteur")
        self.assertIn("##H27#CONFIRMEE#", violations[0]["extrait"])

    def test_hypothese_confirmee_avec_experience_reelle_ok(self):
        violations = mc.verifier_claims_experimentales(
            [{"agent": "Concepteur", "texte": "##H27#CONFIRMEE#"}],
            hypotheses_avec_experience_valide={27})
        self.assertEqual(violations, [])

    def test_hypothese_refutee_sans_experience_est_une_violation(self):
        # REFUTEE exige AUSSI une preuve : une réfutation propre est un
        # résultat, pas une opinion.
        violations = mc.verifier_claims_experimentales(
            [{"agent": "Critique", "texte": "##H42#REFUTEE#"}],
            hypotheses_avec_experience_valide=set())
        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0]["hypothese_id"], 42)

    def test_hypothese_refutee_avec_experience_ok(self):
        violations = mc.verifier_claims_experimentales(
            [{"agent": "Critique", "texte": "##H42#REFUTEE#"}],
            hypotheses_avec_experience_valide={42})
        self.assertEqual(violations, [])

    def test_experience_valide_sans_preuve_est_une_violation(self):
        violations = mc.verifier_claims_experimentales(
            [{"agent": "T", "texte": "##E63#VALID#"}],
            hypotheses_avec_experience_valide=set(), experiences_valides=set())
        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0]["experience_id"], 63)

    def test_experience_valide_avec_preuve_ok(self):
        violations = mc.verifier_claims_experimentales(
            [{"agent": "T", "texte": "##E63#VALID#"}],
            hypotheses_avec_experience_valide=set(), experiences_valides={63})
        self.assertEqual(violations, [])

    def test_experience_invalide_sur_experience_valide_est_une_contradiction(self):
        # Déclarer ##E63#INVALID# alors que 63 est VALID au registre :
        # contradiction avec le fait — violation.
        violations = mc.verifier_claims_experimentales(
            [{"agent": "T", "texte": "##E63#INVALID#"}],
            hypotheses_avec_experience_valide=set(), experiences_valides={63})
        self.assertEqual(len(violations), 1)

    def test_experience_invalide_sur_experience_invalide_ok(self):
        violations = mc.verifier_claims_experimentales(
            [{"agent": "T", "texte": "##E63#INVALID#"}],
            hypotheses_avec_experience_valide=set(), experiences_valides=set())
        self.assertEqual(violations, [])

    def test_marqueur_minuscule_h_accepte_verdict_strict(self):
        # « ##h27#CONFIRMEE# » matche (h minuscule toléré) ; le verdict,
        # lui, est strict : « confirmee » minuscule ne matche PAS.
        violations = mc.verifier_claims_experimentales(
            [{"agent": "T", "texte": "##h27#CONFIRMEE#"}],
            hypotheses_avec_experience_valide=set())
        self.assertEqual(len(violations), 1)
        violations2 = mc.verifier_claims_experimentales(
            [{"agent": "T", "texte": "##H27#confirmee#"}],
            hypotheses_avec_experience_valide=set())
        self.assertEqual(violations2, [])

    def test_plusieurs_marqueurs_dans_une_contribution(self):
        texte = "Bilan : ##H5#CONFIRMEE# et ##E63#VALID#."
        violations = mc.verifier_claims_experimentales(
            [{"agent": "T", "texte": texte}],
            hypotheses_avec_experience_valide=set(), experiences_valides=set())
        self.assertEqual(len(violations), 2)

    def test_marqueur_cite_reste_une_declaration(self):
        # Consigne des gabarits : rapporter la déclaration d'un autre
        # s'écrit EN CLAIR, sans marqueur. Un marqueur cité compte donc
        # comme une déclaration de celui qui l'écrit.
        texte = "Le Documentaliste a écrit ##H50#CONFIRMEE# au tour 4."
        violations = mc.verifier_claims_experimentales(
            [{"agent": "Critique", "texte": texte}],
            hypotheses_avec_experience_valide=set())
        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0]["hypothese_id"], 50)

    def test_aucune_mention_aucune_violation(self):
        self.assertEqual(mc.verifier_claims_experimentales(
            [{"agent": "T", "texte": "Rien à déclarer ici."}],
            hypotheses_avec_experience_valide=set()), [])

    def test_contributions_vide_ou_none_ne_leve_pas(self):
        self.assertEqual(mc.verifier_claims_experimentales(
            [], hypotheses_avec_experience_valide=set()), [])
        self.assertEqual(mc.verifier_claims_experimentales(
            None, hypotheses_avec_experience_valide=set()), [])

    def test_texte_libre_avec_mots_de_resultat_ne_declenche_rien(self):
        # « confirmée » en prose libre, sans marqueur : pas opposable, donc
        # jamais une violation (c'est le cœur du changement).
        texte = ("L'hypothèse 27 est confirmée par ce résultat, l'hypothèse "
                 "42 est réfutée par ces données.")
        violations = mc.verifier_claims_experimentales(
            [{"agent": "T", "texte": texte}],
            hypotheses_avec_experience_valide=set())
        self.assertEqual(violations, [])


class TestNonRegressionFauxPositifsReels(unittest.TestCase):
    """Les 12 faux positifs VÉCUS de l'ancienne couche linguistique
    (18/11 → 09/12, phrases réelles des sessions citées en commentaire) :
    aucun ne porte de marqueur, aucun ne déclenche — la non-régression est
    par construction, ces tests l'épinglent."""

    PHRASES = [
        # FP1 — run 011-B, Critique : « non réfutée » dans une critique.
        "Sans script, l'hypothèse 50 ne peut être testée, ce qui rend la "
        "conclusion « non réfutée » vide de sens.",
        # FP2 — négation directe.
        "L'hypothèse 12 n'est pas confirmée par ces données, loin de là.",
        # FP3 — négation « jamais ».
        "L'hypothèse 8 n'a jamais démontré d'effet distinct du témoin.",
        # FP4 — mission-012 : critère de falsification conditionnel.
        "Critères de falsification : H1, H2, H3, H4. Si l'une de ces "
        "hypothèses est réfutée, l'hypothèse 64 sera invalidée.",
        # FP5 — run 011-B : tableau markdown, lignes sans rapport.
        "| hypothèse 52 | 0.3 | 0.4 |\n| témoin | l'hypothèse 50 était "
        "réfutée dans le rapport |",
        # FP6 — 076 : hypothèse LOCALE du débat (H1 du Documentaliste).
        "L'hypothèse 1 du Documentaliste est confirmée par la discussion.",
        # FP7 — mission 147 : numéro intercalé entre l'ancre et le verbe.
        "Hypothèse 317 enregistrée (316 réfutée dans le rapport précédent).",
        # FP8 — mission 153 : « ni soutenue ni réfutée ».
        "La question n'est ni soutenue ni réfutée pour l'hypothèse 345.",
        # FP9 — mission 172 : virgule + comptage d'enregistrements.
        "Hypothèse 350, 8 enregistrements relus ce tour.",
        # FP10 — mission 189 : modalité déontique.
        "L'hypothèse 367 doit être confirmée au registre avant toute "
        "conclusion.",
        # FP11 — mission 217 : verbe portant sur un invariant (I3).
        "Hypothèse 406 enregistrée et état vérifié (I3 confirmé par "
        "l'outil).",
        # FP12 — mission 236 (09/12) : « Conséquences pour l'hypothèse
        # 422 — Contrôle (a) confirmé » (le contrôle est confirmé, pas
        # l'hypothèse).
        "Conséquences pour l'hypothèse 422 — Contrôle (a) confirmé sur 344 "
        "(6/8 colonnes non identifiantes).",
    ]

    def test_les_douze_faux_positifs_reels_ne_declenchent_plus(self):
        for i, phrase in enumerate(self.PHRASES, start=1):
            violations = mc.verifier_claims_experimentales(
                [{"agent": "T", "texte": phrase}],
                hypotheses_avec_experience_valide=set(),
                experiences_valides=set())
            self.assertEqual(violations, [], f"FP{i} a déclenché : {phrase}")


class TestRegistreHypothesesAvecExperienceReussie(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.con = reg.connecter(str(Path(self._tmp.name) / "registre.sqlite"))

    def tearDown(self):
        self._tmp.cleanup()

    def test_hypothese_avec_experience_reussie_est_incluse(self):
        hid = reg.enregistrer_hypothese(self.con, 1, "h1")
        reg.enregistrer_experience(self.con, hid, "camp", script="x.py", succes=True)
        self.assertEqual(reg.hypotheses_avec_experience_reussie(self.con), {hid})

    def test_hypothese_avec_experience_echouee_seulement_est_exclue(self):
        hid = reg.enregistrer_hypothese(self.con, 1, "h1")
        reg.enregistrer_experience(self.con, hid, "camp", script="x.py", succes=False)
        self.assertEqual(reg.hypotheses_avec_experience_reussie(self.con), set())

    def test_hypothese_sans_experience_est_exclue(self):
        reg.enregistrer_hypothese(self.con, 1, "h1")
        self.assertEqual(reg.hypotheses_avec_experience_reussie(self.con), set())

    def test_filtre_par_cycle(self):
        h1 = reg.enregistrer_hypothese(self.con, 1, "h1")
        h2 = reg.enregistrer_hypothese(self.con, 2, "h2")
        reg.enregistrer_experience(self.con, h1, "c", script="x.py", succes=True)
        reg.enregistrer_experience(self.con, h2, "c", script="y.py", succes=True)
        self.assertEqual(reg.hypotheses_avec_experience_reussie(self.con, cycle=1), {h1})
        self.assertEqual(reg.hypotheses_avec_experience_reussie(self.con, cycle=2), {h2})
        self.assertEqual(reg.hypotheses_avec_experience_reussie(self.con), {h1, h2})


class TestIntegrationGateClaimsExperimentales(unittest.TestCase):
    """Le composant participe au FINAL_GATE uniquement quand
    outils_experimentaux est actif — ailleurs (Relaiflow etc.), pas de
    risque de REJECTED sur une prose métier qui n'a rien à voir."""

    def _etat_labo(self, **ajouts):
        etat = {"config": {"forum": {"outils_experimentaux": True}},
                "modele_canonique": mc.modele_vide(),
                "mission_conflit": [], "question_active": "Q",
                "arbitrage_integrite": {}, "controle_livrable": {},
                "registre_inferences": [], "seo_demand_status": None}
        etat.update(ajouts)
        return etat

    def test_composant_absent_si_outils_experimentaux_inactif(self):
        etat = {"config": {"forum": {}}, "modele_canonique": mc.modele_vide(),
                "mission_conflit": [], "question_active": "Q",
                "arbitrage_integrite": {}, "controle_livrable": {},
                "registre_inferences": [], "seo_demand_status": None}
        gate = mc.composants_gate(etat, [{"agent": "T", "texte": "##H1#CONFIRMEE#"}])
        self.assertNotIn("claims_experimentales", gate["composants"])

    def test_gate_rejected_si_marqueur_sans_experience(self):
        etat = self._etat_labo(hypotheses_avec_experience_valide=set())
        contributions = [{"agent": "Concepteur", "texte": "##H5#CONFIRMEE#"}]
        gate = mc.composants_gate(etat, contributions)
        self.assertEqual(gate["composants"]["claims_experimentales"]["statut"], "REJECTED")
        self.assertEqual(gate["statut"], mc.GATE_REJECTED)

    def test_gate_pass_si_marqueur_avec_experience_valide(self):
        etat = self._etat_labo(hypotheses_avec_experience_valide={5})
        contributions = [{"agent": "Concepteur", "texte": "##H5#CONFIRMEE#"}]
        gate = mc.composants_gate(etat, contributions)
        self.assertEqual(gate["composants"]["claims_experimentales"]["statut"], "PASS")

    def test_gate_pass_si_texte_libre_sans_marqueur(self):
        # Le cœur du changement : une phrase libre n'est plus interprétée —
        # ni punie, ni vérifiée. Le gate ne rejette QUE sur marqueur.
        etat = self._etat_labo(hypotheses_avec_experience_valide=set())
        contributions = [{"agent": "Concepteur",
                          "texte": "L'hypothèse 5 est confirmée."}]
        gate = mc.composants_gate(etat, contributions)
        self.assertEqual(gate["composants"]["claims_experimentales"]["statut"], "PASS")

    def test_gate_pass_si_aucune_claim(self):
        etat = self._etat_labo(hypotheses_avec_experience_valide=set())
        contributions = [{"agent": "Concepteur", "texte": "Proposition pour le tour suivant."}]
        gate = mc.composants_gate(etat, contributions)
        self.assertEqual(gate["composants"]["claims_experimentales"]["statut"], "PASS")


if __name__ == "__main__":
    unittest.main()
