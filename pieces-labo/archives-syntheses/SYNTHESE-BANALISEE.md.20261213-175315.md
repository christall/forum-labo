Synthèse banalisée — état après mission 303 (version condensée, tous les acquis conservés).

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui exécutent un banc, et missions de désignation, d'audit, de méta-évaluation, de proposition ou de rédaction (252, 254, 260, 262, 266–272, 274, 278, 284–286, 288, 295, 296, 299, 301, 303). Ont exécuté (entre autres) : 201, 209, 211, 221, 223, 225, 253, 257, 265 (357 VALID), 275 (v006), 279 (358/359 INVALID), 287 (v009–v012), 292 (v013), 294 (v014–v016), 298 (v017), 302 (banc à budget d'octets balayé, 370 VALID).

Repères : 265 (357 VALID) ; 267/269 (REJECTED) ; 268/271/272/287/288/292 (LIVRABLE_OK) ; 270/274/275/278/284/285/286 (HOLD) ; 279 (REJECTED) ; 294 (v014/v015 executee_echec, v016 evaluee) ; 295 (LIVRABLE_HOLD) ; 296 (LIVRABLE_OK, P1 NON_CONCLUANTE ×24) ; 299 (LIVRABLE_HOLD, P1 SOUTENUE, prop. 300) ; 301 (LIVRABLE_OK, P1 SOUTENUE, prop. 302, segment DÉRIVE) ; 302 (LIVRABLE_OK, P1 SOUTENUE, DRIFT_MINOR, 370 VALID mais question non testée pour le bras table) ; 303 (LIVRABLE_OK, tous gates PASS, DRIFT_NONE, P1 SOUTENUE ×10, segment DÉRIVE, prop. 304).

## Ce qu'on a établi (acquis antérieurs, condensés)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- La mémoire externe protège la sortie, pas les poids ; le rejeu contingent à norme égale bat le non contingent (228) ; les projecteurs sur les poids n'ont pas d'avantage spécifique.
- (081→129) Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; c'est l'échelle du bloc qui organise la perte (115) ; toute indirection de nommage casse la validation. (139→188) Un banc VALID peut avoir des chiffres qui ne veulent rien dire ; un format de décision est un verrou.
- (190→211) La métrique d'interaction de 324 est morte ; en relisant par graine les primaires vivent ; 330 tourne mais aucun bénéfice net revendicable ; facteur masque de 331 = gel total ; I_kr = +0,0104 (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; effet simple du SI +0,0020 (12/16) ⇒ pas établi, fil SI clos comme NON TRANCHABLE sur P=17.
- (213→221) retention_pos3 = 0 sur 32/32 dans 335 ; « tampon équilibré > déséquilibré » ni reproduit ni inversé de façon certifiée ; un EXPERIMENT_VALID n'est pas une garantie de résultat ; le nombre de graines se fixe a priori (32).
- (228) Un résultat de moyenne peut contredire le résultat par graine : I_old = +1,1596 (16/16), I_new = −0,1960 (16/16) ⇒ « aucune interaction KV × rejeu » RÉFUTÉ.
- (231→247) Une étape close n'est pas une hypothèse tranchée ; un outil qui échoue n'est pas une preuve d'absence ; les statuts « invalide » prononcés en séance sont périmés ; aucun chemin d'exécution des baselines n'est exposé aux agents ⇒ fil CLOS par défaut d'attestation.
- (249→254) Banc 348 INFORMATIF ; « la mémoire érode les tâches antérieures » RÉFUTÉ ; banc 350 REJECTED ⇒ aucun chiffre opposable ; défaut de mesure de l'agrégat p001 VÉRIFIÉ sur 120/120 lignes ⇒ p001 CLOS comme objet de mesure.

## Ce qu'on a établi de 257 à 279 (prototype memoire-test sous p002)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- (257) L'échelon 0 est PUBLIÉ avec sa trace complète (355) ; l'échelon 2 est VALID (354) ; l'échelon 1 n'a PAS été franchi. (259) v004 est IDENTIQUE à v002 : un contraste non lu n'est pas nul. (260/262) Le fil éviction sous p002 est BORNÉ ⇒ changer le protocole, pas raffiner la statistique. (263) Le cardinal de clés est INDÉTERMINÉ (len(etat) = cardinal de SCHÉMA).
- (265) L'instrumentation du cardinal de table est VALID : 357 publie 4 → 8 → 12, plafonné à 12 ; témoin table_vierge = [0,0,0] ; round-trip 12/12. (266) La décroissance de retention dans 357 n'est PAS un effet d'éviction : ensemble CROISSANT sur table plafonnée ⇒ chute attendue par construction. (267/269) Un rejet n'est pas un négatif. (268/270/272) Une mission de décision peut être un succès sans une seule mesure ; cout est le nom le plus dangereux du prototype. (274) « deux politiques distinctes ⇒ levier borné » FAUX (coïncidence de quantification).
- (275) v006 evaluee (rts +0.3333) : ce delta n'est attribuable à AUCUN mécanisme (rts_denominateur NON ATTESTÉ) ; exécuter n'est pas conclure. (278) v007 evaluee — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; un novelty-check réellement conduit n'est pas un novelty-check cité. (279) 359 INVALID (boucle d'entraînement, R299) ; le « hasard par comptage » mesure une DIVERSITÉ, pas une probabilité (R300).

## Ce qu'on a établi en 281 à 288 (Hopfield, pente, audits, banc de bases, table⊕couche, bilan)

- (281) v008 evaluee (Hopfield moderne) : retention −0.1382, rts −0.4286 ⇒ domination de v008 sur v007 RÉFUTÉE. (282) La pente intra-version de v007 (retention −0.5000) est un phénomène GÉNÉRIQUE (stability gap) ⇒ non imputable au prototype. (284) HOLD sur le seul inference_validation ; cout de 357 ≠ cout du registre p002 (R295).
- (285) Le banc base FIXE vs base CROISSANTE n'a rien mesuré : témoin d'appariement au runner ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE avec ce banc. (286) La clôture du fil « instrumentation auto-portée » est établie sur pièce interne : artefact 363 = 8 clés seulement ; capacite_effective, n_evictions, temoin_identite absentes ; retention_detail_par_tache ne remplace pas la matrice R. Fil clos, pas rouvert.
- (286) Le novelty-check porte sur la QUESTION, pas sur le fil : la famille « table de motifs rapide ⊕ composant paramétrique lent en ligne » est PUBLIÉE (DualNet, Semi-parametric Memory Consolidation, PAMT — [CLAIM_SUPPORTE]) ⇒ la 287 ne peut tester que le PLAFOND, le PLANCHER et le COÛT. (287) La question a été posée et n'a pas reçu de réponse : v009/v011/v012 evaluee, aucun delta au-delà de 0.02, cinq mécanismes candidats, code de v012 non lu ⇒ un zéro non expliqué n'est pas un négatif propre. (288) Segment CONSTRUCTIF SANS ACQUIS MESURABLE ; candidates hors référence et hors échec = SIX.

## Ce qu'on a établi en 292 à 299 (v013–v017, désignations, antériorité)

- (292) v013 evaluee n'améliore rien et dégrade une métrique : acq +0.0000, ret +0.0000, gen +0.0000, cout −0.0000, rts −0.4286 ⇒ NON AMÉLIORANTE ; un gain sur la tâche rejouée n'est pas un gain ; fil « table⊕couche / v008–v013 » CLOS par négatif propre.
- (294) Deux échecs consécutifs (v014, v015) sur la même ligne shape_base.py:289 ; leur disparition en v016 n'établit pas la cause (R308). v016 est une RÉGRESSION TRIPLE (acq −0.6, ret −0.3618, gen −0.8) ⇒ aucune candidate pareto-améliorante au-delà de v007.
- (295) Segment jugé DÉRIVE : question de la décrue déjà tranchée (282) reproposée, aucun observable d'éviction, quota 0. Novelty-check sourcé : « uniforme vs priorisé à budget apparié » DÉJÀ ÉTABLI (arXiv:2407.09702) ; gain du non-uniforme CONDITIONNÉ au faible volume de rejeu (arXiv:2605.10236v4). Aucune décision P1 rendue ⇒ LIVRABLE_HOLD (blocage de FORME).
- (296) P1 = NON_CONCLUANTE rendue 24 fois, LIVRABLE_OK : une décision « non concluante » rendue vaut mieux qu'une décision absente. « La capacité d'une mémoire associative binaire est bornée à O(d) » RÉFUTÉ (Hopfield moderne : capacité exponentielle). ESN et Avalanche disponibles, NON EXÉCUTÉS. Les statuts « invalide » prononcés en séance ne valent rien contre le registre (R231).
- (298) v017 evaluee sans AUCUN chiffre opposable : trois compteurs d'appariement NON publiés, cause du zéro INCONNUE ; attribution via v016 RÉFUTÉE ; fil « table associative bornée » NON CLOS.
- (299) Segment CONSTRUCTIF ; l'obstacle est nommé : lire_prototype publie « étapes : 5 » alors que p002 déclare 5 tâches × 3 pas ⇒ la granularité de R n'est pas établie, toute population de témoin écrite d'avance est un POSTULAT ; la méthode « matrice R rétrospective » est DÉJÀ ÉTABLIE et STANDARD (GEM, pyCLAD, srvCodes, GradMem) ⇒ c'est son application qui est en question ; LIVRABLE_HOLD sur le seul inference_validation.

## Ce qu'on a établi en 301 (bilan, verdict de segment, proposition 302)

- (301) Le segment écoulé est jugé DÉRIVE, et le verdict est appuyé au registre et à la synthèse (l'arbitre le note explicitement). La conséquence est appliquée : la 302 est une correction de cap, pas une prolongation.
- (301) Le novelty-check a porté sur la QUESTION testée, pas seulement sur le fil : deux sources [CLAIM_SUPPORTE] (fiche patrimoine du rejeu, arXiv:1706.08840 ; protocole de non-infériorité à budget en OCTETS, MDPI 2026) et sept [URL_OK] vérifiées mais NON LUES — des pistes, pas des preuves.
- (301) La question « un réseau + rejeu bat-il une baseline ? » n'est PAS acquise en général : un tampon mémoire ne garantit à lui seul ni moins d'oubli ni meilleure généralisation ⇒ la 302 ne peut tester qu'un aspect NON établi (budget en octets, motifs corrélés, composition).
- (301) L'appariement « en items » de p002/p003 est insuffisant : le protocole publié apparie le budget en octets et impose une non-infériorité ⇒ c'est cette forme qui est désormais exigée.
- (301) La session est propre en forme : LIVRABLE_OK, tous gates PASS, DRIFT_NONE, MODEL_OK ×24, aucun incident, aucune inférence non résolue ; P1 = SOUTENUE (24 décisions, dernière rendue par la Critique) ; 88 appels modèles, 16 recherches web, 1,0688 USD. Aucune expérience soumise ni relue (103 VALID non relues ni écartées) ⇒ registre inchangé.

## Ce qu'on a établi en 302 (budget d'octets balayé : la table ne bouge pas — et ce n'est pas une mesure)

- (302) Le budget a bien été câblé : --budget_octets lu réellement à trois valeurs (256 o / 1 Ko / 8 Ko), capacite_effective écrite par budget (plus de constante 12), et la capacité agit — n_evictions = 36 / 35 / 36 à 256 o. Un facteur qui agit sur un compteur n'est pas encore un facteur qui se voit dans les métriques.
- (302) La table publie un triplet BIT-À-BIT IDENTIQUE entre capacité 64 (36 évictions) et capacité 10⁶ (0 éviction), et entre les trois budgets ⇒ aucune métrique ne voit la capacité : le bras « table » n'est pas sous contrainte effective à l'évaluation.
- (302) Le mécanisme de cette invariance est SUPPOSÉ, pas établi : clé exacte + rng_train recréé identiquement par cellule ⇒ mêmes clés ⇒ mêmes réponses. Cohérent avec le code lu, non isolé par un témoin dédié.
- (302) La portée de I4 a été RESTREINTE : « pas de croisement mesuré sur la table » est déductible du code avant exécution ⇒ tautologie instrumentale, pas mesure. Le marqueur H499 REFUTEE reste au registre, mais la forme propre à une table plafonnée reste NON TESTÉE. Un résultat impliqué par le code n'est pas un résultat mesuré.
- (302) Deux témoins ont été écartés, et c'est un acquis : le « témoin de non-effet du budget » sur le réseau 660 o est retiré par son auteur (trois valeurs identiques ⇒ il ne lit pas budget_octets : témoin de câblage, pas propriété scientifique) ; « paramètre déclaré mais mort » est requalifié en instrument à réponse binaire et non monotone en capacité (le paramètre agit, c'est la fonction de lecture qui le cache).
- (302) Le témoin mécanique I7 (v007) est déclaré NON EXÉCUTABLE : seed=None sur les 36 lignes (R267) ⇒ la validité n'est pas concluable par ce canal, et la mission le dit au lieu de conclure.
- (302) Rien n'a été promu au prototype : v007 reste la référence ; le banc 370 est hors prototype ; la variabilité par graine du réseau apparié n'est pas publiée comme telle ; l'incohérence I2/I6(c) n'est pas tranchée.
- (302) Le correctif pertinent est nommé et non soumis : interroger la table par plus proche voisin (ou un tir où elle perd des clés utiles à l'évaluation) — c'est un changement de mécanisme, donc une décision de mission (quota 3/6, reste 3).
- (302) La session est propre en forme : LIVRABLE_OK, tous gates PASS, DRIFT_MINOR, canonical_model dégradé autorisé (7 acteurs bruités retirés), aucun incident, aucune inférence déclarée ; P1 = SOUTENUE (24 décisions : seize NON_CONCLUANTE puis huit SOUTENUE) ; 155 appels modèles, 3 recherches web, 1,7322 USD. Quatorze « statuts périmés » signalés (R231).

## Ce qu'on a établi en 303 (désignation de la suite, constructivité du segment, proposition 304)

- (303) Le segment écoulé (302) est jugé DÉRIVE, et le verdict est rendu explicitement sur preuves d'artefacts : trois artefacts d'instrumentation (câblage du budget, requalification du paramètre d'éviction, retrait du témoin de câblage) ne constituent pas une mesure de l'objet ; la courbe table − réseau n'est publiée pour aucun bras ; aucun chiffre nouveau opposable. Un segment d'instrumentation sans mesure de l'objet est une dérive, même propre en forme.
- (303) Le novelty-check a porté sur la QUESTION exacte, pas sur le fil : trois sources [CLAIM_SUPPORTE] — la fonction de lecture décide de la capacité observable (arXiv:2605.05189 : seuils de capacité top-1 vs listwise, la capacité dépendant du critère de lecture et non des seuls degrés de liberté de la matrice) ; la forme d'appariement en octets (Equal-Byte, MDPI Machine Learning and Knowledge Extraction 8(7) 212, fiche patrimoine f1797165737-74f37b : total d'octets constant, marge de non-infériorité 5 %) ; la condition d'interférence de CLS (patrimoine f1797165539-1bfa94, Kumaran, Hassabis & McClelland 2016 : apprentissage rapide sur données corrélées ⇒ interférence ⇒ apprentissage lent intercalé). Un [URL_OK] non lu (dictionnaire neural différentiable, NeurIPS 2024) reste une piste.
- (303) Ce qui est DÉJÀ ÉTABLI et ne doit pas être re-testé : la fonction de lecture détermine la capacité (théorie, substrat linéaire) ; l'appariement en octets (protocole publié) ; la condition d'interférence de CLS (énoncée par les auteurs). Ce qui reste OUVERT et que la 304 peut tester : l'effet de la fonction de lecture sur notre substrat borné en octets (clé exacte vs plus proche voisin), et le coût de stockage annexe + budget de réglage dans l'appariement — deux termes que la 302 avait omis.
- (303) La nouveauté du contraste « table vs réseau à budget apparié » est déclarée ÉTROITE et possiblement un artefact du protocole jouet (32 bits, bruit 2 bits) : la 304 le dit, et l'intérêt principal revendiqué est le prototype p003, pas la nouveauté du contraste. Une courbe plate ferme le fil — critère de clôture écrit dans la 304 (l'arbitre le vérifie explicitement).
- (303) La session est propre en forme : LIVRABLE_OK, tous gates PASS, DRIFT_NONE, MODEL_OK ×15, aucun incident, aucune inférence non résolue, aucun agent invité ni retiré ; P1 = SOUTENUE (10 décisions, cheminement unanime, dernière rendue par la Critique) ; 63 appels modèles, 4 recherches web, 0,7291 USD.
- (303) Elle ne prétend à aucun chiffre : aucune expérience VALID relue ni écartée avec motif (103 VALID non relues), couverture_preuves N_A ⇒ le registre est inchangé, le prototype aussi (v007 référence).
- (303) Un fait ouvert a été isolé plutôt que tranché : la contradiction 68 vs 100 sur n_items est traitée comme fait ouvert bloquant et le retrait du « ≈2/5 » est cohérent — une contradiction non tranchée se déclare, elle ne se moyenne pas.

## Ce qui reste ouvert

- La forme propre à une table d'exemplaires plafonnée sous contrainte effective : NON TESTÉE — il manque un tir où la table perd des clés utiles à l'évaluation (seed publié) ou une interrogation par plus proche voisin. Objet direct de la 304.
- L'effet de la fonction de lecture (clé exacte vs plus proche voisin) sur notre substrat borné en octets : NON TESTÉ — la théorie dit qu'elle décide de la capacité observable ; notre banc ne l'a jamais fait varier.
- Le coût de stockage annexe et le budget de réglage dans l'appariement en octets : NON COMPTÉS — deux termes manquants du protocole Equal-Byte repris en 302.
- Le prototype p003 (version suivante, régime A/B) : NON OUVERT — son intérêt est déclaré supérieur à celui du contraste table vs réseau.
- Le mécanisme de l'invariance de la table : supposé (clé exacte + rng_train recréé), non isolé par témoin dédié.
- La variabilité par graine du réseau apparié : non publiée comme telle ⇒ à déclarer dans toute lecture future.
- L'incohérence I2 / I6(c) (2048 paramètres pour 60 paires à 8 Ko) : non tranchée. La contradiction 68 vs 100 sur n_items : fait ouvert bloquant.
- La variance et l'IC par bras du régime « très faible volume de rejeu × substrat associatif borné × signal de progrès » : non mesuré.
- Le témoin Echo State Network : jamais exécuté chez nous ; « un réservoir fixe suffit-il à séparer les motifs sous p002 » est NON TESTÉE.
- La matrice R_i,j par tâche et par étape, à dénominateur fixe : non publiée ; 363 ne la publie pas ; granularité de R NON ÉTABLIE ⇒ la déclaration de p003 est bloquée au niveau du runner.
- Le dénominateur de retention_tache_suivie dans le RUNNER : toujours non attesté pour la valeur finale ; seul le dénominateur par étape est établi (0/4/8 dans 357).
- Le plafond, le plancher et le coût d'une couche paramétrique en ligne ajoutée à la table de p002 : toujours NON TESTÉ au sens d'un résultat ; historique/v012/code.py toujours non lu.
- La table de motifs trouve-t-elle des motifs sous p002 : non su — la règle de priorité n'a jamais été observée en fonctionnement.
- Réserves conservées : doc « 3 tâches » ↔ p002 n_taches: 5 ; doc « 16 bits » ↔ dim: 32 ; dossier de run de v006 non adressable ; censure au plafond (I5) et artefact de quantification indiscernables ; fenêtre de code de 370 relue partiellement (8000/11229 caractères).

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable : 081 (un banc peut être incapable par construction), 115 (c'est l'échelle du bloc qui compte), 149 (un banc validé peut rendre des écarts muets), 191 (tester la métrique dérivée), 196 (relire par graine), 199 (clore sur un négatif propre), 201 (écrire un témoin n'est pas l'exécuter), 213 (zéro partout est une définition), 231, 232, 239, 247, 249, 251, 252, 253, 254.

La 257 : un échelon 0 se publie AVANT de conclure. La 259 : une métrique au plafond ne peut pas montrer une amélioration. La 263 : un compteur qui s'incrémente n'est pas une preuve de saturation. La 266 : une métrique qui décroît n'est pas une preuve d'éviction tant qu'on n'a pas lu la formule qui la calcule. La 267 : une question qui interdit dans un invariant ce qu'elle demande est INEXÉCUTABLE. La 270 : une conclusion juste mais non écrite en forme d'inférence reste non opposable. La 272 : lire le protocole au runner avant de désigner. La 274 : une égalité de valeur sur une métrique discrète n'est pas une identité de mécanisme.

La 275 a ajouté : un delta identique sur trois mécanismes distincts n'est attribuable à aucun ; tant que le dénominateur d'une métrique n'est pas attesté, elle ne peut porter aucun verdict ; exécuter n'est pas conclure. La 278 : un novelty-check réellement conduit n'est pas un novelty-check cité. La 279 : un banc INVALID ne fournit aucun chiffre citable ; deux dénominateurs peuvent coexister sous un même nom.

La 285 : un fil dont le témoin d'appariement échoue se clôt sur la sortie dure « non testable », jamais sur une conclusion tirée des valeurs d'échec.

La 286 a ajouté trois leçons sur la clôture d'un fil d'instrumentation : (1) une clôture se prouve sur l'artefact, en lisant ses clés — pas en argumentant ; (2) un fil d'instrumentation clos ne se réincarne pas en fil d'instrumentation ; (3) le novelty-check porte sur la question testée, pas sur le fil.

La 287 a ajouté trois leçons sur le zéro : (1) un zéro non expliqué n'est pas un négatif propre ; (2) la pièce qui départage est le CODE, pas l'ARTEFACT ; (3) quand le prochain pas est une lecture, une nouvelle soumission est une fuite en avant.

La 288 a ajouté trois leçons sur le bilan : (1) un segment se juge sur ses artefacts, pas sur son récit ; (2) un bilan se chiffre contre le registre ; (3) déclarer une recherche insuffisante est conforme, la présenter comme preuve ne le serait pas.

La 292/294 a ajouté : une dégradation sur une métrique non diagnostique suffit à refuser une candidate ; un échec d'exécution récurrent qui disparaît sous une autre écriture n'établit pas sa cause.

La 295 a ajouté trois leçons sur la désignation : (1) un segment se déclare DÉRIVE quand la question qu'il rejoue est déjà tranchée et qu'aucun observable ne permet de la faire avancer ; (2) le novelty-check doit porter sur la QUESTION exacte, pas seulement sur le fil ; (3) une désignation sans décision rendue reste non livrable.

La 296 a ajouté trois leçons sur l'antériorité : (1) une antériorité se lit, pas se cite ; (2) un argument de « capacité bornée » doit être révisé quand la littérature donne une capacité exponentielle ; (3) une décision « non concluante » rendue vaut mieux qu'une décision absente.

La 299 a ajouté : une méthode standard n'a pas à être re-testée — c'est son application à nos artefacts qui est en question ; un obstacle nommé vaut mieux qu'un banc supplémentaire.

La 301 ajoute trois leçons sur l'appariement : (1) un appariement de budget « en items » n'est pas un appariement en octets ; (2) « réseau + rejeu bat une baseline » n'est pas acquis en général ; (3) un verdict de DÉRIVE n'est utile que s'il change la proposition.

La 302 ajoute trois leçons sur la contrainte effective : (1) un facteur qui agit sur un compteur n'est pas un facteur qui agit sur les métriques : c'est la fonction de lecture qui décide de ce que la mesure peut voir ; (2) une invariance déductible du code avant exécution n'est pas une mesure ; (3) un témoin qui ne lit pas le facteur est un témoin de câblage, pas une propriété scientifique.

La 303 ajoute trois leçons sur la désignation après une dérive : (1) une instrumentation aboutie n'est pas un acquis scientifique — trois artefacts propres ne pèsent rien contre l'absence de courbe, et le verdict de segment est DÉRIVE ; (2) le correctif d'un banc se désigne en nommant le terme manquant : ici la fonction de lecture (clé exacte vs plus proche voisin) et les deux termes d'appariement omis (coût de stockage annexe, budget de réglage) ; (3) déclarer étroite la nouveauté de son propre contraste est un acte de méthode, pas un aveu : ce qui porte la mission est alors le prototype (p003), et un critère de clôture écrit d'avance (courbe plate ⇒ fil fermé) empêche l'affinage sans fin.

## Notes de vérification

Repères : 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341) ; 225 (342 VALID) ; 228 (recalcul par graine de 330) ; 231 (HOLD) ; 233 (OK) ; 234 (p002 NON GELÉ) ; 236 (REJECTED) ; 237 (deux bancs INVALID) ; 239 (v002 executee) ; 247 (aucun chemin d'exécution des baselines, OK) ; 249 (348 VALID, HOLD) ; 251 (350, REJECTED) ; 252 (OK) ; 253 (R281–R288) ; 254 (OK) ; 257 (échelons 0 et 2, échelon 1 NON FRANCHI) ; 259 (v004 ≡ v002) ; 260/262 (OK) ; 263 (356 INVALID) ; 265 (357 VALID) ; 266 (HOLD) ; 267 (REJECTED) ; 268 (LIVRABLE_OK) ; 269 (REJECTED) ; 270 (HOLD) ; 271/272 (LIVRABLE_OK) ; 274 (HOLD, v005) ; 275 (HOLD, v006) ; 278 (HOLD, v007 rts +0.1667) ; 279 (REJECTED, dénominateur par étape de rts = 0/4/8) ; 284 (HOLD) ; 285 (HOLD, témoin I5 ÉCHOUÉ) ; 286 (HOLD, artefact 363 : 8 clés) ; 287 (LIVRABLE_OK, v009/v011/v012 evaluee, v010 executee_echec) ; 288 (LIVRABLE_OK) ; 292 (LIVRABLE_OK, v013 NON AMÉLIORANTE) ; 294 (v014/v015 executee_echec, v016 evaluee régression triple) ; 295 (LIVRABLE_HOLD, DÉRIVE, prop. 296) ; 296 (LIVRABLE_OK, P1 NON_CONCLUANTE ×24) ; 299 (LIVRABLE_HOLD, P1 SOUTENUE, 65 appels, 4 recherches web, 0,8058 USD) ; 301 (LIVRABLE_OK, DRIFT_NONE, MODEL_OK ×24, P1 SOUTENUE — 24 décisions, cinq NON_CONCLUANTE —, 88 appels, 16 recherches web, 1,0688 USD, segment DÉRIVE, prop. 302) ; 302 (LIVRABLE_OK, DRIFT_MINOR, canonical_model dégradé, P1 SOUTENUE — 24 décisions —, 155 appels, 3 recherches web, 1,7322 USD ; 370 VALID mais bras table NON sous contrainte effective ; témoin I7 non exécutable, seed=None 36/36 ; prototype INCHANGÉ, v007 référence) ; 303 (LIVRABLE_OK, tous gates PASS, DRIFT_NONE, MODEL_OK ×15, aucun incident, aucune inférence non résolue, aucun agent invité ni retiré, P1 SOUTENUE — 10 décisions, cheminement unanime, dernière rendue par la Critique —, 63 appels modèles, 4 recherches web, 0,7291 USD ; aucune expérience relue, 103 VALID non relues, couverture_preuves N_A ; verdict de constructivité du segment 302 = DÉRIVE ; trois [CLAIM_SUPPORTE] (arXiv:2605.05189 ; Equal-Byte MDPI 8(7) 212 ; patrimoine CLS f1797165539-1bfa94) + un [URL_OK] ; contradiction 68 vs 100 sur n_items = fait ouvert bloquant ; prototype INCHANGÉ, v007 référence).
