"""Mission 015 §3.2 / §4.2 / §4.3 — fiabilité de la décision collective.

Scénario de référence pour tous les tests de couverture : l'état réel du
registre labo-autonome au 20/11/2026, où QUATRE expériences sont
EXPERIMENT_VALID avec des protocoles très inégaux.
- l'expérience 68 est la plus PAUVRE (grille a ∈ {0, 1} seulement) ;
- l'expérience 69 est la plus COMPLÈTE (a sur 5 points, coûts mesurés).
En session 014i, le collectif a conclu en n'ayant lu que 68. Les tests
ci-dessous vérifient qu'une telle conclusion est désormais refusée et
qu'une revue des deux est exigée.

§4.2 est testé explicitement dans les deux sens : une RÉFUTATION étayée
doit être acceptée par le gate (c'était impossible avant — le composant
factual_validation exigeait un verdict « SUPPORTE »), et une incertitude
ne doit jamais être convertie en soutien."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import model_canonique as mc  # noqa: E402

PROPOSITIONS = ["P1", "P2", "P3", "P4", "P5"]
def L(ids):
    """Lecture COMPLÈTE (agrégat + code, les types requis par défaut)."""
    return {int(i): {"agregat": 1, "code": 1} for i in ids}


STATUTS_REGISTRE = {66: "EXPERIMENT_VALID", 67: "EXPERIMENT_VALID",
                    68: "EXPERIMENT_VALID", 69: "EXPERIMENT_VALID",
                    65: "EXPERIMENT_INVALID"}
VALIDES = [66, 67, 68, 69]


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
    """Cinq décisions explicites au format imposé par la mission."""
    return [{"agent": "Concepteur", "texte": "\n".join(
        f"DECISION {p} : {verdict} — justification fondée sur les mesures relues."
        for p in PROPOSITIONS)}]


class TestCouverturePreuves(unittest.TestCase):
    """§3.2 — une conclusion ne doit pas ignorer une preuve disponible."""

    def test_le_scenario_014i_est_refuse(self):
        """RÉGRESSION 014i : conclure en n'ayant relu que l'expérience 68
        (la plus pauvre) alors que 66, 67 et 69 sont valides → refus."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), VALIDES, L({68}), STATUTS_REGISTRE)
        self.assertEqual(couv["couvertes"], [68])
        self.assertEqual(couv["manquantes"], [66, 67, 69])
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv),
                                  decisions_completes())
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "REJECTED")
        self.assertIn("69", gate["composants"]["couverture_preuves"]["detail"])
        self.assertEqual(gate["statut"], mc.GATE_REJECTED)

    def test_revue_des_quatre_experiences_acceptee(self):
        """Le rapport prend en compte 68 ET 69 (et les deux autres) → PASS."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes(), VALIDES, L({66, 67, 68, 69}), STATUTS_REGISTRE)
        self.assertEqual(couv["manquantes"], [])
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv),
                                  decisions_completes())
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "PASS")

    def test_citer_un_identifiant_ne_vaut_pas_lecture(self):
        """« Il ne doit pas suffire de citer tous les identifiants » : le texte
        mentionne les quatre expériences, mais une seule a été relue."""
        contributions = [{"agent": "Documentaliste", "texte":
                          "Les expériences 66, 67, 68 et 69 sont toutes valides "
                          "et je les prends toutes en compte dans mon analyse."}]
        contributions += decisions_completes()
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES, L({68}), STATUTS_REGISTRE)
        self.assertEqual(couv["manquantes"], [66, 67, 69])

    def test_experience_ecartee_avec_motif_est_acceptee(self):
        """Une expérience peut être écartée — à condition de le dire ET de
        donner une raison vérifiable."""
        contributions = [{"agent": "Critique", "texte":
                          "L'expérience 66 est écartée de l'analyse car sa grille "
                          "est identique à celle de 69 avec moins de graines."},
                         {"agent": "Critique", "texte":
                          "L'expérience 67 est exclue car son protocole ne mesure "
                          "pas le coût de la mémoire."}]
        contributions += decisions_completes()
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES, L({68, 69}), STATUTS_REGISTRE)
        self.assertEqual(couv["manquantes"], [])
        self.assertEqual(sorted(e["experience_id"] for e in couv["ecartees"]), [66, 67])
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv), contributions)
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "PASS")

    def test_ecartement_sans_raison_reste_manquant(self):
        """Écarter sans motif ne suffit pas : la preuve reste à couvrir."""
        contributions = [{"agent": "Critique",
                          "texte": "L'expérience 69 est écartée."}]
        contributions += decisions_completes()
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES, L({66, 67, 68}), STATUTS_REGISTRE)
        self.assertEqual(couv["manquantes"], [69])

    def test_sans_decision_rendue_la_couverture_incomplete_est_un_hold(self):
        """Pas encore de décision : l'absence de lecture est signalée (HOLD),
        pas sanctionnée comme une conclusion abusive."""
        contributions = [{"agent": "Documentaliste",
                          "texte": "J'analyse les données disponibles."}]
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES, L({68}), STATUTS_REGISTRE)
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv), contributions)
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "HOLD")


class TestStatutPerime(unittest.TestCase):
    """§3.2 — « reprend une information historique que les données récentes
    ont remplacée » : c'est le défaut exact de la mission 014, dont la phrase
    « les expériences 63/67 sont EXPERIMENT_INVALID » était périmée."""

    def test_affirmer_invalide_ce_que_le_registre_dit_valide_est_refuse(self):
        contributions = [{"agent": "Documentaliste", "texte":
                          "Inutile de relire : l'expérience 67 est invalide, "
                          "comme indiqué dans la mission."}]
        contributions += decisions_completes()
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES, L({66, 67, 68, 69}), STATUTS_REGISTRE)
        self.assertEqual(len(couv["statuts_perimes"]), 1)
        self.assertEqual(couv["statuts_perimes"][0]["experience_id"], 67)
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv), contributions)
        self.assertEqual(gate["composants"]["couverture_preuves"]["statut"], "REJECTED")

    def test_paire_d_hypotheses_65_68_nest_pas_une_citation_d_experience(self):
        """Non-régression du faux positif 014h : « l'expérience 65/68 » nomme
        la PAIRE D'HYPOTHÈSES de la mission, pas l'expérience 65."""
        contributions = [{"agent": "Documentaliste", "texte":
                          "Le protocole de l'expérience 65/68 est invalide en "
                          "l'état faute de mesure pré-fusion."}]
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES, L({66, 67, 68, 69}), STATUTS_REGISTRE)
        self.assertEqual(couv["statuts_perimes"], [])

    def test_dire_invalide_d_une_experience_reellement_invalide_est_permis(self):
        contributions = [{"agent": "Critique", "texte":
                          "L'expérience 65 est invalide : les poids ne sont "
                          "jamais modifiés."}]
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES, L({66, 67, 68, 69}), STATUTS_REGISTRE)
        self.assertEqual(couv["statuts_perimes"], [])


class TestDecisionsScientifiques(unittest.TestCase):
    """§4.2 — le vocabulaire des décisions et la fin du « SUPPORTE attendu »."""

    def test_une_refutation_etayee_est_acceptee_par_le_gate(self):
        """LE test du §4.2 : avant ce correctif, une session dont la
        conclusion légitime était une réfutation restait bloquée en
        « pas de verdict factuel final rendu (SUPPORTE attendu) »."""
        couv = mc.verifier_couverture_preuves(
            decisions_completes("REFUTEE"), VALIDES, L(VALIDES), STATUTS_REGISTRE)
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv),
                                  decisions_completes("REFUTEE"))
        self.assertEqual(gate["composants"]["factual_validation"]["statut"], "PASS")
        self.assertEqual(gate["composants"]["decision_scientifique"]["statut"], "PASS")
        self.assertNotIn("SUPPORTE attendu",
                         gate["composants"]["factual_validation"]["detail"])

    def test_les_cinq_verdicts_sont_recevables(self):
        for verdict in mc.DECISIONS_SCIENTIFIQUES:
            with self.subTest(verdict=verdict):
                contributions = decisions_completes(verdict)
                couv = mc.verifier_couverture_preuves(
                    contributions, VALIDES, L(VALIDES), STATUTS_REGISTRE)
                gate = mc.composants_gate(etat_labo(couverture_preuves=couv),
                                          contributions)
                self.assertEqual(
                    gate["composants"]["decision_scientifique"]["statut"], "PASS")

    def test_une_proposition_sans_decision_bloque_en_hold(self):
        partiel = [{"agent": "Concepteur", "texte":
                    "DECISION P1 : REFUTEE — le gain croît au lieu de décroître.\n"
                    "DECISION P2 : NON_CONCLUANTE — grille insuffisante."}]
        couv = mc.verifier_couverture_preuves(
            partiel, VALIDES, L(VALIDES), STATUTS_REGISTRE)
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv), partiel)
        self.assertEqual(gate["composants"]["decision_scientifique"]["statut"], "HOLD")
        for manquante in ("P3", "P4", "P5"):
            self.assertIn(manquante,
                          gate["composants"]["decision_scientifique"]["detail"])

    def test_propositions_recoivent_des_verdicts_distincts(self):
        """§4.1 — les propositions ne reçoivent PAS automatiquement le même
        statut : une peut être soutenue pendant qu'une autre est non testée."""
        mixte = [{"agent": "Concepteur", "texte":
                  "DECISION P1 : SOUTENUE — écart mesuré contre les cinq témoins.\n"
                  "DECISION P2 : REFUTEE — le gain croît avec le recouvrement.\n"
                  "DECISION P3 : NON_TESTEE — aucune mesure des poids seuls.\n"
                  "DECISION P4 : NON_CONCLUANTE — acquisition mesurée sans témoin.\n"
                  "DECISION P5 : INVALIDE_METHODOLOGIQUEMENT — coût constant."}]
        extraction = mc.extraire_decisions_scientifiques(mixte, PROPOSITIONS)
        verdicts = {p: d["verdict"] for p, d in extraction["decisions"].items()}
        self.assertEqual(verdicts, {"P1": "SOUTENUE", "P2": "REFUTEE",
                                    "P3": "NON_TESTEE", "P4": "NON_CONCLUANTE",
                                    "P5": "INVALIDE_METHODOLOGIQUEMENT"})

    def test_une_incertitude_ne_devient_jamais_un_soutien(self):
        """NON_CONCLUANTE est une décision recevable, mais le gate ne la
        présente jamais comme un soutien de l'hypothèse."""
        contributions = decisions_completes("NON_CONCLUANTE")
        couv = mc.verifier_couverture_preuves(
            contributions, VALIDES, L(VALIDES), STATUTS_REGISTRE)
        gate = mc.composants_gate(etat_labo(couverture_preuves=couv), contributions)
        detail = gate["composants"]["decision_scientifique"]["detail"]
        self.assertIn("NON_CONCLUANTE", detail)
        self.assertNotIn("SOUTENUE", detail.replace("NON_CONCLUANTE", ""))

    def test_derniere_decision_compte_et_le_cheminement_reste_visible(self):
        contributions = [
            {"agent": "Documentaliste", "texte": "DECISION P1 : SOUTENUE — lecture initiale."},
            {"agent": "Critique", "texte": "DECISION P1 : REFUTEE — après relecture par graine."},
        ]
        extraction = mc.extraire_decisions_scientifiques(contributions, ["P1"])
        self.assertEqual(extraction["decisions"]["P1"]["verdict"], "REFUTEE")
        self.assertEqual(len(extraction["historique"]), 2)

    def test_mode_editorial_inchange(self):
        """Non-régression Relaiflow : sans propositions déclarées, le
        vocabulaire éditorial SUPPORTE/NE_SUPPORTE_PAS garde son sens et
        NE_SUPPORTE_PAS continue de bloquer (affirmations non appuyées
        restant dans la pièce)."""
        etat = {"config": {"forum": {}}, "modele_canonique": mc.modele_vide(),
                "mission_conflit": [], "question_active": "Q",
                "arbitrage_integrite": {}, "controle_livrable": {},
                "registre_inferences": [], "seo_demand_status": None}
        gate = mc.composants_gate(etat, [{"agent": "Vérificateur",
                                          "texte": "Verdict final : NE_SUPPORTE_PAS"}])
        self.assertEqual(gate["composants"]["factual_validation"]["statut"], "HOLD")
        self.assertNotIn("decision_scientifique", gate["composants"])


class TestCoherenceConstantes(unittest.TestCase):
    """`model_canonique` reste pur (aucun import du bac à sable) : le littéral
    « EXPERIMENT_VALID » y est donc dupliqué. Ce test garantit que les deux
    définitions ne divergeront pas silencieusement."""

    def test_statut_valide_identique_dans_les_deux_modules(self):
        import sandbox_experience as se
        self.assertEqual(mc.STATUT_EXPERIENCE_VALIDE,
                         se.STATUT_EXPERIENCE_VALIDE)


class TestResolutionInferences(unittest.TestCase):
    """§4.3 — une erreur corrigée cesse de bloquer ; une objection décisive
    ne peut pas être escamotée."""

    def registre(self):
        return [{"id": "inf-3-Concepteur-1", "statut": "INFERENCE_UNRESOLVED",
                 "conclusion": "l'absence de table KV prouve que 68 n'a pas de mémoire",
                 "premises": [], "convergence": "INDEPENDANT"}]

    def test_refuter_sans_preuve_contradictoire_est_refuse(self):
        reg = self.registre()
        ok, motif = mc.resoudre_inference(reg, "inf-3-Concepteur-1", "refutee",
                                          "c'est faux")
        self.assertFalse(ok)
        self.assertIn("preuve", motif)
        self.assertEqual(reg[0]["statut"], "INFERENCE_UNRESOLVED")

    def test_resoudre_sans_raison_est_refuse(self):
        reg = self.registre()
        ok, motif = mc.resoudre_inference(reg, "inf-3-Concepteur-1", "retiree", "  ")
        self.assertFalse(ok)
        self.assertIn("raison", motif)

    def test_remplacer_exige_l_inference_de_remplacement(self):
        reg = self.registre()
        ok, motif = mc.resoudre_inference(reg, "inf-3-Concepteur-1", "remplacee",
                                          "reformulée plus précisément")
        self.assertFalse(ok)
        self.assertIn("remplace_par", motif)

    def test_refutation_etayee_debloque_le_gate_et_reste_visible(self):
        reg = self.registre()
        ok, entree = mc.resoudre_inference(
            reg, "inf-3-Concepteur-1", "refutee",
            "le fichier cité n'est pas le code exécuté",
            preuves_contraires=["verifier_fait_interface(ou_sont_les_scripts)",
                                "lire_resultats(experience_id=68, voir_code=true)"],
            perimetre="exp 68, code exécuté (_candidat.py), phases",
            niveau_preuve="exemples", agent="Critique")
        self.assertTrue(ok)
        self.assertEqual(mc.etat_inference(reg[0]), "refutee")
        # ne bloque plus
        bloquantes = mc._inferences_bloquantes({}, reg)
        self.assertEqual(bloquantes, [])
        # mais reste consignée, avec sa raison et ses preuves
        self.assertIn("code exécuté", reg[0]["resolution_raison"])
        self.assertEqual(len(reg[0]["preuves_contraires"]), 2)

    def test_une_inference_ouverte_bloque_toujours(self):
        reg = self.registre()
        mc.qualifier_impact_inference(reg[0])
        bloquantes = mc._inferences_bloquantes({}, reg)
        self.assertEqual(len(bloquantes), 1)
        self.assertEqual(mc.etat_inference(reg[0]), "ouverte")


if __name__ == "__main__":
    unittest.main(verbosity=2)
