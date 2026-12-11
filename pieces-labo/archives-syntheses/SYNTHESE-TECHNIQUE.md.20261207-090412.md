# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–6 : missions ≤ 113 et 084 (forme brève). Ch. 7–14 : missions 077–166. Mis à jour en 166 : ch. 2 (témoin `gele` de 305 invalide, pas désappariés), ch. 7 (novelty-check 166 : Sarfraz 2022, van de Ven & Tolias, CompCL), ch. 8 (R189–R199), ch. 10 (305 relue au code : budget du composé doublé), ch. 12 (désignation 166 : P1 = NON_TESTEE), ch. 14 (nouveau : banc composition rejeu × importance à budget apparié — NON TESTÉ).

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`.

**Propriétés testées et résultats.**
1. Protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026, 037) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; sans_memoire témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion`, grad_norm_ratio ≈1, decorrelation ≈0 — RÉFUTÉS ; λ curseur monotone — RÉFUTÉ (72) ; `mem_access_ops` coût — RÉFUTÉ (12.0 constant).
6. Contraste gele/contingent/non_contingent — VALIDÉ (228) ; régime non saturé — VALIDÉ (073quater).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1`. Étendu en 149 (14 paramètres, bras `importance`/`importance_permutee`, `n_scalaires_etat__<bras>`) ; résultats au ch. 10. Aucune structure temporelle (délai, trace) — revérifié en 151, inchangé en 152, 158 et 166.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5, identiquement pour les quatre bras) ⇒ ancre ancrée dessus = pouvoir discriminant NUL ; seule ancre discriminante ET appariée : `old_mse` du `no_replay` de la MÊME exécution. `non_contingent` NIE les cibles — confond SIGNE et CONTENU.
5. (149, R179) Gradient de rejeu à coefficient beta FIXE (0,05) face à LR_NEW non normalisé : l'égalité de pas n'est pas garantie par construction.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable sans acquisition de tâche 2 appariée.
7. (150/151/152/166) Les bras de 295 diffèrent structurellement par le pas effectif appliqué aux poids, à TOUTE valeur de a ⇒ tout écart inter-bras (« importance » 1,32–1,85 contre `no_replay` 2,91–3,47 à a = 0,5) est DESCRIPTIF, non causal — NON INTERPRÉTABLE.
8. (151/152) Le banc n'a AUCUNE structure temporelle trace/déclencheur ⇒ il ne peut ni soutenir ni réfuter un découplage trace/déclencheur ; code nouveau requis — NON TESTÉ.
9. (166) Le témoin `gele` de 305 n'exécute AUCUN pas de phase 2 (`if bras != "gele"`), les autres 200 ⇒ un contraste `gele` vs bras mécanisé confond MÉCANISME et NOMBRE DE PAS : `gele` est un témoin INVALIDE pour toute question exigeant une acquisition T2 appariée. Alternatives : `no_replay` (état inutilisé) ou `gele` à phase 2 neutralisée à pas égaux — ALTERNATIVE NON TRANCHÉE.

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
1. Le plan 2×3 sépare support et cible — RÉFUTÉ : deux cellules par support sont des doublons ; `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines).
2. À support nul seule W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation — RÉFUTÉ ; érosion `iid|courante` — RÉFUTÉ.
3. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ (R90) ; `ops_rule` coût — RÉFUTÉ (constant = 8, non rendu) ; quatre blocs instrumentés — RÉFUTÉ.
4. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ (max `old_mse` 8.77 ; R91) ; classement des règles stable entre graines — RÉFUTÉ.
5. `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85) ; P1 de 084 NON_CONCLUANTE.

## Chapitre 7 — Novelty-check littérature (missions 077–166)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123 (14 recherches), 129 (19/15), 132 (20/17), 146 (6, 5 [CLAIM_SUPPORTE]), 148 (17/16, 3), 149 (2), 150 (24/15, 2), 151 (9/8, 3), 152 (38 recherches, 30 vérifications), 158 (12 recherches, 15 vérifications), 166 (10 recherches Tavily, 7 vérifications, 0 échec). [CLAIM_SUPPORTE] cœur : Zenke 2017 ; arXiv:2111.11964 ; van de Ven 2020 ; Sarfraz 2022 (arXiv:2206.04016, PMLR v199) ; van de Ven & Tolias (arXiv:1904.07734) ; CompCL (arXiv:2609.06986) ; arXiv:2509.00047 ; CLeWI ; arXiv:2602.20796 ; arXiv:2509.08255 ; Tang et al. CVPR 2021 ; Gerstner et al. 2018 ; Sutton & Barto ch. 7 ; Frey & Morris 1997 ; Singh & Sutton 1996 ; Sutton 1999 ; Shouval & Kirkwood 2025 ; arXiv:2506.14598 (CET, ICLR 2026). [URL_OK] NON CITABLES : TEM 1902.10486, CLeWI supplemental, SYNERgy PDF, mémoire Groningen, PMC6944509, arXiv:2608.16141, Zenke PDF, Sarfraz abstract, Ito PMLR v267, Nature s41586-025-09992-y, s41586-023-06734-w, arXiv:2606.25971/2611.39686/2611.08452/2609.37315 ; 150 : FOM-UL, Not All Components Forget Alike, FRAG, Function Vectors, Surgical Fine-Tuning, KeepLoRA++ ; 152 : Fusi-Drew-Abbott 2005/2007, Bittner 2017, PDF ICLR 2026, EmergentMind, Wixted & Ebbesen 1997, ncomms2250, s41598-022-22430-7 ; 158 : miroirs Singh & Sutton, True Online TD(λ), COSYNE 2007, PMC2525933, PMC9170679, FracTrace, Dual-Timescale Eligibility Traces, Shouval & Kirkwood 2025 (Johns Hopkins). [URL_NON_CONFIRMEE] (403) : SMAC MDPI, istqb.org, Mackie, Health Psychology Review 2024, TechRxiv 177155769, scispace, OpenReview Weight Decay/µP ; « Synaptic tagging, evaluation of memories, and the distal reward problem » (Learning & Memory 18(1):58) ; 166 : miroir HTML arXiv:2206.04016 et miroir alphaxiv arXiv:2609.06986 (non citables hors claim direct).

**Propriétés testées et résultats.**
1. (077) Pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer) ; borne de dose du contenu nul — NON CONCLUANT (403, R75). Candidats (a)/(b) — RÉFUTÉS ; (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
2. (081/084) Cible soft > dure — ÉTABLI (Hinton) ; « les méthodes documentées gèlent les cibles » — RÉFUTÉ ; « dose → protection » reproposable pour le SENS — RÉFUTÉ.
3. (086/087) Oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — OUVERTE.
4. (089/090/093) profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; « grand delta ⇒ grand oubli » — RÉFUTÉ (OGD) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence).
5. (098/103) Localisation par distance de poids = état de l'art, pas une mesure fonctionnelle — ÉTABLI ; localisation unique et stable — RÉFUTÉ.
6. (109/116) TOST bornes a priori — ÉTABLI (Lakens) ; TOST sur échantillons traités comme indépendants = PSEUDO-RÉPLICATION, unité = la graine — RÈGLE DE DESIGN.
7. (113/114/115) Sonde de décodabilité = instrument EXISTANT ; sonde interprétée CONTRE une tâche de contrôle — ÉTABLI (Hewitt & Liang).
8. (123/126/128) Testing métamorphique = champ établi ; « le nom de métrique existe » DÉJÀ COUVERT (GX, pandera) ; volet « pipelines de données » NON CHERCHÉ.
9. (129) Attribuer une cause à un échec de lecture d'artefact est DOCUMENTÉ (NSAI 2025 ; arXiv:2204.07610) ; problème d'ORACLE (ISTQB) ; verdict en SUFFISANCE, jamais en unicité de cause (INUS, Mackie 1965).
10. (132) L'audit d'expériences ML est ÉTABLI (arXiv:2601.18477) ; l'audit de la LISIBILITÉ d'un registre auto-attesté n'est PAS tranché — NÉGATIF BORNÉ ; le contrôle de schéma/nommage est à l'ÉMISSION.
11. (141) Le non-déterminisme FP multithread est ÉTABLI et hors périmètre ; seule l'OBSERVABILITÉ et l'ATTRIBUTION sont revendicables.
12. (145) La loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc n'est PAS tranchée ; le tiers « saliency / échelle d'entrée » reste NON ÉTABLI ; l'analogie LMC porte sur l'interpolation ENTRE deux réseaux.
13. (146, R175) Trois statuts pour « A vs B » : PRINCIPE SI ÉTABLI (Zenke 2017 ; 2111.11964) ; COMPARAISON partielle à grande échelle (van de Ven 2020) mais budget mémoire NON apparié en scalaires d'état ; COMPARAISON APPARIÉE sur petit banc contrôlé NON ÉTABLIE (Sarfraz 2022). Le SENS n'est pas revendicable.
14. (148) L'appariement de budget mémoire existe en images stockées (CLeWI), en exemples de buffer (A-GEM, TEM) ou en buffer fixe (SYNERgy) — JAMAIS en scalaires d'état comptés des deux côtés ; 2608.16141 établit déjà le SENS du trade-off ; PMC6944509 borne la portée d'un SI minimal.
15. (149) La relation budget→rétention n'est ni linéaire ni monotone aux très petits budgets (TEM) — NON CITABLE.
16. (150) La magnitude de mise à jour comme variable causale de l'oubli est ÉTABLIE (arXiv:2602.20796) ⇒ « la magnitude pilote l'oubli » n'est plus revendicable ; restent GRANULARITÉ et INTERACTION. La magnitude RELATIVE par paramètre est déjà un prédicteur d'induction d'oubli (arXiv:2509.08255).
17. (150) La manipulation par COMPOSANT/COUCHE est un axe VIVANT en 2026 (FOM-UL ; FRAG ; Function Vectors ; Surgical Fine-Tuning ; KeepLoRA++) — [URL_OK], bornes de périmètre, non preuves. Aucune source examinée ne manipule ÉCHELLE et CIBLE des blocs en CROISEMENT FACTORIEL à dose appariée sur banc contrôlé à deux tâches : ouverture bornée.
18. (151) Cadre « trois facteurs » ÉTABLI et citable : la co-activation pré/post pose une TRACE d'éligibilité transitoire ; le poids ne change qu'à l'arrivée du troisième facteur (modulation) — Gerstner et al. 2018. Trace vs déclencheur, dépendance au DÉLAI : Sutton & Barto ch. 7. Marquage synaptique ÉTABLI biologiquement — Frey & Morris 1997.
19. (151/152) Le découplage trace/déclencheur n'est PAS une nouveauté théorique ; seule reste ouverte sa TRANSPOSITION à un banc scalaire à budget d'état compté — NON TESTÉ.
20. (152) Le PRINCIPE « la forme de la trace compte » est ÉTABLI depuis 1996 : replacing ≠ accumulating — Singh & Sutton 1996 ; comparaison documentée par Sutton 1999 ⇒ principe non revendicable ; l'ouverture porte seulement sur la transposition APPARIÉE. Cadre de revue VIVANT en 2025 : Shouval & Kirkwood 2025. Formes concurrentes : cascade multi-états Fusi, Drew & Abbott 2005/2007. Constantes dendritiques : τrise = 101,5 ± 21,1 ms, τdecay = 454,8 ± 76,8 ms (Bittner et al. 2017).
21. (152) Deux incohérences factuelles internes au livrable relevées par l'arbitre : comptage des sources (« huit » vs « dix ») et statut de lecture de Singh & Sutton 1996 — NON RÉSOLUES dans la pièce 152 ; toujours ouvertes en 158 et 166.
22. (158) La comparaison de FORMES de trace à délai arbitraire est DÉJÀ PUBLIÉE : « Learning From the Past with Cascading Eligibility Traces » (arXiv:2506.14598 ; ICLR 2026) ⇒ le front « forme × délai » n'est plus revendicable ; seule reste ouverte la TRANSPOSITION APPARIÉE.
23. (158) Le PRINCIPE replacing vs accumulating est tranché (Singh & Sutton 1996, [CLAIM_SUPPORTE]) : « tester le sens de l'effet » est interdit à toute proposition future. Son statut de lecture reste INCOHÉRENT dans le dossier — À CORRIGER.
24. (158) Le cadre « tagging synaptique / récompense distale » (Learning & Memory 18(1):58) est [URL_NON_CONFIRMEE] (HTTP 403) : non citable comme preuve, sert seulement au cadrage.
25. (166) La COMPOSITION rejeu × consolidation synaptique est PUBLIÉE (Sarfraz et al. 2022 : arXiv:2206.04016, PMLR v199) avec buffer à taille fixe — mais le budget n'est pas compté en scalaires d'état des deux côtés et aucun écart à l'additivité à budget apparié n'y est rapporté. Le CLASSEMENT des mécanismes dépend du scénario et du budget (van de Ven & Tolias, arXiv:1904.07734). Revendicable : l'INTERACTION appariée sur ce banc, rien de plus — ni « première composition », ni « rejeu > importance », ni aucun sens d'effet.
26. (166) La mesure d'INTERACTION entre mécanismes de CL est déjà publiée dans un plan factoriel (CompCL, Sarfraz et al., arXiv:2609.06986 : effets principaux ET interactions) ⇒ la non-additivité en soi n'est pas un fait neuf ; la borne du labo reste l'appariement en scalaires d'état des deux côtés.
