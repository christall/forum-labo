### Avons-nous découvert une nouvelle manière d'apprendre ?

L’expérience a montré **comment une représentation peut devenir capable de distinguer deux histoires qu’elle confondait jusque-là**. Le système partait de résumés qui conservent le nombre de symboles et le dernier symbole. À la suite d’une contradiction, il a installé un registre d’un bit et appris comment chaque symbole le modifie. Il a ensuite utilisé deux copies de cette opération pour apprendre des règles nouvelles sur des séquences plus longues.

L’inférence d’automates et l’apprentissage de bibliothèques ont des antériorités. Ici, le résultat propre est un contraste sur le déclenchement de cette extension. **Le registre acquis est utile. La règle qui décide quand l’installer est fragile.** Elle a laissé de côté 14 mondes dans lesquels la mémoire d’ordre était nécessaire, et elle déclenche à tort dans 18 mondes sur 24 avec des observations bruitées d’une règle sans mémoire. Un témoin exhaustif qui réutilise les mêmes données fait mieux que le système à déclenchement. Le registre et son langage de mise à jour étaient fournis. Ses six transitions ont été inférées. Le système ne choisit pas encore une nouvelle procédure d’apprentissage.

## Hypothèses envisagées

Les cinq propositions ont été formulées avant l’implémentation. Leur spécification décrit ce qui est fourni, ce qui peut se modifier, comment l’expérience l’influence et les comparaisons qui rendraient l’hypothèse inutile. [Propositions détaillées](invention_operations/hypotheses.md)

| Proposition | Modification testable | Objection qui peut la réfuter |
|---|---|---|
| Donner un état à une opération qui confond deux histoires | Allouer un bit quand deux trajectoires autrement indiscernables exigent des réponses opposées. Induire et réutiliser la table du registre. | Un automate fixe instruit sur les mêmes exemples peut obtenir le même transfert. Le déclencheur peut confondre bruit et manque de mémoire. |
| Recâbler un récurrent à partir d’erreurs différées | Remplacer des liens faibles par des chemins dont les traces prédisent les erreurs futures, à degré constant. | Le même gain avec recâblage aléatoire ou par gradient invaliderait l’attribution aux traces locales. |
| Apprendre le sens d’une trace de plasticité | Composer une règle locale à partir de traces d’activité, d’erreur et d’oubli. Transférer la règle après remise à zéro de tous les poids de tâche. | Un optimiseur classique bien réglé peut égaler l’adaptation. Différentes familles peuvent exiger des règles incompatibles. |
| Déplacer le calcul vers des cellules qui conservent des preuves | Faire fusionner ou scinder des cellules à partir de prédictions contradictoires, sous budget de communication. | La réorganisation peut surtout répondre au bruit. Une récupération de forme sans récupération de la vitesse d’apprentissage invalide l’hypothèse. |
| Apprendre des frontières provisoires entre représentations | Fusionner les historiques interchangeables selon leurs prédictions et les séparer après une intervention discriminante. | Un modèle latent fixe à capacité égale peut suffire. Sans intervention informative, deux explications restent indiscernables. |

La première piste donne une preuve directe d’insuffisance et des témoins simples. La plasticité locale constitue le contraste orthogonal le plus intéressant, car elle modifie l’actualisation des poids. Les deux architectures distribuées exigent un appariement de calcul et de communication plus délicat. La dernière piste déplace la question vers le choix des interventions et gagnerait à être étudiée avec des coûts d’accès aux observations.

## Antériorités et question réellement testée

L’inférence d’automates apprend des états à partir des comportements de chaînes. Angluin (1987) utilise notamment des requêtes d’appartenance et un oracle d’équivalence. Le banc présent fournit seulement des paires d’entrées et d’étiquettes, avec un espace d’états beaucoup plus petit. DreamCoder et Stitch apprennent des opérations réutilisables à partir de programmes, en contrôlant notamment leur coût de description. Notre opération reçoit une entrée que le résumé initial avait effacée, l’ordre, et dispose d’un bit persistant. La comparaison porte sur l’allocation de cet état et son transfert. Elle ne revendique aucune nouvelle famille d’algorithmes. [Angluin](https://doi.org/10.1016/0890-5401(87)90052-6) · [DreamCoder](https://doi.org/10.1145/3453483.3454080) · [Stitch](https://arxiv.org/abs/2211.16605)

Le [graphe de détecteurs antérieur](analyse-architectures-evolutives.md) sélectionnait des paires de symboles déjà exprimables dans la bibliothèque. Ici, composer autant de macros que l’on veut sur un histogramme et un dernier symbole laisse les collisions intactes. **L’extension est réelle par rapport au langage initial.** Par rapport à l’interpréteur global, elle reste l’activation d’une capacité prévue. Ajouter un bit et en apprendre la table ne constitue ni une invention de la récurrence ni une augmentation de l’expressivité de l’interpréteur universel du banc.

## Première expérience

Le protocole est fixé sur 32 mondes réservés. Les exemples de départ sont 32 chaînes de 4 à 10 symboles, dont quatre paires réordonnées sans consulter leurs étiquettes. Le compilateur peut installer un registre si des résultats distincts apparaissent sous le même résumé. Il examine alors 64 tables à deux états, puis garde la table de plus faible erreur. Les exemples futurs ont deux pistes de 12 à 23 symboles. Ils demandent une composition XOR ou AND de deux instances de la règle, avec des permutations des symboles et un prédicteur réinitialisé. Deux tâches réutilisent la loi de départ et deux requièrent une table hors des renommages et compléments testés. La classe est équilibrée sur la réserve d’apprentissage complète et dans le test de 192 paires. Les premiers préfixes annotés peuvent être déséquilibrés. [Protocole réservé](invention_operations/protocole.md)

```text
Même résumé, deux étiquettes différentes
                  ↓
      installer un registre d’un bit
                  ↓
    apprendre six transitions sur 32 chaînes
                  ↓
deux parcours réinitialisés → AND / XOR appris sur la nouvelle tâche
```

**Un exemple exact.** En graine 77200, `2100110212` et `2101021012` ont les mêmes effectifs et se terminent toutes deux par 2. Leurs étiquettes sont 1 et 0. Tout calcul du résumé seul donne le même résultat pour les deux. La table induite remet le bit à zéro sur le symbole 0. Les symboles 1 ou 2 inversent le bit. La sortie dépend donc de la parité du nombre de symboles depuis le dernier zéro. La première séquence termine par `212` après son dernier zéro, la seconde par `12`. C’est une prédiction sur un mécanisme inspectable. L’audit vérifie qu’après renommage, 17 des 18 tables installées ont la même logique que la source. Pour deux automates à deux états, la recherche d’un désaccord dans le produit des états suffit à établir l’équivalence. Il n’y a que quatre états du produit. L’audit vérifie tous les mots jusqu’à longueur quatre.

| Méthode | Compatible, 4 exemples | Compatible, 8 | Compatible, 16 | Compatible, 32 | Hors famille, 32 |
|---|---:|---:|---:|---:|---:|
| Mémoire brute | 50,0 % | 50,0 % | 50,0 % | 50,0 % | 50,0 % |
| Mémoire par résumé initial | 50,0 % | 50,0 % | 50,0 % | 50,0 % | 50,0 % |
| Registre aléatoire à taille appariée | 48,1 % | 45,1 % | 43,6 % | 41,5 % | 39,1 % |
| Registre appris déclenché par collision | 39,4 % | 27,4 % | 23,4 % | 22,9 % | 42,5 % |
| Automates fixes, recherche exhaustive | 41,6 % | 31,9 % | 7,5 % | 0,8 % | 0,4 % |
| Automates fixes avec préférence apprise | 30,5 % | 7,3 % | 0,5 % | 0,3 % | 0,9 % |

À 0 annotation toutes les méthodes sont au hasard. L’écart préspécifié face au registre aléatoire, agrégé aux budgets 4, 8 et 16, est de **15,5 points** [10,0 à 21,4]. L’avantage est présent dans 17 mondes sur 32. Les 14 mondes sans collision observée gardent le résumé initial et contribuent aux égalités ou à la perte de transfert. Face à l’exhaustif uniforme, l’écart agrégé reste incertain. L’exhaustif avec préférence, qui dispose des mêmes observations de départ, améliore l’erreur de **17,3 points** [10,6 à 24,0] face à l’extension déclenchée. Ce témoin utilise ces données pour départager les tables à égalité d’erreur sur la tâche neuve. Il garde ainsi la couverture quand la loi change. Il a même un léger coût d’erreur quand son expérience antérieure oriente la recherche dans le mauvais sens sur la famille disjointe.

**Budget.** Le tournoi des têtes compatibles à huit annotations examine en moyenne 58,5 têtes par tâche avec le registre appris ou aléatoire, contre 16 386 avec l’exhaustif. La moyenne inclut les mondes sans allocation et tombe à zéro pour le chemin utilisant le résumé. Les compteurs de parcours sur les huit exemples sont 776 contre 18 102 transitions. Le registre appris demande aussi 8 004 transitions de compilation en moyenne par monde, en comptant zéro pour les mondes sans allocation. Le témoin à préférence inspecte toutes les tables sur les 32 exemples de départ. Le banc mutualise certains parcours pour les comparaisons et archive séparément les décomptes logiques. Le temps de relance principal sur ce CPU est d’environ 18 secondes. Les compteurs n’impliquent pas ce même rapport de temps pour un logiciel autonome. Le nombre de tirages du générateur pour équilibrer les classes figure également dans les épisodes.

## Diagnostic indépendant du déclenchement

Sur 24 nouvelles graines, les deux bras disposent des mêmes données et induisent la même table quand elle est installée. En supprimant l’exigence de collision constatée, l’erreur compatible à 32 exemples passe de **20,9 % à 0,12 %**, gain apparié de 20,8 points [10,4 à 31,2]. La règle de collision n’installe le registre que dans 14 mondes. Dans le contrôle sans mémoire, elle ne se déclenche jamais avec des étiquettes exactes. Avec 10 % d’inversions aléatoires des étiquettes, elle en installe dans **18 mondes sur 24**. L’installation systématique sert ici à diagnostiquer l’origine de la perte. Son intérêt en présence de bruit et lorsqu’un nombre croissant d’opérateurs se disputent des ressources reste ouvert. [Protocole](invention_operations/protocole-diagnostic.md) · [Résultats](invention_operations/resultats/diagnostic.json)

## Ce qui pourrait réfuter la suite

La question prioritaire devient **comment vérifier que la représentation manque d’un état avant de lui en ajouter un**. Un test plus exigeant réserverait des paires à même résumé, ferait payer leur acquisition et comparerait le réemploi d’un état à sa scission ou à la création d’un second bit. Les preuves de nécessité pourraient être recherchées activement et répétées sous bruit. Les témoins seraient une bibliothèque fixe avec arrêt à budget apparié, un automate à croissance systématique et une promotion sur observations indépendantes. Le contraste devrait inclure une famille dont la période dépasse deux, par exemple des séries unaires de longueur modulo trois. Un automate déterministe à deux états ne peut avoir qu’une période éventuelle d’au plus deux sur une entrée unaire. Il faudrait encore mesurer rétention des anciennes opérations et accélération sur un type de composition réservé. Une égalité avec un témoin fixe à calcul apparié ou un taux de fausses extensions sous bruit aussi élevé qu’actuellement invaliderait l’intérêt du mécanisme d’allocation.

L’expérimentation sur les règles de plasticité reste une voie indépendante. Elle répondrait à une question différente, celle du transfert d’un programme de mise à jour après réinitialisation, avec des optimiseurs classiques et des traces appariées.

## Reproduction et données

Les 3 840 lignes du banc principal ont été recalculées à partir des chaînes archivées, des tables, des prédictions et des graines appariées par monde. La bibliothèque standard Python suffit. Depuis `forum/recherche-ia/invention_operations` :

```bash
export PYTHONDONTWRITEBYTECODE=1
python3 experience.py --out reproduction
python3 audit.py --source reproduction --out reproduction/audit.json
python3 diagnostic.py --out reproduction/diagnostic.json
diff -rq resultats reproduction
```

[Implémentation](invention_operations/experience.py) · [Audit](invention_operations/resultats/audit.json) · [Épisodes et opérations](invention_operations/resultats/episodes.jsonl.gz) · [Mesures](invention_operations/resultats/mesures.csv)
