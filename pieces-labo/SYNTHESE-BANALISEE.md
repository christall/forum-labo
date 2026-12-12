# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de proposition ou de rédaction**. Désignation/proposition pures : 252, 254, 260, 262, 266, 267, 268, 269, 270, 271, 272, 274, **278**. Ont exécuté (entre autres) : 201, 209, 211, 221, 223, 225, 253, 257, 265 (candidate **357**, VALID), **275** (candidate **v006**, régime A), **279** (banc de contraste **358/359**, régime C, 3 soumissions).

Repères : 221 (340) ; 223 (341) ; 225 (342) ; 228 ; 231 ; 232 ; 239 ; 247 ; 249 ; 251 ; 252 ; 253 ; 257 ; 259 ; 260/262 ; 263 ; 265 ; 266 ; 267 (**REJECTED**) ; 268 (**LIVRABLE_OK**) ; 269 (**REJECTED**) ; 270 (**HOLD**, P1 SOUTENUE) ; 271 (P1 **NON_CONCLUANTE** ×24, **LIVRABLE_OK**) ; 272 (P1 **SOUTENUE** ×12, **LIVRABLE_OK**, proposition **273**) ; 274 (**LIVRABLE_HOLD**) ; **275** (candidate **v006** `evaluee`, P1 **SANS DÉCISION**, **HOLD**) ; **278** (P1 **NON_CONCLUANTE** à la dernière décision après **DIX SOUTENUE**, **HOLD**) ; **279** (banc **359** INVALID, P1 **SANS DÉCISION**, **REJECTED**).

## Ce qu'on a établi (acquis antérieurs, condensés)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La mémoire externe protège la sortie, pas les poids** ; le contenu de la table compte ; le banc historique ne peut pas tester le rejeu dans les poids. **Le rejeu contingent à norme égale bat le non contingent** (228) ; **les projecteurs sur les poids n'ont pas d'avantage spécifique**.
- **(081→129)** Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; **c'est l'échelle du bloc qui organise la perte** (115) ; toute indirection de nommage casse la validation. **(139→188)** Un banc VALID peut avoir des chiffres qui ne veulent rien dire ; un format de décision est un verrou ; le banc 2×2 a tourné et **n'a rien mesuré**.
- **(190→211)** La métrique d'interaction de 324 est morte ; en relisant **par graine** les primaires vivent ; 330 tourne mais **aucun bénéfice net revendicable** ; facteur masque de 331 = **gel total** ; `I_kr` = **+0,0104** (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; effet simple du SI **+0,0020** (12/16) ⇒ **pas établi**, fil SI **clos comme NON TRANCHABLE sur P=17**.
- **(213→221)** `retention_pos3` = **0 sur 32/32** dans 335 ; « tampon équilibré > déséquilibré » **ni reproduit ni inversé de façon certifiée** ; **un `EXPERIMENT_VALID` n'est pas une garantie de résultat** ; **le nombre de graines se fixe a priori** (32).
- **(228)** **Un résultat de moyenne peut contredire le résultat par graine** : I_old = **+1,1596** (16/16), I_new = **−0,1960** (16/16) ⇒ **« aucune interaction KV × rejeu » RÉFUTÉ** ; un contraste mesuré après la fin de phase est **CUMULATIF** (R277).
- **(231→247)** **Une étape close n'est pas une hypothèse tranchée** ; **un outil qui échoue n'est pas une preuve d'absence** ; **les statuts « invalide » prononcés au fil des tours sont périmés** ; **un contrat non exécuté vaut zéro résultat** ; **aucun chemin d'exécution des baselines n'est exposé aux agents** ⇒ fil **CLOS par défaut d'attestation** ; **un chemin de répertoire n'est pas un point d'entrée**. **(239)** **`retention` = 1.0 ne veut pas dire « rien n'a été oublié »**.
- **(249→254)** Banc **348** INFORMATIF ; **« la mémoire érode les tâches antérieures » RÉFUTÉ** ; banc **350** distinguable au sens du test exact mais **REJECTED** ⇒ **aucun chiffre opposable** ; **défaut de mesure de l'agrégat p001 VÉRIFIÉ sur 120/120 lignes** ⇒ **p001 CLOS comme objet de mesure** ; **paires au plafond censurées par construction** (R287/R288) ; **filtrer par témoin** (R284) ; **un flux RNG unique ne permet pas de « réinitialiser le bruit »** (R282).

## Ce qu'on a établi de 257 à 266 (prototype memoire-test sous p002)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- **(257)** **L'échelon 0 est PUBLIÉ avec sa trace complète** (**355**) ; **l'échelon 2 est VALID** (**354**) ; **l'échelon 1 n'a PAS été franchi**.
- **(259)** **v004 est au registre `evaluee` et IDENTIQUE à v002** (deltas **tous +0.0000**) : **le contraste λ n'a jamais été rendu observable** — un contraste **non lu** n'est **pas** nul. **Mais l'éviction EST un levier opérant sous p002** (v003 : acquisition −0.4000, retention +0.1842). **Un plafond rend une amélioration invisible**.
- **(260/262)** **Le fil éviction sous p002 est BORNÉ** ⇒ **changer le protocole**, pas rafiner la statistique.
- **(263)** **Le cardinal de clés distinctes est INDÉTERMINÉ** (`len(etat)` = 3 = **cardinal de SCHÉMA**) ; **un compteur qui s'incrémente n'établit pas qu'une capacité est franchie** ; **la matrice `R_i,j` n'est pas publiée**.
- **(265)** **L'instrumentation du cardinal de table est VALID** : **357** publie un cardinal de TABLE : **4 → 8 → 12**, plafonné à 12 ; **témoin `table_vierge` = [0, 0, 0]** ; **round-trip 12/12** sans aliasing. **`cout` y est lu comme un CARDINAL** (`_n_cles`), pas comme un coût.
- **(266)** **La décroissance de `retention` dans 357 n'est PAS un effet d'éviction** : `_evaluer` calcule la rétention sur un ensemble **CROISSANT** (4→8→12→16→20) sur une table plafonnée à **12** ⇒ la chute est **attendue par construction**. **Découper `retention` en `R[i,j]` sous p002 inchangé n'est PAS recevable** (re-mesurage habillé, I5).

## Ce qu'on a établi en 267, 268 et 269 (trois désignations, deux rejets)

- **(267)** **La question de la mission enfreint une interdiction qu'elle porte elle-même** ⇒ **MISSION_CONFLICT REJECTED**, **P1 = NON_TESTEE**. **Le protocole p003 n'est pas déclarable par les agents** ; **les états `etat/v002`/`etat/v003` sont post-rejeu**.
- **(268)** **La désignation accomplie et jugée SOUTENUE** : proposition **269** complète et autonome ; **LIVRABLE_OK**, **DRIFT_NONE**, **0,5767 USD**.
- **(269)** **Deuxième rejet, et un rejet n'est pas un négatif** : **P1 = NON_TESTEE** (24 décisions) ; **LIVRABLE_REJECTED** sur `mission_conflict` et `active_question`. **L'étape 0 n'a pas été franchie** : `eval/runner.py` inaccessible.

## Ce qu'on a établi en 270, 271 et 272 (désignation, proposition, candidate v005)

- **(270)** **P1 = SOUTENUE** (8 décisions) ; proposition **271** complète ; **HOLD** sur le **seul** `inference_validation`. **`cout` est le nom le plus dangereux du prototype** (sens contradictoire) ⇒ **RETIRÉ des garde-fous**. **Une conclusion juste mais non écrite en forme d'inférence reste non opposable.**
- **(271)** **La proposition n'a pas produit son livrable** : **aucune candidate soumise**, **aucune expérience VALID relue**, **aucun marqueur**. **NON_CONCLUANTE** ×24 ; **LIVRABLE_OK**. **v003 = DÉPLACEMENT** (acq −0,4000 ; rts +0,3333) ; **v004 exclue** (cinq deltas nuls) ; **lire des deltas nuls comme un succès est REFUSÉ**. **Un plafond de la référence (acquisition 1.0) rend un gain indémontrable** ⇒ seule la **non-dégradation [0.98 ; 1.0]** est évaluable.
- **(272)** **P1 = SOUTENUE** ×12 ; proposition **273** ; **LIVRABLE_OK**. **p002 = 20 motifs demandés pour 12 emplacements** ⇒ régime **working set > cache**, où l'écart inter-politiques est **documenté comme petit**. **Deux inférences VÉRIFIÉES** : (a) les régimes documentés **encadrent** p002 sans le couvrir ; (b) un échec **n'est pas imputable à la politique seule** ⇒ **clôture SCINDÉE**. **La référence v002 perd elle-même toute la tâche répétée** (rts intra-version −1.0000).

## Ce qu'on a établi en 274 (désignation en HOLD : candidate C1 écartée, aucune soumission)

- **(274)** **P1 = NON_CONCLUANTE** ×14 ; **HOLD** sur le **seul** `inference_validation` ; **DRIFT_NONE** ; **1,1874 USD**. **Quota 0** — et ce n'est pas un négatif scientifique.
- **(274)** **v005 est `evaluee`** (deltas vs v002 : **acquisition −0.3000**, **retention_tache_suivie +0.3333**). Statut : **lecture d'artefact**.
- **(274)** **Un bel argument est réfuté** : « deux politiques distinctes ⇒ même déplacement ⇒ levier politique borné » est **FAUX** — l'égalité sur `rts` est une **coïncidence de quantification** (R283/R281), pas une identité de mécanisme.
- **(274)** **La candidate C1 « capacité par tâche » est écartée pour la BONNE raison** : **anti-re-mesurage (I5)**. Le levier est **documenté** (CORE arXiv:2402.01348 [CLAIM_SUPPORTE] ; GEM 2017, Scientific Reports, survey [URL_OK]).

## Ce qu'on a établi en 275 (candidate v006 exécutée : un fait de registre, aucun verdict)

- **(275)** **La mission a exécuté quelque chose** : la candidate **v006** (réserve dédiée à la tâche 1 + pool partagé, **somme effective = 12**) est au registre **`evaluee`** ; quota **2/6** (dont un **timeout**) ; régime **(A) déclaré** ⇒ **aucun delta du runner n'est un résultat scientifique opposable**.
- **(275)** **Le fait brut** : v006 porte, comme v003 et v005, un delta `retention_tache_suivie` de **+0.3333** vs v002, avec `acquisition` et `generalisation` à **1.0**.
- **(275)** **Ce fait n'est attribuable à AUCUN mécanisme — conclusion centrale** : rien de lisible n'atteste **le support ni le dénominateur** de `retention_tache_suivie` dans le runner. Le banc 357 mesure une **autre grandeur sous le même nom** : **constante à 1.0**, dénominateur visible **8**, `suivies = [2,3]`. **`rts_denominateur` NON ATTESTÉ.**
- **(275)** **Une inférence écrite, testée et RÉFUTÉE** : « l'égalité +0.3333 sur trois codes distincts = même saut discret de dénominateur » — **le fait subsiste, l'explication n'est étayée par aucun artefact lu**.
- **(275)** **Le critère de clôture écrit d'avance (I5) n'a déclenché AUCUNE issue** ⇒ **ni NÉGATIF PROPRE ni positif exploratoire** ; **p003 (capacité 16) NON ouvert**.
- **(275)** **Deux contrôles sur trois restent non attestés** : la **capacité effective = 12** et la **phase de mesure post-rejeu** ; le **dossier de run de v006 n'est pas adressable** ⇒ **valeurs PAR GRAINE inaccessibles**. **Une non-lecture ne se convertit pas en verdict.**
- **(275)** **Le mécanisme de v006 n'est pas celui de CORE** : réserve fixe + pool, sans rétroaction ⇒ **la source ne prédit pas le résultat de v006**.
- **(275)** **La session se clôt en HOLD sans décision** : **P1 SANS DÉCISION** ; **DRIFT_NONE** ; **36 × MODEL_OK** ; **1,2779 USD** ; **QUATRE statuts périmés** signalés (R231).

## Ce qu'on a établi en 278 (désignation de la suite : v007 passe le pareto, le livrable reste en HOLD)

- **(278)** **Le fait matériel du jour** : **v007 est au registre `evaluee`** — deltas vs v002 : **`retention_tache_suivie` +0.1667**, **acquisition / retention / generalisation 0.0** ⇒ **première version candidate qui améliore la rétention de la tâche répétée SANS dégrader aucune autre métrique publiée**. **La promotion de v007 reste un acte d'opérateur — non exécutée.**
- **(278)** **La trajectoire des leviers est lisible comme fait de registre** : v003 (acq **−0.40**) → v005 (acq **−0.30**) → v006 (**levier raté**) → v007 (**pareto pur**, rts **+0.1667**) : le coût de la rétention sur l'acquisition **diminue jusqu'à s'annuler**.
- **(278)** **Le novelty-check a réellement été conduit** : **11 ressources [CLAIM_SUPPORTE]** + **1 [URL_OK]** ; **12 recherches web** ; **0,5731 USD** au total.
- **(278)** **La décision P1 bascule à la fin** : **DIX P1 SOUTENUE** puis **P1 = NON_CONCLUANTE** rendue par l'Assembleur (novelty-check non cité en deux sources ; pertinence du banc partiellement justifiée).
- **(278)** **Le gate bloque sur un seul composant** : `inference_validation` HOLD, **deux inférences opérationnelles non résolues**. Tous les autres composants **PASS** ; **DRIFT_NONE** ; **MODEL_OK ×12** ; **aucun incident**.
- **(278)** **Un statut périmé signalé puis VÉRIFIÉ** : 277 déclarée invalide alors que le registre dit **EXPERIMENT_VALID** ⇒ **aucun statut périmé effectif** (R231 appliquée).
- **(278)** **Aucun axe clos ni ouvert** : **aucun verdict expérimental**.

## Ce qu'on a établi en 279 (banc de contraste hors runner : deux bancs INVALID, aucune décision)

- **(279)** **La mission a exécuté, et rien de ce qu'elle a mesuré n'est citable** : le banc **359** (métrique nouvelle `retention_t1_fixe`, 12 essais fixes = 4 motifs × 3 bruitages, `bruit_bits=2`, graines [0,1,2]) est enregistré **EXPERIMENT_INVALID** (motif : cles/valeurs/n_evictions jamais modifiés après initialisation) ; la première tentative **358** est aussi **INVALID**. **Quota 5/6 (corrections 2/2)** ; un **incident d'infrastructure** ; **2,1153 USD**.
- **(279)** **Le défaut mécanique du banc est LU, pas supposé** : `for etape in range(5): ordre_entrainement.append((etape, etape))` ⇒ **un seul motif par tâche et par étape**, au lieu des 4 motifs × 3 pas de p002 ; la phase de mesure annoncée n'apparaît pas dans la fenêtre de code lue. **Leçon (R299)** : avant de dire qu'un banc « n'a pas su publier », **lire sa boucle d'entraînement**.
- **(279)** **L'échelon 0 sur v007 n'est pas franchi** : `echelon0_v007_ok` = 0, trois `ModuleNotFoundError` ; `importlib` indisponible ⇒ **le chargement effectif de v007 n'est pas démontré**. La première soumission (358) échouait sur une **signature documentée** (`apprendre(proto, exemples, rng)`) : **défaut de forme d'argument**, pas inaccessibilité de v007.
- **(279)** **Le témoin de hasard est refusé** : la « probabilité de hasard par comptage exhaustif » de 359 (0.08333, `n_sorties_distinctes` = 1) **compte une diversité de sorties**, ce n'est **pas une probabilité** (R300). La forme de sortie de `repondre` a bien été lue dans le code : `numpy.ndarray`, shape=(32,), dtype=float64.
- **(279)** **Une bonne nouvelle de méthode, sans résultat** : le dénominateur de `retention_tache_suivie` **dans le runner** est lu dans le code de 357 — `suiv_motifs` vaut **0, puis 4, puis 8** selon l'étape (tâches suivies {2,3}) ⇒ **il varie avec l'étape et n'est jamais 12** ; c'est le dénominateur **par étape**, distinct de la valeur **finale** du registre.
- **(279)** **Une arithmétique tranchée** : le registre publie v002 = **0.75** et v007 = **+0.1667**, soit **0.9167 = 11/12** ⇒ le **+0.1667 vaut 2/12** et **n'est pas un résidu d'un dénominateur 4 ou 8**. Mais **« tous les deltas sont des fractions de 12 » est FAUX** (v003 0.1842, v005 0.1382, v006 −0.3421) — les deux objets (banc / registre) ne se mélangent pas.
- **(279)** **Une leçon d'outil, deux fois confirmée** : « la métrique est absente de l'artefact » était **faux** — l'absence venait des vues `par_graine`, du filtre nominatif et de l'inventaire, **pas du fichier** (R294, R298). Et « la rétention 1.0 des tâches 2-3 mesure une érosion » est **faux** : ces tâches sont les **dernières écrites, jamais évincées**.
- **(279)** **La session se clôt en REJECTED, et ce n'est pas un négatif scientifique** : **P1 SANS DÉCISION** et **`claims_experimentales` REJECTED** — l'expérience **359 (INVALID)** a été citée comme montrant un résultat. **DRIFT_NONE**. **Aucun axe clos ni ouvert** ; les issues d'I6 (positif, négatif propre, sortie dure « non testable ») restent **non appliquées** faute de banc VALID.

## Ce qui reste ouvert

- **La matrice `R_i,j` par tâche et par étape, à dénominateur fixe** : non publiée, non comblée par 267 à 279. **La déclaration de p003 est bloquée au niveau du runner**.
- **Le dénominateur de `retention_tache_suivie` dans le RUNNER** : **toujours non attesté** pour la valeur finale ; seul le dénominateur **par étape** a été établi (0/4/8 dans 357).
- **La grandeur `retention_t1_fixe`** : construite par le banc et **distincte** de `retention_tache_suivie`, mais **aucun banc VALID ne la publie** ⇒ dénominateur (12) et moment de mesure **non attestés**. Les deux issues d'I6 (**rouvrir l'axe éviction sur base attestée** / **clore comme artefact de quantification**) restent **indécidables**.
- **Le chargement effectif de v007** : non démontré (`importlib` indisponible, `code_proto` = référence courante seule).
- **La contribution de la politique d'éviction** : **indécidable sur 357** ; **l'effet d'une politique alternative sous p003** : inconnu.
- **L'objet évincé** : non identifié dans 357 (`n_evictions` absent des métriques). **Le contraste λ** : jamais rendu observable ; **non lu ≠ nul**. **Le compromis stabilité/plasticité** : hors de portée de p002.
- **Le sens de `cout`** : contradiction non résolue. **L'ordre d'agrégation de `retention`** : non déclaré. **L'unité d'appariement** (graine vs motif) non tranchée.
- **L'écart doc p002 « tâche 1 » ↔ code `_evaluer` {2,3}** : **constaté en 279**, non tranché ; sans nécessité de l'être pour `rts` (grandeur sans support variable).
- **La traçabilité du canal de bruit** ; **H433** non testée ; **l'exécution des baselines de p001** : aucune ; **le gel de p002** : clauses non arrêtées ; **l'interaction KV × rejeu** : « nulle » réfutée par le recalcul par graine de 330, non certifiée dans un montage propre.
- **Réserves conservées de 268 à 279** : **doc « 3 tâches » ↔ p002 `n_taches: 5`** ; **doc « 16 bits » ↔ `dim: 32`** ; **plafond atteint de `retention_tache_suivie`** ; **dossier de run de v006 non adressable** ; **P1 sans décision en 275 et 279** ; **censure au plafond (I5) et artefact de quantification indiscernables** tant que dénominateur et moment ne sont pas publiés.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable : 081 (un banc peut être incapable par construction), 115 (c'est l'échelle du bloc qui compte), 149 (un banc validé peut rendre des écarts muets), 191 (tester la métrique dérivée), 196 (relire **par graine**), 199 (clore sur un négatif propre), 201 (**écrire un témoin n'est pas l'exécuter**), 213 (zéro partout est une **définition**), puis 231, 232, 239, 247, 249, 251, 252, 253, 254.

La 257 : **un échelon 0 se publie AVANT de conclure**. La 259 : **une métrique au plafond ne peut pas montrer une amélioration** ; **un contraste non lu n'est pas nul**. La 263 : **un compteur qui s'incrémente n'est pas une preuve de saturation**. La 266 : **une métrique qui décroît n'est pas une preuve d'éviction tant qu'on n'a pas lu la formule qui la calcule**.

La 267 : **une question qui interdit dans un invariant ce qu'elle demande est INEXÉCUTABLE**. La 268 : **une mission de décision peut être un succès complet sans une seule mesure**. La 270 : **une conclusion juste mais non écrite en forme d'inférence reste non opposable**. La 271 : **un plafond de la référence impose d'écrire le critère en non-dégradation bornée** ; **un déplacement n'est pas un avancement**. La 272 : **lire le protocole au runner avant de désigner**.

La 274 : **une égalité de valeur sur une métrique discrète n'est pas une identité de mécanisme** ; **un « donc » non écrit en prémisses bloque le livrable**.

La 275 a ajouté trois leçons sur **l'attribution d'un delta** : (1) **un delta identique sur trois mécanismes distincts n'est attribuable à aucun d'eux** ; (2) **tant que le dénominateur d'une métrique n'est pas attesté dans le runner, elle ne peut porter aucun verdict** ; (3) **exécuter n'est pas conclure**.

La 278 a ajouté trois leçons sur **la désignation** : (1) **un novelty-check réellement conduit n'est pas un novelty-check cité** ; (2) **une amélioration pareto sur une échelle discrète de 12 pas vaut un cran, et un cran n'est pas encore une compétence établie** ; (3) **un « donc » implicite bloque le livrable même quand tous les agents ont dit SOUTENUE**.

La 279 ajoute quatre leçons sur **l'exécution d'un banc de contraste** : (1) **un banc INVALID ne fournit aucun chiffre citable** — citer ses valeurs comme résultat fait rejeter le livrable (`claims_experimentales`) ; (2) **avant de conclure qu'un banc « n'a pas appris », lire sa boucle d'entraînement** (R299) ; (3) **une métrique dont le nom annonce une probabilité et dont la formule compte des sorties distinctes mesure une diversité, pas une probabilité** (R300) ; (4) **deux dénominateurs peuvent coexister sous un même nom de métrique** — valeur par étape (0/4/8) et valeur finale du registre (12) : les convertir l'un dans l'autre est une faute (R295/R297).

## Notes de vérification

Repères : 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341) ; 225 (342 VALID) ; 228 (recalcul par graine de 330) ; 231 (HOLD) ; 233 (OK) ; 234 (p002 NON GELÉ) ; 236 (REJECTED) ; 237 (deux bancs INVALID) ; 239 (v002 `executee`) ; 247 (aucun chemin d'exécution des baselines, OK) ; 249 (348 VALID, HOLD) ; 251 (350, REJECTED) ; 252 (OK) ; 253 (R281–R288) ; 254 (OK) ; 257 (échelons 0 et 2, échelon 1 NON FRANCHI, HOLD) ; 259 (v004 ≡ v002, HOLD) ; 260/262 (OK) ; 263 (356 INVALID, P1 NON_TESTEE, QUATRE statuts périmés) ; 265 (357 EXPERIMENT_VALID, cardinal 4→8→12) ; 266 (quota 0/0, P1 SOUTENUE 12 décisions, HOLD) ; 267 (P1 NON_TESTEE 24 décisions, REJECTED, 0,6366 USD) ; 268 (P1 SOUTENUE 10 décisions, LIVRABLE_OK, 0,5767 USD) ; 269 (P1 NON_TESTEE 24 décisions, REJECTED, 0,6012 USD) ; 270 (P1 SOUTENUE 8 décisions, HOLD, 0,7739 USD) ; 271 (AUCUNE candidate, P1 NON_CONCLUANTE ×24, LIVRABLE_OK, 0,5865 USD) ; 272 (P1 SOUTENUE ×12, LIVRABLE_OK, DRIFT_NONE, 0,5732 USD) ; 274 (P1 NON_CONCLUANTE ×14, HOLD sur le SEUL `inference_validation`, 1,1874 USD, v005 `evaluee` : acq −0.3000, rts +0.3333) ; 275 (quota 2/6, v006 soumise, P1 SANS DÉCISION, HOLD, 36 × MODEL_OK, 1,2779 USD, QUATRE statuts périmés, `rts_denominateur` NON ATTESTÉ, p003 NON ouvert) ; 278 (quota 0, P1 NON_CONCLUANTE après DIX SOUTENUE, HOLD sur le SEUL `inference_validation`, DRIFT_NONE, MODEL_OK ×12, 0,5731 USD, 11 [CLAIM_SUPPORTE] + 1 [URL_OK], AUCUN statut périmé effectif, v007 `evaluee` : rts +0.1667, autres deltas 0.0, promotion NON exécutée, AUCUN axe clos ni ouvert) ; **279 (quota 5/6 — 3 soumissions, corrections 2/2, 358 et 359 EXPERIMENT_INVALID, P1 SANS DÉCISION, LIVRABLE_REJECTED sur `factual_validation` + `decision_scientifique` + `claims_experimentales`, DRIFT_NONE, un incident d'infrastructure, 209 appels, 2,1153 USD, AUCUN marqueur, AUCUNE expérience VALID relue, QUATRE statuts périmés signalés [357] tous VÉRIFIÉS EXPERIMENT_VALID, dénominateur par étape de `rts` ÉTABLI = 0/4/8, +0.1667 = 2/12 sur la valeur FINALE du registre, AUCUN axe clos ni ouvert)**.
