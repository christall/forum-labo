# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–6 : missions ≤ 113 (condensés). Ch. 7–15 : missions 114–126.

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`.

**Propriétés testées et résultats.**
1. Protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026, 037) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; exp 65 — INVALIDE_METHODOLOGIQUEMENT ; sans_memoire témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion` — RÉFUTÉ ; grad_norm_ratio ≈1 — RÉFUTÉ ; decorrelation ≈0 — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent — VALIDÉ (228) ; régime non saturé — VALIDÉ (073quater).
7. λ curseur monotone — RÉFUTÉ (72) ; `mem_access_ops` coût — RÉFUTÉ (12.0 constant).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métrique `old_mse_brut`.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; exp 233 — INVALIDE_METHODOLOGIQUEMENT ; exp 232 — NON CONCLUANT.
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
2. sans_memoire témoin — RÉFUTÉ (031) ; post-fusion = rétention — RÉFUTÉ (024bis) ; --graine_debut — VALIDÉ ; σ_mem croisable — VALIDÉ.

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex ; 40 propriétés dans CATALOGUE-STRUCTURES-NEURONALES.md.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ ; P03 norme >1 prédit l'instabilité — RÉFUTÉ ; P09 gel par importance — NON CONCLUANT ; N10 sonder avant de choisir — RÉFUTÉ.
2. S05 vérification coûteuse — VALIDÉ à l'acquisition, NON CONCLUANT au transfert ; S06 réviser sa confiance — RÉFUTÉ.
3. L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS ; RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement.

## Chapitre 6 — Banc 240 : plan factoriel support × règle de cible (mission 084)

**Structure et fonctionnement.** Banc tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, témoins `gele`, `no_replay`, `nul_recalculee` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et cible — RÉFUTÉ : deux cellules par support sont des doublons.
2. `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines) ; `nul_recalculee` indépendant — RÉFUTÉ.
3. À support nul seule W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation — RÉFUTÉ ; érosion `iid|courante` — RÉFUTÉ.
4. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ (R90) ; `ops_rule` coût — RÉFUTÉ (constant = 8, non rendu) ; quatre blocs instrumentés — RÉFUTÉ.
5. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ (max `old_mse` 8.77 ; R91) ; classement des règles stable entre graines — RÉFUTÉ.
6. `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85) ; P1 de 084 — NON_CONCLUANTE.

## Chapitre 7 — Novelty-check littérature (missions 077–126)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 089 (10 recherches), 093 (19), 098 (9), 109 (12), 113 (22), 116 (10), 117 (6), 119 (16), 123 (14 recherches, 18 vérifications), 126 (6 recherches, 0 échec). [CLAIM_SUPPORTE] de 123 : arXiv:2002.12543 (Chen, Cheung & Yiu) ; PMC3082144 (Xie et al.) ; PubMed 37720327 (Kapoor & Narayanan). 126 ajoute deux [CLAIM_SUPPORTE] : GX `expect_column_to_exist` (greatexpectations.io) et pandera `lazy_validation` (pandera.readthedocs.io). [URL_OK] non lues (NON CITABLES) : ACM CSUR 51(1) art. 4 (DOI 403), Kanewala & Bieman, Segura et al., Tong Wu (ECU 2011), Murphy et al. (Columbia), revue apprentissage continu AI Review.

**Propriétés testées et résultats.**
1. Pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul — NON CONCLUANT (403, R75) ; Mix-CD couvre la borne minimale — RÉFUTÉ.
3. Candidats (a)/(b) de 077 — RÉFUTÉS ; candidat (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
4. Pseudo-rehearsal et « cible = sortie courante » — ÉTABLI [CLAIM_SUPPORTE] (Atkinson ; Li & Hoiem) ; dissociation support × règle — NON TESTÉ.
5. (081/083/084/085) Règle de cible comme levier — [CLAIM_SUPPORTE] ; Li & Hoiem source du sens — RÉFUTÉ ; cible soft > dure — ÉTABLI (Hinton) ; « les méthodes documentées gèlent les cibles » — RÉFUTÉ ; dose/budget de rejeu — ÉTABLI (Brignac ; Chaudhry) ; coût découplable — ÉTABLI (Fedus) ; « dose → protection » reproposable pour le SENS — RÉFUTÉ.
6. (086/087) TOST à bornes SESOI — [CLAIM_SUPPORTE] ; oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — OUVERTE.
7. (089/090/093) Oubli = chute de performance ancienne — ÉTABLI ; « couches hautes oublient plus » — ÉTABLI ; profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; delta de poids seul comme proxy — RÉFUTÉ (UPGD) ; « grand delta ⇒ grand oubli » — RÉFUTÉ (OGD, Farajtabar 2020) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence) ; [URL_OK] comme état terminal — RÉFUTÉ (R98).
8. (098/103) Localisation par DISTANCE DE POIDS = état de l'art, pas une mesure fonctionnelle — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2601.18699) ; magnitude des mises à jour comme prédicteur — ÉTABLI (arXiv:2602.20796) ; TOST à deux niveaux — ÉTABLI (arXiv:2610.23700) ; localisation unique et stable — RÉFUTÉ (arXiv:2610.09835 ; arXiv:2406.09935) ; « delta seul » suffisant — RÉFUTÉ (arXiv:2103.09762).
9. (109/116) TOST bornes a priori — ÉTABLI [CLAIM_SUPPORTE] (Lakens, PMC5502906) ; équivalence impossible à n=5–10 — RÉFUTÉ ; design APPARIÉ — ÉTABLI [CLAIM_SUPPORTE] (testflow) ; TOST sur échantillons traités comme indépendants = PSEUDO-RÉPLICATION, unité = la graine — RÈGLE DE DESIGN ; découplage magnitude/direction — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2606.25971).
10. (113/114/115) Sonde de décodabilité = instrument EXISTANT — ÉTABLI [CLAIM_SUPPORTE] (Davari 2022 ; arXiv:2505.20970) ⇒ seule la granularité reste ouverte ; sonde interprétée CONTRE une tâche de contrôle — ÉTABLI [CLAIM_SUPPORTE] (Hewitt & Liang, [SOURCE_LUE]) ; Davari reste [URL_OK].
11. (117) arXiv:2607.21005 — RÉFUTÉ comme antécédent de notre objet ; [URL_OK] seulement.
12. (119) « Chute d'accuracy après dose = perte irrécupérable » — RÉFUTÉ (arXiv:2501.13453 ; arXiv:2310.07996 ; arXiv:2606.13637).
13. (119) Prédiction de l'ampleur/direction de l'oubli en espace fonctionnel — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2606.18024), régime linéaire à tête gelée ; NON TESTÉ sur notre banc tanh 6→2.
14. (123) Testing métamorphique = champ établi — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2002.12543) ; application à la vérification d'IMPLÉMENTATION de classifieurs ML — ÉTABLI [CLAIM_SUPPORTE] (PMC3082144).
15. (123) Antécédent SPÉCIFIQUE de la proposition 124 (nom exact, fenêtre bornée, registre auto-attesté) — NON TESTÉ à ce jour.
16. (123) Volets adjacents (SCMT, MRC, Segura, Kanewala & Bieman) — [URL_OK] non lus, NON CITABLES ; volet « pipelines de données » — NON CHERCHÉ.
17. (123) « La littérature a tranché le SENS ⇒ fil reproposable sur coût/conditions/granularité » — RÈGLE APPLIQUÉE (I2/I5).
18. (126, étape 0/I2) Détection « le nom de métrique existe » — DÉJÀ COUVERTE par deux outils standards [CLAIM_SUPPORTE] ce jour : GX `expect_column_to_exist` (métrique `table.columns`) et pandera `lazy_validation` (« a column specified in the schema is not present in the dataframe ») ⇒ la nouveauté licite de 126 se recadre sur fenêtre de lecture bornée + registre auto-attesté + exigence d'échec contractuelle. Réserve : extraits moteur lus, page intégrale non relue.
19. (126) PMC11888866 — abstract seul vu : NON CITABLE au-delà de l'existence du créneau.

## Chapitre 8 — Banc sonde hors échantillon, 4 blocs × 3 doses (mission 114, exp 266)

**Structure et fonctionnement.** Banc tanh 6→2 : `X ~ N(0,1)` en R^6, classes `y = argmax(X@A.T)` ; split train/test fixé a priori (716 / 308). Phase 2 : un seul bloc porteur `bloc ∈ {W1, b1, W2, b2}`, norme `eps ∈ {0.0, 0.05, 0.1}`, autres blocs à zéro ; sonde softmax réentraînée hors échantillon (`sonde_acc_test`) ; témoin plancher `tanh(X@R1.T)`, `R1 ~ N(0, 0.1²)`. Graines 0–4. Exp 266 = EXPERIMENT_VALID (`dev-20261202-221025-328807`).

**Propriétés testées et résultats.**
1. La sonde bat le témoin plancher — VALIDÉ : `plancher_acc_test` 0.889–0.942, `gain_vs_plancher` > 0 (min ≈ 0.003).
2. La sonde dissocie la perte fonctionnelle du bloc porteur — RÉFUTÉ : à `eps` fixé, `sonde_acc_test` identique pour les quatre blocs (seed 0, eps=0.1 : W1 0.974026 / b1 0.970779 / W2 0.964286 / b2 0.964286 ; écarts ≤ 0.0033).
3. Le delta est appliqué au bloc porteur — VALIDÉ : `delta_phase2_norm_W1` = 0.050000 quand W1 est porteur (seed 0, eps=0.05), 0.000000 sinon.
4. Le croisement magnitude↔bloc (`permutation_blocs`) est le seul levier réel de 257 — RÉFUTÉ : ratio constant 1.134852 aux 4 doses (seed 0).
5. « Sans témoin de recalibration, chute d'accuracy ≠ perte d'information » — NON CONCLUANT ; P1 de 114 — NON_CONCLUANTE.

**Note de méthode (R118).** Vérifier dans le code exécuté que la réalisation aléatoire est partagée entre niveaux du facteur avant de parler de « dose ».

## Chapitre 9 — Banc tanh 6→2, norme de delta appariée (mission 115, exp 268)

**Structure et fonctionnement.** Même banc que le ch. 8 (sonde HOS figée pré-dose, témoin plancher Hewitt & Liang). Générateur de delta instancié une fois par graine. Facteurs : `bloc` × `f ∈ {0.05, 0.25}`, 5 graines. Exp 268 = EXPERIMENT_VALID (`dev-20261202-230606-238759`, 40 lignes).

**Propriétés testées et résultats.**
1. À norme RELATIVE égale, la norme ABSOLUE du delta varie fortement entre blocs — VALIDÉ : f = 0.05, W1 = 0.122/0.109/0.181/0.262/0.173 vs b1 = 0.038/0.043/0.036/0.030.
2. La norme relative seule organise la perte ; le bloc n'apporte pas de part explicative propre — VALIDÉ (seed 3 : W1 0.595000 ; b1/W2/b2 0.603750).
3. La dispersion inter-graines est portée par l'échelle du bloc — VALIDÉ : ‖poids_pre‖ 2.18–5.25 (W1), 0.60–2.34 (b1).
4. Le test propre de la question active est le COLLAPSE en abscisse `delta/‖poids_pre[bloc]‖` — VALIDÉ comme critère ; question active — NON CONCLUANTE.
5. W1 : perte nette — VALIDÉ ; b1 : profil quasi plat — VALIDÉ ; W2 : invariant par construction du point de lecture sur h — VALIDÉ.
6. Distinction de témoin à préserver — CONSIGNÉE : « labels permutés » ≠ « représentations permutées ».
7. Poids initiaux de 268 tirés DANS la boucle graine — ‖poids_pre‖ VARIE par graine (rapports ‖W1‖/‖W2‖ 1.55 / 2.65 / 3.86 / 4.21 / 0.99) — VALIDÉ ; mais `delta = f * norm_pre[bloc] * unit[bloc]` rend l'abscisse ≡ f : 268 ne teste pas le collapse (R121).
8. Décision P1 de 115 — NON_CONCLUANTE ; LIVRABLE_OK, DRIFT_NONE.

## Chapitre 10 — Mission 116 : désignation du successeur, proposition 117 (aucune exécution)

**Structure et fonctionnement.** Désignation : aucun banc, quota 0. Novelty-check sourcé (10 recherches, 12 vérifications, 0 échec). LIVRABLE_HOLD (DRIFT_MAJOR) ; P1 finale SOUTENUE ; 0,7940 USD.

**Propriétés testées et résultats.**
1. Le test formel du collapse est le successeur direct du dernier verdict — VALIDÉ (inférence VÉRIFIÉE).
2. « Seuls trois blocs (W1, b1, b2) peuvent contribuer au collapse » — RÉFUTÉ : W2 constant par construction ; b2 absent des enregistrements de 270 ; ensemble mesurable sur `h` = {W1, b1}.
3. Taille d'échantillon ancrée sur une formule appariée sourcée — VALIDÉ [CLAIM_SUPPORTE] (testflow) ; estimation antérieure erronée d'un facteur ~11 (R119).
4. Consignation d'une correction de livrable déjà encadré sans republication — RÈGLE APPLIQUÉE (R114/R119).
5. Décision P1 de 116 — SOUTENUE ; HOLD de forme ; aucun verdict expérimental produit.

## Chapitre 11 — Mission 117 : test formel du collapse, exp 270 et 271

**Structure et fonctionnement.** Banc tanh 6→2, mêmes données et split que ch. 8–9. Exp 270 (VALID, `dev-20261202-233048-227999`, 45 enreg.) : poids initiaux tirés une seule fois (`INIT_SEED=123`), delta = `f_rel × ‖poids_pre[bloc]‖ × unit[bloc]`, point de lecture `h`. Exp 271 (VALID, `dev-20261203-002134-343007`, 80 enreg.) : quatre blocs dosés, sonde pré-dose sur `o_pre` lue sur `o_post`, fractions {0.05, 0.1, 0.25, 0.5}, 5 graines, critère d'établissement a priori : écart < 0.05.

**Propriétés testées et résultats.**
1. `delta_norm_abs` identique pour les 5 graines à (bloc, f_rel) fixé (W1@0.1 = 0.248196) — VALIDÉ.
2. L'abscisse relative est un test du collapse dans 270 — RÉFUTÉ : elle vaut la fraction par construction (R120/R121).
3. La norme pré est fixée par construction, pas par graine — VALIDÉ ; correctif = tirage des poids initiaux par graine.
4. Sur le point de lecture h (268), les quatre courbes se réduisent à W1 (+ b1 marginal) — VALIDÉ ; W2/b2 plats par construction.
5. « Tester quatre courbes exige un changement de point de lecture » — RÉFUTÉ : 271, avec sonde de sortie, rend des `logloss_sonde` distincts (seed 0 : W1 0.403453→0.464168 ; W2 0.402484→0.478085 entre f=0.05 et 0.5).
6. Le collapse est établi au critère a priori de 271 — RÉFUTÉ : critère < 0.05 échoué ; écarts appariés W1/W2 à f=0.5 : 0.0139 / 0.0510 / 0.0110 / 0.0576 / 0.0577 (3/5 > 0.05).
7. Le collapse est réfuté — RÉFUTÉ : aucun critère de réfutation au contrat ; deux des quatre courbes plates par construction.
8. b1 est plat par construction — VALIDÉ : seed 0, f = 0.05…0.5 : 0.403908 → 0.404134 (< 2.3e-4).
9. Le témoin « labels permutés » reste sous la courbe réelle — VALIDÉ (seed 3, W2, f=0.5 : 0.6631 vs 0.6791).
10. Le design I3 de 117 tranche la dissociation structure/échelle — NON CONCLUANT ; clause d'arrêt de chaîne (I4/R116) — NON COUVERTE.
11. Le critère de puissance du futur contrat est réalisable — VALIDÉ (rapports de normes W1/W2 ∈ [0.99, 4.21]).
12. Décision P1 de 117 — NON_CONCLUANTE (24 décisions) ; LIVRABLE_OK, DRIFT_NONE ; 1,2054 USD ; couverture NON ÉTABLIE (41 expériences valides ni relues ni écartées).

**Notes de méthode (R120/R121).** R120 : vérifier par graine que la métrique de sortie VARIE avec la fraction avant de conclure au collapse. R121 : vérifier que l'abscisse varie indépendamment de la fraction et que la norme pré n'est pas fixée par construction.

## Chapitre 12 — Banc 245/244 : profil de delta par bloc à dose appariée (mission 090)

**Structure et fonctionnement.** Banc tanh 6→2, quatre blocs perturbés à dose appariée ; métriques `norme_delta_W1/b1/W2/b2`, `lr_cible`, σ/seuil/`borne_violee_*`, `concordance_moities`. Exp 245 = EXPERIMENT_INVALID ; exp 244 = VALID mais deltas ancrés sur l'init.

**Propriétés testées et résultats.**
1. Instrumentation par bloc et écriture des deltas — VALIDÉ pour 244 ; NON TESTÉ pour 245.
2. Dose appariée et coût différenciant — RÉFUTÉ : `lr_cible` hors de `_labo.parametre`, contraste des doses non prouvé par run (245 INVALID).
3. Borne d'équivalence écrite dans rows et confrontée (R96) — NON CONCLUANT : colonnes présentes dans le code de 245 mais fin de fichier non lue (R85) ; un seuil rendu n'est pas un seuil confronté.
4. Ancrage correct du delta (R99) — RÉFUTÉ : `norme_delta_*` ancrée sur l'init ; `sans_modification` donne des deltas non nuls identiques à `gele` par graine.
5. Profil stable/instable par bloc — NON CONCLUANT pour les quatre blocs ; profil d'oubli par bloc NON MESURÉ ; P1 de 090 — NON_CONCLUANTE ; 0,8945 USD.

## Chapitre 13 — Chaîne d'attestation et vérificateur de livrable : 274, 275, 276 (missions 121–122)

**Structure et fonctionnement.** Le vérificateur confronte les métriques de `metrics.json` aux noms EXACTS déclarés au contrat ; exp 275 (`dev-20261203-043425-804888`), 276 et 274 (`dev-20261203-041545-278236`) relues par lectures indépendantes du code exécuté `_candidat.py`.

**Propriétés testées et résultats.**
1. Le vérificateur détecte par NOM EXACT de métrique — ÉTABLI : 275 INVALID parce que `metrics.json` fut écrit sous clés composées (`fr__lineaire__400__g0`), jamais sous `fraction_recuperee` ; toute indirection de nommage casse la validation.
2. Un statut VALID atteste que les métriques décisives ont été confrontées — RÉFUTÉ : 276 VALID alors que `fraction_recuperee` est hors de la fenêtre de lecture — non citable malgré VALID.
3. Les métriques par cellule sous un nom répété sont lisibles par `lire_resultats(par_graine=true)` — RÉFUTÉ (R129) : seules les séries nommées sont exposées (exp 274).
4. Un témoin négatif « détecté » prouve la propriété testée sans spécification de son support — RÉFUTÉ : un témoin injecté dans la VALEUR peut être détecté par le comparateur numérique sans exercer le mécanisme visé (nommage).

## Chapitre 14 — Mission 123 : désignation, novelty-check et proposition 124 (aucune exécution)

**Structure et fonctionnement.** Désignation pure : quota 0, aucune expérience soumise ; 14 recherches web, 18 vérifications, 0 échec. Livrable : proposition 124 (vérificateur par relations métamorphiques — MR1a dérive de nommage, MR3 plafond d'exécutions, témoins à support spécifié), plan ≤ 6 exécutions sous plafond vérifié de 10. LIVRABLE_HOLD (`notes_absentes` après 3 ré-assemblages vides) ; P1 finale SOUTENUE (12 décisions) ; DRIFT_NONE ; 0,6938 USD.

**Propriétés testées et résultats.**
1. La proposition 124 est écrite, complète, autonome et sourcée — VALIDÉ (deux [CLAIM_SUPPORTE] : arXiv:2002.12543, PMC3082144).
2. Le fil 124 est un front neuf, non un affinage du fil épuisé — VALIDÉ : fil collapse/dose (114→118) écarté par l'anti-entonnoir I2.
3. « 124 peut revendiquer la nouveauté du testing métamorphique » — RÉFUTÉ : méthode établie et application à la vérification d'implémentations ML aussi ; revendication recadrée sur les CONDITIONS D'APPLICATION.
4. Un témoin négatif « détecté » prouve la propriété testée sans spécifier le support de la dérive — RÉFUTÉ : le mécanisme est le NOM EXACT (échec de 275), pas la valeur.
5. Le plan d'exécution de 124 tient sous le plafond — VALIDÉ : ≤ 6 exécutions sous plafond de 10.
6. Le statut VALID atteste que les métriques ont été confrontées — RÉFUTÉ (275 INVALID pour nommage ; 276 VALID hors fenêtre).
7. La pièce finale est mécaniquement formée — RÉFUTÉ : `notes_absentes` après trois ré-assemblages vides ⇒ LIVRABLE_HOLD.
8. Décision P1 de 123 — SOUTENUE ; le HOLD porte sur la FORME, pas sur le fond.

## Chapitre 15 — Vérificateur à trois modes de défaillance (mission 126, exp 278)

**Structure et fonctionnement.** Banc `_candidat.py` (`dev-20261203-111010-550408`) : vérificateur indexé par MODE — mode i « nom jamais écrit », mode ii « nom écrit, valeur hors fenêtre de lecture », mode iii « nom et valeur écrits, non restitués » — sur un corpus de 16 cas (A={258,259,254,263}, B={248,252,253,256,267,275}, plus 276, 277, témoin de spécificité 269, VALID lisibles 272, 273, 274). Condition unique exécutée : `mode=tous`, `corpus=registre`. Critère d'étiquetage figé AVANT le run (I4) : « clé déclarée absente des artefacts ⇒ échec attendu » ; « clé présente mais nommée par cellule ⇒ avertissement, pas échec ».

**Propriétés testées et résultats.**
1. Le vérificateur détecte les cas connus du registre par mode — NON CONCLUANT : métriques uniformes sur les 16 cas (`n_experiences_vues` = 16, `lecture_brute_impossible` = 16, `lecture_partielle` = 0, taux par mode = 0.0).
2. Le vérificateur ne sur-détecte pas le témoin 269 — RÉFUTÉ : `taux_faux_positifs_269` = 1.0, `verdict_269` = « echec », par défaut d'évaluation.
3. Les taux par mode mesurent le vérificateur — RÉFUTÉ (R132) : `mode` n'est pas sur le chemin de calcul, valeurs identiques sur toutes les valeurs contrastées ; 278 ne teste ni détection ni spécificité (inférence VÉRIFIÉE).
4. `n_experiences_vues` compte des dossiers lus avec succès — RÉFUTÉ (R133) : incrémenté AVANT `_lire_texte`, dans la boucle sur `IDS_ETALONNAGE` (16 ids).
5. L'échec d'accès prouve l'absence d'accès lecture aux dossiers — NON CONCLUANT : `_resoudre_racine` retourne `Path(racine)` par défaut, `_lire_texte` rend None dès `not chemin.is_file()` ; cause non tranchée entre montage et résolution de chemin (inf-8-Concepteur-1).
6. Le test prospectif d'auto-application (I5) a été exécuté — NON TESTÉ : aucun résultat d'auto-application consigné comme acquis.
7. Le critère de clôture I6 a été appliqué — NON TESTÉ : aucune clôture de fil prononcée, faute d'étalonnage probant.
8. Décision P1 de 126 — NON_CONCLUANTE (23 décisions ; LIVRABLE_HOLD, DRIFT_NONE, `inference_validation` seul bloquant) ; coût 0,7973 USD.
