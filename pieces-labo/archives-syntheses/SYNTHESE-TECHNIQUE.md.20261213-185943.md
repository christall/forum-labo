# SYNTHESE-TECHNIQUE — état après mission 308

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat. Acquis antérieurs détaillés : SYNTHESE-BANALISEE.md.

Note 308 : mission d'EXÉCUTION (écriture de N items dans une table bornée à capacité fixe 12, politique v007, rétention à dénominateur fixe et publié). Deux expériences VALID relues : 375 (banc valide, instrument aveugle) et 377 (banc valide, mécanisme d'érosion non actionné) ; 376 citée par les inférences résolues. Livrable : LIVRABLE_HOLD — aucune décision P1 au format canonique (factual_validation HOLD, decision_scientifique HOLD 1/1) ; tous les autres gates PASS ; DRIFT_NONE ; MODEL_OK ×36 ; inference_validation PASS ; claims_experimentales PASS ; 173 appels modèles, 7 recherches web, 1,6338 USD ; aucun incident ; 103 VALID non relues ni écartées. Prototype INCHANGÉ (v007).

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
Structure et fonctionnement : prototype memoire-test sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2]). Table associative bornée à 12 clés (1-PPV Hamming). v007 RÉFÉRENCE ; v003/v004/v005/v006/v008/v009/v011/v012/v013/v016/v017 evaluee ; v010/v014/v015 executee_echec. Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0. Référence au 308 : INCHANGÉE.
Propriétés testées et résultats :
- Cardinal de TABLE (357, VALID) — 4 → 8 → 12, plafonné à 12 ; témoin table_vierge = [0,0,0] ; round-trip 12/12.
- Instrumentation de l'éviction (n_evictions) — NON TESTÉE dans 357 (R293) ; 359 INVALID ; instrumentée en 375/377 (chapitre 12).
- acquisition comme rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle).
- cout de 357 — INVALIDE comme coût : CARDINAL ⇒ retiré des garde-fous (270) ; ≠ cout du registre p002 (R295).
- retention de 357 (266) — ensemble CROISSANT sur table plafonnée ⇒ décroissance ATTENDUE PAR CONSTRUCTION.
- Dénominateur PAR ÉTAPE de rts dans 357 (279) — ÉTABLI : 0/4/8 ; v007 +0.1667 ⇒ 0.9167 = 11/12.
- v005 (acq −0.3000, rts +0.3333) ; v006 (275, rts +0.3333, rts_denominateur NON ATTESTÉ).
- v007 evaluee (278) — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; promue RÉFÉRENCE.
- v008 evaluee (281) — Hopfield moderne : retention −0.1382, rts −0.4286 ⇒ domination RÉFUTÉE.
- Bancs 358 et 359 (279) — EXPERIMENT_INVALID ; 359 : boucle d'entraînement défaillante (R299) ; témoin de hasard = DIVERSITÉ (R300).
- Pente intra-version de v007 (282) — retention −0.5000, rts −0.5000 : phénomène GÉNÉRIQUE (stability gap) ; mesure à dénominateur CONSTANT NON DISPONIBLE (arXiv:2606.27634 [CLAIM_SUPPORTE]).
- v013 evaluee (292) — rts −0.4286, autres 0.0000 ⇒ NON AMÉLIORANTE ; FAITS DE RUNNER.
- v014 et v015 (294) — executee_echec, même ligne shape_base.py:289 ; disparition en v016 n'établit PAS la cause (R308).
- v016 evaluee (294) — RÉGRESSION TRIPLE : acq −0.6, retention −0.3618, gen −0.8 (R307).
- v008 → v016 sans gain — ÉTABLI : aucune candidate pareto-améliorante au-delà de v007.
- v017 evaluee (298) — AUCUN chiffre opposable ⇒ FAIT DE RUNNER.
- Granularité de la matrice R sous p002 (299) — NON ÉTABLIE ⇒ population de témoin écrite d'avance = POSTULAT.
- Lisibilité de etat/v007/ (299) — NI ÉTABLIE NI EXCLUE (R267).
- retention comme décrue d'oubli PURE (299) — NON : inclut la tâche 1 REJOUÉE.
- Capacité 12 pour 5×4 motifs sous p002 — borne LITTÉRAIRE non testée (ICLR 2026 [URL_OK]) ; NON TESTÉ.

## Chapitre 6 — bancs hors runner, artefact 363 et missions de désignation 285–299 (chapitres fusionnés)
Structure et fonctionnement : banc base FIXE vs CROISSANTE sur v007 (285) ; artefact 363 (286/291/292) ; table de motifs ⊕ couche linéaire, v009–v012 (287) ; désignations et banc à contrat 288–292 ; proposition 296 (295, 296) ; v017 (298) ; proposition 300 (299).
Propriétés testées et résultats :
- Témoin d'appariement I5 du banc 285 — ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE.
- Artefact 363 — 8 clés ; capacite_effective, n_evictions, temoin_identite ABSENTES ; retention_detail_par_tache ne remplace PAS la matrice R[i,j] ⇒ fil « instrumentation auto-portée » CLOS ; écart-type inter-graines NUL.
- v009/v011/v012 (287) — RÉSULTAT NON ÉTABLI : aucun delta au-delà de 0.02 ; mécanisme du zéro NON DÉPARTAGÉ ; code de v012 NON LU.
- 289 — DÉRIVE : contrôles (a)–(f) TOUS NON RENDUS ; 290 (365) EXPERIMENT_INVALID.
- 291 — novelty-check CONDUIT : arXiv:2209.08660 [CLAIM_SUPPORTE] ; motif INVALID « métrique déclarée jamais écrite » CONFIRMÉ sur six bancs.
- 292 (366, VALID) — fil « table⊕couche / v008–v013 » CLOS par NÉGATIF PROPRE.
- 295 — DÉRIVE : décrue déjà tranchée (282) reproposée, quota 0 ; novelty-check SOURCÉ (arXiv:2407.09702, arXiv:2605.10236v4).
- 296 — P1 NON_CONCLUANTE ×24, LIVRABLE_OK ; « capacité binaire bornée à O(d) » RÉFUTÉ ; ESN et Avalanche NON EXÉCUTÉS ; statuts invalides prononcés en séance NON RETENUS (R231).
- 298 (v017) — AUCUN chiffre opposable ; cause du zéro INCONNUE ; attribution via v016 RÉFUTÉE.
- 299 — CONSTRUCTIF ; matrice R rétrospective DÉJÀ ÉTABLIE et STANDARD (GEM, pyCLAD, srvCodes, GradMem) ; LIVRABLE_HOLD sur inference_validation.

## Chapitre 7 — désignation de la suite et proposition 302 (mission 301)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0, aucune expérience relue (103 VALID non relues). Objet désigné (proposition 302) : concurrence à budget d'octets apparié entre table associative bornée (v007) et réseau apprenant composé, sur motifs corrélés, régime A/B.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES ⇒ état repris, non ré-établi.
- Verdict de constructivité du segment écoulé — DÉRIVE rendue explicitement ; la 302 est une CORRECTION DE CAP.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT ET SOURCÉ : arXiv:1706.08840 et protocole de non-infériorité à budget EN OCTETS (MDPI 2026) [CLAIM_SUPPORTE] ; sept [URL_OK] — piste, pas preuve.
- Antériorité — PARTIELLEMENT ÉTABLIE : « réseau + rejeu bat-il une baseline ? » n'est PAS acquis en général.
- Appariement « en items » de p002/p003 — INSUFFISANT ⇒ l'appariement en octets devient la forme exigée.
- Statut du livrable 301 — LIVRABLE_OK ; DRIFT_NONE ; MODEL_OK ×24 ; 88 appels, 16 recherches web, 1,0688 USD ; P1 SOUTENUE ; couverture_preuves N_A.

## Chapitre 8 — banc à budget d'octets balayé (256 o / 1 Ko / 8 Ko) : expérience 370 (mission 302)
Structure et fonctionnement : protocole p002 contrôlé ; UN SEUL facteur manipulé : budget_octets (256 o / 1 Ko / 8 Ko ; 4 octets par item de table, 4 octets par paramètre float32). Deux bras : (a) table d'exemplaires de capacité DÉRIVÉE du budget (capacite_effective = budget_octets // 4) ; (b) réseau à paramètres partagés. Expérience : 370, EXPERIMENT_VALID. Témoin mécanique I7 (v007) : NON EXÉCUTABLE (seed=None sur 36/36). Prototype : INCHANGÉ.
Propriétés testées et résultats :
- Lecture réelle de --budget_octets et écriture de capacite_effective — VALIDÉ : n_evictions = 36 / 35 / 36 à 256 o ⇒ la capacité AGIT sur le compteur d'éviction.
- Identité bit-à-bit du triplet publié par la table entre capacité 64 et 10⁶ et entre les trois budgets — ÉTABLI : aucune métrique ne voit la capacité ⇒ le bras table n'est PAS sous contrainte effective à l'évaluation.
- Mécanisme de cette invariance — SUPPOSÉ (clé exacte + rng_train recréé identiquement) ; NON ISOLÉ par témoin dédié.
- Portée forte d'I4 — RESTREINTE : constance DÉDUCTIBLE DU CODE AVANT EXÉCUTION ⇒ tautologie instrumentale, pas mesure.
- Forme de la courbe de désavantage relatif (table − réseau) en budget — NON TESTÉE.
- Paramètre d'éviction — INSTRUMENT À RÉPONSE BINAIRE ET NON MONOTONE EN CAPACITÉ ; « paramètre déclaré mais mort » REQUALIFIÉ.
- Témoin « non-effet du budget » sur le réseau 660 o — RETIRÉ : trois valeurs identiques ⇒ témoin de CÂBLAGE.
- Témoin mécanique I7 (v007, seuil_rel 0.02) — NON EXÉCUTÉ : seed=None sur 36/36 lignes (R267).
- Variabilité par graine du réseau apparié — NON PUBLIÉE comme telle.
- Incohérence I2 / I6(c) (2048 paramètres pour 60 paires à 8 Ko) — NON TRANCHÉE.
- Correctif identifié (PPV, ou tir où la table perd des clés utiles) — NON SOUMIS en 302 ; DEVENU L'OBJET DE LA 304.
- Statut du livrable 302 — LIVRABLE_OK ; DRIFT_MINOR ; canonical_model dégradé ; 155 appels, 3 recherches web, 1,7322 USD ; P1 SOUTENUE ; quatorze « statuts périmés » (R231).

## Chapitre 9 — désignation de la suite et proposition 304 (mission 303)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota 0, aucune expérience relue (couverture_preuves N_A). Objet désigné (proposition 304) : faire de la fonction de lecture un facteur explicite du banc à budget d'octets et publier la courbe de capacité avec seed et variabilité par graine.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES ⇒ état REPRIS et non ré-établi.
- Verdict de constructivité du segment 302 — DÉRIVE : trois artefacts d'instrumentation sans mesure de l'objet.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT : fonction de lecture déterminante de la capacité observable (arXiv:2605.05189 [CLAIM_SUPPORTE]) ; appariement en octets (Equal-Byte MDPI 8(7) 212 [CLAIM_SUPPORTE]) ; condition d'interférence de CLS (Kumaran/Hassabis/McClelland 2016 [CLAIM_SUPPORTE]).
- Nouveauté du contraste « table vs réseau à budget apparié » — ÉTROITE ET POSSIBLEMENT ARTEFACT DU PROTOCOLE JOUET ; une courbe plate FERME le fil.
- Antériorité de la fonction de lecture sur substrat neuronal dense — ÉTABLIE (NeurIPS 2024 [URL_OK]) ⇒ transposition, pas re-test.
- Statut du livrable 303 — LIVRABLE_OK ; DRIFT_NONE ; MODEL_OK ×15 ; 63 appels, 4 recherches web, 0,7291 USD ; P1 SOUTENUE (10 décisions).

## Chapitre 10 — banc à facteurs croisés lecture × tir sous budget d'octets compté : expériences 371, 372, 373 (mission 304)
Structure et fonctionnement : banc de la mission 304 (livrable : LIVRABLE_HOLD). Protocole p002 contrôlé (dim=32, 5 tâches, 4 motifs/tâche, bruit 2 bits, seeds [0,1,2]). Plan croisé lecture ∈ {exacte, PPV} × tir ∈ {motifs vus, motifs à clé évincée}, capacité croissante (4 / 8 / 16), politique v007. Trois expériences VALID relues : 371 (dev-20261213-145316-417209, 144 enregistrements), 372 (dev-20261213-151504-788755, 36 enregistrements), 373 (dev-20261213-154858-192941, 144 enregistrements, manifeste 5f03ffbd…b9fc).
Propriétés testées et résultats :
- Lecture exacte « plate » quand la PPV décroche — RÉFUTÉE COMME MESURE : 372 donne retention exacte = 0.000/0.028/0.042 et PPV = 1.000 partout, MAIS le code exécuté bruite les clés dans les DEUX phases et pour les DEUX lectures ⇒ lire(...,'exacte',...) renvoie valeur_defaut par construction ; les deux valeurs non nulles sont des collisions isolées, identiques entre tirs (36/36 paires appariées sans différence) ⇒ population MÉCANIQUEMENT NULLE (défaut R302 rejoué).
- Séparation des deux facteurs (lecture × tir) — NON RÉALISÉE dans 371 : aucun paramètre tir dans generer_graine ; n_requetes_cle_exacte_absente et n_evictions IDENTIQUES entre tirs sur 144 lignes (inférence vérifiée sur le code exécuté).
- Mesure de retention et retention_tache_suivie dans 371 — DÉFAUT DE MESURE : valeurs exactes 0.8 / 0.0 sur 6/6 lignes selon le tir, retention_tache_suivie = 0.6 sans distinction de tir ; un tir « clés évincées » valant 0 sur une table où RIEN n'est évincé ne peut pas porter sur la population de son nom ; dénominateurs n_indices NON PUBLIÉS.
- Facteur lecture — AGIT sur retention_pop_fixe : exacte vs PPV diffèrent sur 36/36 paires appariées à n_cles_presentes_dans_table identique (373). « Le facteur lecture est inerte » RÉFUTÉ (R315).
- acquisition de 373 — HORS CHEMIN du facteur lecture : evaluer(..., 'exacte', 0, ...) codé en dur (R315).
- evaluer() de 373 — COMPARE v[:dim_valeur] seulement (R314).
- PPV sur clés PARTIELLEMENT ABSENTES (373) — valeur stockée PARTAGÉE entre clés : un gain de rétention PPV n'est pas établi comme gain de mémoire (R313).
- bruit_cle ∈ {0,2} dans 373 — ALGÉBRIQUEMENT NEUTRALISÉ : n'agit pas sur famille_correcte (R312) ; moyennes par cellule coïncidentes (0.783/0.867/1.0/0.933) ⇒ INDISCERNABILITÉ AGRÉGÉE, pas résultat.

## Chapitre 11 — mission 304 : statut du livrable et conditions minimales restantes
Structure et fonctionnement : session d'exécution de la mission 304 ; cinq soumissions consommées (0/2 corrections). Le verdict porte sur l'ÉTAT DES PREUVES, pas sur la question 304.
Propriétés testées et résultats :
- Question 304 — NON TESTÉE et NON RÉFUTÉE : aucun banc soumis ne sépare les deux facteurs avec un comptage d'octets réel et des dénominateurs publiés.
- Décision P1 de la mission 304 — ABSENTE au format canonique ⇒ HOLD ×2 ; le critère de clôture écrit en 303 n'est PAS atteint.
- Inférences de la session — TROIS VÉRIFIÉES : (i) tir de 371 ne manipule pas la population requêtée ; (ii) les deux métriques de rétention ne portent pas sur la même population d'indices ; (iii) « exacte plate à 1.0 » RÉFUTÉE comme mesure (372).
- Conditions minimales restantes (Critique) — (a) n_indices_retention fixe et publié, rétention séparée présentes/évincées ; (b) compteurs réellement écrits à mesure_apres_tache2 ; (c) témoin capacite=0 exécuté ou retiré ; (d) valeur d'exemplaire DISCRIMINANTE ; (e) rng par évaluation ; (f) politique v007 fixe ; (g) chaque métrique déclarée écrite dans metrics.json ; (h) le témoin doit être un paramètre, pas une valeur de plus dans la grille.
- Couverture des preuves de la 304 — quatre expériences relues (370–373), 103 VALID non relues ni écartées ; deux « statuts périmés » (371, 372).
- Ressources de la session — deux [CLAIM_SUPPORTE] (arXiv:2610.25098v1 ; Pith 2608.20280) ; quatre [URL_OK].
- Limite de la session 304 — Model Guardian déterministe et conservateur ; désaccord non tranché sur metrics.json de 374 ; proposition chg-9 (modification d'I5) REJETÉE.

## Chapitre 12 — banc d'écriture N items dans une table bornée à capacité fixe (12, politique v007), rétention à dénominateur fixe et publié : expériences 375, 376, 377 (mission 308)
Structure et fonctionnement : banc de la mission 308 (livrable : LIVRABLE_HOLD). On écrit N items successifs (N ∈ {12, 24, 48, 96}) dans une table associative bornée à capacité FIXE 12 sous politique v007, puis on mesure la rétention sur un ensemble de requêtes à cardinal FIXE et PUBLIÉ (n_indices_retention = 12), en comptant SÉPARÉMENT clés présentes et clés évincées (n_cles_presentes, n_cles_evincees, n_evictions). Univers de clés balayé : n_cles_distinctes_max ∈ {24, 96} (375) et M (377) ; 3 graines. Expériences VALID relues : 375 (dev-20261213-170701-648515, 24 lignes principales) et 377 (dev-20261213-172948-783058, 48 lignes) ; 376 citée par les inférences résolues. Chiffres de banc 308 ; ne sont PAS des résultats du prototype.
Propriétés testées et résultats :
- Mécanisme d'éviction actionné par N (375) — VALIDÉ : n_evictions croît de 0 à 84 avec N ⇒ N agit bien sur la table ; le banc est VALIDE.
- Rétention des clés PRÉSENTES mesurable à dénominateur fixe (375) — NON : n_cles_presentes ∈ {0,1,2,3,4} sur n_indices_retention = 12 constant, soit un dénominateur EFFECTIF moyen de 4,6 présentes par condition ⇒ INSTRUMENT AVEUGLE pour la question (R306).
- Les trois retention_presentes = 0.0 de 375 — PAS une érosion : elles correspondent exactement à n_cles_presentes = 0 (dénominateur nul → convention 0.0 de mesurer()).
- Récupération conditionnelle des présentes (375) — 1.0 sur toutes les conditions non dégénérées : bonnes_pres_tot / npres_tot = 5/5, 4/4, 5/5, 4/4, 6/6, 5/5, 4/4, 3/3.
- retention_presentes de 376 (48/48 lignes) — 1.0 PAR CONSTRUCTION de la comparaison à la dernière valeur ⇒ le mécanisme d'érosion des présentes n'est TOUJOURS PAS actionné.
- Levier de densité bruit_cle ∈ {0, 2} dans 376 — INERTE : métriques identiques graine par graine ⇒ un troisième tir avec le même levier serait du gâchis.
- Tirage des clés dans 376 — CORRECT : n_cles_presentes varie réellement avec M (7 vs 1 à N = 96).
- retention_evincees ≡ 0 pour N > N0 (thèse du Documentaliste, t11) — RÉFUTÉE : à M=24, temoin=0, la colonne vaut 0.25/0.333/0.417 (N=24), 0.417/0.5/0.583 (N=48), 0.5/0.5/0.333 (N=96) ; le numérateur reconstruit vaut 3,4,5 / 5,6,7 / 6,6,4 et VARIE avec la graine ⇒ pas une constante de construction (le « 0.0 partout » venait d'une lecture de tableau agrégé — R320).
- Statut interprétatif de retention_evincees — GRIEF D'INTERPRÉTATION, pas identité arithmétique : la colonne mélange clés évincées avant et après réécriture ⇒ pas d'interprétation de COURBE ; numérateur exact non publié (seul 0 ≤ num ≤ retention_evincees × 12 est affirmable sans le code).
- Identification des graines dans 377 — NON ATTESTÉE : seed = None sur 48/48 lignes ⇒ aucune inférence d'appariement graine par graine n'est opposable.
- Décroissance de la rétention en fonction du NOMBRE D'ÉCRITURES (question de la mission 308) — NON TESTÉE : aucun bras de 377 ne porte le critère I6 ; la non-identifiabilité instrumentale interdit de prononcer « courbe plate » ⇒ ni confirmée, ni réfutée.
- Désambiguïsation volume d'écritures vs working set (arXiv:1804.01972 [CLAIM_SUPPORTE]) — ALTERNATIVE FALSIFIANTE NON TESTÉE : manipulation séparée des deux axes (N à M fixe, M à N fixe) ABSENTE de 377.
- Budget d'octets compté — NON MANIPULÉ dans 308 ⇒ la saturation par capacité mémoire n'est ni confirmée ni infirmée.
- Décision P1 de la mission 308 — ABSENTE au format canonique ⇒ factual_validation HOLD et decision_scientifique HOLD (1/1) ; convergence des trois rôles vers NON_CONCLUANTE, sans verdict mécanique.
- Contrat t4 de 377 (définition voulue de retention_evincees, statut de N0) — NON RELU par personne ⇒ l'imputation (défaut de spécification vs défaut d'exécution) reste ouverte.
- Nature des trois lignes par cellule de 377 — NON TRANCHÉE ; sans identifiant de graine rien n'est attesté.
- Statut du livrable 308 — LIVRABLE_HOLD ; DRIFT_NONE (question active = question exacte) ; MODEL_OK ×36 ; inference_validation PASS (deux inférences vérifiées, une réfutée) ; claims_experimentales PASS ; 173 appels, 7 recherches web, 1,6338 USD ; aucun incident ; aucun agent invité ni retiré ; couverture partielle (375, 377 relues ; 103 VALID non relues ni écartées).
- Ressources de la session 308 — deux [CLAIM_SUPPORTE] : Beyond the Maximum Storage Capacity Limit in Hopfield Recurrent Neural Networks (Folli, Leonetti, Ruocco 2019, PMC7515255 — erreur de récupération croissante au-delà du seuil de capacité, substrat dense continu) et A Survey of Miss-Ratio Curve Construction Techniques (arXiv:1804.01972 — rétention mesurée en fonction de la CAPACITÉ et du working set, pas du nombre d'écritures à capacité fixe) ; un [URL_INVALIDE] (papier DIP MIT ISCA 2007, HTTP 404).
- Leçons de méthode de la session 308 — R317 (distinguer M ≤ C et M > C, ne jamais les agréger) : satisfaite par la séparation des conditions ; R318 (décomposer « clés évincées » en jamais écrites / écrites puis évincées) : NON APPLIQUÉE faute de décomposition publiée ; R319/R321 (un témoin « sans mémoire » qui ne réagit sur aucun compteur n'est pas un témoin) : le témoin de 377 produit des compteurs identiques au bras normal ⇒ il n'est PAS un témoin de la variable manipulée ; R320 (relire l'artefact par graine avant de déclarer une métrique morte) : appliquée, elle a réfuté la thèse « retention_evincees ≡ 0 ».
