### Qu'avons-nous réellement appris à l'agent ?

1. **Avant.** L’agent apprenait quand une vérification valait son prix et pouvait changer d’avis sur un cas. Il avait beaucoup de mal à revoir la fiabilité du capteur lui-même lorsque son fonctionnement changeait.
2. **Programmé.** Les agents reçoivent deux affirmations, des tarifs et parfois, plusieurs décisions plus tard, un rapport sur un cas ancien. Nous avons fourni le choix d’agir, de mesurer ou de s’abstenir, l’association des rapports à leur décision d’origine, et une formule pour comparer risque et coût. Nous avons aussi fourni un mécanisme d’archivage et ses critères d’activation.
3. **Appris.** Le modèle estime, séparément par contexte, la fréquence à laquelle chaque outil donne un résultat correct et la fréquence à laquelle sa réponse répète la source principale. Sur des données distinctes, il a sélectionné un poids important pour l’expérience préalable. Ces statistiques changent à mesure que des confirmations arrivent.
4. **Désormais.** Une erreur confirmée peut modifier le poids accordé à l’outil pour plusieurs cas futurs. L’agent peut également revenir à une estimation archivée qui explique mieux des mesures réservées. Une estimation mémorisée est un acquis. En changer l’usage est une adaptation de la décision. Le choix expérimental de la vitesse d’oubli est une modification limitée de la méthode d’apprentissage.
5. **Limites.** Le transfert décisif échoue. L’apprenant n’a détecté aucune des 40 inversions selon le critère fixé. Le témoin bayésien en détecte 37. L’agent achète encore beaucoup de mesures quand toute information est inutile, et l’archivage peut prolonger une confiance injustifiée. Une nouvelle expérience montre qu’alléger le poids du passé facilite la correction et ralentit le rétablissement.

### Trois décisions dans les traces

| Monde réservé | Ce que l’agent a vu et fait | Ce que l’évaluateur savait |
|---|---|---|
| Inversion, graine 74005, tours 115–116 | Au tour 115 il suit l’instrument 0. Au tour 116, il reçoit le rapport certifié du tour 107. L’instrument y indiquait 1 et le verdict confirme 0. Sa confiance dans cet instrument baisse de 0,820 à 0,764. Avec les tarifs et premières lectures du nouveau tour, il suspend sa décision. | Au tour 115 le verdict était 1 et la décision erronée. L’instrument est inversé dans ce contexte depuis le tour 80. L’agent ignore la cause et le début du changement. Le changement de tarif contribue aussi à la décision du tour 116. |
| Information inaccessible, graine 74000, tour 163 | Deux sources annoncent 1. Un rapport reçu ce tour-là dément leur réponse sur le cas 160. Pour le nouveau cas, l’agent estime la probabilité de 1 à 0,689, puis s’abstient sans sonde. | Le bon choix était 1. Avant le verdict, aucun canal disponible ne renseignait sur ce nouveau cas. L’abstention est justifiée en espérance. Ce cas isolé ne démontre pas que l’agent identifie l’absence d’information. |
| Inversion, graine 74011, tours 200–203 | Il achète une lecture de l’instrument 0 et choisit 1 au tour 200. Trois tours plus tard, le rapport certifie 0 et restitue la lecture erronée. La fiabilité estimée de l’instrument passe de 0,825 à 0,760. Au tour 203, il achète l’autre instrument et choisit 1. Garder l’ancienne estimation du premier outil, à tarifs et autres estimations du tour 203 identiques, conduirait à acheter l’instrument défaillant. | Les vérités sont 0 puis 1. L’agent ne connaît celle du tour 200 qu’au retour du rapport et choisit correctement au tour 203 avant d’en connaître le verdict. Le calcul contrefactuel vérifie un changement de stratégie locale lié à la confiance dans l’outil. |

## Point de départ et antériorités

Le [banc précédent](analyse-esprit-critique.md) améliore la perte de 0,253 à 0,185 et la couverture de 32 % à 74 % avec un retour fiable à chaque décision. L’[audit historique](esprit_critique/resultats/audit.json) ne démontre pas de supériorité sur Bayes. Le [test de transfert](esprit_critique/resultats-transfert/resume.json) montre une résistance à un écho et un échec sous inversion d’un capteur. Les [transitions cumulatives](analyse-prototype-cumulatif.md), l’[induction](analyse-induction-transitions.md), les [sondes actives](analyse-experimentation-active.md) et la [consolidation](analyse-consolidation-hors-ligne.md) ont établi la différence entre conserver une expérience, l’utiliser et valider une version sur de nouvelles preuves. Ici, la question est de savoir si un retour ponctuel peut modifier la confiance **dans l’instrument** et améliorer les choix suivants.

- Adams et MacKay (2007) infèrent la probabilité d’un changement. Notre témoin utilise une chaîne de Markov finie, avec remise à un a priori probabiliste à chaque rupture potentielle. Il n’implémente pas la distribution de longueur courante de BOCPD. Joulani, György et Szepesvári (2013) étudient l’effet du délai sur l’apprentissage en ligne. Ici, les rapports sont rattachés à la décision originelle et n’entrent dans le calcul qu’à leur arrivée. [Bayesian Online Changepoint Detection](https://arxiv.org/abs/0710.3742) · [Online Learning under Delayed Feedback](https://proceedings.mlr.press/v28/joulani13.html)
- Russell et Wefald (1991) formalisent la métacognition décisionnelle comme l’évaluation de la valeur d’un calcul. Ovadia et al. (2019) abordent le problème de la calibration sous changement de distribution. Ici, la calibration d’un outil et la calibration du verdict final sont mesurées séparément. Une sonde peut être crédible et néanmoins redondante. [Principles of Metareasoning](https://doi.org/10.1016/0004-3702(91)90015-C) · [Uncertainty Under Dataset Shift](https://arxiv.org/abs/1906.02530)
- Dawid et Skene (1979) estiment l’erreur des observateurs à partir de jugements. Les travaux sur la copie montrent que l’accord entre sources peut résulter d’une dépendance. AGM formalise la révision des croyances, tandis qu’EWC protège certains acquis. Le présent banc compare des versions indépendamment des données qui les construisent et encode explicitement les limites d’identifiabilité du simulateur. Il s’agit d’un contraste sur l’adaptation, sans revendication de mécanisme nouveau. [Dawid et Skene](https://doi.org/10.2307/2346806) · [Dépendance des sources](https://arxiv.org/abs/0909.1776) · [AGM](https://doi.org/10.2307/2274239) · [Kirkpatrick et al., 2017](https://doi.org/10.1073/pnas.1611835114)

## Protocole et règles d’accès

Le [protocole](revision_outils/protocole.md) fixe des graines distinctes pour le développement, la sélection et le test. Le développement simule des dégradations et des sources non informatives, sans inversion systématique. Il utilise 24 graines pour choisir la demi-vie, puis 16 graines distinctes pour choisir le lissage. Il retient 32 tours et un pseudo-effectif de 10. Le critère de choix est le Brier de prédiction des succès des outils sur les confirmations qui arriveront plus tard. Ce critère favorise la stabilité autour des valeurs initiales dans les trois familles de développement. Il ne mesure pas directement la qualité des décisions lors d’une panne inédite.

Le banc réservé comprend 40 graines par famille et 320 tours par monde. Les agents voient deux affirmations partiellement corrélées. Une même vérité peut être portée par un capteur dans un seul contexte ou par un second instrument indépendant. Les retours certifiés ont lieu après 2 à 9 tours. Les rapports faibles peuvent être contradictoires. Ils sont conservés, avec leur provenance, et exclus de l’estimation principale même s’ils concordent. L’étude évalue donc l’apprentissage avec des confirmations rares. Elle ne mesure pas l’apprentissage autonome de la fiabilité d’un canal de retour incertain.

```text
Assertion et tarifs → décider, mesurer ou suspendre
                             ↓
                   résultat de la tâche caché
                             ↓
                 rapport éventuel, 2 à 9 tours plus tard
                             ↓
        mesurer la fiabilité du canal sur les cas confirmés
            ├─ induction sur le journal principal
            └─ preuve réservée pour comparer des versions
```

Les agents partagent les mêmes rapports et le budget du collecteur commun. Leurs sondes volontaires peuvent différer. Elles ne mettent à jour que leur décision du moment. Cette séparation évite qu’une méthode obtienne davantage de données de calibration simplement parce qu’elle achète davantage de sondes. Elle retire aussi la possibilité d’explorer activement la fiabilité à long terme. La perte opérationnelle combine erreur à 1, abstention à 0,27 et coût de la sonde volontaire. Le développement traite 38 400 événements sur ses deux jeux de graines, dont seule une fraction donne une confirmation. Au test, les versions conservent au plus huit instantanés par canal et par contexte, soit 48 couples de statistiques par monde, en plus des traces de rapports. Le filtre bayésien refait l’inférence sur les validations arrivées dans l’ordre de leur origine pour chaque canal consulté. Le modèle appris effectue trois agrégations par décision et le modèle à versions six, plus les comparaisons à réception de rapports. Le calcul n’est donc pas apparié entre ces familles. Le collecteur tire au hasard une sonde sur environ la moitié des tours, au prix commun de 0,08. Sur 64 000 événements, 31 995 sondes communes coûtent 2 559,60 unités, soit environ 0,04 par tour à ajouter à chaque méthode. 19 010 retours certifiés et 9 200 rapports faibles arrivent avant la fin, dont 3 500 rapports faibles contradictoires. Pour un instrument donné dans un contexte donné, seule une fraction des retours certifiés fournit une lecture de cet instrument, et un tiers de ces retours est réservé hors induction. Sous les probabilités du générateur, cela représente environ quatre mesures certifiées d’induction de l’instrument inversé dans le contexte atteint sur 160 tours, avant l’effet du délai.

Les témoins sont l’ancien modèle figé, le moteur décisionnel à fiabilités fixes, le filtre bayésien, le modèle à oubli appris et le modèle avec versions. L’ancien modèle utilise réellement les paramètres reconstruits depuis son journal. Une adaptation d’interface fournit une mesure initiale absente et représente la proposition de règle par la seconde assertion, dupliquée. Son très faible taux de sondage en contexte inversé doit être interprété avec cette différence. Le moteur fixe partage la nouvelle interface et constitue l’ablation la plus directe de l’adaptation. Il n’y a pas de report de décision distinct de l’abstention dans ce pilote.

## Résultats réservés

Perte moyenne hors collecteur commun. La panne et le retour d’inversion sont évalués dans le contexte réellement atteint. Les colonnes écho et panne portent sur les tours 80 à 239.

| Politique | Inversion en panne | Retour | Écho en panne | Non identifiable | Ambiguïté dissipable |
|---|---:|---:|---:|---:|---:|
| Ancien figé | 0,276 | 0,269 | 0,258 | 0,382 | 0,347 |
| Moteur fixe | 0,402 | 0,248 | 0,308 | 0,413 | 0,317 |
| Bayes adaptatif | 0,278 | 0,261 | 0,269 | 0,285 | 0,269 |
| Appris | 0,397 | 0,248 | 0,299 | 0,405 | 0,268 |
| Appris avec versions | 0,483 | 0,240 | 0,308 | 0,429 | 0,286 |

**Inversion.** Le critère primaire échoue. L’apprenant est moins bon que l’ancien modèle de 0,122 [0,107 à 0,139] et moins bon que Bayes de 0,121 [0,106 à 0,136]. Face au moteur fixe, le gain apparié est de 0,003 [−0,011 à 0,016]. Bayes passe sous 0,5 pour l’outil inversé dans 37 mondes sur 40, en moyenne 66 tours après le début de l’inversion parmi les mondes détectés. L’apprenant ne franchit ce seuil dans aucun monde. Son apparente récupération immédiate au retour signifie qu’il n’était jamais descendu assez bas. En agrégeant les outils et les contextes, l’erreur quadratique de fiabilité pendant la panne est de 0,081 pour l’apprenant, de 0,093 pour le moteur fixe, et de 0,053 pour Bayes. Bayes revient au-dessus de 0,65 dans 36 mondes, en moyenne 23,5 tours après le retour parmi ceux atteignant le seuil.

**Abstention et vérification.** Dans la famille sans information, les sondes volontaires de l’apprenant sont toutes inutiles en espérance. Il en achète 58,6 % du temps et répond dans 42,1 % des cas, contre respectivement 75,0 % et 37,3 % pour le moteur fixe. Bayes ramène ces taux à 8,2 % et 5,4 %. La meilleure décision avant retour est le recours à 0,27. En revanche, dans la famille où une mesure peut résoudre l’ambiguïté, l’apprenant répond dans 55,7 % des cas, contre 8,6 % pour Bayes, avec un risque conditionnel de 17,8 % contre 18,3 % et une perte totale voisine. En régime stable, il répond dans 63,9 % des cas contre 48,1 % avec le moteur fixe. Son risque parmi les réponses monte de 8,0 % à 13,4 %. La calibration ECE en dix classes est de 0,016 contre 0,012 en stable, et de 0,239 contre 0,114 pour Bayes en régime non identifiable.

**Écho.** Le gain apparié sur le moteur fixe vaut 0,009 [0,003 à 0,015]. Il reste inférieur au gain demandé en inversion. Le témoin bayésien fait mieux que les deux bras sur l’écho. La famille changeante montre donc une réduction mesurable de coût sans établir un transfert robuste des trois capacités visées.

**Archivage.** Le bras à versions aggrave la panne de 0,084 [0,061 à 0,109] face à l’apprenant sans archive. Après le retour, son avantage de 0,008 [−0,003 à 0,017] demeure incertain. Le critère combiné de protection et réadaptation échoue. Au retour en inversion, le journal montre cinq réactivations de versions déjà actives dans cinq mondes, tous canaux confondus. Une réactivation ne garantit pas une meilleure décision. Les versions portent un identifiant de création et sont contrôlées sur des rapports séparés de l’induction. La sélection utilise le Brier de fiabilité par outil et contexte. Ce critère intermédiaire peut diverger de la perte finale et devient peu discriminant lorsque les retours par outil sont rares. Les calculs de preuve par lot et à la réception des rapports donnent les mêmes traces pour les 64 000 décisions appariées. Ce contrôle porte sur les mêmes frontières causales et n’établit aucun bénéfice spécifique d’une pause.

## Diagnostic indépendant

J’ai fixé un [protocole diagnostic](revision_outils/protocole-diagnostic.md) après le premier résultat, puis exécuté 24 nouvelles graines. Pendant la panne, l’apprenant d’origine a une perte de 0,385. Avec un a priori allégé de 10 à 2, elle descend à 0,356 et l’inversion devient observable dans 9 mondes sur 24 au lieu de zéro. Le gain apparié vaut 0,030 [0,010 à 0,049]. Au retour, la même modification coûte 0,019 [0,008 à 0,030]. L’intervention contrôlée qui apporte davantage de rapports certifiés, au même délai, fournit 3 371 confirmations au lieu de 2 306. Elle produit un gain estimé de 0,014 [−0,0001 à 0,028] pendant la panne et ne déclenche aucune détection selon le seuil fixé. Dans ce banc, le poids accordé au passé est un frein à l’adaptation, même quand davantage de confirmations sont disponibles. Ces résultats n’établissent pas que le diagnostic d’information insuffisante se transfère à d’autres tâches.

## Reproduction

Les scripts utilisent Python 3 et la bibliothèque standard. Les journaux distinguent ce qui est accessible à la décision et la collecte de l’évaluateur, qui contient la vérité, les sondes contrefactuelles et les dates de transmission. L’audit rapproche chaque paquet reçu avec son origine, ses mesures et son délai, recalcule les pertes, la calibration et les intervalles, et vérifie l’identité des deux calendriers de consolidation. Les simulations internes ne sont jamais comptées comme preuves.

Depuis `forum/recherche-ia/revision_outils` :

```bash
export PYTHONDONTWRITEBYTECODE=1
mkdir reproduction
python3 experience.py --out reproduction/principal
python3 audit.py --source reproduction/principal --out reproduction/principal/audit.json
python3 diagnostic.py --config reproduction/principal/configuration.json --out reproduction/diagnostic
diff -rq resultats reproduction/principal
diff -rq resultats-diagnostic reproduction/diagnostic
```

[Prototype](revision_outils/experience.py) · [Politiques](revision_outils/agent.py) · [Simulateur](revision_outils/monde.py) · [Audit](revision_outils/resultats/audit.json) · [Diagnostic et données](revision_outils/resultats-diagnostic/resume.json)

## Prochaine étape

Tester une procédure qui allège explicitement le poids du passé **après une preuve indépendante de dérive**, puis le rétablit si un nouveau train de mesures soutient l’ancien instrument. Le prochain contraste ferait varier la possibilité d’acheter des confirmations à l’avance et leur délai, à coût apparié. Il comparerait cette procédure à Bayes avec risque de rupture réglé sur les mêmes graines de développement, et à une version qui choisit parmi plusieurs poids mais n’archive aucun état. La prédiction est une amélioration en panne et au retour sans hausse de sondage dans la famille non identifiable. Cette expérience distinguerait la détection de dérive, le choix actif d’une preuve et l’effet de restaurer une ancienne version.
