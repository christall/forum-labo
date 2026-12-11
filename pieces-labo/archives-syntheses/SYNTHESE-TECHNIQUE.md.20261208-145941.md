# SYNTHESE-TECHNIQUE — état après mission 204 (session LIVRABLE_OK)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (travaux des missions antérieures, cf. archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (expériences antérieures, registre).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; le banc dédié 330 (chapitre 8) est INVALIDE_METHODOLOGIQUEMENT et ne tranche rien.

## Chapitre 2 — linéaires des pilotes B/C
Structure et fonctionnement : réseaux linéaires des pilotes B et C, protocoles d'oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique sous entraînement séquentiel — VALIDÉ (pilotes B/C, archives).
- Protection par rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique type SI seule — VALIDÉ (295) mais NON INTERPRÉTABLE.

## Chapitre 3 — LIF 64
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Propriétés de la couche LIF isolée — résultats consignés dans les archives.
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs historiques recherche-ia
Structure et fonctionnement : bancs historiques de la série recherche-ia (grilles factorielles, témoins).
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (clôture restreinte à W1, W2 non testé, décision 272).
- Fil audit contrat↔metrics.json — CLOS (quatre missions, 284/286/287/289 VALID, 285/288 INVALID).

## Chapitre 5 — composition rejeu contingent × importance paramétrique (SI), P=17
Structure et fonctionnement : réseau tanh 6→2→1 (P=17 : W1(6,2), b1(2), W2(2,1), b2(1)), MSE, SGD manuel lr=0.05, phase A = 200 pas sur A, ancrage des poids si si=1, phase B = 200 pas sur B avec rejeu contingent (mini-batch de 8 tiré dans A) si rejeu=1 et pénalité SI (Omega = somme des grad² + xi, lmb=0.5) si si=1, puis phase neutre de mesure (old_mse_brut sur A, new_mse sur B). Grille 2×2 (rejeu × si) × 16 graines.
Propriétés testées et résultats :
- Métrique d'interaction I_s (double différence des old_mse_brut) dans 324 — MORTE : identique sur les 4 cellules à graine fixée alors que les primaires varient (60/64 lignes lues) ; INVALIDE comme mesure d'interaction (R210/R211).
- Métrique d'interaction recalculée DANS la boucle cellule (327) — MORTE à nouveau : deux formules distinctes (I_s_cellule, I_s_new_cellule) constantes ×4 cellules à graine fixée, primaires vivantes (seed 0 : old_mse_brut = 0.769/0.295/0.172/0.230). Le placement temporel est réfuté comme cause unique.
- Témoin de régression 'figee' dans 327 — NON EXÉCUTÉ (0 témoin à l'inventaire) : 327 ne départage pas placement vs formule.
- Contrôle de vivacité à deux niveaux (328, EXPERIMENT_VALID) — INVALIDE_METHODOLOGIQUEMENT pour l'objectif visé : metrics.json n'expose que les champs d'identité ; le témoin 'figee' est exécuté (80 lignes temoin=1) mais sa formule est écrite en dur comme identité nulle ((x−x)−(x−x) = 0) ⇒ ne reproduit pas la faute de 324 et ne discrimine rien.
- Métriques PRIMAIRES de 324 (old_mse_brut, new_mse) — VIVANTES et discriminantes : varient avec les deux facteurs à graine fixée (seed 0 : 0.7687/0.2953/0.1723/0.2301 ; seed 8 : 1.1593/0.4126/0.0664/0.2142) — acquis 196, confirmé 197.
- Mécanisme SI — ACTIF sur les primaires, de signe contextuel : améliore old_mse_brut à rejeu=0 (0.7687 → 0.2953), le dégrade à rejeu=1 (0.1723 → 0.2301) — acquis 196, confirmé 197.
- Budgets d'état de 324 — VIVANTS : budget_etat_si = 17/0, budget_etat_rejeu = 56/0, constants sur seeds 0–15 ⇒ contraste à budget apparié possible (196).
- Point de calcul de I_s dans 324 — LOCALISÉ (197) : boucle for seed → for rejeu_val → for si_val ; primaires émises DANS la boucle cellule via _labo.metrique, liste_I_s / liste_I_s_corrige accumulées HORS de la boucle cellule ⇒ défaut d'implémentation, PAS un résultat d'interaction nulle (code fenêtre 8000–11768 ; réserve : ligne de formule au-delà).
- I_s_corrige dans 324 — IDENTIQUE à I_s sur les 60 lignes lues ; decal_term ≡ 0 ⇒ I5 non satisfait.
- Interaction rejeu × SI en RÉTENTION (329 relue en 198) — ESTIMÉE, signe stable, magnitude variable : I_s_cellule positive 16/16 graines principal (0.043655 seed 12 → 0.802720 seed 8, facteur ~18) ; moyenne inter-graines +0.3876.
- Interaction rejeu × SI en ACQUISITION (329 relue en 198) — HÉTÉROGÈNE : I_s_new_cellule change de SIGNE (10+/6− ; −0.126507 seed 0 … +0.224213 seed 6) ; moyenne +0.0498.
- Conclusion d'axe autorisée (198) — « interaction CONDITIONNELLE au régime d'acquisition », jamais « interaction positive » (O4).
- Incertitude de I_s — NON CALCULÉE : une seule valeur par graine (double différence 2×2) ⇒ seule une incertitude INTER-GRAINES est estimable ; aucun bootstrap exécuté en 198–204 (I7 de la 203 interdit IC et bootstrap).
- Effet net de SI en composition — INDÉTERMINÉ puis REFUSÉ (199) : rétention favorable et unanime (16/16), acquisition de signe mixte (10+/6−), contrôle d'acquisition ABSENT par conception ; O4 exclut de qualifier cela de gain.
- VERDICT DE CLÔTURE du fil composition rejeu×SI (199, I10 écrit d'avance) — NON MESURÉE au sens strict : (a) non satisfait (IC bootstrap non exécuté), (b) non tranché, (c) non satisfait (I_s_new_cellule contredit le signe sur 6/16 graines > 3). Fil DÉCLARÉ CLOS ; réouverture conditionnée à : dérivée par cellule, identité sur 16/16 graines, témoin modifiant AUSSI I_s_new_cellule, variance inter-graines/inter-cellules séparées, IC bootstrap exécuté et seedé, novelty-check satisfait.
- Pseudo-IC « de main » (199) — INVALIDE_METHODOLOGIQUEMENT : deux intervalles identiques hors outil ne sont pas une convergence indépendante.
- Statistique inter-graines de I_s_cellule (199) — 16/16 strictement positives, min 0.043655 (seed 12), max 0.802720 (seed 8), moyenne 0.4066 (0.3876 en 198) ; IQR et médiane NON CERTIFIÉS dans la fenêtre relue.
- Appariement déclaré du banc 329 (199) — NON DÉMONTRÉ : 56 exemples de rejeu contre 17 paramètres SI, unités hétérogènes ⇒ « interaction à budget égal » reste conditionnel.
- Statut d'axe de la composition 1 — CLOS, inchangé en 200–204 : ni la 203 ni la 204 n'ont rouvert un fait de composition.
- Statut de I_s_cellule après l'audit 203 — NI « morte », NI « publiée sous le nom attendu » : PRÉSENTE sous son nom propre (11 clés, 128/128), CONSTANTE intra-groupe (répétée ×4 par graine) mais VARIABLE inter-graines (32 valeurs distinctes, min −0.7916, max 0.8027) ⇒ granularité d'émission par graine, schéma DISTINCT de R211/R212. Vocabulaire « dérivées mortes » RETIRÉ par son autrice.
- Montage P=17 comme contrainte de conception (204) — FAIT ARITHMÉTIQUE : le réseau ne compte que 17 paramètres nommés (W1 12, b1 2, W2 2, b2 1) ⇒ une « fraction d'isolation » scalaire (0.5 vs 0.9) peut désigner le MÊME sous-ensemble de poids selon l'ordre de sélection, rendant le facteur inerte par construction (schéma R214(b), reproduit par 325). La fraction doit être déclarée comme LISTE DE NOMS de poids, jamais comme un scalaire.
- Non-inertie d'un facteur d'isolation sur le montage P=17 — NON TESTÉE : aucune expérience du registre ne mesure un masque de paramètres sur le montage P=17 ; c'est l'objet de la proposition 205.

## Chapitre 6 — composition KV × rejeu (325, 326, puis 330)
Structure et fonctionnement : banc KV × rejeu (exp. 325 et 326, EXPERIMENT_VALID, mission 193) ; table KV alimentée en phase 1, gelée en phase 2 ; métriques post-fusion. La mission 201 a produit un troisième banc (330) destiné à lever le gel de P2 ; son statut est INVALIDE_METHODOLOGIQUEMENT (chapitre 8).
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ : MSE primaires identiques entre kv=0 et kv=1 à rejeu et graine fixés.
- old_mse_fusion de 325 comme mesure de rétention — INVALIDE_METHODOLOGIQUEMENT : (1−λ)·y_net + λ·yA avec lam=0.5 si kv, keys=uA, values=yA posés AVANT la phase 1 ⇒ injection d'oracle de A, pas une interaction de mécanismes.
- I_s_fusion (325) et I_s_brut (326) — MORTES : constantes entre cellules (326 : 0.000037 principal / 0.006142 kv_exacte dans les quatre cellules), cause = table KV gelée en phase 2.
- Trois affirmations de 194 réfutées par le code — RÉFUTÉES : « K/V jamais mis à jour » (faux) ; « 326 résout O8 » (faux, budget_ecart hétérogène) ; « seuil absolu de vie gravé a priori » (non calibré).
- Composition KV × rejeu sur 325/326 — NON TRANCHÉE.
- Acquisition sous 330 (201, 16 graines, 60/80 lignes) — DÉGRADÉE PAR CHAQUE FACTEUR SÉPARÉMENT, sans inversion : new_mse dégradée 16/16 par kv seul (seed 0 : 0.023389 → 0.4676 ; seed 14 : 0.0430 → 1.7046) et 16/16 par rejeu seul (seed 0 : 0.023389 → 0.270015 ; seed 8 : 0.034071 → 0.892556).
- Conséquence O4 sur 330 — AUCUN BÉNÉFICE NET REVENDICABLE (I8 : un gain de rétention payé en acquisition n'est pas un gain).
- Composition KV × rejeu après 204 — TOUJOURS OUVERTE (I10) : le verdict invalide une preuve, il ne prouve pas l'absence d'effet. Preuve manquante : banc séparant les trois mécanismes confondus de 330.

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité de la mission 203
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, EXPERIMENT_VALID, dossier experiences_labo/dev-20261208-120419-455074/sortie, 128 enregistrements = 32 couples (temoin, seed) × 4 cellules, 16 graines, témoins 'principal' et 'figee'), relisant la dérivation de la double différence sur 4 cellules rejeu × si. Code exécuté _candidat.py (8798 car.) : boucles for rejeu in (0,1): for si in (0,1) avec old[(rejeu,si)] affecté juste après la mesure (indexation = ordre d'exécution), puis dérivées calculées DANS la boucle graine, APRÈS les 4 cellules, à partir des primaires de ces 4 cellules. La mission 203 (lecture seule, quota 0, aucune soumission) a tranché la question de la FORMULE par lecture du code exécuté et recalcul sur l'artefact complet.
Propriétés testées et résultats :
- Clés réellement publiées par l'artefact de 329 (203, inventaire par outil) — ONZE clés, pas trois : I_s_cellule, I_s_new_cellule, diff_simple, diff_simple_si, new_mse, old_mse_brut, rejeu, seed, si, temoin, vivacite_controle ; chacune 128/128. L'invariant I4 de la proposition 203 (« exactement trois colonnes ») est RÉFUTÉ : artefact d'affichage de la première lecture (R213 retournée).
- Formule de diff_simple (203, code exécuté, fenêtre 0–8000/8798) — ÉTABLIE : `diff_simple = old[(0, 0)] - old[(1, 0)]`, SIMPLE différence de deux primaires avec si figé à 0 ; AUCUN terme croisé.
- diff_simple_si (203, code exécuté) — ÉTABLIE : `diff_simple_si = old[(0, 0)] - old[(0, 1)]`, seconde différence simple à rejeu figé à 0.
- Constance intra-groupe de diff_simple (203, recalcul) — CONFIRMÉE : 0/32 violation ; la formule reproduit la colonne publiée avec écart max 0.0 sur 32/32 groupes, tous témoins confondus. La constance ×4 entre cellules (seed 0 = 0.596437 ×4, seed 8 = 1.092977 ×4, seed 9 = 0.215286 ×4, seed 12 = 0.386772 ×4) est la RÉPÉTITION ATTENDUE d'une grandeur qui ne dépend que de deux cellules sur quatre.
- diff_simple comparée au contraste croisé (203, recalcul) — JAMAIS ÉGALE : 0/32 groupes d'égalité avec (old[0,0]−old[1,0])−(old[0,1]−old[1,1]) ; écart max 0.8641. « La double différence est cachée sous diff_simple » — RÉFUTÉ.
- Dérivée d'interaction publiée sous son nom propre (203, code exécuté) — ÉTABLIE : `I_s_cellule = (old[(0, 0)] - old[(1, 0)]) - (old[(0, 1)] - old[(1, 1)])` (branche principal) ; `I_s_new_cellule = (new[(0, 0)] - new[(1, 0)]) - (new[(0, 1)] - new[(1, 1)])`. Réponse à la question de la mission : 329 publie une dérivée d'interaction sous le nom attendu, et diff_simple n'est pas cette dérivée.
- Identité dérivée↔arithmétique de I_s_cellule (203, recalcul par branche témoin) — SATISFAITE 16/16 graines principal (0 écart) ; ÉCART MAX 1.194 sur les 16 graines figee ⇒ DEUX FORMULES DISJOINTES sous un même nom (figee négatif 64/64, principal positif 64/64). Non invalidant au sens du critère de clôture, mais le nom ne désigne pas une grandeur unique.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT : reproduit par construction la faute de point de calcul de 324 (`v = old[(1,1)]` réutilisé à la place de old[(0,0)] : `I_s_cellule = (v - old[(1,0)]) - (old[(0,1)] - old[(1,1)])`), d'où son signe négatif systématique ; ne branche pas I_s_new_cellule ⇒ contrôle d'acquisition ABSENT par conception.
- vivacite_controle de 329 (203, code) — MAL CÂBLÉ : condition `0 si max−min < 1e-12 sinon 1` sur `vals_old` (les quatre primaires), pas sur les dérivées ; vaut {1} sur 128/128 alors que les quatre dérivées sont constantes sur 4 lignes ⇒ incapable de couvrir la granularité R211/R212 qu'il paraît annoncer. Non invalidant ; diagnostic « mal câblé » retenu (pas « contrôle sans état contrasté », R215).
- Moment d'émission des dérivées (203, code) — CONFORME à R217 : les quatre dérivées sont calculées et émises DANS la boucle graine, après les 4 cellules, à partir de leurs primaires ⇒ émission à la granularité graine (répétée sur les 4 lignes du groupe), ce qui explique la constance intra-groupe sans défaut de placement.
- Recalcul depuis les primaires publiées par graine (202, 60/64 lignes) — NON REPRODUCTIBLE sur au moins une graine : seed 8, old_mse_brut = 1.159331 / 0.412602 / 0.066354 / 0.066354 ⇒ recalcul 0.746729 contre 0.802720 publié (écart +0.055991) ; seeds 0 et 12 recalcul = publié. Convergent avec l'anomalie de seed 8 signalée en 199 ; la 203 a établi la formule, pas l'origine de l'écart.
- Diagnostic « le défaut est dans la formule de double différence » — RÉFUTÉ et retiré par son auteur (198).
- Diagnostic « défaut de placement ou d'absence de variance des primaires » — RÉFUTÉ (primaires vivantes ×4 cellules, diff_simple vivante) ; une double différence 2×2 n'a qu'une valeur par graine.
- Critère de clôture « étendue inter-cellules de I_s non nulle » — RÉFUTÉ (198) : déclarerait MORT un banc correct. Critère correct = identité dérivée↔arithmétique par graine + variance inter-graines.
- Pré-enregistrement de valeurs attendues puis ré-exécution du même banc comme « prédiction falsifiable » — RÉFUTÉ (198) : reproductibilité de code, pas mesure d'interaction (anti-entonnoir I2).
- « L'IC bootstrap est structurellement hors d'atteinte » (199) — CONTESTÉ et REFORMULÉ : l'absence d'IC est une décision de cadrage sous I3/I7, PAS une impossibilité technique.
- new_mse(si=1) > new_mse(si=0) à rejeu fixé comme preuve d'interaction (199) — ÉCARTÉ : effet marginal de SI, ni substituable ni additionnable à l'interaction.
- Réexamen de 324 et 327 sous la grille « dérivée par graine répétée » — NON TESTÉ (proposé 197, non revérifié 200–204).
- Bilan de l'audit d'intégrité de 329 (202, complété 203) — PRÉALABLE À TOUTE COMPOSITION : une composition dont les dérivées ne coïncident pas avec leur recalcul depuis les primaires n'est pas citable. L'audit est un péage, pas un affinage du fil rejeu×SI.
- Conclusion autorisée sur la dérivée de 329 (203, clause de non-régression I8) — au plus : « 329 publie diff_simple, qui ne dépend que de deux cellules sur quatre et n'est pas une interaction ; la dérivée d'interaction existe et est publiée sous son nom propre ». JAMAIS : « l'effet rejeu×si est nul », « I_s est faux », « 329 est invalide ».
- Fenêtre de code non lue en 203 — 8000–8798 car. (798 caractères, tombant sur l'émission `_labo.metrique('diff_simple', …)`) : la conclusion sur les formules et sur l'inventaire des clés est définitive (recalcul sur l'artefact complet), mais CONDITIONNELLE sur l'ORDRE des derniers appels d'émission.

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, dossier experiences_labo/dev-20261208-132629-342042, exécuté en 201 sous contrat 10 points : table KV mise à jour en P1 et NON gelée en P2, sans terme d'oracle yA en cellule principale, témoin déclaré au contrat, dérivée calculée dans la boucle cellule, identité arithmétique par graine comme critère d'acceptation. Lecture : 60/80 lignes par graine.
Propriétés testées et résultats :
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 finale rendue en 201 par la Critique) ; aucune expérience valide relue.
- Témoin déclaré au contrat et effectivement exécuté (I5) — NON SATISFAIT : registre `témoins : —`, lire_resultats ne rend aucun témoin ; écrire le témoin dans `lignes` n'est pas l'exécuter au sens du contrat.
- Identité arithmétique par graine comme critère d'acceptation (I6) — NON ÉTABLIE comme certifiant la mesure : identité reproduite sur un artefact, pas sur une variation inter-cellules.
- Facteur kv — NON IDENTIFIÉ : append de slots, ni gel ni gradient ; trois mécanismes confondus.
- Métriques primaires de 330 — VIVANTES et discriminantes (chapitre 6).
- Métrique dérivée d'interaction de 330 — NON PUBLIÉE : `_labo.serie('derivations')` jamais appelé ⇒ aucune valeur citable.
- Moment de mesure de old_mse_brut — CONFORME : mesurée APRÈS P2.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ : même fichier, même fenêtre ⇒ un seul raisonnement répété.
- « Le report de la soumission est une impossibilité » — RÉFUTÉ : 5 soumissions restaient disponibles ; report = choix défendable.
- Conclusion autorisée sur la composition KV×rejeu — AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10), jamais « interaction nulle ».
- Conditions d'acceptabilité d'une 202 (posées 201, NON TESTÉES) — alternatives, pas résultats : séparer gamma ; ne pas réécrire la table post-P2 ; budget_kv variable selon kv ; témoin lisible et déclaré ; appeler `_labo.serie('derivations')`.

## Chapitre 9 — masque informé vs masque aléatoire apparié (fil désigné par la 204, NON TESTÉ)
Structure et fonctionnement : fil successeur désigné par la mission 204, non encore exécuté. Objet : sur le montage tanh 6→2→1 (P=17, chapitre 5), comparer un masque d'isolation paramétrique choisi par un critère informé (attribution de gradient / sonde) à un masque ALÉATOIRE de densité égale, à vivier de tirage identique, avec un bras témoin non masqué. Le montage est celui de la composition 1 (même réseau, mêmes phases A/B, même phase neutre de mesure) ; la nouveauté est le mécanisme d'isolation par masque, absent de tous les bancs exécutés du laboratoire.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » comme fait établi par la littérature — NON ÉTABLI : point CONTESTÉ. arXiv:2609.32771 (tableau E.7) rapporte informé 71.05 % contre aléatoire à coefficients appariés 47.13 % à acquisition égale ; arXiv:2610.12744 rapporte qu'à densité appariée le masque guidé par gradient fait ≤ le masque aléatoire de densité égale. Les deux sources portent sur la MÊME comparaison et concluent en sens opposé (204, deux [CLAIM_SUPPORTE]).
- Cause de confusion identifiée dans la littérature (204) — VIVIER DE TIRAGE : avec une initialisation LoRA standard le gradient de lora_A est nul à l'initialisation, donc un masque guidé par gradient ne tire que dans lora_B alors qu'un masque aléatoire non restreint tire dans les deux facteurs ⇒ critère de sélection et vivier de tirage sont confondus (arXiv:2610.12744, [CLAIM_SUPPORTE]). Transposition au montage P=17 : le vivier doit être identique entre bras, et la fraction d'isolation déclarée comme liste de noms.
- Troisième point du désaccord (204) — un masquage aléatoire simple couplé à des objectifs de cohérence et d'entropie égale ou dépasse des baselines fortes en apprentissage continu test-time (arXiv:2512.08048, [CLAIM_SUPPORTE], lu au niveau du fragment restitué). Régime différent du montage P=17 en ligne ⇒ point de contexte, non transposable tel quel.
- Non-inertie du facteur d'isolation — NON TESTÉE (exigence de conception) : sur 17 paramètres nommés, un masque de densité 0.5 vs 0.9 peut désigner le même sous-ensemble ; sans contrôle de non-inertie, un résultat nul serait un artefact et non une mesure (204, INFERENCE_VALIDATED).
- Composition masque × rejeu sur le montage P=17 — NON TESTÉE : aucune expérience du registre ; c'est l'objet de la proposition 205.
- Statut d'isolation en régime task-free — NON TRANCHÉ PAR LECTURE : la source Neural Processing Letters (10.1007/s11063-025-11792-4) n'est que [URL_OK] (jamais lue) ⇒ ne peut fonder aucune affirmation.

## Chapitre 10 — couverture des preuves, statuts, gouvernance et instrument de désignation
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum, état de l'instrument de novelty-check, gouvernance des sessions de désignation et d'audit.
Propriétés testées et résultats :
- Expériences valides relues en 204 — AUCUNE (mission de désignation, quota de développement 0, aucune soumission). La source factuelle est le rapport de session ; la littérature est la source nouvelle (17 recherches web, 0.1360 USD).
- Expériences valides non relues ni écartées (204) — 84 expériences (66, 67, 68, 69, 70, 72, 73, 74, 75, 79, 80, 81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237, 238, 239, 240, 241, 243, 244, 247, 249, 250, 251, 255, 257, 260, 261, 262, 264, 265, 266, 268, 270, 271, 272, 273, 274, 276, 277, 278, 280, 281, 282, 283, 284, 286, 287, 289, 291, 292, 294, 295, 296, 297, 300, 301, 302, 305, 308, 309, 310, 311, 312, 313, 319, 320, 323, 324, 325, 326, 327, 328, 329, 330).
- Statut périmé signalé (204) — 330 (16 occurrences), 325 (2), 326 (2), 329 (1) déclarées invalides par les agents alors que le registre les porte EXPERIMENT_VALID. INCOHÉRENCE récurrente depuis 198, non corrigée.
- Novelty-check sourcé (I2) — SATISFAIT pour la première fois depuis la 188 : 17 recherches web abouties, sources [CLAIM_SUPPORTE] enregistrées (arXiv:2609.32771, arXiv:2610.12744 ×3, arXiv:2512.08048, Stoerk et al., arXiv:2609.31630, arXiv:2301.12131, van de Ven/Tuytelaars/Tolias, CVPR 2026). Une source reste [URL_OK] (Neural Processing Letters) et une [URL_NON_CONFIRMEE] (HTTP 403, scispace) : ni l'une ni l'autre ne fonde une affirmation.
- Dette bibliographique du fil composition (203) — PARTIELLEMENT REMBOURSÉE en 204 : la littérature sur l'interaction entre mécanismes et sur la décomposition de l'oubli est désormais lue (Stoerk et al., décomposition Δ∥/Δ⊥ : la nullité d'interaction et l'absence d'interférence sont deux états distincts).
- Gouvernance de la 204 — P1 = SOUTENUE (12 décisions : 6 NON_CONCLUANTE puis 6 SOUTENUE), FINAL_STATUS = LIVRABLE_OK, DRIFT_NONE, 12 × MODEL_OK, 0 incident, 0 invitation. 62 appels modèles (0.5705 USD) + 17 recherches (0.1360 USD) = 0.7065 USD.
- Limites du garde (204) — le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper (couvertes en partie par l'arbitre finaliseur).
- Inférences validées de la 204 — trois INFERENCE_VALIDATED (convergence INDEPENDANT) : (i) un banc rejeu × isolation par masque peut publier une dérivée d'interaction morte PAR CONSTRUCTION si le masque fige assez de paramètres ⇒ contrôle de non-inertie exigé ; (ii) à P=17 une fraction d'isolation scalaire peut désigner le même sous-ensemble ⇒ déclarer une liste de noms, et tolérer l'hétérogénéité inter-graines ; (iii) « masque informé vs aléatoire » n'est pas un fait établi mais un point contesté, dont la variable explicative (vivier de tirage) est manipulable sur notre banc.
- Vérification croisée outil de la 204 — calculer(330) : identité exacte entre le témoin « sans_memoire » et la cellule (0,0), écart max 0.0 sur 16/16 graines ⇒ un facteur « éteint » et sa cellule de base peuvent coïncider numériquement ; un facteur non vérifié en non-inertie n'est pas distinguable d'un facteur absent.
- Angle de la 204 vs anti-entonnoir (I2) — la 204 n'affine PAS un fil épuisé : elle ouvre un front neuf (isolation par masque, jamais testée au laboratoire) sur un désaccord littérature↔littérature, et la composition 2 (KV × rejeu) reste ouverte avec un instrument à refaire, non reproposée sans argument nouveau.
