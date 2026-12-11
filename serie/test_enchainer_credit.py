"""Enchaîneur (24/11/2026) : arrêt de chaîne sur épuisement de crédit d'un
modèle payant — signatures FATALES seulement, jamais les transitoires."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

CHEMIN = Path(__file__).resolve().parent.parent / "serie" / "enchainer_serie.py"
_spec = importlib.util.spec_from_file_location("enchainer_serie", CHEMIN)
ench = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ench)


class TestEpuisementCredit(unittest.TestCase):
    def test_signatures_fatales_detectees(self):
        for signature in ["insufficient_quota", "insufficient balance",
                          "balance too low", "out of credits",
                          "no credit remaining", "billing hard limit",
                          "plus de crédit", "crédit épuisé",
                          "crédit insuffisant", "solde insuffisant"]:
            self.assertEqual(ench.detecter_epuisement(
                f"rapport propre\nAPI: {signature} sur deepseek",
                "/inexistant.log"), signature.lower())

    def test_insensitive_et_majuscules(self):
        self.assertIsNotNone(ench.detecter_epuisement(
            "ERROR: INSUFFICIENT_QUOTA", "/inexistant.log"))

    def test_transitoires_ignores(self):
        for texte in ["Rate limit exceeded (429)",
                      "Quota de développement : 0",
                      "quota dépassé pour cette session",
                      "402 requêtes réussies sur 500",
                      "le quota de la mission est respecté"]:
            self.assertIsNone(ench.detecter_epuisement(
                texte, "/inexistant.log"), texte)

    def test_detection_dans_le_log_console(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "console.log"
            log.write_text("x" * 500 + "\nErreur fournisseur : out of credits\n",
                           encoding="utf-8")
            self.assertEqual(ench.detecter_epuisement(
                "rapport sans trace", str(log)), "out of credits")


class TestExtraireDecisions(unittest.TestCase):
    """30/11/2026 (076, 11e tentative) : la section « Avancement du
    programme » cite l'état PÉRIMÉ du registre programme (« DECISION P1 :
    NON_TESTEE » écrit avant que 235 ne soit tranchée) ; la dernière
    occurrence écrasait les 10 décisions NON_CONCLUANTE de la session
    validées par le gate."""

    def test_etat_perime_de_lavancement_necrase_pas_les_decisions(self):
        rapport = (
            "Tour 6 — Critique.\nDECISION P1 : NON_CONCLUANTE — exp 235 VALID.\n"
            "Tour 8 — Documentaliste.\nDECISION P1 : NON_CONCLUANTE — converge.\n"
            "## Décisions scientifiques par proposition\n"
            "## FINAL_GATE\nFINAL_STATUS = **LIVRABLE_HOLD**\n"
            "## Avancement du programme\n"
            "- en_cours — … : NON TESTÉ … ; DECISION P1 : NON_TESTEE.\n"
            "## Coûts cumulés du laboratoire\n")
        self.assertEqual(ench.extraire_decisions(rapport),
                         {"P1": "NON_CONCLUANTE"})

    def test_gabarit_verdict_toujours_filtre(self):
        rapport = ("DECISION P1 : SOUTENUE — vraie décision.\n"
                   "DECISION P1 : VERDICT — justification (gabarit recopié).\n")
        self.assertEqual(ench.extraire_decisions(rapport), {"P1": "SOUTENUE"})

    def test_menu_des_verdicts_ignore(self):
        rapport = "DECISION P1 : SOUTENUE | REFUTEE | NON_CONCLUANTE\n"
        self.assertEqual(ench.extraire_decisions(rapport), {})

    def test_memoire_cumulee_bornee_aussi(self):
        rapport = ("DECISION P1 : REFUTEE — décision de session.\n"
                   "## Mémoire (état cumulé après session)\n"
                   "DECISION P1 : NON_TESTEE — ancienne session citée.\n")
        self.assertEqual(ench.extraire_decisions(rapport), {"P1": "REFUTEE"})


class TestExtrairePropositionMarqueurs(unittest.TestCase):
    """30/11/2026 (mission 077) : la consigne de mission citée dans le
    rapport contient les deux marqueurs EN LIGNE (« encadré par `<!-- DEBUT
    PROPOSITION -->` et `<!-- FIN PROPOSITION -->` ») — la recherche en
    sous-chaîne libre extrayait « ` et ` » (6 car.) au lieu de la
    proposition, dont les marqueurs sont SEULS sur leur ligne."""

    def _rapport(self, corps):
        return ("## Proposition de mission suivante (078)\n"
                + corps + "\nDECISION P1 : SOUTENUE — proposition complète.\n")

    def test_consigne_citee_en_ligne_ninterfere_pas(self):
        consigne = ("I3. Son corps DOIT être encadré par `<!-- DEBUT "
                    "PROPOSITION -->` et `<!-- FIN PROPOSITION -->` (marqueurs "
                    "seuls sur leur ligne).\n")
        vraie = ("<!-- DEBUT PROPOSITION -->\n## MODÈLE CANONIQUE DE LA MISSION\n"
                 "### Question exacte\n> Question de test ?\n"
                 "## Contraintes\nQuota de développement : 0.\n"
                 "<!-- FIN PROPOSITION -->\n")
        rapport = self._rapport(consigne + vraie)
        extrait = ench.extraire_proposition(rapport, "078")
        self.assertIn("Question de test", extrait)
        self.assertNotIn("encadré par", extrait)
        # le bloc canonique est sauté : la question reste, l'en-tête non
        self.assertNotIn("MODÈLE CANONIQUE DE LA MISSION", extrait)

    def test_cas_reel_077_du_registre(self):
        """Fixture du rapport réel (consigne inline + vraie proposition) —
        l'ancien chemin rendait « ` et ` » (6 car.)."""
        consigne = ("I3. LA PROPOSITION 078 est le livrable principal — … "
                    "ENCADREMENT OBLIGATOIRE du corps de la proposition par les "
                    "deux marqueurs exacts `<!-- DEBUT PROPOSITION -->` et "
                    "`<!-- FIN PROPOSITION -->`, chacun seul sur sa ligne.\n")
        vraie = ("<!-- DEBUT PROPOSITION -->\n## MODÈLE CANONIQUE DE LA MISSION\n"
                 "### Question exacte\n> Le bras à contenu nul discrimine-t-il "
                 "la zone intermédiaire basse ?\n"
                 "### Invariants\n"
                 "I1. État vérifié : la mission 076 est close sur P1 "
                 "NON_CONCLUANTE (0.004370/0.004424 à a=0, intermédiaire basse).\n"
                 "I2. Un témoin no_replay apparié graine par graine est "
                 "obligatoire pour chaque contraste.\n"
                 "I3. Aucune conclusion sans EXPERIMENT_VALID du registre.\n"
                 "### Hors périmètre\n"
                 "Les fils A2 et σ-cues, non pertinents pour ce contraste.\n"
                 "## Ce que vous avez à faire\n"
                 "1. Lire les expériences 234 et 235 par graine.\n"
                 "2. Construire le contraste apparié no_replay.\n"
                 "3. Conclure par DECISION P1.\n"
                 "## Contraintes\n"
                 "Quota de développement : 3 soumissions par session.\n"
                 "<!-- FIN PROPOSITION -->\n")
        rapport = self._rapport(consigne + vraie)
        extrait = ench.extraire_proposition(rapport, "078")
        self.assertIn("discrimine-t-il", extrait)
        self.assertGreater(len(extrait), 50)
        valide, raison = ench.valider_proposition_mechanique(extrait)
        self.assertTrue(valide, raison)


class TestEtapeSuivanteModeOuvert(unittest.TestCase):
    """Boucle en 3 temps (30/11/2026) : après une étude sans proposition, la
    désignation prend le relais au lieu de la pause — et une désignation sans
    proposition valide reste une pause (fail closed)."""

    def test_designation_avec_proposition_lance_letude(self):
        self.assertEqual(
            ench.etape_suivante_mode_ouvert("designation", "079", 3, 8, True),
            ("etude", "080", "proposition de la désignation"))

    def test_designation_sans_proposition_pause(self):
        self.assertEqual(
            ench.etape_suivante_mode_ouvert("designation", "081", 4, 8, False)[0],
            "pause")

    def test_etude_sans_proposition_lance_la_designation(self):
        self.assertEqual(
            ench.etape_suivante_mode_ouvert("etude", "078", 2, 8, False),
            ("designation", "079",
             "étude sans proposition — désignation du fil suivant"))

    def test_etude_avec_proposition_enchainee_directement(self):
        self.assertEqual(
            ench.etape_suivante_mode_ouvert("etude", "080", 3, 8, True),
            ("etude", "081", "proposition du labo (étude)"))

    def test_plafond_et_identifiant_non_numerique(self):
        self.assertEqual(
            ench.etape_suivante_mode_ouvert("etude", "080", 8, 8, False)[0],
            "pause")
        self.assertEqual(
            ench.etape_suivante_mode_ouvert("etude", "abc", 1, 8, False)[0],
            "pause")


class TestPreparerGabaritDesignation(unittest.TestCase):
    def test_placeholders_remplaces(self):
        gabarit = ("# Mission __ID_MISSION__ — DÉSIGNER la suite\n"
                   "## Proposition de mission suivante (__ID_SUIVANT__)\n")
        texte = ench.preparer_gabarit_designation(gabarit, "079", 80)
        self.assertIn("# Mission 079 —", texte)
        self.assertIn("(080)", texte)  # 01/12/2026 : padding :03d, comme l'extracteur
        self.assertNotIn("__ID_", texte)

    def test_id_suivant_padde_comme_lextracteur(self):
        """Régression 01/12 (désignation 081) : str(82) produisait « (82) »
        alors que l'extracteur cherche « 082 » — échec silencieux, chaîne en
        pause fail-closed."""
        gabarit = ("# Mission __ID_MISSION__ — DÉSIGNER la suite\n"
                   "## Proposition de mission suivante (__ID_SUIVANT__)\n")
        texte = ench.preparer_gabarit_designation(gabarit, "081", 82)
        self.assertIn("(082)", texte)

    def test_placeholder_manquant_erreur_dure(self):
        with self.assertRaises(SystemExit):
            ench.preparer_gabarit_designation(
                "# Mission __ID_MISSION__ — sans proposition\n", "079", 80)
        with self.assertRaises(SystemExit):
            ench.preparer_gabarit_designation(
                "## Proposition (__ID_SUIVANT__)\n", "079", 80)


class TestBorneLongueurPropositions(unittest.TestCase):
    """07/12/2026 (décision Christophe) : borne haute relevée 6000 -> 9500 —
    la borne 6000 n'a jamais attrapé que d'excellentes propositions."""

    def _prop_de(self, n):
        corps = "x" * n
        return ("## MODÈLE CANONIQUE DE LA MISSION\n"
                "### Question exacte\n> Le laboratoire mesure-t-il ceci ?\n"
                "### Invariants\nI1. " + corps + "\n"
                "### Hors périmètre\nRien.\n"
                "## Contraintes\nQuota de développement : 3 soumissions.\n")

    def test_9000_car_accepte(self):
        valide, raison = ench.valider_proposition_mechanique(self._prop_de(9000))
        self.assertTrue(valide, raison)

    def test_9600_car_refuse(self):
        valide, raison = ench.valider_proposition_mechanique(self._prop_de(9600))
        self.assertFalse(valide)
        self.assertIn("longueur", raison)


class TestQuestionAbsenteBloquante(unittest.TestCase):
    """05/12/2026 (crash de la 149) : question_absente n'est pas un défaut
    nettoyable — la validation de proposition doit le refuser MÊME quand
    degrade_autorise est vrai (le forum refuse au lancement de toute façon ;
    le refuser ici évite l'arrêt « pas de rapport exploitable »)."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        (Path(self._tmp.name) / "config.yaml").write_text(
            "integrite_modele:\n  degrade_autorise: true\n")
        self._ancien = ench.THEME
        ench.THEME = Path(self._tmp.name)

    def tearDown(self):
        ench.THEME = self._ancien
        self._tmp.cleanup()

    def test_question_en_prose_libre_est_refusee(self):
        prop = ("## MODÈLE CANONIQUE DE LA MISSION\n"
                "### Question exacte\nSur un banc étendu à 14 paramètres, un "
                "bras d'importance paramétrique protège-t-il la tâche 1 "
                "autant qu'un rejeu contingent apparié en scalaires d'état ?\n"
                "### Invariants\n"
                "I1. État = sources vivantes : lire les synthèses et "
                "l'inventaire avant tout seuil et toute déclaration de clé.\n"
                "I2. Étendre le banc est obligatoire avant toute soumission : "
                "bras importance, importance permutée, comptage de scalaires "
                "d'état des deux côtés ; ne déclarer au contrat que des bras "
                "et métriques existants dans le banc étendu.\n"
                "I3. L'appariement est compté en scalaires d'état, jamais en "
                "norme ni en coefficient ; les contrôles restent des "
                "contrôles, pas la mesure.\n"
                "I4. Métriques existantes exactes, moment de mesure déclaré "
                "au contrat, aucune métrique inventée.\n"
                "### Hors périmètre\nNouvelles hypothèses hors du fil ; "
                "instrumentation du labo pour elle-même.\n"
                "## Ce que vous avez à faire\n1. Étendre le banc puis le "
                "décrire avant tout seuil. 2. Rédiger le contrat en 10 "
                "points. 3. Soumettre le développement et conclure seulement "
                "sur EXPERIMENT_VALID.\n"
                "## Contraintes\nQuota de développement : 3 soumissions par "
                "session, comptées par le système.\n")
        valide, raison = ench.valider_proposition_mechanique(prop)
        self.assertFalse(valide)
        self.assertIn("question", raison.lower())

    def test_question_en_citation_passe_malgre_acteur_bruite(self):
        # Un défaut NETTOYABLE (acteur bruité) reste accepté en dégradé —
        # seul question_absente est bloquant.
        prop = ("## MODÈLE CANONIQUE DE LA MISSION\n"
                "### Question exacte\n> Sur un banc étendu à 14 paramètres, "
                "un bras d'importance paramétrique protège-t-il la tâche 1 "
                "autant qu'un rejeu contingent apparié en scalaires d'état ?\n"
                "### Invariants\n"
                "I1. État = sources vivantes : lire les synthèses et "
                "l'inventaire avant tout seuil et toute déclaration de clé.\n"
                "I2. Étendre le banc est obligatoire avant toute soumission : "
                "bras importance, importance permutée, comptage de scalaires "
                "d'état des deux côtés ; ne déclarer au contrat que des bras "
                "et métriques existants dans le banc étendu.\n"
                "I3. L'appariement est compté en scalaires d'état, jamais en "
                "norme ni en coefficient ; les contrôles restent des "
                "contrôles, pas la mesure.\n"
                "I4. Métriques existantes exactes, moment de mesure déclaré "
                "au contrat, aucune métrique inventée.\n"
                "### Hors périmètre\nNouvelles hypothèses hors du fil ; "
                "instrumentation du labo pour elle-même.\n"
                "## Ce que vous avez à faire\n1. Étendre le banc puis le "
                "décrire avant tout seuil. 2. Rédiger le contrat en 10 "
                "points. 3. Soumettre le développement et conclure seulement "
                "sur EXPERIMENT_VALID.\n"
                "## Contraintes\nQuota de développement : 3 soumissions par "
                "session, comptées par le système.\n")
        valide, _ = ench.valider_proposition_mechanique(prop)
        self.assertTrue(valide)


if __name__ == "__main__":
    unittest.main(verbosity=2)
