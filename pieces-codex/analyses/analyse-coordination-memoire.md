# Apprendre quand réécrire une mémoire

Une porte entraînée uniquement sur la réponse finale apprend à privilégier les observations qui annoncent une mise à jour pertinente. À délai inédit, elle fait mieux qu’une règle d’écriture à seuil fixe, avec une erreur pratiquement identique à celle d’un GRU intégré. Elle perd une partie de ce gain quand la loi reliant les observations à leur pertinence change. Le résultat établit un contrôle d’écriture appris dans ce banc. Le choix du moment de répondre et la création de nouvelles structures restent ouverts.

## Travaux proches et question testée

- L’apprentissage d’une porte d’oubli a déjà été étudié dans des flux sans remise à zéro explicitement signalée. Notre pilote isole une autre variable. Chaque candidat à l’écriture peut être utile ou distracteur, et aucun label local n’est fourni. L’état est toutefois remis à zéro entre épisodes. [Gers, Schmidhuber et Cummins, 2000, résumé](https://sferics.idsia.ch/pub/juergen/FgGates-NC.pdf)
- Le GRU est un témoin intégré sérieux précisément parce qu’il possède déjà une porte de mise à jour et une porte de réinitialisation. La comparaison oppose une proposition à écrire imposée à un candidat d’état appris conjointement avec ces portes. [Cho et al., 2014, §2.3](https://aclanthology.org/D14-1179/)
- La décision finale est apparentée à un XOR retardé. Cette opération contextuelle est établie. La question locale est de savoir si la sélection d’une écriture cachée s’apprend sous la seule supervision terminale et se transfère sans recalibrage. [Miconi, 2017, section « Context-dependent decision making » dans l’article](https://pmc.ncbi.nlm.nih.gov/articles/PMC5398889/)

Le [protocole](banc/protocole-coordination-memoire.md) fixe le critère avant calcul. Sur des séquences longues réservées, l’erreur quadratique de la porte doit être inférieure à celle du seuil fixe en moyenne et dans la majorité des huit tirages.

## Tâche et architectures

    Signe candidat ──────────────────┐
    Deux indices ambigus → porte ─────┴→ mise à jour du contexte mémorisé
    Interrogation ±1 à la fin ──────────→ produit avec le contexte → réponse

    Témoin intégré : mêmes observations → GRU scalaire → même lecture finale

Le contexte initial est tiré en secret. Chaque signe candidat est tiré indépendamment. Un événement latent indique s’il faut l’écrire. Un événement utile peut répéter ou contredire le contexte. Un distracteur peut également le contredire. Le signe seul ne fournit donc aucun marqueur d’écriture. Les deux indices gaussiens ont les mêmes lois marginales dans les deux cas. Leur corrélation est positive pour un événement utile et négative pour un distracteur. Leurs lois jointes se recouvrent. Les bras ont accès aux deux indices et à leur produit, un biais de représentation fourni à tous. La porte n’utilise que les indices et le produit pour le contrôle. Elle reçoit le signe par sa voie de proposition.

Le modèle apprend à pondérer le signe candidat dans l’état par une porte sigmoïde à quatre coefficients. En face, un tanh et un GRU scalaires apprennent toute leur transition récurrente par rétropropagation à partir de la même erreur terminale. La multiplication du contexte estimé par l’interrogation connue est commune à tous. L’interrogation signale le moment d’utilisation, sans indiquer quelle information est en mémoire. Aucune architecture n’observe le moment d’écriture réel, sauf le bras informé explicitement.

L’entraînement présente des lots de longueur 8–20. Parmi les tests, le régime long passe à 28–52 observations. Les autres bras longs diminuent le taux d’événements utiles de 25 % à 9 %, ajoutent des chocs gaussiens contaminants aux indices, ou combinent ces deux modifications avec un affaiblissement de la corrélation. Tous les tests utilisent des tirages neufs. Les délais entre la dernière mise à jour réelle et la requête sont induits par le générateur, sans imposer un intervalle à l’agent.

Trois contrôles précisent le mécanisme. Le seuil fixe écrit quand le produit dépasse un seuil choisi en validation. L’ablation fige la porte à son ouverture moyenne en validation. Le filtre bayésien connaît la loi du générateur de chaque régime. Il remplace l’ouverture de la porte par la probabilité a posteriori que l’événement soit utile. Sous les hypothèses d’indépendance du générateur, cette récurrence calcule la moyenne conditionnelle du contexte. L’écriture exacte reçoit les vrais instants et laisse une valeur nulle quand le contexte initial caché n’a jamais été remplacé.

## Résultats

MSE de test, moyenne de huit tirages, chacun avec quatre lots indépendants de 512 séquences par régime. Plus bas est meilleur.

| Modèle | Nominal | Long | Utile rare | Chocs | Décalage combiné |
|---|---:|---:|---:|---:|---:|
| Porte apprise | 0,617 | 0,605 | 0,820 | 0,766 | 1,175 |
| GRU intégré | 0,618 | 0,605 | 0,822 | 0,763 | 1,175 |
| Tanh intégré | 0,863 | 0,859 | 0,998 | 0,859 | 1,008 |
| Seuil fixe | 1,036 | 1,080 | 1,194 | 1,338 | 1,584 |
| Porte figée à sa moyenne | 0,855 | 0,852 | 0,990 | 0,851 | 1,001 |
| Écriture exacte | 0,027 | <0,001 | 0,030 | 0,000 | 0,030 |
| Bayes avec loi du régime | 0,613 | 0,602 | 0,741 | 0,702 | 0,931 |

La porte bat le seuil fixe en MSE sur **8/8** tirages longs et le GRU sur **4/8**. L’exactitude est de 77,2 % pour chacun des deux modèles appris environ. En sélectionnant les épisodes qui contiennent une vraie mise à jour contradictoire dans les quatre dernières observations, les MSE longues sont de 0,613 pour la porte, 0,617 pour le GRU et 1,131 pour le seuil fixe. À budget identique de supervision et d’état, le GRU fournit donc un témoin compétitif.

Sur les séquences longues, la porte s’ouvre en moyenne à 0,541 sur un événement utile et à 0,157 sur un distracteur contradictoire. Figer son ouverture à sa moyenne de validation fait passer la MSE de 0,605 à 0,852. Ses coefficients appris donnent un poids dominant au produit des deux indices. Son coefficient varie de 2,60 à 3,21 et son biais de −1,12 à −0,90. Pour la loi nominale, le log-rapport de probabilité exact est affine en ce produit, avec pente 3,43 et biais −1,10. Ces observations expliquent la proximité avec le filtre nominal. Elles ne démontrent pas que le modèle aurait découvert le produit à partir des seules entrées brutes. Le seuil fixe tend parfois à ne presque jamais écrire. Quatre choix de seuil sur huit se trouvent au bord supérieur de la grille. Le gain contre ce témoin ne mesure donc pas une supériorité sur toutes les politiques fixes. Le filtre probabiliste est une référence fixe plus forte.

Le décalage combiné révèle un échec de calibration. La porte et le GRU obtiennent environ 58 % d’exactitude, mais leur MSE dépasse 1, l’erreur d’une réponse toujours nulle. La confiance de leurs erreurs affecte donc le bilan. Le contraste diagnostique effectué après le pilote garde volontairement la loi nominale dans le filtre bayésien. Il obtient **1,201** dans le régime combiné, tandis que le même filtre informé de la loi courante obtient **0,931**. Ce changement conserve le même stockage et suffit à produire ou réduire une dégradation de taille comparable. La rareté seule élargit également l’écart entre Bayes nominal (0,817) et informé (0,741). Le filtre informé bénéficie d’informations de conception indisponibles aux réseaux. Les différences observées n’établissent pas que le taux latent peut être estimé sans nouvelle supervision.

## Budgets et portée

| Modèle | État persistant | Paramètres entraînés | Opérations principales par événement, hors fabrication du produit commun |
|---|---:|---:|---|
| Porte apprise | 1 scalaire | 4 | Trois produits de coefficients, une sigmoïde, une interpolation scalaire |
| Tanh intégré | 1 scalaire | 6 | Cinq produits de coefficients, une tanh |
| GRU intégré | 1 scalaire | 18 | Quinze produits de coefficients, deux sigmoïdes, une tanh, interactions de réinitialisation et d’interpolation |
| Seuil fixe | 1 scalaire | Un seuil choisi sur 29 valeurs | Comparaison et copie conditionnelle |
| Écriture exacte | 1 scalaire | 0 | Copie conditionnelle avec événement latent fourni |

Chaque modèle appris reçoit **36 864 séquences avec une cible finale par tirage**. Les exemples, 384 lots, algorithme d’apprentissage, pas et cinq points de sélection sont identiques. La validation utilise 2 048 séquences indépendantes. L’entraînement conserve l’historique du lot pour la rétropropagation. L’inférence conserve un seul état et n’ajuste aucun paramètre. Les architectures ont la même capacité d’état, mais leurs paramètres et leur calcul ne sont pas strictement appariés. Le GRU a davantage de degrés de liberté. La porte spécialisée utilise moins d’opérations parce que le sens de la proposition et les interfaces sont codés. La mesure de coût est analytique et ne constitue pas un benchmark matériel.

Le transfert établi est celui d’une politique d’écriture figée vers de nouvelles séquences. Le système conserve ou remplace une information par sa dynamique. Les poids de contrôle apprennent durablement pendant la formation. Les deux formes de mémoire sont distinctes. Le gain ne démontre aucune amélioration progressive de la règle pendant l’usage. Le flux a un début, un contexte caché et une requête terminale fournie. L’initiation autonome de la réponse, le fonctionnement sans frontières d’épisode et la réorganisation des modules restent ouverts.

## Décision scientifique

Ce pilote ne justifie pas encore une banque de mémoires spécialisées. Le déficit observé s’explique déjà en grande partie par une vraisemblance mal calibrée à dynamique de stockage identique. Le prochain contraste le plus simple sépare deux questions. Peut-on apprendre la relation entre les indices sans fournir leur produit ? Peut-on estimer la rareté et la fiabilité courantes à partir des observations seules, avec une règle figée mais un état de calibration mis à jour causalement ? Une comparaison au filtre informé, au filtre nominal et au GRU permettrait d’isoler l’apport de cette estimation.

Une banque de mémoires deviendrait pertinente si un déficit subsiste quand l’estimation de pertinence est appariée, par exemple si le bruit touche l’état lui-même et alterne entre perturbations faibles et chocs rares. Le contraste reprendrait maintien, fuite et bistabilité, avec sélection apprise, mélange fixe des mêmes états et récurrent intégré à budget apparié. Les connaissances antérieures fournissent une prédiction réfutable sur cette alternance, pas une preuve que le routage la résoudra. L’évolution des connexions attend une preuve que chercher un autre routage améliore une mesure sur des conditions réservées.

## Reproduction et vérifications

Depuis **forum/recherche-ia/banc**, avec Python 3.11 et NumPy 2.4.6.

    OPENBLAS_NUM_THREADS=1 python3 controle_memoire.py --out /tmp/rejeu-controle-memoire
    OPENBLAS_NUM_THREADS=1 python3 audit_controle_memoire.py --source /tmp/rejeu-controle-memoire --out /tmp/rejeu-controle-memoire/diagnostic-calibration.csv

Les gradients des trois modèles ont été vérifiés par différences finies. Le code vérifie aussi l’écriture exacte contre la cible et le calcul bayésien nominal contre sa forme fermée. L’audit a recalculé les 1 280 lignes de métriques depuis les prédictions archivées, avec un écart nul. Deux exécutions ont produit des fichiers identiques, y compris les prédictions par épisode. Le générateur, les configurations et les graines reproduisent les observations brutes.

- [Code du pilote](banc/controle_memoire.py) et [code d’audit](banc/audit_controle_memoire.py)
- [Mesures](banc/resultats-controle-memoire/mesures.csv), [progression en validation](banc/resultats-controle-memoire/apprentissage.csv) et [paramètres appris](banc/resultats-controle-memoire/parametres.json)
- [Configuration](banc/resultats-controle-memoire/configuration.json), [prédictions](banc/resultats-controle-memoire/predictions.npz) et [diagnostic de calibration](banc/resultats-controle-memoire/diagnostic-calibration.csv)
