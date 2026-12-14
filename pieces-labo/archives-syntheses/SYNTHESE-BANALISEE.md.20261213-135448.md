# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de proposition ou de rédaction**. Désignation/proposition pures : 252, 254, 260, 262, 266, 267, 268, 269, 270, 271, 272, 274, **278**, **284**, **285**, **286**, **288**, **295**, **296**. Ont exécuté (entre autres) : 201, 209, 211, 221, 223, 225, 253, 257, 265 (candidate **357**, VALID), **275** (candidate **v006**), **279** (bancs **358/359**, INVALID), **287** (candidates **v009–v012**), **292** (candidate **v013**), **294** (candidates **v014–v016**).

Repères : 221 (340) ; 223 (341) ; 225 (342) ; 228 ; 231 ; 232 ; 239 ; 247 ; 249 ; 251 ; 252 ; 253 ; 257 ; 259 ; 260/262 ; 263 ; 265 ; 266 ; 267 (**REJECTED**) ; 268 (**LIVRABLE_OK**) ; 269 (**REJECTED**) ; 270 (**HOLD**) ; 271 (**LIVRABLE_OK**) ; 272 (**LIVRABLE_OK**) ; 274 (**HOLD**) ; **275** (**HOLD**, v006 `evaluee`) ; **278** (**HOLD**, v007 `evaluee` puis RÉFÉRENCE) ; **279** (**REJECTED**, 359 INVALID) ; **284** (**HOLD**) ; **285** (**HOLD**, P1 sans décision) ; **286** (**HOLD**, P1 SOUTENUE ×12) ; **287** (**LIVRABLE_OK**, P1 NON_CONCLUANTE) ; **288** (**LIVRABLE_OK**, P1 SOUTENUE) ; **292** (**LIVRABLE_OK**, P1 SOUTENUE, v013 évaluée) ; **294** (v014/v015 `executee_echec`, v016 `evaluee`) ; **295** (**LIVRABLE_HOLD**, P1 sans décision, désignation de la 296) ; **296** (**LIVRABLE_OK**, P1 NON_CONCLUANTE ×24, proposition, aucune exécution).

## Ce qu'on a établi (acquis antérieurs, condensés)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La mémoire externe protège la sortie, pas les poids** ; le contenu de la table compte ; le banc historique ne peut pas tester le rejeu dans les poids. **Le rejeu contingent à norme égale bat le non contingent** (228) ; **les projecteurs sur les poids n'ont pas d'avantage spécifique**.
- **(081→129)** Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; **c'est l'échelle du bloc qui organise la perte** (115) ; toute indirection de nommage casse la validation. **(139→188)** Un banc VALID peut avoir des chiffres qui ne veulent rien dire ; un format de décision est un verrou.
- **(190→211)** La métrique d'interaction de 324 est morte ; en relisant **par graine** les primaires vivent ; 330 tourne mais **aucun bénéfice net revendicable** ; facteur masque de 331 = **gel total** ; `I_kr` = **+0,0104** (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; effet simple du SI **+0,0020** (12/16) ⇒ **pas établi**, fil SI **clos comme NON TRANCHABLE sur P=17**.
- **(213→221)** `retention_pos3` = **0 sur 32/32** dans 335 ; « tampon équilibré > déséquilibré » **ni reproduit ni inversé de façon certifiée** ; **un `EXPERIMENT_VALID` n'est pas une garantie de résultat** ; **le nombre de graines se fixe a priori** (32).
- **(228)** **Un résultat de moyenne peut contredire le résultat par graine** : I_old = **+1,1596** (16/16), I_new = **−0,1960** (16/16) ⇒ **« aucune interaction KV × rejeu » RÉFUTÉ** ; un contraste mesuré après la fin de phase est **CUMULATIF** (R277).
- **(231→247)** **Une étape close n'est pas une hypothèse tranchée** ; **un outil qui échoue n'est pas une preuve d'absence** ; **les statuts « invalide » prononcés au fil des tours sont périmés** ; **aucun chemin d'exécution des baselines n'est exposé aux agents** ⇒ fil **CLOS par défaut d'attestation** ; **un chemin de répertoire n'est pas un point d'entrée**.
- **(249→254)** Banc **348** INFORMATIF ; **« la mémoire érode les tâches antérieures » RÉFUTÉ** ; banc **350** distinguable au sens du test exact mais **REJECTED** ⇒ **aucun chiffre opposable** ; **défaut de mesure de l'agrégat p001 VÉRIFIÉ sur 120/120 lignes** ⇒ **p001 CLOS comme objet de mesure**.

## Ce qu'on a établi de 257 à 279 (prototype memoire-test sous p002, désignations, candidates)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- **(257)** **L'échelon 0 est PUBLIÉ avec sa trace complète** (**355**) ; **l'échelon 2 est VALID** (**354**) ; **l'échelon 1 n'a PAS été franchi**.
- **(259)** **v004 est au registre `evaluee` et IDENTIQUE à v002** (deltas **tous +0.0000**) : **le contraste λ n'a jamais été rendu observable** — un contraste **non lu** n'est **pas** nul.
- **(260/262)** **Le fil éviction sous p002 est BORNÉ** ⇒ **changer le protocole**, pas raffiner la statistique.
- **(263)** **Le cardinal de clés distinctes est INDÉTERMINÉ** (`len(etat)` = 3 = **cardinal de SCHÉMA**) ; **un compteur qui s'incrémente n'établit pas qu'une capacité est franchie**.
- **(265)** **L'instrumentation du cardinal de table est VALID** : **357** publie **4 → 8 → 12**, plafonné à 12 ; **témoin `table_vierge` = [0, 0, 0]** ; **round-trip 12/12** sans aliasing.
- **(266)** **La décroissance de `retention` dans 357 n'est PAS un effet d'éviction** : `_evaluer` calcule la rétention sur un ensemble **CROISSANT** (4→8→12→16→20) sur une table plafonnée à **12** ⇒ chute **attendue par construction**.
- **(267/269)** **Deux rejets, et un rejet n'est pas un négatif** : la question de 267 enfreint une interdiction qu'elle porte ; `eval/runner.py` inaccessible.
- **(268/270/272)** **Une mission de décision peut être un succès complet sans une seule mesure** ; **`cout` est le nom le plus dangereux du prototype** ⇒ retiré des garde-fous ; **une conclusion juste mais non écrite en forme d'inférence reste non opposable** ; **lire le protocole au runner avant de désigner**.
- **(274)** **P1 = NON_CONCLUANTE** ; **v005 `evaluee`** (acq −0.3000, rts +0.3333) ; « deux politiques distinctes ⇒ même déplacement ⇒ levier borné » **FAUX** — c'est une **coïncidence de quantification** (R283/R281) ; candidate C1 écartée par **anti-re-mesurage (I5)**.
- **(275)** **v006 `evaluee`** (réserve dédiée tâche 1 + pool, somme = 12 ; rts +0.3333) ; **ce delta n'est attribuable à AUCUN mécanisme** : `rts_denominateur` NON ATTESTÉ ; **exécuter n'est pas conclure**.
- **(278)** **v007 `evaluee`** — **rts +0.1667**, tous les autres deltas **0.0** ⇒ **pareto satisfait** ; **un novelty-check réellement conduit n'est pas un novelty-check cité** (P1 finale NON_CONCLUANTE) ; **un « donc » implicite bloque le livrable**.
- **(279)** **359 INVALID** : boucle d'entraînement défaillante (`append((etape, etape))`, R299) ; **le « hasard par comptage exhaustif » mesure une DIVERSITÉ, pas une probabilité** (R300) ; **un banc INVALID ne fournit aucun chiffre citable**.

## Ce qu'on a établi en 281 à 288 (Hopfield, pente, audits, banc de bases, table⊕couche, bilan)

- **(281)** **v008 `evaluee`** (Hopfield moderne, éq. (28)) : retention **−0.1382**, rts **−0.4286** ⇒ **domination de v008 sur v007 RÉFUTÉE**.
- **(282)** **La pente intra-version de la RÉFÉRENCE v007** (retention −0.5000, rts −0.5000) est un **phénomène GÉNÉRIQUE** (*stability gap*) ⇒ **non imputable au prototype** ; **la mesure à dénominateur constant n'est pas disponible sous p002**.
- **(284)** **HOLD** sur le seul `inference_validation` ; **`cout` de 357 ≠ `cout` du registre p002** : deux grandeurs homonymes, deux dénominateurs (R295).
- **(285)** **Le banc de contraste base FIXE vs base CROISSANTE n'a rien mesuré** : le **témoin d'appariement au runner a échoué** ⇒ fil **CLOS comme NON TESTABLE avec ce banc**.
- **(286)** **La clôture du fil « instrumentation auto-portée » est établie sur pièce interne** : l'artefact **363** ne contient **que 8 clés** — `capacite_effective`, `n_evictions` et `temoin_identite` **absentes** ; `retention_detail_par_tache` **ne remplace pas la matrice `R[i,j]`**. **Fil clos, pas rouvert.**
- **(286)** **Le novelty-check porte sur la QUESTION, pas sur le fil** : **DualNet**, **Semi-parametric Memory Consolidation** et **PAMT** sont **lus et cités [CLAIM_SUPPORTE]** ⇒ la famille « **table de motifs rapide ⊕ composant paramétrique lent en ligne** » est **PUBLIÉE** ; la 287 **ne peut tester que le PLAFOND, le PLANCHER et le COÛT**.
- **(287)** **La question a été posée pour de vrai, et elle n'a pas reçu de réponse** : **v009**, **v011**, **v012** `evaluee`, **v010** `executee_echec` ; **aucun delta au-delà du seuil 0.02**. **Cinq mécanismes** restent candidats ; `historique/v012/code.py` **n'a pas été lu**. **Un zéro non expliqué n'est pas un négatif propre.**
- **(287)** **Lire l'artefact d'une fonction ne met pas cette fonction en cause** : `etat/v012/` est **produit par la fonction suspecte** (circularité). **Une candidate silencieuse n'est pas comptée invalide.**
- **(288)** **Le segment est jugé CONSTRUCTIF SANS ACQUIS MESURABLE** ; l'**anti-re-mesurage n'est pas enfreint** ; le décompte des candidates hors référence et hors échec est **SIX** ; « aucune version ne dépasse le seuil 0.02 » est corrigé en « **aucune version candidate pareto-améliorante** ».

## Ce qu'on a établi en 292 et 294 (candidates v013 puis v014–v016 sur p002)

- **(292)** **v013 `evaluee` n'améliore rien et dégrade une métrique** : acquisition +0.0000, retention +0.0000, generalisation +0.0000, cout −0.0000, **retention_tache_suivie −0.4286** (0.5 vs 0.875) ⇒ **NON AMÉLIORANTE**.
- **(292)** **Un gain sur la tâche rejouée n'est pas un gain** : `retention_tache_suivie` est **NON DIAGNOSTIQUE** parce que la tâche 1 est rejouée aux étapes 2 et 3.
- **(292)** **Le fil « table⊕couche / candidates v008–v013 » est CLOS par verdict NÉGATIF PROPRE** ; clôture **de mesure à résolution grossière** : `−0.4286 = −3/7` ne se décompose sur aucune population déclarée.
- **(294)** **Deux échecs d'exécution consécutifs (v014, v015) sur la même ligne `shape_base.py:289`** ; leur disparition en v016 **n'établit pas la cause** (R308). **v016 est une RÉGRESSION TRIPLE** (acq −0.6, ret −0.3618, gen −0.8) ⇒ **aucune candidate pareto-améliorante au-delà de v007**. **Avant d'accepter un delta de version, vérifier que la version comparée est celle qu'on croit** (R307).

## Ce qu'on a établi en 295 (désignation : bilan, verdict de constructivité, proposition 296)

- **(295)** **Le segment écoulé est jugé DÉRIVE** : (i) la question de la décrue est tranchée depuis 282 et a pourtant été reproposée ; (ii) **aucun observable d'éviction n'existe dans les artefacts** ; (iii) **le quota d'exécution était à 0**.
- **(295)** **Le novelty-check porte sur la QUESTION testée et il est sourcé** : le contraste « uniforme vs priorisé à budget apparié » est **DÉJÀ ÉTABLI** (arXiv:2407.09702 [CLAIM_SUPPORTE]) ; le gain du non-uniforme est **CONDITIONNÉ au faible volume de rejeu** (arXiv:2605.10236v4 [CLAIM_SUPPORTE]). Reste **ouvert** : **la variance et l'IC par bras** dans le régime « très faible volume × substrat associatif borné × signal de progrès ».
- **(295)** **La proposition 296 est écrite et exclut explicitement** le re-mesurage de v007/p002 et le raffinement de la politique d'éviction.
- **(295)** **Le livrable est bloqué, et pour une raison de forme** : **AUCUNE DÉCISION P1 rendue** ⇒ **LIVRABLE_HOLD** sur `factual_validation`, `decision_scientifique` et `inference_validation`. **DRIFT_NONE**, **MODEL_OK ×24** ; **125 appels, 32 recherches web, 1,6422 USD**. **Aucune expérience VALID relue** ⇒ aucun chiffre ajouté.

## Ce qu'on a établi en 296 (proposition du labo en mode ouvert)

- **(296)** **La décision est enfin rendue, et c'est elle qui compte** : **P1 = NON_CONCLUANTE**, décidée **24 fois** (Documentaliste, Concepteur, Critique en rotation), avec le statut **LIVRABLE_OK** — là où la 295 s'était arrêtée en HOLD faute de décision. **Une décision « non concluante » est recevable ; une absence de décision ne l'est pas.**
- **(296)** **La session n'a produit aucun chiffre et ne prétend pas le contraire** : aucune expérience soumise, **quota non consommé**, **aucune expérience VALID relue** (66 valides listées comme non relues ni écartées) ⇒ **le registre est inchangé**.
- **(296)** **Ce qu'elle a produit est un dossier d'antériorité, et il a une conséquence dure** : huit ressources vérifiées (4 **[CLAIM_SUPPORTE]**, 4 **[URL_OK] seulement — NON LUES**). La conséquence : **« la capacité d'une mémoire associative binaire est intrinsèquement bornée à O(d) » est RÉFUTÉ comme argument d'antériorité** — le Hopfield moderne (Ramsauer et al., ICLR 2021) a une capacité **exponentielle en la dimension** ⇒ on ne peut plus invoquer « la table sature » sans nuance.
- **(296)** **Une hypothèse implicite du programme est mise en concurrence** : « il faut un réseau entraîné par SGD pour séparer des motifs » est **NON ÉTABLIE** — un **Echo State Network** (réservoir récurrent fixe, seule la lecture linéaire est apprise en forme close) en est un **témoin à bas coût**, disponible et licencié, **jamais exécuté chez nous**.
- **(296)** **Le réflexe « intégrer plutôt que réécrire » a maintenant des adresses** : le composant « MLP en ligne + rejeu » existe en implémentation publiée sous licence MIT (Avalanche, baselines EWC/SI/GEM/LwF) ⇒ **non réimplémenté, non exécuté** ; et la question « quelle mesure de rétention est valide » a une **antériorité méthodologique** : le cadre de métriques d'apprentissage continu (matrice R entraînement×test, transferts, oubli ; Díaz-Rodríguez et al. 2018) ⇒ **mesure à dénominateur FIXE documentée, NON implémentée sous p002**.
- **(296)** **Les statuts « invalide » prononcés en séance ne valent rien contre le registre** : les expériences **283, 295, 352 et 366** ont été déclarées invalides par des agents alors que le registre les porte **EXPERIMENT_VALID** ⇒ **NON RETENU** (R231). **Le registre fait foi, pas le tour de parole.**
- **(296)** **La session est propre en forme** : **LIVRABLE_OK**, **DRIFT_NONE**, tous gates PASS, aucun incident, aucun agent invité ni retiré ; **140 appels modèles, 10 recherches web, 1,5540 USD**.
- **(296)** **Sa limite est déclarée** : modèle canonique construit en **MODE DÉGRADÉ** (`CANONICAL_MODEL_INVALID` au démarrage, 9 acteurs bruités retirés) ⇒ garde moins puissant, sans conséquence sur les faits consignés.

## Ce qui reste ouvert

- **La variance et l'IC par bras du régime « très faible volume de rejeu × substrat associatif borné × signal de progrès »** : c'est l'objet désigné par la 296 ; **non mesuré** sur notre substrat.
- **Le témoin Echo State Network** : **jamais exécuté** chez nous ; « un réservoir fixe suffit-il à séparer les motifs sous p002 » est **NON TESTÉE**.
- **La matrice `R_i,j` par tâche et par étape, à dénominateur fixe** : non publiée ; **363 ne la publie pas** ; le cadre de métriques correspondant est **documenté mais non implémenté**. **La déclaration de p003 est bloquée au niveau du runner**.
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

La 296 ajoute trois leçons sur **l'antériorité** : (1) **une antériorité se lit, pas se cite** : une ressource vérifiée mais non lue ne réfute rien — seules les quatre [CLAIM_SUPPORTE] portent ; (2) **un argument de « capacité bornée » doit être révisé quand la littérature donne une capacité exponentielle** ; (3) **une décision « non concluante » rendue vaut mieux qu'une décision absente** : le blocage de la 295 était de forme, pas de fond.

## Notes de vérification

Repères : 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341) ; 225 (342 VALID) ; 228 (recalcul par graine de 330) ; 231 (HOLD) ; 233 (OK) ; 234 (p002 NON GELÉ) ; 236 (REJECTED) ; 237 (deux bancs INVALID) ; 239 (v002 `executee`) ; 247 (aucun chemin d'exécution des baselines, OK) ; 249 (348 VALID, HOLD) ; 251 (350, REJECTED) ; 252 (OK) ; 253 (R281–R288) ; 254 (OK) ; 257 (échelons 0 et 2, échelon 1 NON FRANCHI, HOLD) ; 259 (v004 ≡ v002, HOLD) ; 260/262 (OK) ; 263 (356 INVALID, P1 NON_TESTEE) ; 265 (357 EXPERIMENT_VALID, cardinal 4→8→12) ; 266 (P1 SOUTENUE 12 décisions, HOLD) ; 267 (P1 NON_TESTEE, REJECTED, 0,6366 USD) ; 268 (P1 SOUTENUE, LIVRABLE_OK, 0,5767 USD) ; 269 (P1 NON_TESTEE, REJECTED, 0,6012 USD) ; 270 (P1 SOUTENUE, HOLD, 0,7739 USD) ; 271 (P1 NON_CONCLUANTE ×24, LIVRABLE_OK, 0,5865 USD) ; 272 (P1 SOUTENUE ×12, LIVRABLE_OK, DRIFT_NONE, 0,5732 USD) ; 274 (P1 NON_CONCLUANTE ×14, HOLD, 1,1874 USD, v005 `evaluee`) ; 275 (quota 2/6, v006 soumise, P1 SANS DÉCISION, HOLD, 1,2779 USD) ; 278 (quota 0, P1 NON_CONCLUANTE après DIX SOUTENUE, HOLD, DRIFT_NONE, 0,5731 USD, v007 `evaluee` : rts +0.1667) ; 279 (quota 5/6, 358 et 359 EXPERIMENT_INVALID, P1 SANS DÉCISION, LIVRABLE_REJECTED, DRIFT_NONE, 209 appels, 2,1153 USD, dénominateur par étape de `rts` ÉTABLI = 0/4/8) ; 284 (P1 SOUTENUE, HOLD sur le SEUL `inference_validation`, DRIFT_NONE, 0,8229 USD) ; 285 (P1 SANS DÉCISION, HOLD, `couverture_preuves` N_A, DRIFT_NONE, 162 appels, 1,4967 USD, témoin I5 ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE) ; 286 (P1 SOUTENUE ×12, HOLD sur `infi-8-livrable-1`, DRIFT_NONE, MODEL_OK ×12, quota 0, 72 appels, 11 recherches, 0,8412 USD, artefact 363 : 8 clés, fil instrumentation CLOS) ; 287 (P1 NON_CONCLUANTE, LIVRABLE_OK, DRIFT_NONE, 70 appels, 3 recherches, 0,6302 USD, v009/v011/v012 `evaluee`, v010 `executee_echec`, cinq mécanismes NON DÉPARTAGÉS) ; 288 (P1 SOUTENUE à la dernière décision, LIVRABLE_OK, DRIFT_NONE, MODEL_OK ×21, aucune inférence non résolue, 79 appels, 20 recherches web, 0,9660 USD, verdict CONSTRUCTIF sans acquis mesurable, six candidates hors référence et hors échec) ; 292 (P1 SOUTENUE à la dernière décision, LIVRABLE_OK, tous gates PASS, DRIFT_NONE, 97 appels, 3 recherches web, 1,0074 USD, v013 `evaluee` NON AMÉLIORANTE : acq +0.0000, ret +0.0000, rts −0.4286, gen +0.0000, cout −0.0000 ; fil « table⊕couche / v008–v013 » CLOS par négatif propre) ; 294 (v014 et v015 `executee_echec` — `shape_base.py:289`, `vstack` 32 vs 64 ; v016 `evaluee` : acq −0.6, ret −0.3618, gen −0.8 ; R305–R308) ; 295 (P1 SANS DÉCISION, LIVRABLE_HOLD : `factual_validation`, `decision_scientifique` et `inference_validation` bloquants ; DRIFT_NONE ; MODEL_OK ×24 ; 125 appels, 32 recherches web, 1,6422 USD ; verdict de constructivité DÉRIVE ; proposition 296 écrite ; aucune expérience VALID relue) ; **296 (P1 NON_CONCLUANTE ×24 — dernière décision rendue par la Critique —, LIVRABLE_OK, tous gates PASS, DRIFT_NONE, aucun incident, aucun agent invité ni retiré, 140 appels modèles, 10 recherches web, 1,5540 USD ; aucune expérience soumise ni relue, 66 valides non relues ni écartées ; huit ressources vérifiées dont quatre [CLAIM_SUPPORTE] et quatre [URL_OK] non lues ; statuts périmés signalés pour 283, 295, 352 et 366 NON RETENUS ; modèle canonique en MODE DÉGRADÉ)**.
