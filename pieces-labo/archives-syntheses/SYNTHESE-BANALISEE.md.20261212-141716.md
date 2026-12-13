# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de proposition ou de rédaction**. Désignation/proposition pures : 252, 254, 260, 262, 266, 267, 268, 269, 270, 271, 272, 274, **278**, **284**, **285**, **286**. Ont exécuté (entre autres) : 201, 209, 211, 221, 223, 225, 253, 257, 265 (candidate **357**, VALID), **275** (candidate **v006**), **279** (bancs **358/359**, INVALID).

Repères : 221 (340) ; 223 (341) ; 225 (342) ; 228 ; 231 ; 232 ; 239 ; 247 ; 249 ; 251 ; 252 ; 253 ; 257 ; 259 ; 260/262 ; 263 ; 265 ; 266 ; 267 (**REJECTED**) ; 268 (**LIVRABLE_OK**) ; 269 (**REJECTED**) ; 270 (**HOLD**) ; 271 (**LIVRABLE_OK**) ; 272 (**LIVRABLE_OK**, proposition **273**) ; 274 (**HOLD**) ; **275** (**HOLD**, v006 `evaluee`) ; **278** (**HOLD**, v007 `evaluee` puis RÉFÉRENCE) ; **279** (**REJECTED**, 359 INVALID) ; **284** (**HOLD**) ; **285** (**HOLD**, P1 sans décision) ; **286** (**HOLD**, P1 SOUTENUE ×12).

## Ce qu'on a établi (acquis antérieurs, condensés)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La mémoire externe protège la sortie, pas les poids** ; le contenu de la table compte ; le banc historique ne peut pas tester le rejeu dans les poids. **Le rejeu contingent à norme égale bat le non contingent** (228) ; **les projecteurs sur les poids n'ont pas d'avantage spécifique**.
- **(081→129)** Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; **c'est l'échelle du bloc qui organise la perte** (115) ; toute indirection de nommage casse la validation. **(139→188)** Un banc VALID peut avoir des chiffres qui ne veulent rien dire ; un format de décision est un verrou.
- **(190→211)** La métrique d'interaction de 324 est morte ; en relisant **par graine** les primaires vivent ; 330 tourne mais **aucun bénéfice net revendicable** ; facteur masque de 331 = **gel total** ; `I_kr` = **+0,0104** (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; effet simple du SI **+0,0020** (12/16) ⇒ **pas établi**, fil SI **clos comme NON TRANCHABLE sur P=17**.
- **(213→221)** `retention_pos3` = **0 sur 32/32** dans 335 ; « tampon équilibré > déséquilibré » **ni reproduit ni inversé de façon certifiée** ; **un `EXPERIMENT_VALID` n'est pas une garantie de résultat** ; **le nombre de graines se fixe a priori** (32).
- **(228)** **Un résultat de moyenne peut contredire le résultat par graine** : I_old = **+1,1596** (16/16), I_new = **−0,1960** (16/16) ⇒ **« aucune interaction KV × rejeu » RÉFUTÉ** ; un contraste mesuré après la fin de phase est **CUMULATIF** (R277).
- **(231→247)** **Une étape close n'est pas une hypothèse tranchée** ; **un outil qui échoue n'est pas une preuve d'absence** ; **les statuts « invalide » prononcés au fil des tours sont périmés** ; **aucun chemin d'exécution des baselines n'est exposé aux agents** ⇒ fil **CLOS par défaut d'attestation** ; **un chemin de répertoire n'est pas un point d'entrée**.
- **(249→254)** Banc **348** INFORMATIF ; **« la mémoire érode les tâches antérieures » RÉFUTÉ** ; banc **350** distinguable au sens du test exact mais **REJECTED** ⇒ **aucun chiffre opposable** ; **défaut de mesure de l'agrégat p001 VÉRIFIÉ sur 120/120 lignes** ⇒ **p001 CLOS comme objet de mesure**.

## Ce qu'on a établi de 257 à 266 (prototype memoire-test sous p002)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- **(257)** **L'échelon 0 est PUBLIÉ avec sa trace complète** (**355**) ; **l'échelon 2 est VALID** (**354**) ; **l'échelon 1 n'a PAS été franchi**.
- **(259)** **v004 est au registre `evaluee` et IDENTIQUE à v002** (deltas **tous +0.0000**) : **le contraste λ n'a jamais été rendu observable** — un contraste **non lu** n'est **pas** nul.
- **(260/262)** **Le fil éviction sous p002 est BORNÉ** ⇒ **changer le protocole**, pas rafiner la statistique.
- **(263)** **Le cardinal de clés distinctes est INDÉTERMINÉ** (`len(etat)` = 3 = **cardinal de SCHÉMA**) ; **un compteur qui s'incrémente n'établit pas qu'une capacité est franchie**.
- **(265)** **L'instrumentation du cardinal de table est VALID** : **357** publie **4 → 8 → 12**, plafonné à 12 ; **témoin `table_vierge` = [0, 0, 0]** ; **round-trip 12/12** sans aliasing.
- **(266)** **La décroissance de `retention` dans 357 n'est PAS un effet d'éviction** : `_evaluer` calcule la rétention sur un ensemble **CROISSANT** (4→8→12→16→20) sur une table plafonnée à **12** ⇒ chute **attendue par construction**.

## Ce qu'on a établi en 267 à 279 (désignations, candidates, bancs INVALID)

- **(267/269)** **Deux rejets, et un rejet n'est pas un négatif** : la question de 267 enfreint une interdiction qu'elle porte ; `eval/runner.py` inaccessible.
- **(268/270/272)** **Une mission de décision peut être un succès complet sans une seule mesure** ; **`cout` est le nom le plus dangereux du prototype** ⇒ retiré des garde-fous ; **une conclusion juste mais non écrite en forme d'inférence reste non opposable** ; **lire le protocole au runner avant de désigner**.
- **(274)** **P1 = NON_CONCLUANTE** ; **v005 `evaluee`** (acq −0.3000, rts +0.3333) ; « deux politiques distinctes ⇒ même déplacement ⇒ levier borné » **FAUX** — c'est une **coïncidence de quantification** (R283/R281) ; candidate C1 écartée par **anti-re-mesurage (I5)**.
- **(275)** **v006 `evaluee`** (réserve dédiée tâche 1 + pool, somme = 12 ; rts +0.3333) ; **ce delta n'est attribuable à AUCUN mécanisme** : `rts_denominateur` NON ATTESTÉ ; **exécuter n'est pas conclure**.
- **(278)** **v007 `evaluee`** — **rts +0.1667**, tous les autres deltas **0.0** ⇒ **pareto satisfait** ; **un novelty-check réellement conduit n'est pas un novelty-check cité** (P1 finale NON_CONCLUANTE) ; **un « donc » implicite bloque le livrable**.
- **(279)** **359 INVALID** : boucle d'entraînement défaillante (`append((etape, etape))`, R299) ; **le « hasard par comptage exhaustif » mesure une DIVERSITÉ, pas une probabilité** (R300) ; **un banc INVALID ne fournit aucun chiffre citable**.

## Ce qu'on a établi en 281, 282, 284 et 285 (Hopfield, pente, audits, banc de bases)

- **(281)** **v008 `evaluee`** (Hopfield moderne, éq. (28)) : retention **−0.1382**, rts **−0.4286** ⇒ **domination de v008 sur v007 RÉFUTÉE** ; le contrôle de non-dégénérescence **n'est pas lu** ⇒ seconde branche d'I6 **non lue, pas échouée**.
- **(282)** **La pente intra-version de la RÉFÉRENCE v007** (retention −0.5000, rts −0.5000) est un **phénomène GÉNÉRIQUE** (*stability gap*, documenté y compris avec rejeu) ⇒ **non imputable au prototype** ; **la mesure à dénominateur constant n'est pas disponible sous p002**.
- **(284)** **HOLD** sur le seul `inference_validation` ; **`cout` de 357 ≠ `cout` du registre p002** : deux grandeurs homonymes, deux dénominateurs (R295). Retraits actés : « `cout` figé à 12 = saturation » ; « 357 mal localisé par accident ».
- **(285)** **Le banc de contraste base FIXE vs base CROISSANTE n'a rien mesuré** : le **témoin d'appariement au runner a échoué** ⇒ issue (c) de son propre critère **déclenchée** : fil **CLOS comme NON TESTABLE avec ce banc** ; **aucun marqueur de résultat posé** ; **P1 sans décision**, **HOLD**, **DRIFT_NONE**.

## Ce qu'on a établi en 286 (désignation : clôture du fil instrumentation, proposition 287 sourcée)

- **(286)** **La décision est rendue et elle est unique** : **P1 = SOUTENUE** à la dernière décision (12 décisions, toutes SOUTENUE) ; **LIVRABLE_HOLD** sur le **seul** `inference_validation` (`infi-8-livrable-1`, OPERATIONAL) ; **DRIFT_NONE** ; **MODEL_OK ×12** ; **quota 0** ; **aucune expérience VALID relue** (la mission dispense de preuve expérimentale) ; **aucun incident** ; **72 appels, 11 recherches web, 0,8412 USD** ; **AUCUN statut périmé signalé** (contraste avec 275, 278, 279, 284, 285).
- **(286)** **La clôture du fil « instrumentation auto-portée » est établie sur pièce interne, pas sur argument** : l'artefact **363** a été relu en **dict brut** et ne contient **que 8 clés** — `capacite_effective`, `n_evictions` et `temoin_identite` en sont **absentes** ; `retention_detail_par_tache` (30 entrées `{graine, etape, base, valeur}`) est **vide à l'étape 1 des deux bases** (0/0 déclaré, pas NaN) et **ne remplace pas la matrice `R[i,j]`**. Le **témoin d'appariement I5 a échoué** ⇒ la sortie dure « non testable » s'applique : **fil clos, pas rouvert**.
- **(286)** **Ce qui ne devient PAS un fil** : les trois verrous de 275 (`rts_denominateur` non attesté, acquisition auto-référentielle de 357, dossier de run de v006 non adressable) sont **consignés comme clos par défaut d'instrument**, pas convertis en un nouveau fil d'instrumentation — **l'anti-entonnoir s'applique à une troisième mission consécutive sans verdict**.
- **(286)** **Le novelty-check porte sur la QUESTION, pas seulement sur le fil** : **DualNet** (NeurIPS 2021, arXiv:2110.00175), **Semi-parametric Memory Consolidation** (arXiv:2504.14727) et **PAMT** (tête mémoire paramétrique) sont **lus et cités [CLAIM_SUPPORTE]** ⇒ la famille « **table de motifs rapide ⊕ composant paramétrique lent en ligne** » est **PUBLIÉE** ; **le SIGNE de l'effet est donc établi** et la 287 **ne peut tester que le PLAFOND, le PLANCHER et le COÛT à notre protocole** — c'est le confinement déclaré de la proposition.
- **(286)** **La limite consignée** : l'inférence implicite sur le signe de l'effet est **restée non résolue en forme** (`inference_validation` HOLD) alors que l'arbitre la juge **appuyée par PAMT** ; **une conclusion juste mais non écrite en prémisses bloque encore le livrable** — la leçon de 270 et 274 se répète.

## Ce qui reste ouvert

- **La matrice `R_i,j` par tâche et par étape, à dénominateur fixe** : non publiée ; **363 ne la publie pas** (cellule vide à l'étape 1). **La déclaration de p003 est bloquée au niveau du runner**.
- **Le dénominateur de `retention_tache_suivie` dans le RUNNER** : **toujours non attesté** pour la valeur finale ; seul le dénominateur **par étape** est établi (0/4/8 dans 357).
- **La capacité effective et l'éviction** : `capacite_effective` et `n_evictions` **absentes de 363** ⇒ ni l'une ni l'autre n'est attestée par un artefact lisible.
- **La contribution de la politique d'éviction** : indécidable sur 357 ; **le compromis stabilité/plasticité** : hors de portée de p002.
- **Le plafond, le plancher et le coût d'une couche paramétrique en ligne ajoutée à la table de p002** : c'est **exactement ce que la 287 est chargée de mesurer** ; à ce jour **NON TESTÉ** — aucune version du prototype n'intègre un composant paramétrique apprenant en ligne.
- **Réserves conservées** : doc « 3 tâches » ↔ p002 `n_taches: 5` ; doc « 16 bits » ↔ `dim: 32` ; **dossier de run de v006 non adressable** ; **censure au plafond (I5) et artefact de quantification indiscernables** tant que dénominateur et moment ne sont pas publiés.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable : 081 (un banc peut être incapable par construction), 115 (c'est l'échelle du bloc qui compte), 149 (un banc validé peut rendre des écarts muets), 191 (tester la métrique dérivée), 196 (relire **par graine**), 199 (clore sur un négatif propre), 201 (**écrire un témoin n'est pas l'exécuter**), 213 (zéro partout est une **définition**), 231, 232, 239, 247, 249, 251, 252, 253, 254.

La 257 : **un échelon 0 se publie AVANT de conclure**. La 259 : **une métrique au plafond ne peut pas montrer une amélioration**. La 263 : **un compteur qui s'incrémente n'est pas une preuve de saturation**. La 266 : **une métrique qui décroît n'est pas une preuve d'éviction tant qu'on n'a pas lu la formule qui la calcule**. La 267 : **une question qui interdit dans un invariant ce qu'elle demande est INEXÉCUTABLE**. La 270 : **une conclusion juste mais non écrite en forme d'inférence reste non opposable**. La 272 : **lire le protocole au runner avant de désigner**. La 274 : **une égalité de valeur sur une métrique discrète n'est pas une identité de mécanisme**.

La 275 a ajouté : **un delta identique sur trois mécanismes distincts n'est attribuable à aucun** ; **tant que le dénominateur d'une métrique n'est pas attesté, elle ne peut porter aucun verdict** ; **exécuter n'est pas conclure**. La 278 : **un novelty-check réellement conduit n'est pas un novelty-check cité** ; **une amélioration pareto sur une échelle de 12 pas vaut un cran**. La 279 : **un banc INVALID ne fournit aucun chiffre citable** ; **lire la boucle d'entraînement avant de dire qu'un banc n'a pas appris** ; **deux dénominateurs peuvent coexister sous un même nom**.

La 285 : **un fil dont le témoin d'appariement échoue se clôt sur la sortie dure « non testable »**, jamais sur une conclusion tirée des valeurs d'échec.

La 286 ajoute trois leçons sur **la clôture d'un fil d'instrumentation** : (1) **une clôture se prouve sur l'artefact, en lisant ses clés — pas en argumentant** : l'absence de `capacite_effective`, `n_evictions` et `temoin_identite` dans les 8 clés de 363 suffit et se cite ; (2) **un fil d'instrumentation clos ne se réincarne pas en fil d'instrumentation** — les verrous de 275 sont consignés, pas reproposés ; (3) **le novelty-check porte sur la question testée, pas sur le fil** : quand la littérature a établi le SIGNE d'un effet, la mission suivante ne peut porter que sur le plafond, le plancher et le coût — et doit le déclarer.

## Notes de vérification

Repères : 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341) ; 225 (342 VALID) ; 228 (recalcul par graine de 330) ; 231 (HOLD) ; 233 (OK) ; 234 (p002 NON GELÉ) ; 236 (REJECTED) ; 237 (deux bancs INVALID) ; 239 (v002 `executee`) ; 247 (aucun chemin d'exécution des baselines, OK) ; 249 (348 VALID, HOLD) ; 251 (350, REJECTED) ; 252 (OK) ; 253 (R281–R288) ; 254 (OK) ; 257 (échelons 0 et 2, échelon 1 NON FRANCHI, HOLD) ; 259 (v004 ≡ v002, HOLD) ; 260/262 (OK) ; 263 (356 INVALID, P1 NON_TESTEE) ; 265 (357 EXPERIMENT_VALID, cardinal 4→8→12) ; 266 (P1 SOUTENUE 12 décisions, HOLD) ; 267 (P1 NON_TESTEE 24 décisions, REJECTED, 0,6366 USD) ; 268 (P1 SOUTENUE 10 décisions, LIVRABLE_OK, 0,5767 USD) ; 269 (P1 NON_TESTEE 24 décisions, REJECTED, 0,6012 USD) ; 270 (P1 SOUTENUE 8 décisions, HOLD, 0,7739 USD) ; 271 (AUCUNE candidate, P1 NON_CONCLUANTE ×24, LIVRABLE_OK, 0,5865 USD) ; 272 (P1 SOUTENUE ×12, LIVRABLE_OK, DRIFT_NONE, 0,5732 USD) ; 274 (P1 NON_CONCLUANTE ×14, HOLD, 1,1874 USD, v005 `evaluee` : acq −0.3000, rts +0.3333) ; 275 (quota 2/6, v006 soumise, P1 SANS DÉCISION, HOLD, 36 × MODEL_OK, 1,2779 USD, QUATRE statuts périmés) ; 278 (quota 0, P1 NON_CONCLUANTE après DIX SOUTENUE, HOLD, DRIFT_NONE, MODEL_OK ×12, 0,5731 USD, 11 [CLAIM_SUPPORTE] + 1 [URL_OK], AUCUN statut périmé effectif, v007 `evaluee` : rts +0.1667) ; **279 (quota 5/6, 358 et 359 EXPERIMENT_INVALID, P1 SANS DÉCISION, LIVRABLE_REJECTED sur `factual_validation` + `decision_scientifique` + `claims_experimentales`, DRIFT_NONE, un incident, 209 appels, 2,1153 USD, dénominateur par étape de `rts` ÉTABLI = 0/4/8)** ; **284 (P1 SOUTENUE, HOLD sur le SEUL `inference_validation`, DRIFT_NONE, 67 appels, 16 recherches, 0,8229 USD)** ; **285 (P1 SANS DÉCISION, HOLD sur `factual_validation` + `decision_scientifique`, `claims_experimentales` PASS, `couverture_preuves` N_A, DRIFT_NONE 36 × MODEL_OK, quota non consommé, 162 appels, 4 recherches, 1,4967 USD, AUCUN marqueur, témoin I5 ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE)** ; **286 (P1 SOUTENUE ×12, HOLD sur le SEUL `inference_validation` `infi-8-livrable-1` OPERATIONAL, DRIFT_NONE, MODEL_OK ×12, quota 0, AUCUNE expérience VALID relue, `couverture_preuves` N_A, aucun incident, 72 appels, 11 recherches, 0,8412 USD, AUCUN statut périmé signalé, artefact 363 : 8 clés, `capacite_effective`/`n_evictions`/`temoin_identite` ABSENTES, `retention_detail_par_tache` 30 entrées vide à l'étape 1, fil instrumentation CLOS, novelty-check DualNet/Semi-parametric/PAMT [CLAIM_SUPPORTE])**.
