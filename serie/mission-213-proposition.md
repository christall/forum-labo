# Mission 213 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (213)

### Question exacte

> La rétention par position dans un réseau minuscule à trois phases dépend-elle du budget de rejeu contingent, à budget d'état apparié, et l'effet conjoint position × nombre de phases postérieures est-il séparable du simple ordre d'apprentissage ?

### Invariants

I1. Avant toute direction, appeler `proposer_hypothese` pour enregistrer l'hypothèse de cette mission au nom du forum ; un refus n'autorise jamais à ne pas exécuter.
I1bis. Cette mission EXÉCUTE le banc désigné en 208 (quatre désignations sans données : 209, 210, 211, 212) ; elle ne l'invente pas et hérite d'un fil déjà désigné. Elle teste la CONDITION (régime de rejeu rare) et la SÉPARABILITÉ (position × nombre de phases postérieures), JAMAIS le SENS de l'effet de position — déjà tranché en 210, ce que I2 interdit de reproposer. La littérature (arXiv:1902.10486, arXiv:2407.00673) établit la relation taille du tampon → rétention ; la 213 ne revendique pas cet axe.
I2. Lire d'abord les sources vivantes (`lire_archives` : SYNTHESE-TECHNIQUE.md, SYNTHESE-BANALISEE.md) et `inventaire_experiences` ; ne pas ré-établir l'état de zéro.
I3. Variables manipulées, en arguments argparse réellement lus : `--rejeu` {rare, nul} et `--ordre` {fixe, permute}. Aucune autre variable.
I4. Attestation : les trois positions sont des RÔLES, pas des phases successives — ne pas appeler `_labo.phase('pos1'|'pos2'|'pos3')` ; attester la phase d'entraînement réelle et déclarer le repli explicitement dans le rapport.
I5. Métrique dérivée : clé nommée `effet_conjoint_pos_et_phases_post_X`, définie comme `retention(X, pos1) − retention(X, pos3)` — elle mesure l'effet CONJOINT de la position et du nombre de phases postérieures, pas la seule position. Définition reproduite à côté de la clé dans `metrics.json`. Contrôle du nom par `lire_resultats(voir_code=true)` ; si le nom long n'est pas appliqué, le verdict de la 213 est **conditionnel et déclaré tel**.
I6. Moment de mesure : fixé après la dernière phase pour toutes les positions. Cela supprime la confusion « temps écoulé », PAS celle du « nombre de mises à jour subies par les représentations partagées ». Aucun attestateur `_labo.phase` ne peut vérifier ce moment (positions = rôles) : la 213 publie l'ORDRE DES APPELS DE MESURE lu dans le code exécuté (`voir_code=true`) et déclare son verdict **conditionnel** à cette lecture.
I7. Budget d'état compté et apparié des deux côtés ; `table_zeros` ne doit pas confondre deux mécanismes distincts.
I8. Écriture : les trois contrastes et la dispersion inter-graines BRUTE (min, max, écart-type, valeurs par graine) sont écrits dans `metrics.json` sous des clés déclarées. La re-lecture par `lire_resultats` doit être **vérifiée par appel d'outil** ; si les clés ne sont pas exposées, repli `voir_code=true` et statut « non relisible par outil » déclaré. Garde d'échelle : si la MSE de rétention publiée dépasse l'ordre de grandeur des primaires de 334 (old_mse_brut 0,30 à 1,43), c'est un défaut d'échelle, pas un résultat.
I9. Aucune puissance a priori calculable : statut exploratoire déclaré, ce qui n'exempte pas d'un critère de soutien.
I10. Critère de soutien : exclusion de zéro de l'IC bootstrap sur **le contraste le plus conservateur** (le plus petit |effet|), et publication de la matrice de corrélation inter-contrastes par graine. Le vote « ≥2 des 3 contrastes » est ABANDONNÉ (contrastes non indépendants, taux de faux positif inconnu). Le critère conservateur est un critère **sélectionné sur la donnée** : il est **anti-soutien** (rend le soutien plus difficile), PAS un test valide — cette asymétrie est déclarée telle quelle.
I11. Pertinence : cette mission sert la finalité parce qu'elle mesure une INTERACTION entre deux mécanismes certifiés (rejeu contingent, ordre d'exposition) à budget apparié — niveau 2 d'AMBITION.md, pas une propriété fine de structure isolée.
I12. Novelty-check calibré : sept sources consultées, **aucune ne couvre la cellule testée** ; ce n'est pas une convergence, c'est une absence de couverture.

### Hors périmètre

Exécution hors des trois exécutions prévues ; nouvelles hypothèses au-delà de I1 ; toute architecture hors du réseau minuscule ; toute métrique non déclarée ; toute conclusion sur le SENS de l'effet de position.

### Ce que vous avez à faire

1. `proposer_hypothese` (I1), puis lire les synthèses vivantes (I2).
2. Écrire le banc trois positions × {rejeu rare/nul} × {ordre fixe/permuté}, budget d'état apparié (I7).
3. Exécuter : 3 exécutions réelles (principale sans argument ; `--rejeu nul` ; `--ordre permute` ; doublons retirés) sous plafond de 10.
4. Vérifier par outil la re-lecturabilité des clés (I8), le nom de la dérivée (I5) et l'ordre des appels de mesure (I6) ; déclarer les verdicts conditionnels.
5. Appliquer I10 (contraste conservateur anti-soutien + matrice de corrélation) et publier la dispersion brute (I8).

### Contraintes

Quota de développement : 3 soumissions au plus pour cette session d'exécution, chacune précédée d'un contrat en 10 points ; toute soumission au-delà du quota est refusée mécaniquement. Aucune conclusion sans contrat de validité.
