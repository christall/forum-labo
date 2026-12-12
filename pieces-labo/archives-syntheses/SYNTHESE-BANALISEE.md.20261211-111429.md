# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de stratégie ou de rédaction**. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211, 219, 221, 223, 225, 237 (deux tentatives invalides), 253 (relecture de 350) et **257** (échelons 0 et 2 sous p002 : expériences **355, 354, 352**). 147 : NON TESTÉE. **239** : candidate sous p001. **241** : rien exécuté. **247** : baselines, rien exécuté. **249** : artefact valide (**348**). **251** : banc exécuté (**350**), session **rejetée au gate**. **252** : désignation pure. **254** : désignation pure. **259** : candidate **v004** évaluée au registre, mais **aucun code produit** par la session. **260** : **désignation pure** — novelty-check sourcé et proposition 261 écrite, **aucune expérience, quota 0/0**, la 261 n'a pas été lancée.

Repères : 221 (340) ; 223 (341) ; 225 (342) ; 226 (bilan) ; 227 (relecture de 343) ; 228 (désignation) ; 231 (méta-évaluation) ; 232 (stratégie) ; 233 (proposition 234) ; 234 (p002 NON gelé) ; 235 (HOLD) ; 236 (audit de 344) ; 237 (deux bancs invalides) ; 238 (désignation) ; 239 (v002 `executee`) ; 240-241 (proposition, zéro exécution) ; 244-247 (désignation, baselines) ; 249 (banc 348) ; 251 (banc 350, rejeté au gate) ; 252 (bilan, clôture de p001) ; 253 (relecture par graine de 350) ; 254 (bilan, proposition 255) ; **257** (échelons 0 et 2 publiés, échelon 1 non franchi, **LIVRABLE_HOLD**) ; **259** (v004 identique à v002, **LIVRABLE_HOLD**) ; **260** (désignation de la suite, **P1 SOUTENUE**, **LIVRABLE_OK**).

## Ce qu'on a établi (acquis antérieurs, conservés)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La mémoire externe protège la sortie, pas les poids** ; le contenu de la table compte ; le banc historique ne peut pas tester le rejeu dans les poids.
- **Le rejeu contingent à norme égale bat le non contingent** (228), le bras gelé servant de plancher.
- **Les projecteurs sur les poids n'ont pas d'avantage spécifique** ; loi de mise à jour abandonnée ; un coefficient de plasticité appris ne bat pas un réglage fixe à effort égal.
- **Le « contenu nul » n'est pas neuf (077)** : établi dès 1995, plus faible que le rejeu sur vraies données.
- **(081/084/090/096)** Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; trois métriques mentent.
- **(087→103)** La littérature a tranché le SENS de l'oubli mais **aucune source** ne mesure un profil d'érosion fonctionnelle par bloc à dose appariée.
- **(114/115/117)** Sonde fonctionnelle : NÉGATIF propre ; **c'est l'échelle du bloc qui organise la perte** ; un design peut **supposer** ce qu'il prétend tester.
- **(121→129)** Toute indirection de nommage casse la validation ; un VALID n'atteste pas que la métrique décisive a été confrontée ; le testing métamorphique n'est pas neuf.
- **(139→150)** Fil granularité clos faute d'expérience valide ; **un banc VALID peut avoir des chiffres qui ne veulent rien dire**.
- **(151→188)** Un format de décision est un verrou ; le banc 2×2 a tourné et **n'a rien mesuré** ; trois missions sans verdict ⇒ montage CLOS.
- **(190→194)** Le plan 320 est déséquilibré ; la métrique d'interaction de 324 est morte ; 325 injecte un **oracle** de A et 326 gèle la table.
- **(196→199)** En relisant **par graine**, les primaires vivent ; l'interaction rejeu × SI **est estimée** ; fil DÉCLARÉ CLOS sur un résultat négatif propre.
- **(201→203)** 330 tourne et les primaires vivent ⇒ **aucun bénéfice net revendicable** ; INVALIDE_METHODOLOGIQUEMENT ; `diff_simple` = simple différence ; **ONZE clés** publiées.
- **(206/207/208)** Le facteur masque de 331 est un **gel total** ; perturbation des poids à dose contrôlée : effet non nul mais hétérogène, **signe non certifié**.
- **(209/210/211)** `I_kr` = **+0,0104** (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; `I_s` **est exactement** B − A ; effet simple du SI sans rejeu **+0,0020** (12/16) ⇒ **pas établi**, fil SI **clos comme NON TRANCHABLE sur P=17**.
- **(213)** Dans 335, `retention_pos3` = **0 exactement sur 32/32** : mesurer la rétention à un moment unique la confond avec la récence.
- **(218/219)** Le rejeu de 335 n'est pas une substitution de pas ; 337 produit un budget substitué **attestable** mais reste EXPERIMENT_INVALID.
- **(221)** « Tampon équilibré > déséquilibré » **ni reproduit ni inversé de façon certifiée** : IC excluant zéro mais **du côté déséquilibré**, 12/16, dispersion **1,787 ×**. **Un `EXPERIMENT_VALID` n'est pas une garantie de résultat.**
- **(223)** **d_ret certifié** (0,3507, dispersion 0,459) ; **d_acq NON certifié** (0,0913, 14/16, dispersion **1,022 > 0,5**). Confondant **publié, pas contrôlé**.
- **(224)** Désignation pure, **aucun fait nouveau**. **Une réserve dans le rapport ne protège rien**.
- **(226)** Contraste central de 342 **doublement inexploitable** : 50 pas de gradient de moins et dispersion **1,459 ×** ⇒ **le nombre de graines se fixe a priori sur la dispersion observée** (32, pas 16).
- **(228)** **Un résultat de moyenne peut contredire le résultat par graine** : sur 330, I_old = **+1,1596** (16/16), I_new = **−0,1960** (16/16) ⇒ **« aucune interaction KV × rejeu » RÉFUTÉ**. **Un contraste mesuré après la fin de la phase est CUMULATIF** (R277).
- **(231)** **Une étape close n'est pas une hypothèse tranchée** ; **un outil qui échoue n'est pas une preuve d'absence** ; **les statuts « invalide » prononcés au fil des tours sont périmés** ; **P1 SANS DÉCISION ⇒ LIVRABLE_HOLD**.
- **(232/233/234)** `retention` de p001 est **ABSOLUE** ; **les exigences doivent descendre au niveau INSTRUMENT** (R268) ; **p002 n'est PAS gelé** — geler aurait produit un **formulaire vide** ; **ajouter une règle de plus n'est pas progresser**.
- **(235)** **« les bras de 344 ne diffèrent pas » RÉFUTÉ** ⇒ **les métriques décisives ne sont pas celles qui bougent** ; le **SENS** « mémoire associative à seuil de charge » est **TRANCHÉ** (AGP 1985, ≈ 0,138·N).
- **(236/237)** Registre des versions **VIDE** ; 345 et 346 **toutes deux invalides** (`--bras`/`--bruit_test_bits` jamais lus ; `identifiant_<m>`/`n_graines_discordantes_<m>` jamais mesurées) ; **une bit-égalité n'est pas une preuve que la métrique est morte — c'est d'abord un défaut de câblage**.
- **(238)** **le canal d'exécution est un fait de CONTRAT** (seul `code.py` modifiable, le runner seule source de vérité) ; **« la difficulté réelle est procédurale » n'est PAS prouvée**.
- **(239)** **v002 au statut `executee`, jamais `evaluee`** ; p001 ne déclare que **quatre métriques scalaires** ⇒ sous-fil **CLOS** par fait de PROTOCOLE ; **`retention` = 1.0 ne veut pas dire « rien n'a été oublié »** ; un **plafond déclaré** n'est pas une borne démontrée.
- **(241/244/246/247)** **Un contrat non exécuté vaut zéro résultat** ; **le novelty-check situe le fil, il ne l'interdit pas** ; **la difficulté réelle n'est pas le statut `evaluee` mais la non-informativité de p001** ; **aucun chemin d'exécution des trois baselines (`mlp/`, `rejeu/`, `kv_table/`) n'est exposé aux agents** ⇒ fil **CLOS par défaut d'attestation** ; **un chemin de répertoire n'est pas un point d'entrée**.
- **(249)** Banc **348** (`dev-20261209-195823-444916`, VALID, 18 enr.) **INFORMATIF** : `retention_pos3` par graine **0.50/1.00/0.50** (rec 0), **0.50/0.75/0.75** (rec 4), **0.00/0.25/0.00** (rec 8) ; **« la mémoire érode les tâches antérieures » RÉFUTÉ** ; seuil d'I6 **NON atteint** (`pos2` de signe opposé graine 1) ; `acquisition_pos3` = 0.5 à rec 8 **non expliqué** ; `temoin_canal` **constant à 1**.
- **(251)** Banc **350** (40 graines, rec 8 vs rec 0) **DISTINGUABLE au sens du test exact**, **sans statut de preuve qualifiée** ; session **LIVRABLE_REJECTED** ⇒ **aucun chiffre opposable** ; `retention_agregee_p001` = **emprunt d'identité** ; agrégat = (pos1+pos2)/2 ⇒ **I5 réfuté** ; prévision de demi-largeur **fausse deux fois** (R274) ; `sans_memoire` **non informatif**.
- **(252)** **Défaut de mesure de l'agrégat p001 VÉRIFIÉ** sur **120/120 lignes** ⇒ l'agrégat **ignore pos3** ; **p001 CLOS comme objet de mesure** ; la suite se place **sous p002**.
- **(253)** **Paires au plafond CENSURÉES PAR CONSTRUCTION** (R287), **BILATÉRALE** (R288) ; différences **discrètes en multiples de 1/k** (R281) ; **filtrer PAR TÉMOIN** avant toute statistique (R284) ; l'unité « motif » est **déjà moyennée** (R283) ; **un flux RNG unique ne permet pas de « réinitialiser le bruit »** (R282).
- **(254)** **Livrable, pas résultat** : proposition 255 écrite, **P1 SOUTENUE**, **LIVRABLE_OK**, 0,8296 USD. **Le seuil I2 n'est PAS atteint au sens strict** ; **un mécanisme publié n'est pas un front neuf** ; **la littérature contredit l'hypothèse implicite du montage** ; **un théorème ne s'applique pas hors de son domaine** ; **le SENS « capacité critique » est TRANCHÉ** (α_c ≈ 0.138·N) ; **anti-entonnoir appliqué**.

## Ce qu'on a établi en 257 (échelons 0 et 2 publiés, échelon 1 non franchi)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- **(257)** **L'échelon 0 est PUBLIÉ avec sa trace complète** : expérience **355** (`dev-20261210-153126-788239/sortie`, SHA256 `d18a77baf47bfd0d40235ef7b44a4024bd58cd6b5cc78abafe9545a5794d31eb`), **12/12 `statut=OK`**, `traceback_complet` **vide**, `len_retour=4`, `n_cles_etat=3`, en dim **16 ET 32**. L'expérience **352** confirme (`dev-20261210-143814-860968`, SHA256 `f9a576d5368a1fffc4a0ca67f13b5f53d084b83f2b7a34092ba6355b0026cd84`).
- **(257)** **L'échelon 2 est VALID** (expérience **354**) : reprise d'état vérifiée **clé par clé**, test de **SÉRIALISATION** et non de compétence, avec **témoin de corruption non vacant**.
- **(257)** **L'échelon 1 n'a PAS été franchi** : **aucune version `evaluee` produite dans la mission** (la `v003 evaluee` **préexiste** — opérateur) ⇒ la compétence **ne peut pas** être présentée comme preuve qualifiée.
- **(257)** **La cause du « tuple index out of range » du 351 n'est PAS localisée** ⇒ **un diagnostic qui n'écrit que le message d'erreur ne localise rien**.
- **(257)** **Quatre causes écartées, chacune par une preuve** : signature `creer(dim, dim)` RÉFUTÉE (352) ; retour `etat_vers` non-dict NON RÉALISÉ ; **aliasing** RÉFUTÉ (round-trip 12/12) ; « dim 16 incompatible » RÉFUTÉE **par sa propre prémisse** (355 réussit en dim 16).
- **(257)** **Ce qui reste, et rien de plus** : un **changement d'état du monde entre 12:25 et 15:31** ; cause NON DÉPARTAGEABLE. **Un hash de `dir()` n'est pas une identité de version.**
- **(257)** **La nomenclature rétention/acquisition n'est tranchée qu'au niveau DÉCLARATIF** : `eval/runner.py` **non lu** ; `retention` = **19/24 exactement**, **non discriminant**.
- **(257)** **P1 NON_CONCLUANTE** (24 décisions) ; **LIVRABLE_HOLD** (`inf-8-Concepteur-1`, `inf-8-Critique-1`) ; DRIFT_NONE ; **1,5506 USD** (141 appels).

## Ce qu'on a établi en 259 (v004 : éviction hybride récence + λ·fréquence)

- **(259)** **v004 est au registre `evaluee` (code `15afa835aedef883`) et elle est IDENTIQUE à v002** : deltas **tous +0.0000** sur les cinq métriques runner (seul `cout` à −0.0000), sur **3 graines et 5 étapes**.
- **(259)** **Le contraste λ n'a jamais été rendu observable** : **aucune métrique du runner n'en dépend**. Un contraste **non lu** n'est **pas** un contraste négatif.
- **(259)** **« v004 reproduit LRU, cause interne à la candidate » est RÉFUTÉ comme sur-conclusion** : v003 n'implémente pas le score de v004 ; « v002 = λ=0, v003 = λ→∞ » est une **analogie de vocabulaire** ; les deltas du registre sont **relatifs**.
- **(259)** **Mais l'éviction EST un levier opérant sous p002** : v003 déplace acquisition **−0.4000**, retention **+0.1842**, retention_tache_suivie **+0.3333**, generalisation **−0.4000** ⇒ l'identité v004≡v002 **n'est pas imputable à l'insensibilité du harnais**.
- **(259)** **Un plafond rend une amélioration invisible** : `retention_tache_suivie` de v003 vaut **1.0** (support {0, .25, .5, .75, 1.0}) ⇒ toute **hausse** de v004 y est **structurellement inobservable**. **Ce n'est pas une censure statistique, c'est une borne du support.**
- **(259)** **Le contraste λ est borné par le protocole lui-même** : la table (12 emplacements) n'est **franchie qu'à l'étape 4** ⇒ **zéro décision d'éviction aux étapes 1-3**, alors que les 8 ré-écritures de la tâche 1 ont lieu **aux étapes 2-3**. **Calcul sur le protocole**, **conditionné**.
- **(259)** **« L'hybride améliore le compromis stabilité/plasticité » est HORS DE PORTÉE de p002** : cinq précisions sur 3 graines (résolution 1/4) plus un coût ; **aucune ne mesure un compromis**.
- **(259)** **Deux contrôles de lecture ont mordu** : **I5** (pente de `retention_tache_suivie` NON INTERPRÉTABLE, delta intra-version −1.0000) et **I6** (`cout` **constant**, exclu de la comparaison pareto).
- **(259)** **Le critère de clôture écrit d'avance n'est PAS atteint** : (i) non évaluable (champs d'état non remontés) ; (ii) non atteint. La forme généralisée **« p002 ne discrimine pas les politiques d'éviction »** est **NON POSABLE**.
- **(259)** **Le fait durable de la session est un défaut de harnais** : **code par version illisible par les agents**, champs d'état non remontés, **aucun fichier `.py` produit** (échec d'infrastructure, 1/6 soumissions).
- **(259)** **P1 NON_CONCLUANTE** (24 décisions) ; **LIVRABLE_HOLD** (`inf-8-Concepteur-1`) ; DRIFT_NONE ; **0,7993 USD** (80 appels).

## Ce qu'on a établi en 260 (désignation de la suite : novelty-check sourcé, proposition 261)

- **(260)** **Aucune expérience n'a été exécutée** : quota **0/0**, aucune hypothèse nouvelle, **la 261 n'a pas été lancée**. Désignation pure ; la couverture des preuves est déclarée sans objet par la mission, et les **66 expériences valides non relues (66 à 352) restent non relues**.
- **(260)** **Le novelty-check est SOURCÉ, en régime constructif** : le mécanisme d'éviction/consolidation est **documenté** — **Fusi, Drew & Abbott 2005** (cascade d'états de plasticité décroissante, Neuron 45(4):599-611) et **Benna & Fusi 2016** (théorie de la consolidation synaptique, DOI 10.1038/nn.4401), tous deux **[CLAIM_SUPPORTE]**. Le véhicule est donc **recevable** : un prototype qui utilise des mécanismes existants l'est s'il permet d'étudier des capacités fonctionnelles pertinentes.
- **(260)** **Ce qui n'est PAS établi, et que la suite peut donc tester** : les **conditions** et la **granularité** de l'éviction sous capacité bornée sur **ce** prototype — jamais le seul sens de l'effet, déjà tranché par la littérature.
- **(260)** **Quatre pistes restent [URL_OK] seulement** (interférence associative ICLR 2026 NFAM ; arXiv:2608.07622 ; revue arXiv:2405.16922 ; traçabilité de run) : **non lues**, elles ne portent **aucun fait affirmé**. En particulier, « l'éviction guidée par l'interférence » n'est **ni établie ni écartée** par cette session.
- **(260)** **Le fil éviction sous p002 est BORNÉ par 259** : l'identité v004≡v002 **n'est pas un résultat négatif** sur le mécanisme (contraste λ non lu, champs d'état non remontés) ⇒ un nouveau banc **sous p002 inchangé** serait un **re-mesurage non recevable** (I5 anti-re-mesurage). La suite doit **changer le protocole**, pas rafiner la statistique.
- **(260)** **Le livrable déclare lui-même deux réserves bloquantes**, à traiter avant lancement : (1) le **statut protocolaire de `n_evictions`** vis-à-vis des cinq métriques de p002 ; (2) la clause « préalable unique → 262 éviction hybride ». **Une réserve déclarée n'est pas une réserve levée** (cf. 224).
- **(260)** **Trois contrôles d'ordre de grandeur consignés** : `retention` v002 **19/24 cohérent** ; `cout` **84 = 60 + 24 par construction** ; `1.0 − 0.75 = 0.25 ≠ 0.3333` est un **calcul de traçabilité, pas une mesure**. **Un chiffre dérivé ne devient pas une mesure à force d'être cité.**
- **(260)** **P1 SOUTENUE** (15 décisions, dernière rendue par la Critique) : proposition **261** écrite, complète, novelty-check sourcé (deux sources citées), pertinence justifiée. **FINAL_GATE LIVRABLE_OK (12 contrôles PASS)**, DRIFT_NONE, aucune inférence non résolue, **aucun incident**, **0,5487 USD** (50 appels, 7 recherches web).

## Ce qui reste ouvert

- **Le mécanisme de l'identité v004≡v002** : trois lectures (« paramètre mort », « γ dominant », « compteurs jamais >1 ») restent hypothèses ; départage exige la lecture de `historique/v004/code.py` (hors outils).
- **H450** : une éviction est-elle seulement **sollicitée** sur le chemin mesuré ? Non tranchée.
- **Le contraste λ** : jamais rendu observable ; **non lu ≠ nul**. **Le compromis stabilité/plasticité** : hors de portée de p002.
- **Les conditions et la granularité de l'éviction sous capacité bornée** : fil désigné par la 260, **non testé** à ce jour.
- **L'éviction guidée par l'interférence** : ni établie ni écartée — pistes [URL_OK] non lues.
- **Le statut protocolaire de `n_evictions`** et la clause « préalable unique → 262 » : **réserves déclarées, non levées**.
- **La cause du `tuple index out of range` du 351** : non départageable ; seul acquis, un changement d'état du monde entre 12:25 et 15:31.
- **La nomenclature rétention/acquisition** : non tranchée au niveau du code (`eval/runner.py` jamais lu). **L'échelon 1** : jamais franchi.
- **L'unité d'appariement** (graine vs motif) : sourcée, **non tranchée**. **La profondeur de l'agrégat** : à nommer.
- **La traçabilité du canal de bruit** : `bruit_bits`/`bruit_test_bits` absents de `metrics`. **H433** : non testée. **Le témoin canal alterné** : jamais satisfait.
- **`acquisition_pos3` = 0.5 à rec 8** : non expliqué. **L'exécution des baselines de p001** : aucune. **La saturation de p001** : déclarée, non observée. **Le gel de p002** : clauses non arrêtées.
- **L'interaction KV × rejeu** : « nulle » réfutée par le recalcul par graine de 330 ; non certifiée dans un montage propre.
- **La sérialisation d'une mémoire associative** : testée (354) mais **aucune source lue** ne la décrit.
- **Suites conditionnelles notées, non exécutées** : lecture de `historique/v004/code.py` ; puis `eviction_egalite` ∈ {ordre_insertion, aléatoire} ; puis p003 `capacite 20` avec **protocole versionné**.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable : la 081 qu'un banc peut être incapable par construction ; la 115 que c'est l'échelle du bloc qui compte ; la 149 qu'un banc validé peut rendre des écarts muets ; la 191 qu'il faut tester la métrique dérivée ; la 196 qu'en relisant **par graine** les primaires vivent ; la 199 que la clôture honnête se fait sur un résultat négatif propre ; la 201 qu'**écrire un témoin dans le fichier n'est pas l'exécuter** ; la 213 que zéro sur toutes les cellules est une **définition**.

Puis : la 218 (désignation), la 219 (attestabilité), la 221 (conclusion), la 223 (mesure conjointe), la 226 (bilan), la 228 (bilan par graine), la 231 (méta-évaluation), la 232 (stratégie), la 233 (désignation outillée), la 234 (rédaction de protocole), la 235 (instrumentation), la 237 (câblage et identifiance), la 238 (canal), la 239 (exécution sous protocole insuffisant), la 241 (attestation), la 246 (évaluation de prototype), la 247 (faisabilité instrumentale), la 249 (informativité), la 251 (statistique pré-enregistrée), la 252 (désignation après bilan), la 253 (statistique sur métrique bornée), la 254 (désignation sous novelty-check).

La 257 ajoute quatre leçons de **diagnostic d'interface** : (1) **un échelon 0 se publie AVANT de conclure** ; (2) **un `except` qui ne garde que `str(ex)` ne localise rien** ; (3) **une inférence dont une prémisse contredit la conclusion se résout en `refutee`** ; (4) **un hash de `dir()` n'atteste pas une version**.

La 259 ajoute quatre leçons de **bornage d'un contraste** : (1) **une métrique au plafond ne peut pas montrer une amélioration** ; (2) **un contraste non lu n'est pas un contraste nul** ; (3) **un protocole qui n'atteint jamais sa pression de sélection ne teste pas la politique** ; (4) **un dispositif dont le code par version est illisible n'attribue aucun mécanisme**.

La 260 ajoute trois leçons de **désignation** : (1) **un mécanisme documenté est un véhicule recevable, pas un fil interdit** — le novelty-check situe, il ne barre pas ; (2) **une piste non lue ne devient pas un fait** — [URL_OK] ne s'écrit jamais comme [CLAIM_SUPPORTE] ; (3) **un fil borné par un contraste non lu ne se rejoue pas à l'identique** — changer le protocole, jamais rafiner la statistique.

## Notes de vérification

Repères : 084 (240 VALID) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114/115/117 (266/268/270-271 VALID) ; 126 (278) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (2×2 CLOS) ; 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 206 (331) ; 207 (332) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341) ; 225 (342 VALID) ; 226 : désignation pure ; 228 : recalcul par graine de 330 ; 231 : méta-évaluation, HOLD ; 233 : LIVRABLE_OK ; 234 : p002 NON GELÉ ; 236 : registre VIDE, REJECTED ; 237 : deux bancs INVALID à 0 enregistrement ; 239 : v002 `executee`, sous-fil prototype CLOS ; 247 : aucun chemin d'exécution des baselines, LIVRABLE_OK, 0,7696 USD ; 249 : banc 348 VALID (18 enr.), LIVRABLE_HOLD, 0,7874 USD ; 251 : banc 350 (40 graines), LIVRABLE_REJECTED (`claims_experimentales`), 1,1119 USD ; **252** : désignation pure, P1 SOUTENUE (11/11), LIVRABLE_OK, 0,7867 USD ; **253** : relecture par graine de 350, R281–R288, LIVRABLE_OK ; **254** : désignation pure, LIVRABLE_OK (13 PASS), 0,8296 USD ; **257** : échelon 0 publié (355 VALID, 12/12 OK ; 352 VALID, 15/15 OK), échelon 2 VALID (354), échelon 1 NON FRANCHI, P1 NON_CONCLUANTE (24 décisions), **LIVRABLE_HOLD** (`inference_validation`), DRIFT_NONE, 1,5506 USD (141 appels) ; **259** : v004 `evaluee` (code `15afa835aedef883`), deltas tous +0.0000 vs v002, `cout` exclu (constant), pente NON INTERPRÉTABLE (I5), une inférence RÉFUTÉE (« v004 reproduit LRU »), `inf-8-Concepteur-1` OUVERTE, P1 NON_CONCLUANTE (24 décisions), LIVRABLE_HOLD, DRIFT_NONE, 1 échec d'infrastructure, 0,7993 USD (80 appels) ; **260** : désignation pure, **aucune expérience**, quota **0/0**, novelty-check **sourcé** (2 [CLAIM_SUPPORTE] : Fusi et al. 2005, Benna & Fusi 2016 ; 4 [URL_OK] non lues), proposition **261** écrite, **P1 SOUTENUE** (15 décisions), **FINAL_GATE LIVRABLE_OK** (12 PASS), DRIFT_NONE, aucune inférence non résolue, aucun incident, 0,5487 USD (50 appels, 7 recherches web), **aucun statut périmé**.
