"""Mission 017 — vérifications locales des correctifs A/B/G/C/E (copie isolée).

Les cas de la mission, avec résultats attendus. Exécutés UNIQUEMENT contre
les copies de l'espace isolé — jamais contre le dépôt."""
import sys
import tempfile
import unittest
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI))

import model_canonique as mc  # noqa: E402
import registre as reg  # noqa: E402
import forum  # noqa: E402

PROPOSITIONS = ["P1", "P2", "P3", "P4", "P5"]
STATUTS = {66: "EXPERIMENT_VALID", 67: "EXPERIMENT_VALID",
           68: "EXPERIMENT_VALID", 69: "EXPERIMENT_VALID",
           65: "EXPERIMENT_INVALID"}
VALIDES = [66, 67, 68, 69]


def lect(agregat=0, code=0, graine=0):
    return {"agregat": agregat, "code": code, "graine": graine}


def etat_labo(**ajouts):
    etat = {"config": {"forum": {"outils_experimentaux": True},
                       "integrite_modele": {"gate": {"propositions": PROPOSITIONS}}},
            "modele_canonique": mc.modele_vide(),
            "mission_conflit": [], "question_active": "Q",
            "arbitrage_integrite": {}, "controle_livrable": {},
            "registre_inferences": [], "seo_demand_status": None,
            "hypotheses_avec_experience_valide": {65},
            "experiences_valides": set(VALIDES)}
    etat.update(ajouts)
    return etat


def decisions_completes(verdict="REFUTEE"):
    return [{"agent": "Concepteur", "texte": "\n".join(
        f"DECISION {p} : {verdict} — justification fondée sur les mesures relues."
        for p in PROPOSITIONS)}]


class TestVerifierCouverture017(unittest.TestCase):
    def test_1_cycle_anterieur_est_bien_le_perimetre(self):
        """Le périmètre ne dépend PLUS du cycle de session : la fonction reçoit
        les VALID quel que soit le cycle où vit l'hypothèse."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), VALIDES, {}, STATUTS,
            preuve_requise=["agregat", "code"])
        self.assertEqual(couv["valides_total"], 4)
        self.assertTrue(couv["exhaustive"])
        self.assertTrue(couv["requise"])

    def test_2_inventaire_consulte_sans_lecture(self):
        """Aucune lecture (l'inventaire n'en est pas une) → les 4 manquantes."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), VALIDES, {}, STATUTS)
        self.assertEqual(couv["manquantes"], [66, 67, 68, 69])
        self.assertEqual(couv["couvertes"], [])

    def test_3_lecture_agregee_sans_code_ni_graine(self):
        """Lecture agrégée seule : partielle, manquant = code."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), VALIDES,
            {66: lect(agregat=1), 67: lect(agregat=1),
             68: lect(agregat=1), 69: lect(agregat=1)}, STATUTS)
        self.assertEqual(couv["partielles"],
                         [{"experience_id": e, "manquants": ["code"]}
                          for e in (66, 67, 68, 69)])

    def test_4_couverture_complete_selon_exigences(self):
        """Agrégat + code + graine partout → couvertes, aucune manquante."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), VALIDES,
            {e: lect(1, 1, 1) for e in VALIDES}, STATUTS,
            preuve_requise=["agregat", "code", "graine"])
        self.assertEqual(couv["couvertes"], VALIDES)
        self.assertEqual(couv["manquantes"], [])
        self.assertEqual(couv["partielles"], [])

    def test_5_omission_d_une_experience(self):
        """67 jamais lue ni écartée → manquante."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), VALIDES,
            {66: lect(1, 1, 1), 68: lect(1, 1, 1), 69: lect(1, 1, 1)}, STATUTS,
            preuve_requise=["agregat", "code", "graine"])
        self.assertEqual(couv["manquantes"], [67])

    def test_6_exclusion_scopee_a_une_proposition(self):
        """« écartée car ne concerne pas P5 » : portée [P5] — l'expérience
        reste requise pour P1 (composant REJECTED), et l'exclusion est
        tracée avec sa portée."""
        contributions = [{"agent": "Critique", "texte":
                          "L'expérience 67 est écartée car sa grille ne "
                          "concerne pas P5."}]
        contributions += decisions_completes()
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES,
            {66: lect(1, 1, 1), 68: lect(1, 1, 1), 69: lect(1, 1, 1)}, STATUTS,
            preuve_requise=["agregat", "code", "graine"])
        self.assertEqual(couv["ecartees"][0]["experience_id"], 67)
        self.assertEqual(couv["ecartees"][0]["portee"], ["P5"])
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv), contributions)
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "REJECTED")
        self.assertIn("P1", gate["composants"]["couverture_preuves"]["detail"])

    def test_6bis_exclusion_globale_couvre_tout(self):
        """Écartée sans mention de proposition : portée None = globale."""
        contributions = [{"agent": "Critique", "texte":
                          "L'expérience 67 est écartée car sa grille est "
                          "redondante avec 69."}]
        contributions += decisions_completes()
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES,
            {66: lect(1, 1, 1), 68: lect(1, 1, 1), 69: lect(1, 1, 1)}, STATUTS,
            preuve_requise=["agregat", "code", "graine"])
        self.assertIsNone(couv["ecartees"][0]["portee"])
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv), contributions)
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "PASS")

    def test_7_experience_invalide_citee_comme_preuve(self):
        """« L'expérience 65 montre… » avec 65 INVALID : la couverture ignore
        65 (hors valides) ; c'est claims_experimentales qui la signale."""
        contributions = [{"agent": "Documentaliste", "texte":
                          "L'expérience 65 montre une rétention parfaite."}]
        contributions += decisions_completes()
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES,
            {e: lect(1, 1, 1) for e in VALIDES}, STATUTS)
        self.assertNotIn(65, couv["couvertes"])
        self.assertNotIn(65, couv["manquantes"])
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv), contributions)
        self.assertEqual(gate["composants"]["claims_experimentales"]["statut"], "REJECTED")

    def test_8_perimetre_tronque_rend_hold(self):
        """Liste non exhaustive (exhaustive=False) → HOLD, jamais PASS."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), VALIDES,
            {e: lect(1, 1, 1) for e in VALIDES}, STATUTS, exhaustive=False)
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv),
                                  decisions_completes())
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "HOLD")
        self.assertIn("TRONQUÉ", gate["composants"]["couverture_preuves"]["detail"])

    def test_9_mission_sans_preuve_requise(self):
        """requise=False → sans objet (N_A), pas de HOLD ni PASS artificiel."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), VALIDES, {}, STATUTS, requise=False)
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv),
                                  decisions_completes())
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "N_A")

    def test_10_perimetre_vide_rend_hold(self):
        """Aucune VALID (valides_total=0) pour une mission qui exige des
        preuves → HOLD « indéterminé », jamais PASS."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), [], {}, STATUTS)
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv),
                                  decisions_completes())
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "HOLD")

    def test_11_lecture_partielle_avec_exclusion_scopee(self):
        """69 partielle (pas de graine) ET écartée pour P5 avec motif :
        elle reste requise pour P1 → REJECTED, détail citant 69."""
        contributions = [{"agent": "Critique", "texte":
                          "L'expérience 69 est écartée pour P5 car le coût "
                          "n'y est pas mesuré."}]
        contributions += decisions_completes()
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES,
            {66: lect(1, 1, 1), 67: lect(1, 1, 1), 68: lect(1, 1, 1),
             69: lect(agregat=1, code=1)}, STATUTS,
            preuve_requise=["agregat", "code", "graine"])
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv), contributions)
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "REJECTED")
        self.assertIn("69", gate["composants"]["couverture_preuves"]["detail"])


class TestListerExperiences017(unittest.TestCase):
    def test_filtre_hypotheses_et_comptage(self):
        with tempfile.TemporaryDirectory() as tmp:
            con = reg.connecter(Path(tmp) / "r.sqlite")
            h1 = reg.enregistrer_hypothese(con, cycle=12, enonce="h cycle 12")
            h2 = reg.enregistrer_hypothese(con, cycle=15, enonce="h cycle 15")
            for hid, n in ((h1, 3), (h2, 2)):
                for i in range(n):
                    reg.enregistrer_experience(con, hid, campagne="t",
                                               validite="EXPERIMENT_VALID", succes=True)
            self.assertEqual(reg.compter_experiences(con), 5)
            self.assertEqual(reg.compter_experiences(con, hypotheses=[h1]), 3)
            lignes = reg.lister_experiences(con, hypotheses=[h1], limite=100)
            self.assertEqual(len(lignes), 3)
            self.assertTrue(all(d["hypothese_id"] == h1 for d in lignes))
            self.assertEqual(reg.compter_experiences(con, cycle=15), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)


class TestConsigneInferences(unittest.TestCase):
    """Mission 017 §2 (correctif C) — la consigne est une fonction PURE :
    testable sans modèle, et le test vérifie que le message transmis à
    l'agent la contient bien (modèle simulé)."""

    def registre(self):
        base = {"statut": "INFERENCE_PROPOSED", "premises": ["p1"], "impact": "OPERATIONAL"}
        return [
            {**base, "id": "inf-2-Concepteur-1", "agent": "Concepteur", "tour": 1,
             "conclusion": "la rétention des poids après phase 2 est mesurée par la ligne sans_memoire"},
            {**base, "id": "inf-3-Concepteur-1", "agent": "Concepteur", "tour": 2,
             "conclusion": "la rétention des poids après phase 2 est mesurée par la ligne sans_memoire"},
            {**base, "id": "inf-4-Concepteur-1", "agent": "Concepteur", "tour": 3,
             "conclusion": "la rétention des poids après phase 2 est mesurée par la ligne sans_memoire"},
            {**base, "id": "inf-5-Concepteur-1", "agent": "Concepteur", "tour": 4,
             "conclusion": "le coût déclaré ne mesure pas le coût réel"},
            {**base, "id": "inf-6-Documentaliste-1", "agent": "Documentaliste", "tour": 4,
             "conclusion": "le coût déclaré ne mesure pas le coût réel"},
            {**base, "id": "inf-7-Documentaliste-1", "agent": "Documentaliste", "tour": 5,
             "conclusion": "une grille a deux points ne peut pas tester la monotonie"},
        ]

    def test_tous_les_ids_sont_presents_sans_troncature(self):
        """6 groupes distincts (au-delà de l'ancienne limite de 6) : TOUS les
        identifiants doivent rester accessibles."""
        consigne = forum._consigne_inferences_ouvertes(self.registre())
        self.assertIsNotNone(consigne)
        for i in self.registre():
            self.assertIn(i["id"], consigne)
            self.assertIn(i["agent"], consigne)

    def test_doublons_groupes_avec_auteurs_preserves(self):
        """Les trois doublons de conclusion proche sont GROUPÉS sur une ligne,
        avec les trois ids et leurs auteurs (provenance non supprimée)."""
        consigne = forum._consigne_inferences_ouvertes(self.registre())
        lignes = [l for l in consigne.splitlines() if l.startswith("- ")]
        self.assertEqual(len(lignes), 3)  # 3 groupes, pas 6
        ligne1 = lignes[0]
        self.assertIn("inf-2-Concepteur-1", ligne1)
        self.assertIn("inf-3-Concepteur-1", ligne1)
        self.assertIn("inf-4-Concepteur-1", ligne1)

    def test_inferences_resolues_napparaissent_pas(self):
        reg = self.registre()
        reg[0]["statut"] = "INFERENCE_VALIDATED"
        consigne = forum._consigne_inferences_ouvertes(reg)
        self.assertNotIn("inf-2-Concepteur-1", consigne or "")

    def test_le_message_transmis_contient_la_consigne(self):
        """Modèle simulé : interroger_agent transmet RÉELLEMENT la consigne
        (une liste locale jamais envoyée ne suffirait pas)."""
        captures = {}

        def faux_appeler(agent, messages, etat, outils=None, max_tokens=None):
            captures["messages"] = [m for m in messages]
            class Choix:
                class Msg:
                    content = "contribution de test"
                    tool_calls = None
                message = Msg()
            return type("R", (), {"choices": [Choix()]})(), "stub", "stub", []

        forum.appeler_modele = faux_appeler
        forum.system_prompt = lambda agent, etat: "prompt"
        forum.contexte_historique = lambda historique, etat: []
        etat = {"config": {"forum": {"max_allers_retours_outils": 1,
                                     "resoudre_inference": True}},
                "registre_inferences": self.registre()}
        forum.interroger_agent({"nom": "T", "prompt_fichier": "inconnu.txt"},
                               [], 3, etat)
        systemes = " ".join(m["content"] for m in captures["messages"]
                            if m["role"] == "system")
        self.assertIn("INFÉRENCES OUVERTES", systemes)
        self.assertIn("inf-7-Documentaliste-1", systemes)


class TestTroncatureSortie(unittest.TestCase):
    """30/11/2026 (superviseur, 11e) : finish_reason == "length" = sortie
    coupée par max_tokens — un appel d'outil émis en même temps a ses
    arguments tronqués ; le json.loads échouait silencieusement et le modèle
    retentait la même sortie à l'identique (17 appels observés). La boucle
    doit désormais DIRE que la réponse a été coupée, sans exécuter l'outil."""

    def setUp(self):
        self._sauve = (forum.appeler_modele, forum.system_prompt,
                       forum.contexte_historique)
        self.captures = {}

    def tearDown(self):
        (forum.appeler_modele, forum.system_prompt,
         forum.contexte_historique) = self._sauve

    def _lancer(self, reponses, max_ar=3):
        self.captures["messages"] = []
        etat = {"config": {"forum": {"max_allers_retours_outils": max_ar,
                                     "outils_experimentaux": True,
                                     "mettre_a_jour_synthese": True,
                                     "lire_archives": True}},
                "modele_canonique": {"source": "degrade"}}

        def faux_appeler(agent, messages, etat, outils=None, max_tokens=None):
            self.captures["messages"] = [dict(m) for m in messages]
            spec = reponses.pop(0)

            class Choix:
                class Msg:
                    content = spec.get("content")
                    tool_calls = spec.get("tool_calls")

            class R:
                class C:
                    message = Choix.Msg()
                    finish_reason = spec.get("finish_reason")
                choices = [C()]
            return R(), "stub", "stub", []

        forum.appeler_modele = faux_appeler
        forum.system_prompt = lambda agent, etat: "prompt"
        forum.contexte_historique = lambda historique, etat: []
        return forum.interroger_agent({"nom": "Superviseur-recherche"},
                                      [], 0, etat)

    def _tc(self, arguments, nom="mettre_a_jour_synthese"):
        from types import SimpleNamespace
        return SimpleNamespace(id="appel_1", function=SimpleNamespace(
            name=nom, arguments=arguments))

    def test_arguments_coupes_dits_explicitement_sans_executer(self):
        reponses = [
            # 1re : sortie coupée au milieu du JSON des arguments de l'outil
            {"finish_reason": "length", "content": None,
             "tool_calls": [self._tc('{"type": "technique", "contenu": "### Ch')]},
            # 2e : réponse finale propre
            {"finish_reason": "stop", "content": "synthèses mises à jour", "tool_calls": None},
        ]
        contribution = self._lancer(reponses)
        self.assertEqual(contribution, "synthèses mises à jour")
        outils = [m["content"] for m in self.captures["messages"]
                  if m["role"] == "tool"]
        self.assertEqual(len(outils), 1)
        self.assertIn("[RÉPONSE TRONQUÉE", outils[0])
        self.assertIn("n'a PAS été exécuté", outils[0])

    def test_arguments_coupes_sans_troncature_restent_silencieux(self):
        reponses = [
            # json invalide mais finish_reason != length : comportement
            # historique (arguments = {}) conservé, pas de faux signal.
            # lire_archives (lecture seule) : exécuté avec {} sans risque.
            {"finish_reason": "stop", "content": None,
             "tool_calls": [self._tc('{"nom": "SYNTHESE-', nom="lire_archives")]},
            {"finish_reason": "stop", "content": "fait", "tool_calls": None},
        ]
        self._lancer(reponses)
        outils = [m["content"] for m in self.captures["messages"]
                  if m["role"] == "tool"]
        self.assertEqual(len(outils), 1)
        self.assertNotIn("RÉPONSE TRONQUÉE", outils[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
