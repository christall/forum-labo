# Synthèse technique — acquis (labo)

> Document tenu par le superviseur. Ch. 1–7 : acquis consolidés (conservés). Ch. 8–10 : missions 114, 115, 116.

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

## Chapitre 7 — Novelty-check littérature (077–093, 096–098, 103, 108, 109, 113, 114, 115, 116)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation. 089 : 10 recherches, 13 vérifications, deux [URL_OK] élevées en [CLAIM_SUPPORTE] (R98). 093 : 19 recherches, 13 vérifications. 096 et 097 : aucune recherche web. **098** : 9 recherches, neuf ressources vérifiées HTTP 200. **103** : 10 recherches, trois [CLAIM_SUPPORTE], deux [URL_OK], trois [URL_NON_CONFIRMEE] (403). **108** : TOST delta/direction à norme appariée, dose hors zone d'indifférence. **109** : 12 recherches, 9 vérifications ; [CLAIM_SUPPORTE] : Lakens 2017 (PMC5502906), tutoriel TOST préprint TU/e, arXiv:2611.23245, MetricGate (puissance TOST apparié), TOSTER, arXiv:2608.01624, arXiv:2602.11169, arXiv:2606.18024 ; [URL_NON_CONFIRMEE] : Lakens, Scheel & Isager 2018 (403). **113** : 22 recherches, 18 vérifications ; [CLAIM_SUPPORTE] : arXiv:2505.20970, Davari et al. CVPR 2022, Hewitt & Liang D19-1275, CKA (Kornblith et al. 2019), arXiv:2501.13453, arXiv:2512.20634 ; [URL_OK] : arXiv:2506.04377 ; arXiv:2502.06422 reste INTERDITE (R108/R115). **114** : 4 recherches, 2 vérifications ; re-ancrage R115 de arXiv:2203.13381 (Davari et al.) et de Hewitt & Liang D19-1275. **115** : 4 recherches, 2 vérifications ; Hewitt & Liang élevé en [SOURCE_LUE] (métadonnées ACL, texte intégral non relu) ; Davari reste [URL_OK]. **116** : 10 recherches Tavily, 12 vérifications HTTP, 0 échec ; ré-ancrage R115 de arXiv:2606.25971 (titre exact et BibTeX confirmés) ; nouveaux [CLAIM_SUPPORTE] : Lakens 2017 texte intégral PMC5502906, chapitre 9 « Equivalence Testing » (*Improving Your Statistical Inferences*), « testflow — sample size API reference » (formule appariée), TOSTER (package R de Lakens) ; [URL_OK] : Isager (TOST en modèle mixte + PANGEA), MetricGate « Pseudoreplication », Hewitt & Liang D19-1275 (HTTP 200 re-vérifié, statut inchangé) ; [URL_NON_CONFIRMEE] : Lakens 2017 SAGE (403) — non citable.

**Propriétés testées et résultats.**
1. Le pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul — NON CONCLUANT (403, R75) ; Mix-CD couvre la borne minimale — RÉFUTÉ.
3. Candidats (a)/(b) de 077 — RÉFUTÉS ; candidat (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
4. Pseudo-rehearsal et « cible = sortie courante » — ÉTABLI [CLAIM_SUPPORTE] (Atkinson ; Li & Hoiem) ; dissociation support × règle — NON TESTÉ.
5. (081) Règle de cible comme levier — [CLAIM_SUPPORTE] ; cibles par réseau mémoire — [CLAIM_SUPPORTE] (Shin) ; Li & Hoiem source du sens — RÉFUTÉ.
6. (083) Cible soft > dure — ÉTABLI (Hinton) ; cibles du replay — ÉTABLI (van de Ven) ; OpenReview — RÉFUTÉ (403).
7. (084) « Les méthodes documentées gèlent les cibles » — RÉFUTÉ.
8. (085) Dose/budget de rejeu variable — ÉTABLI (Brignac ; Chaudhry) ; coût découplable — ÉTABLI (Fedus) ; dose élevée ne protège pas — ÉTABLI (GRASP) ; « dose → protection » reproposable pour le SENS — RÉFUTÉ ; consolidation offline vierge — RÉFUTÉ ; entrée vraie × cible distillée — ÉTABLI (van de Ven) ; Robins 1995 citable — RÉFUTÉ (403).
9. (086) TOST comme critère d'équivalence — [URL_OK] (Lakens 2017), lecture complète NON TESTÉE.
10. (087) Oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — ouverte ; TOST à bornes SESOI — [CLAIM_SUPPORTE].
11. (089) L'oubli se mesure par la chute de performance ancienne — ÉTABLI (Kirkpatrick 2017 ; Kemker 2018) ; « couches hautes oublient plus » — ÉTABLI (Ramasesh ; LLRD ; Zhao) ; profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; delta de poids seul comme proxy — RÉFUTÉ (UPGD) ; [URL_OK] comme état terminal — RÉFUTÉ (R98).
12. (090) Grand delta ⇒ grand oubli — RÉFUTÉ comme équation (OGD, Farajtabar 2020) ; non-uniformité à établir par notre banc — RÉFUTÉ comme enjeu.
13. (093) Ancrage temporel de la rétention — ÉTABLI (Lopez-Paz & Ranzato ; NeurIPS 2024) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence) ; similarité entre tâches = facteur de confusion — ÉTABLI (Lee et al.) ; SENS « couches profondes = source disproportionnée » — ÉTABLI (Ramasesh) ; granularité par bloc — NON TESTÉ.
14. (096) Aucune ressource nouvelle — CONSTAT. (097) idem.
15. (098) SENS « couches hautes = source principale » — ÉTABLI (arXiv:2007.07400), reproposable comme objet de test — RÉFUTÉ (hors périmètre) ; arithmétique de tâche — ÉTABLI (arXiv:2212.04089) ; sélection par importance — ÉTABLI (arXiv:2411.16139) ; magnitude des mises à jour comme prédicteur — ÉTABLI (arXiv:2602.20796) ; TOST à deux niveaux — ÉTABLI (arXiv:2610.23700) ; régularisation adaptative par couche — ÉTABLI (arXiv:2608.15901) ; « delta seul » suffisant — RÉFUTÉ (arXiv:2103.09762) ; localisation unique et stable — RÉFUTÉ (arXiv:2610.09835 ; arXiv:2406.09935).
16. (103) Localisation de l'oubli par DISTANCE DE POIDS = état de l'art, pas une mesure fonctionnelle — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2601.18699) ⇒ effet fonctionnel à norme appariée OUVERT ; weight matching (Git Re-Basin, arXiv:2209.04836) — ÉTABLI, sans dissociation fonctionnelle appariée ; TOST à bornes a priori — ÉTABLI [CLAIM_SUPPORTE] (Lakens, PMC5502906).
17. (109) TOST : bornes a priori sur une échelle d'effet — ÉTABLI [CLAIM_SUPPORTE] ; conclusion d'équivalence impossible à n=5–10 — RÉFUTÉ (dépend de SESOI/variance/n) ; arXiv:2611.23245 : équivalence d'état = réponse à une perturbation calibrée — ÉTABLI ; Lakens, Scheel & Isager 2018 — [URL_NON_CONFIRMEE] (403) ; EmergentMind — [URL_OK] seulement.
18. (113) Profil de décodabilité par sonde = instrument EXISTANT — ÉTABLI [CLAIM_SUPPORTE] (Davari CVPR 2022 ; arXiv:2505.20970) ⇒ seule la granularité reste ouverte ; SENS par profondeur reproposable — RÉFUTÉ ; sonde interprétée CONTRE une tâche de contrôle — ÉTABLI [CLAIM_SUPPORTE] (Hewitt & Liang) ; « représentation peut changer sans perte » — ÉTABLI (cadrage) ; CKA — ÉTABLI comme instrument alternatif, non exécuté ; rejeu aléatoire peut AUGMENTER l'oubli — [URL_OK] seulement ; arXiv:2505.20970 mal attribué à Davari — RÉFUTÉ.
19. (114) arXiv:2203.13381 = Davari et al., CVPR 2022 — VALIDÉ [CLAIM_SUPPORTE] (re-ancrage R115) ; Hewitt & Liang D19-1275 : titre, venue, pages confirmés — VALIDÉ.
20. (115) Hewitt & Liang élevé en [SOURCE_LUE] — VALIDÉ (texte intégral non relu, mécanique du control task NON TESTÉ) ; Davari : identifiant arXiv non confirmé — reste [URL_OK], non citable.
21. (116) Découplage magnitude/direction des poids = principe ACTIF de la littérature d'optimisation (LARS/LAMB/AdaFactor) — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2606.25971, re-ancré R115) ⇒ l'abscisse `delta/‖poids_pre[bloc]‖` n'est pas une invention du labo ; le collapse des courbes de décodabilité entre blocs sur banc minuscule n'est PAS établi — OUVERT, ce qui justifie 117.
22. (116) TOST : bornes dérivées d'une plus petite taille d'effet d'intérêt, déclarées a priori ; puissance pour CONCLURE l'équivalence ≠ puissance pour détecter un effet — ÉTABLI [CLAIM_SUPPORTE] (Lakens 2017 texte intégral PMC5502906 ; ch. 9 *Improving Your Statistical Inferences*).
23. (116) Design APPARIÉ : n = (z_{1−α/2} + z_{1−β})²·σ_diff²/Δ² — les deux quantiles entrent au numérateur, le facteur 2 des groupes indépendants disparaît — ÉTABLI [CLAIM_SUPPORTE] (testflow) ; corrige l'estimation erronée d'un facteur ~11 commise en session 116.
24. (116) TOST sur centaines d'échantillons de test traités comme indépendants = PSEUDO-RÉPLICATION ; unité d'analyse = la graine — RÈGLE DE DESIGN portée par deux sources [URL_OK] seulement (MetricGate « Pseudoreplication » ; Isager, TOST en modèle mixte + PANGEA) : consignée comme exigence, pas comme claim supporté.
25. (116) TOSTER (package R de Lakens) implémente TOST et puissance — ÉTABLI [CLAIM_SUPPORTE] ⇒ calculer n par code validé plutôt qu'une formule réécrite à la main.
26. (116) Lakens 2017 (SAGE, DOI 10.1177/1948550617697177) — [URL_NON_CONFIRMEE] (403) : NON citable ; seul PMC5502906 porte le claim.

## Chapitre 8 — Banc sonde hors échantillon, 4 blocs × 3 doses (mission 114, exp 266)

**Structure et fonctionnement.** Banc tanh 6→2 sur données synthétiques : `X ~ N(0,1)` en R^6, classes `y = argmax(X@A.T)` ; split train/test fixé a priori par index (716 entraînement / 308 test). Phase 2 : perturbation d'un seul bloc porteur `bloc ∈ {W1, b1, W2, b2}` à norme fixée `eps ∈ {0.0, 0.05, 0.1}`, tous les autres blocs à zéro. Mesure : sonde softmax réentraînée sur les représentations post-perturbation (train), évaluée hors échantillon (test) — `sonde_acc_test` ; témoin plancher `tanh(X@R1.T)`, `R1 ~ N(0, 0.1²)` — `plancher_acc_test`, `gain_vs_plancher`. Graines 0–4. Exp 266 = EXPERIMENT_VALID (`dev-20261202-221025-328807`).

**Propriétés testées et résultats.**
1. La sonde hors échantillon bat le témoin plancher — VALIDÉ : `plancher_acc_test` 0.889–0.942 par graine, `gain_vs_plancher` strictement > 0 (min ≈ 0.003) ; le plancher est haut par construction, donc le gain mesure un résidu de non-linéarité.
2. La sonde dissocie la perte fonctionnelle du bloc porteur — RÉFUTÉ : à `eps` fixé, `sonde_acc_test` identique pour les quatre blocs (seed 0, eps=0.1 : W1 0.974026 / b1 0.970779 / W2 0.964286 / b2 0.964286) — écarts ≤ 0.0033, soit 1 exemple de test sur 308.
3. Le delta est réellement appliqué au bloc porteur (pas de code mort) — VALIDÉ : `delta_phase2_norm_W1` = 0.050000 quand W1 est porteur (seed 0, eps=0.05), 0.000000 sinon ; lecture du code exécuté `_candidat.py`.
4. Le croisement magnitude↔bloc (`permutation_blocs`) est le seul levier réel de 257 — RÉFUTÉ : `delta_phase2_norm_W1/fraction` = 1.134852 constant aux 4 doses (seed 0) ; l'hétérogénéité de normes entre blocs sous permutation n'établit pas un effet fonctionnel.
5. « Sans témoin de recalibration, chute d'accuracy ≠ perte d'information » — NON CONCLUANT (inférence laissée OUVERTE) ; seul bloquant du gate final.
6. Le design 266 départage la question posée (décodabilité vs magnitude du delta) — NON CONCLUANT : la sonde est insensible au bloc porteur à `eps` fixé.
7. Décision P1 de 114 — NON_CONCLUANTE (19 décisions : 4 NON_TESTEE, 15 NON_CONCLUANTE) ; LIVRABLE_HOLD, DRIFT_NONE, 13 composants PASS, seul bloquant `inference_validation`.

**Note de méthode (R118/R117).** Vérifier dans le code exécuté que la réalisation aléatoire est partagée entre les niveaux du facteur avant de parler de « dose » ; une variable à norme fixée par construction peut être mécaniquement active et produire un effet nul — c'est le cas de 266.

## Chapitre 9 — Banc tanh 6→2, norme de delta appariée et effet du bloc porteur (mission 115, exp 268)

**Structure et fonctionnement.** Même banc que le chapitre 8 (split fixé a priori, sonde HOS figée entraînée pré-dose, évaluée hors échantillon post-dose, témoin plancher Hewitt & Liang). Différence de design : générateur de delta instancié **une seule fois par graine**, `unit[bloc]` tiré dans la boucle graine **avant** les boucles bloc × dose, permutation du témoin tirée **hors** des boucles de dose, sonde jamais réentraînée (R118/R119 conformes, vérifié sur `_candidat.py` via `voir_code=true`). Facteurs : `bloc ∈ {W1, b1, W2, b2}` × `f ∈ {0.05, 0.25}` (norme RELATIVE `delta_norm_rel = f`), 5 graines. Métriques par ligne : `poids_pre_norm`, `delta_norm_abs`, `delta_norm_rel`, `cos_dir`, `hos_accuracy`, `hos_marge_moyenne`. Exp 268 = EXPERIMENT_VALID (`dev-20261202-230606-238759`, 40 lignes).

**Propriétés testées et résultats.**
1. À norme RELATIVE égale, la norme ABSOLUE du delta varie fortement entre blocs — VALIDÉ : à f = 0.05, `delta_norm_abs` W1 = 0.122/0.109/0.181/0.262/0.173 vs b1 = 0.038/0.043/0.036/0.030 — facteur ~7 sur une même graine (seed 3 : W1 0.262420 vs b1 0.036243).
2. La norme (relative) seule organise la perte de décodabilité ; le bloc n'apporte pas de part explicative propre au-delà de l'échelle du bloc — VALIDÉ : à f = 0.05 et graine appariée, `hos_accuracy` quasi identique entre blocs (seed 3 : W1 0.595000 ; b1/W2/b2 0.603750) malgré des normes absolues en facteur ~7.
3. La dispersion inter-graines de `hos_accuracy` est portée par l'échelle du bloc (‖poids_pre‖), pas par le bloc — VALIDÉ : ‖poids_pre‖ 2.18–5.25 (W1), 0.60–2.34 (b1) ; `hos_accuracy` 0.528–0.756 — la perte suit la graine.
4. Le test propre de la question active est le COLLAPSE des courbes en abscisse `delta/‖poids_pre[bloc]‖` — VALIDÉ comme critère (inférence VÉRIFIÉE par l'arbitre) : collapse ⇒ la norme relative suffit ; non-collapse ⇒ part structurelle propre.
5. W1 : perte de décodabilité nette en appariement relatif — VALIDÉ ; b1 : profil quasi plat — VALIDÉ ; W2 : exactement invariant par construction du point de lecture sur h — VALIDÉ (constat de construction, non un effet mesuré).
6. La question active (le bloc porteur porte-t-il une part explicative propre ?) — NON CONCLUANTE : le collapse n'est pas testé comme test formel ; question NON TRANCHÉE.
7. Décision P1 de 115 — NON_CONCLUANTE (dernière de 29 décisions) ; LIVRABLE_OK, DRIFT_NONE, 13 composants PASS, `couverture_preuves` N_A.
8. Distinction de témoin à préserver — CONSIGNÉE (arbitre) : témoin « labels permutés » (Hewitt & Liang) ≠ témoin « représentations permutées ».

**Note de méthode (R118/R119).** Le défaut de 266 est corrigé dans 268 : `unit[bloc]` tiré une fois par graine avant les boucles bloc/dose, permutation hors des boucles de dose. Vérifier cette propriété dans le CODE SOUMIS, pas sur la déclaration d'hypothèse.

## Chapitre 10 — Mission 116 : désignation du successeur, novelty-check, proposition 117 (aucune exécution)

**Structure et fonctionnement.** Mission de **désignation** : aucun banc soumis, aucune hypothèse nouvelle, quota de développement 0. Travail : bilan sur les sources vivantes (synthèses 115 relues, registre), novelty-check sourcé (10 recherches Tavily, 12 vérifications HTTP, 0 échec), rédaction de la **proposition 117**. Fil désigné : le **test formel du collapse** des courbes de décodabilité en abscisse relative `delta/‖poids_pre[bloc]‖`, successeur direct du verdict de 115. Statut final **LIVRABLE_HOLD** (DRIFT_MAJOR ; `final_format` notes_absentes ; `active_question_alignment` PARTIAL) ; P1 finale **SOUTENUE** (Critique ; 19 décisions : 1 NON_CONCLUANTE puis 18 SOUTENUE) ; coût 0,7940 USD.

**Propriétés testées et résultats.**
1. Le test formel du collapse est le successeur direct du dernier verdict — VALIDÉ (inférence VÉRIFIÉE) : aucune expérience du registre ne rend un test TOST inter-blocs en abscisse relative ; 268 et 270 sont des antécédents VALID du même objet, sans test formel.
2. « Sur les quatre blocs, seuls trois (W1, b1, b2) peuvent contribuer au collapse » — RÉFUTÉ : `hos_accuracy_post` de W2 est constant par construction du point de lecture sur `h` (alors que son `old_mse_recalcule` varie de 0.0025 à 0.127) ; et b2 n'apparaît ni dans la grille ni dans les enregistrements de 270 (défaut `--blocs W1,b1,W2`, 45 = 3×3×5). Ensemble réellement mesurable sur `h` : {W1, b1}.
3. Prémisses du tour 2 corrigées sans changer le fil désigné — VALIDÉ : blocs réellement mesurables restreints à {W1, b1}, borne chiffrée pré-enregistrée, grille densifiée ; le protocole de 117 est amendé, la désignation tient.
4. Le recours à la taille d'échantillon de 117 est ancré sur une formule sourcée en design apparié — VALIDÉ [CLAIM_SUPPORTE] (testflow) ; l'estimation antérieure était erronée d'un facteur ~11 (corrigée, consignée R119).
5. La consignation d'une correction de livrable déjà encadré passe par la mémoire des décisions, sans republication — RÈGLE APPLIQUÉE (R114/R119) : blocs testables = W1 seul ; objet requalifié « forme de la courbe W1 contre témoins ».
6. Décision P1 de 116 — SOUTENUE (Critique) : proposition 117 écrite, complète, autonome, novelty-check sourcé (≥ 2 sources) ; statut final LIVRABLE_HOLD pour des motifs de forme (notes absentes, alignement PARTIAL) et une dérive majeure, non de contenu.
7. La dérive de 116 — CONSTATÉE (DRIFT_MAJOR) : la session a prolongé le fil « collapse / blocs » au lieu de traiter frontalement la question active (désignation + novelty-check). Aucun verdict expérimental n'est produit par cette session.
