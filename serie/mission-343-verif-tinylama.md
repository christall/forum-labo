# Mission 343 — VÉRIFICATION des deux fiches TinyLlama (écrites par l'opérateur, à contrôler sans déférence)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Les deux fiches TinyLlama du patrimoine (dynamiques d'un même modèle sur 3T tokens ; raisonnement codable vs savoir factuel) sont-elles exactes au regard des données brutes de pieces-labo/TINYLLAMA-DONNEES-20261217.md — chaque chiffre cité est-il retrouvé et rejoué, et les corrections, relations et confiances sont-elles posées ?

### Invariants

I1. ÉTAT — lire d'abord `lire_archives(fichier="TINYLLAMA-DONNEES-20261217.md")` (méthode + sections + séries brutes en §6) puis `consulter_patrimoine` sur les deux fiches : f1797507352-3440ff (« Dynamiques d'un même modèle sur 3T tokens… ») et f1797507352-610f21 (« Raisonnement codable vs savoir factuel… »). Écrites par l'OPÉRATEUR : les vérifier comme n'importe quelle fiche, jamais par déférence.

I2. VÉRIFICATION CHIFFRÉE — rejouer avec `calculer` au minimum : (a) la moyenne avg de chaque checkpoint GPT4All (§1 : 46,11 / 48,28 / 50,22 / 51,29 / 51,64 / 53,86 / 52,97) ; (b) la baisse boolq −5,38 entre 2,5T et 3T (63,21 → 57,83) ; (c) les gains 103B→3T du §3 (HellaSwag +15,7 ; boolq −1,83) ; (d) les séries instruct-eval §5 (HumanEval 5,49→9,15 ; MMLU 26,45→25,92). Toute divergence → reviser_fiche avec le chiffre correct et le signaler dans la décision.

I3. ATTENTION AU PIÈGE bos_id : la fiche déclare la tranche 2T→2,5T suspecte (issue bos_id documentée au README). Vérifier que cette réserve est présente dans la fiche, et qu'aucune conclusion ne s'appuie sur cette tranche sans la mentionner.

I4. COMPLÉTION — poser les `relations_typees` manquantes vers les fiches Pythia (f1797502724-77a61b, f1797502724-c0337c, f1797502724-ce42dc) et vers la fiche jumelle ; ajuster la `confiance` si la vérification le justifie (`rapporte` → `etabli` SEULEMENT si les chiffres ont été réellement rejoués).

I5. DÉCISION P1 sur sa propre ligne, jamais en gras, au format EXACT « DECISION P1 : <SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT> — justification » : SOUTENUE si les deux fiches sont exactes après vérification et complétées ; NON_CONCLUANTE si un chiffre ne peut pas être vérifié (dire lequel et pourquoi).

I6. PÉRIMÈTRE ET RÉGIME — aucune nouvelle fiche hors des deux cibles, aucune expérience, aucune hypothèse, aucune modification de code. Seuls outils : lire_archives, consulter_patrimoine, reviser_fiche, calculer.

### Hors périmètre

Créer de nouvelles fiches ; exécuter une expérience ; proposer une hypothèse ; modifier le code ; publier un nouveau résultat.

### Ce que vous avez à faire

1. Lire l'archive de données + les deux fiches (I1).
2. Rejouer les quatre contrôles obligatoires (I2) et vérifier la réserve bos_id (I3).
3. Corriger les écarts par reviser_fiche, compléter relations/confiance (I4).
4. Rendre la décision P1 (I5).

### Contraintes

Quota de développement : 0. Aucun marqueur de résultat scientifique (##H/##E/##V). Les corrections passent par reviser_fiche avec justification ; l'historique est préservé. Le fichier de données se lit par `lire_archives(fichier="TINYLLAMA-DONNEES-20261217.md")`.
