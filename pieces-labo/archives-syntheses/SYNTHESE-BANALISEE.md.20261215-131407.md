Synthèse banalisée — état après mission 323 (condensée, acquis conservés).

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris. Deux régimes alternent : missions qui exécutent un banc, et missions de désignation, d'audit ou de rédaction (252, 254, 260–272, 274, 278, 284–286, 288, 295, 296, 299, 301, 303, 311, 314).

Repères : 265 (357 VALID) ; 267/269 (REJECTED) ; 268/271/272/287/288/292 (LIVRABLE_OK) ; 270/274/275/278/284/285/286/295/299/304/308/311 (HOLD) ; 279 (REJECTED) ; 294 (v014/v015 echec, v016 evaluee) ; 296 (P1 NON_CONCLUANTE ×24) ; 301 (prop. 302, segment DÉRIVE) ; 302 (DRIFT_MINOR, 370 VALID mais bras table non sous contrainte) ; 303 (DRIFT_NONE, P1 SOUTENUE ×10, prop. 304) ; 304 (371–373 VALID, facteurs non séparés) ; 308 (375/377 VALID, instrument aveugle) ; 311 (bilan + prop. 312, segment CONSTRUCTIF) ; 314 (mission de désignation, REJECTED, fil memoire-test CLOS) ; 316–322 (justification du banc T0 tranchée ; 322 = boucle infinie du générateur) ; 323 (banc T0 NON TESTÉ, P1 = NON_TESTEE).

## Ce qu'on a établi (acquis antérieurs, condensés)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- La mémoire externe protège la sortie, pas les poids ; le rejeu contingent à norme égale bat le non contingent (228) ; les projecteurs sur les poids n'ont pas d'avantage spécifique.
- (081→129) Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; c'est l'échelle du bloc qui organise la perte (115) ; toute indirection de nommage casse la validation. (139→188) Un banc VALID peut avoir des chiffres qui ne veulent rien dire ; un format de décision est un verrou.
- (190→211) Métrique d'interaction de 324 MORTE, primaires vivantes par graine ; 330 sans bénéfice net ; facteur masque de 331 = gel total ; I_kr = +0,0104 (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; effet simple du SI +0,0020 (12/16) ⇒ pas établi, fil SI clos comme NON TRANCHABLE sur P=17.
- (213→221) retention_pos3 = 0 sur 32/32 dans 335 ; « tampon équilibré > déséquilibré » ni reproduit ni inversé de façon certifiée ; un EXPERIMENT_VALID n'est pas une garantie de résultat ; le nombre de graines se fixe a priori (32). (228) Un résultat de moyenne peut contredire le par graine : I_old = +1,1596 (16/16), I_new = −0,1960 (16/16).
- (231→247) Une étape close n'est pas une hypothèse tranchée ; un outil qui échoue n'est pas une preuve d'absence ; les statuts « invalide » prononcés en séance sont périmés ; aucun chemin d'exécution des baselines n'est exposé ⇒ fil CLOS par défaut d'attestation.
- (249→254) Banc 348 INFORMATIF ; « la mémoire érode les tâches antérieures » RÉFUTÉ ; banc 350 REJECTED ⇒ aucun chiffre opposable ; défaut de mesure de l'agrégat p001 VÉRIFIÉ sur 120/120 lignes ⇒ p001 CLOS comme objet de mesure.

## Ce qu'on a établi de 257 à 299 (prototype memoire-test sous p002)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- (257) Échelon 0 PUBLIÉ avec trace complète (355) ; échelon 2 VALID (354) ; échelon 1 non franchi. (259) v004 IDENTIQUE à v002 : un contraste non lu n'est pas nul. (260/262) Fil éviction sous p002 BORNÉ ⇒ changer le protocole, pas raffiner la statistique. (263) Cardinal de clés INDÉTERMINÉ.
- (265) Cardinal de table VALID : 357 publie 4 → 8 → 12, plafonné à 12 ; témoin table_vierge = [0,0,0] ; round-trip 12/12. (266) La décroissance de retention dans 357 n'est PAS un effet d'éviction. (267/269) Un rejet n'est pas un négatif. (268/270/272) Une mission de décision peut réussir sans une seule mesure ; cout est le nom le plus dangereux du prototype. (274) « deux politiques distinctes ⇒ levier borné » FAUX.
- (275) v006 evaluee (rts +0.3333) : delta attribuable à AUCUN mécanisme ; exécuter n'est pas conclure. (278) v007 evaluee — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; un novelty-check conduit n'est pas un novelty-check cité. (279) 359 INVALID ; le « hasard par comptage » mesure une DIVERSITÉ (R300).
- (281) v008 evaluee : retention −0.1382, rts −0.4286 ⇒ domination RÉFUTÉE. (282) Pente intra-version de v007 (retention −0.5000) : phénomène GÉNÉRIQUE (stability gap) ; mesure à dénominateur constant non disponible. (284) HOLD sur le seul inference_validation ; cout de 357 ≠ cout du registre p002 (R295).
- (285) Banc base FIXE vs CROISSANTE : témoin d'appariement ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE. (286) Fil « instrumentation auto-portée » CLOS sur pièce interne : artefact 363 = 8 clés ; capacite_effective, n_evictions, temoin_identite ABSENTES.
- (286) Le novelty-check porte sur la QUESTION : la famille « table de motifs rapide ⊕ composant paramétrique lent en ligne » est PUBLIÉE ⇒ la 287 ne peut tester que PLAFOND, PLANCHER, COÛT. (287) v009/v011/v012 : aucun delta au-delà de 0.02 ⇒ un zéro non expliqué n'est pas un négatif propre. (288) Segment CONSTRUCTIF SANS ACQUIS MESURABLE.
- (292) v013 evaluee : rts −0.4286, autres 0.0000 ⇒ NON AMÉLIORANTE ; fil « table⊕couche / v008–v013 » CLOS par négatif propre. (294) v014/v015 executee_echec ; v016 = RÉGRESSION TRIPLE ⇒ aucune candidate pareto-améliorante au-delà de v007.
- (295) Segment DÉRIVE ; (296) P1 NON_CONCLUANTE ×24 ; « capacité binaire bornée à O(d) » RÉFUTÉ ; statuts « invalide » en séance non retenus contre le registre (R231).
- (298) v017 evaluee sans AUCUN chiffre opposable : cause du zéro INCONNUE. (299) Segment CONSTRUCTIF ; granularité de R non établie ; matrice R rétrospective DÉJÀ ÉTABLIE et STANDARD (GEM, pyCLAD, srvCodes, GradMem).

## Ce qu'on a établi en 301 à 304 (désignations, budget d'octets, lecture × tir)

- (301) Segment DÉRIVE ; la 302 est une correction de cap. Novelty-check sur la QUESTION : arXiv:1706.08840 et protocole de non-infériorité à budget en OCTETS (MDPI 2026) [CLAIM_SUPPORTE]. « Réseau + rejeu bat une baseline » n'est PAS acquis en général ; l'appariement « en items » est insuffisant ⇒ appariement en octets exigé.
- (302) Budget câblé et capacité agissante (n_evictions = 36 / 35 / 36 à 256 o), MAIS triplet de la table BIT-À-BIT IDENTIQUE entre capacité 64 et 10⁶ et entre les trois budgets ⇒ le bras table n'est pas sous contrainte effective à l'évaluation. Une constance déductible du code avant exécution est une tautologie instrumentale, pas une mesure. Deux témoins ÉCARTÉS (témoin de câblage ; « paramètre mort » requalifié). Témoin I7 NON EXÉCUTABLE (seed=None 36/36). Rien promu.
- (303) Segment 302 DÉRIVE : trois artefacts d'instrumentation ne font pas une mesure de l'objet. Novelty-check sourcé (trois [CLAIM_SUPPORTE]) ; nouveauté du contraste « table vs réseau » déclarée ÉTROITE ; une courbe plate ferme le fil.
- (304) « La lecture exacte reste plate quand la PPV décroche » RÉFUTÉE COMME MESURE : le code exécuté bruite les clés dans les deux phases et pour les deux lectures ⇒ population MÉCANIQUEMENT NULLE. C'est le protocole de requête qui est réfuté, pas la question.
- (304) Les deux facteurs ne se séparent pas dans 371 : aucun paramètre tir ; compteurs identiques entre tirs sur 144 lignes. Au moins une métrique de rétention est calculée hors de son nom.
- (304) Le facteur lecture AGIT : exacte vs PPV diffèrent sur 36/36 paires appariées (373) ; « lecture inerte » RÉFUTÉ (R315). Trois pièges : evaluer() ne compare que v[:dim_valeur] (R314) ; PPV sur clés partiellement absentes = valeur stockée partagée (R313) ; bruit_cle ∈ {0,2} algébriquement neutralisé (R312). Question NON TESTÉE ; HOLD ×2.

## Ce qu'on a établi en 308 (écrire N items dans une table bornée : banc honnête, instrument aveugle)

- (308) Banc VALIDE et mécanisme actionné : dans 375, n_evictions croît de 0 à 84 quand N passe de 12 à 96.
- (308) Mais la rétention des présentes n'est PAS mesurable : n_cles_presentes ∈ {0..4} sur 12 requêtes constantes, dénominateur EFFECTIF moyen 4,6 contre 12 déclarés ⇒ INSTRUMENT AVEUGLE (R306). Un banc valide n'est pas un banc informatif.
- (308) Les trois retention_presentes = 0.0 de 375 ne sont PAS une érosion : elles coïncident avec n_cles_presentes = 0 (dénominateur nul → convention 0.0). Quand il y a des présentes, elles sont toutes retrouvées.
- (308) Deuxième tir (376) valide mais érosion toujours non actionnée : retention_presentes = 1.0 sur 48/48 lignes par construction ; bruit_cle ∈ {0,2} INERTE. Le tirage est CORRECT (n_cles_presentes varie avec M : 7 vs 1 à N = 96).
- (308) Thèse RÉFUTÉE sur pièce : « retention_evincees ≡ 0 pour N > N0 » est faux — à M=24, temoin=0, la colonne vaut 0.25/0.333/0.417 (N=24), 0.417/0.5/0.583 (N=48), 0.5/0.5/0.333 (N=96) (R320). Reste vrai : pas d'interprétation de COURBE.
- (308) Aucune graine identifiable dans 377 : seed = None sur 48/48 lignes. Question NI CONFIRMÉE NI RÉFUTÉE : aucun bras ne porte le critère I6.
- (308) Alternative falsifiante nommée et NON TESTÉE : la littérature (arXiv:1804.01972) mesure la rétention en fonction de la CAPACITÉ et du WORKING SET, pas du nombre d'écritures à capacité fixe ⇒ manipuler séparément les deux axes. Le témoin « sans mémoire » de 377 n'est PAS un témoin de la variable manipulée (R319/R321).
- (308) Session bloquée en décision : LIVRABLE_HOLD ; 375 et 377 relues, plus de cent VALID non relues ni écartées.

## Ce qu'on a établi en 311 et 314 (désigner la suite ; le fil memoire-test se ferme)

- (311) Le bilan a été refait SUR LES SOURCES VIVANTES, pas de mémoire. Prototype INCHANGÉ : v007 référence ; l'érosion intra-version de v007 relue sur la source de vérité : −0.5000 sur retention ET retention_tache_suivie, sous p002 versionné.
- (311) Verdict de constructivité du segment écoulé : CONSTRUCTIF (le défaut d'instrument de la mission 310 était un obstacle réel franchi et la désignation visait un artefact du prototype).
- (311) Le novelty-check a porté sur la QUESTION : « hybride fréquence+récence » déjà catalogué (arXiv:2112.06671) ⇒ ne pas re-démontrer que l'hybride bat LRU ; la rétention d'une table bornée est une courbe en capacité / distance de réutilisation (Ding & Zhong TR741 ; Byrne arXiv:1804.01972) ; le volet 1-PPV est borné (Rossi et al., INFOCOM 2022). Reste testable : l'effet d'une éviction hybride sur NOTRE érosion intra-version.
- (311) Une piste concurrente est écartée sur pièce et c'est un acquis : la courbe rétention × distance de pile sur la table isolée relève du détail d'instrument — HORS PÉRIMÈTRE.
- (314) Le fil memoire-test est CLOS par décision d'opérateur (v007 archivée) ; la boucle reprend sur la PHASE 0 du programme : CONSTRUIRE LE BANC T0 sur Dyck.

## Ce qu'on a établi en 316 à 323 (banc T0 sur Dyck : la justification est tranchée, l'exécution n'a pas eu lieu)

- (316–322) La justification du banc T0 est TRANCHÉE (I1) : décodeur Transformer PyTorch pur ≈ 0,3–1 M paramètres, dérivé de GPT-2-small, sans réseau, entraîné de zéro sur des mots de Dyck à profondeur bornée k ∈ {2,4,8}, block_size 64, n_pas ≈ 150–200, ≤ 120 s par exécution, 3 exécutions séparées. Ne pas la rouvrir.
- (322) Échec de la 322, diagnostic opérateur : le générateur exigeait 256 mots Dyck DISTINCTS de profondeur exactement 2 avec n_paires ∈ [2,4] ; il n'en existe que 11 (k=4 → 657 ; k=8 → 3 767 393) ⇒ le `while` boucle sans fin, sonde tuée à 120 s. Seul k=2 bloque.
- (323) La mission 323 devait corriger le générateur et SOUMETTRE. Un appel effectif a eu lieu au tour 8 (quota 2/6 → 3/6, corrections 2/2 épuisées) et la sonde a ÉCHOUÉ sur timeout 120 s, sans dossier de run : aucun `_candidat.py` n'existe. AUCUNE expérience Dyck au registre ; P1 = NON_TESTEE (24 décisions, dernière par la Critique).
- (323) Le timeout n'est PAS DÉPARTAGÉ : (a) génération de données bloquante vs (b) trois entraînements complets sous un seul plafond de 120 s. Sans lecture du code soumis, les deux restent indistinguables — mais la même consigne corrige les deux.
- (323) Le plan « un script unique bouclant sur k ∈ {2,4,8} » est RÉFUTÉ : le plafond mécanique est de 10 exécutions (1 principale + 1 par témoin + 1 par valeur contrastée) ; profondeur déclarée variable manipulée à 3 valeurs ⇒ le harnais lance 3 exécutions ; une boucle interne duplique le plan et fait tomber le plafond de 120 s. À EXIGER dans les instructions : une exécution = une profondeur.
- (323) Correction du générateur prescrite mais NON ÉPROUVÉE : autoriser les doublons, ou élargir n_paires (block_size 64 permet ~30 paires), ou réduire N ; compter les mots distincts disponibles AVANT de fixer N ; échouer proprement en moins d'une seconde avec un message lisible si le support est insuffisant pour N, plutôt qu'un timeout muet.
- (323) Confondant de la grille {2,4,8} : n_paires ∈ [k,2k] lie profondeur et longueur. Il est PUBLIÉ (longueur_par_point par graine), pas corrigé (I1) : un verdict « graduée » ne pourra pas être attribué à la profondeur seule.
- (323) Rien n'est publié à ce jour de ce que le protocole exige : precision_init par point (jamais « baseline_aleatoire »), tokens_vus effectifs, max|Δ| par paramètre, support_distinct_par_point, verdict graduée / non graduée. L'élargissement de la grille ({2,4,8} → {4,8,16}) n'a jamais été tenté : le chemin d'I6 n'a pas été atteint.
- (323) Contre-exemple externe versé au dossier : un rapport de labo sur Dyck (Transformer ~810K param., entraîné sur D(2, n≤4)) montre une dégradation OOD qui suit la LONGUEUR (100% → 41,86% en 80-89) et reste quasi plate en profondeur (80,46/81,38/79,94%) [CLAIM_SUPPORTE] ⇒ à budget comparable, « la difficulté est la profondeur » n'est pas soutenu ailleurs. NON TESTÉ chez nous.
- (323) Session : LIVRABLE_OK, DRIFT_NONE, modèle canonique dégradé (7 acteurs bruités retirés), 74 appels modèles, 4 recherches web, 0,6384 USD, aucun incident. Aucune expérience relue (couverture_preuves N_A) ; 113 VALID non relues ni écartées ; 22 « statuts périmés » (séance déclarant invalides 320, 379, 381 alors que le registre les donne EXPERIMENT_VALID — R231).

## Ce qui reste ouvert

- L'exécution du banc T0 sur Dyck : JAMAIS TESTÉE. Aucun dossier de run, aucune expérience Dyck au registre, aucun verdict graduée / non graduée.
- La cause du timeout (génération bloquante vs coût de calcul) : NON DÉPARTAGÉE, faute de `_candidat.py` lisible.
- La baseline precision_init par point, les tokens_vus effectifs, max|Δ| par paramètre, support_distinct_par_point : NON PUBLIÉS.
- L'ambiguïté du motif d'invalidité de 383 (défaut d'attestation de phase vs apprentissage réellement absent) : irréductible sans la métrique max|Δ| par paramètre.
- L'érosion intra-version sous p002 (candidate v018) : NON TESTÉE — fil clos en 314.
- La courbe de rétention en fonction du NOMBRE D'ÉCRITURES à capacité fixe ; la séparation volume d'écritures vs working set : NON TESTÉES.
- Le budget d'octets compté dans le banc d'écriture : NON MANIPULÉ. L'effet de la fonction de lecture sur notre substrat borné en octets : NON TESTÉ.
- Le prototype p003 : NON OUVERT ; v007 reste la référence ; historique/v012/code.py toujours non lu.
- La variance et l'IC par bras du régime « très faible volume de rejeu × substrat associatif borné × signal de progrès » : non mesuré. Le témoin Echo State Network : jamais exécuté chez nous.
- Réserves conservées : doc « 3 tâches » ↔ p002 n_taches: 5 ; doc « 16 bits » ↔ dim: 32 ; dossier de run de v006 non adressable ; fenêtre de code de 370 relue partiellement.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable : 081, 115, 149, 191, 196, 199, 201, 213, 231, 232, 239, 247, 249, 251, 252, 253, 254. La 257 : un échelon 0 se publie AVANT de conclure. La 259 : une métrique au plafond ne peut pas montrer une amélioration. La 263 : un compteur qui s'incrémente n'est pas une preuve de saturation. La 266 : une métrique qui décroît n'est pas une preuve d'éviction tant qu'on n'a pas lu la formule. La 267 : une question qui interdit dans un invariant ce qu'elle demande est INEXÉCUTABLE. La 270 : une conclusion juste mais non écrite en forme d'inférence reste non opposable. La 272 : lire le protocole au runner avant de désigner. La 274 : une égalité de valeur n'est pas une identité de mécanisme.

La 275 : un delta identique sur trois mécanismes n'est attribuable à aucun ; exécuter n'est pas conclure. La 278 : un novelty-check conduit n'est pas un novelty-check cité. La 279 : un banc INVALID ne fournit aucun chiffre citable. La 285 : un fil dont le témoin d'appariement échoue se clôt sur « non testable ». La 286 : une clôture se prouve sur l'artefact. La 287 : un zéro non expliqué n'est pas un négatif propre ; la pièce qui départage est le CODE. La 292/294 : une dégradation sur une métrique non diagnostique suffit à refuser une candidate. La 295 : un segment se déclare DÉRIVE quand la question qu'il rejoue est déjà tranchée. La 296 : une décision « non concluante » rendue vaut mieux qu'une décision absente. La 299 : une méthode standard n'a pas à être re-testée.

La 301 ajoute : un appariement « en items » n'est pas un appariement en octets. La 302 : un facteur qui agit sur un compteur n'agit pas forcément sur les métriques ; une invariance déductible du code avant exécution n'est pas une mesure ; un témoin qui ne lit pas le facteur est un témoin de câblage. La 304 : un facteur déclaré n'est pas un facteur manipulé ; une prédiction « réfutée » sur une population mécaniquement nulle ne réfute rien.

La 308 ajoute trois leçons : (1) un banc VALIDE peut être un instrument AVEUGLE ; (2) c'est le dénominateur EFFECTIF qui décide si la fraction porte un signal, et il doit être publié ; (3) un zéro qui coïncide exactement avec les conditions de dénominateur nul est une CONVENTION, jamais une érosion.

La 311 ajoute : un bilan se refait sur les sources vivantes, jamais de mémoire ; une question successeur se choisit sur ce que le novelty-check montre NON ÉTABLI.

La 323 ajoute : un plan qui boucle sur les valeurs d'une variable déclarée manipulée duplique le plan du harnais et fait tomber le plafond de temps — une exécution = une valeur ; un générateur doit ÉCHOUER PROPREMENT quand le support fini est insuffisant pour N, pas boucler ; et un appel effectif qui échoue sur timeout sans dossier de run ne laisse aucun code à lire, donc aucune cause à trancher — la seule trace opposable d'un appel est la réponse d'outil.

## Notes de vérification

Repères : 265 (357 VALID) ; 267/269 (REJECTED) ; 268/271/272/287/288/292 (LIVRABLE_OK) ; 270/274/275/278/284/285/286 (HOLD) ; 279 (REJECTED) ; 294 (v014/v015 executee_echec, v016 evaluee) ; 295 (LIVRABLE_HOLD, prop. 296) ; 296 (P1 NON_CONCLUANTE ×24) ; 299 (LIVRABLE_HOLD, P1 SOUTENUE, 65 appels, 4 recherches web, 0,8058 USD) ; 301 (LIVRABLE_OK, DRIFT_NONE, MODEL_OK ×24, P1 SOUTENUE, segment DÉRIVE, prop. 302) ; 302 (LIVRABLE_OK, DRIFT_MINOR, canonical_model dégradé, 155 appels, 3 recherches web, 1,7322 USD ; 370 VALID mais bras table NON sous contrainte effective ; prototype INCHANGÉ) ; 303 (LIVRABLE_OK, DRIFT_NONE, 63 appels, 4 recherches web, 0,7291 USD) ; 304 (LIVRABLE_HOLD, 371–373 VALID relues, question NON TESTÉE) ; 308 (LIVRABLE_HOLD, 173 appels, 7 recherches web, 1,6338 USD, 375 et 377 VALID relues) ; 311 (LIVRABLE_HOLD, 51 appels, 7 recherches web, 0,5927 USD, segment CONSTRUCTIF, prop. 312) ; 314 (désignation, REJECTED, fil memoire-test CLOS, reprise sur la PHASE 0 — banc T0) ; 316–322 (justification T0 tranchée ; 322 = boucle infinie du générateur sur k=2, 11 mots distincts pour N=256) ; 323 (LIVRABLE_OK, DRIFT_NONE, canonical_model dégradé, P1 = NON_TESTEE ×24, 74 appels modèles, 4 recherches web, 0,6384 USD, aucun incident, aucun agent invité ni retiré ; quota 2/6 → 3/6, corrections 2/2 épuisées, sonde timeout 120 s, aucun dossier de run, aucune expérience Dyck au registre, 113 VALID non relues ni écartées, 22 statuts périmés). Source 323 : un [CLAIM_SUPPORTE] (rapport LLF Paris, Transformers and Dyck Languages — dégradation OOD par longueur, plate en profondeur).
