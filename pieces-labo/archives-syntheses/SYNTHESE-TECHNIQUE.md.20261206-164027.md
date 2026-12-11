# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–6 : missions ≤ 113 et 084 (forme brève). Ch. 7–13 : missions 077–158. Mis à jour en 158 : ch. 7 (novelty-check 158), ch. 8 (R181–R188), ch. 10 (300/301/302 relus au code, fil trace/déclencheur clos), ch. 12 (désignation 158), ch. 13 (nouveau : banc 302).

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`.

**Propriétés testées et résultats.**
1. Protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026, 037) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; sans_memoire témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion`, grad_norm_ratio ≈1, decorrelation ≈0 — RÉFUTÉS ; λ curseur monotone — RÉFUTÉ (72) ; `mem_access_ops` coût — RÉFUTÉ (12.0 constant).
6. Contraste gele/contingent/non_contingent — VALIDÉ (228) ; régime non saturé — VALIDÉ (073quater).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1`. Étendu en 149 (14 paramètres, bras `importance`/`importance_permutee`, `n_scalaires_etat__<bras>`) ; résultats au ch. 10. Aucune structure temporelle (délai, trace) — revérifié en 151, inchangé en 152 et 158.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5, identiquement pour les quatre bras) ⇒ ancre ancrée dessus = pouvoir discriminant NUL ; seule ancre discriminante ET appariée : `old_mse` du `no_replay` de la MÊME exécution. `non_contingent` NIE les cibles — confond SIGNE et CONTENU.
5. (149, R179) Gradient de rejeu à coefficient beta FIXE (0,05) face à LR_NEW non normalisé : l'égalité de pas n'est pas garantie par construction.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable sans acquisition de tâche 2 appariée.
7. (150/151/152) Les bras de 295 diffèrent structurellement par le pas effectif appliqué aux poids, à TOUTE valeur de a ⇒ tout écart inter-bras (« importance » 1,32–1,85 contre `no_replay` 2,91–3,47 à a = 0,5) est DESCRIPTIF, non causal — NON INTERPRÉTABLE. Inchangé en 158.
8. (151/152) Le banc n'a AUCUNE structure temporelle trace/déclencheur ⇒ il ne peut ni soutenir ni réfuter un découplage trace/déclencheur ; code nouveau requis — NON TESTÉ.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection rang 8, six bras), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage des projecteurs — NON CONCLUANT (−0,027, IC ∋ 0) ; révision contrôlée bat le gel — VALIDÉ (−0,144) ; référence R domine — VALIDÉ (0,069).
2. Loi C, avantage spécifique — RÉFUTÉ (D4) ; gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation M, mémoire KV optionnelle (λ=0,5), tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants — RÉFUTÉ (029) ; méta-appris bat réglé — RÉFUTÉ (025) ; la grille de validation bouge m — VALIDÉ ; budget égal garanti — VALIDÉ.
2. sans_memoire témoin — RÉFUTÉ (031) ; post-fusion = rétention — RÉFUTÉ (024bis) ; --graine_debut — VALIDÉ ; σ_mem croisable — VALIDÉ.

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex ; 40 propriétés dans CATALOGUE-STRUCTURES-NEURONALES.md.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ ; P03 norme >1 prédit l'instabilité — RÉFUTÉ ; P09 gel par importance — NON CONCLUANT ; N10 sonder avant de choisir — RÉFUTÉ.
2. S05 vérification coûteuse — VALIDÉ à l'acquisition, NON CONCLUANT au transfert ; S06 réviser sa confiance — RÉFUTÉ.
3. L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS ; RigL, Kalman/RLS, SI — littérature seulement (ch. 10).

## Chapitre 6 — Banc 240 : plan factoriel support × règle de cible (mission 084)

**Structure et fonctionnement.** Banc tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, témoins `gele`, `no_replay`, `nul_recalculee` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et cible — RÉFUTÉ : deux cellules par support sont des doublons ; `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines).
2. À support nul seule W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation — RÉFUTÉ ; érosion `iid|courante` — RÉFUTÉ.
3. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ (R90) ; `ops_rule` coût — RÉFUTÉ (constant = 8, non rendu) ; quatre blocs instrumentés — RÉFUTÉ.
4. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ (max `old_mse` 8.77 ; R91) ; classement des règles stable entre graines — RÉFUTÉ.
5. `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85) ; P1 de 084 NON_CONCLUANTE.
