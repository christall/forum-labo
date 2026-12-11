# Synthèse technique — acquis (labo)

> Superviseur. Ch. 1–6 : missions ≤ 113 et 084 (forme brève). Ch. 7–13 : missions 077–158. Mis à jour en 158 : ch. 7 (novelty-check 158), ch. 8 (R181–R188), ch. 10 (300/301/302 relus au code, fil trace/déclencheur clos), ch. 12 (désignation 158), ch. 13 (nouveau : banc 302).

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

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1`. Étendu en 149 (14 paramètres, bras `importance`/`importance_permutee`, `n_scalaires_etat__<bras>`) ; résultats au ch. 10. Aucune structure temporelle (délai, trace) — revérifié en 151, inchangé en 152 et 158.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5, identiquement pour les quatre bras) ⇒ ancre ancrée dessus = pouvoir discriminant NUL ; seule ancre discriminante ET appariée : `old_mse` du `no_replay` de la MÊME exécution. `non_contingent` NIE les cibles — confond SIGNE et CONTENU.
5. (149, R179) Gradient de rejeu à coefficient beta FIXE (0,05) face à LR_NEW non normalisé : l'égalité de pas n'est pas garantie par construction.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable sans acquisition de tâche 2 appariée.
7. (150/151/152) Les bras de 295 diffèrent structurellement par le pas effectif appliqué aux poids, à TOUTE valeur de a ⇒ tout écart inter-bras (« importance » 1,32–1,85 contre `no_replay` 2,91–3,47 à a = 0,5) est DESCRIPTIF, non causal — NON INTERPRÉTABLE. Inchangé en 158.
8. (151/152) Le banc n'a AUCUNE structure temporelle trace/déclencheur ⇒ il ne peut ni soutenir ni réfuter un découplage trace/déclencheur ; code nouveau requis — NON TESTÉ.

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

## Chapitre 7 — Novelty-check littérature (missions 077–158)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123 (14 recherches), 129 (19/15), 132 (20/17), 146 (6, 5 [CLAIM_SUPPORTE]), 148 (17/16, 3), 149 (2), 150 (24/15, 2), 151 (9/8, 3), 152 (38 recherches, 30 vérifications), 158 (12 recherches Tavily, 15 vérifications, 0 échec, 0 incident). [CLAIM_SUPPORTE] cœur : Zenke 2017 ; arXiv:2111.11964 ; van de Ven 2020 ; Sarfraz 2022 ; arXiv:2509.00047 ; CLeWI ; arXiv:2602.20796 ; arXiv:2509.08255 ; Tang et al. CVPR 2021 ; Gerstner et al. 2018 ; Sutton & Barto ch. 7 ; Frey & Morris 1997 ; Singh & Sutton 1996 (Machine Learning 22(1):123-158) ; Sutton 1999 ; Shouval & Kirkwood 2025 (Curr. Opin. Neurobiol. 91:102978) ; arXiv:2506.14598 (CET) et sa version proceedings ICLR 2026. [URL_OK] NON CITABLES : TEM 1902.10486, CLeWI supplemental, SYNERgy PDF, mémoire Groningen, PMC6944509, arXiv:2608.16141, Zenke PDF, Sarfraz abstract, Ito PMLR v267, Nature s41586-025-09992-y, s41586-023-06734-w, arXiv:2606.25971/2611.39686/2611.08452/2609.37315 ; 150 : FOM-UL, Not All Components Forget Alike, FRAG, Function Vectors, Surgical Fine-Tuning, KeepLoRA++ ; 152 : Fusi-Drew-Abbott 2005 (PMID 15721245) et 2007, Bittner et al. 2017, PDF ICLR 2026, EmergentMind, Wixted & Ebbesen 1997, ncomms2250, s41598-022-22430-7 ; 158 : Singh & Sutton 1996 miroir incompleteideas (requalifié [URL_OK] par l'arbitre), True Online TD(λ) Seijen & Sutton 2014, COSYNE 2007 Leibold & Kempter, Fusi/Drew/Abbott 2005 (miroirs Columbia et rctn), PMC2525933, PMC9170679, FracTrace (GCU), Dual-Timescale Eligibility Traces (EmergentMind), Shouval & Kirkwood 2025 (Johns Hopkins). [URL_NON_CONFIRMEE] (403) : SMAC MDPI, istqb.org, Mackie, Health Psychology Review 2024, TechRxiv 177155769, scispace (van de Ven, A-GEM), OpenReview Weight Decay/µP ; 158 : « Synaptic tagging, evaluation of memories, and the distal reward problem » (Learning & Memory 18(1):58).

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
11. (141) Le non-déterminisme FP multithread est ÉTABLI et hors périmètre ; seule l'OBSERVABILITÉ et l'ATTRIBUTION sont revendicables ; `threads=1` NÉCESSAIRE PLAUSIBLE, non suffisante.
12. (145) La loi de dose intra-modèle à ‖δ‖/‖W_pre‖ égal par bloc n'est PAS tranchée par la littérature lue ; le tiers « saliency / échelle d'entrée » reste NON ÉTABLI ; l'analogie LMC porte sur l'interpolation ENTRE deux réseaux.
13. (146, R175) Trois statuts pour « A vs B » : PRINCIPE SI ÉTABLI (Zenke 2017 ; 2111.11964) ; COMPARAISON partielle à grande échelle (van de Ven 2020) mais budget mémoire NON apparié en scalaires d'état ; COMPARAISON APPARIÉE sur petit banc contrôlé NON ÉTABLIE (Sarfraz 2022). Le SENS n'est pas revendicable.
14. (148) L'appariement de budget mémoire existe en images stockées (CLeWI), en exemples de buffer (A-GEM, TEM) ou en buffer fixe (SYNERgy) — JAMAIS en scalaires d'état comptés des deux côtés ; 2608.16141 établit déjà le SENS du trade-off ; PMC6944509 borne la portée d'un SI minimal.
15. (149) La relation budget→rétention n'est ni linéaire ni monotone aux très petits budgets (TEM) — NON CITABLE.
16. (150) La magnitude de mise à jour comme variable causale de l'oubli est ÉTABLIE (arXiv:2602.20796) ⇒ « la magnitude pilote l'oubli » n'est plus revendicable ; restent GRANULARITÉ et INTERACTION. La magnitude RELATIVE par paramètre est déjà un prédicteur d'induction d'oubli (arXiv:2509.08255).
17. (150) La manipulation par COMPOSANT/COUCHE est un axe VIVANT en 2026 (FOM-UL ; FRAG ; Function Vectors ; Surgical Fine-Tuning ; KeepLoRA++) — [URL_OK], bornes de périmètre, non preuves. Aucune source examinée ne manipule ÉCHELLE et CIBLE des blocs en CROISEMENT FACTORIEL à dose appariée sur banc contrôlé à deux tâches : ouverture bornée.
18. (151) Cadre « trois facteurs » ÉTABLI et citable : la co-activation pré/post pose une TRACE d'éligibilité transitoire ; le poids ne change qu'à l'arrivée du troisième facteur (modulation) — Gerstner et al. 2018. Trace vs déclencheur, dépendance au DÉLAI : Sutton & Barto ch. 7. Marquage synaptique ÉTABLI biologiquement — Frey & Morris 1997. L'équivalence « traces ≈ tagging » (Gerstner et al. 2013, PMC4717313) — [URL_OK], NON CITABLE.
19. (151/152) Le découplage trace/déclencheur n'est PAS une nouveauté théorique ; seule reste ouverte sa TRANSPOSITION à un banc scalaire à budget d'état compté — NON TESTÉ.
20. (152) Le PRINCIPE « la forme de la trace compte » est ÉTABLI depuis 1996 : replacing ≠ accumulating — Singh & Sutton 1996 ; comparaison documentée par Sutton 1999 ⇒ principe non revendicable ; l'ouverture porte seulement sur la transposition APPARIÉE. Cadre de revue VIVANT en 2025 : Shouval & Kirkwood 2025. Formes concurrentes nommables : cascade multi-états Fusi, Drew & Abbott 2005/2007. Constantes dendritiques : τrise = 101,5 ± 21,1 ms, τdecay = 454,8 ± 76,8 ms (Bittner et al. 2017).
21. (152) Deux incohérences factuelles internes au livrable relevées par l'arbitre : comptage des sources (« huit » vs « dix ») et statut de lecture de Singh & Sutton 1996 — NON RÉSOLUES dans la pièce 152 ; toujours ouvertes en 158 (point 23).
22. (158) La comparaison de FORMES de trace à délai arbitraire est DÉJÀ PUBLIÉE : « Learning From the Past with Cascading Eligibility Traces » (arXiv:2506.14598 ; proceedings ICLR 2026) modélise la trace comme un modèle d'espace d'état en cascade et la compare à la trace exponentielle ⇒ le front « forme × délai » n'est plus revendicable ; seule reste ouverte la TRANSPOSITION APPARIÉE (budget d'état compté des deux côtés, données/dimension/cible partagées, trace persistante).
23. (158) Le PRINCIPE replacing vs accumulating est confirmé tranché (Singh & Sutton 1996, [CLAIM_SUPPORTE]) : la trace remplaçante conserve la récence et jette la fréquence, avec effet significatif ⇒ « tester le sens de l'effet » est interdit à toute proposition future. Son statut de lecture reste INCOHÉRENT dans le dossier (pièce 152 : « non lue » ; l'arbitre de 158 le requalifie en [URL_OK]) — À CORRIGER.
24. (158) Le cadre « tagging synaptique / récompense distale » (Learning & Memory 18(1):58) est [URL_NON_CONFIRMEE] (HTTP 403) : non citable comme preuve, sert seulement au cadrage.

## Chapitre 8 — Instrumentation et discipline de mesure (missions 123–158)

**Structure et fonctionnement.** Vérificateurs de livrable et bancs de chemin (123–139, fil clos), puis règles de mesure exportées vers les bancs de fond (141–158) : contrat↔metrics.json, invariants traduits en métriques, appariement des pas, format des pièces décisionnelles, cohérence factuelle du livrable, préconditions d'interprétabilité vérifiées sur le CODE EXÉCUTÉ.

**Propriétés testées et résultats.**
1. (126/128/139) Détection par vérificateur à trois modes — RÉFUTÉ (taux 0,0 ; mode hors du chemin de calcul) ; banc de chemin 282 — RÉFUTÉ ; granularité bit-à-bit — NON TESTÉE (290 INVALID, R169).
2. (141) Reproductibilité bit-à-bit attribuable au scheduling — NON TESTÉE ; observabilité seule revendicable.
3. (145/147) Champs de contrat sérialisés en chaîne — ERREUR DE CONTRAT (R174) ; ancre non copiée profondément — piège identifié (R176).
4. (149, R180) Tout invariant de MESURE doit être traduit en une métrique DÉCLARÉE au contrat, puis son émission vérifiée dans metrics.json.
5. (149, R179) Un bras « rejeu » à coefficient beta FIXE face à LR_NEW non normalisé peut dériver : l'égalité de pas doit être CONSTRUITE.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable sans acquisition de tâche 2 appariée.
7. (149) VALID ≠ INTERPRÉTABLE : un banc EXPERIMENT_VALID peut ne produire que des chiffres descriptifs.
8. (150) Une désignation peut échouer à produire sa DÉCISION quand le travail documentaire est fait : LIVRABLE_HOLD.
9. (151) Le format de la décision P1 est un VERROU MÉCANIQUE : onze tours NON_CONCLUANTE avant un tour SOUTENUE. Le modèle canonique peut être construit en mode DÉGRADÉ : LIVRABLE_OK atteste la FORME, pas la solidité du cadrage.
10. (152) Un livrable peut être LIVRABLE_OK et porter des INCOHÉRENCES FACTUELLES relevées par l'arbitre : le gate atteste la forme et la présence d'une décision, pas la cohérence interne du dossier. La couverture des preuves se DÉGRADE : 66 expériences valides ni relues ni écartées (60 en 151) ; deux statuts périmés signalés (294 et 295).
11. (158, R188) Un critère de clôture formulé comme « IC bootstrap chevauchant 0 sur ≥90 % des graines » est TAUTOLOGIQUE sur un banc à faible puissance : sous H0 il est satisfait par construction ⇒ il ne départage rien. Un critère de clôture doit porter sur les PRÉCONDITIONS d'interprétabilité, pas sur la significativité d'un effet.
12. (158, R187) Un banc « forme de trace » où l'état est réinitialisé (`E = np.zeros(k)`) en tête de chaque fonction de mesure, en plus d'être remis à zéro entre phases, ne teste AUCUNE persistance : il mesure un filtre à réponse. Règle : la fonction de mesure ne doit jamais reconstruire l'état.
13. (158, R186) Un témoin défini par remise à zéro répétée d'un poids à CHAQUE phase (y compris la mesure) mesure une constante arithmétique (‖u‖² ≈ 1,0 pour des entrées unitaires), pas un comportement d'apprenant.
14. (158, R185) Quand un protocole comporte une précondition d'interprétabilité, écrire D'AVANCE deux phrases de clôture distinctes : « précondition échouée » (constat sur le banc) vs « précondition remplie, effet mesuré ».
15. (158, R184) Un nom de métrique peut désigner un point temporel plutôt qu'une tâche : vérifier dans le code exécuté ce que la métrique mesure réellement.
16. (158, R183) Avant d'interpréter un contraste de rétention entre deux bras, vérifier que le signal d'acquisition dépasse le témoin nul : sinon le contraste est muet (300 : acquisition 0,930/0,946 contre témoin M-nul ≈ 1,0, réduction de 6–9 % seulement).
17. (158, R182/R181) Des valeurs identiques entre deux bras ne sont pas automatiquement un bug : si le code re-seede le générateur PAR CELLULE, l'identité est mécanique — relire le détail PAR GRAINE avant de conclure au calcul mort.
18. (158) La couverture des preuves reste DÉGRADÉE : aucune expérience valide relue en 158 ; 66 expériences valides ni relues ni écartées (66–70, 72–75, 79–81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237–241, 243, 244, 247, 249–251, 255, 257, 260–262, 264–266, 268, 270–274, 276–278, 280–284, 286, 287, 289, 291, 292, 294–297, 300, 301).
