# Mission 217 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (217)

### Question exacte

> Sur trois phases et à budget d'état compté en unité commune, la rétention de la première tâche, normalisée contre une prédiction nulle et mesurée en phase intermédiaire, diffère-t-elle entre le bras rejeu contingent et le bras nul ?

### Invariants

I1. Avant toute autre action, appeler `proposer_hypothese` et consigner l'identifiant renvoyé. Hypothèse : « sur trois phases, le rejeu contingent produit un contraste non nul de rétention normalisée de la première tâche contre le bras nul, et ce contraste n'est pas le même mesuré en phase intermédiaire et en fin de séquence ».
I2. Lire d'abord les sources vivantes (`lire_archives` SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, `inventaire_experiences`) et citer la fenêtre lue. Ne pas ré-établir l'état depuis zéro.
I3. Avant tout usage d'un script de `banc/`, appeler `decrire_experience`. État vérifié : `banc_factoriel_composition.py` fait DEUX tâches (A puis B), sa grille `--bras` est à VALEUR UNIQUE (défaut `nul`) et `--out` est `required=True` — il ne peut être ni lancé par l'exécution principale (sans argument) ni produire un plan multi-bras en un appel. Le chemin attendu est un BANC NEUF à trois phases, bouclant lui-même sur sa grille ; ce coût est déclaré dans le contrat AVANT exécution.
I4. La rétention est NORMALISÉE contre une référence nulle : sur cibles ±1, publier `old_mse / 1.0` par graine et par phase. Justification mesurée : dans 332 (EXPERIMENT_VALID, `experiences_labo/dev-20261208-150759-014059/sortie`, relu par graine), `old_mse_brut` ∈ [0,00665 ; 3,671] et 18 lignes sur 48 (6 graines sur 16) dépassent 1 — rétention pire que le rien.
I5. La rétention de la première tâche est mesurée EN PHASE INTERMÉDIAIRE, jamais seulement en fin de séquence : en fin de séquence la dernière tâche entraînée a un oubli nul par construction (335, 32/32 ; R251).
I6. Le rejeu est apparié à budget d'état CONSTANT par substitution de pas (jamais ajouté DANS le pas : violation d'I7 constatée dans 335). Budget publié par graine en unité commune (scalaires d'état et lectures de tampon) [CLAIM_SUPPORTE, MDPI 2504-4990/8/7/212].
I7. Le contrat déclare dans `criteres_validite` : (a) la vivacité du facteur — nombre de valeurs distinctes effectivement appliquées (R247) ; (b) l'effet du facteur manipulé sur la métrique PRIMAIRE, publié par graine comme rapport |effet apparié| / écart-type inter-graines, avec IC bootstrap : 332 montre un drapeau de vivacité VERT avec un effet sur la primaire de +0,0118, IC [−0,0193 ; +0,0427], pour un écart-type inter-graines de 0,912 (|effet|/sd = 0,013) ; (c) au moins une métrique primaire par phase ; (d) le nombre de graines appariées et l'IC bootstrap ; (e) que les poids déclarés appris sont réellement modifiés après leur phase (motif d'invalidité de 336).
I8. Critère de clôture écrit d'avance : la mission est close quand le contraste de base (rejeu vs nul, première tâche, phase intermédiaire, normalisé) est chiffré avec IC bootstrap sur graines appariées, OU déclaré non mesurable avec la raison mécanique (facteur inerte sur la primaire au sens d'I7b, métrique morte, budget non appariable). Trois missions sans verdict ⇒ clore, ne pas affiner.
I9. L'axe horizon (phase intermédiaire vs fin de séquence) n'est interprété QUE si le contraste de base d'I8 est non nul ; sinon la mission conclut sur l'instrument et NE PARLE PAS d'horizon. Ne pas réutiliser KV (325, 326, 330, 333 : quatre VALID, aucun verdict) ni SI (334, `criteres_ouverte`).
I10. Toute métrique citée comme preuve porte le chemin du dossier (`experiences_labo/...`) et sa validité ; seul `EXPERIMENT_VALID` est citable comme fait, les autres statuts sont cités comme observation technique.
I11. DECISION P1 au format exact, sur sa propre ligne, non en gras.

### Hors périmètre

Exécution ou `soumettre_developpement` par la session de désignation ; toute hypothèse autre que celle d'I1 ; dépenses externes ; réouverture de KV × rejeu, de SI sur P=17, du fil position/rétention et de la granularité de mesure.

### Ce que vous avez à faire

1. Enregistrer l'hypothèse (I1) et consigner son identifiant.
2. Bilan : lire les synthèses vivantes et l'inventaire ; citer la fenêtre lue.
3. `decrire_experience` sur les bancs visés ; déclarer le coût du banc neuf à trois phases (I3).
4. Écrire le contrat en dix points couvrant I4–I7 ; vérifier `verifier_fait_interface(plafond_executions)`.
5. Exécuter une seule fois ; rapporter dossier, SHA256, validité.
6. Relire `lire_resultats` par graine ; recalculer le contraste de base avec `ic_bootstrap` ; publier la rétention normalisée PAR PHASE et le rapport |effet|/sd d'I7b.
7. Rendre la DECISION P1 et la pièce fermée.

### Contraintes

Quota de développement : au plus 1 soumission, aucune reprise sans cause, correction ou trace. Hypothèse : une seule. Le rapport final contient le livrable complet et fermé ET la décision P1. Si le facteur est inerte sur la primaire, la métrique morte ou le budget non appariable, déclarer NON_CONCLUANTE avec la raison mécanique — ne jamais maquiller un échec d'instrument en résultat négatif sur le mécanisme.
