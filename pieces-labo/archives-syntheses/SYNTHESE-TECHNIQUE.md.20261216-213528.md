# SYNTHESE-TECHNIQUE — état après mission 333

Un chapitre par structure testée ; une propriété par ligne avec son résultat. Détail des acquis antérieurs : SYNTHESE-BANALISEE.md.

Notes : 314 (memoire-test CLOS) ; 323 (T0 NON TESTÉ) ; 324 (T0 EXÉCUTÉ, exp. 384 VALID, hyp. 531) ; 325 (P1 INVALIDE_METHODOLOGIQUEMENT, 385 INVALID, triple confondance) ; 326 (P1 INVALIDE_METHODOLOGIQUEMENT, aucune soumission) ; **333 (Q4 bras après-A graine 0 : P1 NON_CONCLUANTE, 1/2 soumission consommée, timeout AVANT exécution, AUCUN artefact, AUCUNE empreinte, AUCUN fait au registre)**.

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée.
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu — NON TESTÉE ; 330 INVALIDE_METHODOLOGIQUEMENT.
- Facteur KV sur les primaires (325) — RÉFUTÉ (MSE identiques kv=0/kv=1).
- Interaction KV × rejeu (333, 209) — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ; cinquième banc NON RECEVABLE (I2).

## Chapitre 2 — linéaires des pilotes B/C

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)
Structure et fonctionnement : réseaux linéaires des pilotes B et C, oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique séquentiel — VALIDÉ ; rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique SI seule (295) — VALIDÉ mais NON INTERPRÉTABLE.
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ⇒ fil CLOS comme NON TRANCHABLE sur P=17.
- Fil dose/collapse — RÉFUTÉ comme voie ; audit contrat↔metrics.json CLOS.

## Chapitre 3 — LIF 64

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Couche LIF isolée — VALIDÉ (archives).
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs de mécanisme 329, 331, 332, 335 et bancs 337–344
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 tirage × rejeu ; 332 σ sur les poids ; 335 (VALID, 32 cellules) ; 337 (INVALID) ; 340/341/342/344 (VALID).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; « double différence cachée » RÉFUTÉ ; témoin 'figee' DISCRIMANT mais NON VALIDANT.
- Convention de signe des dérivées (210) — OPPOSÉ EXACT du recalcul (corr −1.000) ; facteur masque RÉFUTÉ (206) : GEL TOTAL 17/17 (R220).
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; retention_pos3 = 0 sur 32/32.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; 341 — NON CONCLUANTE ; 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs (32/32) ; 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; 344 — non-identifiance VALIDÉE sur 32 graines.
- Attribution des trois INVALID (337, 338, 339) au gate — RÉFUTÉE : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 5 — prototype memoire-test (p002) : versions v002–v017

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype memoire-test sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]] ; hash_runner d9a3dc34c264f576). Table associative bornée à 12 clés (1-PPV Hamming). v007 RÉFÉRENCE ; v003–v006, v008, v009, v011–v013, v016, v017 evaluee ; v010/v014/v015 executee_echec. Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0. Référence au 333 : INCHANGÉE — fil CLOS par décision d'opérateur.
Propriétés testées et résultats :
- Cardinal de TABLE (357, VALID) — 4 → 8 → 12, plafonné à 12 ; témoin table_vierge = [0,0,0] ; round-trip 12/12 ; n_evictions NON TESTÉE dans 357 (R293) ; acquisition comme rétention INVALIDE_METHODOLOGIQUEMENT ; cout de 357 INVALIDE comme coût (R295).
- retention de 357 (266) — ensemble CROISSANT sur table plafonnée ⇒ décroissance ATTENDUE PAR CONSTRUCTION ; dénominateur PAR ÉTAPE de rts ÉTABLI : 0/4/8, v007 +0.1667 ⇒ 0.9167 = 11/12.
- v005 (acq −0.3000, rts +0.3333) ; v006 (275, rts +0.3333) ; v007 evaluee (278) — rts +0.1667 ⇒ pareto satisfait, promue RÉFÉRENCE ; v008 evaluee (281) — retention −0.1382, rts −0.4286 ⇒ domination RÉFUTÉE.
- Bancs 358 et 359 (279) — EXPERIMENT_INVALID ; 359 : boucle d'entraînement défaillante (R299) ; témoin de hasard = DIVERSITÉ (R300).
- Pente intra-version de v007 (282, relue en 311) — CONFIRMÉE : −0.5000 sur retention ET retention_tache_suivie ; phénomène GÉNÉRIQUE (stability gap) ; mesure à dénominateur CONSTANT NON DISPONIBLE (arXiv:2606.27634 [CLAIM_SUPPORTE]).
- v013 evaluee (292) — rts −0.4286 ⇒ NON AMÉLIORANTE ; v014/v015 (294) executee_echec ; v016 evaluee — RÉGRESSION TRIPLE (R307) ; v008 → v016 sans gain — ÉTABLI ; v017 evaluee (298) — AUCUN chiffre opposable.
- Granularité de la matrice R sous p002 (299) — NON ÉTABLIE ; lisibilité de etat/v007/ NI ÉTABLIE NI EXCLUE (R267) ; retention comme décrue d'oubli PURE — NON ; capacité 12 pour 5×4 motifs — borne LITTÉRAIRE non testée (ICLR 2026 [URL_OK]).
- SÉRIE PAR ÉTAPE par soumettre_candidature (311) — NON ATTESTÉE ; érosion intra-version visée par la proposition 312 (v018) NON TESTÉE, fil CLOS en 314.

## Chapitre 6 — bancs hors runner, artefact 363 et désignations 285–299
Structure et fonctionnement : banc base FIXE vs CROISSANTE sur v007 (285) ; artefact 363 ; table de motifs ⊕ couche linéaire, v009–v012 (287) ; désignations 288–292 ; proposition 296 ; v017 (298) ; proposition 300 (299).
Propriétés testées et résultats :
- Témoin d'appariement I5 du banc 285 — ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE.
- Artefact 363 — 8 clés ; capacite_effective, n_evictions, temoin_identite ABSENTES ⇒ fil « instrumentation auto-portée » CLOS ; écart-type inter-graines NUL.
- v009/v011/v012 (287) — RÉSULTAT NON ÉTABLI : aucun delta au-delà de 0.02 ; mécanisme du zéro NON DÉPARTAGÉ ; code de v012 NON LU.
- 289 — DÉRIVE ; 290 (365) EXPERIMENT_INVALID ; 291 — motif INVALID « métrique déclarée jamais écrite » CONFIRMÉ sur six bancs ; 292 (366, VALID) — fil « table⊕couche / v008–v013 » CLOS par NÉGATIF PROPRE.
- 295 — DÉRIVE ; 296 — P1 NON_CONCLUANTE ×24, « capacité binaire bornée à O(d) » RÉFUTÉ ; 298 (v017) — AUCUN chiffre opposable ; 299 — CONSTRUCTIF, matrice R rétrospective DÉJÀ ÉTABLIE et STANDARD (GEM, pyCLAD, srvCodes, GradMem).

## Chapitre 7 — désignation de la suite et proposition 302 (mission 301)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0. Objet désigné (proposition 302) : concurrence à budget d'octets apparié entre table associative bornée (v007) et réseau apprenant composé, régime A/B.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES ⇒ état repris ; segment écoulé — DÉRIVE, la 302 est une CORRECTION DE CAP.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT ET SOURCÉ : arXiv:1706.08840 et protocole de non-infériorité à budget EN OCTETS (MDPI 2026) [CLAIM_SUPPORTE] ; sept [URL_OK].
- Antériorité — PARTIELLEMENT ÉTABLIE : appariement « en items » INSUFFISANT ⇒ l'appariement en octets devient la forme exigée.
- Statut du livrable 301 — LIVRABLE_OK ; DRIFT_NONE ; MODEL_OK ×24 ; 88 appels, 16 recherches web, 1,0688 USD ; P1 SOUTENUE ; couverture_preuves N_A.

## Chapitre 8 — banc à budget d'octets balayé (256 o / 1 Ko / 8 Ko) : expérience 370 (mission 302)
Structure et fonctionnement : protocole p002 contrôlé ; UN SEUL facteur manipulé : budget_octets (4 octets par item, 4 octets par paramètre float32). Bras (a) table d'exemplaires de capacité DÉRIVÉE du budget (capacite_effective = budget_octets // 4) ; bras (b) réseau à paramètres partagés. Expérience 370, EXPERIMENT_VALID. Témoin mécanique I7 NON EXÉCUTABLE (seed=None 36/36). Prototype INCHANGÉ.
Propriétés testées et résultats :
- Lecture réelle de --budget_octets et écriture de capacite_effective — VALIDÉ : n_evictions = 36 / 35 / 36 à 256 o ⇒ la capacité AGIT sur le compteur.
- Identité bit-à-bit du triplet de la table entre capacité 64 et 10⁶ et entre les trois budgets — ÉTABLI : aucune métrique ne voit la capacité ⇒ bras table NON sous contrainte effective à l'évaluation.
- Portée forte d'I4 — RESTREINTE : constance DÉDUCTIBLE DU CODE AVANT EXÉCUTION ⇒ tautologie instrumentale, pas mesure.
- Paramètre d'éviction — INSTRUMENT À RÉPONSE BINAIRE ET NON MONOTONE EN CAPACITÉ ; témoin « non-effet du budget » — RETIRÉ (témoin de CÂBLAGE) ; variabilité par graine du réseau apparié NON PUBLIÉE.
- Statut du livrable 302 — LIVRABLE_OK ; DRIFT_MINOR ; canonical_model dégradé ; 155 appels, 3 recherches web, 1,7322 USD ; quatorze « statuts périmés » (R231).

## Chapitre 9 — désignation de la suite et proposition 304 (mission 303)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0. Objet désigné (proposition 304) : faire de la fonction de lecture un facteur explicite du banc à budget d'octets et publier la courbe de capacité avec seed et variabilité par graine.
Propriétés testées et résultats :
- Bilan des acquis (I1) — état REPRIS ; segment 302 — DÉRIVE : trois artefacts d'instrumentation sans mesure de l'objet.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT : fonction de lecture déterminante de la capacité observable (arXiv:2605.05189) ; appariement en octets (Equal-Byte MDPI 8(7) 212) ; condition d'interférence de CLS (Kumaran/Hassabis/McClelland 2016) — trois [CLAIM_SUPPORTE].
- Nouveauté du contraste « table vs réseau à budget apparié » — ÉTROITE ET POSSIBLEMENT ARTEFACT DU PROTOCOLE JOUET ; une courbe plate FERME le fil.
- Statut du livrable 303 — LIVRABLE_OK ; DRIFT_NONE ; MODEL_OK ×15 ; 63 appels, 4 recherches web, 0,7291 USD ; P1 SOUTENUE (10 décisions).

## Chapitre 10 — banc à facteurs croisés lecture × tir sous budget d'octets compté : expériences 371, 372, 373 (mission 304)
Structure et fonctionnement : protocole p002 contrôlé ; plan croisé lecture ∈ {exacte, PPV} × tir ∈ {motifs vus, motifs à clé évincée}, capacité croissante (4 / 8 / 16), politique v007. Trois expériences VALID relues : 371 (144 enregistrements), 372 (36), 373 (144). Livrable : LIVRABLE_HOLD.
Propriétés testées et résultats :
- Lecture exacte « plate » quand la PPV décroche — RÉFUTÉE COMME MESURE : le code exécuté de 372 bruite les clés dans les DEUX phases et pour les DEUX lectures ⇒ population MÉCANIQUEMENT NULLE (défaut R302 rejoué).
- Séparation des deux facteurs (lecture × tir) — NON RÉALISÉE dans 371 : aucun paramètre tir ; compteurs IDENTIQUES entre tirs sur 144 lignes.
- Mesure de retention dans 371 — DÉFAUT DE MESURE : un tir « clés évincées » valant 0 sur une table où RIEN n'est évincé ne porte pas sur la population de son nom ; dénominateurs NON PUBLIÉS.
- Facteur lecture — AGIT sur retention_pop_fixe : exacte vs PPV diffèrent sur 36/36 paires appariées (373) ; « lecture inerte » RÉFUTÉ (R315) ; evaluer() COMPARE v[:dim_valeur] seulement (R314).
- PPV sur clés PARTIELLEMENT ABSENTES (373) — valeur stockée PARTAGÉE entre clés : un gain de rétention PPV n'est pas établi comme gain de mémoire (R313) ; bruit_cle ∈ {0,2} ALGÉBRIQUEMENT NEUTRALISÉ (R312).
- Question 304 — NON TESTÉE et NON RÉFUTÉE ; décision P1 ABSENTE au format canonique ⇒ HOLD ×2.

## Chapitre 11 — banc d'écriture N items dans une table bornée à capacité fixe 12 (politique v007) : expériences 375, 376, 377 (mission 308)
Structure et fonctionnement : N ∈ {12, 24, 48, 96} items écrits dans une table bornée à capacité FIXE 12 sous politique v007 ; rétention mesurée sur un ensemble de requêtes à cardinal FIXE et PUBLIÉ (n_indices_retention = 12), comptage SÉPARÉ présentes / évincées ; 3 graines. VALID relues : 375 (24 lignes), 377 (48 lignes). Chiffres de banc ; ne sont PAS des résultats du prototype. Livrable : LIVRABLE_HOLD.
Propriétés testées et résultats :
- Mécanisme d'éviction actionné par N (375) — VALIDÉ : n_evictions croît de 0 à 84 avec N.
- Rétention des clés PRÉSENTES mesurable à dénominateur fixe (375) — NON : n_cles_presentes ∈ {0,1,2,3,4} sur 12 requêtes constantes, dénominateur EFFECTIF moyen 4,6 ⇒ INSTRUMENT AVEUGLE (R306).
- Les trois retention_presentes = 0.0 de 375 — PAS une érosion : coïncident avec n_cles_presentes = 0 (convention 0.0).
- retention_presentes de 376 (48/48) — 1.0 PAR CONSTRUCTION ⇒ érosion TOUJOURS NON ACTIONNÉE ; bruit_cle ∈ {0,2} INERTE ; tirage des clés CORRECT (7 vs 1 à N = 96).
- retention_evincees ≡ 0 pour N > N0 — RÉFUTÉE (R320) ⇒ pas d'interprétation de COURBE.
- Identification des graines dans 377 — NON ATTESTÉE : seed = None sur 48/48 lignes ; décroissance de la rétention en NOMBRE D'ÉCRITURES — NON TESTÉE.
- Désambiguïsation volume d'écritures vs working set (arXiv:1804.01972) — ALTERNATIVE FALSIFIANTE NON TESTÉE ; témoin « sans mémoire » de 377 — compteurs identiques au bras normal ⇒ PAS un témoin de la variable manipulée (R319/R321).
- Statut du livrable 308 — LIVRABLE_HOLD ; DRIFT_NONE ; MODEL_OK ×36 ; 173 appels, 7 recherches web, 1,6338 USD ; 103 VALID non relues ni écartées.

## Chapitre 12 — désignation de la suite et proposition 312 (mission 311)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0, aucune expérience relue (N_A ; 66 VALID non relues ni écartées). Objet désigné (proposition 312) : candidate v018 sous p002, éviction HYBRIDE fréquence+récence, critère principal = ÉROSION INTRA-VERSION comparée à v007 (−0.5000 / −0.5000) ; régime A/B.
Propriétés testées et résultats :
- Bilan des acquis (I1) — état REPRIS ; prototype INCHANGÉ (v007 référence).
- Verdict de constructivité du segment écoulé (I1) — CONSTRUCTIF : le banc 379 a produit un défaut d'instrument VÉRIFIÉ (R325–R330).
- Novelty-check (I2) — CONDUIT ET SOURCÉ : famille « hybrid » CATALOGUÉE (arXiv:2112.06671 [URL_OK]) ; cascade multi-échelles (Fusi, Drew & Abbott 2005 [CLAIM_SUPPORTE]) ; décroissance type ACT-R [CLAIM_SUPPORTE].
- Antériorité de la rétention d'une table bornée — ÉTABLIE (Byrne arXiv:1804.01972 [CLAIM_SUPPORTE]) ; originalité du volet « lecture par 1-PPV » BORNÉE (Rossi et al., INFOCOM 2022 [CLAIM_SUPPORTE]).
- Statut du livrable 311 — LIVRABLE_HOLD (seul bloquant : inference_validation) ; DRIFT_NONE ; P1 SOUTENUE (9 décisions) ; 51 appels, 7 recherches web, 0,5927 USD.

## Chapitre 13 — banc T0 sur Dyck (316–326) et bras après-A graine 0 (333)
Structure et fonctionnement : banc T0 — décodeur Transformer PyTorch pur (≈ 0,3–1 M paramètres, dérivé de GPT-2-small, sans réseau), entraîné de zéro sur des mots de Dyck à profondeur bornée k ∈ {2,4,8}, block_size 64, n_pas ≈ 150–200, budget ≤ 120 s par exécution, une exécution par profondeur ; precision_init mesurée avant tout pas de gradient dans la même fonction d'évaluation que precision_finale ; tokens_vus EFFECTIF ; seuils : saturee si min(precision_finale) > 0,95 ; hasard si POUR CHAQUE point precision_finale − precision_init < 0,05 ; sinon variee. Régime A. **384, EXPERIMENT_VALID, hyp. 531 — seule expérience Dyck valide au registre (reconfirmé en 326 et 333).** 325–326 : élargissement, aucune expérience valide. 333 : bras APRÈS-A graine 0 (pilote 389, hyp. 533, cle_etat « q4-a-g0 ») — phase A = entraîner A (n_paires=8) 1500 pas + `etat/checkpoint.npz` + `etat/sha256-checkpoint.txt` ; phase B = recharger, vérifier formes et SHA-256, entraîner B (n_paires=16) 400 pas avec `seuil_p1` = 0,597677 en argument ; contrat à PLAN UNIQUE (aucun témoin, aucune valeur contrastée — cause de l'INVALID de 390).
Propriétés testées et résultats :
- Justification du banc T0 (316–322) — TRANCHÉE (I1) ; ne pas rouvrir.
- Exécution du banc T0 (323) — NON TESTÉE : P1 = NON_TESTEE (24 décisions) ; aucun dossier de run.
- Boucle infinie du générateur sur k=2 (322) — DIAGNOSTIC : 11 mots seulement de profondeur exactement 2 avec n_paires ∈ [2,4] pour N=256 ⇒ boucle sans fin ; sonde tuée à 120 s.
- Timeout de la sonde (323) — NON DÉPARTAGÉ : génération bloquante vs trois entraînements sous un seul plafond.
- Plan « un script unique bouclant sur k ∈ {2,4,8} » — RÉFUTÉ : plafond de 10 exécutions ; une exécution = une valeur de la variable manipulée.
- Grille {2,4,8} et longueur (n_paires ∈ [k,2k]) — CONFONDANT PUBLIÉ, non corrigé (I1).
- EXÉCUTION DU BANC T0 (324, exp. 384, hyp. 531) — **VALIDÉ** : EXPERIMENT_VALID ; critère d'I6 ATTEINT ; une exécution par profondeur plus témoin gelé.
- Grille de 384 — k=2 : 0,2599 → 0,8366 ; k=4 : 0,1489 → 0,8075 ; k=8 : 0,1497 → 0,7437 ; témoin gelé 0,2599 → 0,2599 (`ecart` 0,0) ; support_distinct 11 / 657 / 3 767 393 ; loss_init ≈ ln 5 (V=5).
- Verdict par point (seuils I4) — **variee** : aucun point saturee, aucun point au hasard.
- Conformité du code exécuté de 384 — VALIDÉ : même fonction d'évaluation pour init et finale ; les 12 noms de `poids_concernes` réassignés par `-=` sous `torch.no_grad()` ; `lr_effectif = 0.0 if gele else LR`.
- Pente (0,837 → 0,808 → 0,744) — DESCRIPTIVE, jamais critère de verdict ; critère ABANDONNÉ.
- Confondance profondeur↔longueur et budget de tokens non apparié (1 201 650 vs 335 330 à n_pas égal) — LIMITE PUBLIÉE.
- **TRIPLE CONFONDANCE (325) — INFÉRENCE VÉRIFIÉE** : la pente mélange profondeur, longueur ET taille du support distinct ; n_paires ~ U[k,2k] ⇒ longueur moyenne ≈ 3k ; support distinct = fonction STRICTE de k ; tokens_vus ×3,6 ; signe conservateur. Une grille corrigée doit fixer `n_paires` ET publier `support_distinct_par_point` comme covariée.
- Une seule graine (0), quatre points — LIMITE PUBLIÉE : pas une courbe ; precision_init ≠ hasard analytique (R332).
- Comparaison à une courbe publiée sur la profondeur — NON TESTÉE ; contre-exemple versé (rapport LLF Paris [CLAIM_SUPPORTE]) : dégradation OOD par LONGUEUR, quasi plate en profondeur.
- Anomalie d'outillage — `lire_resultats(384, par_graine=true)` ne rend qu'un enregistrement ; `inventaire_experiences(cycle=531)` rend « aucune expérience » (l'argument est un CYCLE : hyp. 531 → cycle=317).
- Expérience 323 — écartée comme preuve ; 383 non citable.
- **ÉLARGISSEMENT (325) — NON TESTÉ : 385 EXPERIMENT_INVALID ; P1 = INVALIDE_METHODOLOGIQUEMENT** ; valeurs 0,7039 / 0,7354 ÉCARTÉES ; ≥ 0,90 NON TESTABLE PAR DESIGN ; ≤ 0,50 NON ATTEINT.
- Corrections d'instrument recommandées en 325 (aucune réfutée) : grille à contraste ; mise à jour unifiée ; `variation_norme_blocs` par phase ET `grad_norme_blocs_moyenne` ; `eval_rng` commun ; support publié et déclaré confondant ; `n_pas` dimensionné depuis la sonde ; publication de `precision_par_position`, `niveau_hasard_par_position` et |V|.
- Mécanisme du non-mouvement de `blocs` — NON DÉPARTAGÉ : liste de paramètres incomplète vs gradient nul par construction.
- Pente ou zéro en profondeur — NON CONCLU (n=3 graines).
- Budget insuffisant — reste [HYPOTHESE] (arXiv:2603.02238v2 [CLAIM_SUPPORTE] : bornes en LONGUEUR).
- Dispersion — ddof=0 ; `precision_init_ecart` ≈ 0,10 à k=8, soit 8× `precision_finale_ecart` ⇒ non comparable.
- Statut du livrable 325 — LIVRABLE_OK ; DRIFT_NONE ; P1 = INVALIDE_METHODOLOGIQUEMENT ; 171 appels, 2 recherches web, 1,6035 USD ; 1 « statut périmé » (exp. 357).
- **MISSION 326 — AUCUN FAIT NOUVEAU** : P1 = INVALIDE_METHODOLOGIQUEMENT ; AUCUNE expérience soumise ; quota 5/6 INTACT ; 384 reste EXPERIMENT_VALID (« statut périmé » ×6, R231).
- Acquis conservés de 326 : tokens_vus = n_pas × BATCH × (2n+1) (la lecture ×2n est ÉCARTÉE) ; 2/(2n+1) n'est pas une « précision du hasard » (R332), seulement une borne de CLASSE MAJORITAIRE ; départage timeout de génération vs timeout de boucle NON TRANCHÉ ; NON TESTÉS : n_pas=1 à n=32 sous 120 s, couverture de `collate` sur 65 positions, marge de pos_emb[:65] à MAXLEN=65, acceptation de `variables_controlees` en liste.
- Statut du livrable 326 — LIVRABLE_OK ; DRIFT_NONE ; P1 = INVALIDE_METHODOLOGIQUEMENT ; 98 appels, 4 recherches web, 0,8300 USD ; « statut périmé » ×6 (exp. 384).
- **MISSION 333 — Q4 bras après-A graine 0 : AUCUN FAIT NOUVEAU AU REGISTRE.** P1 = **NON_CONCLUANTE** ; 1 soumission sur 2 consommée (phase A, tour 1) ; la soumission a ÉCHOUÉ SUR TIMEOUT **AVANT EXÉCUTION** : 0 enregistrement, aucun dossier de run, AUCUN checkpoint, AUCUNE empreinte SHA-256, AUCUNE courbe B ; phase B jamais soumise (le tour 4 ne dépense pas la 2/2).
- **Cause du timeout de 333 — NON DIAGNOSTIQUÉE** : deux candidats non départageables — budget d'évaluation (75 évaluations / ~30 000 forwards) vs surcoût d'entraînement ; le code généré au tour 2 n'est pas relisible. L'estimation FLOPs du Critique (ratio ≈ 3,75 ; ≈ 3,32 avec `eval_tous=60`, soit −11 %) est une BORNE D'ORDRE DE GRANDEUR, PAS une mesure de secondes.
- Levier `eval_tous` comme remède au timeout — ABANDONNÉ.
- « Acquis technique de reproductibilité » (checkpoint, rejeu du SHA-256) — **ABANDONNÉ** : aucun checkpoint n'a été écrit.
- Risque de réécriture du `metrics.json` (75 clés `_labo.metriques` héritées de 389 contre le dict à quatre clés exigé) — NON VÉRIFIÉ ; **NON CAUSAL** dans l'échec constaté (timeout AVANT exécution) ; à neutraliser par consigne explicite dans toute mission future.
- Dépense de la dernière soumission — NON TRANCHÉE entre Critique et Documentaliste ; le tour 4 ne dépense pas ; les compteurs sont PAR SESSION ⇒ une soumission non dépensée n'est pas perdue pour la science.
- Resoumission à l'identique sans diagnostic — ÉCARTÉE.
- Point de reprise pour la session suivante — « 1/2 consommé, 0 artefact, cause inconnue » (et non « phase A tentée »), avec contrainte explicite : budget de pas compatible avec la sonde 120 s (R334) OU évaluation découplée de l'entraînement.
- Verdict Q4 local — RÉSERVÉ : la paire P1 complète exige les graines 1-2 (hors périmètre, I7) ; SOUTENUE/REFUTEE non recevables sur une seule graine.
- Métrique `tokens_au_seuil` en phase B — métrique NOUVELLE de cette exécution, `seuil_p1` passé en argument littéral ; NON TESTÉE.
- Statut du livrable 333 — LIVRABLE_OK ; DRIFT_NONE ; MODEL_OK ×12 ; P1 = NON_CONCLUANTE ; 44 appels modèles, 0 recherche web, 0,3791 USD ; aucun incident ; couverture_preuves N_A (aucune expérience valide relue) ; « statuts périmés » ×3 (exp. 389 ×2, 387, R231) ; 120 VALID non relues ni écartées.
- Aucun bras curriculum/Q1 lancé (hors périmètre), aucune nouvelle hypothèse.
