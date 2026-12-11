# Mission 099 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (099)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte (≤400 car.)** : Sur le banc 251 (VALID, 20 graines), l'érosion fonctionnelle par bloc à delta réalisé **apparié** est-elle gouvernée par la **position** du bloc (W1/b1/W2/b2) plutôt que par l'**amplitude** de son déplacement, et cet écart est-il lisible par graine, TOST inclus, sous témoins nuls ?

**Invariants**
- **I1 — ÉTAT = SOURCES VIVANTES.** Lire d'abord `lire_archives` SYNTHESE-TECHNIQUE.md ch. 12 puis SYNTHESE-BANALISEE.md ; `inventaire_experiences` ; ne pas ré-établir l'état depuis zéro.
- **I2 — TEST DE LISIBILITÉ EN TÊTE, avant tout verdict.** Vérifier par outil : (a) `lire_resultats(251, series="concordance")` — série archivée **absente** selon retour d'outil du t3 (R89 : absence de série ≠ absence de données) ; (b) TOST par paires et classement normalisé présents ou non. Si absents, les **recalculer** depuis `metrics.json` par graine et les écrire en **colonnes nommées** du run (R100).
- **I3 — LECTURE COMPLÈTE DU CODE EXÉCUTÉ.** Couvrir la fenêtre >8000/20876 de `_candidat.py` : corps d'`erosion`, **et** confrontation effective du SESOI (A6). Une confrontation seulement commentée vaut paramètre mort.
- **I4 — DESIGN DELTA-ÉGALISÉ / DELTA-VARIÉ** (remplace les terciles, A3) : bras où le delta réalisé est égalisé entre blocs, bras où il varie ; `lr_par_bloc` en **colonne nommée**, facteur secondaire déclaré (confusion lr↔bloc).
- **I5 — TÉMOINS** (A1/A8) : `les_deux` (érosion ≡ 0 par construction, VALIDÉ 40/40) et `lr=0.0` sont des **témoins de cohérence**, exclus du départage ; `gele`/`sans_phase2` doivent rendre érosion exactement nulle, **vérifiée par graine**.
- **I6 — CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE** (A7) : à delta égalisé, écart d'érosion inter-blocs vs marge falsifiable (TOST, bornes dérivées du run à blanc) ; à bloc fixe, monotonicité de l'érosion en delta.
- **I7 — b2 comme bloc cible** (jamais manipulé en 251 — lecture du code t3) : extension, pas relecture.

**Hors périmètre** : nouveau banc si 251 suffit ; le SENS « couches hautes oublient plus » (établi, Ramasesh 2007.07400) ; conclure sur le rang fin sans TOST ; dépenses externes.

**Ce que vous avez à faire**
1. Bilan I1 depuis les synthèses vivantes et l'inventaire — pas de mémoire.
2. Test de lisibilité I2 **avant** toute conclusion ; recalcul + colonnes nommées si nécessaire.
3. Lecture complète du code exécuté (I3), y compris la confrontation du SESOI.
4. Relecture par graine des 20 graines × bras, table d'appariement erosion↔delta du bloc non restauré écrite d'avance (A2).
5. Recalcul de la concordance inter-graines depuis `metrics.json`, en colonne.
6. TOST par paires à bornes dérivées du run à blanc ; verdict selon I6.
7. Décision P1 sur sa propre ligne, au format exact.

**Contraintes** : quota de développement **3 soumissions maximum** cette session ; aucune nouvelle hypothèse non testable ; chaque métrique de décision doit être **colonne nommée** du run (R100) ; toute borne doit être recalculée, confrontée, falsifiable **et lisible** (R96/R91) ; citer la fenêtre lue avant toute conclusion (R85) ; sources : Ramasesh arXiv:2007.07400 ; UPGD Farajtabar 2020 ; Lakens 2017 (TOST) ; arXiv:2610.09835 ; arXiv:2406.09935 ; arXiv:2608.15901 ; arXiv:2103.09762 ; arXiv:2501.13669 ; review themoonlight.io (couches basses) — tension hautes/basses **non tranchée**, elle justifie l'ouverture, elle n'est pas un appui prédictif.
