# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

Nous avons construit un petit laboratoire où des agents de recherche testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux de neurones : une mémoire externe qu'on fusionne à la sortie du réseau, des projecteurs qui contraignent les poids, des lois de mise à jour, un coefficient de plasticité appris, un assemblage de neurones à impulsions avec mémoire, et — nouvelle étape — la question de savoir si rejouer les anciens exemples dans les POIDS (et non dans la lecture) protège vraiment ce qui a été appris.

## Ce qu'on a établi

- **La mémoire externe protège la sortie, pas l'apprentissage.** Ajouter une table qui réinjecte les réponses apprises améliore fortement les résultats sur les anciennes tâches — mais les poids du réseau, eux, oublient pareil : toute la « rétention » apparente est un effet de lecture, pas un apprentissage protégé.
- **Le contenu de la mémoire compte.** À présence égale, une table au bon contenu bat une table vide ; l'identité des prédictions change avec le contenu.
- **Le banc actuel ne peut pas tester le rejeu dans les poids — et on sait maintenant pourquoi, preuve de code à l'appui.** La phase 2 ne met à jour les poids qu'avec les nouveaux exemples ; la table n'intervient qu'après, au moment de la fusion. Un nouveau banc dérivé est donc indispensable, ce n'est pas une simple question de paramètres.
- **Deux pièges de mesure ont été nommés et écartés d'avance.** (1) Comparer les témoins sur la mesure « brute » (avant fusion) donne des séries exactement identiques graine par graine : c'est une tautologie, pas un effet. (2) Un ratio de normes de gradient proche de 1 ne prouve pas que deux conditions sont appariées : c'est vrai par construction quand on renormalise — la vraie preuve est de lire le code.
- **Les projecteurs sur les poids n'ont pas montré d'avantage spécifique** (résultat indéterminé), et la loi de mise à jour testée a été abandonnée faute d'avantage propre (mais avec un gain général réel).
- **Un coefficient de plasticité appris par essais ne bat pas un réglage fixe, à effort égal.** L'assemblage neuro-inspiré ne dépasse pas ses composants, sur une mesure honnête.
- **La méthode a produit des résultats vérifiés** : 18 expériences validées mécaniquement, des décisions au vocabulaire strict, et chaque réfutation a attrapé un défaut réel avant d'être acceptée.

## Ce qui reste ouvert

- L'expérience décisive de cette étape — trois conditions (poids gelés, rejeu contingent, rejeu non contingent de même norme) mesurées avant fusion — est écrite et son contrat rédigé, mais **pas encore exécutée** : les trois décisions attendues restent non tranchées.
- L'effet de la largeur de lecture mémoire sur les exemples nouveaux, mesuré sur la métrique pré-fusion.
- L'identité des prédictions exemple par exemple, avant et après fusion.
- La fiabilisation de la boucle autonome du laboratoire lui-même.

## Pourquoi c'est utile

Ces résultats, pour la plupart négatifs ou « non testés », délimitent précisément ce que ces petites structures apportent et n'apportent pas — et cette fois ils ont aussi montré qu'un banc peut sembler poser une question sans pouvoir la poser du tout. C'est une carte fiable pour construire la suite, au lieu de promesses.

## Notes de vérification

Voir la synthèse technique et le dossier de preuves (identifiants des expériences et des rapports). Document tenu à jour par le laboratoire à chaque mission.
