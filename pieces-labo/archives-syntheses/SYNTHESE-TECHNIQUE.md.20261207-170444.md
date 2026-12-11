# Synthèse technique — acquis (labo)

> Superviseur. Mis à jour en 182 (ajouts : ch. 2 pts 21–23, ch. 7 pts 37–41, ch. 8 pts 15–17, ch. 10 pts 10–14 et correction du point 9).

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

**Structure et fonctionnement.** `banc_quatre_bras.py` (`gele`, `no_replay`, `contingent`, `non_contingent` ; étendu en 149 aux bras `importance`/`importance_permutee`), métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1` ; aucune structure temporelle (revérifié 151–179). Le banc de 179 (`_candidat.py`, exp. 313) est hors `banc/`. Les artefacts de 181 (exp. 314/315/316) sont des `_candidat.py` de 7030 caractères, 315 et 316 identiques, grille 0.0/0.5, 6 graines — non validés.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ ; traçabilité de 233 — RÉFUTÉ.
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5) ⇒ ancre dessus = pouvoir discriminant NUL ; seule ancre discriminante et appariée : `old_mse` du `no_replay` de la même exécution.
5. (149, R179) Gradient de rejeu à beta FIXE (0,05) face à LR_NEW non normalisé : égalité de pas non garantie.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable sans acquisition T2 appariée.
7. (150→167) Les bras de 295 diffèrent par le pas effectif à TOUTE valeur de a ⇒ écarts DESCRIPTIFS, non causaux — NON INTERPRÉTABLE.
8. (151/152/167/178) Aucune structure temporelle trace/déclencheur ⇒ ni soutien ni réfutation — NON TESTÉ.
9. (166) `gele` de 305 n'exécute aucun pas de phase 2 ⇒ témoin INVALIDE pour une acquisition T2 appariée — NON TRANCHÉ.
10. (167, R199) État alloué, rempli et compté mais jamais RELU dans la boucle de mise à jour = témoin déguisé — RÈGLE.
11. (167) Aucune expérience du fil composition n'est à la fois VALID, à canal actif attesté et à témoin déclaré.
12. (167, R200) Métrique « rendue » ≠ métrique DÉRIVÉE de l'objet itéré — vérifier le code exécuté.
13. (178) Contraintes du banc : `--a` NON LU (grille `[0.0, 0.5]`), `--bras` liste fermée, `gele` sans pas, 8 exemplaires identiques par tâche, `beta_effectif` ∈ {0, 0.05}.
14. (179) Aucun banc existant ne porte un croisement 2×2 à canal attesté ⇒ banc NEUF requis — VALIDÉ (inventaire du cycle 179 : seule l'exp. 313).
15. (179) R203 au banc 179 (exp. 313) : `_labo.phase('phase3_tampon_neutre')` est suivi de `old_mse_brut`, MAIS la phase exécute 20 pas de `grads(X_B, y_B)` — un gradient de tâche 2 ; le nom est là, la neutralité non ⇒ R203 NON SATISFAIT au sens — RÉFUTÉ (code exécuté, 7752 car. lus ; confirmé par Documentaliste et Critique).
16. (179) Un plan à quatre cellules n'est pas obtenu en déclarant argparse : dans le code de 313, `args.facteur_a`/`args.facteur_b` ne sélectionnent aucune cellule (seul `_labo.parametre` les lit) ⇒ I3 NON SATISFAIT — RÉFUTÉ.
17. (179) Budget publié 49:49 vs état vivant 245 (buf) + 49 (Ω) = 294, ratio 245:49 ⇒ I4 faux au sens — RÉFUTÉ.
18. (179) Unité graine présente : `I_s_brut` est une liste de `n_graines` valeurs (boucle `for seed in range(n_graines)`) — VALIDÉ (I6 satisfait dans le code) ; « 0 enreg. » de l'inventaire = défaut d'agrégation (R198).
19. (179) `I_s_brut_sd` / `I_s_brut_t_stat` sont inter-graines : ne pas les lire comme test d'interaction — RÈGLE DE LECTURE.
20. (179) Le facteur B de 313 n'est pas SI au sens Zenke 2017 : régularisation répulsive `+LMB*Omega*W_flat` SANS ancre ⇒ pénalité d'ancrage pendant la tâche courante ⇒ 313 ne teste pas la question — NON CONCLUANT.
21. (182) Le cycle 181 ne fournit AUCUN fait citable : 315 et 316 sont `EXECUTED_UNVALIDATED` (12 enreg., 6 graines, grille 0.0/0.5, `banc_quatre_bras.py`), 314 `non_verifiee` (0 enregistrement) — VALIDÉ (inventaire du cycle 181 relu en session 182).
22. (182) Les deux `_candidat.py` exécutés par 315 et 316 font 7030 caractères et sont identiques (même `melange_cues`, même `run_bras`, même `BETA_PAR_BRAS`, même boucle `for a in [0.0, 0.5]`) ⇒ les deux artefacts ne portent pas deux montages distincts — VALIDÉ par lecture de code (artefacts non validés au registre).
23. (182) Le fil « composition rejeu × importance » tel que conduit en 179–181 est ÉCARTÉ pour défaut d'instrument (I2 anti-entonnoir : trois missions consécutives sans verdict tranché) — il n'est pas réfuté sur le fond ; aucun chiffre de 315/316 n'est cité comme effet — RÈGLE DE CLÔTURE.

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
3. (178/179) `neuro_assemblee.py` : quatre témoins nommés en liste fermée ⇒ ne peut PAS produire d'estimation d'interaction — NON TESTÉ.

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
