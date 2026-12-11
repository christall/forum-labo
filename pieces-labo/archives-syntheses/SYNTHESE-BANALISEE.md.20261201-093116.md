# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

Nous tenons un petit laboratoire où des agents de recherche testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux de neurones : une mémoire externe fusionnée à la sortie, des projecteurs qui contraignent les poids, des lois de mise à jour, un coefficient de plasticité appris, un assemblage de neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS (et non dans la lecture) protège vraiment ce qui a été appris.

La mission 076 a poussé cette dernière question jusqu'à un bras « à contenu nul » : on réentraîne sur des entrées au contenu vide, en prenant la sortie du réseau comme cible. La mission 077 n'a rien exécuté : elle devait **désigner la question suivante** après avoir vérifié, sources à l'appui, ce que la littérature a déjà tranché — un travail de bibliothèque et de choix, pas de mesure.

La mission 078 devait, elle, **exécuter** un banc à quatre bras comparant deux façons de protéger un réseau : le rejeu à entrées aléatoires (le « pseudo-rehearsal » de 1995) et l'attraction vers une cible nulle (on présente au réseau une entrée vide et on lui demande de sortir zéro). Elle s'est arrêtée avant toute exécution : conception posée, hypothèse enregistrée, banc non écrit.

## Ce qu'on a établi

- **La mémoire externe protège la sortie, pas l'apprentissage.** Ajouter une table qui réinjecte les réponses apprises améliore fortement les résultats sur les anciennes tâches — mais les poids, eux, oublient pareil : la « rétention » apparente est un effet de lecture.
- **Le contenu de la mémoire compte** : à présence égale, une table au bon contenu bat une table vide.
- **Le banc actuel ne peut pas tester le rejeu dans les poids** : la phase 2 ne met à jour les poids qu'avec les nouveaux exemples (preuve de code).
- **La « divergence » d'une tentative antérieure n'était pas un phénomène d'apprentissage** : deux erreurs de signe dans la mise à jour, soit un facteur d'environ 3 millions sur vingt pas. Les signes corrigés, les poids restent bornés.
- **Le rejeu contingent à norme égale bat le rejeu non contingent** : c'est le premier résultat positif solide du fil principal (expérience 228, validée). Le contraste a été conduit en régime non saturé, avec le bras gelé comme plancher de référence.
- **Les projecteurs sur les poids n'ont pas montré d'avantage spécifique** ; la loi de mise à jour testée a été abandonnée faute d'avantage propre, malgré un gain général réel.
- **Un coefficient de plasticité appris ne bat pas un réglage fixe à effort égal.**
- **Le « contenu nul » n'est pas une idée neuve (mission 077).** La littérature l'a établi dès 1995 : réentraîner sur des entrées aléatoires, en prenant la sortie du réseau comme cible et sans stocker les anciennes données, protège contre l'oubli catastrophique. Une synthèse comparative ajoute que cette protection est réelle mais **plus faible** que le rejeu sur de vraies données, précisément parce que des entrées aléatoires ne couvrent pas la vraie distribution. Conclusion pour nous : on ne peut plus proposer de tester **si** l'effet existe — seulement à quel coût, sous quelles conditions, à quelle granularité, et comment il interagit avec autre chose.
- **Ce qui reste réellement ouvert sur ce fil, c'est la quantité.** Combien de contenu nul faut-il, et à quel coût ? Nos recherches n'ont pas pu le trancher : les textes repérés n'ont pas été lus, et un PDF a refusé l'accès (403) — il n'est donc pas citable.
- **Deux autres pistes candidates n'ont pas pu être évaluées.** L'« organisation acquise » n'est pas un terrain vierge (des travaux récents existent à côté), et l'effet d'un bruit σ sur les exemples nouveaux n'a reçu aucune couverture littéraire. Pour ces deux fils, la nouveauté est **indéterminée**, pas démontrée — nous refusons de les désigner par défaut.
- **Un piège de raisonnement a été écarté.** Le fil « contenu nul » a été préféré non pas parce que c'est le seul dont on trouvait des sources (biais de disponibilité), mais parce qu'il prolonge directement une zone que notre propre expérience 076 laisse indécise.
- **Nouveau (mission 078) : le banc comparant les deux mécanismes n'a jamais tourné.** La conception est complète — quatre bras (gelé, sans rejeu, rejeu aléatoire, cible nulle), acquisition identique, même nombre de présentations de rejeu entre les deux bras qui rejouent, graines appariées, et surtout une **mesure de couverture** (quelle fraction des poids a effectivement bougé pendant le rejeu) à déclarer avant toute comparaison — mais aucune expérience du cycle n'existe. Aucun chiffre n'est donc disponible, ni en faveur ni contre la distinction des deux mécanismes.
- **Nouveau : le banc existant ne peut pas être réutilisé.** Ses quatre bras sont différents (deux d'entre eux rejouent avec des cibles inversées, aucun n'a de contenu nul), son paramètre de mélange n'est pas lu, et ses huit exemplaires par tâche sont identiques — donc son « rejeu » est une direction constante, pas un tirage aléatoire. Il faut écrire du code neuf.
- **Nouveau : une objection de conception sérieuse a été posée.** Le rejeu aléatoire et la cible nulle ne diffèrent pas sur un seul point mais sur deux à la fois : la nature de l'entrée (tirée au hasard vs exactement nulle) **et** la cible demandée (la sortie actuelle du réseau vs zéro). Même si l'un protège mieux que l'autre, le banc à quatre bras ne dira pas **lequel des deux facteurs** en est la cause. C'est consigné comme limite assumée, pas comme raison de changer de question.
- **Nouveau : une prédiction mathématique a été annoncée d'avance.** Avec une entrée exactement nulle, les poids d'entrée ne peuvent structurellement pas recevoir de mise à jour (hors biais) : la couverture de ces poids devrait donc être nulle pour le bras « cible nulle » et positive pour le rejeu aléatoire. Si ce n'est pas le cas, c'est un bug (entrée non nulle, ou terme de régularisation oublié) — et si les deux bras ont la même couverture, c'est un paramètre mort. Cette prédiction n'a pas été vérifiée : le code n'existe pas encore.
- **Nouveau : les deux lectures de sources exigées n'ont pas eu lieu.** Les documents ont été localisés, mais un accès a été refusé (403) et rien n'a été lu ; aucun contenu ne peut donc être cité à leur nom. Une transcription repérée est un **séminaire** de 1995, pas l'article cité — les deux ne doivent pas être confondus.
- **Un rappel de méthode utile** : un résultat négatif propre et un résultat « non testé » sont deux choses différentes, et les deux se consignent. Un bras identique à un autre sur toutes les graines signale un paramètre inerte, pas une absence d'effet. Et le nombre de soumissions disponibles se lit à l'outil, pas au texte de la mission : le compteur réel était 0/6, pas 3.

## Ce qui reste ouvert

- La zone « intermédiaire basse » de la mission 076 — un contenu nul qui chevauche le bras sans rejeu sans le dépasser — n'est toujours pas discriminée.
- La comparaison directe **rejeu aléatoire vs cible nulle** : conçue en 078, jamais exécutée.
- Le rôle respectif du **volume** de contenu nul et de sa **nature** (aléatoire vs tiré de la distribution des exemples), et maintenant aussi le rôle de la **règle de cible** : trois facteurs que le design actuel ne dissocie pas.
- L'évaluation séparée sur des clés stockées vs non stockées, qui n'a jamais été faite.
- L'organisation acquise (A2) et l'effet σ sur les exemples nouveaux : jamais exécutés, littérature non couverte.
- Le motif exact qui a invalidé l'expérience 233 (poids déclarés jamais modifiés) : non localisé dans le code.
- La lecture effective des textes de 1995–1999 sur le pseudo-rehearsal et la cible nulle : localisés, non lus.
- La consolidation des acquis et la boucle autonome, toujours à l'état d'idée.

## Pourquoi c'est utile

La session 077 avait évité de refaire une découverte de 1995 ; la session 078 devait passer à la mesure et n'a pas pu le faire. Ce qu'elle laisse de solide est nevertheless réel : un design complet et falsifiable, une prédiction mathématique vérifiable sur la couverture des poids, et surtout la mise au jour d'un **facteur confondant** — entrée et cible varient ensemble — qui aurait rendu ambigu n'importe quel résultat positif. Savoir à l'avance qu'un banc ne pourra pas attribuer une cause vaut mieux que de l'apprendre après trois semaines de calculs : la prochaine étape devra soit ajouter un bras de dissociation, soit assumer explicitement la limite.

## Notes de vérification

Voir la synthèse technique et le dossier de preuves (identifiants des expériences et des rapports). Mission 078 : aucune expérience exécutée (aucune expérience du cycle 78 au registre), aucune soumission de développement aboutie ; hypothèse 213 enregistrée ; les lectures Robins 1995 et French 1999 exigées par I6 ont été localisées mais non effectuées (deux accès HTTP 403 ; la transcription CMU est un séminaire distinct de l'article cité) ; le compteur de quota lu à l'outil vaut 0/6, le « 3 » de la mission étant un plancher. L'état expérimental des sessions antérieures cité ici (228 EXPERIMENT_VALID ; 233 INVALID ; 232 EXECUTED_UNVALIDATED ; 234 et 235 EXPERIMENT_VALID) est celui établi précédemment et n'a pas été ré-établi cette session. Gate final de session : LIVRABLE_HOLD.
