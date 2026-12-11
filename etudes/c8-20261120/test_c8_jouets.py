"""Tests jouets de c8_evaluation.py — cas m=0 et cas z=y à λ=0.5.
N'exécutent AUCUNE graine réelle : ils vérifient l'arithmétique des trois
évaluations et des deux contrastes sur des entrées construites."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np

import c8_evaluation as c8


class TestEvaluationJouets(unittest.TestCase):
    def test_lecture_memoire_nulle_sur_cues_orthogonaux(self):
        """Cas m=0 : à a=0, les cues nouveaux sont orthogonaux aux clés
        anciennes ; avec σ=0.1 le noyau donne m ≈ 0 (test direct)."""
        cles = np.array([[1.0, 0, 0, 0], [0, 1.0, 0, 0]])
        valeurs = np.array([[0.5, 0.0], [0.0, 0.5]])
        m = c8.lire_memoire(cles, valeurs, np.array([0.0, 0, 1.0, 0]), 0.1)
        self.assertLess(float(np.abs(m).max()), 1e-10)

    def test_cas_m_nul_C_lecture_zero(self):
        """m=0 : L_fus = L_att exactement (la fusion vaut la sortie
        atténuée), donc C_lecture = 0 ; C_attenuation peut être non nul."""
        cles = np.array([[1.0, 0, 0, 0], [0, 1.0, 0, 0]])
        valeurs = np.array([[0.5, 0.0], [0.0, 0.5]])
        X = np.array([[0.0, 0, 1.0, 0], [0.0, 0, 0, 1.0]])
        y = np.array([[0.0, 0.5], [0.5, 0.0]])
        W = np.array([[0.25, 0, 0.25, 0], [0, 0.25, 0, 0.25]])  # arbitraire
        lam = 0.5
        z = c8.forward(W, X)
        m_vect = np.array([c8.lire_memoire(cles, valeurs, x, 0.1) for x in X])
        L_z = c8.mse(z, y)
        L_att = c8.mse((1 - lam) * z, y)
        L_fus = c8.mse((1 - lam) * z + lam * m_vect, y)
        self.assertAlmostEqual(L_fus - L_att, 0.0, places=12)
        # l'atténuation n'est PAS (1-λ)²·L_z : la cible reste inchangée
        self.assertNotAlmostEqual(L_att, (1 - lam) ** 2 * L_z, places=6)

    def test_cas_z_egal_y(self):
        """z=y : L_z = 0 ; L_att = λ²·MSE(y,0) = λ²·moyenne(‖y‖²) ; avec
        m=0, C_lecture = 0 et C_attenuation = L_att > 0 — le facteur de
        fusion seul crée une perte d'acquisition même sans lecture."""
        X = np.array([[0.0, 0, 1.0, 0], [0.0, 0, 0, 1.0]])
        y = np.array([[0.0, 0.5], [0.5, 0.0]])
        # W tel que W@x = y pour ces deux exemples (y_i = X_i @ W.T) :
        # x=[0,0,1,0] -> y=[W[0,2],W[1,2]]=[0,0.5] ; x=[0,0,0,1] ->
        # y=[W[0,3],W[1,3]]=[0.5,0].
        W = np.array([[0.0, 0, 0.0, 0.5], [0.0, 0, 0.5, 0.0]])
        lam = 0.5
        z = c8.forward(W, X)
        np.testing.assert_allclose(z, y, atol=1e-12)
        L_z = c8.mse(z, y)
        L_att = c8.mse((1 - lam) * z, y)
        self.assertAlmostEqual(L_z, 0.0, places=12)
        # L_att = MSE(λy, y) = λ²·(1/d)·moyenne_exemples(‖y‖²)
        attendu = lam ** 2 * float(np.mean(np.sum(y * y, axis=1))) / y.shape[1]
        self.assertAlmostEqual(L_att, attendu, places=12)
        C_attenuation = L_att - L_z
        self.assertGreater(C_attenuation, 0.0)

    def test_regle_decision_bornees(self):
        """Règle de décision fixée avant calcul : IC entier au-delà de la
        marge, IC entier dans la marge, et indéterminé sinon."""
        faux = [{"exclue": False, "C_lecture": v, "C_attenuation": 0.0}
                for v in ([0.03] * 9 + [0.05] * 3)]  # médiane 0.03, IC > 0.01
        r = c8.analyser(faux)
        self.assertEqual(r["C_lecture"]["decision"], "au-delà de la marge (+)")
        faux2 = [{"exclue": False, "C_lecture": v, "C_attenuation": 0.0}
                 for v in [0.001] * 12]
        r2 = c8.analyser(faux2)
        self.assertEqual(r2["C_lecture"]["decision"], "dans la marge")
        # mélange autour de la marge → indéterminé
        faux3 = [{"exclue": False, "C_lecture": v, "C_attenuation": 0.0}
                 for v in [0.0, 0.005, 0.015] * 4]
        r3 = c8.analyser(faux3)
        self.assertEqual(r3["C_lecture"]["decision"], "indéterminé")

    def test_exclusions_consignees_et_seuil_8(self):
        """Moins de 8 graines exploitables → indéterminé, exclusions
        consignées avec cause."""
        resultats = [{"graine": g, "exclue": False,
                      "C_lecture": 0.0, "C_attenuation": 0.0}
                     for g in range(6)]
        resultats.append({"graine": 99, "exclue": True,
                          "cause_exclusion": "overflow dans la phase 2",
                          "C_lecture": 0.0, "C_attenuation": 0.0})
        r = c8.analyser(resultats)
        self.assertEqual(r["decision"], "indéterminé")
        self.assertEqual(r["exclusions"][0]["cause"], "overflow dans la phase 2")


if __name__ == "__main__":
    unittest.main(verbosity=2)
