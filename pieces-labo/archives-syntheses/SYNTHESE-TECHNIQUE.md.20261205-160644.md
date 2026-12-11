# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–6 : missions ≤ 113 et 084 (forme brève). Ch. 7–12 : missions 077–151. Mis à jour en mission 151 : ch. 2 (non-interprétabilité confirmée ; absence de structure temporelle), ch. 7 (cadre trois-facteurs : 3 [CLAIM_SUPPORTE] trace/déclencheur, 5 [URL_OK] non citables), ch. 8 (format de décision = verrou mécanique ; modèle canonique dégradé), ch. 10 (fil de fond toujours sans chiffre ; hypothèse 322 non testée), ch. 12 (désignation 151 : LIVRABLE_OK, P1 SOUTENUE, proposition 151 enregistrée).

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

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1`. Étendu en 149 (14 paramètres, bras `importance`/`importance_permutee`, `n_scalaires_etat__<bras>`) ; extension et résultats au ch. 10. Aucune structure temporelle (délai, trace) n'existe dans ce banc.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5, identiquement pour les quatre bras) ⇒ ancre ancrée dessus = pouvoir discriminant NUL ; seule ancre discriminante ET appariée : `old_mse` du `no_replay` de la MÊME exécution. `non_contingent` NIE les cibles — confond SIGNE et CONTENU.
5. (149, R179) Gradient de rejeu ajouté avec un coefficient beta FIXE (0,05) alors que la tâche nouvelle s'applique avec LR_NEW=0,05 sans normalisation du pas total (`b[k] -= LR_NEW*gb_new[k] + beta*gb_r[k]`, code de 295) : l'égalité de pas n'est pas garantie par construction.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable si les bras n'ont pas le même niveau d'acquisition de la tâche 2 (cas de 295 à a = 0,0).
7. (150/151) Les bras de 295 diffèrent structurellement par le pas effectif appliqué aux poids, à TOUTE valeur de a ⇒ tout écart inter-bras (« importance » 1,32–1,85 contre `no_replay` 2,91–3,47 à a = 0,5) est DESCRIPTIF, non causal — NON INTERPRÉTABLE. Inchangé en 151 (aucune nouvelle expérience).
8. (151) Le banc n'a AUCUNE structure temporelle trace/déclencheur (aucun paramètre de délai/trace — deux lectures concordantes, Critique t1, Documentaliste t2) ⇒ il ne peut ni soutenir ni réfuter un découplage trace/déclencheur ; code nouveau requis via `soumettre_developpement` — NON TESTÉ.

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

## Chapitre 7 — Novelty-check littérature (missions 077–151)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123 (14 recherches), 129 (19/15), 132 (20/17), 146 (6, 5 [CLAIM_SUPPORTE]), 148 (17/16, 3 [CLAIM_SUPPORTE]), 149 (2), 150 (24 recherches, 15 vérifications, 2 [CLAIM_SUPPORTE]), 151 (9 recherches Tavily, 8 vérifications, 3 nouvelles [CLAIM_SUPPORTE] sur le cadre « trois facteurs », 5 [URL_OK] non citables). [CLAIM_SUPPORTE] (cœur) : Zenke 2017 (arXiv:1703.04200) ; arXiv:2111.11964 ; van de Ven 2020 ; Sarfraz 2022 (arXiv:2206.04016) ; arXiv:2509.00047 ; CLeWI (arXiv:2404.04002) ; arXiv:2602.20796 ; arXiv:2509.08255 ; Tang et al. CVPR 2021 ; Gerstner, Lehmann, Liakoni, Corneil & Brea 2018 (DOI 10.3389/fncir.2018.00053) ; Sutton & Barto ch. 7 ; Frey & Morris 1997 (PMID 9020359) ; plus les sources d'instrumentation du ch. 8. [URL_OK] NON CITABLES (ajouts 149–151) : TEM arXiv:1902.10486, CLeWI supplemental/PDF, SYNERgy PDF, mémoire Groningen, PMC6944509, arXiv:2608.16141, Zenke PDF Stanford, Sarfraz abstract, Ito PMLR v267, Nature s41586-025-09992-y, Nature s41586-023-06734-w, arXiv:2606.25971, 2611.39686, 2611.08452, 2609.37315 ; 150 : FOM-UL (2026.aacl-long.212), Not All Components Forget Alike (2026.findings-emnlp.1583), FRAG (2026.emnlp-main.1956), Function Vectors (ICLR 2025), Surgical Fine-Tuning (2210.11466), KeepLoRA++ (2606.16256v2) ; 151 : Gerstner 2018 URL Frontiers (doublon), Brea/Senn/Pfister/Gerstner 2018 (PMC6079224), Frey & Morris (nature.com/385533a0), Gerstner/Menzel/Brea/Bono 2013 (PMC4717313), Frey & Morris (URL PubMed dupliquée). [URL_NON_CONFIRMEE] écartées (toutes 403) : SMAC MDPI, PDF istqb.org, PDF Mackie, Health Psychology Review 2024, TechRxiv 177155769, van de Ven/Tuytelaars scispace, A-GEM scispace (148), OpenReview Weight Decay/µP (150).

**Propriétés testées et résultats.**
1. Pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer) ; borne de dose du contenu nul — NON CONCLUANT (403, R75).
2. (077) Candidats (a)/(b) — RÉFUTÉS ; candidat (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
3. (081/084) Cible soft > dure — ÉTABLI (Hinton) ; « les méthodes documentées gèlent les cibles » — RÉFUTÉ ; « dose → protection » reproposable pour le SENS — RÉFUTÉ.
4. (086/087) Oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — OUVERTE.
5. (089/090/093) profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; « grand delta ⇒ grand oubli » — RÉFUTÉ (OGD, Farajtabar 2020) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence).
6. (098/103) Localisation par distance de poids = état de l'art, pas une mesure fonctionnelle — ÉTABLI ; localisation unique et stable — RÉFUTÉ.
7. (109/116) TOST bornes a priori — ÉTABLI (Lakens) ; TOST sur échantillons traités comme indépendants = PSEUDO-RÉPLICATION, unité = la graine — RÈGLE DE DESIGN.
8. (113/114/115) Sonde de décodabilité = instrument EXISTANT (Davari ; arXiv:2505.20970) ; sonde interprétée CONTRE une tâche de contrôle — ÉTABLI (Hewitt & Liang).
9. (123/126) Testing métamorphique = champ établi ; « le nom de métrique existe » DÉJÀ COUVERT (GX, pandera) ; (128) volet « pipelines de données » NON CHERCHÉ.
10. (129) Attribuer une cause à un échec de lecture d'artefact est DOCUMENTÉ (NSAI 2025 ; arXiv:2204.07610) ; « la lecture a-t-elle réussi ? » = problème d'ORACLE (ISTQB) ; verdict en SUFFISANCE, jamais en unicité de cause (INUS, Mackie 1965).
11. (132) L'audit d'expériences ML est ÉTABLI (arXiv:2601.18477) ; l'audit de la LISIBILITÉ d'un registre auto-attesté n'est PAS tranché — NÉGATIF BORNÉ ; le contrôle de schéma/nommage est à l'ÉMISSION.
12. (141) Le non-déterminisme FP multithread est ÉTABLI et hors périmètre ; seule l'OBSERVABILITÉ et l'ATTRIBUTION sont revendicables ; `threads=1` NÉCESSAIRE PLAUSIBLE, non suffisante ; `GEMM_MULTITHREAD_THRESHOLD` non homogène ; `threadpool_info()` rapporte l'état COURANT du pool.
13. (145) La loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc n'est PAS tranchée par la littérature lue (2608.01624 ; Sharma WACV 2024 ; Tirer & Bruna ICML 2023 ; 2310.17813) ; le tiers « saliency / échelle d'entrée » reste NON ÉTABLI ; l'analogie LMC (Ito et al.) porte sur l'interpolation ENTRE deux réseaux — régime disjoint.
14. (146, R175) Trois statuts pour « A vs B » : (1) PRINCIPE SI ÉTABLI (Zenke 2017 ; 2111.11964) ; (2) COMPARAISON partiellement établie à grande échelle (van de Ven 2020) mais budget mémoire NON apparié en scalaires d'état ; (3) COMPARAISON APPARIÉE EN SCALAIRES D'ÉTAT sur petit banc contrôlé NON ÉTABLIE (Sarfraz 2022). Le SENS n'est pas revendicable.
15. (148) L'appariement de budget mémoire existe en images stockées (CLeWI), en exemples de buffer (A-GEM, TEM) ou en buffer de taille fixe (SYNERgy) — JAMAIS en scalaires d'état comptés des deux côtés ⇒ nouveauté de la 149 CONDITIONNELLE ; 2608.16141 établit déjà le SENS du trade-off ; PMC6944509 borne la portée d'un SI minimal.
16. (149) La relation budget→rétention n'est ni linéaire ni monotone aux très petits budgets (TEM, 1902.10486) : toute zone grise pré-calibrée sur une proportionnalité rétention ∝ budget est contestée — NON CITABLE.
17. (150) La magnitude de mise à jour comme variable causale de l'oubli est ÉTABLIE en espace unifié (arXiv:2602.20796 [CLAIM_SUPPORTE]) ⇒ « la magnitude pilote l'oubli » n'est plus revendicable ; restent GRANULARITÉ (par bloc, dose appariée) et INTERACTION.
18. (150) La magnitude RELATIVE par paramètre (‖task vector‖/‖pré-entraîné‖) est déjà un prédicteur d'induction d'oubli (arXiv:2509.08255 [CLAIM_SUPPORTE]) : le côté « magnitude comme descripteur » est densément occupé.
19. (150) La manipulation par COMPOSANT/COUCHE est un axe VIVANT en 2026 (FOM-UL ; Not All Components Forget Alike — « Change magnitude alone is insufficient » ; FRAG ; Function Vectors ; Surgical Fine-Tuning ; KeepLoRA++) — [URL_OK], non lues ⇒ bornes de périmètre, non preuves.
20. (150) Aucune source examinée ne manipule l'ÉCHELLE et la CIBLE des blocs en CROISEMENT FACTORIEL à dose appariée sur banc contrôlé à deux tâches : ouverture bornée (réserve : absence dans TOUTE la littérature non établie) ; la dose RELATIVE comme argument de design (OpenReview, 403) — NON CITABLE.
21. (151) Le cadre formel « trois facteurs » est ÉTABLI et citable : la co-activation pré/post ne modifie pas le poids immédiatement, elle pose une TRACE d'éligibilité transitoire ; le poids ne change qu'à l'arrivée du troisième facteur (modulation) — Gerstner, Lehmann, Liakoni, Corneil & Brea 2018 [CLAIM_SUPPORTE]. La trace est un état BORNÉ, comptable en scalaires, séparable du facteur de modulation.
22. (151) Trace (portée de l'éligibilité, décroissance graduelle) vs déclencheur (mise à jour effective), et dépendance de la force effective au DÉLAI : définitions de manuel — Sutton & Barto ch. 7 [CLAIM_SUPPORTE].
23. (151) Le marquage synaptique est ÉTABLI biologiquement : un marqueur transitoire (tag), insuffisant à lui seul, rend la synapse capable de capturer une plasticité ultérieure — Frey & Morris 1997 [CLAIM_SUPPORTE]. À ne pas confondre avec le mécanisme algorithmique testé au labo.
24. (151) L'équivalence « traces d'éligibilité ≈ tagging de Frey & Morris » est affirmée par Gerstner, Menzel, Brea & Bono 2013 (PMC4717313) — [URL_OK], extrait seulement, NON CITABLE.
25. (151) Le découplage trace/déclencheur n'est PAS une nouveauté théorique (trois sources appuyées ci-dessus) : seule reste ouverte sa TRANSPOSITION à un banc scalaire contrôlé à budget d'état compté — NON TESTÉ.

## Chapitre 8 — Instrumentation et discipline de mesure (missions 123–151)

**Structure et fonctionnement.** Vérificateurs de livrable et bancs de chemin (123–139, fil clos), puis règles de mesure exportées vers les bancs de fond (141–151) : contrat↔metrics.json, invariants traduits en métriques, appariement des pas d'optimisation, format des pièces décisionnelles.

**Propriétés testées et résultats.**
1. (126/128/139) Détection par vérificateur à trois modes — RÉFUTÉ (taux 0,0 ; mode hors du chemin de calcul) ; banc de chemin 282 — RÉFUTÉ (contraste absent du code exécuté) ; granularité bit-à-bit — NON TESTÉE (290 INVALID, R169).
2. (141) Reproductibilité bit-à-bit attribuable au scheduling — NON TESTÉE ; observabilité seule revendicable.
3. (145/147) Champs de contrat sérialisés en chaîne au lieu de structure native — ERREUR DE CONTRAT (R174) ; ancre non copiée profondément — piège identifié (R176).
4. (149, R180) Tout invariant de MESURE doit être traduit en une métrique DÉCLARÉE au contrat, puis son émission effective vérifiée dans metrics.json après exécution.
5. (149, R179) Un bras « rejeu » à coefficient beta FIXE face à LR_NEW non normalisé peut dériver : l'égalité de pas doit être CONSTRUITE, pas supposée.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable sans acquisition de tâche 2 appariée.
7. (149) VALID ≠ INTERPRÉTABLE : un banc EXPERIMENT_VALID peut ne produire que des chiffres descriptifs.
8. (150) Une session de désignation peut échouer à produire sa DÉCISION même quand le travail documentaire est fait : gate LIVRABLE_HOLD (factual_validation, decision_scientifique, inference_validation). Quota 0, aucune expérience.
9. (151) Le format de la décision P1 est un VERROU MÉCANIQUE : onze tours consécutifs (Concepteur, Critique, Documentaliste) ont rendu NON_CONCLUANTE avant qu'un tour ne rende SOUTENUE ; la session n'atteint LIVRABLE_OK qu'une fois la décision au format canonique. Leçon : vérifier le FORMAT de la pièce avant de juger son contenu.
10. (151) Le modèle canonique peut être construit en mode DÉGRADÉ (CANONICAL_MODEL_INVALID au démarrage : acteurs non plausibles « DE, LA, UNE » retirés, 3 acteurs bruités) : le garde reste peu puissant et déterministe ; LIVRABLE_OK atteste la FORME, pas la solidité du cadrage.

## Chapitre 9 — Sonde fonctionnelle de décodabilité (missions 114–115)

**Structure et fonctionnement.** Sonde linéaire entraînée hors échantillon sur les activations des quatre blocs porteurs (W1, b1, W2, b2) du tanh 6→2, contre témoin plancher ; dose appliquée par perturbation contrôlée.

**Propriétés testées et résultats.**
1. (114, exp 266) La sonde bat son plancher — VALIDÉ ; l'identité du bloc porteur change la perte à dose fixée — RÉFUTÉ (même accuracy pour les quatre blocs à eps = 0,1).
2. (115, exp 268) À norme RELATIVE égale, la perte suit l'identité du bloc — RÉFUTÉ : la norme absolue du delta varie d'un facteur ~7 entre blocs et la perte ne suit pas le bloc ⇒ c'est l'ÉCHELLE du bloc qui organise la perte.
3. Test propre de la question = collapse en abscisse `delta/‖poids_pre[bloc]‖` — NON TRANCHÉ (117 : critère < 0,05 échoué ; 270 tautologique, poids initiaux tirés une seule fois).

## Chapitre 10 — Fil de fond : importance paramétrique vs rejeu contingent à budget d'état apparié (missions 146–151)

**Structure et fonctionnement.** Banc étendu à 14 paramètres (exp. 295, EXPERIMENT_VALID) : bras `gele`, `no_replay`, `contingent`, `non_contingent`, `importance` (type SI), `importance_permutee` ; comptage `n_scalaires_etat__<bras>` ; deux valeurs de a (0,0 et 0,5) ; rétention de la tâche 1 après apprentissage de la tâche 2. Question : à budget d'état apparié en scalaires, qui protège le mieux les poids ? En 151, un second candidat de fond est mis à l'étude : le découplage TRACE / DÉCLENCHEUR (hypothèse 322), inspiré du cadre « trois facteurs ».

**Propriétés testées et résultats.**
1. (147) Contrat proposé, aucune expérience enregistrée — NON TESTÉE ; exp 293 INVALIDE_METHODOLOGIQUEMENT (identité d'objet : copie locale mutée au lieu de l'objet enregistré).
2. (148) Désignation de la 149 — SOUTENUE ; J (re-mesurer 228) REJETÉE ; K (ancre = `old_mse` du `no_replay` de la même exécution) TRANCHÉE ; L (nouveauté) bornée à « NON ÉTABLI ». Aucune exécution.
3. (149) Exp 295 exécutée et VALID — verdict de session NON_CONCLUANTE : R179 et R178 rendent tout écart inter-bras non interprétable ; « l'importance protège mieux » à a = 0,5 (1,32–1,85 contre 2,91–3,47 sur `old_mse`) — NON INTERPRÉTABLE.
4. (150) La question de fond reste SANS AUCUN CHIFFRE INTERPRÉTABLE (deux tentatives, 147 et 149) ; la désignation 150 n'a produit aucune décision P1 ⇒ NON TESTÉE ; la proposition 151 n'a pas été extraite au gate ⇒ suite non ENREGISTRÉE.
5. (151) Le seul résultat de fond citable du cycle est 294 (EXPERIMENT_VALID, 40 enregistrements) : contraste contingent vs non_contingent — DESCRIPTIF et CONTEMPORAIN, qui ne soutient ni ne réfute l'hypothèse 322. L'énoncé initial « seul résultat citable = descriptif » a été restreint à « aucune expérience du cycle ne teste le découplage » (inférence remplacée, résolution acceptée).
6. (151) Hypothèse 322 (découplage trace/déclencheur) — NON TESTÉE : aucune structure temporelle dans `banc_quatre_bras.py` ; code nouveau requis. Le cadrage théorique est acquis hors labo (Gerstner 2018, Sutton & Barto ch. 7, Frey & Morris 1997) ⇒ la nouveauté ne peut porter que sur la transposition à un banc scalaire à budget d'état compté.
7. (151) Étape 2 du fil (pas total normalisé, acquisition de tâche 2 appariée) — AUCUN VERDICT : R178/R179 identifiées en 149, non corrigées ; ni 150 ni 151 ne les ont reprises dans une proposition exécutée.

## Chapitre 11 — Bancs historiques de recherche-ia et divers (missions ≤ 113)

**Structure et fonctionnement.** Bancs et pilotes antérieurs (024–073) : régimes saturés/non saturés, coefficients de plasticité appris, ordres de tâches, contrôles d'identité.

**Propriétés testées et résultats.**
1. Régime non saturé nécessaire au contraste — VALIDÉ (073quater) ; gain décroît avec a — RÉFUTÉ (65/68).
2. Méta-apprentissage du coefficient de plasticité — RÉFUTÉ (025) ; λ curseur monotone — RÉFUTÉ (72).
3. Ordre des tâches : permutation > variance des graines — ÉTABLI bibliographiquement (Bell & Lawrence), non mesuré ici — NON TESTÉ.

## Chapitre 12 — Missions de désignation : bilan, novelty-check, proposition (missions 077–151)

**Structure et fonctionnement.** Une mission de désignation ne mesure rien : elle lit les synthèses vivantes et le registre, conduit un novelty-check sourcé, désigne la suite et écrit une proposition autonome encadrée par les marqueurs DEBUT/FIN PROPOSITION, avec une décision P1 au format canonique. Désignations enregistrées : 077, 079, 081, 085, 087, 089, 093, 098, 103, 113, 116, 123, 129, 144, 146, 148, 150, **151**.

**Propriétés testées et résultats.**
1. (129) La désignation produit une proposition et un verrou de sortie (critère de clôture + critère de réfutation écrits d'avance) — VALIDÉ (proposition 130) ; livrable en HOLD de forme.
2. (144) La désignation peut CONDAMNER un fil d'instrumentation — VALIDÉ (fil 278–292 clos, aucun acquis de fond).
3. (146/148) La désignation peut rétablir un fil de fond et écrire une proposition complète et sourcée — VALIDÉ (147, 149) ; aucune exécutée avec succès.
4. (147) Une proposition soumise mais non exécutée ne produit que NON_TESTEE — jamais « confirmée », jamais « réfutée ».
5. (150) Novelty-check mené (24 recherches, 2 [CLAIM_SUPPORTE], 6 bornes [URL_OK]) et candidat correctement recadré — mais NON TESTÉ : aucune décision P1, gate LIVRABLE_HOLD, proposition 151 non enregistrée ; trois inférences restées non résolues ; contestation consignée d'un faux positif du rejeu d'inférence, sans effet sur le gate.
6. (151) La désignation 151 ABOUTIT là où la 150 avait échoué : gate **LIVRABLE_OK**, décision **P1 = SOUTENUE** (rendue par la Critique), DRIFT_NONE, aucun incident, 0 échec d'appel, 62 appels modèles, 9 recherches Tavily, coût 0,5339 USD ; la proposition 151 est enregistrée et son novelty-check cite trois sources appuyées.
7. (151) Acquis documentaire net : le découplage trace/déclencheur est ÉTABLI hors labo (trois [CLAIM_SUPPORTE]) ; la revendication possible est restreinte à la transposition sur banc contrôlé à budget d'état compté — la proposition est SOUTENUE, pas confirmée (aucune expérience exécutée, quota 0).
8. (151) Couverture des preuves : aucune expérience valide relue ; **60 expériences valides ni relues ni écartées** (66–70, 72–75, 79–81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237–241, 243, 244, 247, 249–251, 255, 257, 260–262, 264–266, 268, 270–274, 276–278, 280–284, 286, 287, 289, 291, 292) — déficit non résorbé (60 en 146 et 150, 59 en 147/148).
