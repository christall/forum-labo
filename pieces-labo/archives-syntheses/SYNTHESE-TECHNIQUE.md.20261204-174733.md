# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–5 : missions ≤ 113 (condensés). Ch. 6–22 : missions 084–146. Ch. 1–21 inchangés ; ch. 22 ajouté ce cycle (mission 146, désignation).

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

## Chapitre 7 — Novelty-check littérature (missions 077–146)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123 (14 recherches, 18 vérifications), 126 (6), 128 (0), 129 (19 recherches, 15 vérifications), 132 (20 recherches, 17 vérifications), 141 (8 recherches Tavily, 3 [CLAIM_SUPPORTE] + 1 [URL_OK], 0 échec), 145 (5 recherches Tavily, 0 échec), 146 (6 recherches Tavily, 5 [CLAIM_SUPPORTE] + 1 [URL_NON_CONFIRMEE], 0 échec). [CLAIM_SUPPORTE] : arXiv:2002.12543 ; PMC3082144 ; PubMed 37720327 ; GX `expect_column_to_exist` ; pandera `lazy_validation` ; ISTQB CTAL-TA (§1.3.4) ; NSAI Reproducibility Study 2025 (Figure 5, n=363) ; arXiv:2204.07610 (R1–R4) ; Gundersen, Gil & Aha ; Mackie 1965 (INUS) ; arXiv:2601.18477 ; arXiv:2302.12691 ; MLflow ; CEUR-WS Vol-4065 paper05 ; AI-Researcher ; akiva-ai/toolkit-data-contracts ; Demmel & Nguyen (EECS-2016-121) ; Repro754 v2 ; arXiv:2408.05148 ; PyTorch `notes/randomness` ; OpenBLAS #742, #103, #2786 ; OpenBLAS USAGE.md ; openblasctl ; threadpoolctl README ; oneMKL CNR ; sparho ; Gyeongtae Im ; arXiv:2608.01624 ; Sharma WACV 2024 ; Tirer & Bruna ICML 2023 ; arXiv:2310.17813 ; Wikipedia « Pruning (artificial neural network) » ; Zenke, Poole & Ganguli 2017 (arXiv:1703.04200 / PDF PMLR v70) ; arXiv:2111.11964 ; van de Ven, Siegelmann & Tolias 2020 (Nature Communications 11:4069) ; Sarfraz et al. 2022 (arXiv:2206.04016). [URL_OK] NON CITABLES : ACM CSUR 51(1) art. 4, Kanewala & Bieman, Segura et al., Tong Wu, Murphy et al., miroir ATSQA ISTQB, PDF Mackie (joelvelasco.net), arXiv:2006.12117, AiOps School, arXiv:2611.08452 (ReproBridge), bernstein, DeepScientist SKILL.md, arXiv:2609.37315, arXiv:2611.39686 (PACT), FAQ OpenBLAS, Ito et al. PMLR v267 (ICML 2025), Nature s41586-025-09992-y (Author Correction A-Lab), Nature s41586-023-06734-w (A-Lab), fiche Experts@Minnesota, arXiv:2606.25971 (Hägele et al.), Wu/Xia/Wang NeurIPS 2020 (arXiv:2004.05884), arXiv:2102.11935. [URL_NON_CONFIRMEE] écartées : méta-analyse SMAC (MDPI, 403), PDF istqb.org (403), PDF Mackie 123philosophy (403), Health Psychology Review 2024 (403), TechRxiv 177155769 (403), van de Ven/Tuytelaars « Comparative Study on How to Defy Catastrophic Forgetting » (scispace, 403).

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
13. (129) Attribuer une cause à un échec de lecture d'artefact est un problème DOCUMENTÉ (NSAI 2025 Figure 5 ; arXiv:2204.07610 R1–R4) — nouveauté licite recadrée sur la granularité et les conditions ; « la lecture a-t-elle réussi ? » est un problème d'ORACLE (ISTQB CTAL-TA).
14. (129) Le verdict d'une réparation doit s'énoncer en SUFFISANCE, jamais en unicité de cause — condition INUS (Mackie 1965).
15. (129) La consolidation du registre est un champ BALISÉ (Gundersen, Gil & Aha) : plan B licite mais non neuf quant au principe.
16. (132) L'audit d'expériences ML est une pratique ÉTABLIE — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2601.18477) ; l'audit de la LISIBILITÉ d'un registre auto-attesté par outils de lecture dédiés n'est PAS déjà tranché — NÉGATIF BORNÉ.
17. (132) La persistance du contrat déclaré à côté du run est DÉJÀ décrite (AI-Researcher, bernstein) — la nouveauté licite de 133 porte sur la MESURE de l'écart nom-déclaré↔clé-écrite.
18. (132) Le contrôle de schéma/nommage est placé à l'ÉMISSION (pre-commit), pas à la relecture (MLflow) ; le DIFF contrat↔artefact existe (akiva-ai/toolkit-data-contracts) ; les schémas formels de métadonnées ML existent (CEUR-WS Vol-4065).
19. (132) Les portes d'acceptation de run vérifient la présence des clés À LA CLÔTURE (DeepScientist) ou tracent des run records (PACT) — aucune source lue ne mesure l'écart de noms ex post sur un dossier gelé via un outil de lecture indépendant.
20. (141) Le non-déterminisme FP multithread est ÉTABLI et hors périmètre (Demmel & Nguyen ; arXiv:2408.05148) — seule l'OBSERVABILITÉ et l'ATTRIBUTION sur ce banc sont revendicables.
21. (141) La reproductibilité bit-à-bit dépend du schéma de sommation/réduction et du scheduling, pas seulement du nombre de threads ⇒ `threads=1` est NÉCESSAIRE PLAUSIBLE, non suffisante [CLAIM_SUPPORTE, EECS-2016-121].
22. (141) `GEMM_MULTITHREAD_THRESHOLD` n'est PAS homogène : taille dans `gemv.c`, nombre d'opérations flottantes dans `gemm.c` [CLAIM_SUPPORTE, OpenBLAS #742] — l'unité doit être identifiée AVANT toute courbe ; statut taille-vs-flops NON TRANCHÉ pour le build du banc.
23. (141) Le nombre de threads à l'exécution est borné entre 1 et `NUM_THREADS` du build [CLAIM_SUPPORTE, OpenBLAS USAGE.md] ⇒ un build avec `NUM_THREADS < 4` rendrait le bras t4 silencieusement équivalent à t1 ; FAQ OpenBLAS corrobore au niveau extrait [URL_OK].
24. (141) `threadpool_info()` rapporte l'état COURANT du pool, pas une propriété de build [CLAIM_SUPPORTE, README threadpoolctl] ; l'env OpenBLAS est lue au démarrage puis ignorée [CLAIM_SUPPORTE, openblasctl] ⇒ une lecture hors contexte vaut min(demande d'env, matériel détecté, plafond de build), JAMAIS le test du plafond de build ; le test de borne effective est la lecture DANS le contexte t4, avant chronométrage.
25. (145) La loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc n'est PAS tranchée par la littérature lue : 2608.01624 n'établit l'indifférence à la direction qu'en régime modéré ; Sharma WACV 2024 et Tirer & Bruna ICML 2023 portent sur des bornes de perturbation et de sélection, pas sur une loi de dose intra-modèle ; 2310.17813 fonde seulement le caractère non neutre du choix de norme (Frobenius « deceptive »). Le tiers « saliency / échelle d'entrée » reste plausible et NON ÉTABLI pour notre régime.
26. (145) Statut d'analogie de la prédiction rivale de connectivité en mode linéaire (LMC ; Frankle et al. 2020 et Neyshabur et al. 2020 cités dans Ito et al., PMLR v267, ICML 2025) : son régime est l'interpolation ENTRE deux réseaux, disjoint du nôtre (perturbation intra-modèle d'un seul réseau, sonde réentraînée) — analogie de régime, pas transposition directe. Statut honnête : [URL_OK], snippet lu, contenu complet NON LU.
27. (146) **Trois statuts séparés pour un candidat « méthode A vs méthode B » (R175)** — (1) PRINCIPE de la méthode : ÉTABLI pour l'importance paramétrique type SI [CLAIM_SUPPORTE, Zenke 2017 PDF PMLR : SI documentée avec baseline sans consolidation, « the system exhibits catastrophic forgetting » ; arXiv:2111.11964 situe SI dans la famille régularisation des poids] ; (2) COMPARAISON A-vs-B : partiellement établie à grande échelle (van de Ven 2020, Nature Comm. 11:4069 : BIR surpasse EWC/SI/LwF en Task-IL) mais BIR est un rejeu GÉNÉRATIF « without the need to store data » — le budget mémoire n'y est PAS apparié en scalaires d'état ; (3) COMPARAISON APPARIÉE EN SCALAIRES D'ÉTAT sur petit banc contrôlé : NON ÉTABLIE par les sources lues — Sarfraz et al. 2022 (arXiv:2206.04016) apparie un buffer de taille fixe (200/500/1000) et combine consolidation + rejeu, sans appariement en scalaires d'état.
28. (146) Le seul SENS de l'effet (la consolidation synaptique réduit l'oubli) ne peut pas fonder une revendication de nouveauté : il est établi depuis Zenke 2017. La revendication licite porte sur le COÛT / les CONDITIONS / l'INTERACTION, jamais sur le sens.
29. (146) L'étude comparative van de Ven/Tuytelaars posant explicitement la condition d'appariement du budget mémoire reste [URL_NON_CONFIRMEE] (scispace, HTTP 403) — elle ne peut être citée comme preuve, seulement comme piste.

## Chapitre 8 — Banc de vérificateur de livrable (missions 123–139)

**Structure et fonctionnement.** Vérificateur indexé par trois modes de défaillance (exp 278), puis banc de résolution de chemin (exp 282) ; lecture d'artefacts gelés par les outils du forum.

**Propriétés testées et résultats.**
1. « Le nom de colonne existe » comme nouveauté — RÉFUTÉ (GX, pandera) ⇒ recadrage avant run.
2. Détection par mode dans 278 — NON TESTÉ : `n_experiences_vues` incrémenté avant la lecture (R133), mode hors du chemin de calcul (R132) ; taux 0,0.
3. Contraste de racine dans 282 — RÉFUTÉ : boucle `for racine in RACINES` sans argument, `chemin_tente` depuis identifiants codés en dur (R139).
4. Cause de l'échec de 278 — NON TRANCHÉE (ni résolution, ni absence, ni isolement de montage).
5. Fil instrumentation (278–292) — CLOS (mission 146) : les expériences récentes sont instrumentales, aucun acquis de fond ; fil déclaré clos, pas reproposable sans argument nouveau.

## Chapitre 9 — Fil « dose / collapse » sur banc à sonde réentraînée (missions 114–118, 145)

**Structure et fonctionnement.** Banc tanh 6→2 à quatre blocs porteurs (W1, b1, W2, b2), sonde réentraînée hors échantillon, perturbation δ de norme appariée par bloc, abscisse `delta/‖poids_pre[bloc]‖`.

**Propriétés testées et résultats.**
1. Sonde fonctionnelle bat son plancher — VALIDÉ (266) ; perte identique pour les quatre blocs à dose fixée — RÉFUTÉ comme discrimination (résultat NÉGATIF propre).
2. À norme RELATIVE égale, la perte suit le bloc — RÉFUTÉ (268) : c'est l'échelle du bloc qui organise la perte.
3. Collapse en abscisse relative — NON CONCLUANT (270/271) : critère a priori < 0,05 échoué, aucun critère de réfutation, deux courbes plates par construction, abscisse ≡ fraction par construction (init tiré une seule fois).
4. `delta_norm_abs` constant à travers graines dans 270 — VALIDÉ : normalisation déterministe, non testante ; fil clos sur ce point (exp 272, VALID, restreint à W1 ; W2 non testé).
5. Loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc — NON TRANCHÉE par la littérature (mission 145, propriété 25 du ch. 7).

## Chapitre 10 — Proposition 147 : importance paramétrique vs rejeu contingent à budget d'état apparié (mission 146, NON TESTÉE)

**Structure et fonctionnement.** Proposition désignée par la mission 146, non exécutée : trois bras comparés — `importance` (type Synaptic Intelligence), `importance_permutee` (contrôle de perturbation d'importance), `rejeu_apparie` (rejeu contingent à budget de scalaires d'état apparié) — sur le banc à quatre blocs, avec précondition de puissance déclarée a priori (si l'importance de phase 1 est quasi uniforme, la permutation est une perturbation quasi nulle et le bras permuté devient non interprétable).

**Propriétés testées et résultats.**
1. Le principe de l'importance paramétrique — ÉTABLI hors labo [CLAIM_SUPPORTE, Zenke 2017 ; arXiv:2111.11964].
2. La comparaison SI vs rejeu — PARTIELLEMENT ÉTABLIE hors labo (van de Ven 2020) à budget mémoire NON apparié.
3. La comparaison appariée en scalaires d'état sur banc contrôlé — NON TESTÉE (proposition 147, à exécuter).
4. Le contrôle d'importance permutée comme garde de puissance — NON TESTÉ.
5. Estimation de coût SI (≈ 2 scalaires/poids, ≈ 28 sur W1) — [ESTIMATION] non sourcée, renvoyée au chiffrage I1bis du contrat.
6. Vigilance de formulation consignée : écrire au contrat « budget apparié ENTRE les trois bras comparés », jamais « budget apparié » global.

## Chapitre 11 — Bancs historiques recherche-ia (protocoles A2/B/C/E/F)

**Structure et fonctionnement.** Protocoles hérités du catalogue Codex, non réinstrumentés depuis les missions ≤ 113.

**Propriétés testées et résultats.**
1. Protocoles A2/B/C/E/F — NON TESTÉS.
2. L06/L07 — NON AUDITÉES, non citables.
3. RigL, Kalman/RLS, Synaptic Intelligence (hors ch. 10) — littérature seulement, aucune mesure labo.
