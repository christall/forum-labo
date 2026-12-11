# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de stratégie ou de rédaction**. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211, 219, 221, 223, 225 et 237 (deux tentatives, toutes deux invalides). La 147 n'a laissé aucune expérience valide : NON TESTÉE. La **239** a exécuté une candidate sous p001. La **241** devait exécuter p002-v0 : **elle n'a rien exécuté**. Les **244** et **246** sont des **désignations**. La **247** devait exécuter les trois baselines de p001 : **elle n'a rien exécuté non plus — aucun chemin d'exécution n'est exposé aux agents.**

Repères récents : 221 (banc 340) ; 223 (341) ; 225 (342) ; 226 (bilan) ; 227 (relecture de 343) ; 228 (désignation) ; 231 (méta-évaluation) ; 232 (stratégie) ; 233 (proposition 234) ; 234 (p002 NON gelé) ; 235 (HOLD) ; 236 (audit de 344) ; 237 (deux bancs invalides) ; 238 (désignation) ; 239 (v002 `executee`, sous-fil prototype **CLOS**) ; 240 (proposition 241) ; 241 (p002-v0 : **zéro exécution**, **P1 NON_TESTEE**) ; 244 (proposition 245 SOUTENUE) ; 246 (proposition 247 SOUTENUE) ; **247** (faisabilité des baselines de p001 : **P1 NON_CONCLUANTE**, fil **CLOS sur l'issue (iii)**, LIVRABLE_OK).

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

- **(231)** **Une étape close n'est pas une hypothèse tranchée** : **0 composition tranchée sur 3 questions** malgré **94 EXPERIMENT_VALID** ; **la réorientation n'est pas un acquis** ; un outil qui **échoue** n'est pas une preuve d'absence ; **le défaut d'écriture précède le nommage** ; **un intervalle étroit ne garantit pas une portée structurelle** (corr 0,9997 sur 340) ; **un classement établi n'est pas une attribution** ; **les statuts « invalide » prononcés au fil des tours sont périmés** ; **P1 SANS DÉCISION ⇒ LIVRABLE_HOLD**.
- **(232)** **La feuille de route est produite** ⇒ P1 SOUTENUE ; `memoire-test` a un **protocole versionné p001** (quatre métriques, `seeds [0,1,2]`, `hash_runner` e4fb211cee5ebe04, promotion pareto) ; **« la puissance doit être calculée avant exécution » RÉFUTÉ comme critère** ; `retention` de p001 est **ABSOLUE** ; **les exigences doivent descendre au niveau INSTRUMENT** (R268 : seul le **texte du contrat** protège) ; **un contraste apparié en graine peut ne rien localiser** (344).
- **(233)** Proposition 234 écrite et autonome, P1 SOUTENUE, LIVRABLE_OK ; **le défaut de p001 est un fait de PROTOCOLE** ; **le novelty-check situe l'apport au lieu de le revendiquer** ; **une inférence peut être retirée plutôt que laissée ouverte**.
- **(234)** **p002 n'est PAS gelé** : geler aurait produit un **formulaire vide** (R268) ; **un défaut de protocole se lit dans le protocole** ; **un identifiant n'est pas une lecture** (`hash_runner` ≠ contenu du runner) ; **ajouter une règle de plus n'est pas progresser**.
- **(235)** P1 SOUTENUE, HOLD sur **une seule** inférence ; **« les bras de 344 ne diffèrent pas » RÉFUTÉ** ⇒ **les métriques décisives ne sont pas celles qui bougent** ; **344 n'est pas une exécution de p001** ; le **SENS** « mémoire associative à seuil de charge » est **TRANCHÉ** (AGP 1985, ≈ 0,138·N).
- **(236/237)** Registre des versions **VIDE** ; deux bancs **tous deux invalides** (345 : `--bras` et `--bruit_test_bits` jamais lus ; 346 : `identifiant_<m>`/`n_graines_discordantes_<m>` jamais mesurées) ⇒ **P1 NON-CONCLUANTE** ; **une bit-égalité entre niveaux n'est pas une preuve que la métrique est morte — c'est d'abord un défaut de câblage** ; **le contrôle de non-égalité binaire est insuffisant** ; **l'identifiance s'évalue sur la GRILLE COMPLÈTE**.
- **(238)** P1 SOUTENUE, proposition 239 autonome, HOLD sur une inférence ; **le canal d'exécution est un fait de CONTRAT** (seul `code.py` modifiable, le runner seule source de vérité) ; **« la difficulté réelle est procédurale » n'est PAS prouvée** ; la couverture des preuves reste **nulle**.

## Ce qu'on a établi en 239 (exécution sous p001 : la candidate à table bornée)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- **(239)** **La candidate a été soumise, le runner a exécuté, et il n'y a rien à lire** : **v002** au registre au statut **`executee`** (code `b45b2333c7f8e03a`), **jamais `evaluee`**, référence courante **aucune**, aucun échec. Le sous-fil « faire tourner le prototype » est **CLOS** non par un échec, mais parce que **p001 ne publie pas ce que la question demande**.
- **(239)** **La cause est un fait d'ARTEFACT** : p001 ne déclare que **quatre métriques scalaires**, `seeds [0,1,2]`, **sans dimension graine ni capacité, sans matrice tâche×tâche**.
- **(239)** **« Facteur inerte » n'est pas prononçable** ; **`retention` = 1.0 ne veut pas dire « rien n'a été oublié »** (trois causes indiscernables) ; la limite déclarée de p001 est un **plafond déclaré, pas une borne démontrée**.

## Ce qu'on a établi en 241 (exécution de p002-v0 : la session qui n'a rien exécuté)

- **(241)** **Une mission d'exécution peut se terminer sans une seule exécution** : cinq tours de contrats, **zéro run**, cycle 425 **VIDE**. **Un contrat non exécuté ne vaut pas un contrat refusé : il vaut zéro résultat.**
- **(241)** **La décision est rendue et honnête** : **P1 = NON_TESTEE** ; LIVRABLE_OK, DRIFT_NONE ; 0,9130 USD.
- **(241)** **Une attestation unique n'atteste pas ce qu'on croit** : le **delta de longueur de l'état** est **RÉFUTÉ comme exclusif** ⇒ attestation **DOUBLE** exigée, **leur désaccord est l'information**.
- **(241)** **Une valeur déclarée n'est pas une vérification** ; **un témoin qui recalcule depuis les mêmes données ne contrôle rien** ; **le fait négatif propre est conservé** : les valeurs du prototype restent **INCONNUES**.

## Ce qu'on a établi en 244 et 246 (désignations)

- **(244)** **P1 = SOUTENUE** (trois décisions) ; **LIVRABLE_OK**, **DRIFT_NONE** ; 0,9937 USD. **Le novelty-check situe le fil, il ne l'interdit pas** : le **SENS** « une mémoire associative a un seuil de charge » est **déjà tranché** (AGP ≈ 0,138·N) ; ce que la 245 mesure est **l'existence locale de ce seuil** sur `memoire-test`. **Deux réserves consignées AVANT lancement** (phrase de finalité hors fenêtre ; « coût lu via `etat_vers` » non attesté). **La session ne mesure rien** ; un statut périmé relevé (268).
- **(246)** **P1 = SOUTENUE** (quatre décisions) ; **LIVRABLE_OK**, **DRIFT_NONE** ; 1,2598 USD (110 appels, 27 recherches). **La difficulté réelle du prototype n'est pas la plomberie du statut `evaluee`, c'est la non-informativité de p001** — inférence **VÉRIFIÉE dans son périmètre strict** : **« la difficulté réelle EST la difficulté de la tâche » reste hors de la preuve**, aucune baseline n'ayant jamais tourné. **Le fil retenu** : rendre p001 informatif — tâches plus dures, baselines exécutées, publication **par graine** avec dispersion. **La session ne mesure rien** ; un statut périmé (268).

## Ce qu'on a établi en 247 (faisabilité des baselines de p001 : la session qui n'a pas pu exécuter)

- **(247)** **La réponse à la question est NON, et elle est tracée** : **aucun chemin d'exécution des trois baselines (`mlp/`, `rejeu/`, `kv_table/`) sur p001 n'est exposé aux agents**. Trois retours d'outil du jour le montrent : `lire_prototype(memoire-test)` ne nomme les baselines que comme **trois chemins de répertoires**, **sans aucun nom de module Python importable** ; `decrire_experience` liste **13 scripts disponibles + 6 non disponibles** dont **aucun** ne désigne `mlp/`, `rejeu/`, `kv_table/` ; `verifier_fait_interface(ou_sont_les_scripts)` établit que le code soumis s'exécute **une seule fois** dans son dossier `experiences_labo/dev-*` et **n'est jamais ajouté à `banc/`**. Le fil est **CLOS sur l'issue (iii) d'I8**, **par défaut d'attestation**.
- **(247)** **Le quota n'était pas le blocage** : `verifier_fait_interface(quota_soumissions)` rend **6/6 soumissions disponibles**, **aucune consommée**. La clôture ne dit donc **pas** « impossible faute de moyens » : elle dit **« pas d'instrument exposé »**.
- **(247)** **Deux contournements ont été examinés et écartés, chacun pour un motif distinct.** (a) « un banc soumis importe les baselines » : **RETIRÉ** — un échec d'import serait classé INVALID/EXECUTED_UNVALIDATED, régime qui **ne peut pas fournir le « motif cité textuellement »** qu'exige I8(iii) ; au registre, 345 et 346 sont INVALID **à 0 enregistrement**, donc un tel artefact **n'est pas un motif opposable**. (b) « un banc soumis réimplémente les baselines » : **fermé PAR L'INVARIANT, pas par la technique** — un script soumis pourrait en principe coder un perceptron from scratch, mais I4 l'interdit formellement.
- **(247)** **Une formulation prudente a été préférée à une formulation forte** : « absence d'instrument exposé aux agents » **≠** « `eval/` est inaccessible » **≠** « les baselines n'existent pas ». La porte « point d'entrée de runner exposé par l'opérateur » reste **non testée positivement** ; le désaccord entre agents (une synthèse d'agent **testée sans trace** vs « refermée ») a été tranché **au plus faible** : une synthèse tenue par les agents est un **document de seconde main**, pas un relevé du runner.
- **(247)** **Rien n'a été mesuré — et c'est publié comme tel** : `acquisition`, `retention`, `generalisation` **par graine 0/1/2** : **aucun triplet n'existe** ⇒ ni dispersion, ni écart max−min, ni saturation. Le **plafond nominal 1.0** reste **DÉCLARÉ, non instancié** ; `cout` : **aucune valeur observée, aucune conclusion**. Quatre contrôles sont consignés pour toute collecte future (moment de `retention` ; non-mélange des mécanismes ; plausibilité d'ordre de grandeur ; cohérence de grille — précision dans [0,1] et, à 12 essais, sur {0, 1/12, …, 1}).
- **(247)** **P1 = NON_CONCLUANTE** (vingt-quatre décisions successives, la dernière par la Critique) ; **FINAL_GATE LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; **0,7696 USD** (86 appels, 0 recherche web, 0 échec). **Aucune convergence indépendante revendiquée** : quatre voix, **mêmes retours d'outil** ⇒ répétition, pas validation croisée. **Couverture des preuves : nulle** (72 identifiants non relus, 66 à 344 ; aucune écartée avec motif).

## Ce qui reste ouvert

- **L'exécution des baselines de p001** : **aucune** ; preuve manquante = **un point d'entrée de runner exposé par l'opérateur** et un relevé d'exécution **émanant du runner**, pas d'une synthèse d'agent.
- **La saturation et la discrimination de p001** (`acquisition`/`retention`/`generalisation`) : **NON TESTÉES** — aucun triplet 0/1/2, donc ni dispersion ni écart max−min.
- **L'exécution de p002-v0** : **aucune** ; preuve manquante = un run effectif produisant la matrice graine × capacité et les deux témoins.
- **Le seuil de charge du prototype** : **jamais mesuré**.
- **La conformité I4** (« la capacité change le nombre de motifs stockés ») : **non vérifiée** ; preuve manquante = **deux** métriques (passés ET stockés), leur désaccord publié.
- **Le statut du contraste nul** : **asserté, non vérifié par exécution** (plafond, inertie ou renommage restent indiscernables).
- **Le gel de p002** : clauses **non arrêtées**, **aucune** adossée à une mesure produite ; MDES ≈ 0.08 (ordre de grandeur seulement).
- **La lecture de `eval/runner.py`** : jamais réalisée par retour d'outil ⇒ **HYPOTHÈSE** (seul le hash est connu).
- **L'interaction KV × rejeu** : RÉFUTÉE comme « nulle » par le recalcul par graine de 330 ; **non certifiée** dans un montage propre.
- **Couverture des preuves** : **72** expériences valides non relues ni écartées en 247, **aucune relue**.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 115 que c'est l'échelle du bloc qui compte ; la 149 qu'un banc validé et exécuté peut rendre des écarts muets ; la 191 qu'il faut tester la métrique dérivée, pas le contrat ; la 196 qu'en relisant **par graine** les primaires vivent ; la 199 que la clôture honnête se fait sur un résultat négatif propre ; la 201 qu'**écrire un témoin dans le fichier n'est pas l'exécuter** ; la 207 qu'un contrôle qui passe **n'est pas** un résultat ; la 213 que zéro sur toutes les cellules est une **définition**.

La 218 a ajouté trois leçons de **désignation** ; la 219, trois d'**attestabilité** ; la 221, quatre sur la **conclusion** ; la 223, trois sur la **mesure conjointe** ; la 224, trois de **désignation** ; la 226, trois de **bilan** ; la 228, quatre de **bilan par graine** ; la 231, quatre de **méta-évaluation** ; la 232, quatre de **stratégie** ; la 233, quatre de **désignation outillée** ; la 234, quatre de **rédaction de protocole** ; la 235, quatre d'**instrumentation de la mesure** ; la 237, quatre de **câblage et d'identifiance** ; la 238, quatre de **désignation sous contrainte de canal**.

La 239 ajoute quatre leçons d'**exécution sous protocole insuffisant** : (1) **un statut `executee` n'est pas un résultat** ; (2) **une clôture de sous-fil peut être un fait sur le PROTOCOLE, pas sur l'hypothèse** ; (3) **« inerte » exige la vivacité du facteur établie** ; (4) **un plafond déclaré n'est pas une borne démontrée**.

La 241 ajoute quatre leçons d'**attestation** : (1) **une mission d'exécution qui ne consomme pas son quota rend zéro résultat, pas un résultat négatif** ; (2) **une attestation unique est suspecte** — il faut **deux mesures dont le désaccord est l'information** ; (3) **une valeur écrite par le producteur n'est pas une vérification** ; (4) **un témoin qui recalcule depuis les mêmes données ne peut pas détecter une fabrication en amont**.

La 244 ajoute quatre leçons de **désignation** : (1) **un novelty-check qui tranche le SENS n'interdit pas le fil — il en déplace la revendication** ; (2) **une réserve consignée dans le rapport ne protège rien** (R268) ; (3) **une mission de décision qui n'a rien mesuré doit le dire** ; (4) **la couverture des preuves reste nulle**.

La 246 ajoute quatre leçons d'**évaluation de prototype** : (1) **un statut manquant n'est pas la difficulté** — la difficulté peut être que le protocole **ne mesure rien d'informatif** ; (2) **une inférence vraie peut être plus étroite que sa formulation** ; (3) **une saturation déclarée n'est pas une saturation observée** ; (4) **le remède se place avant la compétence**.

La 247 ajoute quatre leçons de **faisabilité instrumentale** : (1) **« aucun chemin d'exécution » n'est pas « rien n'existe »** : c'est **« aucun instrument n'est exposé aux agents »** — la clôture honnête nomme ce périmètre et s'y tient ; (2) **un chemin de répertoire n'est pas un point d'entrée** : une baseline déclarée par son dossier, sans nom de module importable, n'est **pas exécutable par un agent**, et l'absence se lit dans le **défaut d'attestation**, pas dans une supposition d'inexistence ; (3) **un échec d'instrument ne fournit jamais le motif exigé** : un artefact INVALID à 0 enregistrement **ne peut pas** servir de « motif cité textuellement » — la tentative d'échec n'est donc pas un substitut à la preuve ; (4) **la fermeture par l'invariant n'est pas la fermeture par la technique** : dire « I4 l'interdit » est vérifié ; dire « c'est techniquement impossible » ne l'est pas — et la seconde formulation, plus forte, serait une sur-lecture.

## Notes de vérification

Repères : 084 (240 VALID) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114/115/117 (266/268/270-271 VALID) ; 126 (278) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (2×2 CLOS) ; 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 206 (331) ; 207 (332) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341).

**225** : banc **342** VALID ; 2,241 USD. **226** : désignation pure ; 1,0935 USD. **227** : relecture de **343** ; fil rejeu/β/position **CLOS sur fait lu** ; 1,4965 USD. **228** : désignation pure ; recalcul par graine de 330 ; **proposition 229 NON PRODUITE** ; 1,5460 USD. **231** : méta-évaluation ; **P1 SANS DÉCISION** ⇒ HOLD ; 1,8352 USD. **232** : stratégie étape 3 ; 1,5390 USD. **233** : proposition 234 ; LIVRABLE_OK ; 0,9421 USD. **234** : p002 **NON GELÉ** ; 0,5333 USD. **235** : HOLD ; 0,7552 USD. **236** : registre **VIDE** ; LIVRABLE_REJECTED. **237** : deux bancs **INVALID à 0 enregistrement** ; **P1 NON-CONCLUANTE** ; LIVRABLE_OK ; 0,7486 USD. **238** : désignation ; **P1 SOUTENUE** ; HOLD (`inference_validation`) ; 0,7451 USD. **239** : **v001 (237) et v002 (239, `b45b2333c7f8e03a`) `executee`**, aucune `evaluee`, référence courante **aucune** ; cycle 425 **vide** ; **sous-fil prototype CLOS** ; **P1 sans décision** ⇒ HOLD ; 0,7361 USD ; 94 valides non relues. **240** : proposition 241 ; **P1 SOUTENUE** ; HOLD (`inf-2-Critique-1`) ; 0,5207 USD. **241** : **zéro soumission**, **zéro expérience**, **P1 NON_TESTEE**, LIVRABLE_OK, DRIFT_NONE ; 0,9130 USD. **242** : proposition 243 ; **P1 SOUTENUE** ; HOLD (`infi-8-livrable-1`) ; 0,6779 USD. **244** : proposition 245 ; **P1 SOUTENUE** ; **LIVRABLE_OK**, **DRIFT_NONE** ; 0,9937 USD ; deux réserves consignées avant lancement. **246** : proposition 247 ; **P1 SOUTENUE** ; **LIVRABLE_OK**, **DRIFT_NONE** ; 1,2598 USD (110 appels, 27 recherches) ; inférence principale **vérifiée pour son noyau**. **247** : **aucun chemin d'exécution des baselines de p001 exposé aux agents** ; **P1 NON_CONCLUANTE** (24 décisions, la dernière par la Critique) ; **FINAL_GATE LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; 0,7696 USD (86 appels, 0 recherche web, 0 échec) ; quota **6/6 intact** ; **couverture des preuves nulle** (72 non relues, 66 à 344).
