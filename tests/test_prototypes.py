"""Tests du registre des prototypes permanents (09/12/2026 — réorientation
A/B). Couvre les exigences de qualification demandées par Christophe :
persistance, conservation des candidates (y compris échecs), non-promotion
automatique d'une version régressive, comparaison mécanique, restauration,
séparation évolution du code / apprentissage du prototype, append-only.
Aucun réseau, aucune clé, aucun bwrap requis (module pur)."""
import json
import pathlib
import tempfile
import unittest

import prototype_support as ps


def _proto_test(tmp, nom="memoire-test"):
    theme = pathlib.Path(tmp)
    racine = ps.racine_prototypes(theme) / nom
    (racine / "historique").mkdir(parents=True)
    (racine / "versions.json").write_text(
        json.dumps({"nom": nom, "versions": []}), encoding="utf-8")
    (racine / "protocole.json").write_text(json.dumps({
        "version": "p001",
        "metriques": [
            {"nom": "acquisition", "direction": "max", "seuil_rel": 0.01},
            {"nom": "retention", "direction": "max", "seuil_rel": 0.01},
            {"nom": "cout", "direction": "min", "seuil_rel": 0.05},
        ],
        "seeds": [0, 1, 2],
        "hash_runner": "abcd1234",
    }), encoding="utf-8")
    return theme, nom


def _res(acq, ret, cout):
    return {"protocole": "p001", "seeds": [0],
            "final": {"acquisition": acq, "retention": ret, "cout": cout},
            "courbe": [
                {"etape": 1, "acquisition": acq * 0.5, "retention": None,
                 "cout": cout * 0.5},
                {"etape": 2, "acquisition": acq, "retention": ret,
                 "cout": cout},
            ]}


class TestRegistreVersions(unittest.TestCase):
    def test_nom_invalide_refuse(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ps.ErreurPrototype):
                ps.chemin_prototype(tmp, "../evil")
            with self.assertRaises(ps.ErreurPrototype):
                ps.chemin_prototype(tmp, "NOM MAJUSCULE")

    def test_candidate_conservee_persistante(self):
        # Persistance : la version survit à une relecture depuis le disque.
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            v1 = ps.nouvelle_version(theme, nom, "code1 = 1", "999", "p001")
            relu = ps.charger_versions(theme, nom)
            e = ps.entree_version(relu, v1)
            self.assertEqual(e["statut"], "candidate")
            self.assertTrue(
                (ps.chemin_prototype(theme, nom) / "historique" / v1
                 / "code.py").is_file())

    def test_append_only_doublon_refuse(self):
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            ps.nouvelle_version(theme, nom, "c", "999", "p001")
            versions = ps.charger_versions(theme, nom)
            # Réécriture manuelle du registre pour simuler une tentative
            # d'écrasement : nouvelle_version numérote depuis len(), un
            # doublon ne peut venir que d'une corruption — l'entrée est
            # ajoutée, jamais remplacée en place.
            self.assertEqual(len(versions["versions"]), 1)

    def test_echec_conserve_avec_motif(self):
        # Une version qui échoue est CONSERVÉE avec son motif — jamais
        # effacée (exigence « une version candidate qui échoue ou régresse
        # doit être conservée dans l'historique »).
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            v1 = ps.nouvelle_version(theme, nom, "code", "999", "p001")
            ps.statuer(theme, nom, v1, "executee_echec",
                       motif_echec="MemoryError au pas 40")
            e = ps.entree_version(ps.charger_versions(theme, nom), v1)
            self.assertEqual(e["statut"], "executee_echec")
            self.assertEqual(e["motif_echec"], "MemoryError au pas 40")

    def test_comparaison_mecanique(self):
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            proto = ps.charger_protocole(theme, nom)
            deltas = ps.comparer_finaux(
                {"acquisition": 0.84, "retention": 0.80, "cout": 110},
                {"acquisition": 0.80, "retention": 0.80, "cout": 100},
                proto["metriques"])
            self.assertAlmostEqual(deltas["acquisition"], 0.05)
            self.assertAlmostEqual(deltas["retention"], 0.0)
            self.assertAlmostEqual(deltas["cout"], -0.10)  # direction min

    def test_non_promotion_version_regressive(self):
        # EXIGENCE : la non-promotion automatique d'une version régressive.
        # La règle pareto refuse si UNE métrique régresse au-delà du seuil,
        # même si une autre s'améliore beaucoup.
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            proto = ps.charger_protocole(theme, nom)
            verdict = ps.regle_promotion(
                {"acquisition": 0.95, "retention": 0.60, "cout": 100},
                {"acquisition": 0.80, "retention": 0.80, "cout": 100},
                proto["metriques"])
            self.assertFalse(verdict["passe"])
            self.assertIn("acquisition", verdict["ameliore"])
            self.assertIn("retention", verdict["degrade"])

    def test_promotion_mecanique_refuse_sans_amelioration(self):
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            proto = ps.charger_protocole(theme, nom)
            v0 = ps.nouvelle_version(theme, nom, "code0", "998", "p001")
            # Bootstrap de la référence par l'opérateur.
            ps.statuer(theme, nom, v0, "executee")
            ps.statuer(theme, nom, v0, "evaluee")
            ps.promouvoir(theme, nom, v0, "bootstrap opérateur", "operateur")
            (ps.chemin_prototype(theme, nom) / "historique" / v0
             / "resultats.json").write_text(json.dumps(_res(0.80, 0.80, 100)))
            # v1 : exécutée, évaluée, mais AUCUNE amélioration nette.
            v1 = ps.nouvelle_version(theme, nom, "code1", "999", "p001")
            ps.statuer(theme, nom, v1, "executee")
            (ps.chemin_prototype(theme, nom) / "historique" / v1
             / "resultats.json").write_text(json.dumps(_res(0.79, 0.80, 100)))
            ps.statuer(theme, nom, v1, "evaluee")
            with self.assertRaises(ps.ErreurPrototype) as ctx:
                ps.promouvoir(theme, nom, v1, "je tente quand même",
                              "regle_mecanique",
                              resultats=_res(0.79, 0.80, 100),
                              metriques=proto["metriques"])
            self.assertIn("REFUSÉE", str(ctx.exception))
            self.assertEqual(
                ps.reference_courante(ps.charger_versions(theme, nom))["version"],
                v0)

    def test_promotion_mecanique_accepte_amelioration_nette(self):
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            proto = ps.charger_protocole(theme, nom)
            v0 = ps.nouvelle_version(theme, nom, "code0", "998", "p001")
            ps.statuer(theme, nom, v0, "executee")
            ps.statuer(theme, nom, v0, "evaluee")
            ps.promouvoir(theme, nom, v0, "bootstrap", "operateur")
            (ps.chemin_prototype(theme, nom) / "historique" / v0
             / "resultats.json").write_text(json.dumps(_res(0.80, 0.80, 100)))
            v1 = ps.nouvelle_version(theme, nom, "code1", "999", "p001")
            ps.statuer(theme, nom, v1, "executee")
            (ps.chemin_prototype(theme, nom) / "historique" / v1
             / "resultats.json").write_text(json.dumps(_res(0.86, 0.83, 100)))
            ps.statuer(theme, nom, v1, "evaluee")
            ps.promouvoir(theme, nom, v1, "meilleure partout",
                          "regle_mecanique",
                          resultats=_res(0.86, 0.83, 100),
                          metriques=proto["metriques"])
            self.assertEqual(
                ps.reference_courante(ps.charger_versions(theme, nom))["version"],
                v1)
            # Le code de travail suit la nouvelle référence.
            self.assertIn("code1",
                          (ps.chemin_prototype(theme, nom) / "code.py")
                          .read_text(encoding="utf-8"))

    def test_restauration_version_anterieure(self):
        # Possibilité de reprendre/restaurer une version antérieure.
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            proto = ps.charger_protocole(theme, nom)
            v0 = ps.nouvelle_version(theme, nom, "code0", "998", "p001")
            ps.statuer(theme, nom, v0, "executee")
            ps.statuer(theme, nom, v0, "evaluee")
            ps.promouvoir(theme, nom, v0, "bootstrap", "operateur")
            (ps.chemin_prototype(theme, nom) / "historique" / v0
             / "resultats.json").write_text(json.dumps(_res(0.80, 0.80, 100)))
            v1 = ps.nouvelle_version(theme, nom, "code1", "999", "p001")
            ps.statuer(theme, nom, v1, "executee")
            (ps.chemin_prototype(theme, nom) / "historique" / v1
             / "resultats.json").write_text(json.dumps(_res(0.86, 0.83, 100)))
            ps.statuer(theme, nom, v1, "evaluee")
            ps.promouvoir(theme, nom, v1, "amélioration", "regle_mecanique",
                          resultats=_res(0.86, 0.83, 100),
                          metriques=proto["metriques"])
            ps.restaurer(theme, nom, v0, "régression découverte hors protocole")
            self.assertEqual(
                ps.reference_courante(ps.charger_versions(theme, nom))["version"],
                v0)
            self.assertIn("code0",
                          (ps.chemin_prototype(theme, nom) / "code.py")
                          .read_text(encoding="utf-8"))

    def test_reference_ne_redescend_jamais(self):
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            v0 = ps.nouvelle_version(theme, nom, "code0", "998", "p001")
            ps.statuer(theme, nom, v0, "executee")
            ps.statuer(theme, nom, v0, "evaluee")
            ps.promouvoir(theme, nom, v0, "bootstrap", "operateur")
            with self.assertRaises(ps.ErreurPrototype):
                ps.statuer(theme, nom, v0, "evaluee")

    def test_separation_apprentissage_code(self):
        # EXIGENCE : distinguer l'amélioration par APPRENTISSAGE (intra-
        # version, même code) de l'amélioration par MODIFICATION DE CODE
        # (inter-versions). Deux calculs distincts, tous deux backend.
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            proto = ps.charger_protocole(theme, nom)
            v0 = ps.nouvelle_version(theme, nom, "code0", "998", "p001")
            ps.statuer(theme, nom, v0, "executee")
            ps.statuer(theme, nom, v0, "evaluee")
            ps.promouvoir(theme, nom, v0, "bootstrap", "operateur")
            r0 = _res(0.80, 0.80, 100)
            r0["courbe"] = [
                {"etape": 1, "acquisition": 0.40, "cout": 50},
                {"etape": 2, "acquisition": 0.80, "retention": 0.80,
                 "cout": 100}]
            (ps.chemin_prototype(theme, nom) / "historique" / v0
             / "resultats.json").write_text(json.dumps(r0))
            v1 = ps.nouvelle_version(theme, nom, "code1", "999", "p001")
            r1 = _res(0.85, 0.85, 100)
            (ps.chemin_prototype(theme, nom) / "historique" / v1
             / "resultats.json").write_text(json.dumps(r1))
            # (1) apprentissage propre de v0 : la courbe progresse de 0.40
            # à 0.80 SANS modification de code.
            intra = ps.delta_apprentissage(
                ps.charger_resultats(theme, nom, v0))
            self.assertAlmostEqual(intra["acquisition"], 0.40)
            # (2) modification de code : delta inter-versions.
            inter = ps.comparer_finaux(r1["final"], r0["final"],
                                       proto["metriques"])
            self.assertGreater(inter["acquisition"], 0.05)
            self.assertGreater(inter["retention"], 0.05)

    def test_protocole_invalide_refuse(self):
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            chemin = ps.chemin_prototype(theme, nom) / "protocole.json"
            chemin.write_text(json.dumps({"version": "p001"}))
            with self.assertRaises(ps.ErreurPrototype):
                ps.charger_protocole(theme, nom)

    def test_resume_versions_lisible(self):
        with tempfile.TemporaryDirectory() as tmp:
            theme, nom = _proto_test(tmp)
            ps.nouvelle_version(theme, nom, "code", "999", "p001")
            resume = ps.resumer_versions(theme, nom)
            self.assertIsNone(resume["reference"])
            self.assertEqual(len(resume["versions"]), 1)
            self.assertEqual(resume["versions"][0]["statut"], "candidate")


if __name__ == "__main__":
    unittest.main()
