# Des transitions observées à des règles réutilisables

**Résultat.** Un agent a inféré des règles conditionnelles à partir de ses observations, puis a utilisé ces règles pour atteindre des objectifs depuis des états entièrement réservés. Dans la famille conditionnelle, il réussit **144/144** objectifs contre **133/144** avec la table jointe, à acquisition identique. Un arbre glouton fait aussi bien dans cette famille et fait mieux lorsque les valeurs sont recodées. Le gain vient de la représentation des transitions. Sa portée dépend de la grammaire disponible.

    État observé + commande + observation suivante
                 ↓
            comparer des règles candidates
                 ↓
        petits effets conditionnels par sortie
                 ↓
       prévoir et chercher un chemin vers le but
                 ↓
         exécuter, observer, replanifier

## 1. Audit du prototype de départ

L’ancien [agent](prototype_cumulatif/agent.py) choisit des clés x, y et z construites par le concepteur, avec un capteur d’armement pour z. Il mémorise le dernier résultat observé pour chaque clé. Une nouvelle valeur remplace l’ancienne sans estimer une fréquence ou une confiance. Si une clé manque, la prédiction retourne la valeur courante. La recherche en largeur et la préférence pour l’exploration sont des fonctions fixes. Le [simulateur](prototype_cumulatif/panneau.py) réalise réellement le remappage des commandes dans la branche prévue. Il donne l’état actuel et le capteur local, sans livrer la règle de transition. Le [runner](prototype_cumulatif/experimenter.py) branche les modèles cumulatifs et vierges à partir du même monde et sépare prévisions, interactions et aide.

Le recalcul du [CSV historique](prototype_cumulatif/resultats/mesures.csv) retrouve **9,96 contre 23,92 tours plafonnés**, avec bénéfice dans les 24 paires compatibles. Le nombre de prévisions au premier C est de 1 069 contre 642. Le remappage aide sur 10 panneaux, nuit sur 10 et donne 4 égalités. La préparation A/B coûte 86,83 tours par panneau, pour 16,3 tours plafonnés économisés sur les cinq objectifs C. L’acquis prouvé est un répertoire d’effets locaux et sa combinaison par un planificateur. Le modèle historique n’infère aucune clause conditionnelle à partir des données.

## 2. Travaux proches et contraste choisi

- Strehl, Diuk et Littman (2007), *Efficient Structure Learning in Factored-state MDPs*, apprennent des dépendances de transition lorsqu’elles ne sont pas fournies, dans un flux sans réinitialisation. Notre pilote partage les actions et les remises en place entre méthodes pour tester d’abord la représentation. Il n’implémente pas leur algorithme d’exploration. [Résumé et introduction consultés](https://auld.aaai.org/Papers/AAAI/2007/AAAI07-102.pdf)
- Walsh et Littman (2008), *Efficient Learning of Action Schemas and Web-Service Descriptions*, étudient l’apprentissage de schémas d’action à partir d’expériences et de traces fournies. Ici, un enseignant propose parfois une mauvaise clause, dont l’admission dépend de mesures distinctes. [Résumé et §2 consultés](https://thomasjwalsh.net/pub/techReport08.pdf)
- Džeroski, De Raedt et Driessens (2001), *Relational Reinforcement Learning*, utilisent des représentations relationnelles et des arbres pour le transfert et la planification. Notre banc apprend un modèle de transition dans un langage plus petit. [Introduction consultée](https://aima.eecs.berkeley.edu/~russell/classes/cs294/f05/papers/dzeroski%2Bal-2001.pdf)
- Cohn, Ghahramani et Jordan, *Active Learning with Statistical Models* (NeurIPS 1994), distinguent la sélection des observations de l’estimation du modèle. L’étape suivante pourrait comparer une sélection par désaccord des règles ou par valeur utile au plan à un tirage aléatoire et à l’heuristique historique. [§1–2 consultés](https://mlg.eng.cam.ac.uk/pub/pdf/CohGhaJor94a.pdf)

L’hypothèse du [protocole fixé avant les tests](induction_transitions/protocole.md) est qu’une clause courte prédira des transitions actives sur des états inédits dans au moins 18 des 24 mondes conditionnels mieux que la table jointe et permettra d’atteindre davantage de buts à horizon égal. Le témoin informé et l’arbre vérifient que le contraste ne se réduit pas à battre une table sans extrapolation.

## 3. Ce qui est donné et ce qui est inféré

Chaque monde comporte trois champs visibles à quatre valeurs, six commandes opaques et des effets cachés. Les dimensions affectées et les axes qui conditionnent les effets changent entre les mondes. Cinq familles couvrent des effets constants, conditionnels, combinés avec bruit, des exceptions et un recodage non linéaire avec comparaison entre champs. Chaque méthode reçoit les **mêmes 432 actions et 432 remises en place contrôlées**, soit 144 couples état–commande observés trois fois. L’acquisition est limitée à 40 états candidats. Les 24 autres états sont réservés et donnent 144 prédictions par monde. Six objectifs atteignables commencent dans ces états. Les modèles sont gelés durant ces objectifs. Tous les bras emploient la même recherche en largeur et le même repli par essais, avec replanification après un écart observé.

- **Fourni.** Le découpage des observations en trois champs, le calcul des valeurs modulo quatre et une grammaire finie. Elle autorise un effet constant, un test d’appartenance à un ensemble de valeurs ou la conjonction de deux tests. Elle n’inclut pas directement la comparaison entre deux champs. On énumère 331 antécédents par sortie et commande et on pénalise chaque test ajouté.
- **Inféré.** Pour chaque commande et chaque sortie, le modèle choisit les champs qui comptent, les valeurs à tester et les effets dans et hors de la condition, à partir des seules transitions observées. L’arbre de référence choisit ses séparations de manière gloutonne. Le modèle à parents fournis connaît les dépendances exactes mais estime les effets à partir du journal commun.
- **Mémorisé.** Le bras hybride peut conserver une exception à une clause, seulement quand les répétitions de l’observation sont unanimes. Ces exceptions portent sur des couples exacts.

Deux exemples archivés montrent la différence avec la mémorisation d’une ligne. Pour le monde conditionnel de graine **36000**, l’agent infère que la commande **b** ajoute **1** au premier champ si le second vaut **2**, et retranche **1** sinon, sur le cercle de quatre valeurs. Pour le monde composé de graine **36001**, il infère que **c** ajoute 1 au deuxième champ quand le premier vaut 2 **et** le troisième vaut 2 ou 3, et retranche 1 sinon. Ces clauses coïncident avec les générateurs correspondants. D’autres clauses ne sont que des approximations. Les sorties ne sont pas présélectionnées par axe. Il y a induction d’une dépendance exploitable, avec un alphabet et des opérations donnés. L’agent n’invente ni ses variables ni un langage de règles ouvert.

## 4. Prédiction et transfert vers des buts réservés

Exactitude sur les transitions nominalement actives, en moyenne sur 24 mondes par famille.

| Famille | Table jointe | Parents fournis | Règles induites | Arbre |
|---|---:|---:|---:|---:|
| Constante | 0,0 % | 100 % | 100 % | 100 % |
| Conditionnelle | 0,0 % | 99,7 % | **100 %** | 100 % |
| Composée avec bruit d’exécution | 0,0 % | 88,4 % | **97,6 %** | 93,6 % |
| Exceptions, transitions actives | 0,0 % | 0,0 % | **98,7 %** | 95,2 % |
| Relation et valeurs recodées | 0,0 % | 0,0 % | 61,6 % | **79,4 %** |

L’exactitude de la table jointe sur les transitions actives réservées est nulle **par construction du contraste**. Elle applique le repli sans effet à chaque couple inédit. Cette mesure seule serait un témoin faible. En exécution, la table conserve ses effets connus, peut visiter des états vus et reçoit le même repli exploratoire que les autres méthodes. Sur les objectifs conditionnels, les règles passent de **133 à 144 réussites**, de **8,28 à 3,56 tours plafonnés** et de **758 à 322 prévisions** par objectif face à la table jointe. L’arbre et la table informée réussissent aussi les 144 objectifs avec le même coût moyen en tours. Dans la famille composée bruitée, les règles battent l’arbre sur les transitions actives dans les 24 paires. Les deux méthodes atteignent tous les buts, avec 4,17 contre 4,58 tours en moyenne. Le bruit de cette famille peut annuler l’effet de l’action. Les mesures de prédiction de ce tableau visent le mode nominal, tandis que les buts subissent réellement ce bruit.

Dans le monde d’exceptions, l’exactitude globale des règles est **90,6 %**, avec ou sans correctifs. Les correctifs font passer la reconnaissance des exceptions **déjà vues** de **5,4 % à 100 %**, sans effet sur les états réservés où ils ne s’appliquent pas. Dans la famille recodée, l’arbre est meilleur en prédiction et réussit les 144 objectifs en 4,24 tours. Les règles seules atteignent 137 objectifs en 6,90 tours plafonnés. Leur version hybride améliore l’action en exploitant des cas connus (144 objectifs, 4,56 tours), avec la même exactitude réservée de 61,6 %. Cette dissociation confirme qu’un meilleur parcours peut venir d’une exception mémorisée, même quand la règle n’extrapole pas mieux.

## 5. Bruit, changement et retour

Un flux séparé reprend les règles apprises dans chacun des 24 mondes conditionnels. Une commande et un effet sont choisis secrètement. La suite est nominale, bruitée, puis avec inversion de signe de cet effet sous bruit, puis revient. Chaque phase contient 120 interventions dont 20 sur la commande cible. La règle figée ne s’adapte pas. La table écrit le dernier résultat local. Le filtre maintient, pour chaque couple commande–sortie, une probabilité entre la règle apprise et cette règle de signe inversé. Il met à jour cette probabilité après l’observation, sans connaître le régime ni l’effet modifié. La possibilité d’une inversion et la vraisemblance sont imposées. Les trois bras sont évalués sur leurs prédictions **avant** l’observation du pas.

| Phase, commande cible | Règle figée | Dernier écrasement | Deux hypothèses |
|---|---:|---:|---:|
| Bruit seul, exactitude du mode | 100 % | 56,3 % | 100 % |
| Inversion, exactitude du mode | 0 % | 12,3 % | 89,8 % |
| Retour, exactitude du mode | 100 % | 52,9 % | 90,0 % |

En phase d’inversion, le filtre prévoit l’effet **réalisé** dans 75,8 % des cas, à distinguer de son estimation du mode. Sous les annulations aléatoires, un écart peut être compatible avec les deux hypothèses. Sur la commande cible en phase de bruit seul, la probabilité ne dépasse jamais 0,5 avant observation. En diagnostic, trois observations ciblées consécutives avec probabilité supérieure à 0,8 sont disponibles après **4 à 5** passages sur la commande changée dans les 24 mondes. Le retour franchit symétriquement le seuil de 0,2 en **4 à 5** passages. Ce délai est compté en observations de la commande utile, pas en interactions totales. Le filtre conserve la règle initiale et peut la remettre en service. Sa réussite sur l’inversion ne démontre pas qu’il puisse inventer une autre famille de changement. La règle figée a appris exactement la dynamique initiale et devient totalement erronée sur l’action inversée. C’est un transfert négatif observable.

## 6. Aide vérifiée et coût total

L’interface abstraite injecte un enseignant de règles. Dans ce test, l’évaluateur choisit une sortie conditionnelle à examiner et fournit deux clauses, l’une vraie, l’autre à conséquence erronée, en ordre mélangé. Une clause n’est utilisée pour la prédiction réservée qu’après validation sur **16 actions distinctes** de celles utilisées par l’inducteur pour cette commande. Les deux branches partagent le même journal de validation. Elles doivent chacune être représentées, et la clause doit battre un effet constant.

Le contrôle valide **23/24** clauses vraies et **0/24** clauses erronées. Le rejet restant manque d’observations dans une branche. Accepter les clauses erronées sans test aurait produit **26,7 %** d’erreur sur la sortie concernée. La version vérifiée garde zéro erreur ici parce que la règle apprise seule était déjà exacte dans ces mondes. L’enseignant coûte **8 unités** et la validation **16 actions plus 16 remises en place**. Aucun bénéfice d’assistance n’est établi dans cette condition. Le test a une portée étroite, avec un type d’erreur simulé et une tâche de vérification proposée par l’évaluateur. Il ne permet pas d’accorder une confiance générale aux propositions d’un LLM.

Pour six objectifs conditionnels, préparation comprise, les actions externes réelles passent de **481,25 à 453,33** par monde en moyenne, plus les 432 remises en place de préparation dans les deux bras. Ces mesures facturent aussi les tours consommés en cas d’échec. La mémoire de règle est compacte, environ **556 octets JSON** par monde conditionnel contre **3 169** pour une sérialisation compacte de la table jointe. Ce décompte concerne la représentation de la connaissance, pas les objets Python ni les traces temporaires. Les règles font plus de calcul initial. Le scoreur compte **428 976 confrontations candidat–exemple–sortie**, contre 432 insertions pour la table, et environ 45 360 tests de ligne pour l’arbre conditionnel. Ces unités sont distinctes. La planification fait ensuite moins de prévisions dans les mondes bien représentés. Les 120 mondes et leurs essais ont tourné en environ 19 secondes à un thread CPU sur cet environnement. Aucune économie globale de calcul entre architectures ne découle de ces compteurs.

## 7. Étape suivante

La prochaine inconnue utile est **quelles expériences permettent de départager les règles qui s’accordent sur ce qu’on a déjà vu**. Une acquisition à remises en place imposées isole l’effet de la représentation, mais rend impossible d’attribuer un progrès au choix des essais. Le contraste suivant partira des mêmes clauses candidates. Il comparera les essais aléatoires, l’heuristique historique et un choix actif basé sur le désaccord entre clauses, avec un coût de déplacement réel jusqu’à l’état que l’on souhaite tester. Un choix appris ne sera introduit qu’après avoir établi un écart transférable face à ce témoin actif. Il faudra réserver une autre famille de conditions et compter les bonnes clauses rejetées faute de preuve, les demandes d’aide et les faux diagnostics de rupture. Apprendre un codage ou un test relationnel reste une question différente.

## Reproduire et inspecter

Depuis **forum/recherche-ia/induction_transitions**, avec Python 3.11 et NumPy 2.4.6.

    export OPENBLAS_NUM_THREADS=1
    python3 experience.py --out /tmp/rejeu-induction
    python3 audit.py --source /tmp/rejeu-induction --out /tmp/rejeu-induction/audit.json
    diff -rq resultats /tmp/rejeu-induction

Deux lancements ont donné des fichiers identiques. L’audit recalcule les métriques de 120 mondes, 600 comparaisons de prédiction, 3 600 plans et 34 560 lignes de prédiction causale. Il vérifie la disjonction des états d’acquisition et de test, exécute les règles sauvegardées et reconstruit les trajectoires physiques. Les 24 graines par famille offrent des répétitions distinctes du banc.

- [Protocole](induction_transitions/protocole.md) · [Simulateur](induction_transitions/monde.py) · [Modèles](induction_transitions/modeles.py) · [Expérience](induction_transitions/experience.py) · [Audit](induction_transitions/audit.py)
- [Prédictions](induction_transitions/resultats/predictions.csv) · [Buts](induction_transitions/resultats/plans.csv) · [Flux changeant](induction_transitions/resultats/changements.csv) · [Aide](induction_transitions/resultats/aide.csv)
- [Règles inférées](induction_transitions/resultats/regles.json) · [Observations et trajectoires](induction_transitions/resultats/observations.jsonl.gz) · [Configuration et empreintes](induction_transitions/resultats/configuration.json) · [Résultats d’audit](induction_transitions/resultats/audit.json)
