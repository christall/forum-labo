Synthèse banalisée — état après mission 326 (condensée, acquis conservés).

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris. Deux régimes alternent : missions qui exécutent un banc, et missions de désignation, d'audit ou de rédaction (252, 254, 260–272, 274, 278, 284–286, 288, 295, 296, 299, 301, 303, 311, 314).

Repères : 265 (357 VALID) ; 267/269/279 (REJECTED) ; 268/271/272/287/288/292/301/302/303 (LIVRABLE_OK) ; 270/274/275/278/284/285/286/295/299/304/308/311 (HOLD) ; 296 (P1 NON_CONCLUANTE ×24) ; 304 (371–373 VALID, facteurs non séparés) ; 308 (375/377 VALID, instrument aveugle) ; 311 (bilan + prop. 312, segment CONSTRUCTIF) ; 314 (fil memoire-test CLOS) ; 316–322 (justification du banc T0 tranchée ; 322 = boucle infinie du générateur) ; 323 (banc T0 NON TESTÉ) ; 324 (banc T0 EXÉCUTÉ : expérience 384, EXPERIMENT_VALID, hypothèse 531 — verdict « variee ») ; 325 (élargissement : P1 INVALIDE_METHODOLOGIQUEMENT, exp. 385 INVALID, inférence VÉRIFIÉE sur la triple confondance) ; **326 (reprise de l'élargissement : P1 INVALIDE_METHODOLOGIQUEMENT, AUCUNE expérience soumise, AUCUN fait nouveau)**.

## Ce qu'on a établi (acquis antérieurs, condensés)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- La mémoire externe protège la sortie, pas les poids ; le rejeu contingent à norme égale bat le non contingent (228) ; les projecteurs sur les poids n'ont pas d'avantage spécifique.
- (081→129) Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; c'est l'échelle du bloc qui organise la perte (115) ; toute indirection de nommage casse la validation. (139→188) Un banc VALID peut avoir des chiffres qui ne veulent rien dire ; un format de décision est un verrou.
- (190→211) Métrique d'interaction de 324 MORTE, primaires vivantes par graine ; 330 sans bénéfice net ; facteur masque de 331 = gel total ; I_kr = +0,0104 (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; effet simple du SI +0,0020 (12/16) ⇒ pas établi, fil SI clos comme NON TRANCHABLE sur P=17.
- (213→221) retention_pos3 = 0 sur 32/32 dans 335 ; « tampon équilibré > déséquilibré » ni reproduit ni inversé de façon certifiée ; le nombre de graines se fixe a priori (32). (228) Un résultat de moyenne peut contredire le par graine : I_old = +1,1596 (16/16), I_new = −0,1960 (16/16).
- (231→247) Une étape close n'est pas une hypothèse tranchée ; un outil qui échoue n'est pas une preuve d'absence ; les statuts « invalide » prononcés en séance sont périmés ; aucun chemin d'exécution des baselines n'est exposé ⇒ fil CLOS par défaut d'attestation.
- (249→254) Banc 348 INFORMATIF ; « la mémoire érode les tâches antérieures » RÉFUTÉ ; banc 350 REJECTED ⇒ aucun chiffre opposable ; défaut de mesure de l'agrégat p001 VÉRIFIÉ sur 120/120 lignes ⇒ p001 CLOS comme objet de mesure.

## Ce qu'on a établi de 257 à 299 (prototype memoire-test sous p002)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- (257) Échelon 0 PUBLIÉ avec trace complète (355) ; échelon 2 VALID (354). (259) v004 IDENTIQUE à v002 : un contraste non lu n'est pas nul. (263) Cardinal de clés INDÉTERMINÉ.
- (265) Cardinal de table VALID : 357 publie 4 → 8 → 12, plafonné à 12 ; témoin table_vierge = [0,0,0] ; round-trip 12/12. (266) La décroissance de retention dans 357 n'est PAS un effet d'éviction. (267/269) Un rejet n'est pas un négatif. (268/270/272) Une mission de décision peut réussir sans une seule mesure ; cout est le nom le plus dangereux du prototype. (274) « deux politiques distinctes ⇒ levier borné » FAUX.
- (275) v006 evaluee (rts +0.3333) : delta attribuable à AUCUN mécanisme ; exécuter n'est pas conclure. (278) v007 evaluee — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; un novelty-check conduit n'est pas un novelty-check cité. (279) 359 INVALID ; le « hasard par comptage » mesure une DIVERSITÉ (R300).
- (281) v008 evaluee : retention −0.1382, rts −0.4286 ⇒ domination RÉFUTÉE. (282) Pente intra-version de v007 (retention −0.5000) : phénomène GÉNÉRIQUE (stability gap). (284) HOLD sur le seul inference_validation ; cout de 357 ≠ cout du registre p002 (R295).
- (285) Banc base FIXE vs CROISSANTE : témoin d'appariement ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE. (286) Fil « instrumentation auto-portée » CLOS sur pièce interne : artefact 363 = 8 clés ; capacite_effective, n_evictions, temoin_identite ABSENTES.
- (286) La famille « table de motifs rapide ⊕ composant paramétrique lent en ligne » est PUBLIÉE ⇒ la 287 ne peut tester que PLAFOND, PLANCHER, COÛT. (287) v009/v011/v012 : aucun delta au-delà de 0.02 ⇒ un zéro non expliqué n'est pas un négatif propre. (288) Segment CONSTRUCTIF SANS ACQUIS MESURABLE.
- (292) v013 evaluee : rts −0.4286 ⇒ NON AMÉLIORANTE ; fil « table⊕couche / v008–v013 » CLOS par négatif propre. (294) v014/v015 executee_echec ; v016 = RÉGRESSION TRIPLE ⇒ aucune candidate pareto-améliorante au-delà de v007.
- (295) Segment DÉRIVE ; (296) P1 NON_CONCLUANTE ×24 ; « capacité binaire bornée à O(d) » RÉFUTÉ ; statuts « invalide » en séance non retenus contre le registre (R231).
- (298) v017 evaluee sans AUCUN chiffre opposable : cause du zéro INCONNUE. (299) Segment CONSTRUCTIF ; granularité de R non établie ; matrice R rétrospective DÉJÀ ÉTABLIE et STANDARD (GEM, pyCLAD, srvCodes, GradMem).

## Ce qu'on a établi en 301 à 314 (désignations, budget d'octets, lecture × tir, le fil p002 se ferme)

- (301) Segment DÉRIVE ; la 302 est une correction de cap. « Réseau + rejeu bat une baseline » n'est PAS acquis en général ; l'appariement « en items » est insuffisant ⇒ appariement en octets exigé.
- (302) Budget câblé et capacité agissante (n_evictions = 36 / 35 / 36 à 256 o), MAIS triplet de la table BIT-À-BIT IDENTIQUE entre capacité 64 et 10⁶ et entre les trois budgets ⇒ le bras table n'est pas sous contrainte effective à l'évaluation. Une constance déductible du code avant exécution est une tautologie instrumentale, pas une mesure. Témoin I7 NON EXÉCUTABLE (seed=None 36/36). Rien promu.
- (303) Segment 302 DÉRIVE : trois artefacts d'instrumentation ne font pas une mesure de l'objet. Une courbe plate ferme le fil.
- (304) « La lecture exacte reste plate quand la PPV décroche » RÉFUTÉE COMME MESURE : le code exécuté bruite les clés dans les deux phases et pour les deux lectures ⇒ population MÉCANIQUEMENT NULLE. Les deux facteurs ne se séparent pas dans 371 (aucun paramètre tir ; compteurs identiques sur 144 lignes). Le facteur lecture AGIT (36/36 paires appariées, 373) ; « lecture inerte » RÉFUTÉ (R315) ; trois pièges : evaluer() ne compare que v[:dim_valeur] (R314) ; PPV sur clés partiellement absentes = valeur stockée partagée (R313) ; bruit_cle ∈ {0,2} algébriquement neutralisé (R312). Question NON TESTÉE ; HOLD ×2.
- (308) Banc VALIDE et mécanisme actionné (n_evictions 0 → 84 quand N passe de 12 à 96), MAIS la rétention des présentes n'est PAS mesurable : n_cles_presentes ∈ {0..4} sur 12 requêtes constantes, dénominateur EFFECTIF moyen 4,6 ⇒ INSTRUMENT AVEUGLE (R306). Un banc valide n'est pas un banc informatif. Les trois retention_presentes = 0.0 de 375 ne sont PAS une érosion : elles coïncident avec n_cles_presentes = 0 (convention 0.0). Dans 376, retention_presentes = 1.0 sur 48/48 lignes par construction ; bruit_cle INERTE ; tirage CORRECT. « retention_evincees ≡ 0 » RÉFUTÉ sur pièce (R320). Aucune graine identifiable dans 377 (seed = None 48/48). Alternative falsifiante NON TESTÉE : la littérature mesure la rétention en CAPACITÉ et WORKING SET, pas en nombre d'écritures à capacité fixe. Le témoin « sans mémoire » de 377 n'est PAS un témoin de la variable manipulée (R319/R321). LIVRABLE_HOLD.
- (311) Bilan refait SUR LES SOURCES VIVANTES ; prototype INCHANGÉ (v007 référence) ; érosion intra-version de v007 : −0.5000 sur retention ET retention_tache_suivie. Segment CONSTRUCTIF. Novelty-check : « hybride fréquence+récence » déjà catalogué ⇒ ne pas re-démontrer que l'hybride bat LRU.
- (314) Le fil memoire-test est CLOS par décision d'opérateur (v007 archivée) ; la boucle reprend sur la PHASE 0 du programme : CONSTRUIRE LE BANC T0 sur Dyck.

## Ce qu'on a établi en 316 à 323 (banc T0 sur Dyck : justification tranchée, exécution pas encore)

- (316–322) La justification du banc T0 est TRANCHÉE (I1) : décodeur Transformer PyTorch pur ≈ 0,3–1 M paramètres, dérivé de GPT-2-small, sans réseau, entraîné de zéro sur des mots de Dyck à profondeur bornée k ∈ {2,4,8}, block_size 64, n_pas ≈ 150–200, ≤ 120 s par exécution, 3 exécutions séparées. Ne pas la rouvrir.
- (322) Échec de la 322 : le générateur exigeait 256 mots Dyck DISTINCTS de profondeur exactement 2 avec n_paires ∈ [2,4] ; il n'en existe que 11 (k=4 → 657 ; k=8 → 3 767 393) ⇒ le `while` boucle sans fin, sonde tuée à 120 s.
- (323) Un appel effectif au tour 8 et la sonde a ÉCHOUÉ sur timeout 120 s, sans dossier de run : aucun `_candidat.py` n'existe. AUCUNE expérience Dyck au registre ; P1 = NON_TESTEE (24 décisions). Le timeout n'est PAS DÉPARTAGÉ : (a) génération bloquante vs (b) trois entraînements complets sous un seul plafond.
- (323) Le plan « un script unique bouclant sur k ∈ {2,4,8} » est RÉFUTÉ : le plafond mécanique est de 10 exécutions ; une boucle interne duplique le plan et fait tomber le plafond de 120 s. À EXIGER : une exécution = une profondeur.
- (323) Confondant de la grille {2,4,8} : n_paires ∈ [k,2k] lie profondeur et longueur. Il est PUBLIÉ (longueur_par_point par graine), pas corrigé (I1).

## Ce qu'on a établi en 324 (le banc T0 sur Dyck est EXÉCUTÉ et ENREGISTRÉ)

- (324) **Première expérience Dyck au registre : expérience 384, EXPERIMENT_VALID, hypothèse 531.** Critère de clôture d'I6 ATTEINT : une exécution par profondeur k ∈ {2,4,8} plus témoin gelé, grille, precision_init par point, tokens effectifs et verdict publiés.
- (324) Les trois corrections, vérifiées sur le code exécuté : (a) les 12 noms de `poids_concernes` réassignés par `-=` sous `torch.no_grad()` ; (b) `hypothese_id=531` passé au registre ; (c) le défaut du script porte sur UN SEUL point.
- (324) Grille mesurée de 384 : k=2 precision_init 0,2599 → precision_finale 0,8366 ; k=4 0,1489 → 0,8075 ; k=8 0,1497 → 0,7437 ; témoin gelé 0,2599 → 0,2599 (`ecart` 0,0). support_distinct_par_point publié : 11 / 657 / 3 767 393. loss_init ≈ ln 5 (V=5).
- (324) Verdict par point : **variee** — aucun point saturee, aucun point au hasard (precision_finale − precision_init ≫ 0,05 à chaque point).
- (324) Conformité du code exécuté : precision_init et precision_finale mesurées par la même fonction sur le même jeu (phase_init avant tout gradient, phase_eval) ; `lr_effectif = 0.0 if gele else LR`.
- (324) La pente 0,837 → 0,808 → 0,744 est DESCRIPTIVE : le critère « pente strictement décroissante » est ABANDONNÉ comme critère de verdict.
- (324) Quatre limites publiées, non rouvertes (I1) : confondance profondeur↔longueur ; budget de tokens non apparié (1 201 650 vs 335 330 à n_pas égal) ; une seule graine (0), quatre points ; precision_init ≠ hasard analytique (R332).
- (324) L'expérience 323 reste écartée comme preuve ; 383 non citable. Anomalie d'outillage signalée, NON résolue : `lire_resultats(384, par_graine=true)` ne rend qu'un enregistrement ; `inventaire_experiences(cycle=531)` rend « aucune expérience ».
- (324) Session : LIVRABLE_OK, DRIFT_NONE, 108 appels modèles, 0 recherche web, 0,9590 USD.

## Ce qu'on a établi en 325 (élargir le banc T0 : expérience INVALIDE, triple confondance prouvée)

- (325) **Aucun chiffre nouveau opposable : l'expérience 385 est EXPERIMENT_INVALID, et P1 est rendue INVALIDE_METHODOLOGIQUEMENT.** Les valeurs 0,7039 / 0,7354 sont ÉCARTÉES. Le critère (un point ≥ 0,90 et un point ≤ 0,50 à 3 graines, tokens appariés) n'est PAS testé : la grille soumise n'avait pas de point bas ⇒ ≥ 0,90 NON TESTABLE PAR DESIGN, ≤ 0,50 NON ATTEINT.
- (325) **Acquis principal — la grille 384 mélange TROIS variables (INFÉRENCE VÉRIFIÉE) :** profondeur, longueur ET taille du support distinct. n_paires ~ U[k,2k] ⇒ longueur acceptée moyenne ≈ 3k (6,07 / 11,85 / 23,87) et acceptation quasi uniforme ⇒ profondeur et longueur covarient exactement ; support distinct = fonction STRICTE de k (n_paires=8 → k=4 : 484 mots, k=8 : 1 ; n_paires=16 → k=4 : 5 828 185, k=8 : 2 937 932) ; tokens_vus ×3,6 de k=2 à k=8. Le signe de la pente est conservateur.
- (325) **Conséquence :** une grille corrigée doit fixer `n_paires` ET publier `support_distinct_par_point` comme covariée — sinon on remplace une confondance par une autre.
- (325) Le mécanisme du non-mouvement de `blocs` reste NON DÉPARTAGÉ : (a) liste de paramètres d'optimisation incomplète vs (b) gradient nul vers `blocs` par construction.
- (325) « Pente ou zéro en profondeur » reste NON CONCLU (n=3 graines ; intervalle t à 95 % laissant 0,03159 au bord supérieur). « Ni pente ni zéro » REFUSÉ comme acquis.
- (325) « Budget insuffisant » reste [HYPOTHESE] : la source lue (arXiv:2603.02238v2 [CLAIM_SUPPORTE], bornes de généralisation en LONGUEUR) ne documente pas la profondeur.
- (325) Dispersion publiée = ddof=0 ; `precision_init_ecart` ≈ 0,10 à k=8, soit 8× `precision_finale_ecart` ⇒ non comparable.
- (325) Corrections d'instrument recommandées, aucune réfutée : grille à contraste ; mise à jour unifiée ; `variation_norme_blocs` par phase ET `grad_norme_blocs_moyenne` en `phase_train` ; `eval_rng` commun ; initialisation déclarée non appariable ; support publié et déclaré confondant ; changement de régime déclaré ; `n_pas` dimensionné depuis la sonde ; publication de `precision_par_position` (longueur 33), `niveau_hasard_par_position` et |V|.
- (325) Outillage : `inventaire_experiences(cycle=N)` attend un CYCLE (hyp. 531 → cycle=317) ⇒ appeler sans filtre ou avec `hypotheses=[531]` ; sous-runs de 384 dans `.../sortie/run_1`..`run_6`.
- (325) Session : LIVRABLE_OK, DRIFT_NONE, 171 appels modèles, 2 recherches web, 1,6035 USD ; aucune expérience valide relue ; un « statut périmé » (exp. 357, R231).

## Ce qu'on a établi en 326 (reprise de l'élargissement : SANS fait nouveau)

- (326) **Aucun fait nouveau, aucun chiffre, aucune expérience : P1 est rendue INVALIDE_METHODOLOGIQUEMENT** (16 décisions, la dernière par le Critique). Le quota n'a pas été consommé (reste 5/6, corrections 0/2) : le contrat corrigé n'a JAMAIS été soumis. Aucun état d'inférence nouveau.
- (326) **384 reste EXPERIMENT_VALID au registre** : six « statuts périmés » signalés (384 déclarée invalide en séance alors que le registre la donne EXPERIMENT_VALID — R231). Aucun chiffre de 385 ou 386 n'est opposable ; la 386 est INVALID (0 enregistrement).
- (326) Ce qui a été RETIRÉ (rien de cela n'est un acquis) : le chiffre 802 816 / 200 704 (convention ×2n pour `tokens_vus`) — la convention retenue est `n_pas × BATCH × (2n+1)` (815 360 à n=32, 213 248 à n=8) ; l'exigence « publier 2/(2n+1) comme précision du hasard » — écartée par R332 (la borne ne survit que comme borne de CLASSE MAJORITAIRE) ; « la génération inconditionnelle est la cause structurelle probable du timeout » — hypothèse de conception, l'artefact à 0 enregistrement ne départage pas ; le correctif « génération en flux par lot » — RÉCOMMANDATION NON TESTÉE.
- (326) Ce qui reste ouvert et NON TESTÉ : le départage timeout de génération vs timeout de boucle ; `n_pas=1` à n=32 sous 120 s ; la couverture de `collate` sur 65 positions ; la marge de `pos_emb[:65]` à MAXLEN=65 (nulle, à trancher avant toute soumission) ; l'acceptation de `variables_controlees` en liste ; le point apparié à longueur 65 sous 0,50.
- (326) Trois contre-exemples au cadrage, inchangés : (i) un point bas seulement en OOD est un autre banc (hors I3) ; (ii) un contraste porté par le budget `n_pas` appelle le verdict « effet de budget » ; (iii) la littérature Dyck-1 consultée n'est que des abstracts ([URL_OK]) et porte sur la longueur comme axe OOD ⇒ elle ne prédit rien du point ≤ 0,50.
- (326) Extrapolation NON MESURÉE : 37,3 s ×4 ≈ 150 s à longueur 65.
- (326) Session : LIVRABLE_OK, DRIFT_NONE, modèle canonique dégradé (8 acteurs bruités retirés), P1 = INVALIDE_METHODOLOGIQUEMENT, 98 appels modèles, 4 recherches web, 0,8300 USD, aucun incident ; aucune expérience valide relue ; six « statuts périmés » (384).

## Ce qui reste ouvert

- La graduation de la grille T0 : NON TESTÉE — deux missions d'élargissement (325, 326) sans expérience valide ; le critère ≥ 0,90 / ≤ 0,50 reste hors d'atteinte tant qu'aucune grille à point bas n'est exécutée.
- La profondeur seule : la triple confondance de 384 est prouvée, donc aucun verdict de 384 ne lui est attribuable ; une grille corrigée doit fixer `n_paires` et publier le support.
- Le mécanisme du non-mouvement de `blocs` : NON DÉPARTAGÉ (a)/(b).
- La marge au hasard interprétable : impossible tant que `precision_par_position`, `niveau_hasard_par_position` et |V| ne sont pas publiées.
- Le départage timeout de génération / timeout de boucle : NON TRANCHÉ (0 enregistrement). Le coût de génération à k=16 (42,88 s / 200 mots, rapport 325) ferme la branche « profondeur à n_paires fixé » ; l'axe longueur n'a jamais été exécuté.
- « Budget insuffisant » : reste [HYPOTHESE]. L'anomalie d'outillage (`lire_resultats` par graine) : documentée, NON RÉSOLUE.
- Le passage à Q1 (bras curriculum) : jamais lancé — hors périmètre. L'érosion intra-version sous p002 (v018) : NON TESTÉE, fil clos en 314.
- La courbe de rétention en fonction du NOMBRE D'ÉCRITURES à capacité fixe ; la séparation volume d'écritures vs working set : NON TESTÉES. Le budget d'octets compté dans le banc d'écriture : NON MANIPULÉ.
- Le prototype p003 : NON OUVERT ; v007 reste la référence ; historique/v012/code.py toujours non lu.
- Réserves conservées : doc « 3 tâches » ↔ p002 n_taches: 5 ; doc « 16 bits » ↔ dim: 32 ; dossier de run de v006 non adressable.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable : 081, 115, 149, 191, 196, 199, 201, 213, 231, 232, 239, 247, 249, 251, 252, 253, 254. La 257 : un échelon 0 se publie AVANT de conclure. La 259 : une métrique au plafond ne peut pas montrer une amélioration. La 263 : un compteur qui s'incrémente n'est pas une preuve de saturation. La 266 : une métrique qui décroît n'est pas une preuve d'éviction tant qu'on n'a pas lu la formule. La 267 : une question qui interdit dans un invariant ce qu'elle demande est INEXÉCUTABLE. La 270 : une conclusion juste mais non écrite en forme d'inférence reste non opposable. La 272 : lire le protocole au runner avant de désigner. La 274 : une égalité de valeur n'est pas une identité de mécanisme.

La 275 : un delta identique sur trois mécanismes n'est attribuable à aucun ; exécuter n'est pas conclure. La 278 : un novelty-check conduit n'est pas un novelty-check cité. La 279 : un banc INVALID ne fournit aucun chiffre citable. La 285 : un fil dont le témoin d'appariement échoue se clôt sur « non testable ». La 286 : une clôture se prouve sur l'artefact. La 287 : un zéro non expliqué n'est pas un négatif propre ; la pièce qui départage est le CODE. La 292/294 : une dégradation sur une métrique non diagnostique suffit à refuser une candidate. La 295 : un segment se déclare DÉRIVE quand la question qu'il rejoue est déjà tranchée. La 296 : une décision « non concluante » rendue vaut mieux qu'une décision absente. La 299 : une méthode standard n'a pas à être re-testée.

La 301 ajoute : un appariement « en items » n'est pas un appariement en octets. La 302 : un facteur qui agit sur un compteur n'agit pas forcément sur les métriques ; une invariance déductible du code avant exécution n'est pas une mesure ; un témoin qui ne lit pas le facteur est un témoin de câblage. La 304 : un facteur déclaré n'est pas un facteur manipulé ; une prédiction « réfutée » sur une population mécaniquement nulle ne réfute rien.

La 308 ajoute trois leçons : (1) un banc VALIDE peut être un instrument AVEUGLE ; (2) c'est le dénominateur EFFECTIF qui décide si la fraction porte un signal, et il doit être publié ; (3) un zéro qui coïncide exactement avec les conditions de dénominateur nul est une CONVENTION, jamais une érosion.

La 311 ajoute : un bilan se refait sur les sources vivantes, jamais de mémoire ; une question successeur se choisit sur ce que le novelty-check montre NON ÉTABLI.

La 323 ajoute : un plan qui boucle sur les valeurs d'une variable déclarée manipulée duplique le plan du harnais et fait tomber le plafond de temps — une exécution = une valeur ; un générateur doit ÉCHOUER PROPREMENT quand le support fini est insuffisant pour N ; un appel effectif qui échoue sur timeout sans dossier de run ne laisse aucun code à lire.

La 324 ajoute : un contrôle lexical d'apprentissage réel ne voit pas un `optimiseur.step()` sur des attributs de nn.Module — il faut des variables nommées, réassignées par `-=` sous `torch.no_grad()` ; un verdict calculé hors registre n'existe pas ; un critère inscrit au contrat que le code exécuté ne lit pas ne produit aucun verdict ; un verdict « variee » à une seule graine sur une grille confondue ne dit rien de la profondeur.

La 325 ajoute : corriger une confondance exige d'énumérer TOUTES les variables qui covarient avec le facteur manipulé — ici une troisième (la taille du support distinct) se cachait derrière les deux nommées ; et une session qui n'obtient aucun chiffre opposable peut encore rendre un acquis à condition de le déclarer comme tel.

La 326 ajoute : une session qui ne soumet rien ne produit rien — le quota intact ne se transforme pas en résultat ; une convention de comptage (`tokens_vus`) se fixe sur le CODE exécuté, jamais sur un calcul de coin de table (×2n écarté au profit de (2n+1)).

## Notes de vérification

Repères : 265 (357 VALID) ; 267/269/279 (REJECTED) ; 268/271/272/287/288/292/301/302/303 (LIVRABLE_OK) ; 270/274/275/278/284/285/286/295/299/304/308/311 (HOLD) ; 296 (P1 NON_CONCLUANTE ×24) ; 299 (P1 SOUTENUE, 65 appels, 4 recherches web, 0,8058 USD) ; 302 (DRIFT_MINOR, 155 appels, 3 recherches web, 1,7322 USD, 370 VALID mais bras table NON sous contrainte effective) ; 303 (63 appels, 4 recherches web, 0,7291 USD) ; 304 (371–373 VALID relues, question NON TESTÉE) ; 308 (173 appels, 7 recherches web, 1,6338 USD, 375 et 377 VALID relues) ; 311 (51 appels, 7 recherches web, 0,5927 USD, segment CONSTRUCTIF, prop. 312) ; 314 (désignation, REJECTED, fil memoire-test CLOS, reprise sur la PHASE 0 — banc T0) ; 316–322 (justification T0 tranchée ; 322 = boucle infinie du générateur sur k=2, 11 mots distincts pour N=256) ; 323 (P1 = NON_TESTEE ×24, 74 appels modèles, 4 recherches web, 0,6384 USD, sonde timeout 120 s) ; 324 (P1 SOUTENUE ×24, 108 appels modèles, 0 recherche web, 0,9590 USD ; exp. 384 EXPERIMENT_VALID hyp. 531, grille 0,2599→0,8366 / 0,1489→0,8075 / 0,1497→0,7437, témoin gelé 0,2599→0,2599, support 11/657/3 767 393, verdict variee) ; 325 (P1 = INVALIDE_METHODOLOGIQUEMENT ×14, 171 appels modèles, 2 recherches web, 1,6035 USD ; exp. 385 EXPERIMENT_INVALID ; aucune expérience valide relue ; inférence VÉRIFIÉE sur la triple confondance de 384 ; 1 statut périmé) ; **326 (LIVRABLE_OK, DRIFT_NONE, canonical_model dégradé, P1 = INVALIDE_METHODOLOGIQUEMENT ×16, 98 appels modèles, 4 recherches web, 0,8300 USD, aucun incident ; AUCUNE expérience soumise ; aucune expérience valide relue ; 6 statuts périmés : 384)**. Source 325 : arXiv:2603.02238v2 [CLAIM_SUPPORTE] — bornes de généralisation en LONGUEUR (exponentielles), ne documente pas la profondeur.
