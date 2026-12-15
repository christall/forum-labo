# Mission 317 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (317)

### Question exacte

> Construire le banc T0 (nanoGPT MIT, Transformer décodeur ~0,3–1 M param., entraîné de zéro, tâches synthétiques à difficulté graduée), publier la grille en nombres, la baseline aléatoire par point, la courbe par tâche et le signal de progrès en formule, puis déclarer chaque famille graduée ou non graduée — sans engager de bras curriculum.

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire d'abord `lire_archives(PROGRAMME-RECHERCHE-20261214.md)` en entier (le banc T0 et son critère d'acceptation y sont fixés, §2), `lire_prototype(memoire-test)` (référence v007, p002, clôture prononcée §1), `inventaire_experiences` et `consulter_patrimoine` avant toute recherche web. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour. Le fil `memoire-test` est CLOS : ne pas le rouvrir, ne pas le re-mesurer.

I2. NOVELTY-CHECK PATRIMOINE-FIRST ET ANTI-DUPLICATION. Avant de construire : `consulter_patrimoine` (recherche « curriculum émergent », « progrès d'apprentissage », « BabyLM », « IMGEP ») puis `chercher_web` + `proposer_ressource` sur la QUESTION TESTÉE de Q1 (l'échantillonnage piloté par le progrès bat-il, à budget de tokens strictement égal, l'ordre aléatoire et le curriculum prescrit sur un petit Transformer entraîné de zéro ?). Écrire un verdict sourcé : déjà établi / partiellement établi / ouvert. Si un banc T0 déjà publié existe (même à une autre échelle), le citer et NE PAS le reconstruire. Si le contraste émergent-vs-aléatoire est déjà tranché par une source lue, documenter l'antériorité avec ses sources et s'arrêter SANS banc.

I3. ÉTUDE PRÉALABLE OBLIGATOIRE. Avant tout code : (a) lire au moins une source réelle sur la question testée ([SOURCE_LUE], contenu résumé en une phrase) — les sources citées au tour 5 (alphaXiv 2601.21698, arXiv 2506.11300) ne sont pas lues et ne sont pas citables ; (b) lecture effective du `LICENSE` (MIT) et de `model.py` de nanoGPT avant toute récupération ; (c) établir par écrit si la question a déjà été tranchée, avec verdict. N'exécuter le banc que sur un aspect NON établi ; si tout est établi, la mission documente et s'arrête.

I4. ORDRE DE LA GRILLE DE DÉCISION (non permutable). (i) publier la grille en NOMBRES par famille (au moins 3 points par famille, au moins 50 exemples par point — exigence de lisibilité, pas une valeur imposée : 4/8/16/32, 1/2/3/4, 5/7/11/13 sont des exemples de forme) ; (ii) mesurer la baseline aléatoire (entraînement aléatoire standard, reproduite et publiée) à CHAQUE point, par tâche ; (iii) publier par tâche la précision à chaque point ; (iv) déclarer chaque famille GRADUÉE ou NON GRADUÉE. « Zone utile » se définit par la courbe MESURÉE : elle ne peut pas être un prérequis de la déclaration. Les seuils 0,5 / 0,2 sont une proposition révisable sur les chiffres du rapport T0, pas une valeur imposée.

I5. BUDGET EFFECTIF ET CENSURE AU PLAFOND (critères de VALIDITÉ). Le rapport T0 publie, par bras et par point, le nombre de **tokens effectivement vus** (pas planifié) ; tout écart entre bras invalide la comparaison (R330, R326). Le critère d'acceptation du §2 a deux membres : « deux exécutions même graine → mêmes courbes » est un critère de reproductibilité, vérifié et publié ; « la baseline dépasse le hasard sur au moins une tâche » est signalé comme TENSION — il ne qualifie PAS le banc entier, le rapport publie par tâche. Censure au plafond (§6) : si la baseline sature sur tous les points d'une famille, la famille est déclarée NON INFORMATIVE avant tout bras curriculum.

I6. SIGNAL ÉMERGENT EN FORMULE. Le rapport T0 définit le signal « progrès d'apprentissage » en formule écrite AVANT tout bras : fenêtre de mesure, bandes de difficulté, seuil de progrès, recalcul en ligne ou non. Sans cette formule, « émergent » reste un mot et Q1 ne peut pas être lancée.

I7. RÉGIME ET FINALITÉ. Régime A (développement) déclaré. Cette mission sert la finalité parce qu'elle construit le banc reproductible sur lequel se mesurera, à budget de tokens égal, si changer le processus d'apprentissage d'un Transformer entraîné de zéro produit un gain de compétence — l'axe consigné (AMBITION.md §14) jamais démarré. Critère de clôture : le rapport T0 existe, publie grille/baseline/tokens effectifs/signal en formule et le verdict graduée/non graduée par famille ; aucun bras curriculum n'est engagé avant la Porte 1.

### Hors périmètre

Lancer Q1 (bras aléatoire/prescrit/émergent), rouvrir `memoire-test`, proposer de nouvelles hypothèses, dépenses externes, toute mesure sur table bornée ou distance de pile.

### Ce que vous avez à faire

1. Lire les sources vivantes (I1), faire le novelty-check patrimoine-first puis web sur la question testée (I2), lire au moins une source réelle et le LICENSE/model.py de nanoGPT (I3).
2. Construire `banc-t0/` : protocole versionné (dimensions, pas, graines, métriques), nanoGPT décodeur ~0,3–1 M param., tâches synthétiques (copie, Dyck, modulaire) à difficulté graduée par longueur, coût mesuré en tokens.
3. Publier la grille en nombres, mesurer la baseline aléatoire par point et par tâche, publier les tokens effectivement vus, écrire le signal de progrès en formule, puis déclarer chaque famille graduée/non graduée (I4–I6).
4. Rédiger le rapport T0 avec le verdict d'antériorité, la tension du §2 signalée, et la décision de clôture ou de passage à Q1.

### Contraintes

Quota de développement : tel qu'affiché par la session (ne pas dépasser). Hypothèses : aucune nouvelle sans `proposer_hypothese` préalable. Régime A. Aucun marqueur de résultat ne s'écrit sans fait du registre. La proposition 317 est lancée telle quelle par l'enchaîneur.
