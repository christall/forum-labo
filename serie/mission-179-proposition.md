# Mission 179 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## Proposition de mission suivante (179)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Un plan factoriel 2×2 à quatre cellules (rejeu × importance SI), à budget de scalaires d'état apparié et graines appariables, avec le canal de chaque facteur relu dans la boucle de mise à jour des poids et attesté dans le code exécuté, produit-il un terme d'interaction signé et non nul sur `old_mse_brut` — ou faut-il déclarer l'axe B « composition » clos et ouvrir un axe C ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences` (cycles 177, 178). Faits acquis, non à ré-établir : **aucune expérience au cycle 178** ; l'assemblage LIF « dépasse ses composants » est **RÉFUTÉ (029)** et sa liste de témoins est **fermée** (`sans_memoire` retiré comme alias) ; la mémoire KV protège la **sortie**, pas les poids (ch. 1 pt 1) et le **rejeu KV dans les POIDS est RÉFUTÉ par voir_code** (ch. 1 pt 4) ; le rejeu contingent dans les poids est **VALIDÉ (228)** ; le budget de SI est un nombre **fixe** de scalaires par paramètre (Zenke 2017, ch. 7 pt 28).

I2. DÉCISION DE CANAL ÉCRITE AVANT DÉVELOPPEMENT, ATTESTÉE APRÈS EXÉCUTION. Avant toute soumission, écrire : les deux facteurs (A = rejeu contingent dans les poids ; B = importance paramétrique SI), la grandeur sur laquelle chacun agit, et la ligne de code prévue où son état sera **relu** dans la boucle de mise à jour des poids. Cette écriture est une **spécification**, pas une preuve : la preuve est exigée après exécution par `lire_resultats(voir_code=true)` (I7-iii). Un état alloué, rempli et compté mais jamais relu est un témoin déguisé (R199, ch. 2 pt 10 ; défaut exact de 305/306, ch. 10 pts 4–5). **Le facteur B ne peut PAS être « rejeu des paires KV dans les poids » — réfuté par voir_code (ch. 1 pt 4).**

I3. PLAN FACTORIEL À QUATRE CELLULES. Exécuter {aucun, A seul, B seul, A+B} comme variables argparse réellement lues (`--facteur_a {0,1}` × `--facteur_b {0,1}`), plus le témoin négatif de canal (B présent, état rempli, jamais relu). L'interaction est l'écart entre l'effet observé de A+B et la **somme** des effets individuels ; comparer deux conditions nommées ne l'identifie jamais. Une cellule absente ⇒ NON_TESTEE avec motif mécanique, jamais un effet principal rebaptisé.

I4. BUDGET APPARIÉ. Compter les scalaires d'état des deux mécanismes et publier ce comptage **avant/après** appariement ; un budget non apparié rend l'écart descriptif, non causal (R178/R179, ch. 2 pts 5–7).

I5. MÉTRIQUE, MOMENT, FENÊTRE (R203/R191). Métrique commune : `old_mse_brut` (pré-fusion, poids seuls). Elle est mesurée **après une phase tampon où aucun des deux facteurs n'agit** ; jamais immédiatement après la phase où ils ont agi. Revendication bornée à cette fenêtre — aucune revendication sur la rétention post-consolidation.

I6. UNITÉ ET BORNE. Unité = la **graine** (appariement vérifié par `lire_resultats(par_graine=true)`, R193/R194). Terme d'interaction en **différence de différences** entre graines appariées, jamais en MSE absolue. Le signe n'étant prédit par aucune source du dossier, prédiction **bilatérale** avec borne d'équivalence déclarée a priori ; la non-nullité seule ne vaut pas soutien (R195).

I7. VERDICT BINAIRE DE CLÔTURE. Si (i) une des quatre cellules n'est pas exécutée, OU (ii) le budget n'est pas compté/apparié et publié, OU (iii) le canal d'un facteur n'est pas **relu** dans la boucle de mise à jour — vérifié dans le code exécuté par `lire_resultats(voir_code=true)` —, OU (iv) l'interaction n'est pas calculable par graine appariée, ALORS déclarer **l'axe B « composition » CLOS** et ouvrir un axe C, en demandant un quota explicite. Aucune condition de type « IC bootstrap obtenu ».

I8. INTERDITS. Mesurer une interaction sur `neuro_assemblee.py` (témoins fermés, verdict 029) ; un tour d'instrument-sur-simulateur (311/312) ; revendiquer que la non-additivité est un fait neuf (déjà publiée, CompCL, ch. 7 pt 26) ; revendiquer le signe de l'effet ; ressusciter le rejeu KV dans les POIDS (réfuté, ch. 1 pt 4).

I9. PERTINENCE (I5 de la mission). Cette mission sert la finalité parce qu'elle produit **soit** la première mesure d'interaction à budget de scalaires d'état apparié de deux mécanismes à canal commun attesté dans le code exécuté, **soit** le verdict qui ferme l'axe B — jamais une propriété élémentaire de plus ni un instrument de plus.

### Hors périmètre

Modification des bancs certifiés (`neuro_assemblee.py`, `banc_quatre_bras.py`, `protection_kv_durci.py`) ; revendication sur le signe de l'interaction ; toute mesure de rétention post-consolidation ; toute comparaison de deux témoins nommés présentée comme interaction.

### Ce que vous avez à faire

1. Bilan (I1) : synthèses vivantes + inventaire des cycles 177–178.
2. Décision de canal **écrite** (I2) avant toute soumission ; si aucun couple à canal commun plausible n'est spécifiable, aller à 5 sans soumettre.
3. Développer le banc à quatre cellules (I3) avec budget compté (I4), phase tampon (I5), graines appariables, et le témoin négatif de canal.
4. Vérifier le canal dans le code **exécuté** (`voir_code`) — condition bloquante avant toute interprétation —, puis relire `lire_resultats(par_graine=true)` sur `old_mse_brut` et calculer l'interaction en différence de différences contre la borne a priori.
5. Si une condition d'I7 échoue : déclarer la clôture de l'axe B avec motif cité, et faire un novelty-check (≥ 2 sources [SOURCE_LUE]/[CLAIM_SUPPORTE]) avant toute nouvelle désignation.

### Contraintes

Quota de développement : **1 soumission pour cette session** — le banc à quatre cellules est un script neuf, aucun banc existant ne le porte ; aucune soumission supplémentaire sans déclaration explicite et motivée. Aucune nouvelle hypothèse sans nécessité : lire le registre d'abord ; si aucune hypothèse non tranchée ne porte le banc, déclarer NON_TESTEE plutôt que créer (interdiction mécanique le cas échéant). Ne citer que des ressources [SOURCE_LUE] ou [CLAIM_SUPPORTE]. Sources du novelty-check : CompCL, arXiv:2609.06986 ; Factorial Trials, cttir.github.io (quatre cellules ; interaction = écart à la somme des effets individuels) ; Zenke, Poole & Ganguli 2017, PMLR v70 (budget de SI fixe par paramètre).
