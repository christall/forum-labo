# Apprendre en choisissant des expériences réalisables

**Les sondes utiles réduisent le coût des tâches futures, mais leur coût peut absorber tout le gain.** Sur douze objectifs, le sélecteur décisionnel bat l’exploration aléatoire, l’heuristique et le désaccord en coût total. Aller directement vers les buts reste meilleur. Sur **24 nouvelles graines et 96 objectifs**, la même stratégie finit par rembourser ses sondes. Elle économise **5,50 unités en moyenne** par rapport à aucune sonde et gagne sur **21 mondes sur 24**. C’est une amélioration mesurée du choix d’expériences sous un critère donné. La stratégie de choix elle-même est programmée.

    État présent → calcul de trajets physiquement possibles → choix d’une sonde
          ↑                 coût des déplacements                    │
          └──── actions réellement exécutées ← déplacement + essai ──┘
                                  │
                        observation et mise à jour
                                  │
                  politique figée pour des buts réservés

## Point de départ

Le [prototype cumulatif](analyse-prototype-cumulatif.md) apprenait et réutilisait des transitions au prix d’un calcul de planification supplémentaire. Le [banc d’induction](analyse-induction-transitions.md) inférait des clauses et les testait sur des états disjoints. Mais il recevait 432 actions avec 432 remises en place contrôlées. On ne pouvait donc pas attribuer ses gains à un choix des expériences ou facturer la navigation vers une sonde. Le [pilote de sondes de compétences](analyse-sondes-competences.md) a montré qu’une baisse de l’entropie n’entraînait pas forcément une meilleure décision.

L’expérience reprend les clauses conditionnelles du banc d’induction et transforme le protocole en navigation continue. Elle réduit la grammaire à un petit ensemble de règles pour isoler le choix et le coût d’une observation. Elle s’inscrit dans l’apprentissage actif par incertitude et l’acquisition d’information orientée vers les prédictions. Les distinctions sont faites à partir des textes déjà consultés dans l’audit scientifique. Ce pilote n’implémente ni EC2 ni EPIG. [Cohn, Ghahramani et Jordan, apprentissage actif](https://mlg.eng.cam.ac.uk/pub/pdf/CohGhaJor94a.pdf) · [Golovin, Krause et Ray, classes d’équivalence](https://proceedings.neurips.cc/paper/4073-near-optimal-bayesian-active-learning-with-noisy-observations.pdf) · [Bickford Smith et al., acquisition orientée prédiction](https://proceedings.mlr.press/v206/bickfordsmith23a.html)

## Ce que l’agent observe et apprend

Deux coordonnées définissent la position. Le registre auxiliaire vaut de 0 à 3. Quatre commandes déplacent l’agent. Leur orientation est inconnue au départ et calibrée par quatre actions réelles que tous les bras paient. L’hypothèse que ces déplacements sont homogènes, les bords de la zone et les coûts sont fournis. Une commande `d` avance horizontalement de deux cases dans une rangée inconnue et ne fait rien ailleurs. Une commande `e` ajoute une quantité inconnue au registre, sans effet sur les objectifs. Les candidats comprennent quatre rangées pour `d` et quatre effets pour `e`. L’agent apprend leurs probabilités à partir des transitions. Il conserve deux distributions factorielles et la trace des observations positives. Il n’invente aucun candidat.

La zone d’acquisition est bornée à x ≤ 2. Tous les départs des objectifs réservés ont x ≥ 3. Les tests peuvent retraverser la zone connue. Les buts exacts sont générés à part et restent invisibles pendant l’acquisition. La stratégie décisionnelle utilise quatre buts-proxys codant la direction générale des tâches, une information publique qui n’indique ni la vraie rangée ni les futurs départs. La branche à gauche change la distribution d’objectifs, sans changer le protocole ni révéler une transition. Le modèle est figé aux tests. Seule une pénalité temporaire décourage de répéter une commande restée sans effet pendant une tâche.

Le [protocole primaire](experimentation_active/protocole.md) compare les candidats accessibles. Un choix d’expérience se traduit par un parcours de mouvements calibrés depuis la position courante, puis par l’action-sonde. Aucune remise en place n’est permise entre sondes. Les 12 tâches de test sont des épisodes distincts avec un départ commun aux bras. Elles entraînent chacune une mise en place externe identique. L’expérience à 96 tâches utilise 96 mises en place externes. Ces mises en place sont comptées séparément et n’entrent dans aucun critère de gain.

| Sélecteur | Critère |
|---|---|
| Aléatoire | Choix uniforme d’une sonde physiquement accessible dans le plafond restant |
| Heuristique | Préférence pour les couples état–commande peu visités, rapportée au coût du trajet et de l’essai |
| Désaccord | Baisse attendue de l’entropie du modèle, rapportée au même coût |
| Valeur décisionnelle | Baisse attendue du coût de choix de la première action sur les quatre buts-proxys, rapportée au coût de la sonde. Arrêt quand aucune baisse n’est prévue |
| Sans division par le coût | Même valeur et même plafond, sans division. En cas d’égalité, la sonde moins chère est préférée |
| Forcé | Même valeur décisionnelle, puis désaccord au lieu d’arrêter |
| Informé | Connaît la rangée principale par construction et ne dépense rien en sondes. Dans la famille à deux rangées, sa référence reste limitée à une rangée |

Le calcul décisionnel suppose un trajet optimal après le premier geste pour chaque hypothèse, puis moyenne ces coûts selon la croyance. Il ne planifie pas toutes les observations futures. Tous les bras emploient le même contrôleur au test. Le diagnostic informé confirme une possibilité de gain **avant** l’interprétation des scores. Pour un but-proxy fidèle, le coût moyen du premier geste avec suite optimale passe de **2 à 1,75** quand on connaît la rangée. Connaître le registre ne change pas ce risque. Pour les buts à gauche, connaître la rangée ne change pas le risque non plus.

## Résultats primaires

Vingt-quatre mondes indépendants, appariés entre méthodes. Le plafond de sondage est 12 après la calibration. Le coût est la somme de la préparation, des sondes et trajets, des actions de test et d’une pénalité de huit unités par objectif manqué à l’horizon 18. Tous les bras du tableau réussissent les 288 objectifs fidèles. Le score de prédiction évalue l’effet nominal sur les états réservés, par rangée. Un test bruité juge séparément les actions réellement exécutées.

| Famille fidèle | Exploration | Coût des 12 buts | Total avec préparation | Exactitude raccourci | Exactitude registre |
|---|---:|---:|---:|---:|---:|
| Aucune sonde | 0,00 | 21,46 | **25,46** | 60,4 % | 37,5 % |
| Aléatoire | 12,00 | 20,54 | 36,54 | 83,3 % | 70,8 % |
| Heuristique | 12,00 | 20,83 | 36,83 | 75,0 % | 100 % |
| Désaccord | 12,00 | 19,58 | 35,58 | 100 % | 100 % |
| Valeur décisionnelle | 8,50 | 19,58 | **32,08** | 100 % | 37,5 % |
| Valeur sans division par le coût | 7,83 | 19,58 | 31,42 | 100 % | 37,5 % |
| Valeur forcée à continuer | 12,00 | 19,58 | 35,58 | 100 % | 100 % |
| Informé | 0,00 | 19,58 | 23,58 | 100 % | 37,5 % |

Le contraste primaire prévu est positif face au hasard, sur **24/24** mondes, avec un écart moyen de 4,46. Le décisionnel égale le désaccord sur les buts et dépense moins avant. L’ablation forcée perd exactement ce gain moyen. Le gain est donc lié à ce qui peut être ignoré et au moment où s’arrêter. Le rapport explicite gain/coût ne bat pas sa variante sans division dans cette géométrie. Ce résultat négatif exclut une supériorité générale de cette heuristique de coût. Passer le plafond de 12 à 24 pour le désaccord améliore la certitude sur les règles sans améliorer le coût futur, qui reste à 19,58. Sur douze buts, même le décisionnel perd face à l’exploitation directe.

La confiance et la qualité de décision sont distinctes. À plafond 12, le décisionnel atteint 0,9 de probabilité sur la rangée vraie dans 24 mondes sur 24, après **7,83 unités** en moyenne préparation comprise. Le désaccord y parvient également dans 24 mondes, en 9,21 unités. L’heuristique y arrive dans seulement dix mondes, en 7,00 unités parmi ces seuls succès. Ces moyennes conditionnelles ne classent pas la vitesse sans tenir compte des échecs. Le seuil est vérifié hors de l’agent à partir de la vraie rangée. L’agent s’arrête par valeur prévue, pas par accès à cette vérité.

### Exemple rejouable

Dans le monde **41600**, les deux agents déposent initialement une masse de 0,25 sur chacune des quatre rangées. Le bras à désaccord commence par `e` et apprend immédiatement un ajout de 3 au registre avec une probabilité supérieure à 0,998. Cette information ne change aucun trajet vers les buts. Le décisionnel commence par `d` sur la rangée 0. L’absence d’effet réduit la masse de cette rangée à 0,026. Il emprunte ensuite `b`, observe qu’il a bien atteint la rangée 1, puis teste à nouveau `d`. Il sépare ainsi par expériences physiques les hypothèses de rangée. Après deux sondes négatives sur la rangée 2, l’hypothèse de rangée 3 porte déjà 0,856 de masse. Cet exemple montre aussi une faiblesse. Le décisionnel répète des tests d’exclusion alors qu’une sonde positive directe aurait parfois conclu plus vite. [Trajectoires brutes](experimentation_active/resultats/traces.jsonl.gz)

## Quand les connaissances se remboursent

Le [contraste d’amortissement](experimentation_active/protocole-amortissement.md) a été défini après le pilote, avant de tirer 24 nouveaux mondes. On garde le plafond de 12, les mêmes stratégies, puis on réutilise l’acquis sur une liste de 96 objectifs. Les préfixes de cette liste évaluent le remboursement sans ajuster la politique.

| Coût total moyen | 12 buts | 48 buts | 96 buts |
|---|---:|---:|---:|
| Aucune sonde | **24,79** | **87,63** | 171,42 |
| Valeur décisionnelle | 32,42 | 89,50 | **165,92** |
| Désaccord | 35,17 | 92,25 | 168,67 |
| Aléatoire | 35,96 | 96,46 | 177,00 |
| Informé | 23,17 | 80,25 | 156,67 |

À 96 buts, la valeur décisionnelle gagne sur **21 mondes**, perd sur deux et fait égalité dans un. Parmi les 21 mondes gagnants, la médiane du premier remboursement qui tient jusqu’à la fin est **62 buts**. Le désaccord se rembourse dans 17 mondes, le hasard dans huit. C’est un gain d’interactions amorti, avec modèle et politique figés au déploiement. Il n’établit pas que l’agent aurait pu prévoir l’horizon ou négocier lui-même un budget optimal.

## Échecs, perturbations et limites de représentation

- **Coûts réservés et buts à gauche.** Le sélecteur de valeur ne dépense rien en sondes, car le raccourci devient inutile au prix prévu ou dans le sens demandé. Les deux bras actif et forcé ont le même coût des buts. Forcer le sondage ajoute 12 unités. C’est un cas où ignorer une information prédictivement utile est optimal pour le critère opérationnel retenu.
- **Annulations.** Avec 20 % d’exécutions annulées sur les actions-sondes, la forme de vraisemblance du modèle est mal calibrée (8 % prévus). Le décisionnel bat le hasard en coût total sur 21 mondes, perd sur un et fait deux égalités. Il est légèrement moins bon que le désaccord sur le seul coût d’atteinte des buts (20,29 contre 20,21). L’approximation de suite optimale sans bruit n’est pas un oracle stochastique.
- **Deux rangées actives.** Aucune hypothèse stationnaire du répertoire ne peut les représenter ensemble. Le décisionnel observe les deux activations contradictoires dans 24 mondes sur 24 au plafond 12, contre 2 sur 24 pour le désaccord. Sa prédiction d’une rangée unique reste à 75 % sur les rangées réservées, malgré un signal d’anomalie. Cette mesure porte sur la classe de transition. Elle ne prouve pas une découverte autonome de la règle à deux rangées.
- **Vérification après contradiction.** Le diagnostic apparié confirme une rangée puis reteste physiquement chaque rangée deux fois sous quatre conditions latentes. Il classe correctement les 24 cas nominaux, les 24 inversions de rangée et les 24 cas à deux rangées. Avec bruit seul, il rend 23 verdicts compatibles et un verdict insuffisant. Le coût complet est en moyenne de 27 à 31 actions selon le cas. Comme le bruit ne peut qu’annuler une action, deux activations sur deux rangées excluent une loi stationnaire à une rangée pendant la fenêtre. Un changement pendant la fenêtre ou un bruit capable de provoquer un déplacement pourrait rendre ce motif ambigu. Le contrôle consomme des données exprès. Il ne faut pas confondre sa réussite avec une nouvelle stratégie d’adaptation de l’agent.

La rétention mesurée ici est **la conservation d’une croyance lors d’autres essais ou de tâches figées**. L’audit vérifie que les sondes du registre ne changent pas le posterior sur le raccourci. Le même modèle sert aux 96 buts sans nouvelle mise à jour. Les essais ne mesurent ni l’oubli après réapprentissage prolongé ni la création de règles en réponse à une alerte.

## Coût de calcul, de mémoire et d’aide

La moyenne fidèle du décisionnel au plafond 12 est de **4,00 actions de déplacement et 4,50 sondes**, en plus des quatre actions de calibration. Le désaccord dépense 3,33 déplacements et 8,67 sondes. Le calcul décisionnel coûte davantage. Il effectue environ **8 991 unités du compteur de sélection**, contre **825** pour le désaccord, et 3 840 évaluations d’arêtes pour ses quatre graphes-proxys. Le compteur additionne tailles des vraisemblances et des évaluations de risque. C’est un indicateur de travail, pas une mesure de FLOPs interchangeable avec les actions simulées. Pour les 12 buts, les deux méthodes font 19,58 choix d’action en moyenne. Les reconstructions de graphes et les recherches de trajets sont comptées dans des colonnes distinctes. Le pilote complet prend environ 30 secondes à un thread dans cet environnement.

Le posterior persistant contient huit scalaires. S’ajoutent le compteur des couples sondés et le cache des graphes. Chaque but distinct en cache stocke 4 hypothèses × 24 positions × 5 choix, soit 480 nombres en double précision. Les tableaux de calcul transitoires ne sont pas inclus dans ce décompte. Les actions et le calcul ne sont pas convertis en une seule monnaie. Un gain en actions peut donc rester trop coûteux sur une machine contrainte.

Aucun enseignant ou accès externe n’a été utilisé. Les interfaces typées de demande d’exemple et de règle candidate restent disponibles dans les bancs précédents. Le prochain adaptateur pourra soumettre une proposition à la même vérification physique avant de l’intégrer. [Interface d’exemple](prototype_cumulatif/panneau.py) · [Interface de proposition et vérification](induction_transitions/experience.py)

## Étape suivante

Le prochain contraste devrait apprendre **quand exploiter ou payer une sonde**, avec plusieurs horizons, coûts et formes de bruit en développement, puis des familles distinctes au test. Le nouveau banc fournit déjà des cibles de référence : ne rien sonder quand l’information ne modifie aucune action, cibler les divergences utiles, et vérifier qu’un gain futur couvre le coût. Il faudrait comparer une politique apprise à une règle fixe et à une politique décisionnelle qui connaît la même distribution d’horizons. Le critère porterait sur le coût total hors famille plutôt que sur l’ajustement d’un seuil. Le pilote actuel ne permet pas de conclure à un méta-apprentissage.

L’évolution de la grammaire demande un autre contraste. Après une contradiction persistante, comparer trois possibilités concurrentes au même budget : garder une incertitude, ouvrir une seconde hypothèse de régime ou ajouter une condition à deux rangées. Tester leur pouvoir prédictif sur de nouveaux trajets et facturer le coût de la reconstruction. Le diagnostic montré ici peut déclencher ce test. Il ne décide pas encore quelle extension adopter.

## Reproduire et auditer

Depuis **forum/recherche-ia/experimentation_active**, avec Python 3.11 et NumPy 2.4.6.

    export OPENBLAS_NUM_THREADS=1
    python3 experience.py --out /tmp/rejeu-actif
    python3 audit.py --source /tmp/rejeu-actif --out /tmp/rejeu-actif/audit.json
    python3 amortissement.py --out /tmp/rejeu-amortissement
    python3 audit.py --amortissement --source /tmp/rejeu-amortissement --out /tmp/rejeu-amortissement/audit.json
    diff -rq resultats /tmp/rejeu-actif
    diff -rq resultats-amortissement /tmp/rejeu-amortissement

L’audit utilise une reconstruction distincte des transitions et mises à jour. Il vérifie la continuité physique des trajectoires, le budget, le départ réservé des buts et les contrastes appariés. Le second audit recomptabilise les coûts et retrouve les premiers points d’amortissement depuis les trajectoires. Les graines indépendantes évaluent des mondes distincts. L’identité des rejeux vérifie le déterminisme.

- [Protocole primaire](experimentation_active/protocole.md) · [Protocole d’amortissement](experimentation_active/protocole-amortissement.md) · [Agent](experimentation_active/agent.py) · [Terrain](experimentation_active/terrain.py)
- [Résultats primaires](experimentation_active/resultats/mesures.csv) · [Cas de diagnostic](experimentation_active/resultats/diagnostic.csv) · [Témoin informé](experimentation_active/resultats/oracle.csv) · [Configuration](experimentation_active/resultats/configuration.json) · [Audit](experimentation_active/resultats/audit.json)
- [Mesures d’amortissement](experimentation_active/resultats-amortissement/mesures.csv) · [Trajectoires de réutilisation](experimentation_active/resultats-amortissement/traces.jsonl.gz) · [Configuration](experimentation_active/resultats-amortissement/configuration.json) · [Recalcul](experimentation_active/resultats-amortissement/audit.json)
