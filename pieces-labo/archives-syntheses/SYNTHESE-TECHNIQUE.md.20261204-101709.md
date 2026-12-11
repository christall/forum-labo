# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–5 : missions ≤ 113 (condensés). Ch. 6–18 : missions 084–132.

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

## Chapitre 7 — Novelty-check littérature (missions 077–132)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123 (14 recherches, 18 vérifications), 126 (6 recherches, 0 échec), 128 (0 recherche, 0 ressource), 129 (19 recherches Tavily, 15 vérifications, 0 appel en échec), 132 (20 recherches Tavily, 17 vérifications de ressources, 0 appel en échec). [CLAIM_SUPPORTE] : arXiv:2002.12543 (Chen, Cheung & Yiu) ; PMC3082144 (Xie et al.) ; PubMed 37720327 (Kapoor & Narayanan) ; GX `expect_column_to_exist` ; pandera `lazy_validation` ; ISTQB CTAL-TA (« Metamorphic Testing and the Test Oracle Problem », §1.3.4) ; NSAI Reproducibility Study 2025 (Figure 5, n=363, taxonomie des causes d'artefacts manquants) ; arXiv:2204.07610 (sources d'irreproducibilité en ML, taxonomie R1–R4) ; Gundersen, Gil & Aha (« On Reproducible AI ») ; Mackie 1965 (condition INUS) ; arXiv:2601.18477 (« An Audit of Machine Learning Experiments on Software Defect Prediction », 427 problèmes, médiane 4/papier, reproductibilité quasi-complète à sévèrement limitée) ; arXiv:2302.12691 (Reproducibility of ML : terminologie, recommandations, questions ouvertes) ; MLflow (checklist de registre de modèles : hash content-addressed, contrôle de schéma à l'ÉMISSION) ; CEUR-WS Vol-4065 paper05 (survey des schémas de métadonnées ML : Model Cards, FAIR4ML, ML Schema, OntoDM-core) ; AI-Researcher `experience-driven-research-loop.md` (commit immuable de l'AttemptSpec avant exécution) ; akiva-ai/toolkit-data-contracts (détection `missing_required`/`unexpected_field` sur contrats de données). [URL_OK] non lues (NON CITABLES) : ACM CSUR 51(1) art. 4, Kanewala & Bieman, Segura et al., Tong Wu, Murphy et al., miroir ATSQA du syllabus ISTQB, copie PDF Mackie (joelvelasco.net), arXiv:2006.12117 (provenance/FAIR des pipelines ML), AiOps School (schema drift), arXiv:2611.08452 (ReproBridge), bernstein (artifact contract), DeepScientist SKILL.md (porte d'acceptation de run), arXiv:2609.37315 (audit par contrat exécutable d'environnements d'agents), arXiv:2611.39686 (PACT, run records). [URL_NON_CONFIRMEE] écartées : méta-analyse SMAC (MDPI, 403), PDF officiel istqb.org (403), PDF Mackie (123philosophy, 403), Health Psychology Review 2024 (reporting sélectif, 403), TechRxiv 177155769 (403).

**Propriétés testées et résultats.**
1. Pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul — NON CONCLUANT (403, R75) ; Mix-CD couvre la borne minimale — RÉFUTÉ.
3. Candidats (a)/(b) de 077 — RÉFUTÉS ; candidat (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
4. Pseudo-rehearsal et « cible = sortie courante » — ÉTABLI [CLAIM_SUPPORTE] ; dissociation support × règle — NON TESTÉ.
5. (081/084) Règle de cible comme levier — [CLAIM_SUPPORTE] ; cible soft > dure — ÉTABLI (Hinton) ; « les méthodes documentées gèlent les cibles » — RÉFUTÉ ; « dose → protection » reproposable pour le SENS — RÉFUTÉ.
6. (086/087) TOST à bornes SESOI — [CLAIM_SUPPORTE] ; oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — OUVERTE.
7. (089/090/093) profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; « grand delta ⇒ grand oubli » — RÉFUTÉ (OGD, Farajtabar 2020) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence).
8. (098/103) Localisation par distance de poids = état de l'art, pas une mesure fonctionnelle — ÉTABLI [CLAIM_SUPPORTE] ; localisation unique et stable — RÉFUTÉ.
9. (109/116) TOST bornes a priori — ÉTABLI [CLAIM_SUPPORTE] (Lakens) ; TOST sur échantillons traités comme indépendants = PSEUDO-RÉPLICATION, unité = la graine — RÈGLE DE DESIGN.
10. (113/114/115) Sonde de décodabilité = instrument EXISTANT — ÉTABLI [CLAIM_SUPPORTE] (Davari ; arXiv:2505.20970) ; sonde interprétée CONTRE une tâche de contrôle — ÉTABLI [CLAIM_SUPPORTE] (Hewitt & Liang).
11. (123/126) Testing métamorphique = champ établi — ÉTABLI ; « le nom de métrique existe » DÉJÀ COUVERT par GX et pandera ⇒ nouveauté licite recadrée sur fenêtre de lecture bornée + registre auto-attesté + exigence d'échec contractuelle.
12. (128) Aucune recherche web, aucune ressource nouvelle : le novelty-check du fil vérificateur n'a pas progressé ; volet « pipelines de données » toujours NON CHERCHÉ.
13. (129) Attribuer une cause à un échec de lecture d'artefact est un problème DOCUMENTÉ (NSAI 2025 Figure 5 : lien mort/artefact retiré, échec de build, setup sous-spécifié, accès restreint ; arXiv:2204.07610 : taxonomie R1–R4) — la nouveauté licite est recadrée sur la granularité et les conditions, jamais sur le principe ; « la lecture a-t-elle réussi ? » est un problème d'ORACLE (ISTQB CTAL-TA), pas de géométrie.
14. (129) Le verdict d'une réparation doit s'énoncer en SUFFISANCE, jamais en unicité de cause — condition INUS (Mackie 1965) : une réparation réussie établit une composante suffisante.
15. (129) La consolidation du registre (méta-analyse de reproductibilité) est un champ BALISÉ (Gundersen, Gil & Aha) : plan B licite mais non neuf quant au principe.
16. (132) L'audit d'expériences ML est une pratique ÉTABLIE — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2601.18477 ; existence et résumé confirmés par deux voies indépendantes, l'objection de la Critique t1 est levée) ; l'audit de la LISIBILITÉ d'un registre auto-attesté par outils de lecture dédiés n'est PAS déjà tranché par la littérature — résultat NÉGATIF BORNÉ (deux recherches indépendantes ne renvoient que des sources non académiques : blogs d'ingénierie ML, non citables) ; ce n'est pas une preuve d'absence exhaustive, mais cela suffit au niveau d'une DÉSIGNATION.
17. (132) La persistance du contrat déclaré à côté du run est une pratique DÉJÀ décrite (AI-Researcher, bernstein) — la nouveauté licite de 133 porte sur la MESURE de l'écart nom-déclaré↔clé-écrite, pas sur l'idée de persister un contrat.
18. (132) Le contrôle de schéma/nommage est placé par la littérature d'ingénierie à l'ÉMISSION (pre-commit), pas à la relecture (MLflow) ; le DIFF contrat-déclaré↔artefact-écrit existe déjà comme catégorie d'outil (akiva-ai/toolkit-data-contracts) ; les schémas formels de métadonnées ML existent (CEUR-WS Vol-4065) — la question ouverte n'est donc pas « peut-on décrire une métrique » mais « le contrat du labo est-il conservé à côté de l'artefact pour être comparé ».
19. (132) Les portes d'acceptation de run existantes vérifient la présence des clés de métriques À LA CLÔTURE du run (DeepScientist) ou tracent des run records (PACT) — aucune source lue ne mesure l'écart de noms ex post sur un dossier gelé via un outil de lecture indépendant : c'est la granularité revendicable.

## Chapitre 8 — Banc sonde hors échantillon, 4 blocs × 3 doses (mission 114, exp 266)

**Structure et fonctionnement.** Banc tanh 6→2, sonde softmax réentraînée hors échantillon (`sonde_acc_test`), témoin plancher `tanh(X@R1.T)` ; quatre blocs porteurs × trois normes ; graines 0–4. Exp 266 = EXPERIMENT_VALID (`dev-20261202-221025-328807`).

**Propriétés testées et résultats.**
1. La sonde bat le témoin plancher — VALIDÉ : `plancher_acc_test` 0.889–0.942, `gain_vs_plancher` > 0.
2. La sonde dissocie la perte fonctionnelle du bloc porteur — RÉFUTÉ : à `eps` fixé, `sonde_acc_test` identique aux quatre blocs (seed 0, eps=0.1 : 0.974026 / 0.970779 / 0.964286 / 0.964286 ; écarts ≤ 0.0033).
3. Le delta est appliqué au bloc porteur — VALIDÉ : `delta_phase2_norm_W1` = 0.050000 quand W1 porteur, 0.000000 sinon.
4. `permutation_blocs` est le seul levier réel de 257 — RÉFUTÉ : ratio constant 1.134852 aux 4 doses.
5. P1 de 114 — NON_CONCLUANTE. Note R118 : vérifier que la réalisation aléatoire est partagée entre niveaux avant de parler de « dose ».

## Chapitre 9 — Banc tanh 6→2, norme de delta appariée (mission 115, exp 268)

**Structure et fonctionnement.** Même banc que le ch. 8 ; facteurs `bloc` × `f ∈ {0.05, 0.25}`, 5 graines. Exp 268 = EXPERIMENT_VALID (`dev-20261202-230606-238759`, 40 lignes).

**Propriétés testées et résultats.**
1. À norme RELATIVE égale, la norme ABSOLUE du delta varie fortement entre blocs — VALIDÉ : f = 0.05, W1 = 0.122/0.109/0.181/0.262/0.173 vs b1 = 0.038/0.043/0.036/0.030.
2. C'est l'ÉCHELLE du bloc qui organise la perte, pas son identité — VALIDÉ (seed 3 : W1 0.595000 ; b1/W2/b2 0.603750).
3. Le test propre de la question est le COLLAPSE en abscisse `delta/‖poids_pre[bloc]‖` — VALIDÉ comme critère.
4. `delta = f * norm_pre[bloc] * unit[bloc]` rend l'abscisse ≡ f — RÉFUTÉ comme test du collapse (R121).
5. P1 de 115 — NON_CONCLUANTE ; LIVRABLE_OK, DRIFT_NONE.

## Chapitre 10 — Mission 116 : désignation, proposition 117 (aucune exécution)

**Structure et fonctionnement.** Désignation : quota 0, novelty-check sourcé (10 recherches, 12 vérifications). LIVRABLE_HOLD (DRIFT_MAJOR) ; P1 finale SOUTENUE ; 0,7940 USD.

**Propriétés testées et résultats.**
1. Le test formel du collapse est le successeur direct du dernier verdict — VALIDÉ (inférence VÉRIFIÉE).
2. « Seuls trois blocs peuvent contribuer au collapse » — RÉFUTÉ : W2 constant par construction ; b2 absent des enregistrements de 270.
3. Taille d'échantillon ancrée sur une formule appariée sourcée — VALIDÉ [CLAIM_SUPPORTE] (testflow) ; estimation antérieure erronée d'un facteur ~11 (R119).
4. Décision P1 de 116 — SOUTENUE ; HOLD de forme ; aucun verdict expérimental produit.

## Chapitre 11 — Mission 117 : test formel du collapse, exp 270 et 271

**Structure et fonctionnement.** Banc tanh 6→2, mêmes données que ch. 8–9. Exp 270 (VALID, `dev-20261202-233048-227999`, 45 enreg.) : poids initiaux tirés une seule fois, point de lecture `h`. Exp 271 (VALID, `dev-20261203-002134-343007`, 80 enreg.) : quatre blocs dosés, sonde de sortie, fractions {0.05, 0.1, 0.25, 0.5}, 5 graines, critère d'établissement a priori : écart < 0.05.

**Propriétés testées et résultats.**
1. `delta_norm_abs` identique pour les 5 graines à (bloc, f_rel) fixé (W1@0.1 = 0.248196) — VALIDÉ.
2. L'abscisse relative est un test du collapse dans 270 — RÉFUTÉ : elle vaut la fraction par construction (R120/R121).
3. « Tester quatre courbes exige un changement de point de lecture » — RÉFUTÉ : 271 rend des `logloss_sonde` distincts (seed 0 : W1 0.403453→0.464168 ; W2 0.402484→0.478085 entre f=0.05 et 0.5).
4. Le collapse est établi au critère a priori de 271 — RÉFUTÉ : écarts appariés W1/W2 à f=0.5 : 0.0139 / 0.0510 / 0.0110 / 0.0576 / 0.0577 (3/5 > 0.05).
5. Le collapse est réfuté — RÉFUTÉ : aucun critère de réfutation au contrat ; b1 plat par construction (seed 0 : 0.403908 → 0.404134).
6. Le témoin « labels permutés » reste sous la courbe réelle — VALIDÉ (seed 3, W2, f=0.5 : 0.6631 vs 0.6791).
7. Décision P1 de 117 — NON_CONCLUANTE (24 décisions) ; LIVRABLE_OK, DRIFT_NONE ; 1,2054 USD.

**Notes de méthode (R120/R121).** R120 : vérifier par graine que la métrique de sortie VARIE avec la fraction. R121 : vérifier que l'abscisse varie indépendamment de la fraction et que la norme pré n'est pas fixée par construction.

## Chapitre 12 — Banc 245/244 : profil de delta par bloc à dose appariée (mission 090)

**Structure et fonctionnement.** Banc tanh 6→2, quatre blocs perturbés à dose appariée ; métriques `norme_delta_W1/b1/W2/b2`, `lr_cible`, σ/seuil/`borne_violee_*`, `concordance_moities`. Exp 245 = EXPERIMENT_INVALID ; exp 244 = VALID mais deltas ancrés sur l'init.

**Propriétés testées et résultats.**
1. Instrumentation par bloc et écriture des deltas — VALIDÉ pour 244 ; NON TESTÉ pour 245.
2. Dose appariée et coût différenciant — RÉFUTÉ : `lr_cible` hors de `_labo.parametre` (245 INVALID).
3. Borne d'équivalence écrite dans rows et confrontée (R96) — NON CONCLUANT : un seuil rendu n'est pas un seuil confronté.
4. Ancrage correct du delta (R99) — RÉFUTÉ : `norme_delta_*` ancrée sur l'init.
5. Profil stable/instable par bloc — NON CONCLUANT pour les quatre blocs ; profil d'oubli par bloc NON MESURÉ ; P1 de 090 — NON_CONCLUANTE ; 0,8945 USD.

## Chapitre 13 — Chaîne d'attestation et vérificateur de livrable : 274, 275, 276 (missions 121–122)

**Structure et fonctionnement.** Le vérificateur confronte les métriques de `metrics.json` aux noms EXACTS déclarés au contrat ; lectures indépendantes du code exécuté `_candidat.py`.

**Propriétés testées et résultats.**
1. Le vérificateur détecte par NOM EXACT de métrique — ÉTABLI : 275 INVALID parce que `metrics.json` fut écrit sous clés composées (`fr__lineaire__400__g0`), jamais sous `fraction_recuperee`.
2. Un statut VALID atteste que les métriques décisives ont été confrontées — RÉFUTÉ : 276 VALID alors que `fraction_recuperee` est hors fenêtre de lecture.
3. Les métriques par cellule sous un nom répété sont lisibles par `lire_resultats(par_graine=true)` — RÉFUTÉ (R129).
4. Un témoin négatif « détecté » prouve la propriété testée sans spécification de son support — RÉFUTÉ.

## Chapitre 14 — Mission 123 : désignation, novelty-check et proposition 124 (aucune exécution)

**Structure et fonctionnement.** Désignation pure : quota 0 ; 14 recherches web, 18 vérifications, 0 échec. Livrable : proposition 124 (vérificateur par relations métamorphiques), plan ≤ 6 exécutions sous plafond de 10. LIVRABLE_HOLD (`notes_absentes`) ; P1 finale SOUTENUE (12 décisions) ; DRIFT_NONE ; 0,6938 USD.

**Propriétés testées et résultats.**
1. La proposition 124 est écrite, complète, autonome et sourcée — VALIDÉ (deux [CLAIM_SUPPORTE]).
2. Le fil 124 est un front neuf, non un affinage du fil épuisé — VALIDÉ (anti-entonnoir I2).
3. « 124 peut revendiquer la nouveauté du testing métamorphique » — RÉFUTÉ : revendication recadrée sur les CONDITIONS D'APPLICATION.
4. Le plan d'exécution de 124 tient sous le plafond — VALIDÉ : ≤ 6 exécutions sous plafond de 10.
5. Décision P1 de 123 — SOUTENUE ; le HOLD porte sur la FORME.

## Chapitre 15 — Vérificateur à trois modes de défaillance (mission 126, exp 278)

**Structure et fonctionnement.** Banc `_candidat.py` (`dev-20261203-111010-550408`) : vérificateur indexé par MODE (i nom jamais écrit, ii nom écrit valeur hors fenêtre, iii nom et valeur écrits non restitués) sur 16 cas du registre ; condition unique `mode=tous`, `corpus=registre`.

**Propriétés testées et résultats.**
1. Le vérificateur détecte les cas connus du registre par mode — NON CONCLUANT : métriques uniformes (`n_experiences_vues` = 16, `lecture_brute_impossible` = 16, `lecture_partielle` = 0, taux par mode = 0.0).
2. Le vérificateur ne sur-détecte pas le témoin 269 — RÉFUTÉ : `taux_faux_positifs_269` = 1.0.
3. Les taux par mode mesurent le vérificateur — RÉFUTÉ (R132) : `mode` hors du chemin de calcul ; 278 ne teste ni détection ni spécificité.
4. `n_experiences_vues` compte des dossiers lus avec succès — RÉFUTÉ (R133) : incrémenté AVANT `_lire_texte`.
5. L'échec d'accès prouve l'absence d'accès lecture aux dossiers — NON CONCLUANT : cause non tranchée entre montage et résolution de chemin.
6. Les critères I5/I6 de 126 — NON TESTÉS : aucune clôture prononcée.
7. Décision P1 de 126 — NON_CONCLUANTE (23 décisions ; LIVRABLE_HOLD, `inference_validation` seul bloquant) ; 0,7973 USD.

## Chapitre 16 — Banc 282 : racine du walk, chemin de lecture et visibilité du sandbox (mission 128, exp 282)

**Structure et fonctionnement.** Banc `_candidat.py` de l'exp 282 (`dev-20261203-125545-864987`, dossier de run sous `…/sortie/` ; code exécuté de 4663 caractères — LISIBLE dans la fenêtre 0–8000, contrairement aux 14356 de 278, R125/I3). Facteurs annoncés : `racine` (liste codée `RACINES` = [`experiences_labo` relatif, chemin absolu, `racine_volontairement_fausse_xyz`]) × `mode`. Deux variables distinctes sont produites : (a) `racine_resolue` (`racine` si `os.path.isabs(racine)`, sinon `os.path.join(os.getcwd(), racine)`) ; (b) `chemin_tente` = `os.path.join(racine_resolue, ident, "sortie", "metrics.json")` sur une liste `IDS` d'identifiants CODES EN DUR. Le walk, s'il est exécuté, ne remplit que `dirs_vus` / `n_entrees_walk` / `n_dossiers_dev_vus`.

**Propriétés testées et résultats.**
1. La variable `racine` est sur le chemin de calcul de `chemin_tente` — VALIDÉ : `racine_resolue` y entre explicitement (code relu, 4663 car.).
2. Le contraste annoncé au contrat (`args.racine` / `args.mode` lus par l'exécution) existe dans le code exécuté — RÉFUTÉ (R132 appliquée au banc lui-même) : la boucle `for racine in RACINES` est exécutée SANS argument ; `args.racine` et `args.mode` ne servent que dans `_labo.parametre`, jamais dans la résolution.
3. La cellule `[experiences_labo|absolu]` exécute le walk du PARENT `experiences_labo` — RÉFUTÉ : `racine_resolue__experiences_labo|absolu` = `/…/dev-20261203-125545-864987/sortie/experiences_labo`, c.-à-d. le chemin relatif joint à `os.getcwd()`, pas le parent ; `n_entrees_walk__…|absolu` = 0 et `parent_existe__…|absolu` = true — le zéro porte sur un dossier INEXISTANT, il est trivial.
4. `chemin_tente` est produit par un walk — RÉFUTÉ : il est construit depuis `IDS` codés en dur ; le walk ne sert qu'à `dirs_vus`.
5. L'entrée de série `…/dev-20261203-111010-550408/sortie/metrics.json` prouve la visibilité du dossier de 278 — RÉFUTÉ : cette entrée (3-4) vient de `IDS`, avec `fichier_existe=false`, `lu=false`, `erreur="absent"` ; elle ne prouve rien sur la visibilité.
6. « L'échec de 278 n'est pas un défaut de résolution de chemin » — RÉFUTÉ (inférence rejetée) : la prémisse « la racine absolue donne l'emplacement correct » est contredite par le code et les métriques relues.
7. « Le walk du sandbox ne voit pas le contenu d'experiences_labo/ (isolement de montage) » — RÉFUTÉ (inférence rejetée) : la prémisse `racine_resolue` de la cellule absolue = le parent est fausse ; le walk du parent n'a jamais été lancé.
8. La cause de l'échec de 278 (résolution vs absence vs invisibilité) — NON CONCLUANT : 282 ne tranche rien ; ni la résolution, ni l'absence, ni l'isolement de montage ne sont établis.
9. Le banc 282 est relisible dans la fenêtre de preuve (I3) — VALIDÉ : 4663 caractères < 8000.
10. Décision P1 de 128 — NON_CONCLUANTE (26 décisions) ; LIVRABLE_HOLD, DRIFT_NONE, seul bloquant `inference_validation` (inf-12-Concepteur-1) ; 1,1983 USD.

**Notes de méthode (R137/R138/R139).** R137 : tout verdict d'échec de lecture d'artefact doit être adossé à des métriques d'état du chemin (`parent_existe`, `dossier_resolu_existe`, `fichier_existe`) mesurées AVANT la boucle. R138 : chaque valeur contrastée d'une variable de chemin doit déclarer au contrat une prédiction littérale sur la valeur RÉSOLUE attendue. R139 : dans un banc qui prétend faire varier une variable de chemin, vérifier dans le code exécuté que la valeur utilisée dans la résolution est celle de la grille et non un chemin joignable indépendamment de la grille.
