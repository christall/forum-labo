# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de stratégie ou de rédaction**. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211, 219, 221, 223, 225 et 237 (deux tentatives, toutes deux invalides). La 147 n'a laissé aucune expérience valide : NON TESTÉE. La **239** a exécuté une candidate sous le protocole du prototype `memoire-test`. La **241** devait exécuter le protocole p002-v0 : **elle n'a rien exécuté**.

Repères récents : 221 (banc 340) ; 223 (banc 341) ; 225 (banc 342) ; 226 (bilan) ; 227 (relecture de 343) ; 228 (désignation, proposition 229 non livrée) ; 231 (méta-évaluation, LIVRABLE_HOLD) ; 232 (stratégie, P1 SOUTENUE) ; 233 (proposition 234, LIVRABLE_OK) ; 234 (p002 NON gelé) ; 235 (LIVRABLE_HOLD) ; 236 (audit de 344, LIVRABLE_REJECTED) ; 237 (P1 NON-CONCLUANTE, LIVRABLE_OK) ; 238 (désignation, P1 SOUTENUE, quota 0) ; 239 (v002 `executee`, sous-fil prototype **CLOS**, P1 sans décision) ; 240 (proposition 241 SOUTENUE) ; **241** (exécution de p002-v0 : **zéro exécution**, cycle 425 vide, **P1 = NON_TESTEE**, LIVRABLE_OK).

## Ce qu'on a établi

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La mémoire externe protège la sortie, pas les poids** ; le contenu de la table compte ; le banc historique ne peut pas tester le rejeu dans les poids.
- **Le rejeu contingent à norme égale bat le non contingent** (exp. 228), le bras gelé servant de plancher.
- **Les projecteurs sur les poids n'ont pas d'avantage spécifique** ; la loi de mise à jour abandonnée ; un coefficient de plasticité appris ne bat pas un réglage fixe à effort égal.
- **Le « contenu nul » n'est pas neuf (077)** : établi dès 1995 et plus faible que le rejeu sur vraies données.
- **(081/084/090/096)** Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; trois métriques mentent.
- **(087→103)** La littérature a tranché le SENS de l'oubli mais **aucune source** ne mesure un profil d'érosion fonctionnelle par bloc à dose appariée.
- **(114/115/117)** La sonde fonctionnelle rend un résultat NÉGATIF propre ; **c'est l'échelle du bloc qui organise la perte** ; un design peut **supposer** ce qu'il prétend tester.
- **(121→129)** Toute indirection de nommage casse la validation ; un statut VALID n'atteste pas que la métrique décisive a été confrontée ; le testing métamorphique n'est pas neuf.
- **(139→150)** Le fil de granularité est clos faute d'expérience valide ; **un banc VALID peut avoir des chiffres qui ne veulent rien dire**.
- **(151→188)** Un format de décision est un verrou ; le banc 2×2 a tourné et **n'a rien mesuré** ; trois missions sans verdict tranché ⇒ montage **CLOS**.
- **(190→194)** Le plan 320 est déséquilibré ; la métrique d'interaction de 324 est morte ; 325 injecte un **oracle** de A et 326 gèle la table.
- **(196→199)** En relisant **par graine**, les primaires vivent ; l'interaction rejeu × SI **est estimée** ; le fil est **DÉCLARÉ CLOS** sur un résultat négatif propre.
- **(201→203)** Le banc KV × rejeu a tourné (330) et les primaires vivent ⇒ **aucun bénéfice net revendicable** ; banc INVALIDE_METHODOLOGIQUEMENT. `diff_simple` est une **simple différence** ; l'artefact publie **ONZE clés**.
- **(206/207/208)** Le facteur masque de 331 est un **gel total** ; la perturbation des poids à dose contrôlée a un effet non nul mais hétérogène, **signe non certifié**.
- **(209/210/211)** `I_kr` = **+0,0104** (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; `I_s` **est exactement** B − A ; l'effet simple du SI sans rejeu vaut **+0,0020** (12/16) ⇒ **pas établi**, fil SI **clos comme NON TRANCHABLE sur P=17**.
- **(213)** Dans 335, `retention_pos3` vaut **0 exactement sur 32/32 cellules** : mesurer la rétention à un moment unique la confond avec la récence.
- **(218/219)** Le rejeu de 335 n'est pas une substitution de pas ; 337 produit un budget substitué **attestable** mais reste EXPERIMENT_INVALID.
- **(221)** Le classement « tampon équilibré > déséquilibré » **n'est ni reproduit ni inversé de façon certifiée** : IC excluant zéro mais **du côté déséquilibré**, 12/16, dispersion **1,787 ×**. **Un `EXPERIMENT_VALID` n'est pas une garantie de résultat.**
- **(223)** **d_ret certifié** : 0,3507, dispersion 0,459. **d_acq NON certifié** : 0,0913 mais 14/16 et dispersion **1,022 > 0,5**. Le confondant est **publié, pas contrôlé**.
- **(224)** Désignation pure, **aucun fait expérimental nouveau**. **Une réserve dans le rapport ne protège rien**.
- **(226)** **Le contraste central de 342 est DOUBLEMENT inexploitable** : 50 pas de gradient de moins et dispersion **1,459 ×** ⇒ **le nombre de graines se fixe a priori sur la dispersion observée** (32, pas 16).
- **(228)** **Un résultat de moyenne peut contredire le résultat par graine** : sur 330, I_old = **+1,1596** (16/16) et I_new = **−0,1960** (16/16) ⇒ **« aucune interaction KV × rejeu » est RÉFUTÉ**. **Un contraste mesuré après la fin de la phase est CUMULATIF** (R277).

## Ce qu'on a établi en 231 (méta-évaluation de l'étape)

- **(231)** **Une étape close n'est pas une hypothèse tranchée** : **0 composition tranchée sur 3 questions** malgré **94 EXPERIMENT_VALID**. **La réorientation n'est pas un acquis**.
- **(231)** **L'inventaire expérimental n'est pas une preuve de présence** : un outil qui **échoue** n'est pas une preuve d'absence.
- **(231)** **Le défaut d'écriture précède le nommage** ; **un intervalle étroit ne garantit pas une portée structurelle** (corr 0,9997 sur 340) ; **un classement établi n'est pas une attribution** ; **les statuts « invalide » prononcés au fil des tours sont périmés**. **P1 SANS DÉCISION ⇒ LIVRABLE_HOLD**.

## Ce qu'on a établi en 232 (stratégie de l'étape 3)

- **(232)** **La feuille de route est produite et tenue pour complète** ⇒ **P1 : SOUTENUE** ; **LIVRABLE_HOLD**, 1,5390 USD.
- **(232)** **Le support existe et se lit** : `memoire-test` a un **protocole versionné p001** — quatre métriques à direction et seuil relatif, `seeds` [0,1,2], `hash_runner` e4fb211cee5ebe04, **promotion pareto** ; 3 tâches, 4 motifs par tâche, 2 bits de bruit, 3 pas par tâche.
- **(232)** **« La puissance doit être calculée avant exécution » est RÉFUTÉ comme critère** : p001 n'a **aucune dispersion à pré-enregistrer**.
- **(232)** **Un mot ambigu doit être tranché avant d'être chiffré** : `retention` de p001 est **ABSOLUE** ⇒ à déclarer formellement pour p002.
- **(232)** **Les exigences doivent descendre au niveau INSTRUMENT** : **344 en fournit le contre-exemple exécuté** — compteur mort auto-certifié. R268 : seul le **texte du contrat** protège.
- **(232)** **« Rétention » et « apprentissage » sont deux grandeurs et l'artefact n'en publie qu'une** : contraste apparié **−2,084** (32/32 négatifs).
- **(232)** **Un contraste peut être parfaitement apparié en graine et ne rien localiser** : sur 344, `mse_A_apres_A` et `mse_C_pas1` **BIT-IDENTIQUES** entre bras alors que `retention_A_apres_3` diffère de **−2,08371**.

## Ce qu'on a établi en 233 (désignation de la suite)

- **(233)** **La suite est désignée et la proposition 234 est écrite, complète et autonome** : **P1 = SOUTENUE** ; **LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; **0,9421 USD**.
- **(233)** **Le défaut de p001 est un fait de PROTOCOLE** : absence de champ de moment, absence de delta, `cout` = **compteur**.
- **(233)** **Le novelty-check situe l'apport au lieu de le revendiquer** ; **une inférence peut être retirée plutôt que laissée ouverte**.
- **(233)** **Deux sources écartées** : Pengxiang Wang **[URL_INVALIDE 404]**, Prototype Recalls **[URL_NON_CONFIRMEE 403]**.

## Ce qu'on a établi en 234 (rédaction du protocole p002)

- **(234)** **Le protocole p002 n'est PAS gelé** : **aucune matière** pour les six clauses I5 ; geler en l'état aurait produit un **formulaire vide** (R268). **0/6 soumissions**.
- **(234)** **Un défaut de protocole se lit dans le protocole** : p001 décrit des paramètres mais **aucune structure de phase** ⇒ « moment **non représentable** ».
- **(234)** **Un identifiant n'est pas une lecture** : `hash_runner` ne dit rien du contenu de `eval/runner.py`.
- **(234)** **Trois clauses proposées ont été réfutées par les faits du protocole** : `retention_final` comme transfert ; témoin posé sur `retention_pos3` ; dispersion de R273 comme pré-enregistrement.
- **(234)** **Ajouter une règle de plus n'est pas progresser** ; **un désaccord argumenté n'est pas un désaccord tranché**.

## Ce qu'on a établi en 235 (désignation par novelty-check)

- **(235)** **La désignation aboutit** : **P1 = SOUTENUE** (12 décisions) ; **LIVRABLE_HOLD** sur **une seule** inférence ; **0,7552 USD**.
- **(235)** **« Les bras de 344 ne diffèrent pas » est RÉFUTÉ** : `retention_A_apres_3` diffère **par graine** ⇒ diagnostic correct : **« les métriques décisives ne sont pas celles qui bougent »**.
- **(235)** **Le remède est formalisé** : toute métrique décisive s'écrit comme un **triplet (nom, moment, dépendance attendue au facteur)** ; un **contrôle de non-égalité** déclare **NON IDENTIFIANTE** toute métrique bit-identique entre bras.
- **(235)** **344 n'est pas une exécution de p001** (graines 0…31 vs `seeds [0,1,2]`) ⇒ **fait de non-identifiance**, **jamais** « résultat sous p001 ».
- **(235)** **Le novelty-check de la 235 est un bornage, pas une preuve** : 8 recherches, toutes [URL_OK], aucune lue. Le **SENS** « mémoire associative à seuil de charge » est **TRANCHÉ** (AGP 1985 ; capacité ≈ 0,138·N).
- **(235)** **Une inférence non résolue suffit à retenir le livrable**.

## Ce qu'on a établi en 237

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
 (protocole d'évaluation intra-version)

- **(236/237)** **Deux sessions de suite sans version candidate** : registre des versions **VIDE** ; la 237 a consommé son quota en deux bancs **tous deux invalides** ⇒ **P1 = NON-CONCLUANTE**, **LIVRABLE_OK**.
- **(237)** **Un banc peut être invalide pour deux raisons mécaniques distinctes** : **345** — `--bras` et `--bruit_test_bits` ne sont **jamais lus** ; **346** — `identifiant_<m>` et `n_graines_discordantes_<m>` **déclarées mais jamais mesurées**.
- **(237)** **Le facteur peut ne pas atteindre la métrique qu'il prétend manipuler** : **une bit-égalité entre niveaux n'est pas une preuve que la métrique est morte** — c'est d'abord un **défaut de câblage**.
- **(237)** **Le contrôle de non-égalité binaire est insuffisant** : distinguer **inerte / saturée / résolution insuffisante** + condition de **traçabilité du câblage facteur→métrique**.
- **(237)** **L'identifiance doit être évaluée sur la GRILLE COMPLÈTE**.
- **(237)** **Les clauses de p002 sont CRÉATRICES, non correctrices** : p001 ne contient **ni phase, ni moment, ni découpage par position, ni métrique d'identifiance**.
- **(237)** **Un fait faux a été corrigé en séance** : « `courbe_retention_pos2` démarre à 0.0 » est **RÉFUTÉ** (le code écrit `None`).
- **(237)** **Un chiffre sur expérience INVALIDE n'est pas un résultat** ; **sept conditions (a)–(g) énoncées, aucune démontrée** ; **p002 n'est toujours pas gelé** (R268).

## Ce qu'on a établi en 238 (désignation : proposition 239)

- **(238)** **La désignation aboutit** : **P1 = SOUTENUE**, proposition 239 écrite et autonome ; **DRIFT_NONE** ; **LIVRABLE_HOLD** sur **une seule** inférence ; **0,7451 USD**.
- **(238)** **Le canal d'exécution du prototype est un fait de CONTRAT** : les agents ne modifient **que `code.py`** ; le runner est la **seule source de vérité** ; l'interface **n'offre aucun point d'écriture de métriques intermédiaires**.
- **(238)** **Une candidate peut être réfutée par son propre critère de soutien** : « écrire les métriques après chaque pas » est **inatteignable indépendamment du mécanisme**.
- **(238)** **« La difficulté réelle est procédurale (canal) » n'est PAS prouvée** : une recommandation n'est pas un fait.
- **(238)** **Le novelty-check situe, il n'autorise pas** : `retention` de p001 est **précisée** (hors diagonale, colonnes j≥2) ; « définir des métriques » **RÉFUTÉ comme question** ; **pré-enregistrer une dispersion héritée RÉFUTÉ** (MDES après exécution, R274).
- **(238)** **La couverture des preuves reste nulle** : **94** expériences valides non relues, **aucune relue** ; **cinq statuts périmés**.

## Ce qu'on a établi en 239 (exécution sous p001 : la candidate à table bornée)

- **(239)** **La candidate a été soumise, le runner a exécuté, et il n'y a rien à lire** : **v002** est au registre avec le statut **`executee`** (code `b45b2333c7f8e03a`) — **jamais `evaluee`**, référence courante **aucune**. Aucun échec d'exécution. Le sous-fil « faire tourner le prototype » est donc **CLOS** : non par un échec, mais parce que **le protocole p001 ne publie pas ce que la question demande**.
- **(239)** **La cause est un fait d'ARTEFACT, pas un défaut de la candidate** : p001 ne déclare que **quatre métriques scalaires**, `seeds [0,1,2]`, **sans dimension graine ni capacité, sans matrice tâche×tâche**.
- **(239)** **« Facteur inerte » n'est pas prononçable** : la vivacité du paramètre `capacite` (I6) n'est **pas testable** — aucune `_candidat.py` relisible.
- **(239)** **`retention` = 1.0 ne veut pas dire « rien n'a été oublié »** : trois causes restent indiscernables — plafond de tâche, absence réelle d'érosion, ou mesure prise avant la phase d'éviction. La limite déclarée de p001 est un **plafond déclaré, pas une borne démontrée**.
- **(239)** **La clôture se fait sur la clause écrite d'avance** : branche 3 d'I9, donc **pas de quatrième affinage**. L'inférence « contraste non mesurable **par construction** » reste **OUVERTE**.
- **(239)** **La barrière théorie / mécanisme / métaphore tient** : éviction LRU algorithmique ≠ fait d'oubli.
- **(239)** **Rien n'est prouvé par cette session** ; **P1 sans décision** ⇒ **LIVRABLE_HOLD** (blocage de livraison). **0,7361 USD**, **DRIFT_NONE**.

## Ce qu'on a établi en 241 (exécution de p002-v0 : la session qui n'a rien exécuté)

- **(241)** **Une mission d'exécution peut se terminer sans une seule exécution** : cinq tours de débat (t4→t8) ont produit des textes de contrat et **zéro run**. `inventaire_experiences(cycle=425)` est **VIDE**, **aucune soumission consommée** (quota 3/6, corrections 1/2 restent disponibles) alors que le plafond d'exécutions (≤ 10) laissait la place à 2 valeurs + 2 témoins. **Un contrat non exécuté ne vaut pas un contrat refusé : il vaut zéro résultat.**
- **(241)** **La décision est rendue et elle est honnête** : **P1 = NON_TESTEE** (vingt-quatre décisions successives, la dernière par la Critique) ; `factual_validation` PASS, `decision_scientifique` PASS (un résultat indéterminé est une décision recevable) ; **LIVRABLE_OK**, **DRIFT_NONE**, aucun incident. **0,9130 USD** (101 appels, 3 recherches web).
- **(241)** **Le facteur `capacite` de la question n'existe dans aucun code exécuté** : p001 relu ce cycle (`hash_runner e4fb211cee5ebe04`, `n_taches=3`, `seeds [0,1,2]`) n'a **aucune notion de capacité** ; le banc 345 (INVALID) appelle `apprendre()` **inconditionnellement** pour les trois tâches. ⇒ L'inférence « à `capacite=2`, `acquisition_t3` est dégénéré » est **RETIRÉE** : elle décrivait un dispositif inexistant.
- **(241)** **Une attestation unique n'atteste pas ce qu'on croit** : la seule voie « non décorative » proposée pour vérifier que la capacité déplace vraiment les motifs stockés — le **delta de longueur de l'état** — est **RÉFUTÉE comme exclusive**. Deux faits de code : **345** se donne sa **propre table** et un `repondre()` local **sans jamais appeler le prototype** (le delta aurait mesuré un banc parallèle) ; **346** **déduplique** ses clés (clé = motif bruité), donc le delta mesure le **retenu**, pas le **demandé**. ⇒ L'attestation doit être **DOUBLE** — motifs **passés** (journalisé) ET motifs **stockés** — et **c'est leur désaccord qui est l'information**.
- **(241)** **Une valeur déclarée n'est pas une vérification** : `etat_vers(proto)` n'atteste qu'un `dict {str: ndarray}` — **aucun compteur de motifs stockés n'est nommé**, **aucune structure `table` n'est attestée**. Une colonne p/N écrite par le script qui produit lui-même la matrice est une **valeur déclarée**, pas une preuve indépendante. La conformité à l'exigence « la capacité change p/N réel » reste donc **exigence de contrat, pas fait vérifié** — inférence laissée **OUVERTE**.
- **(241)** **Un témoin qui partage ses données avec ce qu'il contrôle ne contrôle rien** : comparer la matrice directe à la matrice recalculée **depuis la même série archivée** ne peut pas détecter un générateur de motifs propre au script — les deux chemins partent des mêmes données, **le témoin passe et la violation demeure**. Ce canal est **REJETÉ comme non falsifiant**.
- **(241)** **Un facteur qui ajoute des motifs sans budget d'exemples apparié mesure deux choses à la fois** : `n_motifs_par_tache ∈ {2,8}` sans appariement (compte **et** position des exemples vus) **n'est pas validé en l'état** (R275) ; « population de test constante » reste ambiguë selon que les motifs ajoutés sont dans la même tâche ou non (R268) ⇒ **formulation inadmissible telle quelle dans un contrat**.
- **(241)** **Le fait négatif propre est conservé** : les valeurs d'`acquisition`, `retention`, `generalisation`, `cout` sur le prototype restent **INCONNUES** ; la session ne peut affirmer **ni** que p002-v0 échoue **ni** qu'il réussit — seulement qu'aucun enregistrement n'existe et que les échecs observés sont des défauts d'interface, de référence et de traçabilité.

## Ce qui reste ouvert

- **L'exécution de p002-v0** : **aucune**. Preuve manquante : un run effectif produisant la matrice graine × capacité, les deux témoins, le contraste apparié et le taux de saturation.
- **La conformité I4** (« la capacité change le nombre de motifs stockés ») : **non vérifiée** ; preuve manquante = **deux** métriques (motifs passés journalisés ET motifs stockés mesurés par un canal observable du script), leur désaccord publié.
- **Le canal de traçabilité I3** : celui proposé est **rejeté comme non falsifiant** ; celui esquissé (entrées reconstructibles depuis `etat_vers`, sorties = valeurs de retour de `repondre()` non recalculées) n'a **pas été mis à l'épreuve**.
- **La datation de `retention` par position ordinale (I7)** : exigée, **pas encore inscrite dans un contrat exécuté**.
- **Le statut du contraste nul** : attendu par la docstring (tâche triviale), il ne peut pas être interprété comme inertie du facteur — **asserté, non vérifié par exécution**.
- **La décision P1 de la 239** : aucune rendue au format du gate ⇒ livrable retenu (blocage de forme, historique).
- **Le gel de p002** : contenu des clauses **non arrêté** ; **aucune** clause adossée à une mesure produite.
- **Les valeurs de `motifs_par_tache` / `pas_par_tache` pour p002** : **non tranché**. **L'effet minimal détectable** : ordre de grandeur ~0.08, valeur exacte **non arrêtée**. **Les conditions (a)–(g)** : **aucune** démontrée.
- **La lecture de `eval/runner.py`** : jamais réalisée par retour d'outil ⇒ **HYPOTHÈSE** (seul son hash est connu).
- **Reproduire 341 sous contrôle de β** : NON TESTÉ. **L'effet d'appariement / de position à budget de pas ÉGAL** : NI ÉTABLI NI RÉFUTÉ.
- **L'interaction KV × rejeu** : RÉFUTÉE comme « nulle » par le recalcul par graine de 330 ; **non certifiée** dans un montage propre ; le banc séparant les trois mécanismes : NON TESTÉ.
- **Couverture des preuves** : **94** expériences valides non relues ni écartées en 241, **aucune relue** ; cycle 425 vide.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 115 que c'est l'échelle du bloc qui compte ; la 149 qu'un banc validé, complet, exécuté peut rendre des écarts muets ; la 191 qu'il faut tester la métrique dérivée, pas le contrat ; la 196 qu'en relisant **par graine** les primaires vivent ; la 199 que la clôture honnête se fait sur un résultat négatif propre ; la 201 qu'**écrire un témoin dans le fichier n'est pas l'exécuter** ; la 207 qu'un contrôle qui passe **n'est pas** un résultat ; la 213 que zéro sur toutes les cellules est une **définition**.

La 218 a ajouté trois leçons de **désignation** ; la 219, trois leçons d'**attestabilité** ; la 221, quatre leçons sur la **conclusion** ; la 223, trois leçons sur la **mesure conjointe** ; la 224, trois leçons de **désignation** ; la 226, trois leçons de **bilan** ; la 228, quatre leçons de **bilan par graine** ; la 231, quatre leçons de **méta-évaluation** ; la 232, quatre leçons de **stratégie**.

La 233 a ajouté quatre leçons de **désignation outillée** ; la 234, quatre leçons de **rédaction de protocole** ; la 235, quatre leçons d'**instrumentation de la mesure** ; la 237, quatre leçons de **câblage et d'identifiance** ; la 238, quatre leçons de **désignation sous contrainte de canal**.

La 239 ajoute quatre leçons d'**exécution sous protocole insuffisant** : (1) **un statut `executee` n'est pas un résultat** ; (2) **une clôture de sous-fil peut être un fait sur le PROTOCOLE, pas sur l'hypothèse** ; (3) **« inerte » exige la vivacité du facteur établie** ; (4) **un plafond déclaré n'est pas une borne démontrée**.

La 241 ajoute quatre leçons d'**attestation** : (1) **une mission d'exécution qui ne consomme pas son quota rend zéro résultat, pas un résultat négatif** — la décision honnête est alors **NON_TESTEE** ; (2) **une attestation unique est suspecte** — quand deux faits de code montrent qu'un même indicateur peut mesurer le retenu au lieu du demandé, ou l'état d'un banc parallèle au lieu du prototype, il faut **deux mesures dont le désaccord est l'information** ; (3) **une valeur écrite par le producteur n'est pas une vérification** — un p/N déclaré par le script qui produit la matrice ne prouve rien sur les motifs réellement stockés ; (4) **un témoin qui recalcule depuis les mêmes données ne peut pas détecter une fabrication en amont** — il faut une source indépendante, sans quoi le témoin passe et la violation demeure.

## Notes de vérification

Repères : 084 (240 VALID) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114/115/117 (266/268/270-271 VALID) ; 126 (278) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (2×2 CLOS) ; 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 206 (331) ; 207 (332) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341).

**225** : banc **342** VALID ; P1 = SOUTENUE ; 2,241 USD. **226** : désignation pure ; 1,0935 USD. **227** : relecture de **343** ; fil rejeu/β/position **CLOS sur fait lu** ; 1,4965 USD. **228** : désignation pure ; recalcul par graine de 330 ; **proposition 229 NON PRODUITE** ; 1,5460 USD. **231** : méta-évaluation ; **P1 SANS DÉCISION** ⇒ LIVRABLE_HOLD ; 1,8352 USD. **232** : stratégie étape 3 ; 1,5390 USD. **233** : désignation + proposition 234 ; LIVRABLE_OK ; 0,9421 USD. **234** : rédaction de p002, quota 0/6 ; **p002 NON GELÉ** ; 0,5333 USD. **235** : LIVRABLE_HOLD ; 0,7552 USD. **236** : registre des versions **VIDE** ; LIVRABLE_REJECTED. **237** : deux bancs **INVALID à 0 enregistrement** ; **P1 = NON-CONCLUANTE** ; **LIVRABLE_OK**, **DRIFT_NONE** ; **0,7486 USD**. **238** : désignation, quota 0 ; **P1 = SOUTENUE** ; **LIVRABLE_HOLD** (`inference_validation`) ; **0,7451 USD**. **239** : registre : **v001 `executee` (237), v002 `executee` (239, `b45b2333c7f8e03a`)**, **aucune `evaluee`**, référence courante **aucune** ; `inventaire_experiences(cycle=425)` **vide** ; **sous-fil prototype CLOS** (branche 3 d'I9) ; **P1 sans décision** ⇒ **LIVRABLE_HOLD** ; **0,7361 USD** ; couverture : **94 valides non relues, aucune relue**. **240** : proposition 241 ; **P1 = SOUTENUE** ; LIVRABLE_HOLD (`inf-2-Critique-1` ouverte) ; **0,5207 USD**. **241** : **zéro soumission**, **zéro expérience** (cycle 425 vide), **P1 = NON_TESTEE**, **LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; **0,9130 USD** (101 appels, 3 recherches web, 0 échec) ; couverture : **94 valides non relues, aucune relue** ; inférences statuées : une réfutée (exclusivité du delta d'état), une retirée (contraste à `capacite=2`), une laissée ouverte (conformité I4 lisible dans les artefacts).
