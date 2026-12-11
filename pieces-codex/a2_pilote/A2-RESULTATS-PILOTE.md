# A2 — Une scission sur seize lignées, aucun partage fonctionnel localisé

Un réseau récurrent apprend les deux tâches de base. Une cellule a effectivement modifié son câblage à partir de messages locaux, sur une seule lignée de développement. Dans ce cas, l’erreur de prédiction des messages baisse sur des données neuves. La même division est tirée par le témoin aléatoire. Aucun avantage d’apprentissage attribuable au choix des connexions n’est donc mesurable ici. [Décision](A2-DECISION.md) · [Résultats par lignée](audit-developpement.json) · [Données, décisions et prédictions brutes](runs/developpement/)

## 1. Démarrage contrôlé, distinct du pilote

Les 18 tests unitaires passent. Dans un circuit façonné à cet effet, douze cellules et quatre arcs reçoivent deux signaux successifs. Les valeurs cibles de validation sont les états réellement calculés des deux voisines. Après 64 épisodes de construction, 64 autres épisodes donnent une MSE locale de **0,008880** pour le parent, **0,000922** pour le partage appris, **0,008547** si les deux affectations sont échangées. La connexion 0→4 devient 12→4 et 1→12 est créée, soit 13 cellules et cinq arcs. Avec les entrées silencieuses, le parent a une erreur nulle et le partage est refusé. Dans un exercice de régression distinct sur poids initialement aléatoires, 512 pas d’apprentissage font passer la MSE de **0,2302 à 0,0552** sur 256 émissions de sonde. Le concepteur connaissait les signaux du montage positif ; son succès vérifie l’enchaînement logiciel. [Montage](demarrage.py) · [Journal de démarrage](demarrage.json) · [Tests exécutés](tests-unitaires.log)

## 2. Ce que les récurrents apprennent en développement

F1 mélange six signaux et demande une lecture immédiate ou une combinaison à deux retards. F3 transporte l’activité sur trois voies amorties ; seuls les bouts des voies sont observés. Le système doit parfois reconstruire des activités intermédiaires. Les deux tâches fraîches d’une lignée utilisent de nouvelles directions de lecture avec la même physique et les mêmes capteurs. Le pilote teste donc un nouvel objectif au sein d’une famille. Les huit mondes par famille sont des répétitions indépendantes ; les quatre réinitialisations cibles dans chaque monde sont appariées. Une erreur normalisée plus petite indique une meilleure prédiction.

| Source, réseau fixe de 12 cellules | Immédiat avant → après | Retardé avant → après | Moyenne des deux avant → après |
|---|---:|---:|---:|
| F1, 8 lignées | 1,513 → 0,139 | 1,249 → 0,647 | 1,381 → 0,393 |
| F3, 8 lignées | 1,258 → 0,095 | 1,555 → 0,553 | 1,407 → 0,324 |

Chaque point de sonde réunit quatre épisodes indépendants de 64 émissions par lignée. L’entraînement comprend 1 536 émissions supervisées. Sur les références d’évaluateur, l’erreur retardée du modèle linéaire sans histoire vaut **1,043 en F1 et 1,040 en F3**. Ajouter les deux pas antérieurs ramène cette erreur sous 10⁻²⁷ dans les deux familles. Les paires d’histoires témoins ont les mêmes mesures présentes et des cibles retardées distinctes. Il y a bien quelque chose à mémoriser, et ces familles linéaires offrent aussi une solution classique très simple. [Générateurs et diagnostics](mondes.py) · [Résumé par fonction](mesures/synthese.json)

## 3. Décisions locales et conséquences externes

| Sur le seul bras A2 | F1 | F3 |
|---|---:|---:|
| Lignées | 8 | 8 |
| Occasions examinées | 64 | 59 |
| Refus au stade de construction : absence de deux groupes complémentaires | 23 | 20 |
| Partages évaluables refusés sur le bloc futur : gain insuffisant après pénalité | 41 | 38 |
| Divisions acceptées | 0 | 1 |
| Gain relatif médian sur les partages évaluables, bloc futur | −20,7 % (41) | −15,1 % (39) |
| Réseaux finaux | 8 × 12 cellules / 48 arcs | 7 × 12 / 48 et 1 × 13 / 54 |

Huit occasions sont prévues par lignée ; la recherche d’une deuxième scission est désactivée après la première acceptation. En F1, même le meilleur des 41 partages évaluables accroît l’erreur brute de 6,0 %. La plupart des échecs ne tiennent donc pas au seul prix de la cellule supplémentaire. Les 123 occasions sont imbriquées dans 16 lignées. Les 122 refus laissent le graphe et les poids du parent en place. La mesure externe avant/après chirurgie concerne la seule modification effectivement appliquée. Jusqu’à huit occasions étaient proposées par monde, sans correction de multiplicité pour l’admission locale. Un succès isolé peut donc survenir par fluctuation.

**Lignée F3-03.** À la troisième occasion, la cellule 7 cède sa sortie vers 0 à la cellule 12. Les entrées récurrentes du parent sont dupliquées, d’où six arcs supplémentaires. Sur 63 prédictions futures communes, 35 et 28 appartiennent aux branches. La MSE est **0,171716** avec le parent et **0,168881** avec le partage. Le gain absolu de **0,002835** dépasse la pénalité de **0,001810**. Le partage inversé obtient **0,183703**. Les deux groupes de destinations bénéficient du partage, très peu pour l’un d’eux (0,000161). Immédiatement avant et après la chirurgie du circuit réel, l’erreur externe normalisée passe de **0,75041 à 0,74699** sur les mêmes 256 émissions. L’unique témoin aléatoire de cette lignée choisit lui aussi la sortie vers 0. Cette petite variation externe est donc commune aux deux interventions. [Journal F3-03](runs/developpement/F3-03.json.gz) · [Observations et cibles gelées](runs/developpement/F3-03.npz)

## 4. Les deux cellules avaient-elles des fonctions différentes ?

Les nombres ci-dessous sont les augmentations de MSE normalisée après neutralisation d’une cellule sur F3-03, relativement à une lésion fictive. Un nombre positif signifie que la fonction se dégrade. Les poids restent gelés.

| Intervention | Immédiat, localisation | Retardé, localisation | Immédiat, test indépendant | Retardé, test indépendant |
|---|---:|---:|---:|---:|
| Cellule 12 neutralisée | +0,0371 | +0,0474 | +0,0299 | +0,0564 |
| Cellule 7 neutralisée | +0,0410 | +0,0631 | +0,0315 | +0,0569 |

La cellule 7 a l’effet le plus grand sur **les deux fonctions** dans chacun des lots. La localisation échoue déjà sur les quatre épisodes dédiés. Le tableau sur huit épisodes ne ressuscite aucune paire admissible. La MSE fictive sur le test est 0,0873 pour l’immédiat et 0,6280 pour le retardé. Aucun couple témoin de la même lignée ne respecte conjointement les tolérances prévues sur degré, activité et norme. Sur les quinze autres lignées, aucune fille n’existe. La lésion est exécutable ; la spécialisation acquise reste **non évaluable à l’échelle du pilote**. [Recalcul des huit contrastes élémentaires](audit-traces.json)

## 5. Que transmettent les connexions lorsque tous les poids sont neufs ?

La statistique primaire est l’erreur de chaque prédiction réellement émise pendant les 64 premiers pas, avant sa mise à jour. Les cinq colonnes suivantes proviennent d’un autre calcul : le même réseau est sondé, sans mise à jour, sur 256 émissions indépendantes à chaque budget. Chaque cellule du tableau est la moyenne des quatre réinitialisations de chacune des huit lignées. L’avant-dernière colonne donne le nombre de réinitialisations ayant franchi le seuil exploratoire 0,75 et le dernier budget indique le premier franchissement observé. Les autres courbes sont censurées à 128 pas.

| Famille / graphe transmis | Primaire 1–64 | Sonde 0 | 8 | 32 | 64 | 128 | Franchissements / 32 | Premier budget observé |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| F1 · A2 | 1,0831 | 1,2215 | 1,2021 | 1,1470 | 1,0842 | 0,9839 | 0 | — |
| F1 · fixe 12, neutralisé, aléatoire (chacun) | 1,0831 | 1,2215 | 1,2021 | 1,1470 | 1,0842 | 0,9839 | 0 | — |
| F1 · fixe à largeur finale | 1,0845 | 1,2078 | 1,1887 | 1,1375 | 1,0732 | 0,9744 | 1 | 128 |
| F1 · détruit à degrés conservés | 1,1170 | 1,2351 | 1,2158 | 1,1569 | 1,0887 | 0,9874 | 1 | 128 |
| F3 · A2 et aléatoire (chacun) | 1,2621 | 1,2654 | 1,2384 | 1,1668 | 1,0796 | 0,9438 | 1 | 128 |
| F3 · fixe 12 et neutralisé (chacun) | 1,2532 | 1,2625 | 1,2354 | 1,1665 | 1,0802 | 0,9459 | 1 | 128 |
| F3 · fixe à largeur finale | 1,2516 | 1,2679 | 1,2425 | 1,1740 | 1,0847 | 0,9465 | 3 | 128 |
| F3 · détruit à degrés conservés | 1,2694 | 1,2621 | 1,2373 | 1,1668 | 1,0793 | 0,9463 | 3 | 128 |

![Courbes sur sondes fraîches, par famille et graphe transmis](mesures/courbes.svg)

En équipondérant les familles, le primaire vaut **1,1726** pour A2 comme pour la scission aléatoire, **1,1681** pour le fixe 12. Sur F3, A2 commence légèrement moins bien que le fixe 12, termine légèrement mieux sur les sondes, et fait moins bien sur la métrique primaire. Les deux courbes A2 et aléatoire coïncident à tous les budgets. Dans **la seule lignée divisée**, le primaire vaut 1,31094 avec l’un ou l’autre partage, 1,23978 avec le fixe 12, 1,27264 avec le fixe à largeur finale et 1,31804 avec le graphe détruit. En F1, détruire des connexions change le score bien qu’aucun graphe n’y ait été appris. Le contraste « intact contre détruit » isolé aurait donc prêté au mécanisme un bénéfice qu’il ne pouvait avoir produit. [Courbes par lignée recalculées](audit-developpement.json)

## 6. Données, calcul et mémoire

| Ressource réellement utilisée | Mesure |
|---|---|
| Données par lignée et bras source | 2 560 émissions, dont 1 536 supervisées et 1 024 de capture partagée ; 128 émissions d’adaptation cible pour chaque réinitialisation |
| Réseau | 302 paramètres entraînables à 12 cellules / 48 arcs ; 333 à 13 / 54, prédicteurs auxiliaires inclus |
| Découverte par lignée | A2 5,09–5,96 millions d’opérations logiques ; fixe 12 4,144 millions. Les variantes ont une enveloppe commune et des dépenses différentes. |
| Propositions A2 refusées | 24 184 818 opérations d’ajustement/validation sur 122 refus, plus 10 509 568 opérations de capture des trajectoires de ces occasions |
| Mémoire persistante | Au plus 20 158 octets sur A2, fenêtre locale et candidat inclus. Au transfert 4 508–5 090 octets sur l’ensemble des graphes transmis. Pic du processus expérimental complet 311 776 Kio, archives, temporaires et environnement Python inclus. |
| Apprentissage neuf par réalisation | 287 904 opérations pour 12 / 48 ; 325 072 pour 13 / 54. Les cinq sondes ajoutent respectivement 861 440 ou 966 400 opérations d’évaluation. |
| Temps du pilote de 16 lignées | 18,21 secondes CPU, 23,38 secondes écoulées sur cette machine, hors démarrage, audits et reproductions. |

Pour l’ensemble des bras et lignées, les compteurs totalisent 382 355 720 opérations de formation source et 111 149 824 d’adaptation cible. Les sondes sur réseaux ajoutent 37 415 424 opérations source et 332 472 320 opérations cible. Ces sommes comptent aussi les copies appariées de graphes identiques.

Le témoin aléatoire utilise gratuitement la date, le parent et le séparateur d’A2 pour isoler l’effet de l’affectation des sorties. Par exemple, produire ces informations sur F3-03 représente 616 422 opérations supplémentaires de jugement local au-delà des trajectoires déjà calculées. Le graphe détruit partage la découverte d’A2 ; le tarif de son intervention est aussi imputé au geste fictif. Les compteurs logiques couvrent les noyaux définis dans le code. Les diagnostics linéaires, la sérialisation et l’implémentation des tirages ont un coût de processus distinct. [Convention des compteurs](reseau.py) · [Dépenses par famille et méthode](mesures/synthese.json) · [Ressources du processus](runs/developpement/ressources.json)

**Arrêt au développement.** Aucune lignée ne remplit simultanément scission, paire localisable et destruction interprétable : **0/8 en F1 et 0/8 en F3**. La destruction seule est réalisable dans les 16 lignées, avec 52,1 à 72,9 % des arcs originaux retirés selon le monde. Il n’existe ici aucune mesure du critère de validation à 8/16. [Règle arrêtée avant développement](A2-PILOTE-TECHNIQUE.md) · [Audit et reproduction](A2-AUDIT-PILOTE.md)
