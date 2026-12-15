# SYNTHESE-TECHNIQUE — état après mission 314

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat. Détails : SYNTHESE-BANALISEE.md.

Note 314 : mission de DÉSIGNATION et de BILAN (quota 0, aucune expérience relue, couverture_preuves N_A). Livrable : LIVRABLE_REJECTED — P1 SOUTENUE (Concepteur), deux composants bloquants : drift DRIFT_MAJOR et active_question_alignment MISALIGNED (la pièce finale ne traite pas la dernière question active). Autres gates PASS ; MODEL_OK ×24 ; 52 appels, 8 recherches web, 0,5318 USD ; aucun incident ; aucune inférence déclarée. Prototype INCHANGÉ (v007 référence). Note d'opérateur (14/12/2026) : fil memoire-test CLOS (v007 archivée) ; la boucle reprend sur la PHASE 0 du PROGRAMME-RECHERCHE-20261214.md — CONSTRUIRE LE BANC T0 (chapitre 13).

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée.
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; 330 INVALIDE_METHODOLOGIQUEMENT.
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
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 tirage × rejeu ; 332 σ sur les poids ; 335 (VALID, 32 cellules) ; 337 (INVALID) ; 340 (VALID, 16×3) ; 341 (VALID, 16×2) ; 342 (VALID, 32×3) ; 343 ; 344 (VALID, 2 × 32).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; « double différence cachée » RÉFUTÉ ; témoin 'figee' DISCRIMANT mais NON VALIDANT.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ (206) : GEL TOTAL 17/17 (R220).
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; inférence d'effet d'ordre RETIRÉE (218).
- Identité de tâche entre ordres dans 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ ; seed vide 32/32 ; retention_pos3 = 0 sur 32/32.
- 337 — budget substitué NON CERTIFIÉ ; dose NON APPARIÉE ; SIGNE INVERSE entre ordres ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 ×.
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507) ; d_acq NON CERTIFIÉ (0.0913, 14/16).
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs (32/32) ; fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; MSE écrites AVANT la phase C ⇒ bit-identiques PAR CONSTRUCTION.
- 344 — non-identifiance VALIDÉE : deux métriques bit-identiques sur 32 graines.
- Attribution des trois INVALID (337, 338, 339) au gate — RÉFUTÉE : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 5 — prototype memoire-test (p002) : versions v002–v017

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype memoire-test sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]] ; hash_runner d9a3dc34c264f576). Table associative bornée à 12 clés (1-PPV Hamming). v007 RÉFÉRENCE ; v003–v006, v008, v009, v011–v013, v016, v017 evaluee ; v010/v014/v015 executee_echec. Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0. Référence au 314 : INCHANGÉE — fil CLOS par décision d'opérateur, v007 archivée.
Propriétés testées et résultats :
- Cardinal de TABLE (357, VALID) — 4 → 8 → 12, plafonné à 12 ; témoin table_vierge = [0,0,0] ; round-trip 12/12.
- Instrumentation de l'éviction (n_evictions) — NON TESTÉE dans 357 (R293) ; 359 INVALID ; instrumentée en 375/377 (ch. 11).
- acquisition comme rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle).
- cout de 357 — INVALIDE comme coût : CARDINAL ⇒ retiré des garde-fous (270) ; ≠ cout du registre p002 (R295).
- retention de 357 (266) — ensemble CROISSANT sur table plafonnée ⇒ décroissance ATTENDUE PAR CONSTRUCTION.
- Dénominateur PAR ÉTAPE de rts dans 357 (279) — ÉTABLI : 0/4/8 ; v007 +0.1667 ⇒ 0.9167 = 11/12.
- v005 (acq −0.3000, rts +0.3333) ; v006 (275, rts +0.3333, rts_denominateur NON ATTESTÉ).
- v007 evaluee (278) — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; promue RÉFÉRENCE.
- v008 evaluee (281) — Hopfield moderne : retention −0.1382, rts −0.4286 ⇒ domination RÉFUTÉE.
- Bancs 358 et 359 (279) — EXPERIMENT_INVALID ; 359 : boucle d'entraînement défaillante (R299) ; témoin de hasard = DIVERSITÉ (R300).
- Pente intra-version de v007 (282) — retention −0.5000, rts −0.5000 : phénomène GÉNÉRIQUE (stability gap) ; mesure à dénominateur CONSTANT NON DISPONIBLE (arXiv:2606.27634 [CLAIM_SUPPORTE]).
- Érosion intra-version de v007 RELUE en 311 sur la source de vérité — CONFIRMÉE : −0.5000 sur retention ET retention_tache_suivie, 1re→dernière étape sous p002.
- v013 evaluee (292) — rts −0.4286, autres 0.0000 ⇒ NON AMÉLIORANTE ; FAITS DE RUNNER.
- v014 et v015 (294) — executee_echec, même ligne shape_base.py:289 ; disparition en v016 n'établit PAS la cause (R308).
- v016 evaluee (294) — RÉGRESSION TRIPLE : acq −0.6, retention −0.3618, gen −0.8 (R307).
- v008 → v016 sans gain — ÉTABLI : aucune candidate pareto-améliorante au-delà de v007.
- v017 evaluee (298) — AUCUN chiffre opposable ⇒ FAIT DE RUNNER.
- Granularité de la matrice R sous p002 (299) — NON ÉTABLIE ⇒ population de témoin écrite d'avance = POSTULAT.
- Lisibilité de etat/v007/ (299) — NI ÉTABLIE NI EXCLUE (R267).
- retention comme décrue d'oubli PURE (299) — NON : inclut la tâche 1 REJOUÉE.
- Capacité 12 pour 5×4 motifs sous p002 — borne LITTÉRAIRE non testée (ICLR 2026 [URL_OK]) ; NON TESTÉ.
- Production d'une SÉRIE PAR ÉTAPE par soumettre_candidature (311) — NON ATTESTÉE par retour d'outil.
- Érosion intra-version visée par la proposition 312 (v018, éviction hybride) — NON TESTÉE ; fil CLOS en 314.

## Chapitre 6 — bancs hors runner, artefact 363 et désignations 285–299
Structure et fonctionnement : banc base FIXE vs CROISSANTE sur v007 (285) ; artefact 363 (286/291/292) ; table de motifs ⊕ couche linéaire, v009–v012 (287) ; désignations 288–292 ; proposition 296 (295, 296) ; v017 (298) ; proposition 300 (299).
Propriétés testées et résultats :
- Témoin d'appariement I5 du banc 285 — ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE.
- Artefact 363 — 8 clés ; capacite_effective, n_evictions, temoin_identite ABSENTES ; retention_detail_par_tache ne remplace PAS la matrice R[i,j] ⇒ fil « instrumentation auto-portée » CLOS ; écart-type inter-graines NUL.
- v009/v011/v012 (287) — RÉSULTAT NON ÉTABLI : aucun delta au-delà de 0.02 ; mécanisme du zéro NON DÉPARTAGÉ ; code de v012 NON LU.
- 289 — DÉRIVE : contrôles (a)–(f) TOUS NON RENDUS ; 290 (365) EXPERIMENT_INVALID.
- 291 — novelty-check CONDUIT : arXiv:2209.08660 [CLAIM_SUPPORTE] ; motif INVALID « métrique déclarée jamais écrite » CONFIRMÉ sur six bancs.
- 292 (366, VALID) — fil « table⊕couche / v008–v013 » CLOS par NÉGATIF PROPRE.
- 295 — DÉRIVE : décrue déjà tranchée (282) reproposée, quota 0 ; novelty-check SOURCÉ (arXiv:2407.09702, arXiv:2605.10236v4).
- 296 — P1 NON_CONCLUANTE ×24, LIVRABLE_OK ; « capacité binaire bornée à O(d) » RÉFUTÉ ; ESN et Avalanche NON EXÉCUTÉS ; statuts invalides en séance NON RETENUS (R231).
- 298 (v017) — AUCUN chiffre opposable ; cause du zéro INCONNUE ; attribution via v016 RÉFUTÉE.
- 299 — CONSTRUCTIF ; matrice R rétrospective DÉJÀ ÉTABLIE et STANDARD (GEM, pyCLAD, srvCodes, GradMem) ; LIVRABLE_HOLD sur inference_validation.

## Chapitre 7 — désignation de la suite et proposition 302 (mission 301)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0, aucune expérience relue. Objet désigné (proposition 302) : concurrence à budget d'octets apparié entre table associative bornée (v007) et réseau apprenant composé, régime A/B.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES ⇒ état repris, non ré-établi.
- Verdict de constructivité du segment écoulé — DÉRIVE rendue explicitement ; la 302 est une CORRECTION DE CAP.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT ET SOURCÉ : arXiv:1706.08840 et protocole de non-infériorité à budget EN OCTETS (MDPI 2026) [CLAIM_SUPPORTE] ; sept [URL_OK].
- Antériorité — PARTIELLEMENT ÉTABLIE : « réseau + rejeu bat-il une baseline ? » n'est PAS acquis en général.
- Appariement « en items » de p002/p003 — INSUFFISANT ⇒ l'appariement en octets devient la forme exigée.
- Statut du livrable 301 — LIVRABLE_OK ; DRIFT_NONE ; MODEL_OK ×24 ; 88 appels, 16 recherches web, 1,0688 USD ; P1 SOUTENUE ; couverture_preuves N_A.

## Chapitre 8 — banc à budget d'octets balayé (256 o / 1 Ko / 8 Ko) : expérience 370 (mission 302)
Structure et fonctionnement : protocole p002 contrôlé ; UN SEUL facteur manipulé : budget_octets (4 octets par item, 4 octets par paramètre float32). Bras (a) table d'exemplaires de capacité DÉRIVÉE du budget (capacite_effective = budget_octets // 4) ; bras (b) réseau à paramètres partagés. Expérience 370, EXPERIMENT_VALID. Témoin mécanique I7 (v007) NON EXÉCUTABLE (seed=None 36/36). Prototype INCHANGÉ.
Propriétés testées et résultats :
- Lecture réelle de --budget_octets et écriture de capacite_effective — VALIDÉ : n_evictions = 36 / 35 / 36 à 256 o ⇒ la capacité AGIT sur le compteur.
- Identité bit-à-bit du triplet de la table entre capacité 64 et 10⁶ et entre les trois budgets — ÉTABLI : aucune métrique ne voit la capacité ⇒ bras table NON sous contrainte effective à l'évaluation.
- Mécanisme de cette invariance — SUPPOSÉ (clé exacte + rng_train recréé identiquement) ; NON ISOLÉ par témoin dédié.
- Portée forte d'I4 — RESTREINTE : constance DÉDUCTIBLE DU CODE AVANT EXÉCUTION ⇒ tautologie instrumentale, pas mesure.
- Forme de la courbe de désavantage relatif (table − réseau) en budget — NON TESTÉE.
- Paramètre d'éviction — INSTRUMENT À RÉPONSE BINAIRE ET NON MONOTONE EN CAPACITÉ ; « paramètre déclaré mais mort » REQUALIFIÉ.
- Témoin « non-effet du budget » sur le réseau 660 o — RETIRÉ : trois valeurs identiques ⇒ témoin de CÂBLAGE.
- Témoin mécanique I7 (v007, seuil_rel 0.02) — NON EXÉCUTÉ : seed=None sur 36/36 lignes (R267).
- Variabilité par graine du réseau apparié — NON PUBLIÉE comme telle.
- Incohérence I2 / I6(c) (2048 paramètres pour 60 paires à 8 Ko) — NON TRANCHÉE.
- Statut du livrable 302 — LIVRABLE_OK ; DRIFT_MINOR ; canonical_model dégradé ; 155 appels, 3 recherches web, 1,7322 USD ; P1 SOUTENUE ; quatorze « statuts périmés » (R231).

## Chapitre 9 — désignation de la suite et proposition 304 (mission 303)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0, aucune expérience relue. Objet désigné (proposition 304) : faire de la fonction de lecture un facteur explicite du banc à budget d'octets et publier la courbe de capacité avec seed et variabilité par graine.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES ⇒ état REPRIS et non ré-établi.
- Verdict de constructivité du segment 302 — DÉRIVE : trois artefacts d'instrumentation sans mesure de l'objet.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT : fonction de lecture déterminante de la capacité observable (arXiv:2605.05189) ; appariement en octets (Equal-Byte MDPI 8(7) 212) ; condition d'interférence de CLS (Kumaran/Hassabis/McClelland 2016) — trois [CLAIM_SUPPORTE].
- Nouveauté du contraste « table vs réseau à budget apparié » — ÉTROITE ET POSSIBLEMENT ARTEFACT DU PROTOCOLE JOUET ; une courbe plate FERME le fil.
- Antériorité de la fonction de lecture sur substrat neuronal dense — ÉTABLIE (NeurIPS 2024 [URL_OK]) ⇒ transposition, pas re-test.
- Statut du livrable 303 — LIVRABLE_OK ; DRIFT_NONE ; MODEL_OK ×15 ; 63 appels, 4 recherches web, 0,7291 USD ; P1 SOUTENUE (10 décisions).

## Chapitre 10 — banc à facteurs croisés lecture × tir sous budget d'octets compté : expériences 371, 372, 373 (mission 304)
Structure et fonctionnement : protocole p002 contrôlé ; plan croisé lecture ∈ {exacte, PPV} × tir ∈ {motifs vus, motifs à clé évincée}, capacité croissante (4 / 8 / 16), politique v007. Trois expériences VALID relues : 371 (144 enregistrements), 372 (36), 373 (144). Livrable : LIVRABLE_HOLD.
Propriétés testées et résultats :
- Lecture exacte « plate » quand la PPV décroche — RÉFUTÉE COMME MESURE : dans 372 le code exécuté bruite les clés dans les DEUX phases et pour les DEUX lectures ⇒ lire(...,'exacte',...) renvoie valeur_defaut PAR CONSTRUCTION ; population MÉCANIQUEMENT NULLE (défaut R302 rejoué).
- Séparation des deux facteurs (lecture × tir) — NON RÉALISÉE dans 371 : aucun paramètre tir dans generer_graine ; n_requetes_cle_exacte_absente et n_evictions IDENTIQUES entre tirs sur 144 lignes.
- Mesure de retention et retention_tache_suivie dans 371 — DÉFAUT DE MESURE : un tir « clés évincées » valant 0 sur une table où RIEN n'est évincé ne peut pas porter sur la population de son nom ; dénominateurs n_indices NON PUBLIÉS.
- Facteur lecture — AGIT sur retention_pop_fixe : exacte vs PPV diffèrent sur 36/36 paires appariées à n_cles_presentes_dans_table identique (373). « Le facteur lecture est inerte » RÉFUTÉ (R315).
- acquisition de 373 — HORS CHEMIN du facteur lecture : evaluer(..., 'exacte', 0, ...) codé en dur (R315).
- evaluer() de 373 — COMPARE v[:dim_valeur] seulement (R314).
- PPV sur clés PARTIELLEMENT ABSENTES (373) — valeur stockée PARTAGÉE entre clés : un gain de rétention PPV n'est pas établi comme gain de mémoire (R313).
- bruit_cle ∈ {0,2} dans 373 — ALGÉBRIQUEMENT NEUTRALISÉ : n'agit pas sur famille_correcte (R312) ; moyennes par cellule coïncidentes ⇒ INDISCERNABILITÉ AGRÉGÉE, pas résultat.
- Question 304 — NON TESTÉE et NON RÉFUTÉE ; décision P1 ABSENTE au format canonique ⇒ HOLD ×2 ; huit conditions minimales d'un banc recevable énoncées.

## Chapitre 11 — banc d'écriture N items dans une table bornée à capacité fixe 12 (politique v007) : expériences 375, 376, 377 (mission 308)
Structure et fonctionnement : N ∈ {12, 24, 48, 96} items écrits successivement dans une table bornée à capacité FIXE 12 sous politique v007 ; rétention mesurée sur un ensemble de requêtes à cardinal FIXE et PUBLIÉ (n_indices_retention = 12), comptage SÉPARÉ présentes / évincées ; univers de clés n_cles_distinctes_max ∈ {24, 96} (375) et M (377) ; 3 graines. VALID relues : 375 (24 lignes), 377 (48 lignes). Chiffres de banc ; ne sont PAS des résultats du prototype. Livrable : LIVRABLE_HOLD.
Propriétés testées et résultats :
- Mécanisme d'éviction actionné par N (375) — VALIDÉ : n_evictions croît de 0 à 84 avec N.
- Rétention des clés PRÉSENTES mesurable à dénominateur fixe (375) — NON : n_cles_presentes ∈ {0,1,2,3,4} sur 12 requêtes constantes, dénominateur EFFECTIF moyen 4,6 ⇒ INSTRUMENT AVEUGLE (R306).
- Les trois retention_presentes = 0.0 de 375 — PAS une érosion : coïncident avec n_cles_presentes = 0 (dénominateur nul → convention 0.0).
- Récupération conditionnelle des présentes (375) — 1.0 sur toutes les conditions non dégénérées (5/5, 4/4, 5/5, 4/4, 6/6, 5/5, 4/4, 3/3).
- retention_presentes de 376 (48/48 lignes) — 1.0 PAR CONSTRUCTION (comparaison à la dernière valeur) ⇒ érosion TOUJOURS NON ACTIONNÉE.
- densité bruit_cle ∈ {0,2} dans 376 — INERTE (métriques identiques graine par graine).
- Tirage des clés dans 376 — CORRECT : n_cles_presentes varie avec M (7 vs 1 à N = 96).
- retention_evincees ≡ 0 pour N > N0 — RÉFUTÉE : à M=24, temoin=0, 0.25/0.333/0.417 (N=24), 0.417/0.5/0.583 (N=48), 0.5/0.5/0.333 (N=96) ; numérateur reconstruit variant avec la graine (R320).
- Statut de retention_evincees — GRIEF D'INTERPRÉTATION : mélange clés évincées avant/après réécriture ⇒ pas d'interprétation de COURBE.
- Identification des graines dans 377 — NON ATTESTÉE : seed = None sur 48/48 lignes.
- Décroissance de la rétention en NOMBRE D'ÉCRITURES — NON TESTÉE : aucun bras de 377 ne porte le critère I6.
- Désambiguïsation volume d'écritures vs working set (arXiv:1804.01972) — ALTERNATIVE FALSIFIANTE NON TESTÉE.
- Budget d'octets compté — NON MANIPULÉ dans 308.
- Témoin « sans mémoire » de 377 — compteurs identiques au bras normal ⇒ PAS un témoin de la variable manipulée (R319/R321).
- Décision P1 de la mission 308 — ABSENTE au format canonique ⇒ HOLD ×2.
- Statut du livrable 308 — LIVRABLE_HOLD ; DRIFT_NONE ; MODEL_OK ×36 ; 173 appels, 7 recherches web, 1,6338 USD ; 375 et 377 relues, 103 VALID non relues ni écartées.
- Ressources 308 — deux [CLAIM_SUPPORTE] (Folli et al. 2019, PMC7515255 ; arXiv:1804.01972) ; un [URL_INVALIDE] (DIP MIT ISCA 2007, 404).
- Leçons 308 — R317 satisfaite ; R318 NON APPLIQUÉE ; R319/R321 ; R320 appliquée.

## Chapitre 12 — désignation de la suite et proposition 312 (mission 311)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0, aucune expérience relue (N_A ; 66 VALID non relues ni écartées). Objet désigné (proposition 312) : candidate v018 sous p002, éviction HYBRIDE fréquence+récence, critère principal = ÉROSION INTRA-VERSION comparée à v007 (−0.5000 / −0.5000) ; banc isolé de distance de pile HORS PÉRIMÈTRE ; régime A/B.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES ⇒ état REPRIS ; prototype INCHANGÉ (v007 référence).
- Érosion intra-version de v007 relue sur la source de vérité — ÉTABLIE : −0.5000 sur retention et retention_tache_suivie, 1re→dernière étape sous p002.
- Verdict de constructivité du segment écoulé (I1) — CONSTRUCTIF : le banc 379 a produit un défaut d'instrument VÉRIFIÉ (R325–R330).
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT ET SOURCÉ : famille « hybrid » CATALOGUÉE (arXiv:2112.06671 [URL_OK] ; PURL 10113803 [URL_NON_CONFIRMEE]) ⇒ ne PAS re-démontrer « l'hybride bat LRU » ; cascade multi-échelles DOCUMENTÉE (Fusi, Drew & Abbott 2005 [CLAIM_SUPPORTE]) ; décroissance type ACT-R [CLAIM_SUPPORTE].
- Antériorité de la rétention d'une table bornée — ÉTABLIE (Ding & Zhong TR741 ; Byrne arXiv:1804.01972 [CLAIM_SUPPORTE]) : courbe en CAPACITÉ / distance de réutilisation.
- Originalité du volet « lecture par 1-PPV » — BORNÉE (Rossi et al., INFOCOM 2022 [CLAIM_SUPPORTE]).
- Inférence « la 312 vise v018 avec l'érosion intra-version comme critère » — VÉRIFIÉE par l'arbitre.
- Inférence « la courbe rétention×distance mesure une forme déjà prédite » — RETIRÉE à la demande de son auteur.
- Deux inférences opérationnelles implicites — OUVERTES au gate puis VALIDATED par l'arbitre ⇒ blocage de FORME.
- Statut du livrable 311 — LIVRABLE_HOLD (seul bloquant : inference_validation) ; DRIFT_NONE ; MODEL_OK ×15 ; P1 SOUTENUE (9 décisions) ; 51 appels, 7 recherches web, 0,5927 USD.
- Limite de la session 311 — le Model Guardian est déterministe et conservateur ; la complétude matérielle de la 312 restait à confirmer au lancement (non lancée : fil clos en 314).

## Chapitre 13 — banc T0 (phase 0 du programme) : proposition 315 (mission 314)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0, aucune expérience relue (N_A ; 66 VALID non relues ni écartées). Note d'opérateur (14/12/2026) : fil memoire-test CLOS (v007 archivée) ; la boucle reprend sur la PHASE 0 du PROGRAMME-RECHERCHE-20261214.md — CONSTRUIRE LE BANC T0 (budget 15–30 $, 2–3 jours). Objet proposé (proposition 315, P1 SOUTENUE) : petit Transformer décodeur style nanoGPT (licence MIT, ~0,3–1 M paramètres, contexte 64–128, CPU, torch CPU), entraîné de ZÉRO ; tâches synthétiques graduables (copie de séquences, Dyck/parenthèses équilibrées, arithmétique modulaire) ; protocole VERSIONNÉ (dimensions, pas, graines, métriques) ; baseline « ordre aléatoire » reproduite et publiée ; coût mesuré en tokens/exemples (pas en secondes) ; critère d'acceptation : même graine → mêmes courbes, et la baseline dépasse le hasard de façon nette sur au moins une tâche ; livrable banc-t0/ + rapport T0. Régime déclaré : A (développement).
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES ⇒ état REPRIS ; prototype INCHANGÉ (v007 référence) ; fil memoire-test CLOS par décision d'opérateur.
- Verdict de constructivité du segment écoulé (I1) — RENDU EXPLICITEMENT dans la pièce (CONSTRUCTIF pour le segment 311, dont le livrable 312 n'a pas été exécuté) ; la 315 est une CORRECTION DE CAP sur consigne d'opérateur.
- Novelty-check sourcé (I2) — CONDUIT : nanoGPT (karpathy/nanoGPT, licence MIT) [URL_OK] ; model.py — GPTConfig par défaut block_size 1024, vocab_size 50304, n_layer 12, n_head 12, n_embd 768 (≈124 M paramètres) ⇒ les valeurs du programme (0,3–1 M, contexte 64–128) exigent un GPTConfig RÉDUIT EXPLICITE [URL_OK] ; PyTorch Reproducibility [CLAIM_SUPPORTE] ; torch.use_deterministic_algorithms [URL_OK].
- Antériorité de la question testée — PARTIELLEMENT ÉTABLIE : « même graine → mêmes courbes » n'est promettable que dans la portée réelle de torch.use_deterministic_algorithms (sources de non-déterminisme multiples, limite entre versions/plateformes) ⇒ critère d'acceptation écrit sans sur-promesse [CLAIM_SUPPORTE].
- Tâche Dyck — NON TESTÉE ; statut laissé EXPLICITEMENT OUVERT dans la pièce (à matérialiser dans le protocole).
- Nombre de graines tenable dans le budget — EXPLICITEMENT OUVERT ; ne pas lire comme un acquis.
- Lecture de nanoGPT (model.py : licence, dépendances, config, GPTConfig) — NON FAITE : obligatoire avant toute expérience (invariant d'étude préalable), reste à faire au lancement.
- Baseline « ordre aléatoire » — NON TESTÉE : à reproduire et publier ; coût en tokens/exemples, pas en secondes.
- Statut du livrable 314 — LIVRABLE_REJECTED ; P1 SOUTENUE (Concepteur) ; bloquants : drift DRIFT_MAJOR et active_question_alignment MISALIGNED (la pièce ne traite pas la question active : le mécanisme de désignation par novelty-check sourcé) ; tous autres gates PASS ; MODEL_OK ×24 ; 52 appels, 8 recherches web, 0,5318 USD ; aucun incident ; aucune inférence déclarée ; quota 0, aucune expérience relue.
- Limite de la session 314 — le Model Guardian est déterministe et conservateur ; l'arbitre note que la pièce est cohérente en interne mais que c'est la complétude du modèle 315 qui est contrôlée, non le mécanisme de désignation visé par la question active.
