# Synthèse technique — acquis (labo)

> Superviseur. Mis à jour en 167. Chapitres anciens en forme brève (valeurs détaillées dans les rapports archivés et le dossier de preuves) ; détail pour les chapitres actifs.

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

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1`. Étendu en 149 (14 paramètres, bras `importance`/`importance_permutee`, `n_scalaires_etat__<bras>`). Aucune structure temporelle (délai, trace) — revérifié en 151, 152, 158, 166, 167.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0,000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5, identiquement pour les quatre bras) ⇒ ancre ancrée dessus = pouvoir discriminant NUL ; seule ancre discriminante ET appariée : `old_mse` du `no_replay` de la MÊME exécution.
5. (149, R179) Gradient de rejeu à coefficient beta FIXE (0,05) face à LR_NEW non normalisé : égalité de pas non garantie par construction.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable sans acquisition de tâche 2 appariée.
7. (150→167) Les bras de 295 diffèrent structurellement par le pas effectif appliqué aux poids, à TOUTE valeur de a ⇒ tout écart inter-bras (« importance » 1,32–1,85 contre `no_replay` 2,91–3,47 à a = 0,5) est DESCRIPTIF, non causal — NON INTERPRÉTABLE.
8. (151/152/167) Le banc n'a AUCUNE structure temporelle trace/déclencheur ⇒ il ne peut ni soutenir ni réfuter un découplage trace/déclencheur ; code nouveau requis — NON TESTÉ.
9. (166) Le témoin `gele` de 305 n'exécute AUCUN pas de phase 2, les autres 200 ⇒ `gele` est un témoin INVALIDE pour toute question exigeant une acquisition T2 appariée ; alternatives (`no_replay`, ou `gele` à phase 2 neutralisée à pas égaux) — NON TRANCHÉ.
10. (167, R199) Un bras « mécanisme » dont la structure d'état est allouée, remplie et comptée mais JAMAIS RELUE dans la boucle de mise à jour des poids n'est pas un bras mécanisme : c'est un témoin déguisé — RÈGLE DE DESIGN.
11. (167) Sur le fil composition, AUCUNE expérience n'est simultanément (a) EXPERIMENT_VALID, (b) à canal de mécanisme actif attesté, (c) avec témoin déclaré au registre : chacune échoue sur au moins une composante, avec un motif nommé.
12. (167, R200) Une métrique « rendue » n'est pas une métrique DÉRIVÉE de l'objet effectivement itéré : vérifier la dérivation dans le code exécuté, jamais la seule présence de la clé.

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
3. L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS ; RigL, Kalman/RLS, SI — littérature seulement.

## Chapitre 6 — Banc 240 : plan factoriel support × règle de cible (mission 084)

**Structure et fonctionnement.** Banc tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, témoins `gele`, `no_replay`, `nul_recalculee` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et cible — RÉFUTÉ : deux cellules par support sont des doublons ; `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines).
2. À support nul seule W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation — RÉFUTÉ ; érosion `iid|courante` — RÉFUTÉ.
3. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ (R90) ; `ops_rule` coût — RÉFUTÉ (constant = 8, non rendu) ; quatre blocs instrumentés — RÉFUTÉ.
4. `atol_nul_recalculee` (≈44,8) falsifiable — RÉFUTÉ (max `old_mse` 8,77 ; R91) ; classement des règles stable entre graines — RÉFUTÉ.
5. `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85) ; P1 de 084 NON_CONCLUANTE.

## Chapitre 7 — Novelty-check littérature (missions 077–167)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123, 129, 132, 146, 148, 149, 150, 151, 152, 158, 166, 167 (13 recherches Tavily, 17 vérifications, 0 échec). [CLAIM_SUPPORTE] cœur : Zenke 2017 (PMLR v70) ; arXiv:2111.11964 ; van de Ven 2020 ; Sarfraz 2022 (arXiv:2206.04016, PMLR v199) ; van de Ven & Tolias (arXiv:1904.07734) ; CompCL (arXiv:2609.06986) ; arXiv:2509.00047 ; CLeWI ; arXiv:2602.20796 ; arXiv:2509.08255 ; Tang CVPR 2021 ; Gerstner 2018 ; Sutton & Barto ch. 7 ; Frey & Morris 1997 ; Singh & Sutton 1996 ; Sutton 1999 ; Shouval & Kirkwood 2025 ; arXiv:2506.14598 ; 167 : Kumaran-Hassabis-McClelland 2016 (TiCS 20(7):512-534) ; Rolnick et al. 2019 (NeurIPS) ; arXiv:2405.16922. [URL_OK] NON CITABLES : TEM 1902.10486, CLeWI supplemental, SYNERgy PDF, arXiv:2608.16141, Zenke PDF, Ito PMLR v267, Nature s41586-025-09992-y, s41586-023-06734-w, arXiv:2606.25971/2611.39686/2611.08452/2609.37315 ; 150 : FOM-UL, FRAG, Function Vectors, Surgical Fine-Tuning, KeepLoRA++ ; 152 : Fusi-Drew-Abbott 2005/2007, Bittner 2017, PDF ICLR 2026, EmergentMind, Wixted & Ebbesen 1997, ncomms2250, s41598-022-22430-7 ; 158 : miroirs Singh & Sutton, True Online TD(λ), COSYNE 2007, PMC2525933, PMC9170679, FracTrace, Dual-Timescale Eligibility Traces ; 167 : SYNERgy (proceedings.mlr.press/v199/sarfraz22a.html, arXiv:2206.04016), PMC6944509, aclanthology 2026.findings-emnlp.1299, alphaxiv 1703.04200, preprints.org 202607.0555, mbrenndoerfer.com — déclarés non lus, non utilisés comme preuve. [URL_NON_CONFIRMEE] (403) : SMAC MDPI, istqb.org, Mackie, Health Psychology Review 2024, TechRxiv 177155769, scispace, OpenReview Weight Decay/µP ; « Synaptic tagging… » (Learning & Memory 18(1):58).

**Propriétés testées et résultats.**
1. (077) Pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer) ; borne de dose du contenu nul — NON CONCLUANT (403, R75). Candidats (a)/(b) — RÉFUTÉS ; (d) recadré — RETENU.
2. (081/084) Cible soft > dure — ÉTABLI (Hinton) ; « les méthodes documentées gèlent les cibles » — RÉFUTÉ ; « dose → protection » reproposable pour le SENS — RÉFUTÉ.
3. (086/087) Oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — OUVERTE.
4. (089/090/093) profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; « grand delta ⇒ grand oubli » — RÉFUTÉ (OGD) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence).
5. (098/103) Localisation par distance de poids = état de l'art, pas une mesure fonctionnelle — ÉTABLI ; localisation unique et stable — RÉFUTÉ.
6. (109/116) TOST bornes a priori — ÉTABLI (Lakens) ; TOST sur échantillons traités comme indépendants = PSEUDO-RÉPLICATION, unité = la graine — RÈGLE DE DESIGN.
7. (113/114/115) Sonde de décodabilité = instrument EXISTANT ; sonde interprétée CONTRE une tâche de contrôle — ÉTABLI (Hewitt & Liang).
8. (123/126/128) Testing métamorphique = champ établi ; « le nom de métrique existe » DÉJÀ COUVERT (GX, pandera) ; volet « pipelines de données » NON CHERCHÉ.
9. (129) Attribuer une cause à un échec de lecture d'artefact est DOCUMENTÉ (NSAI 2025 ; arXiv:2204.07610) ; problème d'ORACLE (ISTQB) ; verdict en SUFFISANCE, jamais en unicité de cause (INUS, Mackie 1965).
10. (132) L'audit d'expériences ML est ÉTABLI (arXiv:2601.18477) ; l'audit de la LISIBILITÉ d'un registre auto-attesté n'est PAS tranché — NÉGATIF BORNÉ.
11. (141) Le non-déterminisme FP multithread est ÉTABLI et hors périmètre ; seule l'OBSERVABILITÉ et l'ATTRIBUTION sont revendicables.
12. (145) La loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc n'est PAS tranchée ; le tiers « saliency / échelle d'entrée » reste NON ÉTABLI.
13. (146, R175) PRINCIPE SI ÉTABLI (Zenke 2017 ; 2111.11964) ; COMPARAISON partielle à grande échelle (van de Ven 2020) mais budget mémoire NON apparié en scalaires d'état ; COMPARAISON APPARIÉE sur petit banc contrôlé NON ÉTABLIE (Sarfraz 2022). Le SENS n'est pas revendicable.
14. (148) L'appariement de budget mémoire existe en images stockées (CLeWI), en exemples de buffer (A-GEM, TEM) ou en buffer fixe (SYNERgy) — JAMAIS en scalaires d'état comptés des deux côtés ; 2608.16141 établit déjà le SENS du trade-off.
15. (149) La relation budget→rétention n'est ni linéaire ni monotone aux très petits budgets (TEM) — NON CITABLE.
16. (150) La magnitude de mise à jour comme variable causale de l'oubli est ÉTABLIE (arXiv:2602.20796) ⇒ « la magnitude pilote l'oubli » n'est plus revendicable ; restent GRANULARITÉ et INTERACTION. La magnitude RELATIVE par paramètre est déjà un prédicteur d'induction d'oubli (arXiv:2509.08255).
17. (150) La manipulation par COMPOSANT/COUCHE est un axe VIVANT en 2026 (FOM-UL ; FRAG ; Function Vectors ; Surgical Fine-Tuning ; KeepLoRA++) — [URL_OK], bornes de périmètre, non preuves.
18. (151) Cadre « trois facteurs » ÉTABLI et citable : la co-activation pré/post pose une TRACE d'éligibilité transitoire ; le poids ne change qu'à l'arrivée du troisième facteur — Gerstner et al. 2018. Trace vs déclencheur, dépendance au DÉLAI : Sutton & Barto ch. 7. Marquage synaptique ÉTABLI biologiquement — Frey & Morris 1997.
19. (151/152) Le découplage trace/déclencheur n'est PAS une nouveauté théorique ; seule reste ouverte sa TRANSPOSITION à un banc scalaire à budget d'état compté — NON TESTÉ.
20. (152) « La forme de la trace compte » est ÉTABLI depuis 1996 : replacing ≠ accumulating — Singh & Sutton 1996 ; comparaison documentée par Sutton 1999. Revue VIVANTE en 2025 : Shouval & Kirkwood 2025. Formes concurrentes : Fusi, Drew & Abbott 2005/2007. Constantes dendritiques : τrise = 101,5 ± 21,1 ms, τdecay = 454,8 ± 76,8 ms (Bittner et al. 2017).
21. (152) Deux incohérences factuelles internes au livrable relevées par l'arbitre : comptage des sources (« huit » vs « dix ») et statut de lecture de Singh & Sutton 1996 — NON RÉSOLUES en 152, toujours ouvertes en 158, 166, 167.
22. (158) La comparaison de FORMES de trace à délai arbitraire est DÉJÀ PUBLIÉE (arXiv:2506.14598 ; ICLR 2026) ⇒ le front « forme × délai » n'est plus revendicable ; seule reste ouverte la TRANSPOSITION APPARIÉE.
23. (158) Le PRINCIPE replacing vs accumulating est tranché (Singh & Sutton 1996, [CLAIM_SUPPORTE]) : « tester le sens de l'effet » est interdit à toute proposition future. Statut de lecture INCOHÉRENT dans le dossier — À CORRIGER.
24. (158) Le cadre « tagging synaptique / récompense distale » (Learning & Memory 18(1):58) est [URL_NON_CONFIRMEE] (HTTP 403) : non citable comme preuve, sert seulement au cadrage.
25. (166) La COMPOSITION rejeu × consolidation synaptique est PUBLIÉE (Sarfraz et al. 2022) avec buffer à taille fixe — mais le budget n'est pas compté en scalaires d'état des deux côtés et aucun écart à l'additivité à budget apparié n'y est rapporté. Le CLASSEMENT des mécanismes dépend du scénario et du budget (van de Ven & Tolias). Revendicable : l'INTERACTION appariée sur ce banc, rien de plus.
26. (166) La mesure d'INTERACTION entre mécanismes de CL est déjà publiée dans un plan factoriel (CompCL, arXiv:2609.06986) ⇒ la non-additivité en soi n'est pas un fait neuf ; la borne du labo reste l'appariement en scalaires d'état des deux côtés.
27. (167) La composition rejeu × consolidation est établie comme PRINCIPE (SYNERgy [URL_OK] ; Kumaran-Hassabis-McClelland 2016 [CLAIM_SUPPORTE]) et le rejeu comme mécanisme de CL est établi (Rolnick et al. 2019, [CLAIM_SUPPORTE]) ; le budget d'état apparié en scalaires des deux côtés reste NON ÉTABLI — seule revendication recevable.
28. (167) La théorie de la consolidation synaptique est un champ de revue actif (arXiv:2405.16922, [CLAIM_SUPPORTE]) ; SI est défini par construction avec un nombre FIXE de scalaires par paramètre (Zenke et al. 2017, [CLAIM_SUPPORTE]) ⇒ le budget d'état de SI est calculable a priori — condition de l'appariement, non variable libre.
29. (167) Les sources non lues (aclanthology 2026.findings-emnlp.1299, PMC6944509) ont été déclarées [URL_OK] et NON utilisées comme preuve — conforme à I2.

## Chapitre 8 — Règles méthodologiques du laboratoire (R90–R200)

**Structure et fonctionnement.** Recueil des règles tirées des échecs instrumentaux, applicables à toute soumission future.

**Propriétés testées et résultats.**
1. R90/R91, R114/R116/R118/R121/R122, R137/R138/R139, R160/R167, R169, R176 : métriques de coût constantes et tolérances infalsifiables ne mesurent rien ; préconditions mécaniques au contrat ; walks sans argument = zéros triviaux ; appariement nom-déclaré↔nom-écrit à l'ÉMISSION ; métrique jamais mesurée ⇒ expérience invalide ; ancre d'une pénalité quadratique = copie PROFONDE — RÈGLES.
2. R178/R179 : un écart de rétention n'est interprétable qu'à acquisition T2 appariée et à pas effectif égal — RÈGLE DE DESIGN.
3. R189/R190/R192 : nom EXACT de la métrique écrite ; état mis à jour EN PLACE ≠ « jamais modifié » ; un refus de contrat ne consomme pas de quota — RÈGLE.
4. R191 : la mesure de rétention lit l'état tel qu'il sort de la phase précédente — RÈGLE.
5. R193/R194 : vérifier d'abord la signature PAR GRAINE et l'appariement des budgets avant tout agrégat — RÈGLE.
6. R195/R196 : un invariant imposé par construction rend sa métrique condition de VALIDATION, pas résultat — RÈGLE.
7. R197/R198 : ne jamais citer un statut d'inventaire de mémoire ; métrique absente de l'inventaire ≠ absente de metrics.json — RÈGLE.
8. R199 (167) : un état alloué, rempli et compté mais jamais RELU dans la boucle de mise à jour des poids est un témoin déguisé — RÈGLE.
9. R200 (167) : vérifier dans le code exécuté que la métrique est DÉRIVÉE de l'objet effectivement itéré — RÈGLE.

## Chapitre 9 — Bancs d'analyse par bloc (244, 245, 250, 266, 268, 270, 271, 276)

**Structure et fonctionnement.** Bancs à doses appariées et sondes fonctionnelles hors échantillon.

**Propriétés testées et résultats.**
1. 266 (VALID, 114) : sonde fonctionnelle bat son plancher, résultat NÉGATIF propre (accuracy identique pour les quatre blocs porteurs, graine 0, eps = 0,1 : W1 0,974026 / b1 0,970779 / W2 0,964286 / b2 0,964286) — VALIDÉ.
2. 268 (VALID, 115) : à norme RELATIVE égale, la norme ABSOLUE du delta varie d'un facteur ~7 entre blocs et la perte ne suit pas le bloc ; c'est l'échelle du bloc qui organise la perte — VALIDÉ.
3. 270/271 (VALID, 117) : critère a priori < 0,05 ÉCHOUE (écarts appariés W1/W2 à f = 0,5 : 0,0139 / 0,0510 / 0,0110 / 0,0576 / 0,0577) ; deux courbes plates par construction ; poids initiaux tirés une seule fois ⇒ abscisse = fraction (tautologie) — RÉFUTÉ comme test du collapse.
4. 245 (INVALID, 090) : deltas ancrés sur l'init ; 244 (VALID) hors question — NON CONCLUANT.
5. 250 (VALID, 096) : 20 graines ; 276 (VALID) avec métrique décisive hors fenêtre ⇒ un statut VALID n'atteste pas que les métriques décisives ont été confrontées — VALIDÉ (constat d'instrument).

## Chapitre 10 — Banc d'importance paramétrique (295) et banc composition (305, 306)

**Structure et fonctionnement.** 295 : 14 paramètres, six bras (`gele`, `no_replay`, `contingent`, `non_contingent`, `importance`, `importance_permutee`), deux valeurs de a. 305 : 12 graines, a ∈ {0,0 ; 0,5}, bras `contingent`, `rejeu_kv`, `gele`, `kv_seule`, `no_replay` ; métriques `beta_effectif`, `lambda_utilise`, `norme_rejeu_mesuree`, `new_mse_brut`, `conv_phase1`, `n_scalaires_etat__gele`. 306 : banc composition rejeu × importance.

**Propriétés testées et résultats.**
1. 295 — EXPERIMENT_VALID (50 enreg., 5 graines) mais NON INTERPRÉTABLE (R178/R179) : aucun chiffre citable comme effet — NON CONCLUANT.
2. 305 — EXPERIMENT_VALID (120 enreg., 12 graines) mais témoins « — » au registre ⇒ aucun contraste opposable — NON CONCLUANT.
3. 305 — `contingent` et `rejeu_kv` rendent des valeurs identiques à la sixième décimale (`0.050000`/`0.001392` à a = 0,0 ; `0.050000`/`0.008578` à a = 0,5) ; `gele`, `kv_seule`, `no_replay` à 0.000000 aux deux valeurs de a — CONSTAT TECHNIQUE, pas un effet.
4. 305 — `norme_rejeu_mesuree` n'est pas fonction du bras mais de `a` seul ; `beta_effectif` ne prend que deux valeurs (0,05 / 0) ⇒ le diagnostic de 305 n'a AUCUN canal pour l'importance — CANAL INERTE (167, R200).
5. 306 — EXPERIMENT_INVALID, 0 enregistrement, motifs « témoin `no_replay` (bras='no_replay') non exécuté » et « variable `bras` : valeurs ['contingent','importance','compose','no_replay'] déclarées mais non exécutées » — INVALIDE_METHODOLOGIQUEMENT.
6. 296/297 — EXPERIMENT_VALID (40 enreg., 5 graines) mais témoins « — » ⇒ aucun contraste opposable — NON CONCLUANT.
7. 298 — INVALID malgré 25 enreg. (métriques `retention_t1__<forme>` jamais mesurées) ; 299/303/304 — INVALID 0 enreg. ; 302 — VALID 0 enreg. (aucune valeur citable) — INVALIDE_METHODOLOGIQUEMENT.
8. (167) Bilan du fil composition : plusieurs missions de suite sans un seul fait citable sur l'interaction ⇒ I2 (anti-entonnoir) s'applique ; le fil est DÉCLARÉ CLOS et la proposition 168 porte sur l'INSTRUMENT, pas sur l'effet — VERDICT DE SESSION (P1 SOUTENUE).

## Chapitre 11 — Banc de chemin et vérificateur de livrable (278, 282, 290, 293)

**Structure et fonctionnement.** Vérificateur à relations métamorphiques et banc de chemin ; expériences d'instrumentation.

**Propriétés testées et résultats.**
1. 278 (126) : taux de détection 0,0 pour chaque mode ; compteur incrémenté avant la tentative de lecture (R133) ; mode hors du chemin de calcul (R132) — INSTRUMENT RÉFUTÉ.
2. 282 (128) : boucle `for racine in RACINES` exécutée sans argument, `n_entrees_walk = 0` trivial, `chemin_tente` codé en dur ; trois inférences réfutées — NE TRANCHE RIEN.
3. 290 (139) : EXPERIMENT_INVALID (R169) — fil granularité clos par son propre critère.
4. 293 (147) : INVALIDE_METHODOLOGIQUEMENT pour identité d'objet (R176) — aucune valeur citable.

## Chapitre 12 — Désignations de la suite (129–167)

**Structure et fonctionnement.** Missions de désignation : bilan des acquis, novelty-check sourcé, proposition suivante encadrée, décision P1 au format canonique.

**Propriétés testées et résultats.**
1. 129, 146, 148, 151, 152, 167 : P1 SOUTENUE, proposition enregistrée — VALIDÉ.
2. 139, 144 : fil clos par son propre critère (aucun acquis de fond) — VALIDÉ.
3. 147 : LIVRABLE_REJECTED, P1 NON_TESTEE (aucune expérience enregistrée) — NON TESTÉ.
4. 150 : LIVRABLE_HOLD, aucune décision P1 rendue, proposition non enregistrée — NON CONCLUANT.
5. (167) LIVRABLE_OK ; P1 = SOUTENUE (10 décisions au cheminement : 1 NON_CONCLUANTE puis 9 SOUTENUE, dernière rendue par la Critique) ; DRIFT_NONE ; FINAL_GATE tous PASS ; 0 incident ; 77 appels modèles, 13 recherches Tavily, 0 échec ; coût 0,7823 USD ; 66 expériences valides ni relues ni écartées — VALIDÉ (forme), réserve de fond consignée.
6. (167) Réserve d'arbitre de FORME, non bloquante : double titre `###` avant la citation de la question exacte (précédent 160/161 ⇒ risque CANONICAL_MODEL_INVALID au lancement) — À CORRIGER.
7. (167) Réserve de fond : invariant I6 (compteur avant/après correction, écart non nul avant) consignée dans les notes de vérification ; la proposition 168 reste à vérifier sur ce point — OUVERTE.
8. (167) Le gate atteste la FORME et la présence d'une décision ; il ne juge ni la cohérence interne du dossier ni le signe de la décision — RÈGLE D'INTERPRÉTATION.

## Chapitre 13 — Pilotes et bancs historiques (rapports 006–056)

**Structure et fonctionnement.** Premiers bancs du laboratoire (mémoire, projecteurs, lois de mise à jour, LIF) ; détail dans les rapports archivés.

**Propriétés testées et résultats.**
1. Acquis fondateurs repris aux ch. 1, 3 et 4 — VALIDÉ ; protocoles non repris — NON TESTÉ.
2. Aucun résultat de ce corpus n'a été rouvert en 167 — statut inchangé.

## Chapitre 14 — Fil composition rejeu × importance : clôture (mission 167)

**Structure et fonctionnement.** Fil ouvert en 165/166 : composer deux mécanismes certifiés (rejeu contingent, importance paramétrique de type SI) à budget d'état compté des deux côtés et mesurer l'INTERACTION. Bancs : 295 (importance seule), 305 (composition, 12 graines), 306 (composition).

**Propriétés testées et résultats.**
1. Obtenir un bras de mécanisme complet (VALID + canal actif + témoin déclaré) — NON TESTÉ : aucun des trois n'est réuni (inférence vérifiée, convergence indépendante).
2. Mesurer l'INTERACTION rejeu × importance — NON TESTÉ : aucun chiffre interprétable, aucune expérience ne réunit les trois conditions.
3. Le fil a-t-il produit un fait citable en plusieurs missions ? — RÉFUTÉ (aucun) ⇒ I2 s'applique — VERDICT DE CLÔTURE enregistré (P1 SOUTENUE en 167).
4. La proposition 168 doit porter sur l'INSTRUMENT (canal d'importance relu dans la boucle, témoin déclaré, compteur avant/après) — DÉCISION DE SESSION.
5. Reproposer un fil de composition rejeu × importance sans instrument réparé — INTERDIT par le critère de clôture (fil clos).
