# Mission 100 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte (≤400 car.)** : Construire un banc à **delta du bloc non restauré manipulé et égalisé** entre positions (W1, b1, W2, b2), avec témoin à delta nul par position dérivant les bornes TOST, pour trancher si l'érosion fonctionnelle dépend de la **position** du bloc ou de l'**amplitude** de son déplacement, à 20 graines, colonnes nommées au run.

**Invariants**
- **I1 — ÉTAT = SOURCES VIVANTES.** Lire `lire_archives` ch. 12 puis SYNTHESE-BANALISEE.md ; `inventaire_experiences`. Ne pas ré-établir depuis zéro.
- **I2 — TEST DE LISIBILITÉ EN TÊTE.** Vérifier par outil que `delta_manipule`, `erosion`, `tost_paire_*`, `borne_blanc_*` sont colonnes nommées (R100) ; recalculer depuis `metrics.json` si absentes.
- **I3 — LECTURE COMPLÈTE DU CODE EXÉCUTÉ** (>8000 car.) : corps de la boucle d'injection de delta, calcul d'erosion après restauration, **confrontation effective** du SESOI (A6).
- **I4 — DESIGN DELTA-ÉGALISÉ** : un seul bloc non restauré par bras ; delta réalisé de CE bloc égalisé entre positions (tolérance déclarée) ; bras delta-varié pour le volet amplitude.
- **I5 — TÉMOINS** : `delta=0` par position (dérive les bornes TOST) ; `les_deux` et `lr=0.0` restent témoins de cohérence, exclus du départage ; `gele`/`sans_phase2` vérifiés par graine.
- **I6 — CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE** : à delta égalisé, écart inter-positions d'erosion vs borne TOST (équivalence ou différence) ; à bloc fixe, monotonicité erosion~delta testée par régression par graine, pas par corrélation transversale.
- **I7 — b2 comme bloc cible** : inclure b2 pour fermer le carré type×profondeur (Documentaliste t8 §1).

**Hors périmètre** : nouveau banc si 251 suffit (il ne suffit pas — deltas observés, non manipulés) ; le SENS « couches hautes oublient plus » (établi) ; conclure sans TOST ; dépenses externes.

**Ce que vous à faire**
1. Bilan I1 depuis synthèses et inventaire.
2. Test de lisibilité I2 avant tout verdict.
3. Lecture complète du code exécuté (I3).
4. Table d'appariement erosion↔delta_manipule du bloc non restauré, par graine, écrite d'avance (A2).
5. TOST par paires à bornes dérivées du run à blanc ; verdict selon I6.
6. Relecture par graine des grappes `b1|*` et `W2|*` de 251 comme contrôle de cohérence (extension, pas relecture).
7. Décision P1 sur sa propre ligne, format exact.

**Contraintes** : quota 3 soumissions max ; chaque métrique de décision colonne nommée (R100) ; toute borne recalculée, confrontée, falsifiable (R96/R91) ; citer la fenêtre lue (R85).

#### Critique (`deepseek`)
(contribution vide — réponses finales vides après 3 relances ; traçabilité : 0 résultats d'outils reçus ce tour, aucun texte produit)
