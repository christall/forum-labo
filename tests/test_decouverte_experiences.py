"""Mission 015 §2.2 — REPRODUCTION du défaut de la session 014i, puis
non-régression de son correctif.

Défaut constaté le 20/11/2026 : les agents ont débattu huit tours sur la
SEULE expérience 68 (grille a ∈ {0, 1}, la moins informative des quatre)
alors que 66, 67 et 69 étaient EXPERIMENT_VALID dans le registre, 69
portant exactement le protocole qu'ils réclamaient (a sur 5 points).

Cause établie par l'audit (`AUDIT-MISSION-014-FINAL.md`) : AUCUN outil
exposé aux agents ne permet de DÉCOUVRIR les expériences du registre.
`decrire_experience` ne liste que les scripts de `banc/` ; `lire_resultats`
exige un `experience_id` ou un `dossier` que l'agent doit déjà connaître.
Le seul pointeur disponible en 014i était la mémoire longue, régénérée par
un LLM en fin de session 014h, qui ne citait que l'expérience 68.

Les deux premiers tests REPRODUISENT le défaut (ils restent verts : ce
comportement des anciens outils est conforme à leur contrat). Le troisième
échoue avant le correctif et passe après : c'est le test du correctif."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import forum  # noqa: E402
import registre as reg  # noqa: E402


def registre_quatre_experiences(dossier):
    """Reproduit l'état réel du registre labo-autonome au 20/11/2026 :
    quatre expériences EXPERIMENT_VALID sur l'hypothèse 65, de protocoles
    inégaux (68 la plus pauvre, 69 la plus complète), plus une
    EXPERIMENT_INVALID antérieure."""
    con = reg.connecter(dossier / "registre.sqlite")
    hid = reg.enregistrer_hypothese(
        con, cycle=14, enonce="mémoire clé-valeur gelée et oubli catastrophique",
        origine_decision="operateur_claude")
    ids = {}
    # (libellé, grille de a réellement bouclée, graines, validite)
    protocoles = [
        ("66", [0.0, 0.25, 0.5, 0.75, 1.0], 5, "EXPERIMENT_VALID"),
        ("67", [0.0, 0.5, 1.0], 12, "EXPERIMENT_VALID"),
        ("68", [0.0, 1.0], 12, "EXPERIMENT_VALID"),
        ("69", [0.0, 0.25, 0.5, 0.75, 1.0], 5, "EXPERIMENT_VALID"),
        ("65-invalide", [0.0, 1.0], 3, "EXPERIMENT_INVALID"),
    ]
    for libelle, grille, graines, validite in protocoles:
        d = dossier / "experiences_labo" / f"dev-{libelle}" / "sortie"
        d.mkdir(parents=True)
        conditions = [
            {"a": a, "seed": s, "temoin": t, "old_mse": 0.01 + a / 10,
             "new_mse": 0.04, "old_mse_phase1": 0.002}
            for a in grille for s in range(graines)
            for t in ("vraie", "sans_memoire", "permutee", "non_selective", "nouveaux")
        ]
        (d / "metrics.json").write_text(json.dumps({"conditions": conditions}))
        (d / "_candidat.py").write_text(f"# code de l'expérience {libelle}\n")
        verification = None
        if validite == "EXPERIMENT_INVALID":
            verification = {"statut": validite, "controles": [
                {"nom": "apprentissage_reel", "resultat": "BLOQUE",
                 "detail": "poids jamais modifiés après initialisation"}]}
        eid = reg.enregistrer_experience(
            con, hid, campagne="labo_dev_agent",
            script=str(d.parent / "memory_protection_experiment.py"),
            dossier_resultat=str(d), succes=True, validite=validite,
            verification=verification,
            contrat={"variables_manipulees": [{"nom": "a", "valeurs": [0.0, 1.0]}],
                     "temoins": [{"nom": f"Témoin {t}", "parametre": "temoin",
                                  "valeur": t}
                                 for t in ("vraie", "sans_memoire", "permutee",
                                           "non_selective", "nouveaux")],
                     "metriques": [{"nom": "old_mse_phase1", "moment": "apres_phase1"},
                                   {"nom": "old_mse", "moment": "apres_phase2"},
                                   {"nom": "new_mse", "moment": "apres_phase2"}]})
        ids[libelle] = eid
    return con, hid, ids


class TestDefautDecouverte(unittest.TestCase):
    """§2.2 — le défaut tel qu'il s'est produit, reproduit mécaniquement."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dossier = Path(self._tmp.name)
        self._ancien = forum.DOSSIER
        forum.DOSSIER = self.dossier
        self.con, self.hid, self.ids = registre_quatre_experiences(self.dossier)
        self.etat = {
            "config": {"forum": {"outils_experimentaux": True,
                                 "lire_resultats": True,
                                 "inventaire_experiences": True}},
            "registre_con": self.con,
            "cycle_actuel": 14,
            "evenements_fichier": self.dossier / "ev.jsonl",
        }
        self.agent = {"nom": "Documentaliste"}

    def tearDown(self):
        forum.DOSSIER = self._ancien
        self.con.close()
        self._tmp.cleanup()

    def test_decrire_experience_ne_liste_aucune_experience_du_registre(self):
        """REPRODUCTION 1/2 : l'outil de « liste » des agents ne parle que des
        scripts de banc/ — aucun identifiant d'expérience n'y apparaît."""
        rep = forum.outil_decrire_experience({}, self.etat, self.agent, 1)
        self.assertIn("scripts_disponibles_pour_demander_experience", rep)
        for libelle, eid in self.ids.items():
            self.assertNotIn(f"experience_id\": {eid}", rep)
        self.assertNotIn("EXPERIMENT_VALID", rep)

    def test_lire_resultats_sans_identifiant_n_enumere_rien(self):
        """REPRODUCTION 2/2 : sans identifiant connu d'avance, l'agent se
        heurte à une erreur qui n'énumère AUCUNE expérience disponible —
        il ne peut pas découvrir 66, 67 ou 69."""
        rep = forum.outil_lire_resultats({}, self.etat, self.agent, 1)
        self.assertIn("ERREUR", rep)
        # Le refus ne donne AUCUNE piste de découverte : ni statut, ni liste
        # d'identifiants disponibles, ni protocole — seulement la syntaxe
        # attendue. C'est là que l'agent de 014i s'est arrêté.
        self.assertNotIn("EXPERIMENT_VALID", rep)
        self.assertNotIn("hypothese", rep.lower())
        self.assertNotIn("inventaire", rep.lower())

    def test_inventaire_liste_les_experiences_valides_et_leur_protocole(self):
        """CORRECTIF (§3.1) : un outil d'inventaire issu du registre et des
        artefacts réels rend les quatre expériences découvrables, avec de quoi
        choisir la plus informative (grille, graines, témoins)."""
        rep = forum.outil_inventaire_experiences({}, self.etat, self.agent, 1)
        for libelle in ("66", "67", "68", "69"):
            self.assertIn(str(self.ids[libelle]), rep,
                          f"expérience {libelle} absente de l'inventaire")
        self.assertIn("EXPERIMENT_VALID", rep)
        # la grille réelle doit être lisible pour départager les protocoles
        self.assertIn("0.25", rep, "la grille réelle de 66/69 doit apparaître")
        # l'invalide reste visible AVEC son motif, sans devenir une preuve
        self.assertIn("EXPERIMENT_INVALID", rep)
        self.assertIn("apprentissage_reel", rep)

    def test_inventaire_refuse_hors_theme_experimental(self):
        """Non-régression de périmètre : l'outil n'existe pas pour les thèmes
        sans outils expérimentaux (Relaiflow, essai, mesia)."""
        etat = dict(self.etat)
        etat["config"] = {"forum": {}}
        rep = forum.outil_inventaire_experiences({}, etat, self.agent, 1)
        self.assertIn("ERREUR", rep)


if __name__ == "__main__":
    unittest.main(verbosity=2)
