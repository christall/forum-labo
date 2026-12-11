# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de stratégie ou de rédaction**. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211, 219, 221, 223, 225 et 237 (deux tentatives, toutes deux invalides). La 147 n'a laissé aucune expérience valide : NON TESTÉE. La **239** a exécuté une candidate sous p001. La **241** devait exécuter p002-v0 : **elle n'a rien exécuté**. Les **244** et **246** sont des **désignations**. La **247** devait exécuter les trois baselines de p001 : **rien exécuté, aucun chemin n'est exposé aux agents**. La **249** devait rendre `memoire-test` informatif : **elle a produit un artefact valide (expérience 348)**, après **deux échecs d'infrastructure** de soumission.

Repères récents : 221 (banc 340) ; 223 (341) ; 225 (342) ; 226 (bilan) ; 227 (relecture de 343) ; 228 (désignation) ; 231 (méta-évaluation) ; 232 (stratégie) ; 233 (proposition 234) ; 234 (p002 NON gelé) ; 235 (HOLD) ; 236 (audit de 344) ; 237 (deux bancs invalides) ; 238 (désignation) ; 239 (v002 `executee`, sous-fil prototype **CLOS**) ; 240 (proposition 241) ; 241 (p002-v0 : **zéro exécution**, **P1 NON_TESTEE**) ; 244 (proposition 245 SOUTENUE) ; 246 (proposition 247 SOUTENUE) ; 247 (baselines de p001 : **P1 NON_CONCLUANTE**, fil **CLOS sur l'issue (iii)**) ; **249** (banc **348** : **P1 SOUTENUE**, **LIVRABLE_HOLD**, courbe par graine **non constante**).

## Ce qu'on a établi

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La mémoire externe protège la sortie, pas les poids** ; le contenu de la table compte ; le banc historique ne peut pas tester le rejeu dans les poids.
- **Le rejeu contingent à norme égale bat le non contingent** (exp. 228), le bras gelé servant de plancher.
- **Les projecteurs sur les poids n'ont pas d'avantage spécifique** ; loi de mise à jour abandonnée ; un coefficient de plasticité appris ne bat pas un réglage fixe à effort égal.
- **Le « contenu nul » n'est pas neuf (077)** : établi dès 1995, plus faible que le rejeu sur vraies données.
- **(081/084/090/096)** Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; trois métriques mentent.
- **(087→103)** La littérature a tranché le SENS de l'oubli mais **aucune source** ne mesure un profil d'érosion fonctionnelle par bloc à dose appariée.
- **(114/115/117)** Sonde fonctionnelle : NÉGATIF propre ; **c'est l'échelle du bloc qui organise la perte** ; un design peut **supposer** ce qu'il prétend tester.
- **(121→129)** Toute indirection de nommage casse la validation ; un statut VALID n'atteste pas que la métrique décisive a été confrontée ; le testing métamorphique n'est pas neuf.
- **(139→150)** Fil granularité clos faute d'expérience valide ; **un banc VALID peut avoir des chiffres qui ne veulent rien dire**.
- **(151→188)** Un format de décision est un verrou ; le banc 2×2 a tourné et **n'a rien mesuré** ; trois missions sans verdict ⇒ montage **CLOS**.
- **(190→194)** Le plan 320 est déséquilibré ; la métrique d'interaction de 324 est morte ; 325 injecte un **oracle** de A et 326 gèle la table.
- **(196→199)** En relisant **par graine**, les primaires vivent ; l'interaction rejeu × SI **est estimée** ; fil **DÉCLARÉ CLOS** sur un résultat négatif propre.
- **(201→203)** 330 tourne et les primaires vivent ⇒ **aucun bénéfice net revendicable** ; INVALIDE_METHODOLOGIQUEMENT ; `diff_simple` est une **simple différence** ; **ONZE clés** publiées.
- **(206/207/208)** Le facteur masque de 331 est un **gel total** ; perturbation des poids à dose contrôlée : effet non nul mais hétérogène, **signe non certifié**.
- **(209/210/211)** `I_kr` = **+0,0104** (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; `I_s` **est exactement** B − A ; effet simple du SI sans rejeu **+0,0020** (12/16) ⇒ **pas établi**, fil SI **clos comme NON TRANCHABLE sur P=17**.
- **(213)** Dans 335, `retention_pos3` = **0 exactement sur 32/32** : mesurer la rétention à un moment unique la confond avec la récence.
- **(218/219)** Le rejeu de 335 n'est pas une substitution de pas ; 337 produit un budget substitué **attestable** mais reste EXPERIMENT_INVALID.
- **(221)** « Tampon équilibré > déséquilibré » **ni reproduit ni inversé de façon certifiée** : IC excluant zéro mais **du côté déséquilibré**, 12/16, dispersion **1,787 ×**. **Un `EXPERIMENT_VALID` n'est pas une garantie de résultat.**
- **(223)** **d_ret certifié** (0,3507, dispersion 0,459) ; **d_acq NON certifié** (0,0913, 14/16, dispersion **1,022 > 0,5**). Confondant **publié, pas contrôlé**.
- **(224)** Désignation pure, **aucun fait nouveau**. **Une réserve dans le rapport ne protège rien**.
- **(226)** Contraste central de 342 **doublement inexploitable** : 50 pas de gradient de moins et dispersion **1,459 ×** ⇒ **le nombre de graines se fixe a priori sur la dispersion observée** (32, pas 16).
- **(228)** **Un résultat de moyenne peut contredire le résultat par graine** : sur 330, I_old = **+1,1596** (16/16), I_new = **−0,1960** (16/16) ⇒ **« aucune interaction KV × rejeu » RÉFUTÉ**. **Un contraste mesuré après la fin de la phase est CUMULATIF** (R277).

## Ce qu'on a établi en 231 à 238 (méta-évaluation, stratégie, protocole, instrumentation)

- **(231)** **Une étape close n'est pas une hypothèse tranchée** : **0 composition tranchée sur 3 questions** malgré **94 EXPERIMENT_VALID** ; **un outil qui échoue n'est pas une preuve d'absence** ; **le défaut d'écriture précède le nommage** ; **un intervalle étroit ne garantit pas une portée structurelle** ; **les statuts « invalide » prononcés au fil des tours sont périmés** ; **P1 SANS DÉCISION ⇒ LIVRABLE_HOLD**.
- **(232)** **La feuille de route est produite** ⇒ P1 SOUTENUE ; `memoire-test` a un **protocole versionné p001** (quatre métriques, `seeds [0,1,2]`, `hash_runner` e4fb211cee5ebe04, promotion pareto) ; `retention` de p001 est **ABSOLUE** ; **les exigences doivent descendre au niveau INSTRUMENT** (R268) ; **un contraste apparié en graine peut ne rien localiser** (344).
- **(233)** Proposition 234 écrite et autonome, P1 SOUTENUE, LIVRABLE_OK ; **le défaut de p001 est un fait de PROTOCOLE** ; **une inférence peut être retirée plutôt que laissée ouverte**.
- **(234)** **p002 n'est PAS gelé** : geler aurait produit un **formulaire vide** (R268) ; **un défaut de protocole se lit dans le protocole** ; **ajouter une règle de plus n'est pas progresser**.
- **(235)** P1 SOUTENUE, HOLD sur **une seule** inférence ; **« les bras de 344 ne diffèrent pas » RÉFUTÉ** ⇒ **les métriques décisives ne sont pas celles qui bougent** ; le **SENS** « mémoire associative à seuil de charge » est **TRANCHÉ** (AGP 1985, ≈ 0,138·N).
- **(236/237)** Registre des versions **VIDE** ; deux bancs **tous deux invalides** (345 : `--bras` et `--bruit_test_bits` jamais lus ; 346 : `identifiant_<m>`/`n_graines_discordantes_<m>` jamais mesurées) ⇒ **P1 NON-CONCLUANTE** ; **une bit-égalité entre niveaux n'est pas une preuve que la métrique est morte — c'est d'abord un défaut de câblage** ; **l'identifiance s'évalue sur la GRILLE COMPLÈTE**.
- **(238)** P1 SOUTENUE, proposition 239 autonome, HOLD sur une inférence ; **le canal d'exécution est un fait de CONTRAT** (seul `code.py` modifiable, le runner seule source de vérité) ; **« la difficulté réelle est procédurale » n'est PAS prouvée**.

## Ce qu'on a établi en 239 (exécution sous p001 : la candidate à table bornée)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- **(239)** **La candidate a été soumise, le runner a exécuté, et il n'y a rien à lire** : **v002** au registre au statut **`executee`** (code `b45b2333c7f8e03a`), **jamais `evaluee`**, référence courante **aucune**, aucun échec. Le sous-fil « faire tourner le prototype » est **CLOS** non par un échec, mais parce que **p001 ne publie pas ce que la question demande**.
- **(239)** **La cause est un fait d'ARTEFACT** : p001 ne déclare que **quatre métriques scalaires**, `seeds [0,1,2]`, **sans dimension graine ni capacité, sans matrice tâche×tâche**.
- **(239)** **« Facteur inerte » n'est pas prononçable** ; **`retention` = 1.0 ne veut pas dire « rien n'a été oublié »** (trois causes indiscernables) ; la limite déclarée de p001 est un **plafond déclaré, pas une borne démontrée**.

## Ce qu'on a établi en 241, 244 et 246

- **(241)** **Une mission d'exécution peut se terminer sans une seule exécution** : cinq tours de contrats, **zéro run**, cycle 425 **VIDE**. **Un contrat non exécuté ne vaut pas un contrat refusé : il vaut zéro résultat.** **P1 = NON_TESTEE** ; LIVRABLE_OK, DRIFT_NONE. **Une attestation unique n'atteste pas ce qu'on croit** ⇒ attestation **DOUBLE** exigée, **leur désaccord est l'information**.
- **(244)** **P1 = SOUTENUE** ; **LIVRABLE_OK**, **DRIFT_NONE**. **Le novelty-check situe le fil, il ne l'interdit pas** : le **SENS** « une mémoire associative a un seuil de charge » est **déjà tranché** (AGP ≈ 0,138·N). **Deux réserves consignées AVANT lancement.** **La session ne mesure rien**.
- **(246)** **P1 = SOUTENUE** ; **LIVRABLE_OK**, **DRIFT_NONE**. **La difficulté réelle du prototype n'est pas la plomberie du statut `evaluee`, c'est la non-informativité de p001** — inférence **VÉRIFIÉE dans son périmètre strict**. **Le fil retenu** : rendre p001 informatif — tâches plus dures, baselines exécutées, publication **par graine** avec dispersion.

## Ce qu'on a établi en 247 (faisabilité des baselines de p001 : la session qui n'a pas pu exécuter)

- **(247)** **La réponse est NON, et elle est tracée** : **aucun chemin d'exécution des trois baselines (`mlp/`, `rejeu/`, `kv_table/`) sur p001 n'est exposé aux agents**. `lire_prototype(memoire-test)` ne les nomme que comme **trois chemins de répertoires**, **sans nom de module Python importable** ; `decrire_experience` liste **13 scripts disponibles + 6 non disponibles** dont **aucun** ne les désigne ; `verifier_fait_interface(ou_sont_les_scripts)` établit que le code soumis s'exécute **une seule fois** dans `experiences_labo/dev-*` et **n'est jamais ajouté à `banc/`**. Fil **CLOS sur l'issue (iii) d'I8**, **par défaut d'attestation**.
- **(247)** **Le quota n'était pas le blocage** : **6/6 soumissions disponibles**, **aucune consommée**. La clôture ne dit **pas** « impossible faute de moyens » : elle dit **« pas d'instrument exposé »**.
- **(247)** **Deux contournements examinés et écartés, chacun pour un motif distinct.** (a) « un banc soumis importe les baselines » : **RETIRÉ** — un échec d'import serait classé INVALID/EXECUTED_UNVALIDATED ; 345 et 346, INVALID **à 0 enregistrement**, **ne sont pas un motif opposable**. (b) « un banc soumis réimplémente les baselines » : **fermé PAR L'INVARIANT, pas par la technique**.
- **(247)** **Une formulation prudente a été préférée à une formulation forte** : « absence d'instrument exposé aux agents » **≠** « `eval/` est inaccessible » **≠** « les baselines n'existent pas ». La porte « point d'entrée de runner exposé par l'opérateur » reste **non testée positivement**.
- **(247)** **Rien n'a été mesuré — et c'est publié comme tel** : **aucun triplet** `acquisition`/`retention`/`generalisation` par graine 0/1/2 ⇒ ni dispersion, ni écart max−min, ni saturation. Le **plafond nominal 1.0** reste **DÉCLARÉ, non instancié**. Quatre contrôles consignés pour toute collecte future.
- **(247)** **P1 = NON_CONCLUANTE** (vingt-quatre décisions) ; **LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; **0,7696 USD**. **Aucune convergence indépendante revendiquée** : quatre voix, **mêmes retours d'outil** ⇒ répétition, pas validation croisée.

## Ce qu'on a établi en 249 (rendre memoire-test informatif : le banc 348)

- **(249)** **La question a reçu une réponse positive sur son critère (i) : le banc est INFORMATIF.** L'expérience **348** (`experiences_labo/dev-20261209-195823-444916`, SHA256 du manifeste `ec55ac65c19b9b02211d8e0b99f4e33970fadfb63c59e1c678d0d10c3811bf35`) est **EXPERIMENT_VALID** avec **18 enregistrements** en régime **B (EXPLORATION)**, et publie une **courbe par graine NON CONSTANTE** : à `n_taches=3`, `retention_pos3` vaut **0.50 / 1.00 / 0.50** à recouvrement 0, **0.50 / 0.75 / 0.75** à recouvrement 4, **0.00 / 0.25 / 0.00** à recouvrement 8 (graines 0/1/2). Pour la première fois, un artefact de `memoire-test` **distingue des conditions par graine**.
- **(249)** **La provenance des métriques a été portée par le contrat** : le banc **recalcule** `retention_pos1..3` (précision par position, bornée dans [0,1] — I12 vérifiée) et publie **en regard** `retention_pos1..3_mse` et `retention_agregee_p001`, **jamais substituées** (I5). Point faible consigné : **l'interprétation de la sortie de `repondre` reste non documentée**.
- **(249)** **Un mot de la mission a été pris en défaut par l'artefact** : `retention_pos_finale` **n'est pas** la dernière position antérieure — elle est **identique à `retention_pos3`** sur les 9 lignes `n_taches=3` (code relu : `ret_final = retention[n_taches]`), et l'agrégat p001 est la moyenne de pos1..pos2. Sous `n_taches=3`, **pos3 est la tâche courante** (R277 reconduit).
- **(249)** **La lecture « érosion des tâches antérieures » est RÉFUTÉE** : 348 appuie **« le rappel de la tâche la plus récente chute avec le recouvrement »** — un fait différent. La conclusion mémorielle large est **hors de portée** des données.
- **(249)** **Le seuil de distinguabilité écrit d'avance n'est PAS atteint, et c'était le cas attendu** (I7, arXiv:2511.19794) : `pos2` présente une pente de **signe opposé** sur graine 1 (+0.03125) et l'IC de l'agrégat pos1..pos2 **touche zéro**. Ce n'est **pas** un échec du montage : c'est **« mesure lisible, pouvoir discriminant insuffisant à 3 graines »**, et le successeur désigné est la **montée en graines du runner**, **pas un quatrième banc**.
- **(249)** **Les diagnostics A1 et A4 sont NON OBSERVÉS** : la rétention n'est pas constante à recouvrement 8, et `acquisition_pos3` = **0.5** à recouvrement 8 (pas 1.0) alors que pos1/pos2 ≥ 0.75. Ce dernier point est un **fait majeur non expliqué** ; `acquisition`@8 reste une **lecture de diagnostic, non décisionnelle**.
- **(249)** **Deux clauses de la mission ne sont PAS servies** : `n_bits_communs_effectifs` (I11) est **absent de l'inventaire de 348** ⇒ I11 reste **déclarative** ; `temoin_canal` est **constant à 1** ⇒ la condition « ≥ 2 valeurs distinctes, sinon run déclaré canal/runner » **n'est pas honorée**.
- **(249)** **Deux affirmations ont été RETIRÉES plutôt que laissées ouvertes** : le prédicat « la fraction mal rattachée croît avec `bruit_test_bits` » est **tautologique**, et la simplification « bruit ∈ {2,4,6} » a été **retirée par son auteur**. **H433 est enregistrée mais NON TESTÉE**.
- **(249)** **Deux échecs d'infrastructure ont consommé le quota** (« DÉVELOPPEMENT SANS CODE EXÉCUTABLE », aucun fichier `.py` produit, tours 3 et 6 ; quota 3/6), et la session a été **arrêtée automatiquement** après le second. C'est un **aléa non scientifique**.
- **(249)** **P1 = SOUTENUE** (14 décisions, deux NON_TESTEE intermédiaires, dernière par le Concepteur) ; **FINAL_GATE LIVRABLE_HOLD** — bloquant : **`inference_validation`, `inf-6-Concepteur-1` OUVERTE** ; **DRIFT_NONE** ; **0,7874 USD** (83 appels, 0 recherche web, 0 échec).

## Ce qui reste ouvert

- **inf-6 (Concepteur), qui bloque le gate** : toute mission qui mesure la fraction mal rattachée **en fonction** de `bruit_test_bits` mesure sa propre définition ; la décision doit porter sur la **prédiction**.
- **Le mécanisme « bascule de voisinage »** : **non testé** — H433 enregistrée, aucun artefact.
- **Le compteur de recouvrement effectif** (`n_bits_communs_effectifs`) : **absent** de l'inventaire de 348 ⇒ I11 non servie.
- **Le témoin canal alterné** : **jamais satisfait** dans ce cycle.
- **Le format de `sortie` de `repondre`** : **inconnu** — point faible résiduel du contrat.
- **`acquisition_pos3` = 0.5 à rec 8** avec pos1/pos2 ≥ 0.75 : **fait majeur non expliqué**.
- **Le pouvoir discriminant à 3 graines** : **insuffisant** (I7 non atteint) ⇒ successeur = **montée en graines du runner**.
- **L'exécution des baselines de p001** : **aucune** ; preuve manquante = un **point d'entrée de runner exposé par l'opérateur**.
- **La saturation de p001** : **déclarée, non observée**.
- **Le gel de p002** : clauses **non arrêtées**, **aucune** adossée à une mesure produite.
- **La lecture de `eval/runner.py`** : jamais réalisée par retour d'outil ⇒ **HYPOTHÈSE**.
- **L'interaction KV × rejeu** : RÉFUTÉE comme « nulle » par le recalcul par graine de 330 ; **non certifiée** dans un montage propre.
- **Couverture des preuves** : **93** expériences valides non relues ni écartées en 249, **aucune relue**.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 115 que c'est l'échelle du bloc qui compte ; la 149 qu'un banc validé et exécuté peut rendre des écarts muets ; la 191 qu'il faut tester la métrique dérivée, pas le contrat ; la 196 qu'en relisant **par graine** les primaires vivent ; la 199 que la clôture honnête se fait sur un résultat négatif propre ; la 201 qu'**écrire un témoin dans le fichier n'est pas l'exécuter** ; la 207 qu'un contrôle qui passe **n'est pas** un résultat ; la 213 que zéro sur toutes les cellules est une **définition**.

La 218 a ajouté trois leçons de **désignation** ; la 219, trois d'**attestabilité** ; la 221, quatre sur la **conclusion** ; la 223, trois sur la **mesure conjointe** ; la 224, trois de **désignation** ; la 226, trois de **bilan** ; la 228, quatre de **bilan par graine** ; la 231, quatre de **méta-évaluation** ; la 232, quatre de **stratégie** ; la 233, quatre de **désignation outillée** ; la 234, quatre de **rédaction de protocole** ; la 235, quatre d'**instrumentation de la mesure** ; la 237, quatre de **câblage et d'identifiance** ; la 238, quatre de **désignation sous contrainte de canal**.

La 239 ajoute quatre leçons d'**exécution sous protocole insuffisant** : (1) **un statut `executee` n'est pas un résultat** ; (2) **une clôture de sous-fil peut être un fait sur le PROTOCOLE, pas sur l'hypothèse** ; (3) **« inerte » exige la vivacité du facteur établie** ; (4) **un plafond déclaré n'est pas une borne démontrée**.

La 241 ajoute quatre leçons d'**attestation** : (1) **une mission d'exécution qui ne consomme pas son quota rend zéro résultat, pas un résultat négatif** ; (2) **une attestation unique est suspecte** ; (3) **une valeur écrite par le producteur n'est pas une vérification** ; (4) **un témoin qui recalcule depuis les mêmes données ne peut pas détecter une fabrication en amont**.

La 244 ajoute quatre leçons de **désignation** : (1) **un novelty-check qui tranche le SENS n'interdit pas le fil** ; (2) **une réserve consignée dans le rapport ne protège rien** ; (3) **une mission de décision qui n'a rien mesuré doit le dire** ; (4) **la couverture des preuves reste nulle**.

La 246 ajoute quatre leçons d'**évaluation de prototype** : (1) **un statut manquant n'est pas la difficulté** ; (2) **une inférence vraie peut être plus étroite que sa formulation** ; (3) **une saturation déclarée n'est pas une saturation observée** ; (4) **le remède se place avant la compétence**.

La 247 ajoute quatre leçons de **faisabilité instrumentale** : (1) **« aucun chemin d'exécution » n'est pas « rien n'existe »** ; (2) **un chemin de répertoire n'est pas un point d'entrée** ; (3) **un échec d'instrument ne fournit jamais le motif exigé** ; (4) **la fermeture par l'invariant n'est pas la fermeture par la technique**.

La 249 ajoute quatre leçons d'**informativité d'un protocole** : (1) **« non informatif » n'est pas une fatalité de nature, c'est un défaut de banc** — en recalculant la métrique décisionnelle **par position** et en publiant **par graine**, le même `memoire-test` produit une courbe qui distingue les conditions ; (2) **un nom de métrique ne dit pas son moment** : `retention_pos_finale` s'est révélé être la **tâche courante**, pas la dernière tâche antérieure ; (3) **un échec de seuil écrit d'avance est un résultat, pas un échec** : le successeur correct est **plus de graines**, pas un nouveau banc ; (4) **une variable qui définit la métrique ne peut pas la réfuter** : le prédicat tautologique a été retiré plutôt que laissé ouvert.

## Notes de vérification

Repères : 084 (240 VALID) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114/115/117 (266/268/270-271 VALID) ; 126 (278) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (2×2 CLOS) ; 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 206 (331) ; 207 (332) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341).

**225** : banc **342** VALID ; 2,241 USD. **226** : désignation pure ; 1,0935 USD. **227** : relecture de **343** ; fil rejeu/β/position **CLOS sur fait lu** ; 1,4965 USD. **228** : désignation pure ; recalcul par graine de 330 ; 1,5460 USD. **231** : méta-évaluation ; **P1 SANS DÉCISION** ⇒ HOLD ; 1,8352 USD. **232** : stratégie étape 3 ; 1,5390 USD. **233** : proposition 234 ; LIVRABLE_OK ; 0,9421 USD. **234** : p002 **NON GELÉ** ; 0,5333 USD. **235** : HOLD ; 0,7552 USD. **236** : registre **VIDE** ; LIVRABLE_REJECTED. **237** : deux bancs **INVALID à 0 enregistrement** ; **P1 NON-CONCLUANTE** ; LIVRABLE_OK ; 0,7486 USD. **238** : désignation ; **P1 SOUTENUE** ; HOLD (`inference_validation`) ; 0,7451 USD. **239** : v002 `executee`, aucune `evaluee`, référence courante **aucune** ; **sous-fil prototype CLOS** ; **P1 sans décision** ⇒ HOLD ; 0,7361 USD. **240** : proposition 241 ; **P1 SOUTENUE** ; HOLD (`inf-2-Critique-1`) ; 0,5207 USD. **241** : **zéro soumission**, **zéro expérience**, **P1 NON_TESTEE**, LIVRABLE_OK, DRIFT_NONE ; 0,9130 USD. **242** : proposition 243 ; **P1 SOUTENUE** ; HOLD (`infi-8-livrable-1`) ; 0,6779 USD. **244** : proposition 245 ; **P1 SOUTENUE** ; **LIVRABLE_OK**, **DRIFT_NONE** ; 0,9937 USD. **246** : proposition 247 ; **P1 SOUTENUE** ; **LIVRABLE_OK**, **DRIFT_NONE** ; 1,2598 USD (110 appels, 27 recherches) ; inférence principale **vérifiée pour son noyau**. **247** : **aucun chemin d'exécution des baselines de p001 exposé aux agents** ; **P1 NON_CONCLUANTE** (24 décisions, la dernière par la Critique) ; **FINAL_GATE LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; 0,7696 USD (86 appels, 0 recherche web, 0 échec) ; quota **6/6 intact** ; **couverture des preuves nulle** (72 non relues, 66 à 344). **249** : banc **348** **EXPERIMENT_VALID** (18 enregistrements, `dev-20261209-195823-444916`, SHA256 `ec55ac65c19b9b02211d8e0b99f4e33970fadfb63c59e1c678d0d10c3811bf35`) ; **P1 SOUTENUE** ; **FINAL_GATE LIVRABLE_HOLD** (`inf-6-Concepteur-1`) ; **DRIFT_NONE** ; **0,7874 USD** (83 appels, 0 recherche, 0 échec) ; **deux échecs d'infrastructure** (quota 3/6) ; **93 valides non relues**.
