# SYNTHESE-TECHNIQUE — état après mission 206 (session LIVRABLE_HOLD)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (missions antérieures, archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (expériences antérieures, registre).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; le banc 330 (chap. 8) est INVALIDE_METHODOLOGIQUEMENT et ne tranche rien.

## Chapitre 2 — linéaires des pilotes B/C
Structure et fonctionnement : réseaux linéaires des pilotes B et C, protocoles d'oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique sous entraînement séquentiel — VALIDÉ (pilotes B/C, archives).
- Protection par rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique type SI seule — VALIDÉ (295) mais NON INTERPRÉTABLE.

## Chapitre 3 — LIF 64
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Propriétés de la couche LIF isolée — consignées dans les archives.
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs historiques recherche-ia
Structure et fonctionnement : bancs historiques de la série recherche-ia (grilles factorielles, témoins).
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (clôture restreinte à W1, W2 non testé, décision 272).
- Fil audit contrat↔metrics.json — CLOS (284/286/287/289 VALID, 285/288 INVALID).

## Chapitre 5 — composition rejeu contingent × importance paramétrique (SI), P=17
Structure et fonctionnement : réseau tanh 6→2→1 (P=17 : W1(6,2), b1(2), W2(2,1), b2(1)), MSE, SGD manuel lr=0.05, phase A = 200 pas sur A, ancrage des poids si si=1, phase B = 200 pas sur B avec rejeu contingent (mini-batch de 8 tiré dans A) si rejeu=1 et pénalité SI (Omega = somme des grad² + xi, lmb=0.5) si si=1, puis phase neutre de mesure (old_mse_brut sur A, new_mse sur B). Grille 2×2 (rejeu × si) × 16 graines.
Propriétés testées et résultats :
- Métrique d'interaction I_s dans 324 — MORTE : identique sur les 4 cellules à graine fixée alors que les primaires varient (60/64 lignes) ; INVALIDE comme mesure d'interaction (R210/R211).
- I_s recalculée DANS la boucle cellule (327) — MORTE à nouveau : I_s_cellule et I_s_new_cellule constantes ×4 cellules à graine fixée, primaires vivantes (seed 0 : 0.769/0.295/0.172/0.230). Le placement temporel est réfuté comme cause unique.
- Témoin de régression 'figee' dans 327 — NON EXÉCUTÉ (0 témoin à l'inventaire) : 327 ne départage pas placement vs formule.
- Contrôle de vivacité à deux niveaux (328, EXPERIMENT_VALID) — INVALIDE_METHODOLOGIQUEMENT pour l'objectif visé : le témoin 'figee' est exécuté (80 lignes) mais sa formule est écrite en dur comme identité nulle ⇒ ne reproduit pas la faute de 324.
- Métriques PRIMAIRES de 324 — VIVANTES et discriminantes (seed 0 : 0.7687/0.2953/0.1723/0.2301 ; seed 8 : 1.1593/0.4126/0.0664/0.2142) — acquis 196, confirmé 197.
- Mécanisme SI sur les primaires — ACTIF, signe contextuel : améliore old_mse_brut à rejeu=0 (0.7687 → 0.2953), le dégrade à rejeu=1 (0.1723 → 0.2301) — 196/197.
- Budgets d'état de 324 — VIVANTS : budget_etat_si = 17/0, budget_etat_rejeu = 56/0 sur seeds 0–15 (196).
- Point de calcul de I_s dans 324 — LOCALISÉ (197) : primaires émises DANS la boucle cellule, liste_I_s / liste_I_s_corrige accumulées HORS boucle cellule ⇒ défaut d'implémentation, pas un résultat d'interaction nulle (réserve : ligne de formule au-delà de la fenêtre 8000–11768).
- I_s_corrige dans 324 — IDENTIQUE à I_s sur les 60 lignes lues ; decal_term ≡ 0 ⇒ I5 non satisfait.
- Interaction rejeu × SI en RÉTENTION (329, 198) — ESTIMÉE, signe stable, magnitude variable : I_s_cellule positive 16/16 (0.043655 seed 12 → 0.802720 seed 8) ; moyenne +0.3876.
- Interaction rejeu × SI en ACQUISITION (329, 198) — HÉTÉROGÈNE : I_s_new_cellule change de SIGNE (10+/6− ; −0.126507 seed 0 … +0.224213 seed 6) ; moyenne +0.0498.
- Conclusion d'axe autorisée (198) — « interaction CONDITIONNELLE au régime d'acquisition », jamais « interaction positive » (O4).
- Incertitude de I_s — NON CALCULÉE : une seule valeur par graine (double différence 2×2) ⇒ seule une incertitude INTER-GRAINES est estimable ; aucun bootstrap exécuté en 198–206.
- Effet net de SI en composition — INDÉTERMINÉ puis REFUSÉ (199) : rétention favorable 16/16, acquisition de signe mixte (10+/6−), contrôle d'acquisition ABSENT par conception ; O4 exclut de qualifier cela de gain.
- VERDICT DE CLÔTURE du fil composition rejeu×SI (199, I10 écrit d'avance) — NON MESURÉE au sens strict : (a) IC bootstrap non exécuté, (b) non tranché, (c) I_s_new_cellule contredit le signe sur 6/16 graines. Fil DÉCLARÉ CLOS ; réouverture conditionnée (dérivée par cellule, identité 16/16, témoin modifiant aussi I_s_new_cellule, variances séparées, IC bootstrap seedé, novelty-check satisfait).
- Pseudo-IC « de main » (199) — INVALIDE_METHODOLOGIQUEMENT : deux intervalles identiques hors outil ne sont pas une convergence indépendante.
- Statistique inter-graines de I_s_cellule (199) — 16/16 strictement positives, min 0.043655 (seed 12), max 0.802720 (seed 8), moyenne 0.4066 ; IQR et médiane NON CERTIFIÉS dans la fenêtre relue.
- Appariement déclaré du banc 329 (199) — NON DÉMONTRÉ : 56 exemples de rejeu contre 17 paramètres SI, unités hétérogènes ⇒ « interaction à budget égal » reste conditionnel.
- Statut d'axe de la composition 1 — CLOS, inchangé en 200–206.
- Statut de I_s_cellule après l'audit 203 — NI « morte », NI « publiée sous le nom attendu » : PRÉSENTE sous son nom propre (11 clés, 128/128), CONSTANTE intra-groupe (×4 par graine) mais VARIABLE inter-graines (32 valeurs distinctes, min −0.7916, max 0.8027) ⇒ granularité d'émission par graine. Vocabulaire « dérivées mortes » RETIRÉ par son autrice.
- Montage P=17 comme contrainte de conception (204) — FAIT ARITHMÉTIQUE : 17 paramètres nommés (W1 12, b1 2, W2 2, b2 1) ⇒ une fraction d'isolation scalaire (0.5 vs 0.9) peut désigner le MÊME sous-ensemble selon l'ordre de sélection, rendant le facteur inerte par construction (schéma R214(b), reproduit par 325). Déclarer une LISTE DE NOMS, jamais un scalaire.
- Non-inertie d'un facteur d'isolation sur le montage P=17 — NON TESTÉE : aucune expérience du registre ne mesure un masque de paramètres sur ce montage ; c'était l'objet de la proposition 205.
- Effets principaux de `si` sur 327 (recalculs de la mission 206) — VIVANTS ET SIGNÉS : si|new_mse = +0.2317 (16/16 positifs, IC [0.1369 ; 0.3474]) ; si|old_mse_brut = −0.1298 (15/16 négatifs) ; rejeu|old_mse_brut = −0.4615 (16/16 négatifs) ; rejeu|new_mse = +0.0649 (15/16 positifs). Ce sont des RECALCULS depuis les primaires, PAS des champs publiés par 327 (aucune dérivée d'effet principal dans ses clés).
- Stabilité du signe de l'effet de `si` selon le régime de rejeu — NON SOUTENABLE au-delà de 327 : sur 327, effet de si positif 16/16 dans les deux régimes (rejeu=0 : +0.2079, IC [0.1152 ; 0.3221] ; rejeu=1 : +0.2555, IC [0.1527 ; 0.3778]) ; sur 329 (EXPERIMENT_VALID, 128 enregistrements, 16 graines, témoin='principal', old_mse_brut), effet de si à rejeu=0 = +0.323704 (16/16 positifs) et à rejeu=1 = −0.063862 (2/16 positifs, min −0.1649, max +0.0664) ⇒ LE SIGNE CHANGE avec le régime de rejeu sur 329. Conclusion autorisée : un effet principal mesuré sur un seul régime est CONDITIONNEL à ce régime et ne se généralise pas.

## Chapitre 6 — composition KV × rejeu (325, 326, puis 330)
Structure et fonctionnement : banc KV × rejeu (325 et 326, EXPERIMENT_VALID, mission 193) ; table KV alimentée en phase 1, gelée en phase 2 ; métriques post-fusion. La mission 201 a produit un troisième banc (330) destiné à lever le gel de P2 ; statut INVALIDE_METHODOLOGIQUEMENT (chap. 8).
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ : MSE primaires identiques entre kv=0 et kv=1 à rejeu et graine fixés.
- old_mse_fusion de 325 comme mesure de rétention — INVALIDE_METHODOLOGIQUEMENT : (1−λ)·y_net + λ·yA avec lam=0.5 si kv, keys=uA, values=yA posés AVANT la phase 1 ⇒ injection d'oracle de A, pas une interaction de mécanismes.
- I_s_fusion (325) et I_s_brut (326) — MORTES : constantes entre cellules (326 : 0.000037 principal / 0.006142 kv_exacte dans les quatre cellules), cause = table KV gelée en phase 2.
- Trois affirmations de 194 réfutées par le code — RÉFUTÉES : « K/V jamais mis à jour » (faux) ; « 326 résout O8 » (faux, budget_ecart hétérogène) ; « seuil absolu de vie gravé a priori » (non calibré).
- Composition KV × rejeu sur 325/326 — NON TRANCHÉE.
- Acquisition sous 330 (201, 16 graines, 60/80 lignes) — DÉGRADÉE PAR CHAQUE FACTEUR SÉPARÉMENT, sans inversion : new_mse dégradée 16/16 par kv seul (seed 0 : 0.023389 → 0.4676 ; seed 14 : 0.0430 → 1.7046) et 16/16 par rejeu seul (seed 0 : 0.023389 → 0.270015 ; seed 8 : 0.034071 → 0.892556).
- Conséquence O4 sur 330 — AUCUN BÉNÉFICE NET REVENDICABLE (I8 : un gain de rétention payé en acquisition n'est pas un gain).
- Composition KV × rejeu après 206 — TOUJOURS OUVERTE (I10) : le verdict invalide une preuve, il ne prouve pas l'absence d'effet. Preuve manquante : banc séparant les trois mécanismes confondus de 330.

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité de la mission 203
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, EXPERIMENT_VALID, dossier experiences_labo/dev-20261208-120419-455074/sortie, 128 enregistrements = 32 couples (temoin, seed) × 4 cellules, 16 graines, témoins 'principal' et 'figee'), relisant la dérivation de la double différence sur 4 cellules rejeu × si. Code exécuté _candidat.py (8798 car.) : boucles for rejeu in (0,1): for si in (0,1) avec old[(rejeu,si)] affecté juste après la mesure, puis dérivées calculées DANS la boucle graine, APRÈS les 4 cellules, à partir de leurs primaires. La mission 203 (lecture seule, quota 0) a tranché la question de la FORMULE par lecture du code exécuté et recalcul sur l'artefact complet.
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203, inventaire par outil) — ONZE clés, pas trois : I_s_cellule, I_s_new_cellule, diff_simple, diff_simple_si, new_mse, old_mse_brut, rejeu, seed, si, temoin, vivacite_controle ; chacune 128/128. L'invariant I4 de la proposition 203 (« exactement trois colonnes ») est RÉFUTÉ : artefact d'affichage (R213 retournée).
- Formule de diff_simple (203, code exécuté) — ÉTABLIE : `diff_simple = old[(0,0)] - old[(1,0)]`, simple différence de deux primaires, si figé à 0 ; AUCUN terme croisé.
- diff_simple_si (203, code exécuté) — ÉTABLIE : `diff_simple_si = old[(0,0)] - old[(0,1)]`.
- Constance intra-groupe de diff_simple (203, recalcul) — CONFIRMÉE : 0/32 violation, écart max 0.0 sur 32/32 groupes. La constance ×4 (seed 0 = 0.596437 ×4, seed 8 = 1.092977 ×4, seed 9 = 0.215286 ×4, seed 12 = 0.386772 ×4) est la RÉPÉTITION ATTENDUE d'une grandeur qui ne dépend que de deux cellules sur quatre.
- diff_simple comparée au contraste croisé (203) — JAMAIS ÉGALE : 0/32 groupes d'égalité, écart max 0.8641. « La double différence est cachée sous diff_simple » — RÉFUTÉ.
- Dérivée d'interaction publiée sous son nom propre (203, code) — ÉTABLIE : `I_s_cellule = (old[(0,0)]-old[(1,0)]) - (old[(0,1)]-old[(1,1)])` (branche principal) ; `I_s_new_cellule` idem sur `new`. 329 publie une dérivée d'interaction sous le nom attendu.
- Identité dérivée↔arithmétique de I_s_cellule (203) — SATISFAITE 16/16 graines principal (0 écart) ; ÉCART MAX 1.194 sur les 16 graines figee ⇒ DEUX FORMULES DISJOINTES sous un même nom (figee négatif 64/64, principal positif 64/64).
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT : reproduit par construction la faute de point de calcul de 324 (`v = old[(1,1)]` au lieu de old[(0,0)]), d'où son signe négatif systématique ; ne branche pas I_s_new_cellule ⇒ contrôle d'acquisition ABSENT par conception.
- vivacite_controle de 329 (203, code) — MAL CÂBLÉ : teste l'écart des QUATRE PRIMAIRES, pas des dérivées ; vaut {1} sur 128/128 alors que les dérivées sont constantes sur 4 lignes ⇒ sans pouvoir discriminant sur la granularité qu'il paraît annoncer. Non invalidant.
- Moment d'émission des dérivées (203, code) — CONFORME à R217 : calculées et émises DANS la boucle graine, après les 4 cellules, à partir de leurs primaires ⇒ constance intra-groupe sans défaut de placement.
- Recalcul depuis les primaires publiées par graine (202, 60/64 lignes) — NON REPRODUCTIBLE sur au moins une graine : seed 8, old_mse_brut = 1.159331 / 0.412602 / 0.066354 / 0.066354 ⇒ recalcul 0.746729 contre 0.802720 publié (écart +0.055991) ; seeds 0 et 12 recalcul = publié. La 203 a établi la formule, pas l'origine de l'écart.
- Diagnostic « le défaut est dans la formule de double différence » — RÉFUTÉ et retiré par son auteur (198).
- Diagnostic « défaut de placement ou d'absence de variance des primaires » — RÉFUTÉ (primaires vivantes ×4 cellules, diff_simple vivante) ; une double différence 2×2 n'a qu'une valeur par graine.
- Critère de clôture « étendue inter-cellules de I_s non nulle » — RÉFUTÉ (198) : déclarerait MORT un banc correct. Critère correct = identité dérivée↔arithmétique par graine + variance inter-graines.
- Pré-enregistrement de valeurs attendues puis ré-exécution du même banc comme « prédiction falsifiable » — RÉFUTÉ (198) : reproductibilité de code, pas mesure d'interaction (anti-entonnoir I2).
- « L'IC bootstrap est structurellement hors d'atteinte » (199) — CONTESTÉ et REFORMULÉ : décision de cadrage sous I3/I7, PAS une impossibilité technique.
- new_mse(si=1) > new_mse(si=0) à rejeu fixé comme preuve d'interaction (199) — ÉCARTÉ : effet marginal de SI, ni substituable ni additionnable à l'interaction.
- Réexamen de 324 et 327 sous la grille « dérivée par graine répétée » — NON TESTÉ (proposé 197, non revérifié 200–206).
- Bilan de l'audit d'intégrité de 329 (202, complété 203) — PRÉALABLE À TOUTE COMPOSITION : une composition dont les dérivées ne coïncident pas avec leur recalcul depuis les primaires n'est pas citable. L'audit est un péage, pas un affinage du fil rejeu×SI.
- Conclusion autorisée sur la dérivée de 329 (203, I8) — au plus : « 329 publie diff_simple, qui ne dépend que de deux cellules sur quatre et n'est pas une interaction ; la dérivée d'interaction existe et est publiée sous son nom propre ». JAMAIS : « l'effet rejeu×si est nul », « I_s est faux », « 329 est invalide ».
- Fenêtre de code non lue en 203 — 8000–8798 car. (798 caractères) : la conclusion sur les formules et les clés est définitive (recalcul sur l'artefact complet) mais CONDITIONNELLE sur l'ORDRE des derniers appels d'émission.

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, dossier experiences_labo/dev-20261208-132629-342042, exécuté en 201 sous contrat 10 points : table KV mise à jour en P1 et NON gelée en P2, sans terme d'oracle yA en cellule principale, témoin déclaré au contrat, dérivée calculée dans la boucle cellule, identité arithmétique par graine comme critère d'acceptation. Lecture : 60/80 lignes.
Propriétés testées et résultats :
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 finale rendue en 201 par la Critique) ; aucune expérience valide relue.
- Témoin déclaré au contrat et effectivement exécuté (I5) — NON SATISFAIT : registre `témoins : —`, lire_resultats ne rend aucun témoin ; écrire le témoin dans `lignes` n'est pas l'exécuter au sens du contrat.
- Identité arithmétique par graine comme critère d'acceptation (I6) — NON ÉTABLIE comme certifiant la mesure : identité reproduite sur un artefact, pas sur une variation inter-cellules.
- Facteur kv — NON IDENTIFIÉ : append de slots, ni gel ni gradient ; trois mécanismes confondus.
- Métriques primaires de 330 — VIVANTES et discriminantes (chap. 6).
- Métrique dérivée d'interaction de 330 — NON PUBLIÉE : `_labo.serie('derivations')` jamais appelé ⇒ aucune valeur citable.
- Moment de mesure de old_mse_brut — CONFORME : mesurée APRÈS P2.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ : même fichier, même fenêtre ⇒ un seul raisonnement répété.
- « Le report de la soumission est une impossibilité » — RÉFUTÉ : 5 soumissions restaient disponibles.
- Conclusion autorisée sur la composition KV×rejeu — AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10), jamais « interaction nulle ».
- Conditions d'acceptabilité d'une 202 (posées 201, NON TESTÉES) — alternatives, pas résultats : séparer gamma ; ne pas réécrire la table post-P2 ; budget_kv variable selon kv ; témoin lisible et déclaré ; appeler `_labo.serie('derivations')`.

## Chapitre 9 — masque informé vs masque aléatoire apparié, puis masque × rejeu (fil désigné en 204, exécuté en 205 : expérience 331)
Structure et fonctionnement : fil successeur désigné par la mission 204, exécuté en 205 (expérience 331, EXPERIMENT_VALID, dossier experiences_labo/dev-20261208-141940-211404/sortie, 96 enregistrements, 16 graines appariées). Objet : sur le montage tanh 6→2→1 (P=17, chap. 5), comparer un masque d'isolation paramétrique choisi par un critère informé (attribution de gradient / sonde) à un masque ALÉATOIRE de densité égale, à vivier de tirage identique, avec un bras témoin non masqué ; banc factoriel tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1}, phases phase_A + phase_B. La mission 206 (désignation, quota 0, aucune soumission) en a fait le bilan par recalcul sur l'artefact.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » comme fait établi par la littérature — NON ÉTABLI : point CONTESTÉ (204). arXiv:2609.32771 (tableau E.7) rapporte informé 71.05 % contre aléatoire à coefficients appariés 47.13 % à acquisition égale ; arXiv:2610.12744 rapporte qu'à densité appariée le masque guidé par gradient fait ≤ le masque aléatoire de densité égale. Deux [CLAIM_SUPPORTE] en sens opposé.
- Cause de confusion identifiée dans la littérature (204) — VIVIER DE TIRAGE : à initialisation LoRA standard le gradient de lora_A est nul, donc un masque guidé par gradient ne tire que dans lora_B alors qu'un masque aléatoire non restreint tire dans les deux facteurs ⇒ critère de sélection et vivier de tirage confondus (arXiv:2610.12744, [CLAIM_SUPPORTE]). Transposition P=17 : vivier identique entre bras, fraction déclarée comme liste de noms.
- Troisième point du désaccord (204) — un masquage aléatoire simple couplé à des objectifs de cohérence et d'entropie égale ou dépasse des baselines fortes en apprentissage continu test-time (arXiv:2512.08048, [CLAIM_SUPPORTE], lu au niveau du fragment restitué). Régime différent du montage P=17 ⇒ point de contexte, non transposable tel quel.
- Facteur masque de 331 comme mécanisme de rétention — RÉFUTÉ (206, recalcul indépendant sur 96 lignes, 16 graines) : le masque couvre 17/17 paramètres (budget_isolation_params) et zéro-ise les gradients de TOUTES les variables ⇒ GEL TOTAL, pas une isolation partielle (R220). old_mse_brut = 0.312276 dans les quatre combinaisons informe/aleatoire × rejeu 0/1, contre 0.000795 pour le bras 'aucun'.
- Lecture « masque informé sans avantage » comme résultat scientifique — ARTEFACT DE CONSTRUCTION, non un résultat sur la littérature : informe ≡ aleatoire à écart max STRICTEMENT 0.0 sur 32/32 paires (old_mse_brut ET new_mse) ; new_mse = 0.385107 dans les quatre combinaisons, contre 0.000839 (aucun, rejeu=0) et 0.251028 (aucun, rejeu=1).
- Facteur rejeu sous masque dans 331 — INERTE : le rejeu n'agit QUE hors masque (new_mse : aucun/rejeu=0 = 0.000839 vs aucun/rejeu=1 = 0.251028 ; sous masque, identique à rejeu=0 comme à rejeu=1).
- Interaction masque × rejeu dans 331 — NULLE PAR CONSTRUCTION (206) : 331 ne publie aucune dérivée d'interaction (15 clés exposées, toutes primaires/contrôle) mais, recalculée depuis les primaires, elle est nulle puisque le facteur masque est inerte. Conséquence : une composition masque × rejeu « à lancer ensuite » ne testerait rien de neuf.
- Non-inertie du facteur d'isolation — RÉFUTÉE en pratique sur 331 (facteur inerte) ; l'exigence de conception (204) reste la règle : sans contrôle de non-inertie, un résultat nul est un artefact et non une mesure.
- Statut d'isolation en régime task-free — NON TRANCHÉ PAR LECTURE : la source Neural Processing Letters (10.1007/s11063-025-11792-4) n'est que [URL_OK] (jamais lue) ⇒ ne peut fonder aucune affirmation.

## Chapitre 10 — couverture des preuves, statuts, gouvernance et instrument de désignation
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum, état de l'instrument de novelty-check, gouvernance des sessions de désignation et d'audit.
Propriétés testées et résultats :
- Expériences valides relues en 206 — AUCUNE (mission de désignation, quota de développement 0, aucune soumission). Source factuelle = rapport de session ; recalculs du jour sur 327 et 329 (outil calculer) et sur l'artefact de 331.
- Expériences valides non relues ni écartées (206) — 83 expériences (66 à 329, liste du rapport).
- Statut périmé signalé (204, non corrigé) — 330 (16 occurrences), 325 (2), 326 (2), 329 (1) déclarées invalides par les agents alors que le registre les porte EXPERIMENT_VALID. INCOHÉRENCE récurrente depuis 198.
- Novelty-check sourcé (I2) — SATISFAIT en 206 : 24 recherches web abouties (0.1920 USD), ressources proposées toutes vérifiées [CLAIM_SUPPORTE] ou [URL_OK] (HTTP 200). Sources [CLAIM_SUPPORTE] nouvelles ou remobilisées : Dohare et al. arXiv:2306.13812v3 + version PMC (« Shrink and Perturb = L2 regularization plus small random changes in weights at each step ») ; UPGD arXiv:2404.00781 (perturbation modulée par l'utilité, non isolée à dose constante) ; SESLR arXiv:2507.02901v1 (bruit dans le rejeu = mécanisme composite) ; arXiv:2609.20162v1 (optimum de bruit) ; arXiv:2609.06986 (composition de mécanismes) ; MetricGate (non-significativité ≠ homogénéité) ; Lengerich AISTATS 2022 (décomposition effet principal / interaction) ; arXiv:2610.12744 et arXiv:2609.32771 (masque informé vs aléatoire) ; arXiv:2512.08048 (masquage aléatoire). Restent [URL_OK] seuls : CEUR Vol-4162 et arXiv:2411.04832v3.
- Gouvernance de la 206 — P1 finale = NON_CONCLUANTE (14 décisions : 7 SOUTENUE, 7 NON_CONCLUANTE), FINAL_STATUS = LIVRABLE_HOLD sur `inference_validation` (inf-7-Documentaliste-1, infi-8-livrable-1), DRIFT_NONE, 24 × MODEL_OK, 0 incident, 0 invitation. 122 appels modèles (1.1449 USD) + 24 recherches (0.1920 USD) = 1.3369 USD.
- Limites du garde (206) — le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper (couvertes en partie par l'arbitre finaliseur).
- Inférences validées de la 206 — cinq INFERENCE_VALIDATED, convergence INDEPENDANT : (i) le facteur masque de 331 est un gel total, toute lecture « masque informé sans avantage » est un artefact de construction ; (ii) la 207 proposée au tour 2 testait une propriété déjà établie par trois artefacts VALID et ne pouvait produire qu'IDENTIFIABLE (retirée par son auteur) ; (iii) l'identifiabilité ARITHMIQUE de la dérivée est déjà acquise sur 327 (écart 0.0, 16/16) ⇒ elle n'est pas un front ouvert ; (iv) P2 (« aucun effet principal vivant de second mécanisme ») est fausse au regard de 327, à remplacer par la formulation restreinte « effet principal d'un mécanisme d'un TYPE absent du banc (bruit d'entrée à dose contrôlée, témoin de dose nulle, budget d'état compté) » ; (v) un effet principal de régularisation peut changer de signe selon le régime (327 vs 329) ⇒ conditionnel au régime, non généralisable.
- Inférences réfutées de la 206 — deux : « la composition masque × rejeu sur 331 est la priorité et n'a jamais été testée » (P3 démentie : 331 EST un banc factoriel masque × rejeu à facteur masque inerte) ; « la question ouverte est l'identifiabilité arithmétique » (déjà mesurée sur 327).
- Désignation 207 — NON TRANCHÉE en 206 : aucune proposition finale n'a été soutenue sur ses trois conditions (front réellement neuf, novelty-check sourcé, pertinence I5). La session établit le BILAN (331 est un gel, pas une composition ; l'identifiabilité arithmétique n'est pas un front ; les effets principaux de 327/329 sont conditionnels au régime), pas le successeur.
- Angle de la 206 vs anti-entonnoir (I2) — la session CONSTATE la dérive d'affinage (324→331, six missions sur le même objet) et l'enregistre comme fait ; elle ne l'a pas interrompue, faute de proposition finale soutenue.
