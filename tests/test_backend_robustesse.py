"""Filet anti-crash du backend (23/11/2026, crash 024bis) : une exception
du backend (FileExistsError sur dossier horodaté à la seconde) tuait la
session entière. Elle doit devenir un échec d'exécution propre."""
import unittest
from pathlib import Path
from types import SimpleNamespace

import forum


class BackendLeve(SimpleNamespace):
    def executer(self, spec):
        raise FileExistsError("dossier existe deja (collision horodatage)")


class BackendOK(SimpleNamespace):
    def executer(self, spec):
        return SimpleNamespace(succes=True, sha256_manifeste="sha-test",
                               stdout="ok", stderr="", raisons_echec=[])


def fabriquer(dossier, params):
    return SimpleNamespace(dossier_sortie=dossier, parametres=params)


class TestFiletBackend(unittest.TestCase):
    def test_exception_backend_devient_echec_pas_crash(self):
        execs = forum._executer_plan_experiences(
            BackendLeve(), fabriquer, [{}], Path("/tmp/nimporte"))
        self.assertEqual(len(execs), 1)
        e = execs[0]
        self.assertFalse(e["succes"])
        self.assertIn("EXCEPTION DU BACKEND", e["stderr"])
        self.assertIn("FileExistsError", e["stderr"])
        self.assertTrue(e["principal"])

    def test_backend_sain_inchange(self):
        execs = forum._executer_plan_experiences(
            BackendOK(), fabriquer, [{"a": 1}, {"a": 2}], Path("/tmp/nimporte"))
        self.assertEqual(len(execs), 2)
        self.assertTrue(execs[0]["succes"])
        self.assertEqual(execs[0]["sha256_manifeste"], "sha-test")
        self.assertTrue(execs[0]["principal"])
        self.assertFalse(execs[1]["principal"])

    def test_plan_principal_echoue_mais_temoins_continuent(self):
        class Mixte:
            def __init__(self):
                self.n = 0

            def executer(self, spec):
                self.n += 1
                if self.n == 1:
                    raise OSError("premier run en echec")
                return SimpleNamespace(succes=True, sha256_manifeste="ok",
                                       stdout="", stderr="", raisons_echec=[])

        execs = forum._executer_plan_experiences(
            Mixte(), fabriquer, [{}, {"temoin": "x"}], Path("/tmp/nimporte"))
        self.assertEqual(len(execs), 2)
        self.assertFalse(execs[0]["succes"])
        self.assertTrue(execs[1]["succes"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
