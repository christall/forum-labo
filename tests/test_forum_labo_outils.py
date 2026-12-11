"""Tests des outils du labo dans forum.py (decrire_experience,
demander_experience) — en particulier la régression exacte de mission006
(17-18/11/2026) : des agents avaient proposé des paramètres inventés
(eta/epochs_task2/batch/mask_path) pour plasticite.py, qui n'accepte
RÉELLEMENT que --out. Monkey-patch de forum.DOSSIER vers recherche-ia/ :
localement banc/ vit sous recherche-ia/, pas sous forum.py lui-même (c'est
le cas réel sur chaque thème de la VM où DOSSIER = le thème)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import forum
import registre

RECHERCHE_IA = Path(__file__).resolve().parent.parent / "recherche-ia"


def etat_actif():
    return {"config": {"forum": {"outils_experimentaux": True}}}


class TestGatingOutilsExperimentaux(unittest.TestCase):
    def test_desactive_par_defaut(self):
        etat = {"config": {"forum": {}}}
        for outil, args in (
            ("decrire_experience", {}),
            ("demander_experience", {"script": "plasticite.py", "hypothese_id": 1, "justification": "x"}),
            ("proposer_hypothese", {"enonce": "x", "justification": "x"}),
        ):
            r = forum.executer_outil(outil, args, etat, {"nom": "T"}, 1)
            self.assertIn("non activés", r)


class TestDecrireExperience(unittest.TestCase):
    def setUp(self):
        self._dossier_original = forum.DOSSIER
        forum.DOSSIER = RECHERCHE_IA

    def tearDown(self):
        forum.DOSSIER = self._dossier_original

    def test_sans_argument_liste_les_scripts(self):
        r = forum.executer_outil("decrire_experience", {}, etat_actif(), {"nom": "T"}, 1)
        donnees = json.loads(r)
        self.assertEqual(len(donnees["scripts_disponibles_pour_demander_experience"]), 11)
        self.assertEqual(len(donnees["scripts_non_disponibles"]), 6)

    def test_script_disponible_donne_parametres_reels(self):
        r = forum.executer_outil("decrire_experience", {"script": "plasticite.py"}, etat_actif(), {"nom": "T"}, 1)
        donnees = json.loads(r)
        self.assertTrue(donnees["disponible"])
        self.assertEqual(set(donnees["parametres_reels_extraits_du_code"]), {"--out"})
        self.assertIn("marge_lecture_fixe", donnees["metriques"])

    def test_script_non_disponible_donne_chemins_codes_en_dur(self):
        r = forum.executer_outil("decrire_experience", {"script": "audit_importance.py"}, etat_actif(), {"nom": "T"}, 1)
        donnees = json.loads(r)
        self.assertFalse(donnees["disponible"])
        self.assertTrue(donnees["chemins_codes_en_dur"])

    def test_script_inexistant(self):
        r = forum.executer_outil("decrire_experience", {"script": "ne_pas_exister.py"}, etat_actif(), {"nom": "T"}, 1)
        self.assertIn("introuvable", r)

    def test_nom_avec_traversee_refuse(self):
        r = forum.executer_outil("decrire_experience", {"script": "../../etc/passwd"}, etat_actif(), {"nom": "T"}, 1)
        self.assertIn("invalide", r)


class TestDemanderExperienceValidationParametres(unittest.TestCase):
    """La régression exacte de mission006."""

    def setUp(self):
        self._dossier_original = forum.DOSSIER
        forum.DOSSIER = RECHERCHE_IA

    def tearDown(self):
        forum.DOSSIER = self._dossier_original

    def test_parametres_inventes_de_mission006_rejetes(self):
        r = forum.executer_outil("demander_experience", {
            "script": "plasticite.py", "hypothese_id": 8,
            "justification": "reproduction mission006",
            "parametres": {"mode": "fine_tune", "eta": 0.05, "epochs_task2": 20,
                          "batch": 64, "task2_samples": 2000},
        }, etat_actif(), {"nom": "Critique"}, 2)
        self.assertIn("ERREUR DE PARAMÈTRES", r)
        for param in ("mode", "eta", "epochs_task2", "batch", "task2_samples"):
            self.assertIn(param, r)
        self.assertIn("decrire_experience", r)

    def test_mask_path_invente_pour_plasticite_rejete(self):
        r = forum.executer_outil("demander_experience", {
            "script": "plasticite.py", "hypothese_id": 9,
            "justification": "reproduction mission006 (fine-tuning protégé)",
            "parametres": {"mask_path": "importance_mask_q1.npy"},
        }, etat_actif(), {"nom": "Critique"}, 2)
        self.assertIn("ERREUR DE PARAMÈTRES", r)
        self.assertIn("mask_path", r)

    def test_script_non_disponible_toujours_rejete(self):
        r = forum.executer_outil("demander_experience", {
            "script": "audit_importance.py", "hypothese_id": 7,
            "justification": "vérifier le signe avant tout essai",
        }, etat_actif(), {"nom": "Documentaliste"}, 2)
        self.assertIn("n'est pas dans la liste des scripts", r)

    def test_ajouts_du_theme_fusionnes_par_demander(self):
        # Régression mission 073 (25/11/2026) : demander_experience appelait
        # scripts_disponibles() SANS le manifeste d'ajouts du thème — un
        # script créé par corriger_banc (dans manifeste-ajouts.json) était
        # décrit par decrire_experience mais refusé à l'exécution
        # (contradiction 12 vs 10 scripts documentée par le labo en 073).
        # Ici : DOSSIER temporaire dont banc/manifeste-ajouts.json déclare
        # un script disponible — le refus de liste ne doit PAS se produire
        # (l'erreur suivante est « script introuvable », preuve que le
        # contrôle de liste est passé).
        with tempfile.TemporaryDirectory() as tmp:
            banc = Path(tmp) / "banc"
            banc.mkdir()
            (banc / "manifeste-ajouts.json").write_text(
                json.dumps({"script_du_labo.py": {
                    "disponible": True,
                    "objectif": "créé par corriger_banc",
                    "origine": "corriger_banc"}}), encoding="utf-8")
            forum.DOSSIER = Path(tmp)
            try:
                r = forum.executer_outil("demander_experience", {
                    "script": "script_du_labo.py", "hypothese_id": 1,
                    "justification": "t",
                }, etat_actif(), {"nom": "T"}, 1)
            finally:
                forum.DOSSIER = self._dossier_original
        self.assertNotIn("n'est pas dans la liste des scripts", r)
        self.assertIn("script introuvable dans banc/", r)

    def test_aucun_parametre_passe_la_validation(self):
        # plasticite.py n'accepte que --out : aucun paramètre demandé doit
        # passer la validation (l'échec éventuel vient ensuite de bwrap,
        # absent de cet environnement de dev — testé ailleurs).
        r = forum.executer_outil("demander_experience", {
            "script": "plasticite.py", "hypothese_id": 1, "justification": "t",
        }, etat_actif(), {"nom": "T"}, 1)
        self.assertNotIn("ERREUR DE PARAMÈTRES", r)


class TestProposerHypothese(unittest.TestCase):
    """L'agent propose lui-même une hypothèse (18/11/2026) — jusqu'ici seul
    l'opérateur (Claude/Codex) appelait enregistrer_hypothese en dehors de
    toute session ; aucune hypothèse n'était jamais origine_decision='forum'."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.con = registre.connecter(str(Path(self._tmp.name) / "registre.sqlite"))

    def tearDown(self):
        self._tmp.cleanup()

    def etat_avec_cycle(self, cycle=7):
        etat = etat_actif()
        etat["cycle_actuel"] = cycle
        etat["registre_con"] = self.con
        return etat

    def test_sans_mission_id_refuse_fail_closed(self):
        etat = etat_actif()
        etat["cycle_actuel"] = None
        etat["registre_con"] = self.con
        r = forum.executer_outil("proposer_hypothese",
                                 {"enonce": "X améliore Y", "justification": "z"},
                                 etat, {"nom": "T"}, 1)
        self.assertIn("ERREUR", r)
        self.assertIn("--mission-id", r)
        self.assertEqual(registre.lister_hypotheses(self.con), [])

    def test_enonce_vide_refuse(self):
        r = forum.executer_outil("proposer_hypothese",
                                 {"enonce": "   ", "justification": "z"},
                                 self.etat_avec_cycle(), {"nom": "T"}, 1)
        self.assertIn("ERREUR", r)
        self.assertEqual(registre.lister_hypotheses(self.con), [])

    def test_succes_enregistre_origine_forum(self):
        etat = self.etat_avec_cycle(cycle=7)
        r = forum.executer_outil(
            "proposer_hypothese",
            {"enonce": "Une organisation en assemblages améliore le transfert.",
             "justification": "suite du programme, axe B"},
            etat, {"nom": "Explorateur"}, 3)
        self.assertIn("HYPOTHÈSE ENREGISTRÉE", r)
        row = self.con.execute(
            "SELECT cycle, enonce, mission_fichier, origine_decision FROM hypotheses"
        ).fetchone()
        self.assertEqual(row, (7, "Une organisation en assemblages améliore le transfert.",
                               None, "forum"))

    def test_id_renvoye_utilisable_tel_quel(self):
        etat = self.etat_avec_cycle()
        r = forum.executer_outil("proposer_hypothese",
                                 {"enonce": "H", "justification": "j"},
                                 etat, {"nom": "T"}, 1)
        hid = int(r.split("id=")[1].split(",")[0])
        self.assertEqual(
            self.con.execute("SELECT enonce FROM hypotheses WHERE id=?", (hid,)).fetchone(),
            ("H",))


class TestProposerEnseignement(unittest.TestCase):
    """Mémoire méthodologique (18/11/2026) — distincte des hypothèses."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.con = registre.connecter(str(Path(self._tmp.name) / "registre.sqlite"))

    def tearDown(self):
        self._tmp.cleanup()

    def etat(self):
        etat = etat_actif()
        etat["registre_con"] = self.con
        etat["cycle_actuel"] = 10
        return etat

    def test_categorie_invalide_refusee(self):
        r = forum.executer_outil("proposer_enseignement", {
            "categorie": "pas_une_categorie", "enonce": "x", "provenance": "y",
        }, self.etat(), {"nom": "T"}, 1)
        self.assertIn("ERREUR", r)
        self.assertEqual(registre.lister_enseignements(self.con), [])

    def test_provenance_manquante_refusee(self):
        r = forum.executer_outil("proposer_enseignement", {
            "categorie": "erreur_technique", "enonce": "x", "provenance": "",
        }, self.etat(), {"nom": "T"}, 1)
        self.assertIn("ERREUR", r)

    def test_succes_enregistre_origine_forum(self):
        r = forum.executer_outil("proposer_enseignement", {
            "categorie": "controle_utile",
            "enonce": "vérifier où une métrique est calculée avant de la citer",
            "provenance": "hypothèse 27, cycle 9",
        }, self.etat(), {"nom": "Critique"}, 4)
        self.assertIn("ENSEIGNEMENT ENREGISTRÉ", r)
        row = self.con.execute(
            "SELECT categorie, origine_decision, cycle FROM enseignements").fetchone()
        self.assertEqual(row, ("controle_utile", "forum", 10))

    def test_desactive_par_defaut_hors_outils_experimentaux(self):
        etat = {"config": {"forum": {}}}
        r = forum.executer_outil("proposer_enseignement", {
            "categorie": "controle_utile", "enonce": "x", "provenance": "y",
        }, etat, {"nom": "T"}, 1)
        self.assertIn("non activés", r)


class TestResumeEnseignements(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.con = registre.connecter(str(Path(self._tmp.name) / "registre.sqlite"))

    def tearDown(self):
        self._tmp.cleanup()

    def test_vide_si_aucun_enseignement(self):
        self.assertEqual(forum.resume_enseignements(self.con), "")

    def test_contient_categorie_et_enonce(self):
        registre.enregistrer_enseignement(
            self.con, "erreur_technique", "ne pas resoummettre après un succès",
            provenance="hypothèse 27")
        resume = forum.resume_enseignements(self.con)
        self.assertIn("erreur_technique", resume)
        self.assertIn("ne pas resoummettre après un succès", resume)
        self.assertIn("hypothèse 27", resume)

    def test_contredit_depuis_est_signale(self):
        registre.enregistrer_enseignement(
            self.con, "methode_efficace", "x", provenance="p",
            niveau_validation="contredit_depuis")
        self.assertIn("CONTREDIT DEPUIS", forum.resume_enseignements(self.con))

    def test_regle_numerotee_citable_et_preferee_a_lenonce(self):
        # 19/11/2026 — « R<id> » rend l'usage mesurable ; la règle courte
        # remplace l'énoncé long quand elle existe.
        eid = registre.enregistrer_enseignement(
            self.con, "controle_utile", "un long énoncé narratif",
            provenance="hypothèse 27", regle_courte="Vérifier la métrique.")
        resume = forum.resume_enseignements(self.con)
        self.assertIn(f"R{eid}.", resume)
        self.assertIn("Vérifier la métrique.", resume)
        self.assertNotIn("un long énoncé narratif", resume)

    def test_repli_sur_lenonce_sans_regle_courte(self):
        registre.enregistrer_enseignement(
            self.con, "erreur_technique", "un long énoncé narratif",
            provenance="hypothèse 27")
        resume = forum.resume_enseignements(self.con)
        self.assertIn("un long énoncé narratif", resume)

    def test_plus_recent_en_premier(self):
        registre.enregistrer_enseignement(
            self.con, "controle_utile", "vieux", provenance="p1")
        registre.enregistrer_enseignement(
            self.con, "controle_utile", "récent", provenance="p2")
        resume = forum.resume_enseignements(self.con)
        self.assertLess(resume.index("récent"), resume.index("vieux"))


class TestCompterAppel(unittest.TestCase):
    """Régression audit 014 (recommandation ②) : une tentative morte avant
    tout fournisseur était comptée sous le pseudo-fournisseur « aucun » et
    la table de coûts du rapport affichait « aucun | 1 | 0.0000 »."""

    def setUp(self):
        self._dossier_original = forum.DOSSIER
        self._tmp = tempfile.TemporaryDirectory()
        forum.DOSSIER = Path(self._tmp.name)

    def tearDown(self):
        forum.DOSSIER = self._dossier_original
        self._tmp.cleanup()

    def etat_compteur(self):
        return {
            "config": {
                "fournisseurs": {"sans_cle": {}, "avec_cle": {},
                                 "fallback_universel": None},
                "cout_par_million_tokens": {},
                "forum": {"cout_max_session_eur": None},
                "validation_invitations": {"taux_usd_eur": 1.0},
                "logs": {"appels_api": "appels_api.jsonl"},
            },
            "compteur": {"appels": 0, "echecs": 0, "total": 0.0,
                         "recherches": 0, "cout_recherches": 0.0,
                         "par_fournisseur": {}, "par_modele": {},
                         "appels_par_fournisseur": {}},
            "tour_en_cours": 1,
        }

    def test_appel_sans_fournisseur_compte_en_echec_pas_en_ligne_fournisseur(self):
        etat = self.etat_compteur()
        forum.compter_appel(etat, {"nom": "A", "modele": "m"}, None, "aucun",
                            erreur="fournisseur injoignable")
        self.assertNotIn("aucun", etat["compteur"]["appels_par_fournisseur"])
        self.assertNotIn("aucun", etat["compteur"]["par_fournisseur"])
        self.assertEqual(etat["compteur"]["appels"], 1)
        self.assertEqual(etat["compteur"]["echecs"], 1)

    def test_appel_fournisseur_reel_compte_normalement(self):
        etat = self.etat_compteur()
        forum.compter_appel(etat, {"nom": "A", "modele": "m"}, None, "fireworks",
                            modele_id="m1")
        self.assertEqual(etat["compteur"]["appels_par_fournisseur"].get("fireworks"), 1)


if __name__ == "__main__":
    unittest.main()


class TestHypotheseInconnue(unittest.TestCase):
    """Crash mission 022 (21/11) : un hypothese_id inconnu plantait la
    session (FK IntegrityError). Le handler doit renvoyer une ERREUR propre."""

    def setUp(self):
        self._dossier_original = forum.DOSSIER
        forum.DOSSIER = RECHERCHE_IA

    def tearDown(self):
        forum.DOSSIER = self._dossier_original

    def test_demander_experience_hypothese_inconnue_erreur_propre(self):
        import tempfile, pathlib
        import registre as reg
        tmp = tempfile.mkdtemp()
        con = reg.connecter(pathlib.Path(tmp) / "registre.sqlite")
        etat = etat_actif()
        etat["registre_con"] = con
        r = forum.executer_outil("demander_experience",
                                 {"hypothese_id": 99999, "script": "regimes.py"},
                                 etat, {"nom": "T"}, 1)
        self.assertTrue(str(r).startswith("ERREUR"),
                        f"attendu ERREUR propre, reçu : {str(r)[:120]}")


def _run():
    unittest.main(verbosity=2)


if __name__ == "__main__":
    _run()
