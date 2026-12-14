# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de proposition ou de rédaction**. Désignation/proposition pures : 252, 254, 260, 262, 266–272, 274, **278**, **284**, **285**, **286**, **288**, **295**, **296**, **299**, **301**. Ont exécuté (entre autres) : 201, 209, 211, 221, 223, 225, 253, 257, 265 (candidate **357**, VALID), **275** (candidate **v006**), **279** (bancs **358/359**, INVALID), **287** (candidates **v009–v012**), **292** (candidate **v013**), **294** (candidates **v014–v016**), **298** (candidate **v017**).

Repères : 265 (357 VALID, cardinal 4→8→12) ; 267 (**REJECTED**) ; 268 (**LIVRABLE_OK**) ; 269 (**REJECTED**) ; 270 (**HOLD**) ; 271 (**LIVRABLE_OK**) ; 272 (**LIVRABLE_OK**) ; 274 (**HOLD**, v005) ; **275** (**HOLD**, v006) ; **278** (**HOLD**, v007 puis RÉFÉRENCE) ; **279** (**REJECTED**, 359 INVALID) ; **284** (**HOLD**) ; **285** (**HOLD**) ; **286** (**HOLD**) ; **287** (**LIVRABLE_OK**, P1 NON_CONCLUANTE) ; **288** (**LIVRABLE_OK**) ; **292** (**LIVRABLE_OK**, v013) ; **294** (v014/v015 `executee_echec`, v016 `evaluee`) ; **295** (**LIVRABLE_HOLD**, P1 sans décision) ; **296** (**LIVRABLE_OK**, P1 NON_CONCLUANTE ×24) ; **299** (**LIVRABLE_HOLD**, P1 SOUTENUE, proposition 300) ; **301** (**LIVRABLE_OK**, P1 SOUTENUE, proposition 302, verdict de segment DÉRIVE).

## Ce qu'on a établi (acquis antérieurs, condensés)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La mémoire externe protège la sortie, pas les poids** ; **le rejeu contingent à norme égale bat le non contingent** (228) ; **les projecteurs sur les poids n'ont pas d'avantage spécifique**.
- **(081→129)** Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; **c'est l'échelle du bloc qui organise la perte** (115) ; toute indirection de nommage casse la validation. **(139→188)** Un banc VALID peut avoir des chiffres qui ne veulent rien dire ; un format de décision est un verrou.
- **(190→211)** La métrique d'interaction de 324 est morte ; en relisant **par graine** les primaires vivent ; 330 tourne mais **aucun bénéfice net revendicable** ; facteur masque de 331 = **gel total** ; `I_kr` = **+0,0104** (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; effet simple du SI **+0,0020** (12/16) ⇒ **pas établi**, fil SI **clos comme NON TRANCHABLE sur P=17**.
- **(213→221)** `retention_pos3` = **0 sur 32/32** dans 335 ; « tampon équilibré > déséquilibré » **ni reproduit ni inversé de façon certifiée** ; **un `EXPERIMENT_VALID` n'est pas une garantie de résultat** ; **le nombre de graines se fixe a priori** (32).
- **(228)** **Un résultat de moyenne peut contredire le résultat par graine** : I_old = **+1,1596** (16/16), I_new = **−0,1960** (16/16) ⇒ **« aucune interaction KV × rejeu » RÉFUTÉ**.
- **(231→247)** **Une étape close n'est pas une hypothèse tranchée** ; **un outil qui échoue n'est pas une preuve d'absence** ; **les statuts « invalide » prononcés en séance sont périmés** ; **aucun chemin d'exécution des baselines n'est exposé aux agents** ⇒ fil **CLOS par défaut d'attestation**.
- **(249→254)** Banc **348** INFORMATIF ; **« la mémoire érode les tâches antérieures » RÉFUTÉ** ; banc **350** **REJECTED** ⇒ **aucun chiffre opposable** ; **défaut de mesure de l'agrégat p001 VÉRIFIÉ sur 120/120 lignes** ⇒ **p001 CLOS comme objet de mesure**.

## Ce qu'on a établi de 257 à 279 (prototype memoire-test sous p002)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- **(257)** **L'échelon 0 est PUBLIÉ avec sa trace complète** (**355**) ; **l'échelon 2 est VALID** (**354**) ; **l'échelon 1 n'a PAS été franchi**. **(259)** **v004 est IDENTIQUE à v002** (deltas tous +0.0000) : un contraste **non lu** n'est **pas** nul. **(260/262)** **Le fil éviction sous p002 est BORNÉ** ⇒ changer le protocole, pas raffiner la statistique. **(263)** Le cardinal de clés est INDÉTERMINÉ (`len(etat)` = cardinal de SCHÉMA).
- **(265)** **L'instrumentation du cardinal de table est VALID** : **357** publie **4 → 8 → 12**, plafonné à 12 ; témoin `table_vierge` = [0,0,0] ; round-trip 12/12. **(266)** **La décroissance de `retention` dans 357 n'est PAS un effet d'éviction** : ensemble CROISSANT sur table plafonnée ⇒ chute **attendue par construction**. **(267/269)** **Un rejet n'est pas un négatif**. **(268/270/272)** **Une mission de décision peut être un succès sans une seule mesure** ; **`cout` est le nom le plus dangereux du prototype**. **(274)** « deux politiques distinctes ⇒ levier borné » **FAUX** (coïncidence de quantification).
- **(275)** **v006 `evaluee`** (rts +0.3333) : **ce delta n'est attribuable à AUCUN mécanisme** (`rts_denominateur` NON ATTESTÉ) ; **exécuter n'est pas conclure**. **(278)** **v007 `evaluee`** — **rts +0.1667**, autres deltas 0.0 ⇒ **pareto satisfait** ; **un novelty-check réellement conduit n'est pas un novelty-check cité**. **(279)** **359 INVALID** (boucle d'entraînement, R299) ; **le « hasard par comptage » mesure une DIVERSITÉ, pas une probabilité** (R300).

## Ce qu'on a établi en 281 à 288 (Hopfield, pente, audits, banc de bases, table⊕couche, bilan)

- **(281)** **v008 `evaluee`** (Hopfield moderne) : retention **−0.1382**, rts **−0.4286** ⇒ **domination de v008 sur v007 RÉFUTÉE**. **(282)** La pente intra-version de v007 (retention −0.5000) est un **phénomène GÉNÉRIQUE** (*stability gap*) ⇒ **non imputable au prototype** ; mesure à dénominateur constant **non disponible** sous p002. **(284)** **HOLD** sur le seul `inference_validation` ; **`cout` de 357 ≠ `cout` du registre p002** (R295).
- **(285)** **Le banc base FIXE vs base CROISSANTE n'a rien mesuré** : **témoin d'appariement au runner ÉCHOUÉ** ⇒ fil **CLOS comme NON TESTABLE avec ce banc**. **(286)** **La clôture du fil « instrumentation auto-portée » est établie sur pièce interne** : artefact **363** = **8 clés** seulement ; `capacite_effective`, `n_evictions`, `temoin_identite` **absentes** ; `retention_detail_par_tache` **ne remplace pas la matrice R**. **Fil clos, pas rouvert.**
- **(286)** **Le novelty-check porte sur la QUESTION, pas sur le fil** : la famille « **table de motifs rapide ⊕ composant paramétrique lent en ligne** » est **PUBLIÉE** (DualNet, Semi-parametric Memory Consolidation, PAMT — [CLAIM_SUPPORTE]) ⇒ la 287 **ne peut tester que le PLAFOND, le PLANCHER et le COÛT**. **(287)** **La question a été posée et n'a pas reçu de réponse** : v009/v011/v012 `evaluee`, **aucun delta au-delà de 0.02**, **cinq mécanismes** candidats, **code de v012 non lu** ⇒ **un zéro non expliqué n'est pas un négatif propre**. **(288)** **Segment CONSTRUCTIF SANS ACQUIS MESURABLE** ; décompte des candidates hors référence et hors échec = **SIX**.

## Ce qu'on a établi en 292 à 299 (v013–v017, désignations, antériorité)

- **(292)** **v013 `evaluee` n'améliore rien et dégrade une métrique** : acq +0.0000, ret +0.0000, gen +0.0000, cout −0.0000, **rts −0.4286** ⇒ **NON AMÉLIORANTE** ; **un gain sur la tâche rejouée n'est pas un gain** (`retention_tache_suivie` NON DIAGNOSTIQUE) ; fil « table⊕couche / v008–v013 » **CLOS par négatif propre**.
- **(294)** **Deux échecs consécutifs (v014, v015) sur la même ligne `shape_base.py:289`** ; leur disparition en v016 **n'établit pas la cause** (R308). **v016 est une RÉGRESSION TRIPLE** (acq −0.6, ret −0.3618, gen −0.8) ⇒ **aucune candidate pareto-améliorante au-delà de v007**.
- **(295)** **Segment jugé DÉRIVE** : question de la décrue déjà tranchée (282) reproposée, **aucun observable d'éviction**, quota 0. **Novelty-check sourcé** : « uniforme vs priorisé à budget apparié » **DÉJÀ ÉTABLI** (arXiv:2407.09702) ; gain du non-uniforme **CONDITIONNÉ au faible volume de rejeu** (arXiv:2605.10236v4). **Aucune décision P1 rendue** ⇒ **LIVRABLE_HOLD** (blocage de FORME).
- **(296)** **P1 = NON_CONCLUANTE rendue 24 fois, LIVRABLE_OK** : **une décision « non concluante » rendue vaut mieux qu'une décision absente**. **« La capacité d'une mémoire associative binaire est bornée à O(d) » RÉFUTÉ** (Hopfield moderne : capacité exponentielle). **ESN et Avalanche disponibles, NON EXÉCUTÉS**. **Les statuts « invalide » prononcés en séance ne valent rien contre le registre** (R231).
- **(298)** **v017 `evaluee` sans AUCUN chiffre opposable** : trois compteurs d'appariement NON publiés, cause du zéro INCONNUE ; **attribution via v016 RÉFUTÉE** (conclusion croisée entre bras interdite) ; fil « table associative bornée » **NON CLOS**.
- **(299)** **Segment CONSTRUCTIF** ; **l'obstacle est nommé** : `lire_prototype` publie « étapes : 5 » alors que p002 déclare `5 tâches × 3 pas` ⇒ **la granularité de R n'est pas établie, toute population de témoin écrite d'avance est un POSTULAT** ; **la méthode « matrice R rétrospective » est DÉJÀ ÉTABLIE et STANDARD** (GEM, pyCLAD, srvCodes, GradMem) ⇒ c'est son **application** qui est en question ; **LIVRABLE_HOLD** sur le seul `inference_validation`.

## Ce qu'on a établi en 301 (bilan, verdict de segment, proposition 302)

- **(301)** **Le segment écoulé est jugé DÉRIVE, et le verdict est appuyé** : il repose sur le registre et sur la synthèse (l'arbitre le note explicitement « correctement appuyé au registre et à la synthèse »). La conséquence est appliquée : **la 302 est une correction de cap, pas une prolongation**.
- **(301)** **Le novelty-check a porté sur la QUESTION testée, pas seulement sur le fil** : deux sources **[CLAIM_SUPPORTE]** (fiche patrimoine du rejeu, arXiv:1706.08840 ; protocole de non-infériorité à **budget en OCTETS**, MDPI 2026) et sept **[URL_OK]** vérifiées mais **NON LUES** — ces dernières sont des **pistes**, pas des preuves.
- **(301)** **La question « un réseau + rejeu bat-il une baseline ? » n'est PAS acquise en général** : un tampon mémoire ne garantit à lui seul ni moins d'oubli ni meilleure généralisation ⇒ la 302 ne peut tester qu'un aspect **NON établi** (budget en octets, motifs corrélés, composition).
- **(301)** **L'appariement « en items » de p002/p003 est insuffisant** : le protocole publié apparie le budget **en octets** et impose une non-infériorité ⇒ c'est cette forme qui est désormais exigée.
- **(301)** **La session est propre en forme** : **LIVRABLE_OK**, tous gates PASS, **DRIFT_NONE**, **MODEL_OK ×24**, aucun incident, **aucune inférence non résolue** ; **P1 = SOUTENUE** (24 décisions, dernière rendue par la Critique) ; **88 appels modèles, 16 recherches web, 1,0688 USD**.
- **(301)** **Elle ne prétend à aucun chiffre** : aucune expérience soumise ni relue (**103 VALID non relues ni écartées**), `couverture_preuves` **N_A** ⇒ **le registre est inchangé**.

## Ce qui reste ouvert

- **La concurrence « mémoire associative tabulaire bornée vs composant réseau apprenant composé », à budget d'octets apparié** : c'est l'objet désigné par la 302 ; **non mesuré** sur notre substrat.
- **La variance et l'IC par bras du régime « très faible volume de rejeu × substrat associatif borné × signal de progrès »** : **non mesuré**.
- **Le témoin Echo State Network** : **jamais exécuté** chez nous ; « un réservoir fixe suffit-il à séparer les motifs sous p002 » est **NON TESTÉE**.
- **La matrice `R_i,j` par tâche et par étape, à dénominateur fixe** : non publiée ; **363 ne la publie pas** ; granularité de R **NON ÉTABLIE** ⇒ **la déclaration de p003 est bloquée au niveau du runner**.
- **Le dénominateur de `retention_tache_suivie` dans le RUNNER** : **toujours non attesté** pour la valeur finale ; seul le dénominateur **par étape** est établi (0/4/8 dans 357).
- **La capacité effective et l'éviction** : `capacite_effective` et `n_evictions` **absentes de 363**.
- **Le plafond, le plancher et le coût d'une couche paramétrique en ligne ajoutée à la table de p002** : **toujours NON TESTÉ au sens d'un résultat** ; `historique/v012/code.py` **toujours non lu**.
- **La table de motifs trouve-t-elle des motifs sous p002** : **non su** — la règle de priorité n'a jamais été observée en fonctionnement.
- **Réserves conservées** : doc « 3 tâches » ↔ p002 `n_taches: 5` ; doc « 16 bits » ↔ `dim: 32` ; **dossier de run de v006 non adressable** ; **censure au plafond (I5) et artefact de quantification indiscernables**.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable : 081 (un banc peut être incapable par construction), 115 (c'est l'échelle du bloc qui compte), 149 (un banc validé peut rendre des écarts muets), 191 (tester la métrique dérivée), 196 (relire **par graine**), 199 (clore sur un négatif propre), 201 (**écrire un témoin n'est pas l'exécuter**), 213 (zéro partout est une **définition**), 231, 232, 239, 247, 249, 251, 252, 253, 254.

La 257 : **un échelon 0 se publie AVANT de conclure**. La 259 : **une métrique au plafond ne peut pas montrer une amélioration**. La 263 : **un compteur qui s'incrémente n'est pas une preuve de saturation**. La 266 : **une métrique qui décroît n'est pas une preuve d'éviction tant qu'on n'a pas lu la formule qui la calcule**. La 267 : **une question qui interdit dans un invariant ce qu'elle demande est INEXÉCUTABLE**. La 270 : **une conclusion juste mais non écrite en forme d'inférence reste non opposable**. La 272 : **lire le protocole au runner avant de désigner**. La 274 : **une égalité de valeur sur une métrique discrète n'est pas une identité de mécanisme**.

La 275 a ajouté : **un delta identique sur trois mécanismes distincts n'est attribuable à aucun** ; **tant que le dénominateur d'une métrique n'est pas attesté, elle ne peut porter aucun verdict** ; **exécuter n'est pas conclure**. La 278 : **un novelty-check réellement conduit n'est pas un novelty-check cité**. La 279 : **un banc INVALID ne fournit aucun chiffre citable** ; **deux dénominateurs peuvent coexister sous un même nom**.

La 285 : **un fil dont le témoin d'appariement échoue se clôt sur la sortie dure « non testable »**, jamais sur une conclusion tirée des valeurs d'échec.

La 286 a ajouté trois leçons sur **la clôture d'un fil d'instrumentation** : (1) **une clôture se prouve sur l'artefact, en lisant ses clés — pas en argumentant** ; (2) **un fil d'instrumentation clos ne se réincarne pas en fil d'instrumentation** ; (3) **le novelty-check porte sur la question testée, pas sur le fil**.

La 287 a ajouté trois leçons sur **le zéro** : (1) **un zéro non expliqué n'est pas un négatif propre** ; (2) **la pièce qui départage est le CODE, pas l'ARTEFACT** ; (3) **quand le prochain pas est une lecture, une nouvelle soumission est une fuite en avant**.

La 288 a ajouté trois leçons sur **le bilan** : (1) **un segment se juge sur ses artefacts, pas sur son récit** ; (2) **un bilan se chiffre contre le registre** ; (3) **déclarer une recherche insuffisante est conforme, la présenter comme preuve ne le serait pas**.

La 292/294 a ajouté : **une dégradation sur une métrique non diagnostique suffit à refuser une candidate** ; **un échec d'exécution récurrent qui disparaît sous une autre écriture n'établit pas sa cause**.

La 295 a ajouté trois leçons sur **la désignation** : (1) **un segment se déclare DÉRIVE quand la question qu'il rejoue est déjà tranchée et qu'aucun observable ne permet de la faire avancer** ; (2) **le novelty-check doit porter sur la QUESTION exacte, pas seulement sur le fil** ; (3) **une désignation sans décision rendue reste non livrable**.

La 296 a ajouté trois leçons sur **l'antériorité** : (1) **une antériorité se lit, pas se cite** : une ressource vérifiée mais non lue ne réfute rien ; (2) **un argument de « capacité bornée » doit être révisé quand la littérature donne une capacité exponentielle** ; (3) **une décision « non concluante » rendue vaut mieux qu'une décision absente**.

La 299 a ajouté : **une méthode standard n'a pas à être re-testée — c'est son application à nos artefacts qui est en question** ; **un obstacle nommé (la forme de R non publiée) vaut mieux qu'un banc supplémentaire**.

La 301 ajoute trois leçons sur **l'appariement** : (1) **un appariement de budget « en items » n'est pas un appariement en octets** — deux familles de structures ne sont pas sous la même contrainte ; (2) **« réseau + rejeu bat une baseline » n'est pas acquis en général** : la littérature rapporte qu'un tampon ne garantit ni moins d'oubli ni meilleure généralisation ; (3) **un verdict de DÉRIVE n'est utile que s'il change la proposition** — il corrige le cap, il ne prolonge pas le segment.

## Notes de vérification

Repères : 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341) ; 225 (342 VALID) ; 228 (recalcul par graine de 330) ; 231 (HOLD) ; 233 (OK) ; 234 (p002 NON GELÉ) ; 236 (REJECTED) ; 237 (deux bancs INVALID) ; 239 (v002 `executee`) ; 247 (aucun chemin d'exécution des baselines, OK) ; 249 (348 VALID, HOLD) ; 251 (350, REJECTED) ; 252 (OK) ; 253 (R281–R288) ; 254 (OK) ; 257 (échelons 0 et 2, échelon 1 NON FRANCHI, HOLD) ; 259 (v004 ≡ v002, HOLD) ; 260/262 (OK) ; 263 (356 INVALID, P1 NON_TESTEE) ; 265 (357 VALID, cardinal 4→8→12) ; 266 (HOLD) ; 267 (REJECTED, 0,6366 USD) ; 268 (LIVRABLE_OK, 0,5767 USD) ; 269 (REJECTED, 0,6012 USD) ; 270 (HOLD, 0,7739 USD) ; 271 (LIVRABLE_OK, 0,5865 USD) ; 272 (LIVRABLE_OK, DRIFT_NONE, 0,5732 USD) ; 274 (HOLD, 1,1874 USD, v005) ; 275 (HOLD, 1,2779 USD, v006) ; 278 (HOLD, 0,5731 USD, v007 rts +0.1667) ; 279 (REJECTED, 209 appels, 2,1153 USD, dénominateur par étape de `rts` = 0/4/8) ; 284 (HOLD sur le seul `inference_validation`, 0,8229 USD) ; 285 (HOLD, témoin I5 ÉCHOUÉ) ; 286 (HOLD, artefact 363 : 8 clés, fil instrumentation CLOS) ; 287 (LIVRABLE_OK, v009/v011/v012 `evaluee`, v010 `executee_echec`) ; 288 (LIVRABLE_OK, verdict CONSTRUCTIF sans acquis mesurable) ; 292 (LIVRABLE_OK, v013 NON AMÉLIORANTE, fil table⊕couche CLOS) ; 294 (v014/v015 `executee_echec`, v016 `evaluee` régression triple) ; 295 (LIVRABLE_HOLD, verdict DÉRIVE, proposition 296) ; 296 (LIVRABLE_OK, P1 NON_CONCLUANTE ×24, aucune expérience relue) ; 299 (LIVRABLE_HOLD sur `inference_validation`, P1 SOUTENUE, 65 appels, 4 recherches web, 0,8058 USD) ; **301 (LIVRABLE_OK, tous gates PASS, DRIFT_NONE, MODEL_OK ×24, aucun incident, aucun agent invité ni retiré, P1 SOUTENUE — 24 décisions, dernière rendue par la Critique, cinq NON_CONCLUANTE intermédiaires —, 88 appels modèles, 16 recherches web, 1,0688 USD ; aucune expérience soumise ni relue, 103 VALID non relues ni écartées, `couverture_preuves` N_A ; verdict de constructivité du segment DÉRIVE ; proposition 302 écrite et autonome ; deux sources [CLAIM_SUPPORTE] et sept [URL_OK] vérifiées)**.
