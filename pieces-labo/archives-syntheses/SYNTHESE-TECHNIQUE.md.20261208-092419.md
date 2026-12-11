# Synthèse technique — acquis (labo)

> Superviseur. Mis à jour en 191 (exécution de la proposition 191 : banc neuf SI × rejeu contingent, expérience 324 ; P1 = INVALIDE_METHODOLOGIQUEMENT). Ajout 191 : ch. 2 pts 14–15, ch. 7 pts 14–21, ch. 8 pts 13–14, ch. 9 pts 11–13, ch. 10 pts 21–25. Acquis antérieurs conservés (détail dans les rapports 006→190 archivés).

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée.

**Propriétés testées et résultats.**
1. Protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026, 037) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; sans_memoire témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion`, grad_norm_ratio ≈1, decorrelation ≈0 — RÉFUTÉS ; λ curseur monotone — RÉFUTÉ (72) ; `mem_access_ops` coût — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent — VALIDÉ (228) ; régime non saturé — VALIDÉ (073quater).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)

**Structure et fonctionnement.** `banc_quatre_bras.py` (`gele`, `no_replay`, `contingent`, `non_contingent` ; étendu en 149 à `importance`/`importance_permutee`), métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1` ; aucune structure temporelle (revérifié 151–179). Cycle 183 : une exécution = une cellule, 8 graines, P = 17. Cycle 187 (321, 322) : EXPERIMENT_INVALID. Cycle 191 (324) : banc neuf à boucle interne, 4 cellules × 16 graines, EXPERIMENT_VALID mais métrique dérivée morte.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ ; traçabilité de 233 — RÉFUTÉ.
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5) ⇒ ancre dessus = pouvoir discriminant NUL ; seule ancre discriminante : `old_mse` du `no_replay` de la même exécution.
5. (149, R179/R178) Gradient de rejeu à beta FIXE (0,05) face à LR_NEW non normalisé, acquisition T2 non appariée ⇒ écarts DESCRIPTIFS, non causaux.
6. (151/152/167) Aucune structure temporelle trace/déclencheur ⇒ NON TESTÉ ; (166) `gele` de 305 n'exécute aucun pas de phase 2 ⇒ témoin INVALIDE.
7. (167, R199/R200) État compté mais jamais RELU = témoin déguisé ; métrique « rendue » ≠ métrique DÉRIVÉE de l'objet itéré — RÈGLES.
8. (179) Aucun banc existant ne porte un croisement 2×2 à canal attesté ⇒ banc NEUF requis — VALIDÉ ; R203 non satisfait dans 313 — RÉFUTÉ ; budget 49:49 vs 294 vivant — RÉFUTÉ ; facteur B de 313 répulsif sans ancre ⇒ NON CONCLUANT.
9. (182) Cycle 181 : 315/316 `EXECUTED_UNVALIDATED` et identiques, 314 sans enregistrement ⇒ aucun fait citable — VALIDÉ ; fil écarté pour défaut d'instrument (I2) — RÈGLE DE CLÔTURE.
10. (183) 317/318 INVALID, 319/320 VALID ; le plan à quatre cellules n'est PAS réalisé ; `I_s` calculé et jamais écrit ; `max_LMB_Omega` identique par construction ; trois recalculs humains de `I_s` retirés ⇒ borne de puissance à n=8 — VALIDÉ (R204).
11. (184) Canal SI vivant et confiné dans 320 : `max_abs_LMB_Omega_dW` = 0.000000 sur 00/10, 0.024863–0.124057 sur 01/11 — VALIDÉ ; désappariement de budget ANNULÉ dans le contraste (17/34) — VALIDÉ ; appariement par graine attesté — VALIDÉ.
12. (190) Le plan 320 est DÉSÉQUILIBRÉ au sens factoriel (budgets 17/34/17/34, pénalité nulle dans 2 cellules sur 4) ⇒ `I_s` non interprétable comme écart-à-l'additivité ; `I_s`/`interaction` d'ailleurs ABSENTES de `metrics.json` — VALIDÉ (inférence `verifiee` ; PMC4373880 [CLAIM_SUPPORTE]).
13. (190) Critère directionnel à une seule métrique trompeur (s7 : Δold = −1.353153 vs Δnew = +2.136892) ; « ×11 sur s7 » est un point unique (médiane de Δnew ≈ +0.079 sans s7) ; le signe de l'effet du rejeu sur `old_mse_brut` varie sur 8 graines et l'appariement 01↔11 est confondu avec le budget — RÉFUTÉ comme lecture univoque.
14. (191) La grille bouclée est RÉALISÉE dans 324 : 4 cellules distinctes × 16 graines dans une seule exécution principale, `seed` publiée, I2 formellement satisfait (4 / 16) — VALIDÉ (mais inopérant, ch. 7 pt 15).
15. (191) Le banc 324 n'est PAS à jeter avec la métrique : `old_mse_brut` ∈ [0.042008, 1.565021] sur 60 lignes relues, aucune MSE aberrante (R208 satisfait), l'oubli en cellule `00` est l'oubli attendu (R205) — VALIDÉ.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection rang 8, six bras), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage des projecteurs — NON CONCLUANT (−0,027, IC ∋ 0) ; révision contrôlée bat le gel — VALIDÉ (−0,144) ; référence R domine — VALIDÉ (0,069).
2. Loi C, avantage spécifique — RÉFUTÉ (D4) ; gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation M, mémoire KV optionnelle, tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants — RÉFUTÉ (029) ; méta-appris bat réglé — RÉFUTÉ (025) ; la grille de validation bouge m — VALIDÉ ; budget égal garanti — VALIDÉ.
2. sans_memoire témoin — RÉFUTÉ (031) ; post-fusion = rétention — RÉFUTÉ (024bis) ; --graine_debut — VALIDÉ ; σ_mem croisable — VALIDÉ.
3. (178/179) `neuro_assemblee.py` : quatre témoins en liste fermée ⇒ ne peut PAS produire d'estimation d'interaction — NON TESTÉ.

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex ; 40 propriétés dans CATALOGUE-STRUCTURES-NEURONALES.md.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ ; P03 norme >1 prédit l'instabilité — RÉFUTÉ ; P09 gel par importance — NON CONCLUANT ; N10 sonder avant de choisir — RÉFUTÉ.
2. S05 vérification coûteuse — VALIDÉ à l'acquisition, NON CONCLUANT au transfert ; S06 réviser sa confiance — RÉFUTÉ.
3. L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS ; RigL, Kalman/RLS, SI — littérature seulement.

## Chapitre 6 — Banc 240 : plan factoriel support × règle de cible (mission 084)

**Structure et fonctionnement.** Banc tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, témoins `gele`, `no_replay`, `nul_recalculee` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et cible — RÉFUTÉ : deux cellules par support sont des doublons ; `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines).
2. À support nul seule W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation — RÉFUTÉ ; érosion `iid|courante` — RÉFUTÉ.
3. `lr_eff_count`, `ops_rule`, quatre blocs instrumentés — RÉFUTÉS ; `atol_nul_recalculee` (≈44,8) falsifiable — RÉFUTÉ (max `old_mse` 8,77) ; classement des règles stable entre graines — RÉFUTÉ.
4. `nul|courante ≡ nul|nul_recalculee` — NON CONCLUANT (fenêtre 60/72) ; P1 de 084 NON_CONCLUANTE.

## Chapitre 7 — Banc 2×2 rejeu contingent × Synaptic Intelligence ancrée (propositions 183 / 185 / 191)

**Structure et fonctionnement.** Deux réseaux tanh 6→2→1 identiques (P = 17 paramètres), tâche A puis B, plan `--rejeu {0,1}` × `--si {0,1}`, phases attestées par `_labo.phase(...)`. Cycle 183 : 317 (INVALID), 318 (INVALID), 319 (VALID), 320 (VALID), 8 graines, une exécution = une cellule. Proposition 185 jamais exécutée. Cycle 187 (321, 322) : deux INVALID. Cycle 191 : banc NEUF (expérience 324, dossier `dev-20261208-085027-181641/sortie`), boucle interne 4 cellules × 16 graines, `budget_etat_rejeu`/`budget_etat_si`/`budget_etat_total`, `I_s`, `I_s_corrige`, `decal_term`, `max_abs_LMB_Omega_dW` au contrat ; EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. (183) I1 — cellules sélectionnées par la boucle et non par argparse — RÉFUTÉ : une exécution = une cellule.
2. (183) I2 — budget d'état apparié et mesuré (17 / 0-17 / 17-34) — VALIDÉ sur la publication ; divergence d'OUTIL sur le rendu ⇒ traçabilité, pas mesure.
3. (183) I6 — témoin `gele` déclaré et exécutant l'acquisition T2 — RÉFUTÉ (`temoins : —`, 319 et 320).
4. (183) I5 — `I_s` par graine — NON CONCLUANT : jamais écrit, non recalculable.
5. (183) I7 — aucun résultat citable sans `EXPERIMENT_VALID` — APPLIQUÉ : fil clos pour défaut d'instrument.
6. (183) La question de la mission (écart à l'additivité non nul) — NON TESTÉE ; seul énoncé : borne de puissance à n=8.
7. (184) La prémisse « réutiliser 320 comme plan 2×2 » est RÉFUTÉE ; `infi-8-livrable-2` reste OUVERTE — NON RÉSOLUE.
8. (184) La 185 amendée exige un banc neuf à boucle interne (quatre cellules, `seed` publiée) et `max_abs_LMB_Omega_dW` + `I_s` déclarés ET écrits — VALIDÉ comme exigence de conception.
9. (188) La 185 n'a jamais été exécutée ; 321/322 `EXPERIMENT_INVALID` ⇒ trois missions consécutives sans verdict tranché — VALIDÉ.
10. (188) Le motif de registre de 322 est FAUX au sens littéral : `_labo.phase(f"c{rejeu}{si}_acquisition_A")` EST appelé ; défaut réel = nom de phase dynamique ré-attesté 16 fois par graine — VALIDÉ.
11. (190) Le témoin de rejeu à budget apparié N'EXISTE PAS dans 320 (01 et 11 tous deux à 34) — INFÉRENCE OPÉRATIONNELLE NON RÉSOLUE au gate (`infi-8-livrable-2`), non citable comme fait.
12. (190) La formulation initiale de I12bis (« SI seule à budget apparié sans rejeu ») est écartée et remplacée par l'appariement P_SI 00↔10 — VALIDÉ comme correction tracée.
13. (190) Le banc 320 ne satisfait pas la finalité de l'axe B : instrumentation d'une couche unique croisée avec un mécanisme — VALIDÉ (constat de portée).
14. (191) Le banc neuf 324 satisfait les invariants de FORME : I1 (SI ancrée, aucun proxy), I4 (phases littérales), I8 (phase neutre de mesure sans gradient), I2 formellement (4 cellules / 16 graines), grille bouclée en exécution principale — VALIDÉ.
15. (191) **D1 — LA MÉTRIQUE `I_s` EST MORTE** : `I_s` = `I_s_corrige` et prend une valeur IDENTIQUE dans les quatre cellules de chaque graine (seed 0 → 0.531231 ×4 ; seed 6 → 0.781037 ×4 ; seed 8 → 0.802720 ×4 ; seed 12 → 0.043656 ×4) alors que `old_mse_brut` varie dans chaque bloc (seed 6 : 1.565021 / 0.920904 / 0.234439 / 0.214206) ⇒ le test d'invariance R210 ÉCHOUE, R211 s'applique — VALIDÉ (relecture par graine de l'artefact EXPERIMENT_VALID 324).
16. (191) **Le joint des quatre cellules n'existe pas dans la valeur publiée** : aucune double différence calculée sur les quatre `old_mse_brut` de la graine ne peut produire une constante inter-cellules ⇒ double différence très probablement calculée sur une liste vide ou un scalaire répété — VALIDÉ sur la partie arithmétique ; la LIGNE fautive exacte reste NON TRANCHÉE (code tronqué à 8000/11768 car.).
17. (191) Le diagnostic causal « calcul hors de la boucle cellule sur `liste_I_s`/`cellules_seed` » est RETIRÉ par son auteur : les recalculs ne concordent que PARTIELLEMENT (seed 0 → 0.531231 = publié ; seed 1 → 0.211210 ≈ 0.211211 ; seed 12 → 0.043655 ≈ 0.043656 ; mais seed 6 → 0.623884 ≠ 0.781037 et seed 8 → 0.894581 ≠ 0.802720) ⇒ motif NON PRÉDIT par (a) ni (b) — NON TRANCHÉ.
18. (191) L'explication par arrondi/troncature est RÉFUTÉE : les deux discordances vont en sens opposés (seed 6 sous-estime, seed 8 surestime) — RÉFUTÉ.
19. (191) `decal_term` ≡ 0 et `I_s_corrige` ≡ `I_s` sur les 64 lignes ⇒ la correction de désappariement n'est pas calculée sur les budgets par cellule ; I5 n'est satisfait par AUCUNE des deux branches (a) ni (b) — NON SATISFAIT (fait hérité d'une source unique).
20. (191) Le désappariement de 320 est une CONSTANTE CONNUE, pas une quantité aléatoire à estimer : `budget_etat_si = P if si_val else 0` (P = 17), identique sur les 8 graines de chaque cellule ⇒ décalages {00: 0, 01: 17, 10: 0, 11: 17} ; soustraire un scalaire déterministe ne change pas la variance de `I_s` — VALIDÉ (inférence `verifiee`).
21. (191) Un `decalage_XX` écrit en dur serait une hypothèse cachée : il doit être DÉRIVÉ de `budget_etat_total` dans le code exécuté et publié par cellule — non transposable entre échelles (320 : 17/34/17/34 ; 323 : 33/66/33/66) — RÈGLE VALIDÉE.

## Chapitre 8 — Composition rejeu × importance paramétrique (fil 147→191)

**Structure et fonctionnement.** Bras `gele`/`no_replay`/`contingent`/`non_contingent` étendus à `importance`/`importance_permutee` ; bancs 295, 305, 309, 310, 313, 315/316, puis banc neuf 324 (cycle 191) ; métrique de rétention `old_mse`.

**Propriétés testées et résultats.**
1. (147) Principe SI (Zenke 2017) établi en littérature ; comparaison SI vs rejeu partiellement établie (van de Ven 2020) — NON TESTÉ ici.
2. (159/166) Budget d'état des bras de 304 DIFFÈRE (4 vs 8) ⇒ comparaison non appariée — RÉFUTÉ.
3. (166/167) Aucune expérience du fil n'est à la fois VALID, à canal actif attesté et à témoin déclaré — VALIDÉ.
4. (173) R203 : rétention de 310 mesurée après une phase où les mécanismes agissent ⇒ non conforme — RÉFUTÉ au sens.
5. (175) `banc_quatre_bras.py` n'a pas de bras `importance` et son `--a` est NON LU — VALIDÉ.
6. (179) Le facteur B de 313 est répulsif sans ancre ⇒ ne teste pas SI — NON CONCLUANT.
7. (181/182) 315 et 316 identiques et non validés ; 314 sans enregistrement ⇒ aucun fait citable — VALIDÉ ; fil écarté pour défaut d'instrument (I2) — RÈGLE DE CLÔTURE.
8. (184) Novelty-check : composition rejeu × consolidation = PRINCIPE ÉTABLI à grande échelle (SYNERgy [CLAIM_SUPPORTE] ; van de Ven 2020 [CLAIM_SUPPORTE] ; alphaXiv 2509.00047 [CLAIM_SUPPORTE] ; Nature Comm. s41467-025-64601-w [CLAIM_SUPPORTE]) ; reste OUVERT la mesure appariée par graine à budget compté sur petit banc (P = 17) — VALIDÉ.
9. (188) La mesure d'interaction entre mécanismes composés n'est plus une revendication — elle est publiée ([CLAIM_SUPPORTE] arXiv:2609.06986v1, interaction SUPER-ADDITIVE ; Stoerk et al. 0.331 additif vs 0.555 ± 0.034 mesuré [URL_OK] ; arXiv:2609.33620 [URL_OK]) ; le coût est aussi mesuré ([CLAIM_SUPPORTE] ICLR 2026, temps ×4–5) — RÈGLE.
10. (188) Ce qui reste ouvert : mesure appariée par graine à budget d'état compté sur petit banc (P = 17), dépendance à la longueur de séquence, prédiction d'interaction confrontée à la mesure (revendicable seulement en non linéaire à petite échelle) — VALIDÉ.
11. (190) Le RÉGIME incrémental est déjà tranché — van de Ven & Tolias 2022 [CLAIM_SUPPORTE] : les méthodes de régularisation réussissent en task-incremental et s'effondrent en domain-incremental ⇒ le régime ne peut PAS être revendiqué, seulement manipulé comme facteur — VALIDÉ.
12. (190) La composition SI × rejeu est établie en performance à grande échelle (Sarfraz et al., SYNERgy, CoLLAs 2022, PMLR v199 [CLAIM_SUPPORTE]) ; le régime y est une variable de scénario, NON un facteur d'interaction mesuré ⇒ la 191 ne revendique que l'interaction mesurée sur petit banc apparié — VALIDÉ.
13. (191) **Le signe de l'écart-à-l'additivité entre rejeu contingent et SI ancrée N'EST MESURÉ NULLE PART** : `I_s` constante inter-cellules et `I_s_corrige` ≡ `I_s` ⇒ la question de la mission reste NON TESTÉE ; I9 (plancher de bruit) SANS RÉFÉRENT et I10 non consommé — INVALIDE_METHODOLOGIQUEMENT (verdict P1 de la session 191).
14. (191) Une convergence apparente de trois agents sur les mêmes recalculs n'est PAS une validation indépendante : les trois portent sur une source unique (`metrics.json`) — RÈGLE DE LECTURE.

## Chapitre 9 — Protocoles méthodologiques transverses (R191→R211)

**Structure et fonctionnement.** Règles de contrôle nées des sessions : placement de la mesure de rétention, lecture du code exécuté, unité graine, appariement des budgets, bornes par graine, test d'invariance des métriques dérivées.

**Propriétés testées et résultats.**
1. R191/R203 — rétention mesurée après une phase sans gradient de tâche — RÈGLE APPLICABLE (violée par 310, 313).
2. R199 — état alloué/rempli/compté mais jamais relu = témoin déguisé — RÈGLE APPLICABLE.
3. R200/R202 — métrique « rendue » ≠ métrique dérivée ; relire la FORMULE dans le code exécuté — RÈGLE APPLICABLE.
4. R204 — tout recalcul d'une statistique dérivée doit citer ses quatre valeurs d'entrée — RÈGLE (183).
5. R198/R197 — ne jamais citer un statut d'inventaire de mémoire ; appeler l'outil au même tour — RÈGLE APPLICABLE.
6. (184) Une inférence opérationnelle non résolue bloque le livrable même quand la décision scientifique est SOUTENUE — RÈGLE DE LECTURE DU GATE.
7. (188) Le motif d'invalidité du registre n'est pas une description du code : le lire comme un symptôme, jamais comme un diagnostic — RÈGLE.
8. (190, R210) Pour juger si une métrique « interactions » est réellement calculée, ne pas comparer sa valeur aux entrées publiées : construire d'abord le TEST d'invariance par graine — RÈGLE.
9. (190) Un critère directionnel à une seule métrique est trompeur ⇒ tout critère de composition doit être au moins bidimensionnel (rétention ET acquisition) — RÈGLE DE CONCEPTION.
10. (190) Un diagnostic tiré d'une graine isolée n'est pas un comportement ⇒ critère fixé sur la MÉDIANE — RÈGLE.
11. (191, R211) Le test d'invariance appliqué à 324 est CONCLUANT : `I_s` constante sur les quatre cellules d'une graine alors que les entrées varient ⇒ une expérience peut être EXPERIMENT_VALID (contrat vérifié) et publier une métrique dérivée MORTE — RÈGLE APPLIQUÉE, à appliquer AVANT toute interprétation.
12. (191) Le test d'invariance doit être appliqué sur la TABLE PAR GRAINE, pas sur le tableau agrégé : l'agrégat masque la constance inter-cellules — RÈGLE DE PROCÉDURE.
13. (191) Un désaccord résiduel sur le seuil subsiste : le Critique exige un seuil d'écart nul FIXÉ A PRIORI (ex. 1e-9 relatif), non ajusté après lecture — condition non actée, à embarquer dans le prochain contrat.

## Chapitre 10 — Défauts d'instrument documentés (registre de clôture)

**Structure et fonctionnement.** Catalogue des défauts de montage qui invalident une mesure sans réfuter l'hypothèse scientifique ; liste de contrôle avant toute nouvelle soumission.

**Propriétés testées et résultats.**
1. `poids_concernes` en PROSE ⇒ invalidité (078).
2. Cellules sélectionnées par argparse et non par la boucle de mise à jour (179, 183) — RÉFUTÉ.
3. Budget d'état déclaré ≠ état vivant (179 : 49:49 vs 294) — RÉFUTÉ.
4. Rétention mesurée après un gradient de tâche (310, 313) — RÉFUTÉ.
5. Régularisation répulsive sans ancre présentée comme SI (313) — RÉFUTÉ.
6. `gele` n'exécutant aucun pas de T2 (305, 317) — RÉFUTÉ.
7. Métrique calculée dans la boucle et jamais écrite dans `metrics.json` (318, 320) — RÉFUTÉ.
8. Métrique mesurée AVANT la phase où le mécanisme agit (183) — RÉFUTÉ comme pièce à conviction.
9. Attestations de phase répétées quatre fois par exécution (183, 317) — RÉFUTÉ.
10. Recalculs humains divergents d'une statistique dérivée sans citation des entrées (183) — RÈGLE R204.
11. Un plan à quatre cellules exécuté en quatre exécutions séparées n'est pas un plan 2×2 lisible (183) — RÉFUTÉ.
12. Divergence d'outil sur le rendu d'une métrique : défaut de traçabilité, non de mesure (183).
13. Fil clos pour défaut d'instrument après échec répété du même montage (I7, 183) — RÈGLE DE CLÔTURE.
14. (184) Statuts périmés : 320 déclarée invalide par deux agents alors que le registre la porte EXPERIMENT_VALID — écart de dossier (R197).
15. (184) Couverture des preuves vide (75 « ni relues ni écartées ») ⇒ acquis reposant sur l'inventaire et les lectures d'artefact du jour — DÉFICIT CONSIGNÉ.
16. (184) Puissance n = 8 : fil SI × rejeu clos « non concluant à cette puissance » (I2) — RÈGLE.
17. (188) Nom de phase dynamique ré-attesté 16 fois par graine ⇒ phases refusées (321, 322) — RÉFUTÉ comme forme d'attestation.
18. (188) Trois échecs consécutifs du même montage ⇒ montage 2×2 rejeu × SI CLOS, non reproposable même « réparé » sans front neuf — RÈGLE DE CLÔTURE.
19. (190) Un plan 2×2 DÉSÉQUILIBRÉ (budgets 17/34/17/34, pénalité nulle dans 2 cellules sur 4) rend l'interaction non séparable des effets principaux ⇒ tout montage doit être rééquilibré ou publier la correction (PMC4373880 [CLAIM_SUPPORTE]) — RÉFUTÉ comme base d'estimation d'interaction.
20. (190) Un appariement entre deux cellules de MÊME budget (01↔11) ne contrôle pas le budget ⇒ exiger une cellule de rejeu à budget apparié — RÉFUTÉ comme appariement.
21. (191) **Un contrat satisfait en FORME (I1/I4/I8 vérifiés, I2 formellement 4×16) ne garantit pas la VIE de la métrique dérivée** : `I_s` publiée constante par graine sur les 4 cellules ⇒ verdict INVALIDE_METHODOLOGIQUEMENT, aucune interprétation de `I_s` — RÈGLE (R211 consommée pour la première fois en acte).
22. (191) **Une correction déclarée au contrat peut être identiquement nulle à l'exécution** : `decal_term` ≡ 0 et `I_s_corrige` ≡ `I_s` sur 64 lignes ⇒ une colonne budgétaire « déclarée » n'est pas une correction calculée — RÉFUTÉ comme correction (I5 non satisfait).
23. (191) **Une métrique dérivée doit être auto-testée à l'écart nul AVANT interprétation** : auto-test de double différence recalculée en fin de fichier, seuil fixé a priori (ex. 1e-9 relatif), exigé pour tout prochain banc — RÈGLE DE CONCEPTION (contrôle demandé pour 192).
24. (191) **Un diagnostic de cause non tranché ne s'écrit pas comme un fait** : le motif des deux discordances (seeds 6 et 8) reste NON TRANCHÉ (ligne fautive hors fenêtre, branches (a)/(b) non exécutées) ; seule la partie arithmétique (« le joint des quatre cellules n'existe pas ») est établie — RÈGLE (R202/R209 appliquées).
25. (191) Couverture des preuves : une seule expérience relue (324) sur 75 listées ; statuts périmés signalés en série sur 324 (agents la déclarant invalide alors que le registre la porte EXPERIMENT_VALID) — DÉFICIT CONSIGNÉ, sans effet sur les valeurs citées.
