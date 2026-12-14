# SYNTHESE-TECHNIQUE — état après mission 304

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat. Acquis antérieurs détaillés : SYNTHESE-BANALISEE.md.

Note 304 : mission d'EXÉCUTION (table d'exemplaires à capacité bornée sous budget d'octets compté, croisant `lecture ∈ {exacte, PPV}` × `tir ∈ {motifs vus, clés évincées}`). Quatre expériences VALID relues (370–373) ; 103 VALID non relues ni écartées. **Livrable : LIVRABLE_HOLD** — aucune décision P1 au format canonique (`factual_validation` HOLD, `decision_scientifique` HOLD 1/1) ; autres gates PASS ; DRIFT_NONE ; MODEL_OK ×36 ; 246 appels, 8 recherches web, 2,5606 USD ; deux statuts périmés (371, 372 — R231). Prototype INCHANGÉ (v007).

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
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 tirage × rejeu ; 332 σ sur les poids ; 335 (VALID, 32 cellules) ; 337 (INVALID) ; 340 (VALID, 16×3) ; 341 (VALID, 16×2) ; 342 (VALID, 32×3) ; 343 (7 cellules × 32) ; 344 (VALID, 2 × 32).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; « double différence cachée » RÉFUTÉ ; témoin 'figee' DISCRIMANT mais NON VALIDANT.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ (206) : GEL TOTAL 17/17 (R220).
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; inférence d'effet d'ordre RETIRÉE (218).
- Identité de tâche entre ordres dans 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ ; `seed` vide 32/32 ; `retention_pos3` = 0 sur 32/32.
- 337 — budget substitué NON CERTIFIÉ ; dose NON APPARIÉE ; SIGNE INVERSE entre ordres ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; budget apparié NON DISCRIMINANT.
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507) ; d_acq NON CERTIFIÉ (0.0913, 14/16).
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs (32/32) ; sous-puissance 1.459 × ⇒ fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; deux MSE écrites AVANT la phase C ⇒ bit-identiques PAR CONSTRUCTION.
- 344 — non-identifiance VALIDÉE : deux métriques bit-identiques sur 32 graines.
- Attribution des trois INVALID (337, 338, 339) au gate — RÉFUTÉE : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 5 — prototype memoire-test (p002) : versions v002–v017

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]]). Table associative bornée à 12 clés (1-PPV Hamming). Registre : v003/v004/v005/v006/v008/v009/v011/v012/v013/v016/v017 `evaluee`, v007 RÉFÉRENCE, v010/v014/v015 `executee_echec`. Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0. **Référence au 304 : INCHANGÉE.**
Propriétés testées et résultats :
- Cardinal de TABLE (357, VALID) — 4 → 8 → 12, plafonné à 12 ; témoin `table_vierge` = [0,0,0] ; round-trip 12/12 sans aliasing.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉE : absente des métriques de 357 (R293) ; 359 INVALID.
- `acquisition` comme rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle).
- `cout` de 357 — INVALIDE comme coût : CARDINAL (`_n_cles`) ⇒ retiré des garde-fous (270) ; ≠ `cout` du registre p002 (284, R295).
- `retention` de 357 (266) — ensemble CROISSANT sur table plafonnée à 12 ⇒ décroissance ATTENDUE PAR CONSTRUCTION.
- Dénominateur PAR ÉTAPE de `rts` dans 357 (279) — ÉTABLI : 0/4/8 ; jamais 12 ; valeur finale v002 0.75, v007 +0.1667 ⇒ 0.9167 = 11/12.
- v003 EXCLUE de I6 ; v004 EXCLUE ; v005 `evaluee` (acq −0.3000, rts +0.3333) ; v006 `evaluee` (275, rts +0.3333, attribution NON ÉTABLIE : `rts_denominateur` NON ATTESTÉ).
- v007 `evaluee` (278) — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; promue RÉFÉRENCE.
- v008 `evaluee` (281) — Hopfield moderne éq. (28) : retention −0.1382, rts −0.4286 ⇒ domination de v008 sur v007 RÉFUTÉE.
- Bancs 358 et 359 (279) — EXPERIMENT_INVALID ; 359 : boucle d'entraînement défaillante (R299) ; témoin de hasard de 359 = DIVERSITÉ, pas probabilité (R300).
- Pente intra-version de v007 (282) — retention −0.5000, rts −0.5000 : phénomène GÉNÉRIQUE (*stability gap*), NON attribuable au prototype ; mesure à dénominateur CONSTANT NON DISPONIBLE (arXiv:2606.27634 [CLAIM_SUPPORTE]).
- v013 `evaluee` (292) — acq +0.0000, ret +0.0000, rts −0.4286, gen +0.0000, cout −0.0000 ⇒ NON AMÉLIORANTE ; compétence NON OPPOSABLE ⇒ FAITS DE RUNNER.
- Pente de rétention (question 292) — NON MESURÉE : deltas finaux seulement.
- v014 et v015 (294) — `executee_echec`, même ligne `shape_base.py:289` (`vstack`, 32 vs 64) ; la disparition du vstack en v016 n'établit PAS la cause (R308).
- v016 `evaluee` (294) — RÉGRESSION TRIPLE vs v007 : acq −0.6, retention −0.3618, gen −0.8 ⇒ NON AMÉLIORANTE (R307).
- v008 → v016 sans gain — ÉTABLI : aucune candidate pareto-améliorante au-delà de v007.
- v017 `evaluee` (298) — écriture par perte de reconstruction, capacité 12 inchangée : AUCUN chiffre opposable ⇒ FAIT DE RUNNER.
- Granularité de la matrice R sous p002 (299) — NON ÉTABLIE : `lire_prototype` publie « étapes : 5 » alors que p002 déclare 5 tâches × 3 pas ⇒ population de témoin écrite d'avance = POSTULAT.
- Lisibilité de `etat/v007/` (299) — NI ÉTABLIE NI EXCLUE (R267).
- `retention` comme décrue d'oubli PURE (299) — NON : inclut la tâche 1 REJOUÉE ⇒ mélange tâche rejouée et non rejouées.
- Capacité 12 pour 5×4 motifs sous p002 — « mémoire suffisante » = borne LITTÉRAIRE non testée (ICLR 2026 [URL_OK]) ; NON TESTÉ.

## Chapitre 6 — bancs hors runner, artefact 363 et missions de désignation 285–299 (chapitres fusionnés)
Structure et fonctionnement : banc base FIXE vs CROISSANTE sur v007 (285) ; artefact 363 (286/291/292) ; table de motifs ⊕ couche linéaire, v009–v012 (287) ; désignations et banc à contrat 288–292 ; proposition 296 (295, 296) ; v017 (298) ; proposition 300 (299).
Propriétés testées et résultats :
- Témoin d'appariement I5 du banc 285 — ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE.
- Artefact 363 — 8 clés seulement ; `capacite_effective`, `n_evictions`, `temoin_identite` ABSENTES ; `retention_detail_par_tache` ne remplace PAS la matrice R[i,j] ; témoin I5 ÉCHOUÉ ⇒ fil « instrumentation auto-portée » CLOS, NON rouvert ; écart-type inter-graines NUL.
- v009/v011/v012 (287) — RÉSULTAT NON ÉTABLI : aucun delta au-delà de 0.02 ; mécanisme du zéro NON DÉPARTAGÉ (cinq candidats) ; code de v012 NON LU.
- 289 — DÉRIVE : contrôles (a)–(f) TOUS NON RENDUS ; 290 (365) EXPERIMENT_INVALID.
- 291 — novelty-check CONDUIT : arXiv:2209.08660 [CLAIM_SUPPORTE] ; motif INVALID « métrique déclarée jamais écrite » CONFIRMÉ sur 364, 365, 358, 359, 360, 362.
- 292 (366, VALID) — v013 NON AMÉLIORANTE ; fil « table⊕couche / v008–v013 » CLOS par NÉGATIF PROPRE ; revue du code exécuté NON FAITE.
- 295 — DÉRIVE : décrue déjà tranchée (282) reproposée, aucun observable d'éviction, quota 0 ; novelty-check SOURCÉ (arXiv:2407.09702, arXiv:2605.10236v4).
- 296 — P1 NON_CONCLUANTE ×24, LIVRABLE_OK ; « capacité binaire bornée à O(d) » RÉFUTÉ ; ESN et Avalanche NON EXÉCUTÉS ; statuts invalides prononcés en séance NON RETENUS (R231).
- 298 (v017) — AUCUN chiffre opposable ; trois compteurs d'appariement NON publiés ; cause du zéro INCONNUE ; attribution via v016 RÉFUTÉE.
- 299 — CONSTRUCTIF ; granularité de R NON ÉTABLIE ; matrice R rétrospective DÉJÀ ÉTABLIE et STANDARD (GEM, pyCLAD, srvCodes, GradMem) ; LIVRABLE_HOLD sur `inference_validation`.

## Chapitre 7 — désignation de la suite et proposition 302 : bilan, constructivité, antériorité (mission 301)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0, aucune expérience relue (103 VALID non relues). Objet : prototype `memoire-test` sous p002 (v007 référence). Objet désigné (proposition 302) : concurrence à budget d'octets apparié entre mémoire associative tabulaire bornée (v007) et composant réseau apprenant composé, sur motifs corrélés, régime A/B.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES ⇒ état repris, non ré-établi.
- Verdict de constructivité du segment écoulé — DÉRIVE rendue explicitement et appuyée au registre et à la synthèse ; la 302 est une CORRECTION DE CAP.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT ET SOURCÉ : arXiv:1706.08840 et protocole de non-infériorité à budget EN OCTETS (MDPI 2026) [CLAIM_SUPPORTE] ; sept [URL_OK] (Avalanche arXiv:2104.00405 ; arXiv:2608.11690 ; tampon mémoire Neural Networks 2025 ; mémoire abondante ICLR 2026 ; arXiv:2610.29357 ; Cornell ; arXiv:2505.12960) — piste, pas preuve.
- Antériorité de la question testée — PARTIELLEMENT ÉTABLIE : « réseau + rejeu bat-il une baseline ? » n'est PAS acquis en général.
- Appariement « en items » de p002/p003 — INSUFFISANT au regard du protocole à budget en OCTETS ⇒ l'appariement en octets devient la forme exigée.
- Statut du livrable 301 — LIVRABLE_OK ; tous gates PASS ; DRIFT_NONE ; MODEL_OK ×24 ; 88 appels, 16 recherches web, 1,0688 USD ; P1 SOUTENUE (24 décisions) ; `couverture_preuves` N_A.

## Chapitre 8 — banc à budget d'octets balayé (256 o / 1 Ko / 8 Ko) : table d'exemplaires plafonnée vs réseau à paramètres partagés (mission 302)
Structure et fonctionnement : protocole p002 contrôlé ; UN SEUL facteur manipulé : `budget_octets`, lu réellement en argparse et balayé à 256 o / 1 Ko / 8 Ko. Conversion déclarée : 4 octets par item de table, 4 octets par paramètre float32. Deux bras : (a) table d'exemplaires de capacité DÉRIVÉE du budget (`capacite_effective = budget_octets // 4`, écrite dans metrics.json) ; (b) réseau à paramètres partagés. Expérience du cycle : **370, EXPERIMENT_VALID**. Témoin mécanique I7 (v007) : **NON EXÉCUTABLE** (`seed`=None sur 36/36). Prototype : INCHANGÉ.
Propriétés testées et résultats :
- Lecture réelle de `--budget_octets` et écriture de `capacite_effective` par budget — VALIDÉ : la capacité n'est plus la constante p002 (12) ; `n_evictions` = 36 / 35 / 36 à 256 o ⇒ la capacité AGIT sur le compteur d'éviction.
- Identité bit-à-bit du triplet publié par la table entre capacité 64 et 10⁶ (0 éviction) et entre les trois budgets — ÉTABLI : aucune métrique ne voit la capacité sur ce bras ⇒ le bras table n'est PAS sous contrainte effective à l'évaluation.
- Mécanisme de cette invariance — SUPPOSÉ (clé exacte + `rng_train` recréé identiquement par cellule) ; NON ISOLÉ par un témoin dédié.
- Portée forte d'I4 (« non-croisement mesuré sur la table ») — RESTREINTE : constance DÉDUCTIBLE DU CODE AVANT EXÉCUTION ⇒ tautologie instrumentale, pas mesure.
- Forme de la courbe de désavantage relatif (table − réseau) en budget, bras table — NON TESTÉE.
- Paramètre d'éviction — INSTRUMENT À RÉPONSE BINAIRE ET NON MONOTONE EN CAPACITÉ : il agit, mais la fonction de lecture le rend invisible dans les métriques ; « paramètre déclaré mais mort » REQUALIFIÉ (retiré).
- Témoin « non-effet du budget » sur le réseau 660 o — RETIRÉ par son auteur : trois valeurs identiques ⇒ témoin de CÂBLAGE.
- Témoin mécanique I7 (v007, seuil_rel 0.02) — NON EXÉCUTÉ : `seed`=None sur 36/36 lignes (R267) ; non-exécution DÉCLARÉE.
- Variabilité par graine du réseau apparié — NON PUBLIÉE comme telle.
- Incohérence I2 / I6(c) (2048 paramètres pour 60 paires à 8 Ko) — NON TRANCHÉE.
- Correctif identifié (PPV, ou tir où la table perd des clés utiles) — NON SOUMIS en 302 ; DEVENU L'OBJET DE LA 304.
- Statut du livrable 302 — LIVRABLE_OK ; tous gates PASS ; DRIFT_MINOR ; `canonical_model` dégradé autorisé ; 155 appels, 3 recherches web, 1,7322 USD ; P1 SOUTENUE (24 décisions) ; quatorze « statuts périmés » (R231).
- Limites de la session 302 — modèle canonique DÉGRADÉ ; fenêtre de code relue PARTIELLE (8000/11229 caractères).

## Chapitre 9 — désignation de la suite et proposition 304 (mission 303)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0, aucune expérience relue (⇒ `couverture_preuves` N_A). Objet : prototype `memoire-test` sous p002 (v007 inchangée) et banc 370 (bras table non sous contrainte effective). Objet désigné (proposition 304) : faire de la fonction de lecture un facteur explicite du banc à budget d'octets (PPV, ou tir où la table perd des clés utiles) et publier la courbe de capacité avec `seed` et variabilité par graine.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES ⇒ état REPRIS et non ré-établi.
- Verdict de constructivité du segment 302 — **DÉRIVE** : trois artefacts d'instrumentation sans mesure de l'objet.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT : fonction de lecture déterminante de la capacité observable (arXiv:2605.05189 [CLAIM_SUPPORTE]) ; appariement en octets (Equal-Byte MDPI 8(7) 212 [CLAIM_SUPPORTE]) ; condition d'interférence de CLS (Kumaran/Hassabis/McClelland 2016 [CLAIM_SUPPORTE]) ⇒ la 304 ne peut tester que l'effet de la fonction de lecture SUR NOTRE SUBSTRAT borné en octets, et les deux termes d'appariement omis.
- Nouveauté du contraste « table vs réseau à budget apparié » — ÉTROITE ET POSSIBLEMENT ARTEFACT DU PROTOCOLE JOUET ; intérêt principal = prototype p003 ; une courbe plate FERME le fil.
- Antériorité de la fonction de lecture sur substrat neuronal dense — ÉTABLIE (NeurIPS 2024 [URL_OK]) ⇒ transposition, pas re-test.
- Critère de clôture du fil — DÉCLARÉ DANS LA 304 ; CONSTAT EN 304 : critère NON atteint (chapitre 11).
- Statut du livrable 303 — LIVRABLE_OK ; tous gates PASS ; DRIFT_NONE ; MODEL_OK ×15 ; 63 appels, 4 recherches web, 0,7291 USD ; P1 SOUTENUE (10 décisions).

## Chapitre 10 — banc à facteurs croisés `lecture` × `tir` sous budget d'octets compté : expériences 371, 372, 373 (mission 304)
Structure et fonctionnement : banc de la mission 304 (livrable : **LIVRABLE_HOLD**). Protocole p002 contrôlé (dim=32, 5 tâches, 4 motifs/tâche, bruit 2 bits, seeds [0,1,2]). Plan croisé `lecture ∈ {exacte, PPV}` × `tir ∈ {motifs vus, motifs à clé évincée}`, à capacité croissante (4 / 8 / 16), politique d'éviction fixe (v007). Trois expériences VALID, toutes relues : **371** (`dev-20261213-145316-417209`, 144 enregistrements, manifeste 018f79f7…f69fca), **372** (`dev-20261213-151504-788755`, 36 enregistrements, manifeste 0edce509bc22094f922a76c3affd58a47a5131c3f5108669860b54e19651824a), **373** (`dev-20261213-154858-192941`, 144 enregistrements, manifeste 5f03ffbdd82bbe496ddfccb142795d72122c474f887a30a982799683b844b9fc). Chiffres de banc 304 ; ne sont PAS des résultats de 370.
Propriétés testées et résultats :
- Lecture exacte « plate » quand la PPV décroche (prédiction de la question 304) — RÉFUTÉE COMME MESURE : 372 donne `retention` exacte = 0.000/0.028/0.042 (cap 4/8/12) et PPV = 1.000 partout, MAIS le code exécuté bruite les clés de 2 bits sur dim_cle=16 dans les DEUX phases et pour les DEUX lectures ⇒ une clé bruitée ne coïncide jamais avec une clé de table et `lire(...,'exacte',...)` renvoie `valeur_defaut` par construction ; les deux valeurs non nulles (0.125 cap 8 seed 1 ; 0.0833 cap 12 seed 1) sont des collisions isolées, identiques entre tir=presentes et tir=evincees (36/36 paires appariées sans différence) ⇒ rétention exacte mesurée sur une population où elle est MÉCANIQUEMENT NULLE (défaut R302 rejoué). Le protocole de requête, pas la question 304, est réfuté.
- Séparation des deux facteurs (`lecture` × `tir`) — NON RÉALISÉE dans 371 : `generer_graine` construit `query_vu`, `query_acq`, `query_ret` par trois appels indépendants à `bruit_cle` sur `range(N_MOTIFS)` — mêmes 20 motifs, bruit différent, AUCUN paramètre `tir` ; `n_requetes_cle_exacte_absente` ({14,16} cap 4 ; {10,12} cap 8 ; {2,4} cap 16) et `n_evictions` (16/12/4) IDENTIQUES entre tirs sur 144 lignes ⇒ le facteur `tir` de 371 ne manipule pas la population de clés requêtées et ne peut pas tester la prédiction « clé évincée » (inférence vérifiée sur le code exécuté).
- Mesure de `retention` et `retention_tache_suivie` dans 371 — DÉFAUT DE MESURE, pas effet de mécanisme : sur PPV/fifo/cap 16, `retention` vaut exactement 0.8 (tir vu) et exactement 0.0 (tir évincée) sur 6/6 lignes chacune, tandis que `retention_tache_suivie` vaut 0.6 sur ces mêmes 12 lignes sans distinction de tir ; en politique `aucune` (n_evictions=0, 160 octets occupés), la PPV donne `retention`=1.0 (vu) et 0.0 (clé évincée) ⇒ un tir étiqueté « clés évincées » valant 0 sur une table où RIEN n'est évincé ne peut pas porter sur la population de son nom ; les dénominateurs `n_indices` ne sont pas publiés ⇒ au moins une des deux métriques est calculée hors de son nom.
- Facteur `lecture` — AGIT sur `retention_pop_fixe` : `exacte` vs PPV diffèrent sur 36/36 paires appariées à `n_cles_presentes_dans_table` identique (373). « Le facteur lecture est inerte » RÉFUTÉ (affirmation fondée sur `acquisition`, hors chemin du facteur — R315).
- `acquisition` de 373 — HORS CHEMIN du facteur `lecture` : calculée par `evaluer(..., 'exacte', 0, ...)` codé en dur ⇒ ne peut porter aucun verdict sur le facteur (R315).
- `evaluer()` de 373 — COMPARE `v[:dim_valeur]` seulement (R314) : vérifier la partie comparée avant d'accepter « exacte décroche / PPV tient ».
- PPV sur clés PARTIELLEMENT ABSENTES (373) — valeur stockée PARTAGÉE entre clés : un gain de rétention PPV n'est pas établi comme gain de mémoire (R313).
- `bruit_cle` ∈ {0,2} dans 373 — variable manipulée déclarée mais ALGÉBRIQUEMENT NEUTRALISÉE : n'agit pas sur `famille_correcte` (R312) ; les 16/36 différences par graine sont un artefact d'agrégation, les moyennes par cellule coïncident (0.783/0.867/1.0/0.933) ⇒ INDISCERNABILITÉ AU NIVEAU AGRÉGÉ, pas résultat.
- Statut de 371 et 372 — EXPERIMENT_VALID au registre ; les déclarations « invalide » faites en séance sont des STATUTS PÉRIMÉS (R231) ; aucune n'est écartée par un motif enregistré.

## Chapitre 11 — mission 304 : verdict atteint, statut du livrable, conditions minimales restantes
Structure et fonctionnement : session d'exécution de la mission 304 ; cinq soumissions consommées (0/2 corrections). Le verdict porte sur l'ÉTAT DES PREUVES, pas sur la question 304, qui reste NON TESTÉE et NON RÉFUTÉE.
Propriétés testées et résultats :
- Question 304 (rétention vs capacité et tir ; exacte plate quand la PPV décroche) — NON TESTÉE : aucun banc soumis ne sépare les deux facteurs avec un comptage d'octets réel et des dénominateurs publiés ; NON RÉFUTÉE.
- Décision P1 de la mission 304 — ABSENTE au format canonique ⇒ `factual_validation` HOLD et `decision_scientifique` HOLD ; le critère de clôture écrit en 303 n'est PAS atteint.
- État de forme de la session — DRIFT_NONE ; MODEL_OK ×36 ; `inference_validation` PASS ; `claims_experimentales` PASS ; aucun incident ; aucun agent invité ni retiré.
- Inférences de la session — TROIS VÉRIFIÉES : (i) `tir` de 371 ne manipule pas la population requêtée ; (ii) `retention` et `retention_tache_suivie` ne portent pas sur la même population d'indices, au moins une hors de son nom — défaut de mesure ; (iii) « exacte plate à 1.0 » RÉFUTÉE comme mesure (372).
- Conditions minimales restantes (établies par la Critique) — (a) `n_indices_retention` fixe et publié, rétention restreinte aux clés présentes ET aux clés évincées séparément ; (b) `retention_tache_suivie`, `n_cles_presentes_dans_table`, `n_evictions` réellement écrites à `mesure_apres_tache2` ; (c) témoin `capacite=0` déclaré comme paramètre nommé exécuté ou retiré comme témoin de câblage ; (d) valeur d'exemplaire DISCRIMINANTE ; (e) `rng` par évaluation ; (f) politique v007 fixe ; (g) chaque métrique déclarée au contrat écrite dans metrics.json, vérifiable par `calculer` sur les clés du fichier ; (h) le témoin doit être un paramètre, pas une valeur de plus dans la grille.
- Couverture des preuves de la 304 — quatre expériences relues (370–373), 103 VALID non relues ni écartées ⇒ aucune conclusion étendue au-delà ; deux « statuts périmés » (371, 372).
- Ressources de la session — deux [CLAIM_SUPPORTE] : *Pre-Query Retention with Bounded Bit and Word Retrieval* (arXiv:2610.25098v1) et *Which Eviction Policy Should an LLM Cache Use?* (Pith 2608.20280 — politique d'éviction établie à capacité bornée, question exacte OUVERTE) ; quatre [URL_OK] (Nearest-Neighbor Caching WWW'09 ; Hopfield maximum storage capacity 2016 ; arXiv:2610.25098 html ; Bit-Aware Scaling Laws arXiv:2612.05551).
- Limite de la session 304 — le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper ; désaccord factuel non tranché sur le contenu de metrics.json de 374 (sans effet sur la dérive) ; la proposition chg-9 (modification d'I5) est REJETÉE faute de preuve vérifiable dans le fil.
