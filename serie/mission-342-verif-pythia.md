# Mission 342 — VÉRIFICATION des trois fiches Pythia (écrites par l'opérateur, à contrôler sans déférence)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Les trois fiches Pythia du patrimoine (pré-entraînement non monotone ; émergence et taille ; saturation syntaxe vs raisonnement) sont-elles exactes au regard des données brutes de pieces-labo/PYTHIA-DONNEES-20261217.md — chaque chiffre cité est-il retrouvé et rejoué, et les corrections, relations et confiances sont-elles posées ?

### Invariants

I1. ÉTAT — lire d'abord : `lire_archives(fichier="PYTHIA-DONNEES-20261217.md")` (méthode + tableaux + séries brutes en appendice) puis `consulter_patrimoine` sur les trois fiches : f1797502724-77a61b (« Pré-entraînement non monotone… »), f1797502724-c0337c (« Émergence des capacités… »), f1797502724-ce42dc (« Saturation précoce… »). Elles ont été écrites par l'OPÉRATEUR (Fable) : les vérifier comme n'importe quelle fiche, jamais les tenir pour exactes par déférence.

I2. VÉRIFICATION CHIFFRÉE — pour chaque chiffre cité dans les fiches, retrouver sa source dans le fichier de données ou les séries brutes, et rejouer les agrégats avec `calculer`. Trois contrôles OBLIGATOIRES au minimum : (a) la baisse −0,549 de `blimp_only_npi_licensor_present` (pythia-1b-deduped, zero-shot) sur la série brute de l'appendice ; (b) les 8 valeurs de la table lambada par taille ; (c) la décroissance `elementary_mathematics` 0,246→0,212 sur sa série brute. Toute divergence → `reviser_fiche` (action modifier, justification avec le chiffre correct) ET la signaler dans la décision.

I3. MÉTHODE AUSSI VÉRIFIABLE — la définition d'une régression (acc[i] < acc[i−1] − 2×max(stderr[i], stderr[i−1])) est donnée dans le fichier de données : la rejouer sur AU MOINS la série brute lambada pythia-70m (l'appendice donne les (step, acc) ; les stderr ne sont pas dans l'appendice — utiliser les stderr citées dans les fiches quand elles existent, sinon déclarer le contrôle partiel). Si le compte de régressions diffère de celui de la fiche, corriger.

I4. COMPLÉTION — poser ou corriger les `relations_typees` vers les fiches existantes du patrimoine (oubli catastrophique, plasticité, curricula/BabyLM, CLS/deux vitesses) pour les trois fiches ; ajuster la `confiance` si la vérification le justifie : `rapporte` → `etabli` SEULEMENT si les chiffres ont été réellement rejoués (jamais sur déclaration).

I5. DÉCISION P1 sur sa propre ligne, jamais en gras, au format EXACT « DECISION P1 : <SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT> — justification » : SOUTENUE si les trois fiches sont exactes après vérification et complétées ; NON_CONCLUANTE si un chiffre ne peut pas être vérifié (dire lequel et pourquoi).

I6. PÉRIMÈTRE ET RÉGIME — aucune nouvelle fiche hors des trois cibles, aucune expérience, aucune hypothèse, aucun soumettre_developpement, aucune modification de code. Régime de vérification : les seuls outils sont lire_archives, consulter_patrimoine, reviser_fiche et calculer.

### Hors périmètre

Créer de nouvelles fiches de dynamique ; exécuter une expérience ; proposer une hypothèse ; modifier le code ; publier un nouveau résultat.

### Ce que vous avez à faire

1. Lire l'archive de données + les trois fiches (I1).
2. Rejouer les trois contrôles obligatoires + le compte de régressions (I2, I3).
3. Corriger les écarts par reviser_fiche, compléter relations/confiance (I4).
4. Rendre la décision P1 (I5).

### Contraintes

Quota de développement : 0. Aucun marqueur de résultat scientifique (##H/##E/##V). Les corrections passent par reviser_fiche avec justification ; l'historique est préservé. Le fichier de données se lit par `lire_archives(fichier="PYTHIA-DONNEES-20261217.md")` (décalage pour la suite au-delà de 30 000 caractères si besoin).
