# Mission 015-A — Revue collective des expériences disponibles et décision sur la question 65/68

## MODÈLE CANONIQUE

### Question exacte

> Au vu de TOUTES les expériences EXPERIMENT_VALID disponibles au registre, que peut-on établir, réfuter ou laisser indéterminé au sujet d'une mémoire externe clé-valeur écrite après la phase 1 et gelée : sur la rétention des connaissances anciennes, sur l'effet du recouvrement, sur l'acquisition des nouvelles et sur son coût ?

### Invariants

I1. Tout chiffre cité provient d'un fichier de preuve relu pendant CETTE session (`lire_resultats`), jamais d'une estimation, d'un souvenir, d'un résumé produit par un script, ni d'un chiffre cité par un autre agent sans fichier.

I2. Un désaccord sur un fait vérifiable est tranché par une PREUVE (retour exact d'un outil, code réellement exécuté, fichier de résultats), jamais par le nombre d'agents d'accord. L'explication contredite par la preuve est écartée, pas amendée.

I3. Toutes les expériences EXPERIMENT_VALID de l'inventaire sont examinées. En écarter une est permis, à condition de le dire explicitement et d'en donner la raison vérifiable.

I4. Une mesure prise APRÈS une intervention ne documente pas l'état d'AVANT. Avant d'interpréter une métrique, établir par le code exécuté à quel moment elle est calculée et sur quelle sortie.

I5. Une différence mesurée n'est pas une explication causale. Pour attribuer un effet à un mécanisme, il faut montrer que le mécanisme est la seule chose qui varie.

I6. Les propositions P1 à P5 sont jugées SÉPARÉMENT : elles ne reçoivent pas automatiquement le même verdict.

I7. Aucune nouvelle hypothèse et aucune nouvelle expérience ce cycle : la tâche est d'exploiter les preuves déjà produites.

I8. Une exécution exit 0 n'est qu'un succès technique ; seule une expérience EXPERIMENT_VALID peut étayer une conclusion. Une expérience non valide reste citable comme documentation d'un échec, jamais comme preuve d'un résultat.

### Hors périmètre

Nouveaux agents permanents, votes entre agents, nouvelles hypothèses, nouvelles expériences, modification du thème recherche-ia, dépenses externes non autorisées, réécriture du registre.

## Ce que vous avez à faire

Des expériences ont été exécutées et vérifiées mécaniquement lors des sessions précédentes. Personne ne vous dit ce qu'elles montrent : c'est précisément votre travail de l'établir.

**Commencez par `inventaire_experiences`.** Il liste toutes les expériences du registre avec leur protocole réel : statut de validité, grille des valeurs contrastées, nombre de graines, témoins exécutés, métriques disponibles. Deux expériences peuvent partager le même contrat et avoir des protocoles très inégaux — la grille et le nombre de graines les départagent. Ne travaillez pas sur la première venue : choisissez en connaissance de cause, et justifiez votre choix.

Ensuite, pour chaque expérience que vous retenez :

1. `lire_resultats(experience_id=N)` — le tableau agrégé par condition.
2. `lire_resultats(experience_id=N, voir_code=true)` — le code RÉELLEMENT exécuté. C'est la seule source qui dit à quel moment une métrique est calculée et sur quelle sortie. Une métrique porte le nom que son auteur lui a donné, pas nécessairement ce qu'elle mesure.
3. `lire_resultats(experience_id=N, par_graine=true)` — le détail par graine, obligatoire dès qu'une décision s'appuie sur un écart : une moyenne peut masquer une dispersion qui invalide l'écart.

Recalculez vous-mêmes les différentiels qui fondent vos conclusions, à partir des valeurs relues. Comparez à graine égale, jamais des moyennes de conditions différentes.

## Les cinq propositions à juger séparément

Ces cinq propositions découpent la question. Chacune reçoit son propre verdict.

- **P1 — Rétention mesurée** : l'utilisation de la mémoire externe réduit-elle l'erreur sur les exemples anciens après l'apprentissage des nouveaux, comparée aux témoins appariés ?
- **P2 — Effet du recouvrement** : cet écart dépend-il du taux de recouvrement, et dans quel sens ?
- **P3 — Conservation dans les poids** : les connaissances anciennes sont-elles mieux conservées DANS LES POIDS du réseau, indépendamment de ce que la lecture mémoire ajoute à la sortie ?
- **P4 — Acquisition des nouvelles** : quel est l'effet du mécanisme sur l'apprentissage des nouvelles connaissances ?
- **P5 — Coût** : quel est le coût en stockage, en calcul et en accès à la mémoire, et est-il mesuré ou seulement déclaré ?

**P1 et P3 ne sont pas la même question.** Une correction appliquée à la sortie après l'apprentissage et une protection des poids pendant l'apprentissage sont deux mécanismes différents, qui n'ont pas les mêmes conséquences. Le code exécuté et les métriques disponibles permettent de dire si l'un, l'autre, ou aucun des deux a été testé. Si la réponse n'est pas dans les preuves disponibles, le verdict est `NON_TESTEE` — c'est une réponse recevable et utile.

## Format de décision (obligatoire, mécaniquement relevé)

Une ligne par proposition, exactement sous cette forme :

```
DECISION P1 : <VERDICT> — <justification citant l'expérience et la métrique>
```

Verdicts autorisés, tous également recevables :

- `SOUTENUE` — les preuves établissent la proposition ;
- `REFUTEE` — les preuves établissent le contraire de la proposition ;
- `NON_CONCLUANTE` — les preuves existent mais ne permettent pas de trancher ;
- `NON_TESTEE` — aucune expérience valide ne porte sur cette proposition ;
- `INVALIDE_METHODOLOGIQUEMENT` — le protocole disponible ne peut pas répondre, et pourquoi.

**Un résultat négatif correctement établi est une réussite, pas un échec.** Ne convertissez jamais une incertitude en soutien pour « faire passer » quelque chose : `NON_CONCLUANTE` assumée vaut mieux qu'un `SOUTENUE` fragile, et un `REFUTEE` étayé est un résultat scientifique à part entière.

## Désaccords et inférences

Un désaccord factuel se tranche par `verifier_fait_interface` ou par la relecture du code et des résultats (I2). Citez le retour EXACT.

Quand une inférence du débat est tranchée, clôturez-la avec `resoudre_inference` : `verifiee` (preuves à l'appui), `refutee` (preuve contradictoire exigée), `retiree` (son auteur la retire), `remplacee` (en nommant celle qui la remplace). Une raison est toujours obligatoire. Une inférence résolue cesse de bloquer la session et reste consignée au rapport avec sa raison — c'est ainsi qu'une erreur corrigée ne pèse plus sur la fin de session, sans que personne puisse faire taire une objection décisive.

**Une position réfutée en séance ne doit pas survivre dans les recommandations finales.** Si une recommandation que vous aviez formulée est contredite plus tard par une preuve, retirez-la explicitement.

## Contraintes de ce cycle

Aucune soumission de développement n'est disponible : le quota est à zéro, et c'est voulu. Tout ce qui est nécessaire pour conclure a déjà été produit. Si vous jugez qu'une mesure manque pour trancher une proposition, ne tentez pas de la produire : dites quelle mesure manque, à quel moment elle devrait être prise, et marquez la proposition `NON_TESTEE` ou `NON_CONCLUANTE`. Cette liste servira de point de départ au cycle suivant.
