# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

Nous avons construit un petit laboratoire où des agents de recherche testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux de neurones : une mémoire externe qu'on fusionne à la sortie du réseau, des projecteurs qui contraignent les poids, des lois de mise à jour, un coefficient de plasticité appris, un assemblage de neurones à impulsions avec mémoire, et — étape en cours — la question de savoir si rejouer les anciens exemples dans les POIDS (et non dans la lecture) protège vraiment ce qui a été appris.

Cette session (mission 064) devait créer un banc à quatre bras (poids gelés, sans rejeu, rejeu contingent, rejeu non contingent) dérivé du script d'une expérience précédente invalidée. Le banc n'a pas été créé : l'appel unique de création a été volontairement préservé, mais la session a produit un diagnostic complet et chiffré de la source.

## Ce qu'on a établi

- **La mémoire externe protège la sortie, pas l'apprentissage.** Ajouter une table qui réinjecte les réponses apprises améliore fortement les résultats sur les anciennes tâches — mais les poids du réseau, eux, oublient pareil : toute la « rétention » apparente est un effet de lecture, pas un apprentissage protégé.
- **Le contenu de la mémoire compte.** À présence égale, une table au bon contenu bat une table vide ; l'identité des prédictions change avec le contenu.
- **Le banc actuel ne peut pas tester le rejeu dans les poids — preuve de code à l'appui.** La phase 2 ne met à jour les poids qu'avec les nouveaux exemples ; la table n'intervient qu'après, au moment de la fusion.
- **Nouveau, et important : la « divergence » de la tentative précédente n'avait rien de mystérieux.** Le code exécuté ajoutait au lieu de soustraire les deux termes de la mise à jour (deux erreurs de signe). Recalculé à la main, cela multiplie l'écart par 2,1 à chaque pas, soit environ un facteur 3 millions sur vingt pas : d'où une mesure d'erreur à 698 869 contre 0,0975 pour le bras gelé. Ce n'est pas un phénomène d'apprentissage, c'est de l'arithmétique.
- **Nouveau : avec les deux signes corrigés, l'écart se contracte** (facteur −0,1, donc inférieur à 1 en valeur absolue) : les poids restent bornés. C'est une prédiction de contrôle vérifiable : si le futur banc ne donne pas des poids bornés sur le bras « rejeu contingent », c'est que le signe est encore faux.
- **Nouveau : la métrique proposée pour remplacer le ratio de normes existe déjà dans l'ancien code** (le cosinus entre le gradient de rejeu et celui de l'apprentissage nouveau) : il suffit de la publier. Le ratio de normes, lui, est mal défini et redondant — son retrait est justifié.
- **Nouveau : trois pièges de mesure sont identifiés d'avance.** (1) Dans l'ancien banc, le bras « gelé » ne fait aucun pas de phase 2 : il mesure en réalité la fin de la phase 1. (2) Les deux tâches y partagent exactement les mêmes entrées, donc les deux gradients sont colinéaires par construction : le résultat ne dirait rien d'un cas où les tâches sont indépendantes. (3) La mesure dépend de la durée d'exposition aux nouveaux exemples, qui n'est pas déclarée comme variable.
- **Nouveau : un risque de contrat subsiste.** Le vérificateur avait invalidé la tentative précédente en découpant le nom du poids ; renommer les poids ne garantit pas d'éviter le même motif, car le mécanisme exact n'est pas prévisible depuis le contrat.
- **Deux pièges de mesure déjà connus restent valables** : comparer les témoins sur la mesure brute avant fusion donne des séries identiques graine par graine (tautologie) ; un ratio de normes proche de 1 ne prouve pas un appariement.
- **Les projecteurs sur les poids n'ont pas montré d'avantage spécifique** ; la loi de mise à jour testée a été abandonnée faute d'avantage propre (mais avec un gain général réel).
- **Un coefficient de plasticité appris ne bat pas un réglage fixe à effort égal.** L'assemblage neuro-inspiré ne dépasse pas ses composants sur une mesure honnête.

## Ce qui reste ouvert

- L'expérience décisive — quatre conditions appariées, mesurées avant fusion, sur des graines 1000-1004 — n'a **toujours pas été exécutée**. Aucun chiffre nouveau cette session.
- La création effective du banc, avec les poids nommés explicitement, les deux signes corrects et le cosinus de rejeu publié.
- Le statut du bras gelé (variation de poids nulle en phase 2) : prédit par le calcul, jamais attesté par une expérience validée.
- L'effet de la largeur de lecture mémoire sur les exemples nouveaux, mesuré sur la métrique pré-fusion ; l'identité des prédictions exemple par exemple, avant et après fusion.

## Pourquoi c'est utile

Ces résultats, pour la plupart négatifs ou « non testés », délimitent précisément ce que ces petites structures apportent et n'apportent pas. Cette session ajoute une leçon de méthode : une divergence spectaculaire n'est pas une découverte, c'est souvent une erreur de signe — et on peut la réfuter avant d'exécuter quoi que ce soit, par un calcul à la main. C'est une carte fiable pour construire la suite.

## Notes de vérification

Voir la synthèse technique et le dossier de preuves (identifiants des expériences et des rapports). Session 064 : aucune expérience exécutée ; constats de code sur l'expérience 221 (`_candidat.py`, voir_code=true), relecture par graine de 221, calcul à la main C7 des deux récursions. Gate final de session : LIVRABLE_REJECTED.
