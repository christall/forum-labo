# Synthèse technique — acquis de recherche (labo)

## Chapitre 1 — Réseau tanh 6→2 avec mémoire externe clé-valeur fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, puis table clé→valeur remplie des paires de A ; phase 2 sur B avec sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`. Banc `protection_kv_durci.py`.

**Propriétés testées et résultats.**
1. La mémoire protège la SORTIE post-fusion — VALIDÉ (212/213/217).
2. La mémoire protège les POIDS (old_mse_brut) — RÉFUTÉ (036, 050).
3. L'identité des prédictions dépend du contenu de la table — VALIDÉ (026, 037).
4. Le contenu agit à présence égale — VALIDÉ (028 P1).
5. Le contraste pré/post-fusion est recevable — VALIDÉ (041 P1).
6. À λ=1 la lecture mémoire est quasi parfaite — VALIDÉ (217).
7. Le gain de rétention décroît avec a — RÉFUTÉ (65/68).
8. σ inerte sur les cues d'apprentissage — RÉFUTÉ.
9. σ sur les cues nouveaux, pré-fusion — NON TESTÉ.
10. Expérience 65 recevable — INVALIDE_METHODOLOGIQUEMENT.
11. sans_memoire isole le rétrécissement — RÉFUTÉ comme témoin (042).
12. Dépendance à l'initialisation de W — OUVERT.
13. Identité par graine 212/217/219 sur old_mse_brut — VALIDÉ comme constat ; comparaison inter-témoins TAUTOLOGIQUE (053).
14. Rejeu des anciens entrant dans les POIDS en phase 2 du banc actuel — RÉFUTÉ par voir_code (212/219).
15. Nom `metriques_post_fusion` correct — RÉFUTÉ : les `*_brut` sont pré-fusion.
16. Question 053 atteignable avec le banc actuel — RÉFUTÉ.
17. Contraste à trois bras gele/contingent/non_contingent sur old_mse_brut — VALIDÉ (exp 228, hypothèse 195).
18. weight_delta nul en phase 2 pour le bras gele — NON TESTÉ.
19. grad_norm_ratio ≈1 comme preuve d'appariement — RÉFUTÉ (tautologique).
20. decorrelation_non_contingent ≈0 comme résultat — RÉFUTÉ (attestation nécessaire).
21. Contraste en régime NON saturé (a=0) avec plancher gelé — VALIDÉ (073quater ; R77).
22. Coût d'acquisition mesuré sur le même design (P2) — VALIDÉ (073quater).
23. Le levier λ est un curseur monotone de rétention — RÉFUTÉ (exp 72 : old_mse non monotone en λ).
24. `mem_access_ops` mesure un coût opératoire différenciant — RÉFUTÉ : constante (12.0) sur toutes graines, tous λ, tous témoins (exp 72).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS (contingent vs non_contingent à norme L2 égale)

**Structure et fonctionnement.** `banc_quatre_bras.py` : quatre bras (`gele`, `no_replay`, `contingent`, `non_contingent`), phase 2 avec rejeu des anciens entrant réellement dans W ; `non_contingent` = cibles négatées, aucune table de contenu. Métrique principale : `old_mse_brut`.

**Propriétés testées et résultats.**
1. Le rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (exp 228, 073quater).
2. Le bras `gele` sert de plancher explicite en régime non saturé (a=0) — VALIDÉ (073quater).
3. Un bras à contenu nul (β>0, table de zéros) est disponible dans `banc/` — RÉFUTÉ (076, tour 7).
4. Expérience 233 recevable — INVALIDE_METHODOLOGIQUEMENT (poids t/u/s jamais modifiés).
5. Expérience 232 recevable — NON CONCLUANT (EXECUTED_UNVALIDATED).
6. Variante secondaire à norme initiale appariée discriminante — RÉFUTÉ (négatif propre) : `ecart_relatif_norme` = 0.000000.
7. Traçabilité par graine de 233 — RÉFUTÉ : colonne `seed` à None.
8. Deux bras bit-identiques sur toutes les graines de 233 — VALIDÉ comme constat de paramètre inerte (R76/R83).
9. Localisation du motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE ; `valider_contrat` refuse désormais toute valeur non-liste.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection de rang 8, six bras, B_o−B_u), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage spécifique des projecteurs (B_o−B_u) — INDÉTERMINÉ (−0,027, IC chevauchant zéro).
2. Révision contrôlée bat le gel (B_u−F) — VALIDÉ (−0,144).
3. La référence R domine — VALIDÉ (0,069).
4. Loi C, avantage spécifique — RÉFUTÉ (reddition D4).
5. Loi C, gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation globale M, mémoire KV optionnelle (λ=0,5), tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants sur old_mse_brut — RÉFUTÉ (029).
2. Méta-appris bat réglé à budget égal — RÉFUTÉ (025).
3. La grille de validation bouge m — VALIDÉ (025).
4. Budget égal garanti — VALIDÉ (audit 025).
5. sans_memoire teste un contraste — RÉFUTÉ comme témoin (031).
6. La métrique post-fusion mesure la rétention — RÉFUTÉ (024bis).
7. --graine_debut paramétrable — VALIDÉ (031).
8. σ_mem croisable à témoin fixé — VALIDÉ (031).

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex (cellules, plasticité, réservoirs, portes, systèmes symboliques, planificateurs). Détail des 40 propriétés : voir le CATALOGUE-STRUCTURES-NEURONALES.md ; résultats inchangés.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ (étalon analytique).
2. P03 norme >1 prédit l'instabilité — RÉFUTÉ.
3. P09 gel par importance — NON CONCLUANT pour la protection.
4. N10 sonder avant de choisir — RÉFUTÉ (critère primaire).
5. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert.
6. S06 réviser sa confiance — NÉGATIF pour le critère primaire.
7. Entrées externes L06/L07 — non auditées, non citables.
8. Protocoles A2/B/C/E/F — NON TESTÉS ; A2 jamais exécuté.
9. RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement, NON TESTÉ.

## Chapitre 6 — Banc 240 : plan factoriel support d'entrée × règle de cible (mission 084)

**Structure et fonctionnement.** Banc neuf (084) sur modèle tanh 6→2, sans générateur. Facteurs `--support {iid, nul}` × `--cible {courante, figee, zeros}`, plus `--volume`, témoins `gele`, `no_replay`, `nul_recalculee`. Clé `bras|support|cible|seed`. Métriques : `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Expérience 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare l'effet du support de celui de la règle de cible — RÉFUTÉ : deux cellules par support sont des doublons mécaniques ; séparabilité non identifiable.
2. `gele` et `no_replay` sont deux témoins distincts — RÉFUTÉ : identiques bit-pour-bit sur les 8 graines `iid|courante` ; nuancé en 087 : redondance FONCTIONNELLE, non structurelle.
3. `nul_recalculee` est indépendant de `nul|courante` — RÉFUTÉ : identiques au chiffre sur les 4 graines nul visibles.
4. À support nul, seule la voie W2/b2 bouge (W1 inerte, `db1 ≠ 0`) — VALIDÉ par calcul de gradient sur le code relu.
5. La règle « courante » est une auto-distillation en ligne — RÉFUTÉ : `y_rep` calculé AVANT la boucle, cible figée.
6. L'érosion sous `iid|courante` contredit Atkinson/Shin — RÉFUTÉ : prémisse tombée, inférence rejetée.
7. `lr_eff_count` moyen (0.533333) mesure la cellule `(iid,courante)` — RÉFUTÉ : agrège 8 runs actifs et 16 enregistrements à 0 ; 0.875466 n'est la moyenne d'aucune condition (R90).
8. `ops_rule` mesure un coût différenciant — RÉFUTÉ : constant (= 8) dès `lr_eff>0`, et non rendu par `lire_resultats`.
9. Les quatre blocs sont instrumentés séparément — RÉFUTÉ : aucun delta par bloc exposé.
10. `atol_nul_recalculee` (≈44.8) est falsifiable — RÉFUTÉ : max `old_mse` observé 8.77, différences typiques 0–2.5 ; témoin décoratif (R91).
11. Le classement des règles est stable de graine en graine — RÉFUTÉ.
12. Les valeurs `old_mse` > 1 (8.77, 10.42, 11.76) sont des résultats citables — NON CONCLUANT.
13. `compute_interaction` calcule l'interaction sur la bonne variable — RÉFUTÉ : clés par défaut pour les témoins et calcul sur `new_mse`.
14. La redondance `nul|courante ≡ nul|nul_recalculee` est vérifiée sur l'artefact entier — NON CONCLUANT : fenêtre 60/72 (R85).
15. La fin du code exécuté de 240 est lue — NON TESTÉ : 1939 car. sur 9939 non lues.
16. Deux relances filtrées sur `temoins` rendent des données — NON CONCLUANT : retours vides (R79).
17. Décision P1 de 084 — NON_CONCLUANTE (Critique).
