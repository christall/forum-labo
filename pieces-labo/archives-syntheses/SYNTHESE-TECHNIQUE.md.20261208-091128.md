# Synthèse technique — acquis (labo)

> Superviseur. Mis à jour en 190 (désignation, quota 0, aucune expérience). Ajout 190 : ch. 2 pts 34–38, ch. 7 pts 13–15, ch. 8 pts 13–14, ch. 9 pts 8–10, ch. 10 pts 21–24. Acquis antérieurs conservés (ch. 1–6 inchangés depuis 179 ; ajouts 182/183/184/188 en ch. 2, 7, 8, 9, 10).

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

**Structure et fonctionnement.** `banc_quatre_bras.py` (`gele`, `no_replay`, `contingent`, `non_contingent` ; étendu en 149 à `importance`/`importance_permutee`), métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1` ; aucune structure temporelle (revérifié 151–179). Cycle 183 (317→320) : `_candidat.py` hors `banc/`, UNE SEULE cellule par exécution, 8 graines, P = 17. Cycle 187 (321, 322) : EXPERIMENT_INVALID.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ ; traçabilité de 233 — RÉFUTÉ.
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5) ⇒ ancre dessus = pouvoir discriminant NUL ; seule ancre discriminante : `old_mse` du `no_replay` de la même exécution.
5. (149, R179) Gradient de rejeu à beta FIXE (0,05) face à LR_NEW non normalisé : égalité de pas non garantie ; (149, R178) budget de rétention non apparié ⇒ écart non interprétable sans acquisition T2 appariée.
6. (150→167) Les bras de 295 diffèrent par le pas effectif à TOUTE valeur de a ⇒ écarts DESCRIPTIFS, non causaux — NON INTERPRÉTABLE.
7. (151/152/167/178) Aucune structure temporelle trace/déclencheur ⇒ NON TESTÉ.
8. (166) `gele` de 305 n'exécute aucun pas de phase 2 ⇒ témoin INVALIDE — NON TRANCHÉ.
9. (167, R199/R200) État compté mais jamais RELU = témoin déguisé ; métrique « rendue » ≠ métrique DÉRIVÉE de l'objet itéré — RÈGLES.
10. (178) Contraintes du banc : `--a` NON LU, `--bras` liste fermée, `gele` sans pas, 8 exemplaires identiques par tâche, `beta_effectif` ∈ {0, 0.05}.
11. (179) Aucun banc existant ne porte un croisement 2×2 à canal attesté ⇒ banc NEUF requis — VALIDÉ ; R203 non satisfait dans 313 (20 pas de `grads(X_B,y_B)`) — RÉFUTÉ ; `args.facteur_a/b` ne sélectionnent aucune cellule — RÉFUTÉ ; budget 49:49 vs 294 vivant — RÉFUTÉ ; `I_s_brut` par graine — VALIDÉ ; `I_s_brut_sd`/`t_stat` inter-graines, pas un test d'interaction — RÈGLE ; facteur B de 313 répulsif sans ancre ⇒ NON CONCLUANT.
12. (182) Cycle 181 : 315/316 `EXECUTED_UNVALIDATED` et identiques (7030 car.), 314 sans enregistrement ⇒ aucun fait citable — VALIDÉ ; fil écarté pour défaut d'instrument (I2) — RÈGLE DE CLÔTURE.
13. (183) 317 INVALID, 318 INVALID, 319 VALID, 320 VALID ; le plan à quatre cellules n'est PAS réalisé (une exécution = une cellule) ; `I_s` calculé et jamais écrit ; `max_LMB_Omega` identique par construction ; trois recalculs humains de `I_s` retirés (sd ≈ 0.6–0.8) ⇒ borne de puissance à n=8 — VALIDÉ (R204).
14. (184) Canal SI vivant et confiné dans 320 : `max_abs_LMB_Omega_dW` = 0.000000 sur 00/10, 0.024863–0.124057 sur 01/11 — VALIDÉ ; désappariement de budget ANNULÉ dans le contraste (17/34 symétrique) — VALIDÉ ; appariement par graine attesté (graines 0–7) — VALIDÉ.
15. (190) Le plan 320 est DÉSÉQUILIBRÉ au sens factoriel (budgets 17/34/17/34, pénalité nulle dans 2 cellules sur 4) ⇒ un `I_s` calculé dessus n'est PAS interprétable comme écart-à-l'additivité ; rééquilibrage ou correction publiée exigés — VALIDÉ (inférence `verifiee` ; PMC4373880 [CLAIM_SUPPORTE]).
16. (190) `I_s` / `interaction` ABSENTES de `metrics.json` de 320 (`lire_resultats` échoue) ⇒ confirmation du défaut de publication par l'outil, non par le code — VALIDÉ.
17. (190) Critère directionnel à une seule métrique (`old_mse_brut`) insuffisant et trompeur : sur s7, Δold = −1.353153 ferait passer la SI pour régularisante alors que Δnew = +2.136892 — INFÉRENCE OPÉRATIONNELLE NON RÉSOLUE au gate (`infi-8-livrable-1`), non citable comme fait.
18. (190) « ×11 sur s7 » est un point unique, pas un comportement : sans s7 la médiane de Δnew ≈ +0.079 ; « 4 graines sur 8 échouent au critère 1.5 » non retenu tel quel (s5 = 0.69 n'est pas de même nature que s1, s6, s7) — VALIDÉ comme règle de lecture.
19. (190) Le signe de l'effet du rejeu sur `old_mse_brut` est VARIABLE sur 8 graines dans 01↔11 (aide s0, s1, s5 ; nuit s6, s7 ; sans effet s2, s3, s4) et l'appariement est CONFONDU avec le budget (17 vs 34) ⇒ lecture « inerte » ou « actif » univoque — RÉFUTÉ.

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
3. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ (R90) ; `ops_rule` coût — RÉFUTÉ (constant) ; quatre blocs instrumentés — RÉFUTÉ.
4. `atol_nul_recalculee` (≈44,8) falsifiable — RÉFUTÉ (max `old_mse` 8,77 ; R91) ; classement des règles stable entre graines — RÉFUTÉ.
5. `nul|courante ≡ nul|nul_recalculee` — NON CONCLUANT (fenêtre 60/72, R85) ; P1 de 084 NON_CONCLUANTE.

## Chapitre 7 — Banc 2×2 rejeu contingent × Synaptic Intelligence ancrée (proposition 183)

**Structure et fonctionnement.** Deux réseaux tanh 6→2→1 identiques (P = 17 paramètres), tâche A puis B, plan `--rejeu {0,1}` × `--si {0,1}`, 8 graines, `k`, `LMB`, `n_eval` publiés au contrat ; phases attestées par `_labo.phase(...)`. Cycle 183 : 317 (INVALID), 318 (INVALID), 319 (VALID), 320 (VALID). La proposition 185 (banc à boucle interne publiant les quatre cellules et `seed`) n'a jamais été exécutée. Cycle 187 (321, 322) : deux INVALID. En 190, la proposition 191 désigne un banc NEUF de composition SI × rejeu contingent (médiane sur 8 graines, cellule de rejeu à budget apparié) — non exécutée.

**Propriétés testées et résultats.**
1. (183) I1 — cellules sélectionnées par la boucle et non par argparse — RÉFUTÉ : une exécution = une cellule.
2. (183) I2 — budget d'état apparié et mesuré (`budget_etat_rejeu` = 17, `budget_etat_si` = 0/17, `budget_etat_total` = 17/34) — VALIDÉ sur la publication ; divergence d'OUTIL sur le rendu ⇒ traçabilité, pas mesure.
3. (183) I6 — témoin `gele` déclaré et exécutant l'acquisition T2 — RÉFUTÉ : `temoins : —` pour 319 et 320.
4. (183) I5 — `I_s` par graine — NON CONCLUANT : jamais écrit (ch. 2 pt 13), non recalculable.
5. (183) I7 — aucun résultat citable sans `EXPERIMENT_VALID` — APPLIQUÉ : fil déclaré clos pour défaut d'instrument.
6. (183) La question de la mission (écart à l'additivité mesurable et non nul) — NON TESTÉE ; seul énoncé disponible : borne de puissance à n=8.
7. (184) La prémisse « réutiliser 320 comme plan 2×2 » est RÉFUTÉE ; `infi-8-livrable-2` reste OUVERTE au gate — NON RÉSOLUE.
8. (184) La 185 amendée exige un banc neuf à boucle interne (quatre cellules, `seed` publiée) et `max_abs_LMB_Omega_dW` + `I_s` déclarés au contrat ET écrits — VALIDÉ comme exigence de conception ; `max_LMB_Omega` hors pièces à conviction — RÈGLE.
9. (188) La 185 n'a jamais été exécutée ; 321 et 322 `EXPERIMENT_INVALID`, 317/318 INVALID, 319/320 VALID avec `temoins : —` ⇒ trois missions consécutives sans verdict tranché (183, 185, 187) — VALIDÉ.
10. (188) Le motif de registre de 322 est FAUX au sens littéral : `_labo.phase(f"c{rejeu}{si}_acquisition_A")` EST appelé (cinq attestations) ; défaut réel = nom de phase dynamique ré-attesté 16 fois par graine, exécution principale lancée sans argument — VALIDÉ (constat convergent des trois agents) ; interpolation vs répétition NON TRANCHÉ.
11. (190) Le témoin de rejeu à budget apparié N'EXISTE PAS dans 320 : 01 et 11 sont tous deux à budget 34, aucune cellule « rejeu seul à budget 17 » n'isole l'effet du rejeu de celui du budget ⇒ question du rejeu non tranchée par appariement propre — INFÉRENCE OPÉRATIONNELLE NON RÉSOLUE au gate (`infi-8-livrable-2`), non citable comme fait.
12. (190) La formulation initiale de I12bis (cellule « SI seule à budget apparié sans rejeu ») est écartée (cellule inexistante) et remplacée par l'appariement P_SI 00↔10 — VALIDÉ comme correction tracée (arbitre du rapport de 190).
13. (190) Le banc 320 ne satisfait pas la finalité de l'axe B : instrumentation d'une couche unique croisée avec un mécanisme, pas une composition de deux mécanismes certifiés — VALIDÉ (constat de portée).

## Chapitre 8 — Composition rejeu × importance paramétrique (fil 147→182)

**Structure et fonctionnement.** Bras `gele`/`no_replay`/`contingent`/`non_contingent` étendus à `importance`/`importance_permutee` ; bancs 295, 305, 309, 310, 313, 315/316 ; métrique de rétention `old_mse`.

**Propriétés testées et résultats.**
1. (147) Principe SI (Zenke 2017) établi en littérature ; comparaison SI vs rejeu partiellement établie (van de Ven 2020) — NON TESTÉ ici.
2. (159/166) Budget d'état des bras de 304 DIFFÈRE (4 vs 8) ⇒ comparaison non appariée — RÉFUTÉ.
3. (166/167) Aucune expérience du fil n'est à la fois VALID, à canal actif attesté et à témoin déclaré — VALIDÉ.
4. (173) R203 : rétention de 310 mesurée immédiatement après une phase où les mécanismes agissent ⇒ mesure non conforme — RÉFUTÉ au sens.
5. (175) `banc_quatre_bras.py` n'a pas de bras `importance` et son `--a` est NON LU — VALIDÉ.
6. (179) Le facteur B de 313 est répulsif sans ancre ⇒ ne teste pas SI — NON CONCLUANT.
7. (181/182) 315 et 316 identiques et non validés ; 314 sans enregistrement ⇒ aucun fait citable — VALIDÉ ; fil écarté pour défaut d'instrument (I2) — RÈGLE DE CLÔTURE ; confirmé non levé en 183.
8. (184) Novelty-check : composition rejeu × consolidation = PRINCIPE ÉTABLI à grande échelle (SYNERgy [CLAIM_SUPPORTE] ; van de Ven 2020 [CLAIM_SUPPORTE] ; alphaXiv 2509.00047 [CLAIM_SUPPORTE] ; Nature Comm. s41467-025-64601-w [CLAIM_SUPPORTE]) ; le SENS du compromis est établi ; reste OUVERT la mesure appariée par graine à budget compté sur petit banc (P = 17) — VALIDÉ.
9. (188) La mesure d'interaction entre mécanismes composés n'est plus une revendication — elle est publiée ([CLAIM_SUPPORTE] arXiv:2609.06986v1, interaction SUPER-ADDITIVE ; Stoerk et al. 0.331 additif vs 0.555 ± 0.034 mesuré [URL_OK] ; arXiv:2609.33620 [URL_OK] ; arXiv:2608.11690 Cor. V.7 [URL_OK]) ; le coût est aussi mesuré ([CLAIM_SUPPORTE] ICLR 2026, temps ×4–5) — RÈGLE.
10. (188) Ce qui reste ouvert : mesure appariée par graine à budget d'état compté sur petit banc (P = 17), dépendance à la longueur de séquence, prédiction d'interaction confrontée à la mesure (déjà publiée en régime linéaire, arXiv:2606.18024 ⇒ revendicable seulement en non linéaire à petite échelle) — VALIDÉ.
11. (190) Novelty-check de la 191 : le RÉGIME d'apprentissage incrémental est déjà tranché — van de Ven & Tolias 2022 [CLAIM_SUPPORTE] définit les trois régimes et documente que les méthodes de régularisation réussissent en task-incremental et s'effondrent en domain-incremental ⇒ le régime ne peut PAS être revendiqué comme résultat, seulement manipulé comme facteur — VALIDÉ.
12. (190) La composition SI × rejeu est établie en performance à grande échelle (Sarfraz et al., SYNERgy, CoLLAs 2022, PMLR v199 [CLAIM_SUPPORTE], comparaison à oEWC, SI, ER, DER++, LwF, CLS-ER sous protocoles uniformes) ; le régime y est une variable de scénario, NON un facteur d'interaction mesuré ⇒ la 191 ne revendique que l'interaction mesurée sur petit banc apparié, jamais la supériorité de la composition — VALIDÉ.

## Chapitre 9 — Protocoles méthodologiques transverses (R191→R210)

**Structure et fonctionnement.** Règles de contrôle nées des sessions : placement de la mesure de rétention, lecture du code exécuté, unité graine, appariement des budgets, bornes par graine.

**Propriétés testées et résultats.**
1. R191/R203 — rétention mesurée après une phase sans gradient de tâche — RÈGLE APPLICABLE (violée par 310, 313).
2. R199 — état alloué/rempli/compté mais jamais relu = témoin déguisé — RÈGLE APPLICABLE.
3. R200/R202 — métrique « rendue » ≠ métrique dérivée ; relire la FORMULE dans le code exécuté — RÈGLE APPLICABLE.
4. R204 — tout recalcul d'une statistique dérivée doit citer ses quatre valeurs d'entrée — RÈGLE (183).
5. R198/R197 — ne jamais citer un statut d'inventaire de mémoire ; appeler l'outil au même tour — RÈGLE APPLICABLE.
6. (184) Une inférence opérationnelle non résolue bloque le livrable même quand la décision scientifique est SOUTENUE — RÈGLE DE LECTURE DU GATE.
7. (188) Le motif d'invalidité du registre n'est pas une description du code : le lire comme un symptôme, non comme un diagnostic, qui peut être littéralement faux (322, ch. 7 pt 10) — RÈGLE.
8. (190, R210) Pour juger si une métrique « interactions » est réellement calculée, ne pas comparer sa valeur aux entrées publiées : construire d'abord le TEST d'invariance par graine — RÈGLE NOUVELLE (mission 189, exp. 323 EXPERIMENT_VALID, constat convergent sur 60/64 lignes lues).
9. (190) Un critère directionnel à une seule métrique est trompeur (s7 : Δold = −1.353153 vs Δnew = +2.136892) ⇒ tout critère de composition doit être au moins bidimensionnel (rétention ET acquisition) — RÈGLE DE CONCEPTION (l'inférence `infi-8-livrable-1` reste non résolue au gate).
10. (190) Un diagnostic tiré d'une graine isolée n'est pas un comportement (médiane de Δnew ≈ +0.079 sans s7) ⇒ critère de la 191 fixé sur la MÉDIANE sur 8 graines — RÈGLE.

## Chapitre 10 — Défauts d'instrument documentés (registre de clôture)

**Structure et fonctionnement.** Catalogue des défauts de montage qui invalident une mesure sans réfuter l'hypothèse scientifique ; liste de contrôle avant toute nouvelle soumission.

**Propriétés testées et résultats.**
1. `poids_concernes` en PROSE ⇒ invalidité (078).
2. Cellules sélectionnées par argparse et non par la boucle de mise à jour (179, 183) — RÉFUTÉ.
3. Budget d'état déclaré ≠ état vivant (179 : 49:49 vs 294) — RÉFUTÉ.
4. Rétention mesurée après un gradient de tâche (310, 313) — RÉFUTÉ.
5. Régularisation répulsive sans ancre présentée comme SI (313) — RÉFUTÉ.
6. `gele` n'exécutant aucun pas de T2 (305, 317) — RÉFUTÉ.
7. Métrique calculée dans la boucle et jamais écrite dans `metrics.json` (318 `I_s__ancre`, 320 `I_s`) — RÉFUTÉ.
8. Métrique mesurée AVANT la phase où le mécanisme agit (183 : `max_LMB_Omega`) — RÉFUTÉ comme pièce à conviction.
9. Attestations de phase répétées quatre fois par exécution (183, 317) — RÉFUTÉ.
10. Recalculs humains divergents d'une statistique dérivée sans citation des entrées (183) — RÈGLE R204.
11. Un plan à quatre cellules exécuté en quatre exécutions séparées n'est pas un plan 2×2 lisible (183) — RÉFUTÉ.
12. Divergence d'outil sur le rendu d'une métrique (`budget_etat_si`/`budget_etat_total`) : défaut de traçabilité, non de mesure (183).
13. Fil clos pour défaut d'instrument après échec répété du même montage (I7, 183) — RÈGLE DE CLÔTURE.
14. (184) Statuts périmés : 320 déclarée invalide par deux agents alors que le registre la porte EXPERIMENT_VALID — écart de dossier, sans effet sur les valeurs citées (R197).
15. (184) Couverture des preuves vide (`expériences valides relues = []`, 75 « ni relues ni écartées ») ⇒ acquis reposant sur l'inventaire et les lectures d'artefact du jour — DÉFICIT CONSIGNÉ.
16. (184) Puissance n = 8 : fil SI × rejeu clos « non concluant à cette puissance », jamais affiné (I2) — RÈGLE.
17. (188) Nom de phase dynamique ré-attesté 16 fois par graine ⇒ phases refusées (321, 322) — RÉFUTÉ comme forme d'attestation ; nom STATIQUE et arguments lus exigés (ch. 7 pt 10).
18. (188) Trois échecs consécutifs du même montage ⇒ montage 2×2 rejeu × SI CLOS, non reproposable même « réparé » sans front neuf (I2 anti-entonnoir) — RÈGLE DE CLÔTURE (inférence `verifiee` au rapport de 188).
19. (188) Couverture des preuves toujours vide ; statuts périmés signalés sur 320 (trois agents) et 228 (un agent) — DÉFICIT CONSIGNÉ (gate en N_A).
20. (188) Une proposition formellement complète peut manquer sa condition de fond (189 : novelty-check non sourcé au tour, mécanismes non nommés ⇒ P1 NON_CONCLUANTE, LIVRABLE_HOLD) — RÈGLE DE LECTURE.
21. (190) Un plan 2×2 DÉSÉQUILIBRÉ (budgets 17/34/17/34, pénalité nulle dans 2 cellules sur 4) rend l'interaction non séparable des effets principaux ⇒ tout montage de composition doit être rééquilibré ou publier la correction (PMC4373880 [CLAIM_SUPPORTE]) — RÉFUTÉ comme base d'estimation d'interaction.
22. (190) Un appariement entre deux cellules de MÊME budget (01↔11) ne contrôle pas le budget : la comparaison est confondue (17 vs 34 dans l'autre sens) ⇒ exiger une cellule de rejeu à budget apparié — RÉFUTÉ comme appariement.
23. (190) Un critère de clôture doit être écrit AVANT exécution et porter sur une statistique robuste (médiane sur 8 graines), jamais sur une graine isolée ni sur une métrique unique — RÈGLE (cf. ch. 9 pts 9–10).
24. (190) Le gate peut rester LIVRABLE_HOLD alors que P1 = SOUTENUE et que 12 contrôles sur 13 passent : le bloquant unique est `inference_validation` (infi-8-livrable-1 et -2 ouvertes) — les inférences opérationnelles non résolues ne sont pas effacées par une décision positive — CONSTAT MÉCANIQUE.
