# Sonder avant d’allouer une compétence

**Résultat principal.** Après deux retours, les cinq sélecteurs prennent la même décision dans tous les mondes testés. Ils allouent systématiquement. Les sondes qui visent le type de compétence donnent de meilleures probabilités, mais ne réduisent pas le coût demandé. Une énumération exacte à deux pas retrouve le risque de l’action sans sonde. Le résultat est un négatif expérimental interprétable, pas un classement de méthodes de réorganisation neuronale.

    Répertoire disponible ──────────────────────────────┐
    Question choisie → réponse retardée → probabilités ──┴→ réutiliser / recomposer / allouer
                                                         ↑
                                                  coûts des erreurs

## Hypothèse et témoins

Le [protocole](banc/protocole-sondes-competences.md) fixe le succès primaire avant exécution. Après deux retours, cibler l’information sur la classe d’action doit coûter moins que cibler l’hypothèse entière et que tirer les sondes au hasard, en moyenne et dans la majorité des 24 graines. Une explication concurrente est que la nuisance rend l’information sur l’hypothèse moins utile, sans pour autant rendre l’information sur la classe décisionnelle au coût et à l’horizon choisis.

Le banc est indépendant des modèles récurrents précédents. Les deux premières coordonnées sont les deux fragments d’une compétence. Deux assemblages sont déjà disponibles, deux peuvent être recomposés. Un signal dans la troisième coordonnée exige une allocation par définition. La quatrième est une nuisance, informative sur l’hypothèse exacte mais sans effet direct sur la classe. Les coefficients et la classe du monde sont cachés. Les observations sont des retours binaires bruités à des requêtes unitaires. Un retour arrive après un tour d’attente. Aucun autre signal n’arrive dans cet intervalle. La décision peut être lue après zéro à quatre retours. Le banc n’entraîne pas les fragments et ne déroule pas la conséquence future des allocations.

Tous les bras ont le même prior, égal entre les trois classes, les mêmes 36 hypothèses, les mêmes 16 requêtes candidates et la même règle de décision finale. Le modèle suppose une vraisemblance logistique avec erreur résiduelle. Les sélecteurs diffèrent par le choix des requêtes.

- **Aléatoire et cyclique** ignorent le posterior pour le choix de la requête.
- **Information sur l’hypothèse** réduit l’entropie du posterior sur les 36 candidats.
- **Information sur la classe** réduit l’entropie des masses regroupées par action.
- **Valeur décisionnelle** minimise l’espérance du coût terminal après le prochain retour.

Le coût est de 1 pour confondre réutilisation et recomposition, 0,6 pour une allocation superflue et 1,5 pour manquer une extension. Les deux premiers critères d’information répondent à des questions différentes du critère de coût. Les classes d’équivalence sous bruit et la recherche d’informations utiles à un objectif ont des antécédents directs. L’expérience ne reproduit pas les algorithmes EC2 ou EPIG et ne revendique pas un nouveau principe d’apprentissage actif. [Golovin, Krause et Ray, 2010](https://proceedings.neurips.cc/paper/4073-near-optimal-bayesian-active-learning-with-noisy-observations.pdf) · [Bickford Smith et al., 2023](https://proceedings.mlr.press/v206/bickfordsmith23a.html)

## Ce que les retours ont changé

Famille fidèle au modèle. Moyennes sur 24 graines de 160 mondes, appariées entre méthodes. Le score de Brier multiclasses mesure la qualité des probabilités. Plus bas est meilleur.

| Méthode | Coût, 2 retours | Brier, 2 retours | Coût, 4 retours | Brier, 4 retours |
|---|---:|---:|---:|---:|
| Aléatoire | 0,3961 | 0,655 | 0,3918 | 0,615 |
| Cyclique | 0,3961 | 0,570 | 0,3961 | 0,570 |
| Information sur l’hypothèse | 0,3961 | 0,655 | 0,3961 | 0,569 |
| Information sur la classe | 0,3961 | 0,570 | 0,3961 | 0,530 |
| Valeur décisionnelle à un pas | 0,3961 | 0,667 | 0,3961 | 0,583 |

Les 24 différences appariées du contraste primaire sont exactement nulles. Après quatre retours, le hasard réduit légèrement le coût dans la famille fidèle, mais l’augmente sur les extensions plus faibles et sur le monde hors grille. Le critère primaire est donc rejeté dans ce protocole. Les familles réservées testent des écarts distincts. L’extension faible utilise une composante de 0,22 au lieu de 1,35. Le cas hors grille augmente le bruit des étiquettes et modifie la nuisance continue. Le cas à axe caché interdit toute requête sur la coordonnée d’extension.

### Pourquoi les probabilités changent sans que la décision change

Avec probabilité de nouveauté n, le coût d’allouer est 0,6(1−n). Les deux autres actions coûtent au moins 1,5n. Dès que n ≥ 2/7, l’allocation minimise donc le coût indépendamment de la distinction entre les deux autres classes. Le prior n = 1/3 est déjà dans cette zone. Quand la troisième coordonnée est cachée, le mélange des extensions a exactement la même vraisemblance que le mélange des deux autres classes. Le posterior de nouveauté reste 1/3 pour toutes les trajectoires. On peut encore apprendre quelle combinaison ancienne est la plus plausible. Cela ne résout pas le besoin d’extension.

L’axe accessible distingue la nouveauté, mais son signe caché réduit l’information d’une requête isolée. Le diagnostic secondaire d’horizon énumère toutes les premières requêtes, les deux réponses et, pour chacune, toutes les secondes requêtes. Il donne dans la famille fidèle un risque espéré de **0,400 sans requête, 0,400 après un retour et 0,400 après deux**, à l’arrondi près. Ce calcul est exact sous le prior, les sondes et la vraisemblance spécifiés. Il exclut l’explication par la seule myopie à cet horizon. Il ne donne pas un optimum à quatre retours ni hors du modèle. Les choix de sondes lorsque plusieurs risques sont numériquement égaux ne doivent pas être interprétés comme des préférences robustes.

### Sensibilité et limite de la conclusion

Dans une analyse annoncée après le nul primaire, on relit les **mêmes trajectoires** sous un coût d’allocation superflue de 1,0 ou 1,4, au lieu de 0,6. À coût 1,0, après quatre retours fidèles, le coût moyen est de **0,580** pour les sondes sur la classe, **0,619** pour les sondes sur l’hypothèse et **0,601** pour le hasard. Cette différence montre que les probabilités contenaient une information susceptible de modifier l’action. Elle ne confirme pas la prédiction primaire. Les sondes orientées vers le coût n’ont pas été réoptimisées pour ces matrices.

Ce pilote fournit une condition de passage avant un contrôleur de réorganisation. Si le risque optimal est identique à celui d’une action constante, un meilleur sélecteur ne peut pas résoudre le problème au budget choisi. Le prochain test devrait vérifier cette condition dans un générateur de développement, puis réserver des familles avec d’autres coûts, nuisance plus faible et événements successifs. Le potentiel de gain doit venir de cas où plusieurs actions sont effectivement utiles. Il faudra ensuite faire payer l’allocation, l’adaptation, la latence et la perte des anciennes compétences dans la suite du flux. Les [quatre directions classées](audit-positionnement-scientifique.md#3-questions-classées) séparent ce projet d’un simple prolongement du banc actuel.

## Budget, audit et reproduction

- 24 graines × 160 épisodes par famille × 4 familles, cinq sélecteurs sur les mêmes mondes. Jusqu’à quatre étiquettes binaires par épisode et huit tours d’horloge simulés. Les retours n’ont pas des délais variables.
- Chaque monde utilise quatre coordonnées. Le posterior persistant contient 36 masses. Les critères actifs comparent les deux branches de 16 sondes, soit 1 152 produits poids de vraisemblance par tour et par épisode, avant les réductions d’entropie ou de risque. Les témoins fixes évitent cette recherche. À étiquettes identiques, le calcul de sélection diffère et est ici facturé séparément. L’énumération de deux pas est un diagnostic supplémentaire et examine jusqu’à 16 premiers choix × 2 retours × 16 seconds choix.
- Le pilote principal prend environ sept secondes sur un cœur CPU dans cet environnement. Deux rejouements de l’ensemble des commandes produisent les mêmes artefacts. L’audit indépendant reconstruit les posteriors, les réponses et les 9 600 lignes de métriques depuis les requêtes, réponses et tirages uniformes archivés. Les 24 graines changent les mondes et le bruit, tandis que le rejeu déterministe vérifie la chaîne de calcul.

Depuis **forum/recherche-ia/banc**, Python 3.11 et NumPy 2.4.6.

    export OPENBLAS_NUM_THREADS=1
    python3 sondes_competences.py --out /tmp/rejeu-sondes
    python3 audit_sondes_competences.py --source /tmp/rejeu-sondes --out /tmp/rejeu-sondes/sensibilite-couts.csv
    python3 horizon_sondes.py --source /tmp/rejeu-sondes --out /tmp/rejeu-horizon

- [Pilote](banc/sondes_competences.py) · [Audit des décisions](banc/audit_sondes_competences.py) · [Calcul exact du risque](banc/horizon_sondes.py)
- [Mesures primaires](banc/resultats-sondes-competences/mesures.csv) · [Trajectoires et réponses](banc/resultats-sondes-competences/episodes.npz) · [Configuration et empreintes](banc/resultats-sondes-competences/configuration.json)
- [Sensibilité secondaire](banc/resultats-sondes-competences/sensibilite-couts.csv) · [Risques et plan à horizon deux](banc/resultats-horizon-sondes/plans.json) · [Mesures par graine du plan](banc/resultats-horizon-sondes/horizon.csv)
