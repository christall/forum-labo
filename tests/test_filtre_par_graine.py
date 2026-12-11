"""Régression du défaut 016-SC : la troncature à 60 lignes de par_graine
reléguait les témoins « vraie »/« sans_memoire » (derniers dans l'ordre
alphabétique) hors du tronçon. Le correctif : filtres temoins/valeurs_a
appliqués AVANT la limite, mention « N/M » si tronqué. Exécuté contre les
copies de l'espace isolé uniquement."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import forum  # noqa: E402


class TestFiltreParGraine(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(dir=None)
        self._ancien = forum.DOSSIER
        forum.DOSSIER = Path(self._tmp.name)
        dev = forum.DOSSIER / "experiences_labo" / "dev-67" / "sortie"
        dev.mkdir(parents=True)
        # 120 enregistrements : 5 témoins × 2 valeurs de a × 12 graines —
        # le tri alphabétique place vraie EN DERNIER, au-delà de la 60e ligne.
        temoins = ["non_selective", "nouveaux", "permutee",
                   "sans_memoire", "vraie"]
        conds = []
        for a in (0.0, 0.5):
            for t in temoins:
                for s in range(12):
                    conds.append({"a": a, "seed": s, "temoin": t,
                                  "new_mse": 0.04 if t != "sans_memoire" else 0.002,
                                  "old_mse": 0.0024})
        (dev / "metrics.json").write_text(json.dumps({"conditions": conds}))
        self.etat = {"config": {"forum": {"outils_experimentaux": True,
                                          "lire_resultats": True}}}

    def tearDown(self):
        forum.DOSSIER = self._ancien
        self._tmp.cleanup()

    def test_sans_filtre_vraie_est_hors_du_troncon(self):
        """REPRODUCTION du défaut : sans filtre, les lignes « vraie » ne sont
        pas dans la sortie tronquée (et la mention N/M l'indique)."""
        rep = forum.outil_lire_resultats(
            {"dossier": "experiences_labo/dev-67", "par_graine": True},
            self.etat, {"nom": "T"}, 1)
        self.assertIn("60 lignes affichées sur 120 au total", rep)
        # vraie est en dernière position alphabétique : aucune ligne vraie
        lignes = [l for l in rep.splitlines() if l.startswith("vraie")]
        self.assertEqual(lignes, [])

    def test_filtre_temoins_restaure_les_paires(self):
        """La requête ciblée (temoins=[vraie, sans_memoire]) restitue TOUTES
        les paires attendues : 2 témoins × 2 a × 12 graines = 48 lignes."""
        rep = forum.outil_lire_resultats(
            {"dossier": "experiences_labo/dev-67", "par_graine": True,
             "temoins": ["vraie", "sans_memoire"],
             "valeurs_a": [0.0, 0.5]},
            self.etat, {"nom": "T"}, 1)
        lignes = [l for l in rep.splitlines() if l.startswith(("vraie", "sans_memoire"))]
        self.assertEqual(len(lignes), 48)
        vraies = [l for l in lignes if l.startswith("vraie")]
        self.assertEqual(len(vraies), 24)
        self.assertNotIn("tronqué", rep)

    def test_filtre_a_seul(self):
        rep = forum.outil_lire_resultats(
            {"dossier": "experiences_labo/dev-67", "par_graine": True,
             "valeurs_a": [0.0]},
            self.etat, {"nom": "T"}, 1)
        lignes = [l for l in rep.splitlines() if l.startswith(("vraie", "sans_memoire", "permutee", "nouveaux", "non_selective"))]
        self.assertEqual(len(lignes), 60)  # 5 témoins × 12 graines, limite non atteinte


if __name__ == "__main__":
    unittest.main(verbosity=2)
