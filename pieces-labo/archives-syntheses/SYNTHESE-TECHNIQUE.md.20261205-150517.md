# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–5 : missions ≤ 113 (forme brève). Ch. 6–12 : missions 084–149. Ch. 2, 7, 10, 12 mis à jour ce cycle (mission 149 : première exécution du banc étendu à 14 paramètres — exp. 295 EXPERIMENT_VALID, verdict de session NON_CONCLUANTE ; fil ch. 10 déclaré CLOS par I7).

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`.

**Propriétés testées et résultats.**
1. Protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026, 037) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; sans_memoire témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion`, grad_norm_ratio ≈1, decorrelation ≈0 — RÉFUTÉS.
6. Contraste gele/contingent/non_contingent — VALIDÉ (228) ; régime non saturé — VALIDÉ (073quater).
7. λ curseur monotone — RÉFUTÉ (72) ; `mem_access_ops` coût — RÉFUTÉ (12.0 constant).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métriques `old_mse_brut`, `conv_phase1`. En 149, le banc a été ÉTENDU (14 paramètres, deux bras neufs `importance` et `importance_permutee`, comptage d'état `n_scalaires_etat__<bras>`) ; l'extension et ses résultats sont décrits au ch. 10.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT.
3. Variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
4. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
5. (148, inférence verifiee sur 228) Ancre d'étalonnage — ÉTABLI : `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5, identiquement pour les quatre bras) ; elle ne varie qu'avec a ⇒ critère ancré dessus = pouvoir discriminant NUL, et la limitation déclarée du banc (polarisation possible) la disqualifie comme proxy de rétention. Seule ancre discriminante ET appariée : `old_mse` du témoin `no_replay` de la MÊME exécution.
6. Limitation déclarée du banc (relue en 148) : `non_contingent` NIE les cibles — il confond SIGNE et CONTENU.
7. (149) Le gradient de rejeu est ajouté avec un coefficient beta FIXE (0,05) alors que le gradient de la tâche nouvelle s'applique avec LR_NEW=0,05 sans normalisation du pas total (`b[k] -= LR_NEW*gb_new[k] + beta*gb_r[k]`, fenêtre de code de 295 lue en 149) — R179 : le bras « rejeu » peut dériver, l'égalité de pas n'est pas garantie par construction.
8. (149) Dans un banc multi-bras à budget de rétention non apparié, un écart de rétention n'est pas interprétable si les bras n'ont pas le même niveau d'acquisition de la tâche 2 — R178, née de la lecture par graine de 295 à a = 0,0.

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
1. Le plan 2×3 sépare support et cible — RÉFUTÉ : deux cellules par support sont des doublons.
2. `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines) ; `nul_recalculee` indépendant — RÉFUTÉ.
3. À support nul seule W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation — RÉFUTÉ ; érosion `iid|courante` — RÉFUTÉ.
4. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ (R90) ; `ops_rule` coût — RÉFUTÉ (constant = 8, non rendu) ; quatre blocs instrumentés — RÉFUTÉ.
5. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ (max `old_mse` 8.77 ; R91) ; classement des règles stable entre graines — RÉFUTÉ.
6. `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85) ; P1 de 084 NON_CONCLUANTE.

## Chapitre 7 — Novelty-check littérature (missions 077–149)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123 (14 recherches, 18 vérifications), 126 (6), 128 (0), 129 (19/15), 132 (20/17), 141 (8), 145 (5), 146 (6 recherches, 5 [CLAIM_SUPPORTE]), 147 (3 recherches, 2 [URL_OK], 0 nouvelle [CLAIM_SUPPORTE]), 148 (17 recherches Tavily, 16 vérifications, 0 échec ; 3 [CLAIM_SUPPORTE] sur le candidat retenu, 1 [URL_NON_CONFIRMEE] écartée), 149 (2 recherches Tavily, 1 vérification [URL_OK], 0 nouvelle [CLAIM_SUPPORTE]). [CLAIM_SUPPORTE] (cœur) : Zenke, Poole & Ganguli 2017 (arXiv:1703.04200 / PMLR v70) ; arXiv:2111.11964 ; van de Ven et al. 2020 (Nature Comm. 11:4069) ; Sarfraz et al. 2022 (arXiv:2206.04016) ; Teaching AI to Remember (arXiv:2509.00047) ; CLeWI (arXiv:2404.04002) ; plus les sources d'instrumentation des ch. 7–8 (OpenBLAS #742/#103/#2786 et USAGE.md ; openblasctl ; threadpoolctl ; Demmel & Nguyen EECS-2016-121 ; arXiv:2408.05148 ; PyTorch `notes/randomness` ; GX ; pandera ; ISTQB CTAL-TA §1.3.4 ; NSAI 2025 Fig. 5 n=363 ; arXiv:2204.07610 ; Gundersen, Gil & Aha ; Mackie 1965 ; arXiv:2601.18477 ; arXiv:2302.12691 ; MLflow ; CEUR-WS Vol-4065 ; AI-Researcher ; akiva-ai/toolkit-data-contracts ; arXiv:2310.17813 ; arXiv:2608.01624 ; Sharma WACV 2024 ; Tirer & Bruna ICML 2023 ; Wikipedia « Pruning (ANN) » ; arXiv:2002.12543 ; PMC3082144 ; PubMed 37720327). [URL_OK] NON CITABLES (ajouts 149 inclus) : arXiv:1902.10486 (Tiny Episodic Memories, Chaudhry 2019 — seule ressource vérifiée en 149, PDF intégral NON relu), CLeWI supplemental CVPRW 2024, CLeWI PDF arXiv:2404.04002v1, SYNERgy arXiv:2206.04016v1, SYNERgy PDF PMLR v199, mémoire de master Groningen (SI vs ER « matched on accuracy »), PMC6944509 (SI), arXiv:2608.16141 (representational drift), Zenke 2017 PDF Stanford, Sarfraz 2022 abstract, Ito et al. PMLR v267, Nature s41586-025-09992-y, Nature s41586-023-06734-w, arXiv:2606.25971, arXiv:2611.39686, arXiv:2611.08452, arXiv:2609.37315. [URL_NON_CONFIRMEE] écartées : SMAC MDPI (403), PDF istqb.org (403), PDF Mackie 123philosophy (403), Health Psychology Review 2024 (403), TechRxiv 177155769 (403), van de Ven/Tuytelaars scispace (403), A-GEM Chaudhry 2019 scispace (403 en 148).

**Propriétés testées et résultats.**
1. Pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul — NON CONCLUANT (403, R75) ; Mix-CD couvre la borne minimale — RÉFUTÉ.
3. Candidats (a)/(b) de 077 — RÉFUTÉS ; candidat (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
4. Pseudo-rehearsal et « cible = sortie courante » — ÉTABLI ; dissociation support × règle — NON TESTÉ.
5. (081/084) Règle de cible comme levier ; cible soft > dure — ÉTABLI (Hinton) ; « les méthodes documentées gèlent les cibles » — RÉFUTÉ ; « dose → protection » reproposable pour le SENS — RÉFUTÉ.
6. (086/087) TOST à bornes SESOI ; oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — OUVERTE.
7. (089/090/093) profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; « grand delta ⇒ grand oubli » — RÉFUTÉ (OGD, Farajtabar 2020) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence).
8. (098/103) Localisation par distance de poids = état de l'art, pas une mesure fonctionnelle — ÉTABLI ; localisation unique et stable — RÉFUTÉ.
9. (109/116) TOST bornes a priori — ÉTABLI (Lakens) ; TOST sur échantillons traités comme indépendants = PSEUDO-RÉPLICATION, unité = la graine — RÈGLE DE DESIGN.
10. (113/114/115) Sonde de décodabilité = instrument EXISTANT (Davari ; arXiv:2505.20970) ; sonde interprétée CONTRE une tâche de contrôle — ÉTABLI (Hewitt & Liang).
11. (123/126) Testing métamorphique = champ établi ; « le nom de métrique existe » DÉJÀ COUVERT (GX, pandera).
12. (128) Aucune recherche web, aucune ressource nouvelle ; volet « pipelines de données » NON CHERCHÉ.
13. (129) Attribuer une cause à un échec de lecture d'artefact est DOCUMENTÉ (NSAI 2025 ; arXiv:2204.07610) ; « la lecture a-t-elle réussi ? » = problème d'ORACLE (ISTQB).
14. (129) Le verdict d'une réparation s'énonce en SUFFISANCE, jamais en unicité de cause — condition INUS (Mackie 1965).
15. (129) La consolidation du registre est un champ BALISÉ (Gundersen, Gil & Aha).
16. (132) L'audit d'expériences ML est ÉTABLI (arXiv:2601.18477) ; l'audit de la LISIBILITÉ d'un registre auto-attesté par outils dédiés n'est PAS tranché — NÉGATIF BORNÉ.
17. (132) La persistance du contrat déclaré à côté du run est DÉJÀ décrite (AI-Researcher, bernstein) ; la nouveauté licite porte sur la MESURE de l'écart nom-déclaré↔clé-écrite.
18. (132) Le contrôle de schéma/nommage est à l'ÉMISSION ; le DIFF contrat↔artefact existe (akiva-ai) ; schémas formels ML (CEUR-WS Vol-4065).
19. (132) Les portes d'acceptation vérifient la présence des clés À LA CLÔTURE (DeepScientist) ou tracent des run records (PACT) — aucune source lue ne mesure l'écart de noms ex post sur dossier gelé via un outil indépendant.
20. (141) Le non-déterminisme FP multithread est ÉTABLI et hors périmètre ; seule l'OBSERVABILITÉ et l'ATTRIBUTION sont revendicables.
21. (141) La reproductibilité bit-à-bit dépend du schéma de sommation/réduction et du scheduling ⇒ `threads=1` est NÉCESSAIRE PLAUSIBLE, non suffisante.
22. (141) `GEMM_MULTITHREAD_THRESHOLD` n'est PAS homogène (taille dans `gemv.c`, flops dans `gemm.c`) — l'unité doit être identifiée AVANT toute courbe.
23. (141) Le nombre de threads est borné entre 1 et `NUM_THREADS` du build ⇒ un build `NUM_THREADS < 4` rendrait t4 silencieusement équivalent à t1.
24. (141) `threadpool_info()` rapporte l'état COURANT du pool, pas une propriété de build ; l'env OpenBLAS est lue au démarrage puis ignorée ⇒ le test de borne effective est la lecture DANS le contexte t4, avant chronométrage.
25. (145) La loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc n'est PAS tranchée par la littérature lue (2608.01624 : indifférence à la direction en régime modéré seulement ; Sharma WACV 2024 et Tirer & Bruna ICML 2023 : bornes de perturbation/sélection ; 2310.17813 : non-neutralité du choix de norme). Le tiers « saliency / échelle d'entrée » reste NON ÉTABLI.
26. (145) L'analogie LMC (Frankle 2020, Neyshabur 2020 cités dans Ito et al., PMLR v267) porte sur l'interpolation ENTRE deux réseaux — régime disjoint du nôtre ; [URL_OK], contenu complet NON LU.
27. (146, R175) Trois statuts séparés pour un candidat « A vs B » — (1) PRINCIPE SI : ÉTABLI (Zenke 2017 ; arXiv:2111.11964) ; (2) COMPARAISON A-vs-B : partiellement établie à grande échelle (van de Ven 2020 : BIR surpasse EWC/SI/LwF en Task-IL) mais budget mémoire NON apparié en scalaires d'état (rejeu génératif) ; (3) COMPARAISON APPARIÉE EN SCALAIRES D'ÉTAT sur petit banc contrôlé : NON ÉTABLIE (Sarfraz 2022 apparie un buffer de taille fixe 200/500/1000).
28. (146) Le seul SENS de l'effet n'est pas revendicable (établi depuis 2017) ; la revendication porte sur COÛT / CONDITIONS / GRANULARITÉ / INTERACTION.
29. (146) L'étude van de Ven/Tuytelaars posant la condition d'appariement reste [URL_NON_CONFIRMEE] (403) — piste, pas preuve.
30. (147) Les deux sources de cadrage de la 147 ont été re-vérifiées mais NON relues intégralement ; aucune source nouvelle : le novelty-check de la 147 n'a pas progressé.
31. (148) Le novelty-check de la 149 progresse jusqu'à un statut « NON ÉTABLI » avec réserves. Trois [CLAIM_SUPPORTE] : Zenke 2017 (principe SI) ; Teaching AI to Remember 2025 (arXiv:2509.00047) ; CLeWI (arXiv:2404.04002 : « same memory footprint »). ÉTABLI : l'appariement de budget mémoire existe, mais en images stockées (CLeWI), en exemples de buffer (A-GEM, TEM) ou en buffer de taille fixe (SYNERgy) — JAMAIS en scalaires d'état comptés des deux côtés. RÉSERVES : A-GEM (403) et TEM NON LUES, CLeWI et SYNERgy lues PARTIELLEMENT ⇒ nouveauté CONDITIONNELLE.
32. (148) La dérive représentationnelle cadre le trade-off protection/plasticité (arXiv:2608.16141) : renforcer l'ancre de tâche 1 réduit la dérive et préserve la précision de tâche 1, au prix de la précision d'apprentissage avant. Le SENS est documenté ; la 149 ne peut revendiquer que coût/conditions/granularité. [URL_OK], lecture intégrale non faite.
33. (148) La granularité licite du banc 149 est bornée : PMC6944509 (SI) pose qu'un état synaptique de dimension supérieure est nécessaire ⇒ un SI à 2–3 scalaires/poids est un modèle MINIMAL dont un résultat négatif ne réfuterait pas SI à l'échelle. [URL_OK], extrait lu seulement.
34. (148) Précédent d'appariement sur un autre axe : mémoire de master Groningen, SI vs experience replay « matched on mean accuracy » ⇒ l'appariement existe sur d'autres axes (accuracy), pas sur le budget de scalaires d'état. [URL_OK], non lue intégralement.
35. (149) La relation budget→rétention n'est ni linéaire ni monotone aux très petits budgets — TEM (arXiv:1902.10486, [URL_OK], extraits de recherche seulement, PDF intégral NON relu) : un très petit buffer performe « surprisingly » aussi bien que des buffers larges sur quatre benchmarks, MAIS « when the episodic buffer is very small, reservoir sampling-based ER suffers a performance loss ». Conséquence : toute zone grise pré-calibrée sur une proportionnalité rétention ∝ budget (bande 10–14 % de la 149) est contestée. NON CITABLE comme [CLAIM_SUPPORTE].
