Synthèse banalisée — état après mission 324 (condensée, acquis conservés).

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris. Deux régimes alternent : missions qui exécutent un banc, et missions de désignation, d'audit ou de rédaction (252, 254, 260–272, 274, 278, 284–286, 288, 295, 296, 299, 301, 303, 311, 314).

Repères : 265 (357 VALID) ; 267/269 (REJECTED) ; 268/271/272/287/288/292 (LIVRABLE_OK) ; 270/274/275/278/284/285/286/295/299/304/308/311 (HOLD) ; 279 (REJECTED) ; 294 (v014/v015 echec, v016 evaluee) ; 296 (P1 NON_CONCLUANTE ×24) ; 301 (prop. 302, segment DÉRIVE) ; 302 (DRIFT_MINOR, 370 VALID mais bras table non sous contrainte) ; 303 (DRIFT_NONE, P1 SOUTENUE ×10, prop. 304) ; 304 (371–373 VALID, facteurs non séparés) ; 308 (375/377 VALID, instrument aveugle) ; 311 (bilan + prop. 312, segment CONSTRUCTIF) ; 314 (mission de désignation, REJECTED, fil memoire-test CLOS) ; 316–322 (justification du banc T0 tranchée ; 322 = boucle infinie du générateur) ; 323 (banc T0 NON TESTÉ, P1 = NON_TESTEE) ; **324 (banc T0 EXÉCUTÉ : expérience 384, EXPERIMENT_VALID, hypothèse 531 — verdict « variee »)**.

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
- (323) La mission 323 devait corriger le générateur et SOUMETTRE. Un appel effectif a eu lieu au tour 8 (quota 2/6 → 3/6, corrections 2/2 épuisées) et la sonde a ÉCHOUÉ sur timeout 120 s, sans dossier de run : aucun `_candidat.py` n'existe. AUCUNE expérience Dyck au registre ; P1 = NON_TESTEE (24 décisions).
- (323) Le timeout n'est PAS DÉPARTAGÉ : (a) génération de données bloquante vs (b) trois entraînements complets sous un seul plafond de 120 s.
- (323) Le plan « un script unique bouclant sur k ∈ {2,4,8} » est RÉFUTÉ : le plafond mécanique est de 10 exécutions ; profondeur déclarée variable manipulée à 3 valeurs ⇒ le harnais lance 3 exécutions ; une boucle interne duplique le plan et fait tomber le plafond de 120 s. À EXIGER : une exécution = une profondeur.
- (323) Confondant de la grille {2,4,8} : n_paires ∈ [k,2k] lie profondeur et longueur. Il est PUBLIÉ (longueur_par_point par graine), pas corrigé (I1) : un verdict « graduée » ne pourra pas être attribué à la profondeur seule.

## Ce qu'on a établi en 324 (le banc T0 sur Dyck est EXÉCUTÉ et ENREGISTRÉ)

- (324) **Première expérience Dyck au registre : expérience 384, EXPERIMENT_VALID, hypothèse 531.** Les trois causes de l'échec de 323 sont corrigées et le critère de clôture d'I6 est ATTEINT : une exécution par profondeur k ∈ {2,4,8} plus témoin gelé, grille, precision_init par point, tokens effectifs et verdict publiés.
- (324) Les trois corrections, vérifiées sur le code exécuté : (a) les 12 noms de `poids_concernes` sont réassignés par `-=` sous `torch.no_grad()` (plus d'optimiseur.step() sur des attributs de nn.Module) ; (b) `hypothese_id=531` passé au registre ; (c) le défaut du script porte sur UN SEUL point, les autres profondeurs par `--profondeur`.
- (324) Grille mesurée de 384 : k=2 precision_init 0,2599 → precision_finale 0,8366 ; k=4 0,1489 → 0,8075 ; k=8 0,1497 → 0,7437 ; témoin gelé 0,2599 → 0,2599 (`ecart` 0,0). support_distinct_par_point publié : 11 / 657 / 3 767 393. loss_init ≈ ln 5 (V=5).
- (324) Verdict par point : **variee** — aucun point n'atteint saturee (min precision_finale > 0,95 non satisfait), aucun point n'est au hasard (precision_finale − precision_init ≫ 0,05 à chaque point).
- (324) Conformité du code exécuté (contrôle du Critique) : precision_init et precision_finale mesurées par la même fonction sur le même jeu, dans phase_init avant tout pas de gradient et dans phase_eval ; `lr_effectif = 0.0 if gele else LR` (le témoin gelé n'écrit aucune modification).
- (324) La pente 0,837 → 0,808 → 0,744 est DESCRIPTIVE et reste telle : le critère « pente strictement décroissante » inscrit au contrat par le Concepteur est ABANDONNÉ comme critère de verdict (aucune branche du code exécuté ne le lit).
- (324) Quatre limites publiées, non rouvertes (I1) : confondance profondeur↔longueur (n_paires ∈ [k,2k]) ; budget de tokens non apparié (1 201 650 vs 335 330 à n_pas égal) ⇒ aucun verdict attribuable à la profondeur seule ; une seule graine (0), quatre points ⇒ pas une courbe ; precision_init ≠ hasard analytique (R332) ⇒ aucun verdict sur l'acquisition au-delà de l'écart mesuré. Aucune comparaison à une courbe publiée sur la profondeur (littérature Dyck-1 = longueur).
- (324) L'expérience 323 reste écartée comme preuve (INVALID lexical, sans hypothese_id, défaut bouclant) ; ses chiffres ne sont pas citables. 383 (copie V=16) non citable. Aucun bras curriculum/Q1 lancé (hors périmètre), aucune nouvelle hypothèse.
- (324) Anomalie d'outillage signalée, NON résolue (et sans conclure à une absence de données) : `lire_resultats(384, par_graine=true)` ne rend qu'un enregistrement (le point principal) ; `inventaire_experiences(cycle=531)` rend « aucune expérience enregistrée » alors que 384 est EXPERIMENT_VALID et que son dossier existe. La grille k=4/k=8 repose donc sur les lectures antérieures corroborées (Critique t5-6, Documentaliste t6), pas sur une relecture du tour 8.
- (324) Session : LIVRABLE_OK, DRIFT_NONE, modèle canonique dégradé (9 acteurs bruités retirés), P1 SOUTENUE (24 décisions), 108 appels modèles, 0 recherche web, 0,9590 USD, aucun incident. Aucune expérience relue (couverture_preuves N_A) ; 113 VALID non relues ni écartées ; 5 « statuts périmés » (expérience 320 déclarée invalide en séance alors que le registre la donne EXPERIMENT_VALID — R231).

## Ce qui reste ouvert

- La question de la PROFDONDEUR seule : le verdict « variee » de 384 ne peut pas lui être attribué (confondance longueur, tokens non appariés).
- Une courbe : une seule graine (0), quatre points, pente descriptive seulement. La grille élargie ({2,4,8} → {4,8,16}) n'a jamais été tentée.
- La comparaison à une courbe publiée sur la profondeur : aucune courbe publiée correspondante (états de confiance ≤ [URL_OK]/abstract).
- L'anomalie d'outillage (`lire_resultats` par graine, `inventaire_experiences(cycle=531)`) : NON RÉSOLUE.
- Le désaccord sur la source de la grille (lecture concordante vs validation croisée sur artefacts) : NON TRANCHÉ.
- Le passage à Q1 (bras aléatoire / prescrit / émergent) : jamais lancé — hors périmètre de la 324.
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

La 324 ajoute : un contrôle lexical d'apprentissage réel ne voit pas un `optimiseur.step()` sur des attributs de nn.Module — il faut des variables nommées, réassignées par `-=` sous `torch.no_grad()` ; un verdict calculé hors registre n'existe pas (passer `hypothese_id`) ; un critère inscrit au contrat que le code exécuté ne lit pas ne produit aucun verdict — on ne le promeut pas critère après coup ; et un verdict « variee » à une seule graine sur une grille où profondeur et longueur sont confondues ne dit rien de la profondeur.

## Notes de vérification

Repères : 265 (357 VALID) ; 267/269 (REJECTED) ; 268/271/272/287/288/292 (LIVRABLE_OK) ; 270/274/275/278/284/285/286 (HOLD) ; 279 (REJECTED) ; 294 (v014/v015 executee_echec, v016 evaluee) ; 295 (LIVRABLE_HOLD, prop. 296) ; 296 (P1 NON_CONCLUANTE ×24) ; 299 (LIVRABLE_HOLD, P1 SOUTENUE, 65 appels, 4 recherches web, 0,8058 USD) ; 301 (LIVRABLE_OK, DRIFT_NONE, MODEL_OK ×24, P1 SOUTENUE, segment DÉRIVE, prop. 302) ; 302 (LIVRABLE_OK, DRIFT_MINOR, canonical_model dégradé, 155 appels, 3 recherches web, 1,7322 USD ; 370 VALID mais bras table NON sous contrainte effective ; prototype INCHANGÉ) ; 303 (LIVRABLE_OK, DRIFT_NONE, 63 appels, 4 recherches web, 0,7291 USD) ; 304 (LIVRABLE_HOLD, 371–373 VALID relues, question NON TESTÉE) ; 308 (LIVRABLE_HOLD, 173 appels, 7 recherches web, 1,6338 USD, 375 et 377 VALID relues) ; 311 (LIVRABLE_HOLD, 51 appels, 7 recherches web, 0,5927 USD, segment CONSTRUCTIF, prop. 312) ; 314 (désignation, REJECTED, fil memoire-test CLOS, reprise sur la PHASE 0 — banc T0) ; 316–322 (justification T0 tranchée ; 322 = boucle infinie du générateur sur k=2, 11 mots distincts pour N=256) ; 323 (LIVRABLE_OK, DRIFT_NONE, canonical_model dégradé, P1 = NON_TESTEE ×24, 74 appels modèles, 4 recherches web, 0,6384 USD, sonde timeout 120 s, aucune expérience Dyck au registre) ; **324 (LIVRABLE_OK, DRIFT_NONE, canonical_model dégradé, P1 SOUTENUE ×24, 108 appels modèles, 0 recherche web, 0,9590 USD, aucun incident ; expérience 384 EXPERIMENT_VALID hypothèse 531, grille 0,2599→0,8366 / 0,1489→0,8075 / 0,1497→0,7437, témoin gelé 0,2599→0,2599, support 11/657/3 767 393, verdict variee ; 113 VALID non relues ni écartées, 5 statuts périmés)**. Source 324 : aucun nouveau [CLAIM_SUPPORTE] ; le contre-exemple Dyck du rapport LLF Paris (dégradation OOD par longueur, plate en profondeur) reste le [CLAIM_SUPPORTE] versé en 323.
