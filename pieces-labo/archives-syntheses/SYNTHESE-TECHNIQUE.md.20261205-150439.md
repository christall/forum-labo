# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–5 : missions ≤ 113 (forme brève). Ch. 6–12 : missions 084–148. Ch. 2, 7, 10, 12 mis à jour ce cycle (mission 148 : désignation, P1 = SOUTENUE, proposition 149 écrite et encadrée ; aucune expérience exécutée).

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

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métriques `old_mse_brut`, `conv_phase1`.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT.
3. Variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
4. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
5. (148, inférence verifiee sur 228) Ancre d'étalonnage — ÉTABLI : `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5, identiquement pour les quatre bras) ; elle ne varie qu'avec a ⇒ critère ancré dessus = pouvoir discriminant NUL, et la limitation déclarée du banc (polarisation possible) la disqualifie comme proxy de rétention. Seule ancre discriminante ET appariée : `old_mse` du témoin `no_replay` de la MÊME exécution.
6. Limitation déclarée du banc (relue en 148) : `non_contingent` NIE les cibles — il confond SIGNE et CONTENU.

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

## Chapitre 7 — Novelty-check littérature (missions 077–148)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123 (14 recherches, 18 vérifications), 126 (6), 128 (0), 129 (19/15), 132 (20/17), 141 (8), 145 (5), 146 (6 recherches, 5 [CLAIM_SUPPORTE]), 147 (3 recherches, 2 [URL_OK], 0 nouvelle [CLAIM_SUPPORTE]), **148 (17 recherches Tavily, 16 vérifications, 0 échec ; 3 [CLAIM_SUPPORTE] sur le candidat retenu, 1 [URL_NON_CONFIRMEE] écartée)**. [CLAIM_SUPPORTE] (cœur) : Zenke, Poole & Ganguli 2017 (arXiv:1703.04200 / PMLR v70) ; arXiv:2111.11964 ; van de Ven et al. 2020 (Nature Comm. 11:4069) ; Sarfraz et al. 2022 (arXiv:2206.04016) ; **Teaching AI to Remember (arXiv:2509.00047) ; CLeWI (arXiv:2404.04002)** ; plus les sources d'instrumentation des ch. 7–8 (OpenBLAS #742/#103/#2786 et USAGE.md ; openblasctl ; threadpoolctl ; Demmel & Nguyen EECS-2016-121 ; arXiv:2408.05148 ; PyTorch `notes/randomness` ; GX ; pandera ; ISTQB CTAL-TA §1.3.4 ; NSAI 2025 Fig. 5 n=363 ; arXiv:2204.07610 ; Gundersen, Gil & Aha ; Mackie 1965 ; arXiv:2601.18477 ; arXiv:2302.12691 ; MLflow ; CEUR-WS Vol-4065 ; AI-Researcher ; akiva-ai/toolkit-data-contracts ; arXiv:2310.17813 ; arXiv:2608.01624 ; Sharma WACV 2024 ; Tirer & Bruna ICML 2023 ; Wikipedia « Pruning (ANN) » ; arXiv:2002.12543 ; PMC3082144 ; PubMed 37720327). [URL_OK] NON CITABLES (ajouts 148 inclus) : CLeWI supplemental CVPRW 2024, CLeWI PDF arXiv:2404.04002v1, SYNERgy arXiv:2206.04016v1, SYNERgy PDF PMLR v199, mémoire de master Groningen (SI vs ER « matched on accuracy »), PMC6944509 (SI), arXiv:2608.16141 (representational drift), arXiv:1902.10486 (Tiny Episodic Memories), Zenke 2017 PDF Stanford, Sarfraz 2022 abstract, Ito et al. PMLR v267, Nature s41586-025-09992-y, Nature s41586-023-06734-w, arXiv:2606.25971, arXiv:2611.39686, arXiv:2611.08452, arXiv:2609.37315. [URL_NON_CONFIRMEE] écartées : SMAC MDPI (403), PDF istqb.org (403), PDF Mackie 123philosophy (403), Health Psychology Review 2024 (403), TechRxiv 177155769 (403), van de Ven/Tuytelaars scispace (403), **A-GEM Chaudhry 2019 scispace (403 en 148)**.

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
27. (146, R175) **Trois statuts séparés pour un candidat « A vs B »** — (1) PRINCIPE SI : ÉTABLI (Zenke 2017 ; arXiv:2111.11964) ; (2) COMPARAISON A-vs-B : partiellement établie à grande échelle (van de Ven 2020 : BIR surpasse EWC/SI/LwF en Task-IL) mais budget mémoire NON apparié en scalaires d'état (rejeu génératif) ; (3) COMPARAISON APPARIÉE EN SCALAIRES D'ÉTAT sur petit banc contrôlé : NON ÉTABLIE (Sarfraz 2022 apparie un buffer de taille fixe 200/500/1000).
28. (146) Le seul SENS de l'effet n'est pas revendicable (établi depuis 2017) ; la revendication porte sur COÛT / CONDITIONS / GRANULARITÉ / INTERACTION.
29. (146) L'étude van de Ven/Tuytelaars posant la condition d'appariement reste [URL_NON_CONFIRMEE] (403) — piste, pas preuve.
30. (147) Les deux sources de cadrage de la 147 ont été re-vérifiées mais NON relues intégralement ; aucune source nouvelle : le novelty-check de la 147 n'a pas progressé.
31. (148) **Le novelty-check de la 149 progresse jusqu'à un statut « NON ÉTABLI » avec réserves.** Trois [CLAIM_SUPPORTE] : Zenke 2017 (principe SI) ; Teaching AI to Remember 2025 (arXiv:2509.00047 : compare rejeu interne et SI, BIR+SI vs sans, cite van de Ven 2020 Fig. 6c) ; CLeWI (arXiv:2404.04002 : apparie explicitement l'empreinte mémoire ER↔poids, « same memory footprint »). ÉTABLI : l'appariement de budget mémoire existe, mais en images stockées (CLeWI), en exemples de buffer (A-GEM, TEM) ou en buffer de taille fixe (SYNERgy) — JAMAIS en scalaires d'état comptés des deux côtés. OUVERT : la comparaison appariée en scalaires d'état sur petit banc contrôlé, avec contrôle d'importance permutée. RÉSERVES : A-GEM (403) et TEM (arXiv:1902.10486) NON LUES, CLeWI et SYNERgy lues PARTIELLEMENT (extraits) ⇒ nouveauté CONDITIONNELLE aux pistes non lues.
32. (148) **La dérive représentationnelle cadre le trade-off protection/plasticité** : arXiv:2608.16141 établit que renforcer l'ancre de tâche 1 réduit la dérive représentationnelle et préserve la précision de tâche 1, mais réduit la précision d'apprentissage avant (forward). Le SENS est documenté ; la 149 ne peut revendiquer que coût/conditions/granularité à budget apparié. [URL_OK], lecture intégrale non faite.
33. (148) **La granularité licite du banc 149 est bornée** : PMC6944509 (SI, Zenke/Ganguli) pose que des synapses purement scalaires souffrent d'oubli catastrophique et que SI repose sur un état synaptique de dimension supérieure ⇒ un SI à 2–3 scalaires/poids est un modèle MINIMAL dont un résultat négatif ne réfuterait pas SI à l'échelle. [URL_OK], extrait lu seulement.
34. (148) **Précédent d'appariement sur un autre axe** : mémoire de master Groningen posant la comparaison SI vs experience replay « matched on mean accuracy » avec mesure du mouvement du code caché ⇒ l'appariement existe sur d'autres axes (accuracy), pas sur le budget de scalaires d'état. [URL_OK], non lue intégralement.

## Chapitre 8 — Banc de vérificateur de livrable (missions 123–139)

**Structure et fonctionnement.** Vérificateur indexé par trois modes de défaillance (exp 278), puis banc de résolution de chemin (exp 282) ; lecture d'artefacts gelés par les outils du forum.

**Propriétés testées et résultats.**
1. « Le nom de colonne existe » comme nouveauté — RÉFUTÉ (GX, pandera) ⇒ recadrage avant run.
2. Détection par mode dans 278 — NON TESTÉ : `n_experiences_vues` incrémenté avant la lecture (R133), mode hors du chemin de calcul (R132) ; taux 0,0.
3. Contraste de racine dans 282 — RÉFUTÉ : boucle `for racine in RACINES` sans argument, `chemin_tente` depuis identifiants codés en dur (R139).
4. Cause de l'échec de 278 — NON TRANCHÉE (ni résolution, ni absence, ni isolement de montage).
5. Fil instrumentation (278–292) — CLOS (mission 146) : expériences instrumentales, aucun acquis de fond ; pas reproposable sans argument nouveau.

## Chapitre 9 — Fil « dose / collapse » sur banc à sonde réentraînée (missions 114–118, 145)

**Structure et fonctionnement.** Banc tanh 6→2 à quatre blocs porteurs (W1, b1, W2, b2), sonde réentraînée hors échantillon, perturbation δ de norme appariée par bloc, abscisse `delta/‖poids_pre[bloc]‖`.

**Propriétés testées et résultats.**
1. Sonde fonctionnelle bat son plancher — VALIDÉ (266) ; perte identique pour les quatre blocs à dose fixée — RÉFUTÉ comme discrimination (résultat NÉGATIF propre).
2. À norme RELATIVE égale, la perte suit le bloc — RÉFUTÉ (268) : c'est l'échelle du bloc qui organise la perte.
3. Collapse en abscisse relative — NON CONCLUANT (270/271) : critère a priori < 0,05 échoué, aucun critère de réfutation, deux courbes plates par construction, abscisse ≡ fraction par construction.
4. `delta_norm_abs` constant à travers graines dans 270 — VALIDÉ : normalisation déterministe, non testante ; fil clos sur ce point (exp 272, VALID, restreint à W1 ; W2 non testé).
5. Loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc — NON TRANCHÉE par la littérature (mission 145, prop. 25 du ch. 7).

## Chapitre 10 — Importance paramétrique vs rejeu contingent à budget d'état apparié (missions 146–148)

**Structure et fonctionnement.** Proposition désignée en 146, soumise en 147 et **restée NON TESTÉE**, reprise en proposition 149 par la mission 148 (désignation, quota 0). Contrat : six bras — `importance` (type SI), `importance_permutee` (mêmes valeurs, appariement poids↔importance cassé, somme préservée), `rejeu_apparie` (rejeu contingent à budget de scalaires d'état apparié, porteur de la comparaison), `rejeu_etalon` (configuration de 228, étalonnage seul), `no_replay`, `gele` (plafond, non porteur d'hypothèse) — sur le banc tanh 6→2 à quatre blocs porteurs ; invariants I1 (budget apparié compté et émis, `n_scalaires_etat__<bras>`), I1bis (règle de comptage chiffrée AU CONTRAT avant exécution), I1ter (deux bras de rejeu, aucun cumul de rôles), I2 (moment de mesure), I3 (étalonnage `rejeu_etalon` reproduit le sens de 228), I4 (pénalité quadratique pondérée, pas de gel top-k ; contrôle permuté), I5 (≥ 8 graines, init par graine, TOST à SESOI a priori, unité = graine), I6 (tout verdict clôt le fil ; plan B = consolidation des EXPERIMENT_VALID), I7 (deux conclusions séparées : protection et équivalence).

**Propriétés testées et résultats.**
1. Le principe de l'importance paramétrique — ÉTABLI hors labo [CLAIM_SUPPORTE, Zenke 2017 ; arXiv:2111.11964] ; non remesuré en 147 ni 148.
2. La comparaison SI vs rejeu — PARTIELLEMENT ÉTABLIE hors labo (van de Ven 2020), budget NON apparié.
3. La comparaison appariée en scalaires d'état sur banc contrôlé — NON TESTÉE : 147 soumise sans expérience valide ; 149 désignée en 148, non exécutée.
4. Le contrôle d'importance permutée comme garde de puissance — NON TESTÉ.
5. Estimation de coût SI (≈ 2 scalaires/poids, ≈ 28 sur W1) — [ESTIMATION] non sourcée, renvoyée au chiffrage I1bis ; toujours non chiffrée (aucun contrat exécuté).
6. Vigilance de formulation : écrire « budget apparié ENTRE les trois bras comparés », jamais « budget apparié » global.
7. Danger de rédaction observé en 147 : l'hypothèse 317 présentée comme confirmée/réfutée sans expérience VALIDÉE — motif exact du REJECT (`claims_experimentales`). Règle : **aucune hypothèse n'est confirmée ou réfutée tant qu'aucune expérience EXPERIMENT_VALID n'est enregistrée** ; une proposition soumise non exécutée ne produit que NON_TESTEE.
8. R176 (née du code exécuté de 293 en 147) : dans un banc à pénalité quadratique ancrée, l'ancre doit être une COPIE PROFONDE (`W1 = [[v for v in row] for row in W]`) ; `W1 = W` rendrait la pénalité identiquement nulle. Vérification sur `_candidat.py` (code exécuté), jamais sur le script de banc.
9. Expérience 293 — INVALIDE_METHODOLOGIQUEMENT (registre) : motif = identité d'objet (copie locale mutée au lieu de l'objet enregistré), attrapé par le vérificateur `apprentissage_reel` ; aucun contrôle chiffré ne l'aurait détecté sans être placé sur le bon objet. Aucune valeur de 293 n'est citable.
10. (148) **Question J tranchée — option (b) REJETÉE** sur deux prémisses vérifiables : (i) elle re-mesure un effet déjà porté par 228 EXPERIMENT_VALID ⇒ interdite par I2 ; (ii) la limitation déclarée du banc « `non_contingent` = cibles niées » confond SIGNE et CONTENU. Conséquence : comparaison à budget apparié contre le rejeu contingent, pas contre le non_contingent.
11. (148) **Question K tranchée — l'ancre d'étalonnage ne peut être ni `conv_phase1` ni une constante** : `conv_phase1` est invariante par bras (ch. 2 prop. 5) ⇒ critère à pouvoir discriminant nul. Ancre retenue : `old_mse` du témoin `no_replay` de la même exécution.
12. (148) **Question L tranchée — la nouveauté de la 149 est bornée au statut « NON ÉTABLI »** : l'appariement en scalaires d'état comptés des deux côtés n'est établi par aucune source lue ; la revendication porte sur le coût/les conditions/la granularité, jamais sur le sens de l'effet (ch. 7 prop. 31–34).
13. (148) La proposition 149 **anticipe honnêtement une NON_CONCLUANTE** : puissance faible, borne ±10 % déclarée comme CONVENTION (non comme SESOI sourcé), k=5 ; elle embarque un invariant anti-entonnoir. Aucune expérience exécutée en 148 : aucune valeur n'est citable.

## Chapitre 11 — Bancs historiques recherche-ia (protocoles A2/B/C/E/F)

**Structure et fonctionnement.** Protocoles hérités du catalogue Codex, non réinstrumentés depuis les missions ≤ 113.

**Propriétés testées et résultats.**
1. Protocoles A2/B/C/E/F — NON TESTÉS.
2. L06/L07 — NON AUDITÉES, non citables.
3. RigL, Kalman/RLS, SI (hors ch. 10) — littérature seulement, aucune mesure labo.

## Chapitre 12 — Tenue du registre et couverture des preuves (missions 123–148)

**Structure et fonctionnement.** Contrôle transversal, à chaque session, de la cohérence entre ce que le registre déclare (statut de validité, expériences existantes) et ce que les contributions affirment ; mesure du déficit de couverture (expériences EXPERIMENT_VALID ni relues ni écartées).

**Propriétés testées et résultats.**
1. Hypothèse 317 présentée comme confirmée/réfutée sans expérience VALIDÉE — INVALIDE_METHODOLOGIQUEMENT (147, gate `claims_experimentales` = REJECTED).
2. Expérience 228 déclarée invalide par la Critique et le Concepteur alors que le registre la porte EXPERIMENT_VALID — STATUT PÉRIMÉ, toujours non corrigé (signalé en 146, 147 et de nouveau 3× en 148 ; 228 est la preuve du résultat central du ch. 2 et l'ancre d'étalonnage de la 149).
3. Expérience 293 — INVALIDE_METHODOLOGIQUEMENT au registre (identité d'objet, ch. 10 prop. 9) ; aucune valeur citable.
4. Couverture des preuves — DÉGRADÉE, non résorbée : **59 expériences valides ni relues ni écartées en 148** (66–70, 72–75, 79–81, 112, 113, 212, 213, 217, 219, 223, 234, 235, 237–241, 243, 244, 247, 249–251, 255, 257, 260–262, 264–266, 268, 270–274, 276–278, 280–284, 286, 287, 289, 291, 292), contre 59 en 147, 60 en 146, 52 en 129, 49 en 128. Le gate passe ce point en N_A ; le déficit ne se résorbe pas.
5. Cadre de session 148 — modèle canonique PASS (source : template), dérive DRIFT_NONE, 24 verdicts MODEL_OK, aucun incident, 9 décisions P1 toutes SOUTENUE (la dernière compte : SOUTENUE) ; la dégradation du cadre de 147 (modèle canonique invalide, arbitre LLM indisponible) n'est PAS reproduite. Réserve de l'arbitre : la contribution de la Critique a été tronquée en pleine correction « M » — les amendements M–O annoncés comme conditions d'entrée de la 149 ne sont pas tous disponibles dans le flux, à vérifier avant lancement.
