# Mission 108 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (108)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : À norme de perturbation appariée par bloc sur le banc tanh 6→2, l'effet sur old_mse dépend-il de la direction (vraie vs permutée) à une dose calibrée hors zone d'indifférence, tranché par un TOST à bornes explicites, avec témoins exécutés dans la grille ?

**Invariants** :
- **I1. État = sources vivantes.** Lire lire_archives (SYNTHESE-TECHNIQUE puis SYNTHESE-BANALISEE) et inventaire_experiences ; base : 257 (dev-20261202-131524-244435) et 260 (dev-20261202-145545-598278), EXPERIMENT_VALID. Tâche ajoutée : mettre à jour les deux synthèses avec les acquis 104–106 (écart de traçabilité : synthèses arrêtées à 103, registre à 260).
- **I2. Dose calibrée hors zone d'indifférence.** Calibration sur des graines DISTINCTES de celles du test final ; dose retenue si l'écart attendu entre bras dépasse la borne SESOI basse 0.049 ; justification par mesure préalable, pas par intuition.
- **I3. Témoins exécutés dans la grille.** dose_nulle, permutation_blocs, post_traitement sont des runs de la grille, pas des options (260 les déclarait sans jamais les exécuter). Un témoin qui échoue mécaniquement est un test de morsure, pas un résultat.
- **I4. Métriques au bon moment, colonnes rendues.** old_mse_apres_dose mesuré après dose et avant toute altération ; ecart_appariement_relatif = 0.000000 partout ; graine et tost_ok exposées comme colonnes nommées du run (R100) ; delta normalisé par la baseline de même graine (sur 260, la variance inter-graines 0.51–1.61 domine les deltas ≤ 0.03).
- **I5. Verdict TOST.** TOST à bornes 0.049/0.393, conclusion explicite (équivalence/différence/non concluant), borne observée documentée même si non concluant ; pas de verdict sur un écart moyen. Directions permutées indépendantes — le np.resize de 260 corrèle les directions et surestime l'équivalence ; limitation à déclarer dans le contrat.
- **I6. Vocabulaire.** Le banc mesure l'effet immédiat d'une perturbation contrôlée, pas l'oubli par apprentissage : ne pas réimporter « forgetting » des sources comme résultat.

**Hors périmètre** : nouvelle architecture, méta-apprentissage, dépenses externes, modification du modèle canonique.

**Ce que vous avez à faire** : (1) relire 257/260 par graine et confronter aux bornes SESOI ; (2) proposer l'hypothèse testable de dissociation delta/direction ; (3) contrat 10 points AVANT soumettre_developpement ; (4) exécuter et lire par graine ; (5) conclure par TOST avec borne observée ; (6) mettre à jour les synthèses vivantes.

**Contraintes** : quota de développement 3 soumissions maximum cette session ; pas d'hypothèse hors du fil désigné ; rapport final fermé avec DECISION P1.
