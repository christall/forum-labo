# Synthèse technique — acquis (labo)

> MAJ 194 (désignation ; P1 = NON_CONCLUANTE ; gate LIVRABLE_OK). Nouveaux acquis : ch. 1 pt 7, ch. 2 pts 17–20, ch. 7 pts 25–28, ch. 8 pts 19–23, ch. 9 pts 17–19, ch. 10 pts 30–34. Acquis antérieurs conservés (rapports 006→193).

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
7. (194) Lecture de 325 (EXPERIMENT_VALID) : le facteur **KV n'a AUCUN effet mesurable** — `old_mse_brut` et `new_mse_brut` strictement identiques entre kv=0 et kv=1 à rejeu et graine fixés (0.414930/0.128151 à rejeu=0 ; 0.063609/0.273746 à rejeu=1) ⇒ métriques primaires mortes sur ce facteur — VALIDÉ (constat sur artefact VALID ; cf. ch. 2 pt 17).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)

**Structure et fonctionnement.** `banc_quatre_bras.py` (`gele`, `no_replay`, `contingent`, `non_contingent` ; étendu 149 à `importance`), métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1` ; aucune structure temporelle (revérifié 151–179). 183 : une exécution = une cellule, 8 graines, P = 17 ; 187 (321, 322) INVALID ; 191 (324) : banc neuf à boucle interne, 4 cellules × 16 graines, VALID mais métrique dérivée morte ; 192 : désignation seule ; 194 : désignation seule (quota dev 0), lectures de 325 et 326.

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
10. (183) 317/318 INVALID, 319/320 VALID ; plan à quatre cellules NON réalisé ; `I_s` calculé et jamais écrit ; `max_LMB_Omega` identique par construction ⇒ borne de puissance à n=8 — VALIDÉ (R204).
11. (184) Canal SI vivant et confiné dans 320 : `max_abs_LMB_Omega_dW` = 0.000000 sur 00/10, 0.024863–0.124057 sur 01/11 — VALIDÉ ; désappariement de budget ANNULÉ dans le contraste (17/34) — VALIDÉ ; appariement par graine attesté — VALIDÉ.
12. (190) Plan 320 DÉSÉQUILIBRÉ (17/34/17/34, pénalité nulle dans 2 cellules sur 4) ⇒ `I_s` non interprétable ; `I_s`/`interaction` ABSENTES de `metrics.json` — VALIDÉ (PMC4373880 [CLAIM_SUPPORTE]).
13. (190) Critère à une seule métrique trompeur (s7 : Δold = −1.353153 vs Δnew = +2.136892) ; « ×11 sur s7 » = point unique ; signe du rejeu variable sur 8 graines ; 01↔11 confondu avec le budget — RÉFUTÉ comme lecture univoque.
14. (191) Grille bouclée RÉALISÉE dans 324 : 4 cellules distinctes × 16 graines en une exécution, `seed` publiée, I2 formellement satisfait — VALIDÉ (mais inopérant, ch. 7 pt 15).
15. (191) Le banc 324 n'est PAS à jeter : `old_mse_brut` ∈ [0.042008, 1.565021] sur 60 lignes, aucune MSE aberrante (R208), oubli en `00` = oubli attendu (R205) — VALIDÉ.
16. (192) Lecture par graine de 324 : `I_s` = `I_s_corrige` identiques dans les 4 cellules d'une graine (seed 0 : 0.531231 ×4 ; seed 6 : 0.781037 ×4 ; seed 12 : 0.043656 ×4) alors que `old_mse_brut` varie à graine fixe (seed 0 : 0.768723 / 0.295267 / 0.172286 / 0.230061) ⇒ simulation non inerte, seule la métrique dérivée l'est — VALIDÉ (60/64 lignes).
17. (194) **Le facteur rejeu est VIVANT sur les métriques primaires dans 325** : `old_mse_brut` 0.414930 (rejeu=0) → 0.063609 (rejeu=1) ; `new_mse_brut` 0.128151 → 0.273746 (témoin `contingent`) — VALIDÉ (agrégé et par graine, 60/128 lignes).
18. (194) **`I_s_fusion` de 325 est MORTE** : identique entre les quatre cellules d'une même graine, comme `I_s`/`I_s_corrige` en 324 et `I_s_brut` en 326 — VALIDÉ (cas reproductible, cf. ch. 7 pt 25).
19. (194) `old_mse_fusion` de 325 mesure `(1−λ)·y_net + λ·yA` avec `lam = 0.5 if kv else 0.0`, `keys = uA`, `values = yA` posés AVANT la phase 1 ⇒ la « rétention » de la cellule KV compare `λ·oracle_A` à `0` : elle ne mesure pas une interaction — VALIDÉ par lecture du code exécuté.
20. (194) `new_mse_fusion` de 325 est **structurellement pénalisé** : `mem_read(uB, keys=uA, values=yA)` renvoie toujours une valeur de A ⇒ le coût sur new (0.128151 → 0.558206) est contraint par λ, pas observé — VALIDÉ (arithmétique de construction).

## Chapitre 3 — Réseaux linéaires (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection rang 8, six bras), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Projecteurs : avantage — NON CONCLUANT (−0,027, IC ∋ 0) ; révision contrôlée bat le gel — VALIDÉ (−0,144) ; référence R domine — VALIDÉ (0,069).
2. Loi C, avantage spécifique — RÉFUTÉ (D4) ; gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation M, mémoire KV optionnelle, tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants — RÉFUTÉ (029) ; méta-appris bat réglé — RÉFUTÉ (025) ; grille de validation bouge m — VALIDÉ ; budget égal garanti — VALIDÉ.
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
1. Plan 2×3 sépare support et cible — RÉFUTÉ (deux cellules par support sont des doublons) ; `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines).
2. À support nul seule W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation — RÉFUTÉ ; érosion `iid|courante` — RÉFUTÉ.
3. `lr_eff_count`, `ops_rule`, quatre blocs instrumentés — RÉFUTÉS ; `atol_nul_recalculee` (≈44,8) falsifiable — RÉFUTÉ (max `old_mse` 8,77) ; classement des règles stable entre graines — RÉFUTÉ.
4. `nul|courante ≡ nul|nul_recalculee` — NON CONCLUANT (fenêtre 60/72) ; P1 de 084 NON_CONCLUANTE.

## Chapitre 7 — Banc 2×2 rejeu contingent × Synaptic Intelligence ancrée (183 / 185 / 191 / 193)

**Structure et fonctionnement.** Deux réseaux tanh 6→2→1 identiques (P = 17), tâche A puis B, plan `--rejeu {0,1}` × `--si {0,1}`, phases attestées. 183 : 317/318 INVALID, 319/320 VALID, 8 graines, une exécution = une cellule ; 185 jamais exécutée ; 187 (321, 322) INVALID ; 191 : banc NEUF (324, `dev-20261208-085027-181641/sortie`), boucle interne 4 cellules × 16 graines, `budget_etat_rejeu`/`budget_etat_si`/`budget_etat_total`, `I_s`, `I_s_corrige`, `decal_term`, `max_abs_LMB_Omega_dW` au contrat, EXPERIMENT_VALID ; 192 : désignation, aucune expérience ; 193 : 325 (`dev-20261208-092629-367474/sortie`) et 326 (`dev-20261208-093946-721161/sortie`), bancs KV × rejeu, toutes deux EXPERIMENT_VALID ; 194 : désignation, lecture de 325/326.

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
12. (190) I12bis écartée, remplacée par l'appariement P_SI 00↔10 — VALIDÉ comme correction tracée.
13. (190) 320 ne satisfait pas la finalité de l'axe B : instrumentation d'une couche unique croisée avec un mécanisme — VALIDÉ (constat de portée).
14. (191) 324 satisfait les invariants de FORME : I1 (SI ancrée, aucun proxy), I4 (phases littérales), I8 (phase neutre sans gradient), I2 formellement — VALIDÉ.
15. (191) **D1 — `I_s` EST MORTE** : valeur IDENTIQUE dans les quatre cellules de chaque graine (seed 0 → 0.531231 ×4 ; seed 6 → 0.781037 ×4 ; seed 8 → 0.802720 ×4 ; seed 12 → 0.043656 ×4) alors que `old_mse_brut` varie (seed 6 : 1.565021 / 0.920904 / 0.234439 / 0.214206) ⇒ R210 ÉCHOUE, R211 s'applique — VALIDÉ.
16. (191) Le joint des quatre cellules n'existe pas dans la valeur publiée ⇒ calcul très probablement sur liste vide ou scalaire répété — VALIDÉ (arithmétique) ; LIGNE fautive NON TRANCHÉE (code tronqué 8000/11768).
17. (191) Diagnostic causal « calcul hors boucle cellule » RETIRÉ par son auteur : recalculs concordants seeds 0/1/12, discordants seeds 6 (0.623884 ≠ 0.781037) et 8 (0.894581 ≠ 0.802720) — NON TRANCHÉ.
18. (191) Explication par arrondi/troncature — RÉFUTÉE : les deux discordances vont en sens opposés.
19. (191) `decal_term` ≡ 0 et `I_s_corrige` ≡ `I_s` sur 64 lignes ⇒ correction non calculée ; I5 satisfait par AUCUNE branche — NON SATISFAIT.
20. (191) Désappariement de 320 = CONSTANTE CONNUE : `budget_etat_si = P if si_val else 0` (P = 17) ⇒ décalages {00: 0, 01: 17, 10: 0, 11: 17} — VALIDÉ.
21. (191) Un `decalage_XX` en dur serait une hypothèse cachée : DÉRIVÉ de `budget_etat_total`, publié par cellule, non transposable (320 : 17/34/17/34 ; 323 : 33/66/33/66) — RÈGLE VALIDÉE.
22. (192) Mode d'échec de 191 nommé et REPRODUCTIBLE PAR CONSTRUCTION : « métrique dérivée agrégée au mauvais niveau + budget déclaré non appariable » — VALIDÉ (reproduction par construction ; localisation CONDITIONNELLE).
23. (192) Budget d'état du rejeu APPARIABLE, celui de SI non : `budget_etat_rejeu` = 0.000000 sans rejeu, 56.000000 avec, identique à si=0 et si=1 — VALIDÉ (par graine, 324).
24. (192) Le fil « certification d'instrument » n'a PAS d'observable propre ⇒ composition rejeu × KV à auto-test de vie intégré au contrat adoptée par les trois rôles — VALIDÉ (inférence `verifiee` ; périmètre : dissociation instrument/objet).
25. (194) **Le mode d'échec « métrique dérivée morte » est REPRODUIT dans 326** : `I_s_brut` = 0.000037 (principal) et 0.006142 (kv_exacte) identiques dans les 4 cellules, sur les 60/64 lignes lues — VALIDÉ (R212 appliqué AVANT interprétation).
26. (194) La nullité de `I_s` en 326 N'EST PAS due à un `lam` non apparié : `lam = LAM if kv_apprise else 0.0` rend `lam` apparié (0.0/0.5) ; la cause est que la table KV, **gelée en phase 2**, est identique entre les deux modalités de rejeu à graine fixe — VALIDÉ par lecture du code exécuté.
27. (194) « `K`/`V` ne sont jamais mis à jour en 326 » — **RÉFUTÉ** : le code montre `V = V - LR*dV ; K = K - LR*dK` en phase 1, puis gel en phase 2 ; formulation correcte « apprise en P1, gelée en P2 » — VALIDÉ.
28. (194) « 326 résout O8 en publiant `budget_kv/rejeu/total/ecart` » — **RÉFUTÉ** : `budget_ecart = budget_kv − budget_rejeu` est une différence de budgets hétérogènes sans sémantique de contrôle (variation observée de −256 à +1024) ; la publication existe, la métrique est mécaniquement fausse — VALIDÉ.
