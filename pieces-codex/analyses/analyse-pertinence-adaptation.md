# Découvrir la pertinence, puis la recalibrer

Deux expériences séparent **apprendre une relation à partir d’indices bruts** et **réviser cette relation quand l’environnement change**. La première montre qu’une petite porte non linéaire retrouve une bonne partie du gain du produit fourni, mais ne transfère pas ce gain à une rotation des observations. La seconde montre deux cas fondamentalement différents. Une baisse de fiabilité laisse une trace dans les statistiques observables. Une inversion de la signification de ces observations peut ne laisser aucune trace. Dans ce deuxième cas, le retour terminal retardé permet l’adaptation, au prix d’une forte dégradation sur l’ancien régime.

    Indices bruts u, v → quatre unités tanh → ouverture de la porte
    Signe candidat ───────────────────────────→ interpolation avec l’état mémorisé
    Requête finale × état mémorisé ───────────→ réponse et seule cible d’entraînement

    Flux sans étiquette → moments glissants → ouverture recalibrée au lot suivant
    Décision passée + cible retardée → gradient → deux coefficients révisés

## Positionnement scientifique

- Le GRU fournit un témoin d’oubli et de mise à jour appris. Le présent contraste compare sa transition intégrée à une porte dont le rôle est imposé mais dont l’indice de pertinence peut être appris. Il ne s’agit pas d’une nouvelle famille de cellules récurrentes. [Cho et al., 2014, §2.3](https://aclanthology.org/D14-1179/)
- La correction sans étiquettes sous changement de proportions s’appuie sur des hypothèses de stabilité des distributions conditionnelles. Le présent banc observe aussi un changement de la distribution conditionnelle, modélisé par une corrélation. Le recalibrage par moments est propre à la famille gaussienne choisie. [Lipton, Wang et Smola, 2018, résumé et §2](https://proceedings.mlr.press/v80/lipton18a.pdf)
- L’ambiguïté entre plusieurs explications latentes sans hypothèses supplémentaires est connue. Nous l’instancions par deux lois qui donnent exactement les mêmes observations et imposent des décisions d’écriture opposées. C’est une propriété démontrée du générateur. [Locatello et al., 2019, §3](https://proceedings.mlr.press/v97/locatello19a.pdf)

Les prédictions et les fenêtres de comparaison ont été fixées dans le [protocole](banc/protocole-pertinence-adaptation.md). Le point de départ est le [banc d’écriture cachée](analyse-coordination-memoire.md).

## 1. Découvrir un indice utile sans fournir le produit

Chaque événement contient un signe candidat et deux indices. Leurs marginales sont identiques que l’événement soit utile ou distracteur. La corrélation change de signe. Le contexte réel est la dernière mise à jour utile, initialement tirée et cachée. La cible à la requête est le produit du contexte et du signe de la requête. Les modèles bruts reçoivent les deux valeurs élémentaires. Dans le code partagé avec les anciens bras, le canal du produit est nul pour ces modèles, et son poids initial est nul lorsqu’il existe. Le pilote ne fournit aucun label local ou instant d’écriture.

Le modèle à quatre unités tanh dispose de 17 coefficients. Il construit sa propre fonction des deux indices, puis cette fonction règle l’interpolation entre l’ancien état et le signe candidat. Avec les mêmes données, la porte affine brute a trois coefficients effectifs, la porte avec produit en a quatre et les GRU brut et avec produit en ont 15 et 18. Les deux GRU isolent le rôle de l’entrée fournie au sein d’une même architecture. Le MLP et le GRU brut ont des budgets de paramètres proches, mais leurs transitions et biais inductifs diffèrent. Tous ont un état scalaire. Par événement, hors état et signaux communs, la porte brute affine emploie deux produits et une sigmoïde. Le MLP emploie 12 produits, quatre tanh et une sigmoïde, puis l’interpolation. Le GRU brut emploie douze produits de coefficients, deux sigmoïdes, une tanh et des interactions récurrentes.

Les cinq modèles apprennent sur les mêmes 36 864 séquences par tirage, 384 lots, avec un seul retour terminal par séquence. Ils utilisent le même optimiseur, le même taux et les mêmes cinq points de sélection sur validation nominale. Les huit tirages de développement et leurs observations de test sont indépendants entre graines. Chaque régime de test comprend 1 024 séquences par graine, avec deux longueurs tirées par graine. Les ensembles réservés ne servent à aucun réglage.

MSE moyenne. Plus bas est meilleur.

| Modèle | Long nominal | Chocs | Rareté, faible fiabilité et chocs | Rotation réservée |
|---|---:|---:|---:|---:|
| Porte affine brute | 0,868 | 0,865 | 1,012 | 0,863 |
| Porte non linéaire brute | 0,671 | 0,782 | 1,126 | 1,016 |
| GRU brut | 0,851 | 0,864 | 0,999 | 0,865 |
| Porte affine avec produit | 0,633 | 0,781 | 1,151 | 1,008 |
| GRU avec produit | 0,632 | 0,779 | 1,156 | 1,023 |
| Bayes nominal | 0,630 | 0,787 | 1,176 | 1,036 |
| Bayes informé | 0,630 | 0,702 | 0,928 | 0,616 |

La porte non linéaire réduit l’erreur face à la porte affine brute et au GRU brut **dans les huit tirages longs**. Elle atteint 74,5 % d’exactitude contre 64,7 % pour l’affine brute. Elle réduit aussi l’erreur sur les épisodes à écriture contradictoire récente, de 0,845 à 0,689. L’erreur de calibration à dix classes de probabilité, calculée sur la probabilité du signe positif, est proche dans ces deux bras longs (0,031 et 0,032). L’amélioration tient donc aussi à une meilleure discrimination. L’affine brute ne peut pas représenter le score exact, proportionnel à uv et invariant par inversion simultanée des deux indices. Son score reste utile pour agréger les signes dans le temps. L’échec du GRU brut dans ce budget ne montre pas que le GRU est incapable d’apprendre une telle relation.

Une rotation de 45° remplace le produit utile par la **différence des carrés** des deux nouvelles coordonnées, divisée par deux. Le gain du MLP disparaît, alors que le filtre informé de la rotation retrouve 0,616. Le MLP apprend une relation discriminante dans sa géométrie de développement. La supervision terminale suffit pour ce cas, sans faire apparaître une règle invariante aux changements de coordonnées. Les poids restent figés à tous ces tests. Les régimes difficiles n’ont servi à aucun réglage.

## 2. Recalibrage causal avec et sans retour

Soit p la fréquence d’écriture et ρ la corrélation positive de la composante utile. Dans le mélange propre, E[uv] = (2p−1)ρ et E[(uv)²] = 1+2ρ². Sous l’hypothèse ρ > 0, les deux moments identifient p et ρ. Quand le signe de ρ n’est plus connu, échanger (p,ρ) contre (1−p,−ρ) ne change pas la distribution observable. Les probabilités a posteriori d’écriture sont pourtant complémentaires observation par observation. Cette indétermination concerne la sémantique latente. Aucune méthode qui reçoit seulement ces observations ne peut toujours départager les deux lois.

Les cinq blocs successifs sont nominal, écritures rares, indices affaiblis, retour nominal et inversion sémantique. Chaque bloc dure 80 lots de 32 séquences de 32 événements. Aucun début de bloc n’est annoncé aux mécanismes. Ils partent tous de la calibration nominale et partagent le même stockage scalaire, à l’exception des scalaires supplémentaires dédiés à l’adaptation.

- **Figé** conserve les coefficients bayésiens nominaux.
- **État adaptatif** accumule deux moments des observations avec un poids exponentiel fixe. Les coefficients effectifs sont calculés à partir de cet état, sans apprendre les paramètres de la règle. Seules les observations des lots antérieurs sont utilisées pour cette calibration.
- **Apprentissage en ligne** modifie deux coefficients par rétropropagation. La prédiction du lot k précède toute utilisation de sa cible. La mise à jour avec cette cible intervient après la prédiction du lot k+1. Elle exige de conserver les observations du lot jusqu’à ce retour.
- **Informé** connaît la loi de chaque bloc. C’est un repère probabiliste, avec des informations supplémentaires.

MSE moyenne des 20 derniers lots de chaque bloc. Les délais de franchissement ci-dessous utilisent des fenêtres de dix lots dans un même bloc.

| Bloc | Figé | État adaptatif | Apprentissage en ligne | Informé |
|---|---:|---:|---:|---:|
| Écritures rares | 0,832 | 0,754 | 0,756 | 0,754 |
| Indices affaiblis | 1,076 | 0,904 | 0,909 | 0,902 |
| Retour nominal | 0,629 | 0,629 | 0,632 | 0,629 |
| Inversion sémantique | 1,116 | 1,116 | 0,265 | 0,264 |

Les deux politiques adaptatives réduisent le surcoût tardif lors de la raréfaction et de l’affaiblissement des indices. Après affaiblissement, l’état adaptatif franchit le repère à +0,05 en **10 à 15 lots** selon la graine, et l’apprentissage supervisé en **12 à 21 lots**. Le figé ne le franchit que dans un tirage sur huit. Sur les dix premiers lots du bloc affaibli, l’excès de MSE moyen face à l’informé est de 0,171 pour le figé, 0,044 pour l’état et 0,093 pour l’apprentissage en ligne. Au retour nominal, cet excès est respectivement de 0,000, 0,060 et 0,150. Les premiers franchissements peuvent être bruités, raison pour laquelle le tableau rapporte aussi une fenêtre tardive. En régime affaibli, l’erreur de calibration tardive passe de 0,163 pour le figé à environ 0,041 pour les deux politiques adaptatives. Les changements connus n’incluent pas tous les types de perturbation possibles. Le contraste par moments suppose notamment une covariance gaussienne sans contamination.

À l’inversion, aucun des huit états adaptatifs sans retour ne franchit le repère. Avec des cibles retardées, les huit tirages le franchissent en **34 à 46 lots**, et le coefficient du produit change de signe. Le retour à la loi nominale au bloc précédent avait montré une réadaptation en **10 à 13 lots** pour l’état, contre **11 à 20** pour l’apprentissage en ligne. Une sonde nominale indépendante sans mise à jour confirme le coût du changement. Après inversion, sa MSE vaut **1,492** pour l’apprentissage en ligne contre **0,616** pour le figé. Le modèle a révisé sa politique unique. Il n’a pas appris à choisir entre plusieurs politiques en fonction du contexte.

**Coûts.** L’état adaptatif garde deux scalaires et calcule deux réductions par lot, plus une racine et des transformations scalaires à la frontière du lot. Les observations sans étiquette nécessaires pour cette agrégation sont donc un budget à part entière. L’apprentissage en ligne utilise 399 mises à jour et jusqu’à 12 768 cibles terminales par tirage, avec deux moments d’optimiseur par coefficient et du stockage temporaire d’au plus deux lots en transit. Les autres bras peuvent recevoir les mêmes cibles, sans les utiliser. La performance après inversion dépend de ce signal supplémentaire. Dans le premier essai, le stockage des activations d’entraînement et le coût de la rétropropagation s’ajoutent également au coût d’inférence.

## Décision sur les mémoires spécialisées

Les déficits observés se résorbent presque entièrement face au filtre qui utilise la loi appropriée **avec le même stockage**. Une banque de mémoires n’est donc pas justifiée par ces résultats. La limite établie est la pertinence mal estimée, puis l’ambiguïté quand la loi observable n’informe plus sur sa signification. Un mécanisme à états multiples pourrait néanmoins devenir utile si le bruit affecte la mémoire après une écriture correctement calibrée, ou si les retours sont trop rares pour réapprendre lors des changements répétés. Deux questions sont prioritaires. Peut-on apprendre une représentation de pertinence qui se transfère entre plusieurs repères observés en développement ? Peut-on préserver une ancienne politique tout en en acquérant une autre, lorsque quelques retours seulement rendent leurs régimes discernables ? Les gains actuels concernent la décision et la calibration dans un générateur défini. Ils n’établissent ni la découverte d’un principe nouveau, ni la croissance d’une organisation autonome.

## Reproduction

Depuis **forum/recherche-ia/banc**, avec Python 3.11 et NumPy 2.4.6.

    export OPENBLAS_NUM_THREADS=1
    python3 pertinence_brute.py --out /tmp/rejeu-pertinence
    python3 recalibrage_pertinence.py --out /tmp/rejeu-flux
    python3 audit_pertinence.py --representation /tmp/rejeu-pertinence --flux /tmp/rejeu-flux --out /tmp/rejeu-audit

Le gradient de la porte non linéaire a été vérifié par différences finies. L’audit recalcule 13 312 lignes à partir des prédictions et cibles archivées, avec un écart nul. Deux exécutions complètes ont produit des artefacts identiques. Les archives contiennent les observations brutes de test du premier essai, les prédictions et cibles par épisode dans les deux essais, ainsi que les moments par lot pour le flux. Les observations intégrales du flux et d’entraînement sont régénérées à partir du code, des configurations et des graines.

- [Code indices bruts](banc/pertinence_brute.py), [mesures](banc/resultats-pertinence-brute/mesures.csv), [observations et prédictions](banc/resultats-pertinence-brute/episodes.npz), [configuration](banc/resultats-pertinence-brute/configuration.json).
- [Code recalibrage](banc/recalibrage_pertinence.py), [mesures](banc/resultats-recalibrage-pertinence/mesures.csv), [cibles et prédictions](banc/resultats-recalibrage-pertinence/flux_predictions.npz), [configuration](banc/resultats-recalibrage-pertinence/configuration.json).
- [Code de vérification](banc/audit_pertinence.py), [calibration](banc/resultats-audit-pertinence/calibration.csv) et [sonde de rétention](banc/resultats-audit-pertinence/retention.csv).
