# Synthèse technique — acquis (labo)

> Tenu par le superviseur. Ch. 1–7 : acquis consolidés. Ch. 8–13 : missions 114–119.

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`.

**Propriétés testées et résultats.**
1. La mémoire protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026, 037) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; σ inerte — RÉFUTÉ ; exp 65 — INVALIDE_METHODOLOGIQUEMENT ; sans_memoire comme témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion` — RÉFUTÉ ; grad_norm_ratio ≈1 — RÉFUTÉ ; decorrelation ≈0 — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent — VALIDÉ (228) ; régime non saturé — VALIDÉ (073quater).
7. λ curseur monotone — RÉFUTÉ (72) ; `mem_access_ops` coût — RÉFUTÉ (12.0 constant).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métrique `old_mse_brut`.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) dans `banc/` — RÉFUTÉ (076) ; exp 233 — INVALIDE_METHODOLOGIQUEMENT ; exp 232 — NON CONCLUANT.
3. Variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
4. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection rang 8, six bras), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage des projecteurs — NON CONCLUANT (−0,027, IC ∋ 0) ; révision contrôlée bat le gel — VALIDÉ (−0,144) ; référence R domine — VALIDÉ (0,069).
2. Loi C, avantage spécifique — RÉFUTÉ (D4) ; gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation M, mémoire KV optionnelle (λ=0,5), tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants — RÉFUTÉ (029) ; méta-appris bat réglé — RÉFUTÉ (025) ; la grille de validation bouge m — VALIDÉ ; budget égal garanti — VALIDÉ.
2. sans_memoire comme témoin — RÉFUTÉ (031) ; métrique post-fusion = rétention — RÉFUTÉ (024bis) ; --graine_debut — VALIDÉ ; σ_mem croisable — VALIDÉ.

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex ; détail des 40 propriétés dans CATALOGUE-STRUCTURES-NEURONALES.md.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ ; P03 norme >1 prédit l'instabilité — RÉFUTÉ ; P09 gel par importance — NON CONCLUANT ; N10 sonder avant de choisir — RÉFUTÉ.
2. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert ; S06 réviser sa confiance — RÉFUTÉ.
3. L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS ; RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement.

## Chapitre 6 — Banc 240 : plan factoriel support × règle de cible (mission 084)

**Structure et fonctionnement.** Banc tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, témoins `gele`, `no_replay`, `nul_recalculee` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et cible — RÉFUTÉ : deux cellules par support sont des doublons.
2. `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines), nuancé 087 : redondance FONCTIONNELLE ; `nul_recalculee` indépendant — RÉFUTÉ.
3. À support nul seule la voie W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation en ligne — RÉFUTÉ ; érosion `iid|courante` — RÉFUTÉ.
4. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ : 0.875466 n'est la moyenne d'aucune condition (R90).
5. `ops_rule` coût — RÉFUTÉ (constant = 8, non rendu) ; quatre blocs instrumentés — RÉFUTÉ.
6. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ (max `old_mse` 8.77 ; R91).
7. Classement des règles stable entre graines — RÉFUTÉ ; `compute_interaction` — RÉFUTÉ.
8. `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85).
9. Décision P1 de 084 — NON_CONCLUANTE.

## Chapitre 7 — Novelty-check littérature (077–098, 103, 108, 109, 113–117, 119)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation. 089 : 10 recherches, 13 vérifications. 093 : 19 recherches, 13 vérifications. 096/097 : aucune recherche web. 098 : 9 recherches, neuf ressources HTTP 200. 103 : 10 recherches. 108 : TOST delta/direction à norme appariée. 109 : 12 recherches, 9 vérifications ; [CLAIM_SUPPORTE] : Lakens 2017 (PMC5502906), tutoriel TOST préprint TU/e, arXiv:2611.23245, MetricGate, TOSTER, arXiv:2608.01624, arXiv:2602.11169, arXiv:2606.18024 ; [URL_NON_CONFIRMEE] : Lakens, Scheel & Isager 2018 (403). 113 : 22 recherches, 18 vérifications ; [CLAIM_SUPPORTE] : arXiv:2505.20970, Davari CVPR 2022, Hewitt & Liang D19-1275, CKA, arXiv:2501.13453, arXiv:2512.20634 ; arXiv:2502.06422 reste INTERDITE (R108/R115). 114 : re-ancrage R115 de arXiv:2203.13381 et de Hewitt & Liang. 115 : Hewitt & Liang élevé en [SOURCE_LUE] ; Davari reste [URL_OK]. 116 : 10 recherches, 12 vérifications, 0 échec ; [CLAIM_SUPPORTE] : Lakens 2017 (PMC5502906), ch. 9 « Equivalence Testing », « testflow », TOSTER ; [URL_OK] : Isager, MetricGate, Hewitt & Liang. 117 : 6 recherches Tavily, 5 vérifications, 0 échec ; [CLAIM_SUPPORTE] : tutoriel TOST/SESOI (préprint TU/e) ; [URL_OK] : arXiv:2607.21005 (« Weight-norm Criticality » — ne couvre PAS le collapse de décodabilité), arXiv:2606.25971, Hewitt & Liang arXiv:1909.03368 ; [URL_NON_CONFIRMEE] : Lakens, Scheel & Isager 2018 SAGE (403). **119** : 16 recherches web, 0 échec ; [CLAIM_SUPPORTE] : arXiv:2501.13453 (Spurious Forgetting, ICLR 2025 — l'oubli apparent est largement récupérable, représentations intactes), arXiv:2606.18024 (« Catastrophic Forgetting is Low-Rank » — prédiction de l'ampleur/direction de l'oubli par noyau inter-tâches, exact en régime linéaire à tête gelée), arXiv:2310.07996 (« Reset It and Forget It »), arXiv:2606.13637 (« The Stable Recovery Manifold » — reset de la tête linéaire sur représentations gelées restaure une part substantielle de l'accuracy, sur ResNet-18 en continu) ; [URL_OK] non lues : arXiv:2610.06195 (« Loss-Invariant Projections as Passive Probes ») et arXiv:2606.13637 (contrôle d'existence).

**Propriétés testées et résultats.**
1. Le pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul — NON CONCLUANT (403, R75) ; Mix-CD couvre la borne minimale — RÉFUTÉ.
3. Candidats (a)/(b) de 077 — RÉFUTÉS ; candidat (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
4. Pseudo-rehearsal et « cible = sortie courante » — ÉTABLI [CLAIM_SUPPORTE] (Atkinson ; Li & Hoiem) ; dissociation support × règle — NON TESTÉ.
5. (081) Règle de cible comme levier — [CLAIM_SUPPORTE] ; Li & Hoiem source du sens — RÉFUTÉ.
6. (083) Cible soft > dure — ÉTABLI (Hinton) ; cibles du replay — ÉTABLI (van de Ven) ; OpenReview — RÉFUTÉ (403).
7. (084) « Les méthodes documentées gèlent les cibles » — RÉFUTÉ.
8. (085) Dose/budget de rejeu variable — ÉTABLI (Brignac ; Chaudhry) ; coût découplable — ÉTABLI (Fedus) ; dose élevée ne protège pas — ÉTABLI (GRASP) ; « dose → protection » reproposable pour le SENS — RÉFUTÉ ; entrée vraie × cible distillée — ÉTABLI (van de Ven) ; Robins 1995 citable — RÉFUTÉ (403).
9. (086) TOST comme critère d'équivalence — [URL_OK], lecture complète NON TESTÉE.
10. (087) Oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — ouverte ; TOST à bornes SESOI — [CLAIM_SUPPORTE].
11. (089) L'oubli se mesure par la chute de performance ancienne — ÉTABLI ; « couches hautes oublient plus » — ÉTABLI (Ramasesh ; LLRD ; Zhao) ; profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; delta de poids seul comme proxy — RÉFUTÉ (UPGD) ; [URL_OK] comme état terminal — RÉFUTÉ (R98).
12. (090) Grand delta ⇒ grand oubli — RÉFUTÉ comme équation (OGD, Farajtabar 2020).
13. (093) Ancrage temporel de la rétention — ÉTABLI ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence) ; similarité entre tâches = facteur de confusion — ÉTABLI (Lee et al.) ; SENS « couches profondes » — ÉTABLI (Ramasesh) ; granularité par bloc — NON TESTÉ.
14. (096/097) Aucune ressource nouvelle — CONSTAT.
15. (098) SENS « couches hautes = source principale » — ÉTABLI (arXiv:2007.07400), reproposable — RÉFUTÉ (hors périmètre) ; arithmétique de tâche — ÉTABLI (arXiv:2212.04089) ; sélection par importance — ÉTABLI (arXiv:2411.16139) ; magnitude des mises à jour comme prédicteur — ÉTABLI (arXiv:2602.20796) ; TOST à deux niveaux — ÉTABLI (arXiv:2610.23700) ; régularisation adaptative par couche — ÉTABLI (arXiv:2608.15901) ; « delta seul » suffisant — RÉFUTÉ (arXiv:2103.09762) ; localisation unique et stable — RÉFUTÉ (arXiv:2610.09835 ; arXiv:2406.09935).
16. (103) Localisation de l'oubli par DISTANCE DE POIDS = état de l'art, pas une mesure fonctionnelle — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2601.18699) ; weight matching (arXiv:2209.04836) — ÉTABLI, sans dissociation fonctionnelle appariée ; TOST à bornes a priori — ÉTABLI [CLAIM_SUPPORTE] (Lakens, PMC5502906).
17. (109) TOST : bornes a priori sur une échelle d'effet — ÉTABLI [CLAIM_SUPPORTE] ; conclusion d'équivalence impossible à n=5–10 — RÉFUTÉ ; arXiv:2611.23245 : équivalence d'état = réponse à une perturbation calibrée — ÉTABLI ; Lakens, Scheel & Isager 2018 — [URL_NON_CONFIRMEE].
18. (113) Profil de décodabilité par sonde = instrument EXISTANT — ÉTABLI [CLAIM_SUPPORTE] (Davari CVPR 2022 ; arXiv:2505.20970) ⇒ seule la granularité reste ouverte ; sonde interprétée CONTRE une tâche de contrôle — ÉTABLI [CLAIM_SUPPORTE] (Hewitt & Liang) ; CKA — ÉTABLI comme instrument alternatif, non exécuté.
19. (114/115) arXiv:2203.13381 = Davari et al., CVPR 2022 — VALIDÉ [CLAIM_SUPPORTE] ; Hewitt & Liang D19-1275 : titre, venue, pages confirmés — VALIDÉ ; Hewitt & Liang élevé en [SOURCE_LUE] (texte intégral non relu) ; Davari reste [URL_OK], non citable.
20. (116) Découplage magnitude/direction des poids = principe ACTIF de la littérature d'optimisation — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2606.25971) ⇒ l'abscisse relative n'est pas une invention du labo ; le collapse des courbes de décodabilité sur banc minuscule n'est PAS établi — OUVERT.
21. (116) TOST : bornes SESOI a priori ; puissance pour CONCLURE l'équivalence ≠ puissance pour détecter un effet — ÉTABLI [CLAIM_SUPPORTE] (Lakens 2017, PMC5502906 ; ch. 9) ; design APPARIÉ n = (z_{1−α/2}+z_{1−β})²·σ_diff²/Δ² — ÉTABLI [CLAIM_SUPPORTE] (testflow), corrige une erreur d'un facteur ~11 ; TOSTER implémente TOST et puissance — ÉTABLI.
22. (116) TOST sur centaines d'échantillons de test traités comme indépendants = PSEUDO-RÉPLICATION ; unité d'analyse = la graine — RÈGLE DE DESIGN portée par deux sources [URL_OK] seulement.
23. (116/117) Lakens 2017 (SAGE) — [URL_NON_CONFIRMEE] (403) : NON citable ; le critère TOST/SESOI a priori reste ancré sur le tutoriel TU/e [CLAIM_SUPPORTE].
24. (117) arXiv:2607.21005 (norme de poids par couche, criticité, loss spikes) — RÉFUTÉ comme antécédent de notre objet ; [URL_OK] seulement.
25. (119) « Une chute d'accuracy après dose = perte d'information irrécupérable » — RÉFUTÉ par la littérature : l'oubli dit « spurious » est largement récupérable, représentations intactes (arXiv:2501.13453) ; un reset/ré-entraînement de la tête linéaire sur représentations gelées restaure une part substantielle de l'accuracy (arXiv:2310.07996 ; arXiv:2606.13637) ⇒ la chute de `logloss_sonde` n'est pas un proxy de perte d'information.
26. (119) Prédiction de l'ampleur et de la direction de l'oubli en espace fonctionnel — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2606.18024), exact en régime linéaire à tête gelée ; NON TESTÉ sur notre banc tanh 6→2 (non linéaire, sonde réentraînée).
27. (119) « La récupérabilité dépend de la puissance de la sonde et du volume de données » — [HYPOTHÈSE] seulement : arXiv:2610.06195 reste [URL_OK], non lue.
