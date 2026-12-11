# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–5 : missions ≤ 113 (forme brève). Ch. 6–12 : missions 084–150. Mis à jour en mission 150 : ch. 2 (non-interprétabilité étendue à tout a), ch. 7 (2 nouvelles [CLAIM_SUPPORTE], 6 bornes [URL_OK]), ch. 8 (R178/R179/R180), ch. 10 (fil de fond toujours sans chiffre), ch. 12 (nouveau — désignation 150 : gate HOLD, aucune décision P1).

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

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1`. En 149 le banc a été ÉTENDU (14 paramètres, bras `importance` / `importance_permutee`, comptage `n_scalaires_etat__<bras>`) ; extension et résultats au ch. 10.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT.
3. Variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
4. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
5. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5, identiquement pour les quatre bras) ⇒ critère ancré dessus = pouvoir discriminant NUL ; seule ancre discriminante ET appariée : `old_mse` du témoin `no_replay` de la MÊME exécution.
6. Limitation déclarée (relue en 148) : `non_contingent` NIE les cibles — confond SIGNE et CONTENU.
7. (149, R179) Le gradient de rejeu est ajouté avec un coefficient beta FIXE (0,05) alors que la tâche nouvelle s'applique avec LR_NEW=0,05 sans normalisation du pas total (`b[k] -= LR_NEW*gb_new[k] + beta*gb_r[k]`, code de 295) : l'égalité de pas n'est pas garantie par construction.
8. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable si les bras n'ont pas le même niveau d'acquisition de la tâche 2 (cas de 295 à a = 0,0).
9. (150) Les bras de 295 diffèrent structurellement par le pas effectif appliqué aux poids, à TOUTE valeur de a ⇒ tout écart inter-bras de 295, y compris « importance protège mieux » à a = 0,5 (1,32–1,85 contre 2,91–3,47), est DESCRIPTIF et non causal — NON INTERPRÉTABLE (inférence ouverte au rapport 150, impact OPERATIONAL).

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

## Chapitre 7 — Novelty-check littérature (missions 077–150)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123 (14 recherches, 18 vérifications), 126 (6), 128 (0), 129 (19/15), 132 (20/17), 141 (8), 145 (5), 146 (6 recherches, 5 [CLAIM_SUPPORTE]), 147 (3, 0 nouvelle), 148 (17, 16 vérifications, 3 [CLAIM_SUPPORTE]), 149 (2, 1 vérification, 0 nouvelle), 150 (24 recherches Tavily, 15 vérifications, 2 nouvelles [CLAIM_SUPPORTE] : arXiv:2602.20796 et arXiv:2509.08255 ; 1 [URL_NON_CONFIRMEE] : OpenReview « Weight Decay May Matter More Than µP », 403). [CLAIM_SUPPORTE] (cœur) : Zenke, Poole & Ganguli 2017 (arXiv:1703.04200 / PMLR v70) ; arXiv:2111.11964 ; van de Ven et al. 2020 (Nature Comm. 11:4069) ; Sarfraz et al. 2022 (arXiv:2206.04016) ; Teaching AI to Remember (arXiv:2509.00047) ; CLeWI (arXiv:2404.04002) ; arXiv:2602.20796 ; arXiv:2509.08255 ; Tang et al. CVPR 2021 (Layerwise Optimization by Gradient Decomposition) ; plus les sources d'instrumentation du ch. 8 (OpenBLAS #742/#103/#2786 et USAGE.md ; openblasctl ; threadpoolctl ; Demmel & Nguyen EECS-2016-121 ; arXiv:2408.05148 ; PyTorch `notes/randomness` ; GX ; pandera ; ISTQB CTAL-TA §1.3.4 ; NSAI 2025 Fig. 5 n=363 ; arXiv:2204.07610 ; Gundersen, Gil & Aha ; Mackie 1965 ; arXiv:2601.18477 ; arXiv:2302.12691 ; akiva-ai/toolkit-data-contracts ; arXiv:2310.17813 ; arXiv:2608.01624 ; Sharma WACV 2024 ; Tirer & Bruna ICML 2023 ; arXiv:2002.12543 ; PMC3082144). [URL_OK] NON CITABLES (ajouts 149–150 inclus) : arXiv:1902.10486 (TEM, PDF intégral NON relu), CLeWI supplemental CVPRW 2024, CLeWI PDF v1, SYNERgy PDF PMLR v199, mémoire de master Groningen, PMC6944509 (SI), arXiv:2608.16141, Zenke 2017 PDF Stanford, Sarfraz 2022 abstract, Ito et al. PMLR v267, Nature s41586-025-09992-y, Nature s41586-023-06734-w, arXiv:2606.25971, arXiv:2611.39686, arXiv:2611.08452, arXiv:2609.37315 ; ajouts 150 : FOM-UL (2026.aacl-long.212), Not All Components Forget Alike (2026.findings-emnlp.1583), FRAG (2026.emnlp-main.1956), Function Vectors for Catastrophic Forgetting (ICLR 2025), Surgical Fine-Tuning (arXiv:2210.11466), KeepLoRA++ (arXiv:2606.16256v2). [URL_NON_CONFIRMEE] écartées : SMAC MDPI (403), PDF istqb.org (403), PDF Mackie (403), Health Psychology Review 2024 (403), TechRxiv 177155769 (403), van de Ven/Tuytelaars scispace (403), A-GEM scispace (403 en 148), OpenReview Weight Decay/µP (403 en 150).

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
13. (129) Attribuer une cause à un échec de lecture d'artefact est DOCUMENTÉ (NSAI 2025 ; arXiv:2204.07610) ; « la lecture a-t-elle réussi ? » = problème d'ORACLE (ISTQB) ; verdict en SUFFISANCE, jamais en unicité de cause (INUS, Mackie 1965) ; consolidation du registre = champ BALISÉ (Gundersen, Gil & Aha).
14. (132) L'audit d'expériences ML est ÉTABLI (arXiv:2601.18477) ; l'audit de la LISIBILITÉ d'un registre auto-attesté n'est PAS tranché — NÉGATIF BORNÉ ; la persistance du contrat déclaré à côté du run est DÉJÀ décrite ; le contrôle de schéma/nommage est à l'ÉMISSION ; aucune source lue ne mesure l'écart de noms ex post sur dossier gelé via un outil indépendant.
15. (141) Le non-déterminisme FP multithread est ÉTABLI et hors périmètre ; seule l'OBSERVABILITÉ et l'ATTRIBUTION sont revendicables ; `threads=1` est NÉCESSAIRE PLAUSIBLE, non suffisante ; `GEMM_MULTITHREAD_THRESHOLD` n'est PAS homogène (taille dans `gemv.c`, flops dans `gemm.c`) ; `threadpool_info()` rapporte l'état COURANT du pool, pas une propriété de build.
16. (145) La loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc n'est PAS tranchée par la littérature lue (2608.01624 ; Sharma WACV 2024 ; Tirer & Bruna ICML 2023 ; 2310.17813) ; le tiers « saliency / échelle d'entrée » reste NON ÉTABLI ; l'analogie LMC (Ito et al., PMLR v267) porte sur l'interpolation ENTRE deux réseaux — régime disjoint.
17. (146, R175) Trois statuts séparés pour « A vs B » : (1) PRINCIPE SI ÉTABLI (Zenke 2017 ; arXiv:2111.11964) ; (2) COMPARAISON partiellement établie à grande échelle (van de Ven 2020 : BIR > EWC/SI/LwF en Task-IL) mais budget mémoire NON apparié en scalaires d'état ; (3) COMPARAISON APPARIÉE EN SCALAIRES D'ÉTAT sur petit banc contrôlé NON ÉTABLIE (Sarfraz 2022 apparie un buffer de taille fixe). Le SENS n'est pas revendicable ; la revendication porte sur COÛT / CONDITIONS / GRANULARITÉ / INTERACTION.
18. (148) L'appariement de budget mémoire existe en images stockées (CLeWI), en exemples de buffer (A-GEM, TEM) ou en buffer de taille fixe (SYNERgy) — JAMAIS en scalaires d'état comptés des deux côtés ⇒ nouveauté de la 149 CONDITIONNELLE (A-GEM 403 et TEM non lues, CLeWI et SYNERgy lues partiellement).
19. (148) La dérive représentationnelle (arXiv:2608.16141) établit déjà le SENS du trade-off protection/plasticité ; PMC6944509 (SI) borne la portée d'un SI minimal (2–3 scalaires/poids) ; mémoire de master Groningen = précédent d'appariement sur l'accuracy, pas sur les scalaires d'état. Toutes [URL_OK], non lues intégralement.
20. (149) La relation budget→rétention n'est ni linéaire ni monotone aux très petits budgets (TEM, arXiv:1902.10486, extraits seulement) : toute zone grise pré-calibrée sur une proportionnalité rétention ∝ budget est contestée. NON CITABLE comme [CLAIM_SUPPORTE].
21. (150) La magnitude de mise à jour comme variable causale de l'oubli est ÉTABLIE en espace unifié : arXiv:2602.20796 [CLAIM_SUPPORTE] — « By deriving the optimal parameter update magnitude that minimizes forgetting, we unify two representative update paradigms ». « La magnitude pilote l'oubli » n'est plus revendicable ; restent la GRANULARITÉ (par bloc, dose appariée) et l'INTERACTION.
22. (150) La magnitude RELATIVE par paramètre (‖task vector‖/‖pré-entraîné‖) est déjà un prédicteur d'induction d'oubli au niveau du paramètre : arXiv:2509.08255 [CLAIM_SUPPORTE] (pruning « forgetting-aware »). Le côté « magnitude comme descripteur » est densément occupé.
23. (150) La manipulation par COMPOSANT/COUCHE est un axe VIVANT en 2026 : FOM-UL (« layer-level forget-retain localization ») ; Not All Components Forget Alike (« the component or layer that changes the most is not necessarily the best recovery intervention point… Change magnitude alone is insufficient ») ; FRAG (poids forget-critical) ; Function Vectors (ICLR 2025, médiation causale sur têtes) ; Surgical Fine-Tuning (sous-ensemble de couches optimal dépendant du shift) ; KeepLoRA++ (allocation conjointe direction intra-couche × magnitude inter-couches). Toutes [URL_OK]/extraits, NON LUES ⇒ bornes de périmètre, non preuves.
24. (150) Aucune source examinée ne manipule l'ÉCHELLE et la CIBLE des blocs en CROISEMENT FACTORIEL à dose appariée sur banc contrôlé à deux tâches : l'ouverture est bornée (réserve : absence dans TOUTE la littérature non établie) ; trois exigences de design en découlent — statuts R175 écrits, distinction collapse en une phrase, temps de mesure déclaré.
25. (150) La dose RELATIVE (‖ΔW‖/‖W‖) est un argument de design, pas une menace (OpenReview « Weight Decay May Matter More Than µP » : « a given relative change ‖ΔW‖/‖W‖ always has the same impact ») — URL 403, NON CITABLE.

## Chapitre 8 — Instrumentation et discipline de mesure (missions 123–150)

**Structure et fonctionnement.** Vérificateurs de livrable et bancs de chemin (123–139, fil clos), puis règles de mesure exportées vers les bancs de fond (141–150) : contrat↔metrics.json, invariants de mesure traduits en métriques, appariement des pas d'optimisation.

**Propriétés testées et résultats.**
1. (126/128/139) Détection par vérificateur à trois modes — RÉFUTÉ (taux 0,0 ; mode hors du chemin de calcul) ; banc de chemin 282 — RÉFUTÉ (contraste absent du code exécuté) ; granularité bit-à-bit — NON TESTÉE (290 INVALID, R169).
2. (141) Reproductibilité bit-à-bit attribuable au scheduling — NON TESTÉE ; observabilité seule revendicable.
3. (145/147) Champs de contrat sérialisés en chaîne au lieu de structure native — ERREUR DE CONTRAT (R174, 4 refus) ; ancre non copiée profondément — piège identifié (R176).
4. (149, R180) Tout invariant de MESURE doit être traduit en une métrique DÉCLARÉE au contrat, puis son émission effective vérifiée dans metrics.json après exécution.
5. (149, R179) Un bras « rejeu » dont le gradient est ajouté avec un coefficient beta FIXE alors que la tâche nouvelle s'applique avec LR_NEW sans normalisation du pas total peut dériver : l'égalité de pas doit être CONSTRUITE, pas supposée.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable si les bras n'ont pas le même niveau d'acquisition de la tâche 2.
7. (149) Un contrat sans métrique pour un invariant et un pas non normalisé ont suffi à rendre les chiffres de 295 descriptifs seulement — le banc était pourtant EXPERIMENT_VALID : VALID ≠ INTERPRÉTABLE.
8. (150) Une session de désignation peut échouer à produire sa DÉCISION même quand le travail documentaire est fait : gate LIVRABLE_HOLD (factual_validation et decision_scientifique : aucune décision P1 au format canonique ; inference_validation : trois inférences opérationnelles non résolues). Quota 0, aucune expérience exécutée.

## Chapitre 9 — Sonde fonctionnelle de décodabilité (missions 114–115)

**Structure et fonctionnement.** Sonde linéaire entraînée hors échantillon sur les activations des quatre blocs porteurs (W1, b1, W2, b2) du tanh 6→2, contre témoin plancher ; dose appliquée par perturbation contrôlée.

**Propriétés testées et résultats.**
1. (114, exp 266) La sonde bat son plancher — VALIDÉ ; l'identité du bloc porteur change la perte à dose fixée — RÉFUTÉ (même accuracy pour les quatre blocs à eps = 0,1).
2. (115, exp 268) À norme RELATIVE égale, la perte suit l'identité du bloc — RÉFUTÉ : la norme absolue du delta varie d'un facteur ~7 entre blocs et la perte ne suit pas le bloc ⇒ c'est l'ÉCHELLE du bloc qui organise la perte.
3. Test propre de la question = collapse en abscisse `delta/‖poids_pre[bloc]‖` — NON TRANCHÉ (117 : critère < 0,05 échoué ; 270 tautologique, poids initiaux tirés une seule fois).

## Chapitre 10 — Fil de fond : importance paramétrique vs rejeu contingent à budget d'état apparié (missions 146–150)

**Structure et fonctionnement.** Banc étendu à 14 paramètres (exp. 295, EXPERIMENT_VALID) : bras `gele`, `no_replay`, `contingent`, `non_contingent`, `importance` (type SI), `importance_permutee` ; comptage `n_scalaires_etat__<bras>` ; deux valeurs de a (0,0 et 0,5) ; rétention de la tâche 1 après apprentissage de la tâche 2. Question : à budget d'état apparié en scalaires, qui protège le mieux les poids ?

**Propriétés testées et résultats.**
1. (147) Contrat proposé, aucune expérience enregistrée — NON TESTÉE ; exp 293 INVALIDE_METHODOLOGIQUEMENT (identité d'objet : copie locale mutée au lieu de l'objet enregistré).
2. (148) Désignation de la 149 — SOUTENUE ; J (re-mesurer 228) REJETÉE ; K (ancre = `old_mse` du `no_replay` de la même exécution) TRANCHÉE ; L (nouveauté) bornée à « NON ÉTABLI ». Aucune exécution.
3. (149) Exp 295 exécutée et VALID — mais verdict de session NON_CONCLUANTE : R179 (pas non normalisé) et R178 (acquisition de tâche 2 non appariée) rendent tout écart inter-bras non interprétable.
4. (149) « L'importance protège mieux que le rejeu » à a = 0,5 (1,32–1,85 contre 2,91–3,47 sur `old_mse`) — NON INTERPRÉTABLE : effet confondu avec le pas effectif et le niveau d'acquisition.
5. (150) La question de fond reste SANS AUCUN CHIFFRE INTERPRÉTABLE : deux tentatives (147, 149), aucune mesure citable ; la désignation 150 n'a produit aucune décision P1 ⇒ NON TESTÉE ; la proposition 151 n'est pas extraite au gate ⇒ la suite désignée n'est pas ENREGISTRÉE.

## Chapitre 11 — Bancs historiques de recherche-ia et divers (missions ≤ 113)

**Structure et fonctionnement.** Bancs et pilotes antérieurs (024–073) : régimes saturés/non saturés, coefficients de plasticité appris, ordres de tâches, contrôles d'identité.

**Propriétés testées et résultats.**
1. Régime non saturé nécessaire au contraste — VALIDÉ (073quater) ; gain décroît avec a — RÉFUTÉ (65/68).
2. Méta-apprentissage du coefficient de plasticité — RÉFUTÉ (025) ; λ curseur monotone — RÉFUTÉ (72).
3. Ordre des tâches : permutation > variance des graines — ÉTABLI bibliographiquement (Bell & Lawrence), non mesuré ici — NON TESTÉ.

## Chapitre 12 — Missions de désignation : bilan, novelty-check, proposition (missions 077–150)

**Structure et fonctionnement.** Une mission de désignation ne mesure rien : elle lit les synthèses vivantes et le registre, conduit un novelty-check sourcé, désigne la suite et écrit une proposition autonome encadrée par `<!-- DEBUT PROPOSITION -->` / `<!-- FIN PROPOSITION -->`, avec une décision P1 au format canonique. Désignations enregistrées : 077, 079, 081, 085, 087, 089, 093, 098, 103, 113, 116, 123, 129, 144, 146, 148, **150**.

**Propriétés testées et résultats.**
1. (129) La désignation produit une proposition et un verrou de sortie (critère de clôture + critère de réfutation écrits d'avance) — VALIDÉ (proposition 130) ; livrable en HOLD de forme.
2. (144) La désignation peut CONDAMNER un fil d'instrumentation — VALIDÉ (fil 278–292 déclaré clos, aucun acquis de fond).
3. (146/148) La désignation peut rétablir un fil de fond et écrire une proposition complète et sourcée — VALIDÉ (147, 149) ; aucune n'a été exécutée avec succès.
4. (147) Une proposition soumise mais non exécutée ne produit que NON_TESTEE — jamais « confirmée », jamais « réfutée » (faute de rédaction bloquante de la 147).
5. (150) Le novelty-check de la 150 a bien été mené (24 recherches, 2 [CLAIM_SUPPORTE], 6 bornes [URL_OK]) et a correctement recadré le candidat de fond : la magnitude n'est plus revendicable (2602.20796), seule reste ouverte la manipulation causale échelle × cible à dose appariée sur banc contrôlé à deux tâches — NON TESTÉ : aucune décision P1 rendue, gate LIVRABLE_HOLD (factual_validation, decision_scientifique, inference_validation), la proposition 151 n'a pas été enregistrée.
6. (150) Trois inférences sont restées opérationnelles non résolues (inf-8-Critique-1, infi-8-livrable-1, infi-8-livrable-2) ; le laboratoire a contesté un faux positif du rejeu d'inférence (composant `resoudre_inference`, non_rejouable : aucune prédiction/MSE/donnée de banc) — consigné pour l'opérateur, sans effet sur le gate.
7. (150) Cadre dégradé : arbitre LLM indisponible (repli déterministe), incident « réponse vide du modèle » au ré-assemblage du livrable ; contrôle de dérive DRIFT_NONE, 24 verdicts MODEL_OK ; 0 échec d'appel ; coût 0,8718 USD (83 appels modèles, 24 recherches Tavily).
8. (150) Couverture des preuves : 295 relue ; **60 expériences valides ni relues ni écartées** (66–70, 72–75, 79–81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237–241, 243, 244, 247, 249–251, 255, 257, 260–262, 264–266, 268, 270–274, 276–278, 280–284, 286, 287, 289, 291, 292, 294) — déficit non résorbé (59 en 147/148, 60 en 146).
