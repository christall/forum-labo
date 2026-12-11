# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–6 : missions ≤ 113 et 084 (forme brève). Ch. 7–12 : missions 077–152. Mis à jour en mission 152 : ch. 7 (corpus 152 : Singh & Sutton 1996, Sutton 1999, Shouval & Kirkwood 2025, Fusi-Drew-Abbott 2005/2007, Bittner 2017, CET ICLR 2026), ch. 8 (incohérences factuelles d'un livrable LIVRABLE_OK ; couverture des preuves dégradée), ch. 10 (désignation du fil trace/déclencheur sous forme restreinte), ch. 12 (désignation 152 : LIVRABLE_OK, P1 SOUTENUE, proposition 153).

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

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1`. Étendu en 149 (14 paramètres, bras `importance`/`importance_permutee`, `n_scalaires_etat__<bras>`) ; extension et résultats au ch. 10. Aucune structure temporelle (délai, trace) dans ce banc (revérifié en 151, inchangé en 152).

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5, identiquement pour les quatre bras) ⇒ ancre ancrée dessus = pouvoir discriminant NUL ; seule ancre discriminante ET appariée : `old_mse` du `no_replay` de la MÊME exécution. `non_contingent` NIE les cibles — confond SIGNE et CONTENU.
5. (149, R179) Gradient de rejeu ajouté avec un coefficient beta FIXE (0,05) alors que la tâche nouvelle s'applique avec LR_NEW=0,05 sans normalisation du pas total : l'égalité de pas n'est pas garantie par construction.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable si les bras n'ont pas le même niveau d'acquisition de la tâche 2.
7. (150/151/152) Les bras de 295 diffèrent structurellement par le pas effectif appliqué aux poids, à TOUTE valeur de a ⇒ tout écart inter-bras (« importance » 1,32–1,85 contre `no_replay` 2,91–3,47 à a = 0,5) est DESCRIPTIF, non causal — NON INTERPRÉTABLE. Inchangé en 152 (aucune expérience).
8. (151/152) Le banc n'a AUCUNE structure temporelle trace/déclencheur (deux lectures concordantes) ⇒ il ne peut ni soutenir ni réfuter un découplage trace/déclencheur ; code nouveau requis — NON TESTÉ.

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

## Chapitre 7 — Novelty-check littérature (missions 077–152)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123 (14 recherches), 129 (19/15), 132 (20/17), 146 (6, 5 [CLAIM_SUPPORTE]), 148 (17/16, 3), 149 (2), 150 (24 recherches, 15 vérifications, 2), 151 (9 recherches, 8 vérifications, 3), 152 (38 recherches Tavily, 30 vérifications de ressources, 0 échec, 0 incident). [CLAIM_SUPPORTE] cœur : Zenke 2017 ; arXiv:2111.11964 ; van de Ven 2020 ; Sarfraz 2022 ; arXiv:2509.00047 ; CLeWI ; arXiv:2602.20796 ; arXiv:2509.08255 ; Tang et al. CVPR 2021 ; Gerstner, Lehmann, Liakoni, Corneil & Brea 2018 (DOI 10.3389/fncir.2018.00053) ; Sutton & Barto ch. 7 ; Frey & Morris 1997 ; 152 : Singh & Sutton 1996 (Machine Learning 22(1):123-158, DOI 10.1007/BF00114726) ; Sutton 1999 (replacing vs accumulating) ; Shouval & Kirkwood 2025 (Curr. Opin. Neurobiol. 91:102978, PMID 39965463) ; arXiv:2506.14598 (Cascading Eligibility Traces, ICLR 2026). [URL_OK] NON CITABLES : TEM 1902.10486, CLeWI supplemental, SYNERgy PDF, mémoire Groningen, PMC6944509, arXiv:2608.16141, Zenke PDF, Sarfraz abstract, Ito PMLR v267, Nature s41586-025-09992-y, s41586-023-06734-w, arXiv:2606.25971/2611.39686/2611.08452/2609.37315 ; 150 : FOM-UL, Not All Components Forget Alike, FRAG, Function Vectors, Surgical Fine-Tuning, KeepLoRA++ ; 151 : doublons d'URL ; 152 : Fusi, Drew & Abbott 2005 (Neuron 45(4):599-611, PMID 15721245, HTTP 203) et 2007 (Frontiers), Bittner et al. 2017 (PMC7289271 + PDF Caltech), PDF officiel ICLR 2026, EmergentMind, Wixted & Ebbesen 1997, Nature Communications ncomms2250, Scientific Reports s41598-022-22430-7. [URL_NON_CONFIRMEE] (403) : SMAC MDPI, istqb.org, Mackie, Health Psychology Review 2024, TechRxiv 177155769, scispace (van de Ven, A-GEM), OpenReview Weight Decay/µP.

**Propriétés testées et résultats.**
1. Pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer) ; borne de dose du contenu nul — NON CONCLUANT (403, R75).
2. (077) Candidats (a)/(b) — RÉFUTÉS ; candidat (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
3. (081/084) Cible soft > dure — ÉTABLI (Hinton) ; « les méthodes documentées gèlent les cibles » — RÉFUTÉ ; « dose → protection » reproposable pour le SENS — RÉFUTÉ.
4. (086/087) Oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — OUVERTE.
5. (089/090/093) profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; « grand delta ⇒ grand oubli » — RÉFUTÉ (OGD) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence).
6. (098/103) Localisation par distance de poids = état de l'art, pas une mesure fonctionnelle — ÉTABLI ; localisation unique et stable — RÉFUTÉ.
7. (109/116) TOST bornes a priori — ÉTABLI (Lakens) ; TOST sur échantillons traités comme indépendants = PSEUDO-RÉPLICATION, unité = la graine — RÈGLE DE DESIGN.
8. (113/114/115) Sonde de décodabilité = instrument EXISTANT ; sonde interprétée CONTRE une tâche de contrôle — ÉTABLI (Hewitt & Liang).
9. (123/126) Testing métamorphique = champ établi ; « le nom de métrique existe » DÉJÀ COUVERT (GX, pandera) ; (128) volet « pipelines de données » NON CHERCHÉ.
10. (129) Attribuer une cause à un échec de lecture d'artefact est DOCUMENTÉ (NSAI 2025 ; arXiv:2204.07610) ; problème d'ORACLE (ISTQB) ; verdict en SUFFISANCE, jamais en unicité de cause (INUS, Mackie 1965).
11. (132) L'audit d'expériences ML est ÉTABLI (arXiv:2601.18477) ; l'audit de la LISIBILITÉ d'un registre auto-attesté n'est PAS tranché — NÉGATIF BORNÉ ; le contrôle de schéma/nommage est à l'ÉMISSION.
12. (141) Le non-déterminisme FP multithread est ÉTABLI et hors périmètre ; seule l'OBSERVABILITÉ et l'ATTRIBUTION sont revendicables ; `threads=1` NÉCESSAIRE PLAUSIBLE, non suffisante.
13. (145) La loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc n'est PAS tranchée par la littérature lue ; le tiers « saliency / échelle d'entrée » reste NON ÉTABLI ; l'analogie LMC porte sur l'interpolation ENTRE deux réseaux.
14. (146, R175) Trois statuts pour « A vs B » : PRINCIPE SI ÉTABLI (Zenke 2017 ; 2111.11964) ; COMPARAISON partielle à grande échelle (van de Ven 2020) mais budget mémoire NON apparié en scalaires d'état ; COMPARAISON APPARIÉE sur petit banc contrôlé NON ÉTABLIE (Sarfraz 2022). Le SENS n'est pas revendicable.
15. (148) L'appariement de budget mémoire existe en images stockées (CLeWI), en exemples de buffer (A-GEM, TEM) ou en buffer fixe (SYNERgy) — JAMAIS en scalaires d'état comptés des deux côtés ; 2608.16141 établit déjà le SENS du trade-off ; PMC6944509 borne la portée d'un SI minimal.
16. (149) La relation budget→rétention n'est ni linéaire ni monotone aux très petits budgets (TEM) — NON CITABLE.
17. (150) La magnitude de mise à jour comme variable causale de l'oubli est ÉTABLIE (arXiv:2602.20796) ⇒ « la magnitude pilote l'oubli » n'est plus revendicable ; restent GRANULARITÉ et INTERACTION.
18. (150) La magnitude RELATIVE par paramètre est déjà un prédicteur d'induction d'oubli (arXiv:2509.08255) : le côté descripteur est densément occupé.
19. (150) La manipulation par COMPOSANT/COUCHE est un axe VIVANT en 2026 (FOM-UL ; FRAG ; Function Vectors ; Surgical Fine-Tuning ; KeepLoRA++) — [URL_OK], bornes de périmètre, non preuves.
20. (150) Aucune source examinée ne manipule ÉCHELLE et CIBLE des blocs en CROISEMENT FACTORIEL à dose appariée sur banc contrôlé à deux tâches : ouverture bornée (absence dans TOUTE la littérature non établie).
21. (151) Cadre « trois facteurs » ÉTABLI et citable : la co-activation pré/post pose une TRACE d'éligibilité transitoire ; le poids ne change qu'à l'arrivée du troisième facteur (modulation) — Gerstner et al. 2018. La trace est un état BORNÉ, comptable, séparable du facteur de modulation.
22. (151) Trace (portée, décroissance) vs déclencheur (mise à jour effective), dépendance au DÉLAI : Sutton & Barto ch. 7.
23. (151) Marquage synaptique ÉTABLI biologiquement : un tag transitoire, insuffisant à lui seul, rend la synapse capable de capturer une plasticité ultérieure — Frey & Morris 1997.
24. (151) L'équivalence « traces d'éligibilité ≈ tagging » est affirmée par Gerstner, Menzel, Brea & Bono 2013 (PMC4717313) — [URL_OK], NON CITABLE.
25. (151/152) Le découplage trace/déclencheur n'est PAS une nouveauté théorique ; seule reste ouverte sa TRANSPOSITION à un banc scalaire à budget d'état compté — NON TESTÉ.
26. (152) Le PRINCIPE « la forme de la trace compte » est ÉTABLI depuis 1996 : replacing ≠ accumulating, comportement d'apprentissage modifié — Singh & Sutton 1996 ; comparaison documentée par Sutton 1999 ⇒ principe non revendicable ; l'ouverture porte seulement sur la transposition APPARIÉE (budget compté des deux côtés, délai manipulé).
27. (152) Le découplage trace/déclencheur est un cadre de revue VIVANT en 2025 : Shouval & Kirkwood 2025 le posent comme substrat synaptique de l'apprentissage — cadre le découplage, PAS une comparaison appariée.
28. (152) Les formes concurrentes de mémoire synaptique multi-états sont nommables par leurs équations : cascade multi-états à consolidation — Fusi, Drew & Abbott 2005 et 2007 — [URL_OK], non citables comme preuve de contenu ; la cascade CET (arXiv:2506.14598) est une forme distincte (homonymie à éviter).
29. (152) Constantes du signal global d'instruction des plateaux dendritiques trouvées dans la source : τrise = 101,5 ± 21,1 ms, τdecay = 454,8 ± 76,8 ms — Bittner, Milstein et al. 2017 (extrait indexé) ; lève l'[HYPOTHÈSE] de la 151.
30. (152) Deux incohérences factuelles internes au livrable relevées par l'arbitre : comptage des sources (« huit » vs « dix ») et statut de lecture de Singh & Sutton 1996 (« non lue » alors que deux [CLAIM_SUPPORTE] attestent sa lisibilité) — NON RÉSOLUES dans la pièce 152 ; à corriger au lancement de la 153.

## Chapitre 8 — Instrumentation et discipline de mesure (missions 123–152)

**Structure et fonctionnement.** Vérificateurs de livrable et bancs de chemin (123–139, fil clos), puis règles de mesure exportées vers les bancs de fond (141–152) : contrat↔metrics.json, invariants traduits en métriques, appariement des pas, format des pièces décisionnelles, cohérence factuelle du livrable.

**Propriétés testées et résultats.**
1. (126/128/139) Détection par vérificateur à trois modes — RÉFUTÉ (taux 0,0 ; mode hors du chemin de calcul) ; banc de chemin 282 — RÉFUTÉ ; granularité bit-à-bit — NON TESTÉE (290 INVALID, R169).
2. (141) Reproductibilité bit-à-bit attribuable au scheduling — NON TESTÉE ; observabilité seule revendicable.
3. (145/147) Champs de contrat sérialisés en chaîne au lieu de structure native — ERREUR DE CONTRAT (R174) ; ancre non copiée profondément — piège identifié (R176).
4. (149, R180) Tout invariant de MESURE doit être traduit en une métrique DÉCLARÉE au contrat, puis son émission vérifiée dans metrics.json.
5. (149, R179) Un bras « rejeu » à coefficient beta FIXE face à LR_NEW non normalisé peut dériver : l'égalité de pas doit être CONSTRUITE.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable sans acquisition de tâche 2 appariée.
7. (149) VALID ≠ INTERPRÉTABLE : un banc EXPERIMENT_VALID peut ne produire que des chiffres descriptifs.
8. (150) Une désignation peut échouer à produire sa DÉCISION quand le travail documentaire est fait : LIVRABLE_HOLD.
9. (151) Le format de la décision P1 est un VERROU MÉCANIQUE : onze tours NON_CONCLUANTE avant un tour SOUTENUE.
10. (151) Le modèle canonique peut être construit en mode DÉGRADÉ : LIVRABLE_OK atteste la FORME, pas la solidité du cadrage.
11. (152) Un livrable peut être LIVRABLE_OK (P1 SOUTENUE aux cinq tours) et porter des INCOHÉRENCES FACTUELLES relevées par l'arbitre : le gate atteste la forme et la présence d'une décision, pas la cohérence interne du dossier. Règle : relire la liste des ressources source par source, avec son statut réel, avant publication.
12. (152) La couverture des preuves se DÉGRADE : 66 expériences valides ni relues ni écartées (60 en 151) ; deux statuts périmés signalés (294 et 295 déclarées invalides par un agent alors que le registre les porte EXPERIMENT_VALID). Aucun chiffre citable depuis ces expériences dans cette session.

## Chapitre 9 — Sonde fonctionnelle de décodabilité (missions 114–115)

**Structure et fonctionnement.** Sonde linéaire entraînée hors échantillon sur les activations des quatre blocs porteurs (W1, b1, W2, b2) du tanh 6→2, contre témoin plancher ; dose appliquée par perturbation contrôlée.

**Propriétés testées et résultats.**
1. (114, exp 266) La sonde bat son plancher — VALIDÉ ; l'identité du bloc porteur change la perte à dose fixée — RÉFUTÉ.
2. (115, exp 268) À norme RELATIVE égale, la perte suit l'identité du bloc — RÉFUTÉ : la norme absolue du delta varie d'un facteur ~7 et la perte ne suit pas le bloc ⇒ c'est l'ÉCHELLE du bloc qui organise la perte.
3. Test propre = collapse en abscisse `delta/‖poids_pre[bloc]‖` — NON TRANCHÉ (117 : critère < 0,05 échoué ; 270 tautologique).

## Chapitre 10 — Fil de fond : importance vs rejeu apparié, puis découplage trace/déclencheur (missions 146–152)

**Structure et fonctionnement.** Banc étendu à 14 paramètres (exp. 295, EXPERIMENT_VALID) : bras `gele`, `no_replay`, `contingent`, `non_contingent`, `importance` (type SI), `importance_permutee` ; comptage `n_scalaires_etat__<bras>` ; a ∈ {0,0 ; 0,5} ; rétention de la tâche 1 après apprentissage de la tâche 2. Depuis 151, second candidat : découplage TRACE / DÉCLENCHER (hypothèse 322). En 152, ce candidat est DÉSIGNÉ comme suite (proposition 153) sous forme restreinte : banc à structure temporelle, budget d'état compté des deux côtés, délai manipulé.

**Propriétés testées et résultats.**
1. (147) Contrat proposé, aucune expérience enregistrée — NON TESTÉE ; exp 293 INVALIDE_METHODOLOGIQUEMENT (identité d'objet).
2. (148) Désignation de la 149 — SOUTENUE ; J (re-mesurer 228) REJETÉE ; K (ancre = `old_mse` du `no_replay` de la même exécution) TRANCHÉE ; L (nouveauté) bornée à « NON ÉTABLI ».
3. (149) Exp 295 exécutée et VALID — verdict NON_CONCLUANTE : R179 et R178 rendent tout écart inter-bras non interprétable ; « l'importance protège mieux » à a = 0,5 (1,32–1,85 contre 2,91–3,47) — NON INTERPRÉTABLE.
4. (150) La question de fond reste SANS AUCUN CHIFFRE INTERPRÉTABLE ; désignation 150 sans décision P1 ⇒ NON TESTÉE.
5. (151) Seul résultat de fond citable du cycle : 294 (EXPERIMENT_VALID, 40 enregistrements), contraste contingent vs non_contingent — DESCRIPTIF, ne soutient ni ne réfute l'hypothèse 322.
6. (151) Hypothèse 322 — NON TESTÉE : aucune structure temporelle dans `banc_quatre_bras.py` ; code nouveau requis.
7. (151/152) Étape 2 du fil « importance vs rejeu » (pas total normalisé, acquisition appariée) — AUCUN VERDICT : R178/R179 identifiées en 149, non corrigées ; ni 150, ni 151, ni 152 ne les ont reprises dans une proposition exécutée.
8. (152) La désignation 152 ne reprend PAS l'étape 2 (fil sans chiffre depuis trois missions) et désigne le découplage trace/déclencheur comme front neuf, restreint à la TRANSPOSITION APPARIÉE (budget d'état compté des deux côtés, délai manipulé), jamais au principe « la forme de trace compte » (Singh & Sutton 1996) — DÉCISION DE DÉSIGNATION, aucune mesure.
9. (152) Critère de clôture du nouveau front, écrit d'avance : clôture si le banc ne peut pas compter le budget d'état des deux côtés, ou si l'écart au délai nul n'est pas distinguable de la variance inter-graines — NON ENCORE APPLIQUÉ.

## Chapitre 11 — Bancs historiques de recherche-ia et divers (missions ≤ 113)

**Structure et fonctionnement.** Bancs et pilotes antérieurs (024–073) : régimes saturés/non saturés, coefficients de plasticité appris, ordres de tâches, contrôles d'identité.

**Propriétés testées et résultats.**
1. Régime non saturé nécessaire au contraste — VALIDÉ (073quater) ; gain décroît avec a — RÉFUTÉ (65/68).
2. Méta-apprentissage du coefficient de plasticité — RÉFUTÉ (025) ; λ curseur monotone — RÉFUTÉ (72).
3. Ordre des tâches : permutation > variance des graines — ÉTABLI bibliographiquement (Bell & Lawrence), non mesuré ici — NON TESTÉ.

## Chapitre 12 — Missions de désignation : bilan, novelty-check, proposition (missions 077–152)

**Structure et fonctionnement.** Une mission de désignation ne mesure rien : elle lit les synthèses vivantes et le registre, conduit un novelty-check sourcé, désigne la suite et écrit une proposition autonome encadrée par les marqueurs DEBUT/FIN PROPOSITION, avec une décision P1 au format canonique. Désignations enregistrées : 077, 079, 081, 085, 087, 089, 093, 098, 103, 113, 116, 123, 129, 144, 146, 148, 150, 151, 152.

**Propriétés testées et résultats.**
1. (129) La désignation produit une proposition et un verrou de sortie (critère de clôture + critère de réfutation écrits d'avance) — VALIDÉ ; livrable en HOLD de forme.
2. (144) La désignation peut CONDAMNER un fil d'instrumentation — VALIDÉ (fil 278–292 clos, aucun acquis de fond).
3. (146/148) La désignation peut rétablir un fil de fond et écrire une proposition complète et sourcée — VALIDÉ (147, 149) ; aucune exécutée avec succès.
4. (147) Une proposition soumise mais non exécutée ne produit que NON_TESTEE — jamais « confirmée », jamais « réfutée ».
5. (150) Novelty-check mené et candidat recadré, mais NON TESTÉ : aucune décision P1, LIVRABLE_HOLD, proposition non enregistrée.
6. (151) La désignation 151 ABOUTIT : LIVRABLE_OK, P1 = SOUTENUE, DRIFT_NONE, 0 échec d'appel, 62 appels modèles, 9 recherches Tavily, coût 0,5339 USD ; proposition 151 enregistrée avec trois sources appuyées.
7. (151) Le découplage trace/déclencheur est ÉTABLI hors labo (trois [CLAIM_SUPPORTE]) ; la revendication possible est restreinte à la transposition sur banc contrôlé à budget compté — SOUTENUE, pas confirmée.
8. (151) Couverture des preuves : aucune expérience valide relue ; 60 expériences valides ni relues ni écartées — déficit non résorbé.
9. (152) La désignation 152 ABOUTIT : gate LIVRABLE_OK, décision P1 = SOUTENUE (cinq décisions au cheminement, toutes SOUTENUE, dernière rendue par la Critique), DRIFT_NONE, aucun incident, 0 échec d'appel, 87 appels modèles, 38 recherches Tavily, 30 vérifications de ressources, coût 1,0275 USD ; proposition 153 écrite et encadrée, novelty-check sourcé (Singh & Sutton 1996, Sutton 1999, Shouval & Kirkwood 2025, CET, Gerstner 2018, Sutton & Barto, Frey & Morris 1997).
10. (152) La désignation 152 tranche un point de doctrine : le fil trace/déclencheur est poursuivi NON pour son principe (établi depuis 1996) mais pour sa TRANSPOSITION appariée ; le fil « importance vs rejeu » reste ouvert sans être repris (anti-entonnoir : trois missions sans verdict).
11. (152) Réserves consignées par l'arbitre, non bloquantes au gate : intégraux non lus, 66 expériences valides non relues, amendement t8 (re-scopage de Singh & Sutton 1996, extension de l'invariant 10) NON appliqué dans la pièce publiée ⇒ incohérence factuelle à corriger avant lancement de la 153.
12. (152) Couverture des preuves : aucune expérience valide relue ; 66 expériences valides ni relues ni écartées (66–70, 72–75, 79–81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237–241, 243, 244, 247, 249–251, 255, 257, 260–262, 264–266, 268, 270–274, 276–278, 280–284, 286, 287, 289, 291, 292, 294, 295) — déficit non résorbé (60 en 146, 150 et 151).
