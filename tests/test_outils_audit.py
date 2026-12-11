"""Tests des outils du thème « audit » (27-28/11/2026) : decrire_harnais,
lire_code_harnais, lire_journal, verifier_diagnostic — allowlist fermée,
anti-traversée, fail-closed sans audit_code/outils_experimentaux, et la
boucle de vérification mécanique (py_compile, lancer_tests, rejouer_fonction,
proposer_correctif) qui est tout le point de ce thème (cf. forum/CLAUDE.md,
27-28/11/2026). `proposer_correctif` (28/11) étend la boucle : le labo peut
RÉDIGER un correctif vérifié par py_compile, mais UNIQUEMENT sous son propre
dossier `propositions_correctifs/` — jamais sur le fichier réel, jamais
appliqué automatiquement. `rejouer_fonction(proposition=...)` permet de
vérifier que le correctif résout le symptôme, pas seulement qu'il compile."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import forum
import manifeste_harnais


def etat_audit():
    return {"config": {"forum": {"outils_experimentaux": True, "audit_code": True}}}


def etat_sans_audit_code():
    return {"config": {"forum": {"outils_experimentaux": True}}}


def etat_sans_rien():
    return {"config": {"forum": {}}}


AGENT = {"nom": "T"}


class TestGatingAuditCode(unittest.TestCase):
    """Même discipline fail-closed que les autres outils expérimentaux :
    chaque fonction re-vérifie le flag elle-même, pas seulement la liste
    d'outils exposée au modèle."""

    def test_refuse_sans_outils_experimentaux(self):
        for outil, args in (
            ("decrire_harnais", {}),
            ("lire_code_harnais", {"fichier": "forum.py"}),
            ("lire_journal", {"theme_cible": "labo-autonome", "fichier": "appels_api.jsonl"}),
            ("verifier_diagnostic", {"description": "x", "action": "py_compile", "fichier": "forum.py"}),
        ):
            r = forum.executer_outil(outil, args, etat_sans_rien(), AGENT, 1)
            self.assertIn("non activé", r)

    def test_refuse_outils_experimentaux_sans_audit_code(self):
        """outils_experimentaux seul (ex. labo-autonome) ne doit JAMAIS
        exposer l'audit du harnais — audit_code est une clé séparée."""
        r = forum.executer_outil("decrire_harnais", {}, etat_sans_audit_code(), AGENT, 1)
        self.assertIn("non activé", r)

    def test_optionnels_audit_code_absent_du_gate_hors_outils_experimentaux(self):
        """Les 4 outils ne doivent PAS être montrés au modèle si
        outils_experimentaux est faux, même avec audit_code à true (défense
        en profondeur : la liste exposée dépend d'abord du flag maître)."""
        etat = {"config": {"forum": {"audit_code": True}}}
        r = forum.executer_outil("decrire_harnais", {}, etat, AGENT, 1)
        self.assertIn("non activé", r)


class TestDecrireHarnais(unittest.TestCase):
    def test_sans_argument_liste_les_fichiers(self):
        r = forum.executer_outil("decrire_harnais", {}, etat_audit(), AGENT, 1)
        donnees = json.loads(r)
        self.assertIn("forum.py", donnees["fichiers_disponibles"])
        self.assertIn("serie/enchainer_serie.py", donnees["fichiers_disponibles"])

    def test_fichier_disponible_donne_fonctions_reelles(self):
        r = forum.executer_outil(
            "decrire_harnais", {"fichier": "manifeste_banc.py"}, etat_audit(), AGENT, 1)
        donnees = json.loads(r)
        self.assertIn("extraire_signature_argparse",
                      donnees["fonctions_reelles_extraites_du_code"])

    def test_fichier_non_repertorie_refuse(self):
        r = forum.executer_outil(
            "decrire_harnais", {"fichier": "live_server.py quelque chose"},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))
        self.assertIn("non autorisé", r)

    def test_fichier_theme_specifique_sans_theme_cible_refuse(self):
        r = forum.executer_outil(
            "decrire_harnais", {"fichier": "serie/enchainer_serie.py"},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))
        self.assertIn("spécifique à un thème", r)


class TestLireCodeHarnais(unittest.TestCase):
    def setUp(self):
        self._dossier_original = forum.DOSSIER
        forum.DOSSIER = Path(__file__).resolve().parent.parent

    def tearDown(self):
        forum.DOSSIER = self._dossier_original

    def test_lecture_numerotee(self):
        r = forum.executer_outil(
            "lire_code_harnais", {"fichier": "model_canonique.py", "debut": 1, "fin": 5},
            etat_audit(), AGENT, 1)
        donnees = json.loads(r)
        self.assertEqual(donnees["lignes"].split("/")[0], "1-5")
        self.assertTrue(donnees["contenu"].startswith("1\t"))

    def test_plage_bornee_a_400_lignes(self):
        r = forum.executer_outil(
            "lire_code_harnais", {"fichier": "forum.py", "debut": 1, "fin": 999999},
            etat_audit(), AGENT, 1)
        donnees = json.loads(r)
        debut, fin = (int(x) for x in donnees["lignes"].split("/")[0].split("-"))
        self.assertLessEqual(fin - debut, 400)

    def test_fichier_hors_allowlist_refuse(self):
        r = forum.executer_outil(
            "lire_code_harnais", {"fichier": ".env"}, etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))

    def test_traversee_refusee(self):
        r = forum.executer_outil(
            "lire_code_harnais", {"fichier": "../../../etc/passwd"},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))

    def test_fichier_specifique_theme_inconnu_refuse(self):
        r = forum.executer_outil(
            "lire_code_harnais",
            {"fichier": "serie/enchainer_serie.py", "theme_cible": "nexistepas"},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))


class TestLireJournal(unittest.TestCase):
    def test_motif_non_autorise_refuse(self):
        for fichier in (".env", "../forum/.env", "config.yaml", "admin.py"):
            r = forum.executer_outil(
                "lire_journal", {"theme_cible": "labo-autonome", "fichier": fichier},
                etat_audit(), AGENT, 1)
            self.assertTrue(r.startswith("ERREUR"), f"{fichier} aurait dû être refusé")

    def test_theme_cible_invalide_refuse(self):
        r = forum.executer_outil(
            "lire_journal",
            {"theme_cible": "../../etc", "fichier": "appels_api.jsonl"},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))

    def test_lecture_reelle_avec_filtre(self):
        with tempfile.TemporaryDirectory(dir=str(Path(__file__).resolve().parent.parent)) as d:
            theme = Path(d)
            (theme / "appels_api.jsonl").write_text(
                '{"agent": "A", "erreur": null}\n{"agent": "B", "erreur": "401"}\n',
                encoding="utf-8")
            nom_theme = theme.name
            original = forum.RACINE_THEMES_AUDIT
            try:
                forum.RACINE_THEMES_AUDIT = theme.parent
                r = forum.executer_outil(
                    "lire_journal",
                    {"theme_cible": nom_theme, "fichier": "appels_api.jsonl", "filtre": "401"},
                    etat_audit(), AGENT, 1)
            finally:
                forum.RACINE_THEMES_AUDIT = original
            self.assertIn("401", r)
            self.assertNotIn('"erreur": null', r)


class TestVerifierDiagnostic(unittest.TestCase):
    def setUp(self):
        self._dossier_original = forum.DOSSIER
        forum.DOSSIER = Path(__file__).resolve().parent.parent

    def tearDown(self):
        forum.DOSSIER = self._dossier_original

    def test_py_compile_sur_fichier_valide(self):
        r = forum.executer_outil(
            "verifier_diagnostic",
            {"description": "x", "action": "py_compile", "fichier": "model_canonique.py"},
            etat_audit(), AGENT, 1)
        donnees = json.loads(r)
        self.assertEqual(donnees["resultat"], "OK")

    def test_py_compile_sur_fichier_hors_allowlist_refuse(self):
        r = forum.executer_outil(
            "verifier_diagnostic",
            {"description": "x", "action": "py_compile", "fichier": "tests/test_outils_audit.py"},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))

    def test_action_inconnue_refusee(self):
        r = forum.executer_outil(
            "verifier_diagnostic",
            {"description": "x", "action": "executer_shell_arbitraire"},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))
        self.assertIn("py_compile, lancer_tests, rejouer_fonction", r)

    def test_rejouer_fonction_reelle(self):
        """Exactement la méthode manuelle utilisée le 26-27/11/2026 pour
        confirmer le bug extraire_proposition et le faux positif
        claims_experimentales — ici sur model_canonique.normaliser, pure et
        déterministe."""
        r = forum.executer_outil(
            "verifier_diagnostic",
            {"description": "normaliser retire les accents et les signes =",
             "action": "rejouer_fonction", "fichier": "model_canonique.py",
             "fonction": "normaliser", "args": ["Café = 1 café"]},
            etat_audit(), AGENT, 1)
        donnees = json.loads(r)
        self.assertEqual(json.loads(donnees["resultat"]), "cafe 1 cafe")

    def test_rejouer_fonction_inexistante_refuse(self):
        r = forum.executer_outil(
            "verifier_diagnostic",
            {"description": "x", "action": "rejouer_fonction",
             "fichier": "model_canonique.py", "fonction": "cette_fonction_n_existe_pas",
             "args": []},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))

    def test_rejouer_fonction_capture_exception_reelle(self):
        """Une exception RÉELLE doit être rapportée telle quelle, jamais
        masquée en erreur générique — c'est une information de diagnostic,
        pas un échec de l'outil."""
        r = forum.executer_outil(
            "verifier_diagnostic",
            {"description": "x", "action": "rejouer_fonction",
             "fichier": "model_canonique.py", "fonction": "normaliser",
             "args": []},  # normaliser(texte) exige 1 argument positionnel
            etat_audit(), AGENT, 1)
        donnees = json.loads(r)
        self.assertEqual(donnees["exception"], "TypeError")

    def test_args_non_liste_refuse(self):
        r = forum.executer_outil(
            "verifier_diagnostic",
            {"description": "x", "action": "rejouer_fonction",
             "fichier": "model_canonique.py", "fonction": "normaliser",
             "args": {"texte": "x"}},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))

    def test_lancer_tests_sans_dossier_tests_refuse(self):
        etat = etat_audit()
        with tempfile.TemporaryDirectory(dir=str(forum.DOSSIER)) as d:
            original = forum.DOSSIER
            try:
                forum.DOSSIER = Path(d)
                r = forum.executer_outil(
                    "verifier_diagnostic",
                    {"description": "x", "action": "lancer_tests"}, etat, AGENT, 1)
            finally:
                forum.DOSSIER = original
        self.assertTrue(r.startswith("ERREUR"))


class TestProposerCorrectif(unittest.TestCase):
    """28/11/2026 — isolation stricte : chaque test travaille dans un
    dossier SCRATCH (copie de model_canonique.py), jamais dans le vrai
    dépôt, pour que propositions_correctifs/ n'y laisse aucune trace."""

    # Vérifiée unique dans model_canonique.py (count==1) avant usage — jamais
    # deviner une ancre, cf. forum/CLAUDE.md « Pas d'approximation ».
    ANCRE_REELLE = '    """Minuscules, accents translittérés, ponctuation remplacée par des'

    def setUp(self):
        self._dossier_original = forum.DOSSIER
        self._scratch = Path(tempfile.mkdtemp())
        shutil.copy(
            Path(__file__).resolve().parent.parent / "model_canonique.py",
            self._scratch / "model_canonique.py")
        forum.DOSSIER = self._scratch

    def tearDown(self):
        forum.DOSSIER = self._dossier_original
        shutil.rmtree(self._scratch, ignore_errors=True)

    def _appeler(self, **kwargs):
        base = {"description": "test", "action": "proposer_correctif",
                "fichier": "model_canonique.py"}
        base.update(kwargs)
        return forum.executer_outil("verifier_diagnostic", base, etat_audit(), AGENT, 1)

    def test_ancre_trop_courte_refusee(self):
        r = self._appeler(ancienne_chaine="def x", nouvelle_chaine="def y")
        self.assertTrue(r.startswith("ERREUR"))
        self.assertIn("trop courte", r)

    def test_ancre_absente_refusee(self):
        r = self._appeler(ancienne_chaine="x" * 25, nouvelle_chaine="y" * 25)
        self.assertTrue(r.startswith("ERREUR"))
        self.assertIn("introuvable", r)

    def test_noop_refuse(self):
        r = self._appeler(ancienne_chaine=self.ANCRE_REELLE,
                          nouvelle_chaine=self.ANCRE_REELLE)
        self.assertTrue(r.startswith("ERREUR"))

    def test_ancre_dupliquee_refusee(self):
        contenu = (self._scratch / "model_canonique.py").read_text(encoding="utf-8")
        freq = {}
        for ligne in contenu.split("\n"):
            s = ligne.strip()
            if len(s) >= 22:
                freq[s] = freq.get(s, 0) + 1
        dupliquees = [s for s, n in freq.items() if n > 1]
        self.assertTrue(dupliquees, "aucune ligne dupliquée trouvée pour ce test")
        r = self._appeler(ancienne_chaine=dupliquees[0],
                          nouvelle_chaine=dupliquees[0] + " # x")
        self.assertTrue(r.startswith("ERREUR"))
        self.assertIn("apparaît", r)

    def test_fichier_hors_allowlist_refuse(self):
        r = forum.executer_outil(
            "verifier_diagnostic",
            {"description": "test", "action": "proposer_correctif", "fichier": ".env",
             "ancienne_chaine": "x" * 25, "nouvelle_chaine": "y" * 25},
            etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))

    def test_fail_closed_sans_audit_code(self):
        base = {"description": "test", "action": "proposer_correctif",
                "fichier": "model_canonique.py",
                "ancienne_chaine": "x" * 25, "nouvelle_chaine": "y" * 25}
        r = forum.executer_outil("verifier_diagnostic", base,
                                 etat_sans_audit_code(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))
        self.assertIn("non activé", r)

    def test_echec_syntaxe_ne_persiste_rien(self):
        r = self._appeler(ancienne_chaine=self.ANCRE_REELLE,
                          nouvelle_chaine="def normaliser(texte SYNTAXE_CASSEE:")
        donnees = json.loads(r)
        self.assertEqual(donnees["resultat"], "ERREUR_SYNTAXE")
        self.assertFalse((self._scratch / "propositions_correctifs").exists(),
                         "aucun fichier ne doit être écrit si py_compile échoue")

    def test_fichier_live_jamais_modifie(self):
        avant = (self._scratch / "model_canonique.py").read_text(encoding="utf-8")
        self._appeler(ancienne_chaine=self.ANCRE_REELLE,
                      nouvelle_chaine=self.ANCRE_REELLE.replace("Minuscules", "MINUSCULES"))
        apres = (self._scratch / "model_canonique.py").read_text(encoding="utf-8")
        self.assertEqual(avant, apres)

    def test_cas_reussi_ecrit_py_et_json_sous_le_theme_courant(self):
        r = self._appeler(ancienne_chaine=self.ANCRE_REELLE,
                          nouvelle_chaine=self.ANCRE_REELLE.replace("Minuscules", "MINUSCULES"))
        donnees = json.loads(r)
        self.assertEqual(donnees["py_compile"], "OK")
        nom = donnees["proposition"]
        dossier_props = self._scratch / "propositions_correctifs"
        self.assertTrue((dossier_props / nom).is_file())
        self.assertTrue((dossier_props / nom.replace(".py", ".json")).is_file())
        meta = json.loads((dossier_props / nom.replace(".py", ".json")).read_text())
        self.assertIsNone(meta["theme_cible"])
        self.assertEqual(meta["fichier"], "model_canonique.py")
        self.assertEqual(meta["py_compile"], "OK")
        contenu_patche = (dossier_props / nom).read_text(encoding="utf-8")
        self.assertIn("MINUSCULES", contenu_patche)

    def test_ecrit_sous_le_theme_courant_meme_avec_theme_cible_different(self):
        """`theme_cible` ne doit influencer QUE quel fichier est LU (via
        _chemin_harnais_valide) — jamais où la proposition est ÉCRITE.
        `RACINE_THEMES_AUDIT` est temporairement monkeypatché vers un faux
        thème « labo-autonome » pour tester ça sans dépendre de la VM."""
        faux_themes = Path(tempfile.mkdtemp())
        faux_labo = faux_themes / "labo-autonome"
        faux_labo.mkdir()
        shutil.copy(self._scratch / "model_canonique.py", faux_labo / "model_canonique.py")
        racine_originale = forum.RACINE_THEMES_AUDIT
        forum.RACINE_THEMES_AUDIT = faux_themes
        try:
            r = self._appeler(ancienne_chaine=self.ANCRE_REELLE,
                              nouvelle_chaine=self.ANCRE_REELLE.replace("Minuscules", "MINUSCULES"),
                              theme_cible="labo-autonome")
            donnees = json.loads(r)
            self.assertEqual(donnees["py_compile"], "OK")
            nom = donnees["proposition"]
            # Écrite sous DOSSIER (le thème audit, self._scratch) — PAS sous
            # faux_labo, même si le fichier LU venait de là.
            self.assertTrue((self._scratch / "propositions_correctifs" / nom).is_file())
            self.assertFalse((faux_labo / "propositions_correctifs").exists())
            meta = json.loads(
                (self._scratch / "propositions_correctifs"
                 / nom.replace(".py", ".json")).read_text())
            self.assertEqual(meta["theme_cible"], "labo-autonome")
            self.assertEqual(meta["chemin_live"], str(faux_labo / "model_canonique.py"))
            # Le fichier LU (dans le faux thème cible) reste lui aussi inchangé.
            self.assertIn("Minuscules",
                          (faux_labo / "model_canonique.py").read_text(encoding="utf-8"))
        finally:
            forum.RACINE_THEMES_AUDIT = racine_originale
            shutil.rmtree(faux_themes, ignore_errors=True)

    def test_note_de_rappel_anti_survente_presente(self):
        r = self._appeler(ancienne_chaine=self.ANCRE_REELLE,
                          nouvelle_chaine=self.ANCRE_REELLE.replace("Minuscules", "MINUSCULES"))
        donnees = json.loads(r)
        self.assertIn("JAMAIS APPLIQUÉE AUTOMATIQUEMENT", donnees["note"])


class TestRejouerFonctionProposition(unittest.TestCase):
    """`rejouer_fonction(proposition=...)` importe une proposition écrite
    par proposer_correctif au lieu du fichier réel — pour vérifier qu'un
    correctif résout le symptôme, pas seulement qu'il compile."""

    def setUp(self):
        self._dossier_original = forum.DOSSIER
        self._scratch = Path(tempfile.mkdtemp())
        shutil.copy(
            Path(__file__).resolve().parent.parent / "model_canonique.py",
            self._scratch / "model_canonique.py")
        forum.DOSSIER = self._scratch
        # Prépare une vraie proposition pour les tests qui en ont besoin.
        # Ancre vérifiée unique dans model_canonique.py avant écriture de ce
        # test (count==1) — c'est le `return` réel de normaliser().
        r = forum.executer_outil("verifier_diagnostic", {
            "description": "t", "action": "proposer_correctif",
            "fichier": "model_canonique.py",
            "ancienne_chaine": r'return re.sub(r"\s+", " ", texte).strip()',
            "nouvelle_chaine": r'return "PATCHED:" + re.sub(r"\s+", " ", texte).strip()',
        }, etat_audit(), AGENT, 1)
        self.nom_proposition = json.loads(r)["proposition"]

    def tearDown(self):
        forum.DOSSIER = self._dossier_original
        shutil.rmtree(self._scratch, ignore_errors=True)

    def test_importe_la_version_patchee_pas_la_reelle(self):
        r = forum.executer_outil("verifier_diagnostic", {
            "description": "t", "action": "rejouer_fonction",
            "proposition": self.nom_proposition,
            "fonction": "normaliser", "args": ["Café"],
        }, etat_audit(), AGENT, 1)
        donnees = json.loads(r)
        resultat = json.loads(donnees["resultat"])
        self.assertTrue(resultat.startswith("PATCHED:"), resultat)

    def test_fichier_et_proposition_incompatibles(self):
        r = forum.executer_outil("verifier_diagnostic", {
            "description": "t", "action": "rejouer_fonction",
            "proposition": self.nom_proposition, "fichier": "model_canonique.py",
            "fonction": "normaliser", "args": ["x"],
        }, etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))
        self.assertIn("incompatibles", r)

    def test_proposition_inexistante_refusee(self):
        r = forum.executer_outil("verifier_diagnostic", {
            "description": "t", "action": "rejouer_fonction",
            "proposition": "nexistepas.py", "fonction": "normaliser", "args": ["x"],
        }, etat_audit(), AGENT, 1)
        self.assertTrue(r.startswith("ERREUR"))

    def test_traversee_refusee(self):
        for traversee in ("../../../etc/passwd", "/etc/passwd", "sous/dossier.py"):
            r = forum.executer_outil("verifier_diagnostic", {
                "description": "t", "action": "rejouer_fonction",
                "proposition": traversee, "fonction": "normaliser", "args": ["x"],
            }, etat_audit(), AGENT, 1)
            self.assertTrue(r.startswith("ERREUR"), f"{traversee!r} aurait dû être refusé")


class TestAucunOutilEcriture(unittest.TestCase):
    """Garde-fou de conception : aucun des 4 outils ne doit pouvoir écrire
    sur le harnais — vérifié en relisant le fichier avant/après chaque
    appel plutôt que de faire confiance à la seule lecture du code."""

    def test_lire_code_harnais_ne_modifie_rien(self):
        dossier_original = forum.DOSSIER
        forum.DOSSIER = Path(__file__).resolve().parent.parent
        try:
            chemin = forum.DOSSIER / "model_canonique.py"
            avant = chemin.read_text(encoding="utf-8")
            forum.executer_outil(
                "lire_code_harnais", {"fichier": "model_canonique.py"},
                etat_audit(), AGENT, 1)
            self.assertEqual(chemin.read_text(encoding="utf-8"), avant)
        finally:
            forum.DOSSIER = dossier_original


if __name__ == "__main__":
    unittest.main()
