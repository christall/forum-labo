# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

Nous avons construit un petit laboratoire où des agents de recherche testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux de neurones : une mémoire externe qu'on fusionne à la sortie du réseau, des projecteurs qui contraignent les poids, des lois de mise à jour, un coefficient de plasticité appris, un assemblage de neurones à impulsions avec mémoire, et — nouvelle étape — la question de savoir si rejouer les anciens exemples dans les POIDS (et non dans la lecture) protège vraiment ce qui a été appris.

Cette session (mission 062) devait rejouer ce contraste avec des noms de poids explicitement déclarés (« W » et « b »). Aucune exécution n'a eu lieu : le banc nommé dans la mission n'est pas accessible aux outils du laboratoire.

## Ce qu'on a établi

- **La mémoire externe protège la sortie, pas l'apprentissage.** Ajouter une table qui réinjecte les réponses apprises améliore fortement les résultats sur les anciennes tâches — mais les poids du réseau, eux, oublient pareil : toute la « rétention » apparente est un effet de lecture, pas un apprentissage protégé.
- **Le contenu de la mémoire compte.** À présence égale, une table au bon contenu bat une table vide ; l'identité des prédictions change avec le contenu.
- **Le banc actuel ne peut pas tester le rejeu dans les poids — et on sait maintenant pourquoi, preuve de code à l'appui.** La phase 2 ne met à jour les poids qu'avec les nouveaux exemples ; la table n'intervient qu'après, au moment de la fusion. Un nouveau banc dérivé est donc indispensable, ce n'est pas une simple question de paramètres.
- **Nouveau, vérifié par l'outil : le banc « trois bras » nommé dans la mission n'existe pas dans le catalogue des scripts exécutables.** Onze scripts sont disponibles, aucun ne porte ce nom. Le seul code archivé de ce protocole est un script de développement d'une expérience précédente, invalidée.
- **Nouveau : l'échec de la précédente tentative venait bien du contrat, pas du script.** Le vérificateur compte les écritures de poids par le nom déclaré dans le contrat ; le script écrivait bien son poids, mais sous un autre nom que celui déclaré. Le correctif d'appariement des normes de gradient, lui, est bien présent dans le code relu.
- **Nouveau : ce banc-là ne pourrait de toute façon pas conclure.** Dans le code archivé, l'ancienne et la nouvelle tâche poussent dans des directions exactement opposées, sur deux dimensions seulement : le « rejeu » se réduit alors à freiner ou inverser l'apprentissage nouveau. Un résultat, même valide mécaniquement, ne dirait rien de la contingence en général. Et la mesure est prise après la mise à jour d'apprentissage nouveau, donc elle ne mesure pas un effet « pur » du rejeu.
- **Deux pièges de mesure ont été nommés et écartés d'avance.** (1) Comparer les témoins sur la mesure « brute » (avant fusion) donne des séries exactement identiques graine par graine : c'est une tautologie, pas un effet. (2) Un ratio de normes de gradient proche de 1 ne prouve pas que deux conditions sont appariées : c'est vrai par construction quand on renormalise — la vraie preuve est de lire le code.
- **Les projecteurs sur les poids n'ont pas montré d'avantage spécifique** (résultat indéterminé), et la loi de mise à jour testée a été abandonnée faute d'avantage propre (mais avec un gain général réel).
- **Un coefficient de plasticité appris par essais ne bat pas un réglage fixe, à effort égal.** L'assemblage neuro-inspiré ne dépasse pas ses composants, sur une mesure honnête.

## Ce qui reste ouvert

- L'expérience décisive de cette étape — trois conditions (poids gelés, rejeu contingent, rejeu non contingent de même norme) mesurées avant fusion — n'a **toujours pas été exécutée**. Les trois décisions attendues restent non tranchées et cette session n'a produit aucun chiffre.
- Un préalable concret : obtenir un banc à trois bras réellement exécutable par les outils (relu dans le catalogue, ou produit par un développement autorisé), avec une géométrie où les deux tâches ne sont pas antiparallèles.
- Le statut du bras gelé (variation de poids nulle en phase 2) : attendu par lecture du code, jamais attesté par une expérience validée.
- L'effet de la largeur de lecture mémoire sur les exemples nouveaux, mesuré sur la métrique pré-fusion ; l'identité des prédictions exemple par exemple, avant et après fusion.

## Pourquoi c'est utile

Ces résultats, pour la plupart négatifs ou « non testés », délimitent précisément ce que ces petites structures apportent et n'apportent pas. Cette session ajoute une leçon de méthode : avant de rédiger un contrat contre un banc, vérifier que ce banc est réellement relu par les outils — et que sa géométrie permet de poser la question. C'est une carte fiable pour construire la suite, au lieu de promesses.

## Notes de vérification

Voir la synthèse technique et le dossier de preuves (identifiants des expériences et des rapports). Document tenu à jour par le laboratoire à chaque mission. Session 062 : aucune expérience exécutée ; constats d'interface (banc absent du manifeste des 11 scripts), relecture du code exécuté de l'expérience 221 et du registre (220 et 221 EXPERIMENT_INVALID).
