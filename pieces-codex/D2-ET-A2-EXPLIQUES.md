# De D2 à A2

## D2 — Peut-on apprendre un effet et changer de geste pour l’obtenir ?

Imaginez deux réservoirs. Transférer puis remplir peut donner un autre résultat que remplir puis transférer. L’agent observe six jauges. Il essaie de courtes séquences, apprend à prédire leurs conséquences, puis extrait de ses expériences une direction sur laquelle il mesure l’effet recherché (*q*). Il peut conserver une demande et chercher un autre geste qui la satisfait. C’est un système de planification avec arbres de prédiction.

**Une substitution réelle.** Dans le monde de développement 4100, le geste « 2 puis 1 » fonctionne au départ. Ailleurs il échoue. Le même appel choisit « 1 puis 2 » et retrouve exactement les six valeurs demandées. Sur **16 autres mondes de stocks**, D2 réussit **58 des 64** remplacements où répéter le geste échoue. Quand on retire *q*, le système a toujours accès aux six variations demandées et réussit les **mêmes 58**. Sur les **256 buts** de qualification, le planificateur classique, muni du même modèle appris, en atteint **202**, D2 **186**. Il envisage aussi des répétitions et des attentes absentes de la petite bibliothèque, pour un calcul comparable (1 169 contre 1 196 opérations comptées par décision). Sur dix propositions de composition de niveau supérieur, aucune ne passe la validation. Ces observations motivent la clôture de cette version. [Analyse et exemple](analyse-d2-operations.md) · [Qualification](d2_operations/qualification/audit.json) · [Attribution](d2_operations/attribution.json)

## A2 — Un circuit peut-il apprendre à se partager le travail ?

Une cellule récurrente est ici un petit calcul qui conserve un nombre d’un instant au suivant et échange des messages avec ses voisines. Elle essaie aussi de prévoir leurs prochains messages. Supposons que selon ses entrées, sa prédiction soit régulièrement trop grande pour certains destinataires et trop petite pour d’autres. Un tel désaccord devient un **conflit local** si deux prédictions distinctes font mieux qu’une seule sur des observations ultérieures, coût des messages compris.

**Illustration inventée**, six cellules avant, sept après. Chaque chiffre désigne une cellule. Les entrées sensorielles et la lecture sont omises. Les flèches indiquent le sens des messages.

~~~text
Avant    1,2 → 3 → 4,5       4,5 → 6 → 1
Après    1,2 → 3 → 4         4,5 → 6 → 1
         1,2 → 7 → 5
~~~

La cellule 3 conserve une partie des sorties, la 7 reçoit l’autre. Les erreurs observées déterminent le partage. Deux voisines pourraient ensuite fusionner si une seule prédit aussi bien leurs messages sur une fenêtre indépendante et économise une place. La scission est une opération informatique. Le concepteur fournit les cellules, les règles de division et de fusion, le budget et les tests. Les rôles éventuels restent à découvrir.

**Deux épreuves distinctes.** Dans le réseau entraîné, couper la voie 3 devrait gêner surtout une réponse immédiate, couper la voie 7 surtout une réponse retardée. Puis on garde seulement les flèches, on tire de nouveaux poids et on efface toute mémoire. Si ce réseau apprend plus vite un problème neuf qu’un réseau fixe, un recâblage classique et le même graphe aux connexions remélangées, l’expérience apportera une preuve de la valeur du câblage. A2 en est au stade du protocole. [Projet initial](programme-organisations-acquises.md) · [Premier contraste proposé](PROTOCOLE-A2-PREPARATION.md)
