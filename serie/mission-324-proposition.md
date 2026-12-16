# Mission 324 — PROPOSITION DU LABO (reprise opérateur : 323 = vrai run mais INVALID lexical, hypothese_id absent, défaut qui boucle)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (324)

### Question exacte

> Exécuter et faire VALIDER le banc T0 Dyck (décodeur Transformer PyTorch pur, ~0,3-1 M param.) : une exécution par profondeur k ∈ {2,4,8}, poids nommés et réellement écrits, hypothese_id=531, grille, precision_init, verdict graduée/non graduée.

### Invariants

I1. CONTINUITÉ — NE PAS REDÉBATTRE. T0 justifié (316-323) ; cette mission EXÉCUTE. La 323 a produit un vrai run (5/5 exécutions : k=2 0,374→0,859 ; k=4 0,789-0,822 ; k=8 0,816-0,803 ; témoin gelé inchangé) mais INVALID mécaniquement et non enregistré au registre. Ne pas re-discuter modèle, grille ni calibration.

I2. TROIS CAUSES PRÉCISES DE L'ÉCHEC DE LA 323, À CORRIGER (diagnostic opérateur) :
(a) VERDICT INVALID PAR CONTRÔLE LEXICAL : `apprentissage_reel` compte dans le code les assignations/écritures d'indice/`+=` SUR LES NOMS déclarés dans `poids_concernes` ; un `optimiseur.step()` sur des attributs de nn.Module ne compte pas → « poids déclarés appris en phase_train jamais modifiés » alors que la précision a bien monté (0,374→0,859). CORRECTIF : mettre les poids en variables nommées et les écrire par assignation/augmentation — le motif qui a déjà fait VALID (exp 329/332 : tenseurs torch nus, descente manuelle `W1 = W1 - LR * gW1`). Par ex. `tok_emb = modele.tok_emb.weight` puis `tok_emb -= lr * tok_emb.grad` sous torch.no_grad() ; déclarer dans poids_concernes les noms réellement écrits (il faut > 1 écriture par nom : l'assignation d'alias + l'augmentation).
(b) HYPOTHESE_ID ABSENT : la 323 n'a rien enregistré au registre (le verdict a été calculé, la ligne n'existe pas). PASSER `hypothese_id=531` (l'hypothèse T0 du registre) dans l'appel à soumettre_developpement.
(c) DÉFAUT (sans argument) QUI BOUCLE SUR LA GRILLE : la sonde exécute le script SANS argument → en 323 le défaut enchaînait k=2 puis gelé puis k=4 → timeout 120 s. Le défaut doit être UN SEUL point (une profondeur, une graine) ≤ 90 s ; les autres profondeurs passent par l'argument `--profondeur` (variable contrastée, 3 exécutions séparées).

I3. LES CHIFFRES DE 323 SONT UN INDICE NON CITABLE (pas au registre) : k=2 init 0,374→0,859 (graine 0), 0,247→0,849 (graine 1) ; k=4 0,281→0,789 et 0,287→0,822 ; k=8 0,267→0,816 et 0,244→0,803 ; témoin gelé 0,374→0,374. La reproduction par une exécution VALIDÉE et enregistrée fera foi. La pente mesurée est faible (0,85 → 0,79 → 0,82) : le verdict graduée/non graduée se juge sur la grille mesurée, sans enjoliver.

I4. PROTOCOLE / CONTRAT : comme 322-323 (Dyck profondeur bornée k ∈ {2,4,8} ; générateur contraignant profondeur_max == k ; `support_distinct_par_point` publié — 11 / 657 / 3 767 393 ; `precision_init` par point mesurée avant tout pas de gradient dans la même fonction que `precision_finale`, jamais « baseline_aleatoire » ; `n_pas` écrit en dur et publié ; tokens_vus effectif ; phases avec `poids_concernes` réellement écrits ; seuils par point : saturee si min(precision_finale) > 0,95 ; hasard si POUR CHAQUE point precision_finale − precision_init < 0,05 ; sinon variee).

I5. APPEL RÉEL — AUCUNE ANNONCE SANS APPEL. Soumettre au plus tard au tour 3 ; si la sonde échoue, corriger et resoumettre AU TOUR SUIVANT, sans délibération longue. Seul compte un appel effectif (le compteur de quota tranche).

I6. RÉGIME ET FINALITÉ. Régime A (développement). Aucune nouvelle hypothèse. Aucun marqueur de résultat hors fait du registre. Aucun bras curriculum avant la Porte 1 (Fable 5.2, superviseur). Critère de clôture : expérience Dyck EXPERIMENT_VALID ENREGISTRÉE au registre (hypothese_id 531), grille et verdict graduée/non graduée publiés.

### Hors périmètre

Rouvrir la justification de T0 ; novelty-check complet ; lancer Q1 (bras aléatoire/prescrit/émergent) ; rouvrir memoire-test (CLOS) ; proposer de nouvelles hypothèses ; dépenses externes.

### Ce que vous avez à faire

1. Relire en une phrase le point de reprise (323 : vrai run, mais INVALID par contrôle lexical, hypothese_id absent, défaut qui boucle).
2. Corriger les trois causes de I2 et SOUMETTRE via soumettre_developpement (hypothese_id=531) au plus tard au tour 3 (I5).
3. Si la sonde échoue : corriger et resoumettre au tour suivant (I5).
4. Publier grille, precision_init par point, tokens effectifs, verdict graduée/non graduée (I4).
5. Rédiger le rapport T0 avec la décision de clôture ou de passage à Q1 (jamais lancé ici).

### Contraintes

Quota de développement : tel qu'affiché par la session. Hypothèses : aucune nouvelle sans proposer_hypothese préalable. Régime A. Aucun marqueur de résultat ne s'écrit sans fait du registre.
