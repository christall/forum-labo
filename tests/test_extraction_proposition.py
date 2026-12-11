"""Tests de `extraire_proposition` (serie/enchainer_serie.py) — correctif D1
du 28/11/2026, défaut trouvé et rejoué par le thème « audit » (mission 001).

Défaut d'origine : la coupe se faisait au premier titre markdown rencontré
(`\\n### ` ou `\\n## `), donc une proposition dont le CORPS s'ouvrait sur un
sous-titre « ### » s'extrayait en chaîne VIDE — et l'échec était silencieux
(chaîne vide = falsy : l'enchaîneur conclut « aucune proposition » et met la
chaîne en pause, comme si le labo n'avait rien proposé).

Correctif : sentinelles explicites `<!-- DEBUT PROPOSITION -->` /
`<!-- FIN PROPOSITION -->` (mêmes que celles de la pièce), insensibles au
markdown interne, qui guident AUSSI le choix de l'occurrence. L'ancienne
heuristique reste en repli pour les rapports historiques, mais annoncée."""
import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "serie"))

import enchainer_serie as es

ENTETE = ("## Proposition de mission suivante (999)\n\n"
          "## MODÈLE CANONIQUE DE LA MISSION\n\n")
CORPS_SOUS_TITRES = ("### Question exacte\nUne question.\n\n"
                     "### Invariants\n- I1. x\n\n"
                     "**Contraintes** : quota de développement 0.\n")
CORPS_GRAS = ("**Question exacte** : Une question.\n\n"
              "**Invariants**\n- I1. x\n\n"
              "**Contraintes** : quota de développement 0.\n")


def extraire(texte, identifiant="999"):
    """Appelle la fonction en capturant la sortie (le repli s'annonce)."""
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        resultat = es.extraire_proposition(texte, identifiant)
    return resultat, tampon.getvalue()


class TestMarqueursExplicites(unittest.TestCase):
    def test_corps_en_sous_titres_est_extrait_en_entier(self):
        """LE cas D1 : avant le correctif, ce texte renvoyait ''."""
        texte = (ENTETE + es.MARQUEUR_DEBUT_PROPOSITION + "\n"
                 + CORPS_SOUS_TITRES + es.MARQUEUR_FIN_PROPOSITION
                 + "\n\n## Autre section du rapport\nbla")
        resultat, _ = extraire(texte)
        self.assertIn("### Question exacte", resultat)
        self.assertIn("quota de développement 0.", resultat)
        self.assertNotIn("Autre section", resultat)

    def test_marqueur_fin_seul_suffit(self):
        """Tolérance : le DEBUT est facultatif, le FIN (seul sur sa ligne)
        porte la coupe — contrat durci le 30/11/2026 (correctif 16) : un
        marqueur cité EN LIGNE dans la consigne ne compte pas."""
        texte = (ENTETE + CORPS_SOUS_TITRES + "\n"
                 + es.MARQUEUR_FIN_PROPOSITION + "\n\n## Autre\nbla")
        resultat, _ = extraire(texte)
        self.assertIn("### Question exacte", resultat)
        self.assertNotIn("Autre", resultat)

    def test_marqueurs_cites_en_ligne_dans_la_consigne_ne_comptent_pas(self):
        """Cas RÉEL 077 : la consigne citée contient les deux marqueurs en
        ligne (« encadré par `<!-- DEBUT PROPOSITION -->` et `<!-- FIN
        PROPOSITION -->` »). Le bug original rendait « ` et ` » (6 car.) ;
        la garantie qui compte est que la chaîne ne lance JAMAIS la
        consigne comme mission : validation mécanique en échec."""
        consigne = ("I3. Son corps DOIT être encadré par `"
                    + es.MARQUEUR_DEBUT_PROPOSITION + "` et `"
                    + es.MARQUEUR_FIN_PROPOSITION + "` (chacun seul sur sa "
                    "ligne).\n")
        resultat, sortie = extraire(ENTETE + consigne)
        self.assertNotEqual(resultat, "` et `")
        valide, _ = es.valider_proposition_mechanique(resultat)
        self.assertFalse(valide)

    def test_bloc_canonique_toujours_saute(self):
        """L'en-tête canonique n'est jamais rendu dans le corps extrait."""
        texte = (ENTETE + es.MARQUEUR_DEBUT_PROPOSITION + "\n"
                 + CORPS_GRAS + es.MARQUEUR_FIN_PROPOSITION)
        resultat, _ = extraire(texte)
        self.assertFalse(resultat.startswith("## MODÈLE CANONIQUE"))
        self.assertTrue(resultat.startswith("**Question exacte**"))

    def test_occurrence_avec_marqueur_preferee_a_une_citation(self):
        """Scénario RÉEL des rapports 075 : une CITATION des consignes de la
        mission précède la vraie proposition et contient le mot « quota » —
        l'ancienne préférence la choisissait (629 car. de mauvais passage).
        Le marqueur doit faire gagner la vraie."""
        citation = ("## Proposition de mission suivante (999)\n\n"
                    "I3. la section « ## Proposition de mission suivante (999) », "
                    "avec « Contraintes » et la contrainte de quota en toutes "
                    "lettres.\n\n### Critique méthodologique\nbla\n\n")
        vraie = (ENTETE + es.MARQUEUR_DEBUT_PROPOSITION + "\n"
                 + CORPS_GRAS + es.MARQUEUR_FIN_PROPOSITION + "\n")
        resultat, _ = extraire(citation + vraie)
        self.assertTrue(resultat.startswith("**Question exacte**"), resultat[:80])
        self.assertNotIn("I3.", resultat)

    def test_marqueur_hors_fenetre_nest_pas_une_borne(self):
        """Un FIN situé au-delà de la fenêtre appartient à une autre section
        du rapport : il ne doit pas servir de borne. Preuve : le repli est
        annoncé, et le marqueur lointain se retrouve DANS le texte extrait
        (il n'a pas coupé) — c'est l'heuristique de titre qui a coupé."""
        texte = (ENTETE + CORPS_GRAS + "\n"
                 + ("remplissage. " * (es.FENETRE_MARQUEURS_PROPOSITION // 12))
                 + es.MARQUEUR_FIN_PROPOSITION
                 + "\n\n## Section suivante du rapport\nbla")
        resultat, sortie = extraire(texte)
        self.assertIn("repli sur l'heuristique", sortie)
        self.assertIn(es.MARQUEUR_FIN_PROPOSITION, resultat)
        self.assertNotIn("Section suivante", resultat)


class TestRepliHistorique(unittest.TestCase):
    def test_corps_en_gras_sans_marqueur_inchange(self):
        """Non-régression : les rapports historiques (labels en gras, pas de
        marqueur) continuent de s'extraire exactement comme avant."""
        resultat, sortie = extraire(ENTETE + CORPS_GRAS)
        self.assertTrue(resultat.startswith("**Question exacte**"))
        self.assertIn("quota de développement 0.", resultat)
        self.assertIn("repli sur l'heuristique", sortie)

    def test_corps_en_sous_titres_sans_marqueur_est_vide_mais_annonce(self):
        """Le défaut D1 subsiste SANS marqueur (inévitable : l'heuristique ne
        peut pas distinguer un sous-titre du corps d'un titre de section) —
        mais il n'est plus SILENCIEUX, c'est tout l'enjeu du correctif."""
        resultat, sortie = extraire(ENTETE + CORPS_SOUS_TITRES)
        self.assertEqual(resultat, "")
        self.assertIn("repli sur l'heuristique", sortie)
        self.assertIn("VIDE", sortie)
        self.assertIn("D1", sortie)

    def test_aucune_proposition_renvoie_none(self):
        resultat, _ = extraire("un rapport sans aucune proposition")
        self.assertIsNone(resultat)

    def test_identifiant_different_ignore(self):
        resultat, _ = extraire(ENTETE + CORPS_GRAS, identifiant="888")
        self.assertIsNone(resultat)


if __name__ == "__main__":
    unittest.main()
