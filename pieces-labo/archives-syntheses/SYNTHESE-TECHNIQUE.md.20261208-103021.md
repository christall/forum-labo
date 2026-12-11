# Synthèse technique — acquis (labo)

> MAJ 192 (désignation : bilan + novelty-check + proposition 193 ; P1 = SOUTENUE, gate LIVRABLE_HOLD). Nouveaux acquis : ch. 2 pt 16, ch. 7 pts 22–24, ch. 8 pts 15–18, ch. 9 pts 14–16, ch. 10 pts 26–29. Acquis antérieurs conservés (rapports 006→191 archivés).

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée.

**Propriétés testées et résultats.**
1. Protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; sans_memoire témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion`, grad_norm_ratio ≈1, decorrelation ≈0 — RÉFUTÉS ; λ curseur monotone — RÉFUTÉ (72) ; `mem_access_ops` coût — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent — VALIDÉ (228) ; régime non saturé — VALIDÉ (073quater).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)

**Structure et fonctionnement.** `banc_quatre_bras.py` (`gele`, `no_replay`, `contingent`, `non_contingent` ; étendu 149 à `importance`), métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1` ; aucune structure temporelle (revérifié 151–179). 183 : une exécution = une cellule, 8 graines, P = 17 ; 187 (321, 322) INVALID ; 191 (324) : banc neuf à boucle interne, 4 cellules × 16 graines, VALID mais métrique dérivée morte ; 192 : désignation seule.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ ; traçabilité de 233 — RÉFUTÉ.
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5) ⇒ ancre dessus = pouvoir discriminant NUL ; seule ancre discriminante : `old_mse` du `no_replay`.
5. (149) Gradient de rejeu à beta FIXE (0,05), LR_NEW non normalisé, acquisition T2 non appariée ⇒ écarts DESCRIPTIFS, non causaux.
6. (151/152/167) Aucune structure temporelle ⇒ NON TESTÉ ; (166) `gele` de 305 n'exécute aucun pas de phase 2 ⇒ témoin INVALIDE.
7. (167, R199/R200) État compté mais jamais RELU = témoin déguisé ; métrique « rendue » ≠ métrique DÉRIVÉE de l'objet itéré — RÈGLES.
8. (179) Aucun banc existant ne porte un croisement 2×2 à canal attesté ⇒ banc NEUF requis — VALIDÉ ; R203 non satisfait dans 313 — RÉFUTÉ ; budget 49:49 vs 294 — RÉFUTÉ ; facteur B de 313 répulsif sans ancre ⇒ NON CONCLUANT.
9. (182) 315/316 `EXECUTED_UNVALIDATED` et identiques, 314 sans enregistrement ⇒ aucun fait citable — VALIDÉ ; fil écarté pour défaut d'instrument — RÈGLE DE CLÔTURE.
10. (183) 317/318 INVALID, 319/320 VALID ; plan à quatre cellules NON réalisé ; `I_s` calculé et jamais écrit ; `max_LMB_Omega` identique par construction ; recalculs humains retirés ⇒ borne de puissance à n=8 — VALIDÉ (R204).
11. (184) Canal SI vivant et confiné dans 320 : `max_abs_LMB_Omega_dW` = 0.000000 sur 00/10, 0.024863–0.124057 sur 01/11 — VALIDÉ ; désappariement de budget ANNULÉ dans le contraste (17/34) — VALIDÉ ; appariement par graine attesté — VALIDÉ.
12. (190) Plan 320 DÉSÉQUILIBRÉ (17/34/17/34, pénalité nulle dans 2 cellules sur 4) ⇒ `I_s` non interprétable ; `I_s`/`interaction` ABSENTES de `metrics.json` — VALIDÉ (PMC4373880 [CLAIM_SUPPORTE]).
13. (190) Critère à une seule métrique trompeur (s7 : Δold = −1.353153 vs Δnew = +2.136892) ; « ×11 sur s7 » = point unique ; signe du rejeu variable sur 8 graines ; 01↔11 confondu avec le budget — RÉFUTÉ comme lecture univoque.
14. (191) Grille bouclée RÉALISÉE dans 324 : 4 cellules distinctes × 16 graines en une exécution, `seed` publiée, I2 formellement satisfait — VALIDÉ (mais inopérant, ch. 7 pt 15).
15. (191) Le banc 324 n'est PAS à jeter : `old_mse_brut` ∈ [0.042008, 1.565021] sur 60 lignes, aucune MSE aberrante (R208), oubli en `00` = oubli attendu (R205) — VALIDÉ.
16. (192) Lecture par graine de 324 reprise comme pièce de la désignation : `I_s` = `I_s_corrige` identiques dans les 4 cellules d'une graine (seed 0 : 0.531231 ×4 ; seed 6 : 0.781037 ×4 ; seed 12 : 0.043656 ×4) alors que `old_mse_brut` varie à graine fixe (seed 0 : 0.768723 / 0.295267 / 0.172286 / 0.230061) ⇒ simulation non inerte, seule la métrique dérivée l'est — VALIDÉ (inférence `verifiee`, convergence indépendante ; 60/64 lignes).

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

## Chapitre 7 — Banc 2×2 rejeu contingent × Synaptic Intelligence ancrée (183 / 185 / 191)

**Structure et fonctionnement.** Deux réseaux tanh 6→2→1 identiques (P = 17), tâche A puis B, plan `--rejeu {0,1}` × `--si {0,1}`, phases attestées. 183 : 317/318 INVALID, 319/320 VALID, 8 graines, une exécution = une cellule ; 185 jamais exécutée ; 187 (321, 322) INVALID ; 191 : banc NEUF (324, dossier `dev-20261208-085027-181641/sortie`), boucle interne 4 cellules × 16 graines, `budget_etat_rejeu`/`budget_etat_si`/`budget_etat_total`, `I_s`, `I_s_corrige`, `decal_term`, `max_abs_LMB_Omega_dW` au contrat, EXPERIMENT_VALID ; 192 : désignation, aucune expérience.

**Propriétés testées et résultats.**
1. (183) I1 — cellules sélectionnées par la boucle et non par argparse — RÉFUTÉ : une exécution = une cellule.
2. (183) I2 — budget d'état apparié et mesuré — VALIDÉ sur la publication ; divergence d'OUTIL sur le rendu ⇒ traçabilité, pas mesure.
3. (183) I6 — témoin `gele` déclaré et exécutant T2 — RÉFUTÉ (`temoins : —`, 319 et 320).
4. (183) I5 — `I_s` par graine — NON CONCLUANT : jamais écrit, non recalculable.
5. (183) I7 — aucun résultat citable sans `EXPERIMENT_VALID` — APPLIQUÉ : fil clos pour défaut d'instrument.
6. (183) Question de la mission (écart à l'additivité non nul) — NON TESTÉE ; seul énoncé : borne de puissance à n=8.
7. (184) « Réutiliser 320 comme plan 2×2 » — RÉFUTÉ ; `infi-8-livrable-2` reste OUVERTE.
8. (184) La 185 amendée exige un banc neuf à boucle interne et `max_abs_LMB_Omega_dW` + `I_s` déclarés ET écrits — VALIDÉ comme exigence de conception.
9. (188) 185 jamais exécutée ; 321/322 INVALID ⇒ trois missions consécutives sans verdict tranché — VALIDÉ.
10. (188) Motif de registre de 322 FAUX au sens littéral : `_labo.phase(...)` EST appelé ; défaut réel = nom de phase dynamique ré-attesté 16 fois par graine — VALIDÉ.
11. (190) Témoin de rejeu à budget apparié INEXISTANT dans 320 (01 et 11 tous deux à 34) — INFÉRENCE OPÉRATIONNELLE NON RÉSOLUE au gate, non citable.
12. (190) I12bis (« SI seule à budget apparié sans rejeu ») écartée, remplacée par l'appariement P_SI 00↔10 — VALIDÉ comme correction tracée.
13. (190) 320 ne satisfait pas la finalité de l'axe B : instrumentation d'une couche unique croisée avec un mécanisme — VALIDÉ (constat de portée).
14. (191) 324 satisfait les invariants de FORME : I1 (SI ancrée, aucun proxy), I4 (phases littérales), I8 (phase neutre sans gradient), I2 formellement — VALIDÉ.
15. (191) **D1 — `I_s` EST MORTE** : valeur IDENTIQUE dans les quatre cellules de chaque graine (seed 0 → 0.531231 ×4 ; seed 6 → 0.781037 ×4 ; seed 8 → 0.802720 ×4 ; seed 12 → 0.043656 ×4) alors que `old_mse_brut` varie (seed 6 : 1.565021 / 0.920904 / 0.234439 / 0.214206) ⇒ R210 ÉCHOUE, R211 s'applique — VALIDÉ.
16. (191) Le joint des quatre cellules n'existe pas dans la valeur publiée : aucune double différence sur les quatre `old_mse_brut` d'une graine ne peut produire une constante inter-cellules ⇒ calcul très probablement sur liste vide ou scalaire répété — VALIDÉ (arithmétique) ; LIGNE fautive NON TRANCHÉE (code tronqué 8000/11768).
17. (191) Diagnostic causal « calcul hors boucle cellule » RETIRÉ par son auteur : recalculs concordants seeds 0/1/12, discordants seeds 6 (0.623884 ≠ 0.781037) et 8 (0.894581 ≠ 0.802720) ⇒ motif NON PRÉDIT par (a) ni (b) — NON TRANCHÉ.
18. (191) Explication par arrondi/troncature — RÉFUTÉE : les deux discordances vont en sens opposés.
19. (191) `decal_term` ≡ 0 et `I_s_corrige` ≡ `I_s` sur 64 lignes ⇒ correction non calculée ; I5 satisfait par AUCUNE branche — NON SATISFAIT.
20. (191) Désappariement de 320 = CONSTANTE CONNUE : `budget_etat_si = P if si_val else 0` (P = 17) ⇒ décalages {00: 0, 01: 17, 10: 0, 11: 17} ; soustraire un scalaire déterministe ne change pas la variance — VALIDÉ.
21. (191) Un `decalage_XX` en dur serait une hypothèse cachée : DÉRIVÉ de `budget_etat_total`, publié par cellule, non transposable (320 : 17/34/17/34 ; 323 : 33/66/33/66) — RÈGLE VALIDÉE.
22. (192) Mode d'échec de 191 nommé et REPRODUCTIBLE PAR CONSTRUCTION : « métrique dérivée agrégée au mauvais niveau + budget déclaré non appariable » — listes `I_s`/`I_s_corrige` hors boucle de cellule, aucun `_labo.metrique('I_s', …)` dans le corps de cellule lu, `budget_etat_si = P` sans allocation — VALIDÉ (reproduction par construction ; zone d'écriture hors fenêtre ⇒ localisation CONDITIONNELLE).
23. (192) Budget d'état du rejeu APPARIABLE, celui de SI non : `budget_etat_rejeu` = 0.000000 sans rejeu, 56.000000 avec rejeu, identique à si=0 et si=1 — VALIDÉ (par graine, 324).
24. (192) Le fil « certification d'instrument » n'a PAS d'observable propre : simulation vivante, métrique morte ⇒ une 193 de certification ne mesurerait rien de neuf ; composition rejeu × KV à auto-test de vie intégré au contrat adoptée par les trois rôles (Documentaliste t2 §2-4, Critique t1 §3, Concepteur t2 §2) — VALIDÉ (inférence `verifiee` ; périmètre : dissociation instrument/objet, non supériorité de rejeu × KV, non testée).

## Chapitre 8 — Composition rejeu × importance paramétrique (fil 147→192)

**Structure et fonctionnement.** Bras `gele`/`no_replay`/`contingent`/`non_contingent` étendus à `importance`/`importance_permutee` ; bancs 295, 305, 309, 310, 313, 315/316, puis 324 (191) ; métrique de rétention `old_mse`. 192 : bilan et désignation de la composition rejeu × KV (proposition 193).

**Propriétés testées et résultats.**
1. (147) Principe SI (Zenke 2017) établi ; comparaison SI vs rejeu partiellement établie (van de Ven 2020) — NON TESTÉ ici.
2. (159/166) Budget d'état des bras de 304 DIFFÈRE (4 vs 8) ⇒ comparaison non appariée — RÉFUTÉ.
3. (166/167) Aucune expérience du fil n'est à la fois VALID, à canal actif attesté et à témoin déclaré — VALIDÉ.
4. (173) R203 : rétention de 310 mesurée après une phase où les mécanismes agissent — RÉFUTÉ au sens.
5. (175) `banc_quatre_bras.py` n'a pas de bras `importance` et son `--a` est NON LU — VALIDÉ.
6. (179) Facteur B de 313 répulsif sans ancre ⇒ ne teste pas SI — NON CONCLUANT.
7. (181/182) 315 et 316 identiques et non validés ; 314 sans enregistrement ⇒ aucun fait citable — VALIDÉ ; fil écarté pour défaut d'instrument — RÈGLE DE CLÔTURE.
8. (184) Novelty-check : composition rejeu × consolidation = PRINCIPE ÉTABLI à grande échelle (SYNERgy [CLAIM_SUPPORTE] ; van de Ven 2020 [CLAIM_SUPPORTE]) ; reste OUVERT la mesure appariée par graine à budget compté sur petit banc — VALIDÉ.
9. (188) La mesure d'interaction est PUBLIÉE ([CLAIM_SUPPORTE] arXiv:2609.06986v1, SUPER-ADDITIVE ; Stoerk et al. 0.331 vs 0.555 ± 0.034 [URL_OK] ; arXiv:2609.33620 [URL_OK]) ; coût mesuré ([CLAIM_SUPPORTE] ICLR 2026, ×4–5) — RÈGLE.
10. (188) Reste ouvert : mesure appariée par graine à budget compté sur P = 17, dépendance à la longueur de séquence, prédiction confrontée à la mesure — VALIDÉ.
11. (190) Régime incrémental déjà tranché — van de Ven & Tolias 2022 [CLAIM_SUPPORTE] : régularisation efficace en task-incremental, effondrée en domain-incremental ⇒ régime manipulé comme facteur, jamais revendiqué — VALIDÉ.
12. (190) Composition SI × rejeu établie en performance à grande échelle (Sarfraz et al., SYNERgy, PMLR v199 [CLAIM_SUPPORTE]) ; régime = variable de scénario, non facteur d'interaction mesuré — VALIDÉ.
13. (191) **Le signe de l'écart-à-l'additivité entre rejeu contingent et SI ancrée N'EST MESURÉ NULLE PART** : `I_s` constante inter-cellules, `I_s_corrige` ≡ `I_s` ⇒ question NON TESTÉE ; I9 sans référent, I10 non consommé — INVALIDE_METHODOLOGIQUEMENT (P1 de 191).
14. (191) Convergence apparente de trois agents sur les mêmes recalculs ≠ validation indépendante : source unique (`metrics.json`) — RÈGLE DE LECTURE.
15. (192) Le novelty-check « large » de la 193 est FAUX au sens large : interaction super-additive DÉJÀ mesurée (arXiv:2609.06986v1 ; SYNERgy PMLR v199) ⇒ créneau resserré sur rejeu × mémoire externe KV à budget apparié — RÉFUTÉ au sens large, RETIRÉ par les trois rôles.
16. (192) Un cadre théorique DÉFINIT déjà un « interaction score » et prédit des régimes (arXiv:2609.33620 [CLAIM_SUPPORTE]) : la 193 peut seulement MESURER, pas découvrir la notion — VALIDÉ (déjà revendiqué théoriquement).
17. (192) Créneau « rejeu × mémoire externe KV » : AUCUNE littérature trouvée sous quota épuisé (recherche web en échec tours 1–4) ⇒ ouverture [HYPOTHESE], jamais [FAIT] — NON CONCLUANT (novelty-check incomplet, à refaire en 193).
18. (192) Positionnement : régime domain-incremental, P = 17, mécanismes appariés (van de Ven & Tolias 2019 [CLAIM_SUPPORTE]) — VALIDÉ comme positionnement, non comme résultat.

## Chapitre 9 — Protocoles méthodologiques transverses (R191→R213)

**Structure et fonctionnement.** Règles nées des sessions : placement de la mesure de rétention, lecture du code exécuté, unité graine, appariement des budgets, bornes par graine, test d'invariance et auto-test d'écart nul des métriques dérivées.

**Propriétés testées et résultats.**
1. R191/R203 — rétention mesurée après une phase sans gradient de tâche — RÈGLE APPLICABLE (violée par 310, 313).
2. R199 — état alloué/rempli/compté mais jamais relu = témoin déguisé — RÈGLE APPLICABLE.
3. R200/R202 — métrique « rendue » ≠ métrique dérivée ; relire la FORMULE dans le code exécuté — RÈGLE APPLICABLE.
4. R204 — tout recalcul d'une statistique dérivée cite ses quatre valeurs d'entrée — RÈGLE (183).
5. R198/R197 — ne jamais citer un statut d'inventaire de mémoire ; appeler l'outil au même tour — RÈGLE APPLICABLE.
6. (184) Une inférence opérationnelle non résolue bloque le livrable même si la décision est SOUTENUE — RÈGLE DE LECTURE DU GATE.
7. (188) Le motif d'invalidité du registre n'est pas une description du code : symptôme, jamais diagnostic — RÈGLE.
8. (190, R210) Pour juger si une métrique « interactions » est calculée, construire d'abord le TEST d'invariance par graine — RÈGLE.
9. (190) Critère à une seule métrique trompeur ⇒ critère de composition au moins bidimensionnel — RÈGLE DE CONCEPTION.
10. (190) Diagnostic sur graine isolée ≠ comportement ⇒ critère sur la MÉDIANE — RÈGLE.
11. (191, R211) Test d'invariance CONCLUANT sur 324 : une expérience peut être EXPERIMENT_VALID et publier une métrique dérivée MORTE — RÈGLE APPLIQUÉE, à appliquer AVANT toute interprétation.
12. (191) Test d'invariance sur la TABLE PAR GRAINE, pas sur l'agrégat — RÈGLE DE PROCÉDURE.
13. (191) Le Critique exige un seuil d'écart nul FIXÉ A PRIORI, non ajusté après lecture — condition non actée, à embarquer dans le prochain contrat.
14. (192) **Toute règle de validité exigeant de VOIR une zone de code est INVÉRIFIABLE par l'outil** : troncature du code exécuté à 8000 caractères, établie trois fois quel que soit le décalage ⇒ l'invariant « fonction nommée visible dans le code » (I6 de la 191) réintroduit le défaut structurel de 191 et doit être remplacé par la seule RECALCULABILITÉ depuis `metrics.json` — RÈGLE DE CONCEPTION (inférence `ouverture`, impact OPERATIONAL, non résolue au gate).
15. (192) Le seuil 1e-9 relatif comme test UNIQUE ne survit pas : remplacé par un test de RANG (invariance inter-cellules), le test de concordance étant CONSERVÉ en plus à seuil réaliste — RÈGLE (contradiction normative vivante avec ch. 10 pt 23 tant que le remplacement n'est pas écrit).
16. (192) Un test de vie s'INTÈGRE AU CONTRAT, pas à l'interprétation a posteriori ; le seuil (« ≥3 valeurs distinctes sur ≥12/16 graines ») reste [HYPOTHESE] non calibrée — RÈGLE EN ATTENTE DE CALIBRATION.

## Chapitre 10 — Défauts d'instrument documentés (registre de clôture)

**Structure et fonctionnement.** Catalogue des défauts de montage qui invalident une mesure sans réfuter l'hypothèse ; liste de contrôle avant toute nouvelle soumission.

**Propriétés testées et résultats.**
1. `poids_concernes` en PROSE ⇒ invalidité (078).
2. Cellules sélectionnées par argparse et non par la boucle (179, 183) — RÉFUTÉ.
3. Budget d'état déclaré ≠ état vivant (179) — RÉFUTÉ.
4. Rétention mesurée après un gradient de tâche (310, 313) — RÉFUTÉ.
5. Régularisation répulsive sans ancre présentée comme SI (313) — RÉFUTÉ.
6. `gele` n'exécutant aucun pas de T2 (305, 317) — RÉFUTÉ.
7. Métrique calculée dans la boucle et jamais écrite dans `metrics.json` (318, 320) — RÉFUTÉ.
8. Métrique mesurée AVANT la phase où le mécanisme agit (183) — RÉFUTÉ comme pièce à conviction.
9. Attestations de phase répétées quatre fois par exécution (183, 317) — RÉFUTÉ.
10. Recalculs humains divergents sans citation des entrées (183) — RÈGLE R204.
11. Plan à quatre cellules exécuté en quatre exécutions séparées : pas un plan 2×2 lisible (183) — RÉFUTÉ.
12. Divergence d'outil sur le rendu d'une métrique : défaut de traçabilité, non de mesure (183).
13. Fil clos pour défaut d'instrument après échec répété du même montage (I7, 183) — RÈGLE DE CLÔTURE.
14. (184) Statuts périmés : 320 déclarée invalide par deux agents alors que le registre la porte EXPERIMENT_VALID — écart de dossier (R197).
15. (184) Couverture des preuves vide (75 « ni relues ni écartées ») ⇒ acquis reposant sur l'inventaire et les lectures d'artefact du jour — DÉFICIT CONSIGNÉ.
16. (184) Puissance n = 8 : fil SI × rejeu clos « non concluant à cette puissance » — RÈGLE.
17. (188) Nom de phase dynamique ré-attesté 16 fois par graine ⇒ phases refusées (321, 322) — RÉFUTÉ comme forme d'attestation.
18. (188) Trois échecs consécutifs du même montage ⇒ montage CLOS, non reproposable même « réparé » sans front neuf — RÈGLE DE CLÔTURE.
19. (190) Plan 2×2 DÉSÉQUILIBRÉ ⇒ interaction non séparable des effets principaux — RÉFUTÉ comme base d'estimation d'interaction.
20. (190) Appariement entre deux cellules de MÊME budget (01↔11) ne contrôle pas le budget — RÉFUTÉ comme appariement.
21. (191) Contrat satisfait en FORME ne garantit pas la VIE de la métrique dérivée ⇒ INVALIDE_METHODOLOGIQUEMENT — RÈGLE.
22. (191) Une correction déclarée au contrat peut être identiquement nulle (`decal_term` ≡ 0) — RÉFUTÉ comme correction.
23. (191) Une métrique dérivée doit être auto-testée à l'écart nul AVANT interprétation, seuil fixé a priori — RÈGLE DE CONCEPTION.
24. (191) Un diagnostic de cause non tranché ne s'écrit pas comme un fait (seeds 6/8) — RÈGLE.
25. (191) Couverture : une seule expérience relue (324) sur 75 listées ; statuts périmés signalés en série — DÉFICIT CONSIGNÉ.
26. (192) Un invariant de forme exigeant de VOIR le code est un défaut de CONCEPTION de contrat (troncature 8000 car.) ⇒ le remplacer par la recalculabilité depuis `metrics.json` — RÈGLE DE CONCEPTION.
27. (192) Un novelty-check partiel (recherche web en échec 4 tours) ne fonde aucune revendication de nouveauté : l'ouverture d'un créneau non documenté s'écrit [HYPOTHESE] — RÈGLE.
28. (192) Une proposition peut être SOUTENUE (P1) et le livrable retenu (LIVRABLE_HOLD) : le blocage porte alors sur une inférence opérationnelle ouverte et un alignement PARTIAL, pas sur la décision scientifique — RÈGLE DE LECTURE DU GATE.
29. (192) Couverture de la 192 : aucune expérience relue ni écartée (66–323 listées comme non relues) ⇒ aucun acquis expérimental nouveau ; les acquis de la session sont méthodologiques et bibliographiques — DÉFICIT CONSIGNÉ.
