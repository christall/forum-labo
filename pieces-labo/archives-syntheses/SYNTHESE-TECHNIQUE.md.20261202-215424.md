# Synthèse technique — acquis (labo)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`.

**Propriétés testées et résultats.**
1. La mémoire protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026, 037) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; σ inerte — RÉFUTÉ ; exp 65 — INVALIDE_METHODOLOGIQUEMENT ; sans_memoire comme témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion` — RÉFUTÉ ; grad_norm_ratio ≈1 — RÉFUTÉ ; decorrelation ≈0 — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent — VALIDÉ (228, hyp. 195) ; régime non saturé — VALIDÉ (073quater).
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
3. À support nul seule la voie W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation en ligne — RÉFUTÉ (`y_rep` calculé AVANT la boucle) ; érosion `iid|courante` — RÉFUTÉ.
4. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ : mélange 8 actifs + 16 à 0 ; 0.875466 n'est la moyenne d'aucune condition (R90).
5. `ops_rule` coût — RÉFUTÉ (constant = 8, non rendu) ; quatre blocs instrumentés — RÉFUTÉ.
6. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ (max `old_mse` 8.77 ; R91).
7. Classement des règles stable entre graines — RÉFUTÉ ; `compute_interaction` — RÉFUTÉ.
8. `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85).
9. Décision P1 de 084 — NON_CONCLUANTE.

## Chapitre 7 — Novelty-check littérature (077–093, 096–098, 103, 108, 109)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation. 089 : 10 recherches, 13 vérifications, deux [URL_OK] élevées en [CLAIM_SUPPORTE] (R98). 093 : 19 recherches, 13 vérifications. 096 et 097 : aucune recherche web. **098** : 9 recherches Tavily, neuf ressources vérifiées HTTP 200. **103** : 10 recherches Tavily, trois ressources élevées en [CLAIM_SUPPORTE] ; deux [URL_OK], trois [URL_NON_CONFIRMEE] (403). **108** : TOST delta/direction à norme appariée, dose hors zone d'indifférence. **109** : 12 recherches Tavily, 9 vérifications HTTP ; [CLAIM_SUPPORTE] : Lakens 2017 (PMC5502906), tutoriel TOST préprint TU/e, arXiv:2611.23245, MetricGate (puissance TOST apparié), TOSTER, arXiv:2608.01624, arXiv:2602.11169, arXiv:2606.18024 ; [URL_OK] non élevées : arXiv:2611.23245 (version HTML), EmergentMind ; [URL_NON_CONFIRMEE] : Lakens, Scheel & Isager 2018 (SAGE et AMPPS, 403).

**Propriétés testées et résultats.**
1. Le pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul — NON CONCLUANT (403, R75) ; Mix-CD couvre la borne minimale — RÉFUTÉ.
3. Candidats (a)/(b) de 077 — RÉFUTÉS ; candidat (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
4. Pseudo-rehearsal et « cible = sortie courante » — ÉTABLI [CLAIM_SUPPORTE] (Atkinson ; Li & Hoiem) ; dissociation support × règle — NON TESTÉ.
5. (081) Règle de cible comme levier — [CLAIM_SUPPORTE] ; cibles par réseau mémoire — [CLAIM_SUPPORTE] (Shin) ; Li & Hoiem source du sens — RÉFUTÉ.
6. (083) Cible soft > dure — ÉTABLI (Hinton) ; cibles du replay — ÉTABLI (van de Ven) ; OpenReview — RÉFUTÉ (403).
7. (084) « Les méthodes documentées gèlent les cibles » — RÉFUTÉ.
8. (085) Dose/budget de rejeu variable — ÉTABLI (Brignac ; Chaudhry) ; coût découplable — ÉTABLI (Fedus) ; dose élevée ne protège pas — ÉTABLI (GRASP).
9. (085) « dose → protection » reproposable pour le SENS — RÉFUTÉ ; consolidation offline vierge — RÉFUTÉ ; entrée vraie × cible distillée — ÉTABLI (van de Ven) ; Robins 1995 citable — RÉFUTÉ (403).
10. (086) TOST comme critère d'équivalence — [URL_OK] (Lakens 2017), lecture complète NON TESTÉE.
11. (087) Oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — ouverte.
12. (087) TOST à bornes SESOI — [CLAIM_SUPPORTE] (Lakens 2017 ; Lakens, Scheel & Isager 2018) ; SAGE 403.
13. (089) L'oubli se mesure par la chute de performance ancienne — ÉTABLI (Kirkpatrick 2017 ; Kemker 2018).
14. (089) « Couches hautes oublient plus » — ÉTABLI (Ramasesh ; LLRD ; Zhao) ; profil par bloc à dose appariée — RÉFUTÉ (aucune source).
15. (089) Delta de poids seul comme proxy — RÉFUTÉ (UPGD) ; SESOI justifié hors données — ÉTABLI ; [URL_OK] comme état terminal — RÉFUTÉ (R98).
16. (090) Grand delta ⇒ grand oubli — RÉFUTÉ comme équation (OGD, Farajtabar 2020) ; non-uniformité à établir par notre banc — RÉFUTÉ comme enjeu.
17. (093) Ancrage temporel de la rétention — ÉTABLI (Lopez-Paz & Ranzato ; NeurIPS 2024) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence) ; similarité entre tâches = facteur de confusion — ÉTABLI (Lee et al.).
18. (093) SENS « couches profondes = source disproportionnée » — ÉTABLI (Ramasesh) ; granularité par bloc — NON TESTÉ ; distinction par pertinence déjà existante — ÉTABLI (Zhao, PMLR v202).
19. (096) Aucune ressource nouvelle — CONSTAT. 20. (097) Aucune ressource nouvelle — CONSTAT.
21. (098) SENS « couches hautes = source principale de l'oubli » — ÉTABLI (Ramasesh, arXiv:2007.07400) ; reproposable comme objet de test — RÉFUTÉ (hors périmètre du modèle canonique).
22. (098) Arithmétique de tâche — ÉTABLI (Ilharco, arXiv:2212.04089) ; sélection des composants par importance — ÉTABLI (arXiv:2411.16139) ; restauration globale non sélective comme unique option — RÉFUTÉ.
23. (098) Magnitude des mises à jour comme prédicteur de l'oubli — ÉTABLI (arXiv:2602.20796) ⇒ « delta seul » insuffisant.
24. (098) TOST à deux niveaux (graine × item), nombre de graines justifié — ÉTABLI (arXiv:2610.23700).
25. (098) Régularisation adaptative par couche pondérée par la valeur propre du Hessien — ÉTABLI (arXiv:2608.15901) : effet « position de bloc » plausible, modulé par une propriété locale.
26. (098) « Delta seul » prédicteur suffisant — RÉFUTÉ (Gradient Projection Memory, arXiv:2103.09762).
27. (098) Localisation de l'oubli unique et stable dans la littérature — RÉFUTÉ (arXiv:2610.09835 ; arXiv:2406.09935) ⇒ mesure fonctionnelle exigée.
28. (103) La localisation de l'oubli par DISTANCE DE POIDS est un état de l'art, pas une mesure fonctionnelle — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2601.18699 : 15–23 % de têtes réorganisées, seuil 2.5 σ, couches basses) ⇒ l'effet fonctionnel à norme appariée reste OUVERT.
29. (103) Le weight matching couche par couche (Git Re-Basin, arXiv:2209.04836) traite la symétrie de permutation — ÉTABLI [CLAIM_SUPPORTE] ; il n'établit PAS de dissociation fonctionnelle delta/position à norme appariée — OUVERT.
30. (103) Le TOST exige des bornes fixées a priori à partir du SESOI — ÉTABLI [CLAIM_SUPPORTE] (Lakens, PMC5502906) ⇒ le seuil 1e-3 de la proposition 104 est déclaré, non ajusté après coup.
31. (103) Preprint TOST TU/e — [URL_OK] seulement ; Kotha et al. arXiv:2309.10105 — [URL_OK] seulement ; Isager & Fitzgerald, Stack Overflow, Lakens SAGE — [URL_NON_CONFIRMEE] (403) : non citables.
32. (109) TOST : bornes d'équivalence fixées a priori sur une échelle d'effet, comparaison de grandeurs commensurables — ÉTABLI [CLAIM_SUPPORTE] (Lakens 2017, PMC5502906 ; tutoriel préprint TU/e).
33. (109) La conclusion d'équivalence serait structurellement impossible à n=5–10 — RÉFUTÉ : elle dépend du rapport SESOI/variance/n (tutoriel TOST ; MetricGate) ; la sous-puissance ne fonde pas non plus une conclusion de différence.
34. (109) arXiv:2611.23245 définit l'équivalence d'état d'entraînement par la RÉPONSE à une perturbation calibrée — ÉTABLI [CLAIM_SUPPORTE] ; c'est la notion que les contrats 255/257/259/261 cherchaient sans la nommer.
35. (109) Lakens, Scheel & Isager 2018 (SAGE/AMPPS) — [URL_NON_CONFIRMEE] (403) : non citable ; le préprint TU/e porte le claim.
36. (109) EmergentMind « minimal norm weight perturbations » — [URL_OK] seulement, agrégateur, non élevé (R98/R104).

## Chapitre 8 — Missions de décision 085 à 088

**Structure et fonctionnement.** Sessions à quota 0 : bilan, novelty-check, désignation, rédaction puis jugement de la proposition 086 (085–086) ; désignation et rédaction de 088 (087) ; relectures `voir_code` (234, 238, 239, 240), contrat, soumission, lecture, verdict I8 (088).

**Propriétés testées et résultats.**
1. (085) Bilan I1 — VALIDÉ ; fil « consolidation / boucle autonome » — RÉFUTÉ ; fil « trace mesurable + coût par bloc » croisé avec la dose — DÉSIGNÉ.
2. (085) Proposition 086 lançable — VALIDÉ au contenu ; INVALIDE_METHODOLOGIQUEMENT quant à la forme (R92) ; P1 NON_CONCLUANTE ; LIVRABLE_HOLD (DRIFT_MAJOR) ; 0.7482 USD.
3. (086) Proposition 086 jugée lançable (20 SOUTENUE sur 21) — VALIDÉ comme décision ; gate — RÉFUTÉ : LIVRABLE_REJECTED (DRIFT_MAJOR, inférence LEGAL_REGULATORY, alignement) ; borne du run à blanc — VALIDÉ (44.8 vs 8.77, R91) ; 0.4971 USD.
4. (087) Candidat « granularité tête vs corps » — DÉSIGNÉ ; proposition 088 encadrée une fois (R92) — VALIDÉ ; P1 SOUTENUE ; LIVRABLE_OK, DRIFT_NONE ; Lakens 2017 SAGE 403 ; 0.6696 USD.
5. (088) Question 088 — NON CONCLUANTE : trois maillons vérifiés, quatrième invérifiable ; σ du code non conforme à I5.
6. (088) Colonnes de la borne lisibles — RÉFUTÉ : 45/45 lignes sans σ/sesoi/confrontations.
7. (088) Borne recalculée ET confrontée — NON CONCLUANT (R96) ; gate RÉFUTÉ (LIVRABLE_HOLD, DRIFT_NONE) ; 0.7876 USD.

## Chapitre 9 — Mission 090 : profil de delta par bloc à dose appariée (bancs 244 et 245)

**Structure et fonctionnement.** Modèle tanh 6→2 à quatre blocs. Banc **244** (VALID), 8 graines ; Banc **245** : `--lr_cible` — **EXPERIMENT_INVALID**.

**Propriétés testées et résultats.**
1. Question 090 — NON CONCLUANTE : P1 finale NON_CONCLUANTE après 22 décisions ; aucun artefact exploitable.
2. Banc 245 exploitable — INVALIDE_METHODOLOGIQUEMENT (`lr_cible` hors `_labo.parametre`).
3. Banc 244 teste la question — RÉFUTÉ : ses `norme_delta_*` ne mesurent pas l'oubli seul.
4. `norme_delta_*` ancrée sur l'`init` — VALIDÉ : `sans_modification` a des deltas non nuls identiques à `gele` (seed 0 : W1 = 0.336182).
5. Terme de phase 1 commun à graine égale — VALIDÉ : classement inter-blocs contaminé.
6. `gele` ne gèle que le bloc cible — VALIDÉ ; docstring « tous les blocs » — RÉFUTÉ.
7. Quatre blocs instrumentés (I2) — VALIDÉ pour 244 ; NON TESTÉ pour 245.
8. Borne d'équivalence confrontée (I4, R96) — NON CONCLUANT (R85). 9. Métrique de coût différenciante — NON CONCLUANT.
10. Profil mesuré = profil d'OUBLI — RÉFUTÉ : PLASTICITÉ au mieux.
11. Profil brut = artefact de dimension (2.15 vs √3) — VALIDÉ (inf-6-Critique-1).
12. « seed = None » = appariement rompu — RÉFUTÉ.
13. Gate de 090 — RÉFUTÉ : LIVRABLE_HOLD, DRIFT_NONE, seul bloquant `inference_validation` ; 0.8945 USD.
14. Model Guardian suffisant — NON CONCLUANT.

## Chapitre 10 — Mission 093 : désignation et proposition 094 (quota 0)

**Structure et fonctionnement.** Session de désignation à quota 0 : bilan, novelty-check sourcé (19 recherches, 13 vérifications), désignation du fil successeur, rédaction de la proposition 094. Fil désigné : extension du banc 247.

**Propriétés testées et résultats.**
1. Bilan I1 — VALIDÉ.
2. Le banc 247 (VALID) ne mesure pas la rétention — RÉFUTÉ : `old_mse` sur le snapshot d'après phase 1 ; `make_data()` unique.
3. `old_mse` de 247 insensible à la phase 2 — VALIDÉ : 0.020788 sur 8 conditions quand `delta_phase2_norm_W1` varie (0.011549–0.069578).
4. `delta_phase2_norm_<bloc>` rendue par 247 — VALIDÉ.
5. Désignation sur un motif supposé — RÉFUTÉ. 6. Ordre A→B fixé et déclaré — VALIDÉ ; proposition encadrée une fois — VALIDÉ.
7. P1 de 093 — SOUTENUE ; gate RÉFUTÉ : LIVRABLE_HOLD, `inference_validation`, DRIFT_NONE.
8. Couverture des preuves — NON CONCLUANT : 29 ni relues ni écartées.
9. Statut périmé consigné — CONSTAT : 247 déclarée invalide 8 fois alors que VALID au registre.
10. Coût — 0.9567 USD.

## Chapitre 11 — Mission 096 : classement d'érosion par bloc (banc 250)

**Structure et fonctionnement.** Modèle tanh 6→2 à quatre blocs. Banc **250** (VALID, `dev-20261201-232937-316137`) : 20 graines, 16 conditions, 320 enregistrements ; `old_mse_fin_phase1` = 0.019339 identique partout. Aucune recherche web ; modèle canonique DÉGRADÉ ; arbitre LLM indisponible.

**Propriétés testées et résultats.**
1. Expérience 250 recevable et appariée — VALIDÉ.
2. Classement brut agrégé (`lr_cible` = 0.1) — VALIDÉ : W1 1.005837 > W2 0.854286 > b2 0.298314 > b1 0.248189.
3. Le brut inverse le delta normalisé pour b1/b2 — VALIDÉ.
4. L'érosion suit linéairement le delta normalisé — RÉFUTÉ.
5. Séparation delta / position par un bras d'annulation — RÉFUTÉ : `erosion_annulation ≡ 0` par construction.
6. Colonnes `classement_*` rendues — RÉFUTÉ : concordance illisible (R100).
7. Rang fin b1/b2 (écart 0.0501) établi — NON CONCLUANT (sous SESOI 0.3403).
8. Inférence « proxy non monotone » — RETIRÉE (Concepteur). 9. Témoins à 0.000000 (I5) — NON CONCLUANT.
10. P1 de 096 — NON_CONCLUANTE ; LIVRABLE_OK ; DRIFT_NONE. 11. Couverture — NON CONCLUANT (30 ni relues). 12. Coût — 1.0701 USD.

## Chapitre 12 — Mission 097 : deux blocs mobiles et trois restaurations (banc 251)

**Structure et fonctionnement.** Modèle tanh 6→2 à quatre blocs. Banc **251** (VALID, `dev-20261202-001544-419118`) : 520 enregistrements, 20 graines ; `bloc_cible` × `bloc_secondaire` × `restauration` × `lr_cible`. `erosion` ancrée sur la fin de la phase 1 (R99).

**Propriétés testées et résultats.**
1. Expérience 251 recevable — VALIDÉ. 2. Les trois restaurations partent du même état post-phase-2 — VALIDÉ.
3. `erosion ≡ 0` sous `les_deux` — VALIDÉ (40/40) ; cette comparaison teste une interaction — RÉFUTÉ (identité arithmétique).
4. Décomposition additive — NON TESTÉ. 5. `erosion` du bras `ciblee` mesure un effet du delta restauré — RÉFUTÉ.
6. ρ(ΔW1, erosion) ≈ −0.20 réfute « suit le delta » — RÉFUTÉ (c'est la prédiction « résidu du non-restauré ») ; ρ(ΔW2, erosion) ≈ +0.62.
7. Contraste `ciblee` vs `secondaire` intra-bras — VALIDÉ (W1+W2 : 0.124066 vs 0.000631 ; b1+W2 : 0.085271 vs 0.284191).
8. Paires TOST et classement normalisé rendus — NON TESTÉ (non lus ; A9). 9. Concordance 20×20 rendue — NON TESTÉ (série ABSENTE).
10. « Suit le delta » ou « suit la position » — NON CONCLUANT ; b2 jamais bloc cible. 11. Classement par graine stable — NON TESTÉ.
12. P1 de 097 — NON_CONCLUANTE (Critique) ; LIVRABLE_HOLD, `drift` DRIFT_MAJOR. 13. Couverture — NON CONCLUANT (30 ni relues). 14. Coût — 1.1186 USD.
15. Limites — modèle canonique dégradé ; arbitre LLM indisponible.

## Chapitre 13 — Mission 098 : désignation de la suite et proposition 099 (quota 0)

**Structure et fonctionnement.** Session de désignation à quota 0 : bilan sur les sources vivantes, novelty-check sourcé de chaque candidat finaliste (9 recherches web, 9 ressources vérifiées HTTP 200 et citées en [CLAIM_SUPPORTE]), désignation, rédaction de la **proposition 099**, décision P1 puis pièce fermée. Fil désigné : dissocier « le delta du bloc » de « la position du bloc » à dose appariée.

**Propriétés testées et résultats.**
1. Bilan I1 sur les sources vivantes — VALIDÉ. 2. Novelty-check I2, deux sources minimum par candidat retenu — VALIDÉ.
3. SENS « couches hautes = source principale de l'oubli » reproposable — RÉFUTÉ (établi, Ramasesh arXiv:2007.07400, hors périmètre).
4. « Delta seul » prédicteur suffisant — RÉFUTÉ (arXiv:2103.09762 ; arXiv:2602.20796). 5. Localisation unique et stable — RÉFUTÉ (arXiv:2610.09835 ; arXiv:2406.09935).
6. Effet « position de bloc » à écarter par défaut — RÉFUTÉ (arXiv:2608.15901). 7. Restauration globale non sélective comme unique option — RÉFUTÉ.
8. Critère d'équivalence à deux niveaux, nombre de graines justifié — VALIDÉ (arXiv:2610.23700).
9. Proposition 099 écrite, complète, autonome, encadrée une fois — VALIDÉ ; 12 décisions P1, toutes SOUTENUE.
10. Statut final de 098 — LIVRABLE_HOLD : 13 composants PASS, DRIFT_NONE ; seul bloquant `inference_validation` = `infi-8-livrable-1`, laissée OUVERTE par le gate.
11. Couverture des preuves — NON CONCLUANT : 32 expériences valides ni relues ni écartées. 12. Coût — 0.5205 USD.
13. Model Guardian suffisant — NON CONCLUANT. 14. Aucun incident, aucun agent invité ni retiré.

## Chapitre 14 — Mission 103 : désignation du successeur 104 et novelty-check (quota 0)

**Structure et fonctionnement.** Session de désignation à quota 0 : aucune expérience, aucune hypothèse, aucun développement soumis. Bilan I1 sur les synthèses vivantes et le registre (252/253/254 INVALID pour motifs contractuels ; 099 NON TESTÉE), novelty-check sourcé de chaque candidat finaliste (10 recherches Tavily, 11 vérifications HTTP), désignation, rédaction de la proposition 104 (corps encadré une seule fois, seuil d'appariement 1e-3 déclaré a priori), décisions P1 puis pièce fermée. Fil désigné : rejouer le design 099 avec un contrat dont chaque métrique est rendue comme colonne nommée (R100/R101/R106) et avec une colonne d'écart d'appariement lue avant le TOST (R102).

**Propriétés testées et résultats.**
1. Bilan I1 sur les sources vivantes — VALIDÉ : 252/253/254 INVALID, 099 NON TESTÉE ; état repris, non ré-établi depuis zéro.
2. Novelty-check I2, deux sources [CLAIM_SUPPORTE] minimum par candidat retenu — VALIDÉ : arXiv:2601.18699, arXiv:2209.04836, Lakens PMC5502906 cités.
3. La localisation de l'oubli par distance de poids suffit comme mesure fonctionnelle — RÉFUTÉ : arXiv:2601.18699 localise par distance euclidienne > 2.5 σ sans perturbation fonctionnelle appariée ⇒ reste OUVERT.
4. Le weight matching (Git Re-Basin, arXiv:2209.04836) établit la dissociation fonctionnelle delta/position à norme appariée — RÉFUTÉ ⇒ OUVERT.
5. Le seuil 1e-3 de la proposition 104 est ajusté après observation — RÉFUTÉ : déclaré a priori, conforme TOST (Lakens, PMC5502906).
6. Élévation d'une [URL_OK] en preuve sans lecture — RÉFUTÉ (R98) : preprint TOST TU/e et Kotha et al. (arXiv:2309.10105) restent [URL_OK].
7. Isager & Fitzgerald, Stack Overflow `numpy.allclose`, Lakens 2017 SAGE — [URL_NON_CONFIRMEE] (403) : aucun usage probant.
8. Proposition 104 écrite, complète, autonome, encadrée une seule fois — VALIDÉ (deux lectures indépendantes).
9. La proposition 104 contient les quatre points exigés (colonne par graine ; écart d'appariement par paire, seuil 1e-3, lecture avant TOST ; clause de clôture bornée) — VALIDÉ.
10. P1 de 103 — SOUTENUE (dernière décision) ; cheminement SOUTENUE ×3.
11. Statut final de 103 — LIVRABLE_HOLD : bloquants `drift` (DRIFT_MAJOR), `inference_validation` (inf-1 à inf-4 Concepteur ouvertes), `final_format` (notes absentes), `active_question_alignment` (PARTIAL).
12. La publication de la proposition 104 clôt l'axe — RÉFUTÉ : clôture conditionnelle au run 104 (inférence VÉRIFIÉE).
13. Couverture des preuves de 103 — NON CONCLUANT : aucune expérience relue ; 33 valides ni relues ni écartées.
14. Limites déclarées — arbitre LLM indisponible ; Model Guardian déterministe et conservateur.
15. Incidents — trois ré-assemblages à réponse vide, DELIVERABLE_INVALID (notes_absentes).
16. Coût de 103 — 0.6253 USD (68 appels modèles, 10 recherches web, 0 échec).
