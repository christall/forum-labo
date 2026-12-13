# SYNTHESE-TECHNIQUE — état après mission 281

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Acquis antérieurs condensés — détail dans SYNTHESE-BANALISEE.md et rapports archivés.)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; 330 INVALIDE_METHODOLOGIQUEMENT.

## Chapitre 2 — linéaires des pilotes B/C

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)
Structure et fonctionnement : réseaux linéaires des pilotes B et C, oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique séquentiel — VALIDÉ (pilotes B/C).
- Rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique SI seule — VALIDÉ (295) mais NON INTERPRÉTABLE.

## Chapitre 3 — LIF 64

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Couche LIF isolée — VALIDÉ (archives).
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs historiques et composition rejeu × SI (P=17)
Structure et fonctionnement : bancs historiques ; tanh 6→2→1 (P=17), MSE, SGD lr=0.05, phase A 200 pas, ancrage si=1, phase B rejeu contingent + pénalité SI, phase neutre de mesure ; 2×2 × 16 graines.
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie ; audit contrat↔metrics.json CLOS (284/286/287/289 VALID ; 285/288 INVALID) ; fil granularité CLOS faute d'expérience valide.
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires et budgets VIVANTS ; point de calcul LOCALISÉ (197).
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 5 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326 VALID) ; 330 INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne ≲ 0.05 ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; contraste CUMULATIF (R277) ; régime « petit » NON VIERGE (= 335).
- Statuts périmés — 23 en 231 ; 277/274 en 234 ; 344 en 236 ; QUATRE en 263 ; UNE en 266 et 269 ; AUCUN en 264-268, 270-272, 274, 275 ; en 278 UNE signalée (277) mais VÉRIFIÉE EXPERIMENT_VALID (R231) ; AUCUN en 281.

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 — tirage {informe, aleatoire, aucun} × rejeu {0,1}, P=17, 16 graines ; 332 — σ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0 ; 335 — trois tâches, ordres appariés A→B→C vs C→B→A, rejeu RARE, 32 cellules (VALID).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; diff_simple = old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ (206) : GEL TOTAL 17/17 (R220).
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; proportionnalité en σ EN POPULATION (R²=0.99955).
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; effet d'ordre (218) : inférence RETIRÉE.
- Identité de tâche entre ordres dans 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide 32/32 ; `retention_pos3` = 0 sur 32/32 ; pos3 = tâche COURANTE (R277).

## Chapitre 7 — banc 337, 340, 341, 342, 343, 344
Structure et fonctionnement : 337 (INVALID) ; 340 (VALID, 16 × 3) ; 341 (VALID, 16 × 2) ; 342 (VALID, 32 × 3) ; 343 (7 cellules × 32 graines) ; 344 (VALID, 2 bras × 32).
Propriétés testées et résultats :
- 337 — budget substitué PRODUIT mais NON CERTIFIÉ ; dose NON APPARIÉE ; SIGNE INVERSE entre ordres ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé ; budget apparié NON DISCRIMINANT (3200/3200/0) ; colonne `bras` DÉCORATIVE.
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, disp. 0.459) ; d_acq NON CERTIFIÉ (0.0913, 14/16) ; confondant `n_exemples_vus` PUBLIÉ, NON CONTRÔLÉ.
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs (32/32) ; sous-puissance 1.459 × ⇒ fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; localisation inter-bras RÉFUTÉE (R277) ; deux MSE écrites AVANT la phase C ⇒ bit-identiques PAR CONSTRUCTION.
- 344 — non-identifiance VALIDÉE : deux métriques bit-identiques sur 32 graines ; seules `retention_A_apres_3` (33.680822 vs 36.212129) portent une conclusion.
- Attribution des trois INVALID (337, 338, 339) — RÉFUTÉE comme imputable au gate : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — prototype memoire-test (p002) : versions v002–v008

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous protocole p002 (`hash_runner` d9a3dc34c264f576 ; capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]] ; `metrique_retention_tache: 1`). Interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (plus-proche-voisin Hamming). 357 (EXPERIMENT_VALID) mesure le cardinal de TABLE. Registre des versions : v002/référence historique, v003/v004/v005/v006/v008 `evaluee`, v007/RÉFÉRENCE (vérification opérateur terminée). Final de v002 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.75, cout=84.0. Missions 275 et 278 : LIVRABLE_HOLD ; 279 : banc 358/359 INVALID, LIVRABLE_REJECTED ; 280 : désignation, LIVRABLE_OK ; 281 : candidate v008 évaluée, LIVRABLE_OK.
Propriétés testées et résultats :
- Cardinal de TABLE (non cardinal de schéma) après `apprendre`, par graine et par pas — VALIDÉ : 4 → 8 → 12, plafonné à 12.
- Témoin `table_vierge` — VALIDÉ : [0, 0, 0] sur les 3 graines ; round-trip de sérialisation 12/12, sans aliasing — VALIDÉ.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉ dans 357 : compteur sérialisé, ABSENT des métriques du banc (R293) ; dans 359 publié en VALEUR (8, delta 4, `levier_eviction_inerte` = 0) mais 359 est INVALID ⇒ aucun résultat.
- `acquisition` comme mesure de rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle : `_evaluer` interroge `(m, m)`).
- `retention_tache_suivie` comme contraste dans 357 — NON CONCLUANT : 1.0 sur 3 × 15 pas, sans variance (R284/R179) ; écart inter-graines de `retention`/`generalisation` NUL par construction.
- `cout` comme coût dans 357 — INVALIDE comme coût : c'est un CARDINAL (`_n_cles`) ; sens contradictoire non résolu (270) ⇒ RETIRÉ des garde-fous.
- Code exécuté de 357, `_evaluer` (266) — `retention` calculée sur un ensemble CROISSANT (4→8→12→16→20) sur table plafonnée à 12 ⇒ décroissance ATTENDUE PAR CONSTRUCTION ; attribution à la politique d'éviction RÉFUTÉE.
- Dénominateur PAR ÉTAPE de `retention_tache_suivie` dans 357 (279) — ÉTABLI sur le code exécuté : `suivies` = {2,3} ; `suiv_motifs` de taille 0 (t=0,1), 4 (t=2), 8 (t=3,4) ⇒ dénominateur VARIABLE avec l'étape, jamais 12 ; ce n'est PAS le dénominateur de la valeur FINALE du registre (R295).
- Valeur FINALE du registre des versions (279) — FAIT ÉTABLI : v002 `rts` = 0.75, v007 delta +0.1667 ⇒ 0.9167 = 11/12 à l'arrondi 4 décimales ; le +0.1667 n'est PAS un résidu d'un dénominateur 4 ou 8.
- « Tous les deltas du registre sont des fractions de 12 » (279) — RÉFUTÉ : v003 retention 0.1842, v005 0.1382, v006 −0.3421 ne sont pas des multiples de 1/12 ; 0.75 = 3/4 non plus.
- Contribution mesurable de la politique d'éviction dans 357 — NON OBSERVABLE (`desaccord_p2_p2prime_par_motif` = [0,0,0], `aliasing_p2_p3` = [False × 3]) ; contraste de deux politiques NON TESTÉ.
- Découpage de `retention` en matrice `R[i,j]` sous p002 inchangé — NON RECEVABLE comme mission (re-mesurage habillé, I5).
- Déclarabilité de p003 par les agents — NON ATTESTÉE ; `eval/runner.py` inaccessible ; matrice `R[i,j]` à dénominateur fixe NON TESTÉE.
- Forme du compteur de fréquence de v003 — NON ATTESTÉE ; re-lisibilité des états `etat/v002`/`etat/v003` NON ATTESTÉE (post-rejeu contaminé).
- v003 comme avancement — EXCLUE de I6 : acq −0.4000, gen −0.4000, rts +0.3333 ; v004 EXCLUE (cinq deltas exactement nuls) ; lire des deltas nuls comme un succès est REFUSÉ.
- Amélioration mécanique d'`acquisition` au-delà de v002 — IMPOSSIBLE À DÉMONTRER (plafond 1.0) ⇒ seule la non-dégradation [0.98 ; 1.0] est évaluable.
- v005 au registre (274) — FAIT ÉTABLI : acquisition −0.3000, retention_tache_suivie +0.3333.
- « Deux politiques distinctes ⇒ même déplacement ⇒ levier politique borné » (274) — RÉFUTÉ comme inférence : égalité sur `rts` = COÏNCIDENCE DE QUANTIFICATION (R283/R281).
- Candidate C1 « granularité d'allocation de capacité par tâche » (274) — ÉCARTÉE par ANTI-RE-MESURAGE (I5) ; levier DOCUMENTÉ (CORE arXiv:2402.01348 [CLAIM_SUPPORTE] ; GEM 2017, Scientific Reports, survey [URL_OK]).
- v006 au registre (275) — FAIT ÉTABLI : réserve dédiée à la tâche 1 + pool partagé, somme effective des capacités = 12 ; delta `rts` +0.3333 vs v002, acquisition et generalisation à 1.0.
- Attribution du delta `rts` +0.3333 (v003/v005/v006) — NON ÉTABLIE : `rts_denominateur` NON ATTESTÉ ; 357 mesure une AUTRE grandeur sous le même nom ; « même saut discret de dénominateur » RÉFUTÉE (275).
- Dossier de run de v006 adressable par `lire_resultats` — NON ⇒ valeurs PAR GRAINE inaccessibles ; seul l'agrégat du registre est lisible.
- Critère de clôture I5 de 275 — AUCUNE ISSUE DÉCLENCHÉE ⇒ p003 (capacité 16) NON ouvert.
- Statut de la mission 275 — LIVRABLE_HOLD : P1 SANS DÉCISION ; DRIFT_NONE ; 36 × MODEL_OK ; un incident (timeout, quota 2/6) ; 1,2779 USD.
- Écart entre v006 et CORE — ÉTABLI par lecture de la source : CORE alloue le buffer piloté par le taux d'oubli sur un rejeu génératif ; v006 = réserve fixe + pool, sans rétroaction ⇒ v006 n'implémente pas CORE ; la source ne prédit pas son résultat.
- v007 au registre (278) — FAIT ÉTABLI : v007/evaluee ; deltas vs v002 — `rts` +0.1667, acquisition / retention / generalisation 0.0 ⇒ première version candidate qui améliore la rétention de la tâche répétée SANS dégrader aucune autre métrique publiée ; règle pareto satisfaite.
- Statut de v007 après vérification opérateur (VERIF-279-OPERATEUR-20261212.md) — FAIT DE REGISTRE : v007 est RÉFÉRENCE ; vérification terminée (6/12 vs 0/12 sur 12 essais fixes, 3 graines) ⇒ ne pas re-promouvoir, repartir de cette référence.
- Trajectoire des leviers sous p002 (v003 → v005 → v006 → v007) — FAIT DE REGISTRE : le coût de la rétention sur l'acquisition DIMINUE jusqu'à s'annuler.
- Instrumentation sous p002 (278) — NON LEVÉE : `rts_denominateur` NON ATTESTÉ, phase de mesure non attestée, dossier de run de v006 non adressable.
- Banc 358, première tentative d'échelon 0 (279) — EXPERIMENT_INVALID : `échelon0_v002_ok` = 0, TypeError « cannot unpack non-iterable numpy.float64 » ; cause = forme d'argument contre une signature DOCUMENTÉE (`apprendre(proto, exemples, rng)`).
- Banc 359, `retention_t1_fixe` à dénominateur 12 (279) — EXPERIMENT_INVALID au registre (motif : cles/valeurs/n_evictions jamais modifiés après initialisation) ⇒ AUCUN de ses chiffres n'étaye une conclusion.
- Boucle d'entraînement de 359 (279) — DÉFAUT MÉCANIQUE LU : `ordre_entrainement.append((etape, etape))` ⇒ un seul motif par tâche et par étape, au lieu des 4 motifs × 3 pas de p002 ⇒ « l'échec de 359 est purement un défaut de publication » RÉFUTÉ (R299).
- Échelon 0 sur v007 (279) — NON FRANCHI dans 359 : `echelon0_v007_ok` = 0, trois ModuleNotFoundError ; `importlib` indisponible ⇒ chargement effectif de v007 NON DÉMONTRÉ.
- Forme de sortie de `repondre` (279) — LUE dans le code exécuté : `numpy.ndarray`, shape=(32,), dtype=float64 ; le « hasard par comptage exhaustif » de 359 (0.08333, `n_sorties_distinctes` = 1) mesure une DIVERSITÉ, pas une probabilité (R300) ⇒ témoin de hasard NON VALIDÉ.
- `retention_t1_fixe` comme grandeur de contraste (279) — NON TESTÉE VALABLEMENT : construite par le banc (12 essais = 4 motifs × 3 bruitages, `bruit_bits=2`), DISTINCTE de `rts` du runner, mais aucun banc VALID ne la publie ⇒ dénominateur et moment NON ATTESTÉS.
- Statut de la mission 279 — LIVRABLE_REJECTED : aucune décision P1 (`factual_validation` et `decision_scientifique` HOLD) ; `claims_experimentales` REJECTED (359 citée comme montrant un résultat alors qu'elle est INVALID) ; DRIFT_NONE ; quota 5/6 (corrections 2/2) ; un incident d'infrastructure ; 2,1153 USD.
- Inférences de 279 — RÉFUTÉES : (a) « le +0.1667 est un résidu d'arrondi » ; (b) « aucune métrique de contraste n'est attestée dans l'artefact de 359 » (R294/R298) ; (c) « les deltas de `rts` sont des fractions de dénominateur 12 » ; (d) « l'échec de 359 est un défaut de publication » ; (e) « la rétention 1.0 des tâches 2-3 mesure une érosion ». VÉRIFIÉES : dénominateur par étape de `rts` = 0/4/8.
- v008 au registre (281) — FAIT DE REGISTRE LU : v008/evaluee, candidate à mémoire associative différentiable (règle de Hopfield moderne, équation (28) `ξ_new = X·softmax(β·Xᵀ·ξ)`, β=2.0, capacité conservée 12, binarisation par seuil 0.5, 1 itération de rappel, code `28213e1a481249ee`) ; deltas vs référence : acquisition +0.0000, retention −0.1382, retention_tache_suivie −0.4286, generalisation +0.0000, cout −0.0000.
- Domination de v008 sur v007 (281) — RÉFUTÉE par lecture du registre : aucune métrique améliorée au-delà de `seuil_rel` = 0.02 (protocole p002 lu) ; les deux écarts négatifs dépassent le seuil d'un ordre de grandeur ⇒ NON-DOMINATION ÉTABLIE.
- v008 comme seule ligne du registre sans gain sur aucun axe (281) — FAIT LU dans la colonne `deltas` ; la thèse « deltas et final de nature différente ⇒ contre-exemple v003 affaibli » est RÉFUTÉE.
- Contrôle de non-dégénérescence de v008 (β effectif, entropie d'attention, motifs stockés, convention de bits, dénominateur de `rts`) — NON LU, non restitué par le canal des contributeurs ⇒ SECONDE BRANCHE d'I6 NON LUE, pas échouée ; attribution du résultat à l'équation (28) INDÉCIDABLE.
- Pente intra-version de v008 — NON PUBLIÉE par la candidate (défaut de canal consigné) ; la pente de la RÉFÉRENCE v007 est publiée par le runner : retention −0.5000, retention_tache_suivie −0.5000, acquisition +0.0000, generalisation +0.0000, exemples_vus +72.0.
- Conversion d'un delta de moyennes en essais k/N (281) — REFUSÉE (R297) : ni 1/24 ni 1/12 ne sont des dénominateurs établis ; la quantification de −0.4286 en essais est hors de portée du protocole.
- Dénominateur effectif de `retention` / `rts` (281) — NON TRANCHÉ : 24 compatible, 12 incompatible pour `retention` (arithmétique), 48 non exclu ⇒ hypothèse de cohérence, non fait établi.
- Base des deltas de v008 — NON DOCUMENTÉE dans la vue ; non tranchable sans accès au dossier d'expérience.
- β=2 → softmax « piqué » (281) — SUPPOSITION, non prouvée, non utilisée comme prémisse.
- Statut de la clôture du fil Hopfield (281) — `evaluee` n'est ni EXPERIMENT_VALID ni une promotion ; régime B (I3) ⇒ « compétence non observée », JAMAIS une preuve ; clôture au titre de la PREMIÈRE BRANCHE d'I6 seulement.
- Statut de la mission 281 — LIVRABLE_OK ; P1 = NON_CONCLUANTE (dernière décision, rendue par Critique) ; DRIFT_NONE ; quota de soumissions 1/6 (5 restantes) ; AUCUNE expérience VALID relue ; aucun incident ; 57 appels modèles, 0 recherche web, 0,5041 USD ; modèle canonique en mode dégradé.
- Trois défauts de canal consignés en 281 — (a) le dossier `experiences_labo/` + SHA256 exigé pour une candidate n'existe pas comme canal ; (b) aucune candidate ne publie de pente intra-version ; (c) la base des deltas n'est pas documentée dans la vue.

## Chapitre 9 — désignation de la suite : bilan + novelty-check (missions 268 à 281)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)
Structure et fonctionnement : missions de DÉSIGNATION / PROPOSITION / EXÉCUTION sous régime (A) puis (B) : lire les sources vivantes, conduire un novelty-check sourcé (trois états de confiance), écrire une proposition successeur autonome, la juger en P1. 269 portée par 268 ; 270 par 269 ; 271 par 270 ; 272 par 271 ; 274 par 272 (LIVRABLE_OK) puis HOLD ; 275 exécute v006 (HOLD) ; 278 désigne après v007 (HOLD) ; 279 exécute un banc de contraste (REJECTED) ; 280 désigne (LIVRABLE_OK, P1 SOUTENUE, proposition 281) ; 281 exécute la candidate v008 sous régime (B) EXPLORATION et se clôt en LIVRABLE_OK.
Propriétés testées et résultats :
- Désignation par novelty-check sourcé (268, 270, 272, 280) — VALIDÉE : P1 = SOUTENUE, propositions complètes et autonomes ; 272 et 280 obtiennent LIVRABLE_OK sur tous les composants.
- Proposition en mode ouvert (269) — NON ABOUTIE : LIVRABLE_REJECTED (`mission_conflict`, `active_question`) ; P1 = NON_TESTEE ×24.
- Proposition portée par 270 (271) — NON ABOUTIE EN EXÉCUTION : livrable absent ; NON_CONCLUANTE ×24 ; LIVRABLE_OK.
- Couverture des preuves dans une mission de proposition — SANS OBJET (`couverture_preuves` N/A ; aucune expérience VALID relue en 279, 280 ni 281).
- Marquage des résultats déclarés — AUCUN marqueur `##H…#`/`##E…#`/`##V…#` en 268 à 275, 278, 280, 281 ; `claims_experimentales` PASS ; chiffres des versions NON OPPOSABLES (lectures de registre, R286). En 279 : REJECTED.
- Novelty-check de 272 — SOURCÉ : [CLAIM_SUPPORTE] ARC (FAST 2003), DIP/HPCA 2012, 2608.20280, 2607.00394, IJSRT, LFU2/IJRITCC, 2610.00366 ; [URL_NON_CONFIRMEE] (403) thèse Qureshi.
- Deux inférences de 272 — VÉRIFIÉES (INDEPENDANT) : régimes documentés encadrant p002 sans le couvrir ; échec non imputable à la politique seule ⇒ clôture SCINDÉE.
- Contradiction documentation ↔ protocole (doc « 3 tâches » vs `n_taches: 5`) — NON RÉSOLUE ; réserve NON BLOQUANTE. En 279 : écart doc p002 « tâche 1 » ↔ code `_evaluer` {2,3} CONSTATÉ, non tranché.
- Novelty-check de 274 — SOURCÉ : [CLAIM_SUPPORTE] CORE/arXiv:2402.01348, arXiv:2101.08543, Kanerva 1988/1989, arXiv:2606.30067, Findings NAACL 2025 ; [URL_OK] GEM arXiv:1706.08840, Scientific Reports s41598-025-31685-9, survey arXiv:2407.09061 ; [URL_NON_CONFIRMEE] (403) eScholarship CORE.
- Verdict de mission 274 — NON CONCLUANTE ; LIVRABLE_HOLD sur `inference_validation` seul ; DRIFT_NONE ; 1,1874 USD.
- Mission 275 : exécution sous régime (A) — candidate v006 soumise (quota 2/6, un timeout) ; aucun contrat en 10 points ⇒ aucun delta du runner opposable ; P1 ABSENTE ⇒ LIVRABLE_HOLD ; 1,2779 USD.
- Mission 278 : DÉSIGNATION — quota 0 ; P1 rendue NON_CONCLUANTE par l'Assembleur après DIX P1 SOUTENUE ; HOLD sur `inference_validation` seul ; 11 [CLAIM_SUPPORTE] + 1 [URL_OK] ; 0,5731 USD ; AUCUN statut périmé effectif.
- Mission 279 : EXÉCUTION sous régime (C) — banc de contraste hors runner, 3 soumissions (5/6 consommés, corrections 2/2) ; 358 et 359 EXPERIMENT_INVALID ; P1 SANS DÉCISION ; LIVRABLE_REJECTED sur trois composants ; DRIFT_NONE ; 2,1153 USD ; aucun axe clos ni ouvert.
- Mission 280 : DÉSIGNATION — LIVRABLE_OK, `DRIFT_NONE`, P1 = SOUTENUE (12 décisions) ; quota 0 ; AUCUNE expérience VALID relue ; aucun incident ; 40 appels modèles, 12 recherches web, 0,4951 USD ; tous composants PASS.
- Mission 280 : novelty-check CONDUIT et CITÉ — Hopfield moderne (Ramsauer et al., ICLR 2021) [URL_OK] ; code officiel `ml-jku/hopfield-layers` [CLAIM_SUPPORTE], licence du dépôt NON établie ; texte intégral CMU §A.1.3 donnant l'équation (28) ξ_new = X·softmax(β·Xᵀ·ξ) [CLAIM_SUPPORTE] ; arXiv:2605.27975 [URL_OK] ; OpenReview [URL_NON_CONFIRMEE] (403).
- Mission 280 : fil désigné pour la proposition 281 — remplacer la table associative 1-NN de v007 par une MÉMOIRE ASSOCIATIVE DIFFÉRENTIABLE, régime (B) EXPLORATION, lecture des DEUX pentes, contrôles de code nommés.
- Mission 280 : ce que le novelty-check laisse OUVERT — la source ne prédit PAS la domination sous p002 (capacité 12 = borne de la TABLE, pas capacité du modèle) ; le risque d'érosion sous écriture hebbienne additive est documenté en général (arXiv:2605.27975) mais non prédit sous notre protocole.
- Mission 280 : anti-brique-isolée RESPECTÉE — la candidate ne raffine pas la table d'éviction : elle change le COMPOSANT de mémoire.
- Mission 281 : EXÉCUTION sous régime (B) — UNE candidature soumise (quota 1/6, 5 restantes) ; v008 évaluée par le runner ; P1 = NON_CONCLUANTE (25 décisions, dernière rendue par Critique) ; LIVRABLE_OK sur tous les composants du gate ; DRIFT_NONE ; aucune inférence enregistrée ; aucune ressource proposée, aucune recherche web ; 57 appels modèles, 0,5041 USD ; aucun incident ; modèle canonique DÉGRADÉ (5 acteurs bruités retirés).
- Mission 281 : le canal de preuve exigé par la mission (dossier `experiences_labo/…` + SHA256 du manifeste, lecture par graine) — NON DISPONIBLE pour une candidate ⇒ limite de lecture consignée, non un fait scientifique.
- Mission 281 : ce qui a été ABANDONNÉ en cours de session — grain 1/24 et grain 1/12 comme calcul d'essais (R297) ; « l'arithmétique 19/24 réfute la correction 1/12 » bornée (hypothèse de cohérence, ne fonde aucun verdict) ; argument de dégénérescence par ordre de grandeur ; « base des deltas = vs v002 ».
- Mission 281 : ce qui reste OUVERT — attribution du résultat à l'équation (28) INDÉCIDABLE (contrôles non restitués) ; seconde branche d'I6 NON LUE ; dénominateur effectif de `retention`/`rts` non tranché ; base des deltas non documentée ; marqueur de version évaluée non posable par le canal des contributeurs.
