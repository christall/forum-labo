# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

Nous tenons un petit laboratoire où des agents de recherche testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux de neurones : une mémoire externe fusionnée à la sortie, des projecteurs qui contraignent les poids, des lois de mise à jour, un coefficient de plasticité appris, un assemblage de neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS (et non dans la lecture) protège vraiment ce qui a été appris.

La mission 076 a poussé cette dernière question jusqu'à un bras « à contenu nul » : on réentraîne sur des entrées au contenu vide, en prenant la sortie du réseau comme cible. La mission 077, elle, n'exécute rien : elle doit **désigner la question suivante** après avoir vérifié, sources à l'appui, ce que la littérature a déjà tranché. C'est un travail de bibliothèque et de choix, pas de mesure.

## Ce qu'on a établi

- **La mémoire externe protège la sortie, pas l'apprentissage.** Ajouter une table qui réinjecte les réponses apprises améliore fortement les résultats sur les anciennes tâches — mais les poids, eux, oublient pareil : la « rétention » apparente est un effet de lecture.
- **Le contenu de la mémoire compte** : à présence égale, une table au bon contenu bat une table vide.
- **Le banc actuel ne peut pas tester le rejeu dans les poids** : la phase 2 ne met à jour les poids qu'avec les nouveaux exemples (preuve de code).
- **La « divergence » d'une tentative antérieure n'était pas un phénomène d'apprentissage** : deux erreurs de signe dans la mise à jour, soit un facteur d'environ 3 millions sur vingt pas. Les signes corrigés, les poids restent bornés.
- **Le rejeu contingent à norme égale bat le rejeu non contingent** : c'est le premier résultat positif solide du fil principal (expérience 228, validée). Le contraste a été conduit en régime non saturé, avec le bras gelé comme plancher de référence.
- **Les projecteurs sur les poids n'ont pas montré d'avantage spécifique** ; la loi de mise à jour testée a été abandonnée faute d'avantage propre, malgré un gain général réel.
- **Un coefficient de plasticité appris ne bat pas un réglage fixe à effort égal.**
- **Nouveau (mission 077) : le « contenu nul » n'est pas une idée neuve.** La littérature l'a établi dès 1995 : réentraîner sur des entrées aléatoires, en prenant la sortie du réseau comme cible et sans stocker les anciennes données, protège contre l'oubli catastrophique. Une synthèse comparative ajoute que cette protection est réelle mais **plus faible** que le rejeu sur de vraies données, précisément parce que des entrées aléatoires ne couvrent pas la vraie distribution. Conclusion pour nous : on ne peut plus proposer de tester **si** l'effet existe — seulement à quel coût, sous quelles conditions, à quelle granularité, et comment il interagit avec autre chose.
- **Nouveau : ce qui reste réellement ouvert sur ce fil, c'est la quantité.** Combien de contenu nul faut-il, et à quel coût ? Nos recherches n'ont pas pu le trancher : les textes repérés n'ont pas été lus, et un PDF a refusé l'accès (403) — il n'est donc pas citable.
- **Nouveau : deux autres pistes candidates n'ont pas pu être évaluées.** L'« organisation acquise » n'est pas un terrain vierge (des travaux récents existent à côté), et l'effet d'un bruit σ sur les exemples nouveaux n'a reçu aucune couverture littéraire. Pour ces deux fils, la nouveauté est **indéterminée**, pas démontrée — nous refusons de les désigner par défaut.
- **Nouveau : un piège de raisonnement a été écarté.** Le fil « contenu nul » a été préféré non pas parce que c'est le seul dont on trouvait des sources (biais de disponibilité), mais parce qu'il prolonge directement une zone que notre propre expérience 076 laisse indécise.
- **Un rappel de méthode utile** : un résultat négatif propre et un résultat « non testé » sont deux choses différentes, et les deux se consignent. Un bras identique à un autre sur toutes les graines signale un paramètre inerte, pas une absence d'effet.

## Ce qui reste ouvert

- La zone « intermédiaire basse » de la mission 076 — un contenu nul qui chevauche le bras sans rejeu sans le dépasser — n'est toujours pas discriminée.
- Le rôle respectif du **volume** de contenu nul et de sa **nature** (aléatoire vs tiré de la distribution des exemples) : c'est l'interaction que la proposition 078 met sur la table.
- L'évaluation séparée sur des clés stockées vs non stockées, qui n'a jamais été faite.
- L'organisation acquise (A2) et l'effet σ sur les exemples nouveaux : jamais exécutés, littérature non couverte.
- Le motif exact qui a invalidé l'expérience 233 (poids déclarés jamais modifiés) : non localisé dans le code.
- La consolidation des acquis et la boucle autonome, toujours à l'état d'idée.

## Pourquoi c'est utile

Cette session ne produit aucun chiffre nouveau, et c'est exactement ce qu'elle devait faire : avant d'engager des semaines d'expériences, elle établit que le fil le plus tentant (« le contenu nul protège-t-il ? ») est déjà tranché depuis trente ans, et elle recadre la question sur ce qui reste vraiment inconnu — la dose, le coût, la nature du contenu et son interaction avec le volume. Elle évite ainsi de refaire une découverte de 1995 et fournit une proposition de mission complète, prête à être lancée, avec ses critères de clôture. C'est une carte fiable pour construire la suite.

## Notes de vérification

Voir la synthèse technique et le dossier de preuves (identifiants des expériences et des rapports). Mission 077 : aucune expérience exécutée (quota de développement 0), aucune hypothèse nouvelle ; travail de novelty-check (recherches web et ressources proposées par les trois agents, avec lecture complète ou partielle selon les cas) ; l'état expérimental cité (234 et 235 EXPERIMENT_VALID, 233 INVALID, 232 EXECUTED_UNVALIDATED) est celui vérifié par l'opérateur le 30/11 et n'a pas été ré-établi ; une source (Robins & McCallum 1999, escholarship) a renvoyé HTTP 403 et n'est pas citée ; trois sources seulement sont en état [URL_OK] sans lecture et sont traitées comme pistes, jamais comme preuves. Gate final de session : LIVRABLE_REJECTED.
