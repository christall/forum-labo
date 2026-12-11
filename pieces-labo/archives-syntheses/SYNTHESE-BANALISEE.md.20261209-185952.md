# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de stratégie ou de rédaction**. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211, 219, 221, 223, 225 et 237 (deux tentatives, toutes deux invalides). La 147 n'a laissé aucune expérience valide : NON TESTÉE. La **239** a exécuté une candidate sous p001. La **241** devait exécuter p002-v0 : **elle n'a rien exécuté**. La **244** est une **désignation** : elle ne mesure rien.

Repères récents : 221 (banc 340) ; 223 (341) ; 225 (342) ; 226 (bilan) ; 227 (relecture de 343) ; 228 (désignation, proposition 229 non livrée) ; 231 (méta-évaluation) ; 232 (stratégie) ; 233 (proposition 234) ; 234 (p002 NON gelé) ; 235 (HOLD) ; 236 (audit de 344) ; 237 (deux bancs invalides) ; 238 (désignation) ; 239 (v002 `executee`, sous-fil prototype **CLOS**) ; 240 (proposition 241) ; 241 (p002-v0 : **zéro exécution**, **P1 NON_TESTEE**) ; **244** (désignation, **proposition 245 SOUTENUE**, LIVRABLE_OK).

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
- **(232)** **La feuille de route est produite** ⇒ P1 SOUTENUE ; `memoire-test` a un **protocole versionné p001** (quatre métriques, `seeds [0,1,2]`, `hash_runner` e4fb211cee5ebe04, promotion pareto) ; **« la puissance doit être calculée avant exécution » RÉFUTÉ comme critère** (p001 n'a aucune dispersion) ; `retention` de p001 est **ABSOLUE** ; **les exigences doivent descendre au niveau INSTRUMENT** (344, compteur mort auto-certifié ; R268 : seul le **texte du contrat** protège) ; **un contraste apparié en graine peut ne rien localiser** (344 : deux primaires bit-identiques, `retention_A_apres_3` diffère de −2,08371).
- **(233)** Proposition 234 écrite et autonome, P1 SOUTENUE, LIVRABLE_OK ; **le défaut de p001 est un fait de PROTOCOLE** (pas de moment, pas de delta, `cout` = compteur) ; **le novelty-check situe l'apport au lieu de le revendiquer** ; **une inférence peut être retirée plutôt que laissée ouverte** ; deux sources écartées (Pengxiang Wang 404, Prototype Recalls 403).
- **(234)** **p002 n'est PAS gelé** : aucune matière pour les six clauses I5, geler aurait produit un **formulaire vide** (R268) ; **un défaut de protocole se lit dans le protocole** (moment **non représentable**) ; **un identifiant n'est pas une lecture** (`hash_runner` ≠ contenu du runner) ; trois clauses réfutées par les faits du protocole ; **ajouter une règle de plus n'est pas progresser**.
- **(235)** P1 SOUTENUE, HOLD sur **une seule** inférence ; **« les bras de 344 ne diffèrent pas » RÉFUTÉ** (différence par graine) ⇒ diagnostic correct : **les métriques décisives ne sont pas celles qui bougent** ; **remède formalisé** : triplet (nom, moment, dépendance attendue) + **contrôle de non-égalité** ⇒ NON IDENTIFIANTE ; **344 n'est pas une exécution de p001** ; le **SENS** « mémoire associative à seuil de charge » est **TRANCHÉ** (AGP 1985, ≈ 0,138·N) ; **une inférence non résolue suffit à retenir le livrable**.
- **(236/237)** Registre des versions **VIDE** ; deux bancs **tous deux invalides** (345 : `--bras` et `--bruit_test_bits` jamais lus ; 346 : `identifiant_<m>`/`n_graines_discordantes_<m>` jamais mesurées) ⇒ **P1 NON-CONCLUANTE** ; **une bit-égalité entre niveaux n'est pas une preuve que la métrique est morte — c'est d'abord un défaut de câblage** ; **le contrôle de non-égalité binaire est insuffisant** (inerte / saturée / résolution insuffisante + traçabilité facteur→métrique) ; **l'identifiance s'évalue sur la GRILLE COMPLÈTE** ; **les clauses de p002 sont CRÉATRICES** ; un fait faux corrigé en séance (`courbe_retention_pos2` = `None`) ; **p002 toujours pas gelé**.
- **(238)** P1 SOUTENUE, proposition 239 autonome, HOLD sur une inférence ; **le canal d'exécution est un fait de CONTRAT** (seul `code.py` modifiable, le runner seule source de vérité, aucun point d'écriture de métriques) ; **une candidate peut être réfutée par son propre critère de soutien** ; **« la difficulté réelle est procédurale » n'est PAS prouvée** ; **le novelty-check situe, il n'autorise pas** ; la couverture des preuves reste **nulle** (94 non relues, cinq statuts périmés).

## Ce qu'on a établi en 239 (exécution sous p001 : la candidate à table bornée)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- **(239)** **La candidate a été soumise, le runner a exécuté, et il n'y a rien à lire** : **v002** au registre au statut **`executee`** (code `b45b2333c7f8e03a`), **jamais `evaluee`**, référence courante **aucune**, aucun échec. Le sous-fil « faire tourner le prototype » est **CLOS** non par un échec, mais parce que **p001 ne publie pas ce que la question demande**.
- **(239)** **La cause est un fait d'ARTEFACT** : p001 ne déclare que **quatre métriques scalaires**, `seeds [0,1,2]`, **sans dimension graine ni capacité, sans matrice tâche×tâche**.
- **(239)** **« Facteur inerte » n'est pas prononçable** (vivacité de `capacite` non testable, aucune `_candidat.py` relisible) ; **`retention` = 1.0 ne veut pas dire « rien n'a été oublié »** (trois causes indiscernables) ; la limite déclarée de p001 est un **plafond déclaré, pas une borne démontrée**.
- **(239)** **La clôture se fait sur la clause écrite d'avance** (branche 3 d'I9) ⇒ **pas de quatrième affinage** ; **la barrière théorie / mécanisme / métaphore tient** (éviction LRU ≠ fait d'oubli) ; **P1 sans décision ⇒ LIVRABLE_HOLD**.

## Ce qu'on a établi en 241 (exécution de p002-v0 : la session qui n'a rien exécuté)

- **(241)** **Une mission d'exécution peut se terminer sans une seule exécution** : cinq tours de contrats, **zéro run**, cycle 425 **VIDE**, aucune soumission consommée. **Un contrat non exécuté ne vaut pas un contrat refusé : il vaut zéro résultat.**
- **(241)** **La décision est rendue et honnête** : **P1 = NON_TESTEE** ; LIVRABLE_OK, DRIFT_NONE, aucun incident ; 0,9130 USD.
- **(241)** **Le facteur `capacite` n'existe dans aucun code exécuté** ⇒ l'inférence « à `capacite=2`, `acquisition_t3` est dégénéré » est **RETIRÉE**.
- **(241)** **Une attestation unique n'atteste pas ce qu'on croit** : le **delta de longueur de l'état** est **RÉFUTÉ comme exclusif** (345 se donne sa propre table ; 346 déduplique ⇒ le delta mesure le **retenu**, pas le **demandé**) ⇒ attestation **DOUBLE** exigée, **leur désaccord est l'information**.
- **(241)** **Une valeur déclarée n'est pas une vérification** (p/N écrit par le producteur de la matrice) ; **un témoin qui recalcule depuis les mêmes données ne contrôle rien** (canal REJETÉ comme non falsifiant) ; **un facteur qui ajoute des motifs sans budget apparié mesure deux choses à la fois** (R275) ; **le fait négatif propre est conservé** : les valeurs du prototype restent **INCONNUES**.

## Ce qu'on a établi en 244 (désignation : proposition 245)

- **(244)** **La désignation aboutit et la proposition 245 est écrite, complète et autonome** : **P1 = SOUTENUE** (Concepteur, trois décisions, la dernière comptant) ; **LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; **0,9937 USD** (92 appels, 22 recherches web, 0 échec). Le gate valide `final_format`, `active_question_alignment` (ALIGNED), `mission_conflict`, `canonical_model`, `decision_scientifique` et `claims_experimentales` (aucune hypothèse présentée comme confirmée ou réfutée).
- **(244)** **Le novelty-check situe le fil, il ne l'interdit pas** : le **SENS** « une mémoire associative a un seuil de charge » est **déjà tranché** (Amit-Gutfreund-Sompolinsky ≈ 0,138·N ; arXiv:2605.05189 seuils nets ; arXiv:2507.21479 capacité bornée). Ce qui n'est **pas** établi — et que la 245 mesure — est **l'existence locale de ce seuil sur `memoire-test`** (table de paires + éviction LRU) ; la proposition ne revendique donc **pas le sens**.
- **(244)** **Le fil retenu est constructif et prioritaire (I5)** : il porte sur le prototype permanent existant, avec `kv_table` en témoin-plafond, une rétention **par position** selon le nombre de motifs stockés et un **recomptage explicite** des motifs stockés — réponse directe au défaut d'attestation établi en 241.
- **(244)** **Deux réserves sont consignées AVANT lancement** : (a) la phrase de finalité (I5) placée **après** `FIN PROPOSITION` ne serait **pas lancée** ⇒ défaut de conformité à corriger dans le texte de la 245 ; (b) l'option « coût lu via `etat_vers` » **n'est pas attestée** par la documentation relue ⇒ à **conditionner** ou à remplacer par un **recomptage** (R268).
- **(244)** **La session ne mesure rien** : aucun résultat expérimental nouveau, **aucune expérience valide relue** (66 à 344 non relues ni écartées), **un statut périmé** relevé (268 déclaré invalide alors que le registre indique EXPERIMENT_VALID).

## Ce qui reste ouvert

- **L'exécution de p002-v0** : **aucune** ; preuve manquante = un run effectif produisant la matrice graine × capacité, les deux témoins, le contraste apparié et le taux de saturation.
- **Le seuil de charge du prototype** : **jamais mesuré** ; c'est l'objet de la 245, à condition que les deux réserves soient intégrées au texte lancé.
- **La conformité I4** (« la capacité change le nombre de motifs stockés ») : **non vérifiée** ; preuve manquante = **deux** métriques (passés journalisés ET stockés), leur désaccord publié.
- **Le canal de traçabilité I3** : celui proposé est **rejeté comme non falsifiant** ; celui esquissé n'a **pas été mis à l'épreuve**.
- **La datation de `retention` par position ordinale (I7)** : exigée, **pas encore inscrite dans un contrat exécuté**.
- **Le statut du contraste nul** : **asserté, non vérifié par exécution** (plafond, inertie ou renommage restent indiscernables).
- **Le gel de p002** : clauses **non arrêtées**, **aucune** adossée à une mesure produite ; `motifs_par_tache` / `pas_par_tache` **non tranchés** ; MDES ≈ 0.08 (ordre de grandeur seulement) ; conditions (a)–(g) **aucune démontrée**.
- **La lecture de `eval/runner.py`** : jamais réalisée par retour d'outil ⇒ **HYPOTHÈSE** (seul le hash est connu).
- **Reproduire 341 sous contrôle de β** : NON TESTÉ ; **effet d'appariement / de position à budget de pas ÉGAL** : NI ÉTABLI NI RÉFUTÉ.
- **L'interaction KV × rejeu** : RÉFUTÉE comme « nulle » par le recalcul par graine de 330 ; **non certifiée** dans un montage propre ; banc séparant les trois mécanismes : NON TESTÉ.
- **Couverture des preuves** : **94** expériences valides non relues ni écartées en 244, **aucune relue**.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 115 que c'est l'échelle du bloc qui compte ; la 149 qu'un banc validé et exécuté peut rendre des écarts muets ; la 191 qu'il faut tester la métrique dérivée, pas le contrat ; la 196 qu'en relisant **par graine** les primaires vivent ; la 199 que la clôture honnête se fait sur un résultat négatif propre ; la 201 qu'**écrire un témoin dans le fichier n'est pas l'exécuter** ; la 207 qu'un contrôle qui passe **n'est pas** un résultat ; la 213 que zéro sur toutes les cellules est une **définition**.

La 218 a ajouté trois leçons de **désignation** ; la 219, trois leçons d'**attestabilité** ; la 221, quatre leçons sur la **conclusion** ; la 223, trois sur la **mesure conjointe** ; la 224, trois de **désignation** ; la 226, trois de **bilan** ; la 228, quatre de **bilan par graine** ; la 231, quatre de **méta-évaluation** ; la 232, quatre de **stratégie** ; la 233, quatre de **désignation outillée** ; la 234, quatre de **rédaction de protocole** ; la 235, quatre d'**instrumentation de la mesure** ; la 237, quatre de **câblage et d'identifiance** ; la 238, quatre de **désignation sous contrainte de canal**.

La 239 ajoute quatre leçons d'**exécution sous protocole insuffisant** : (1) **un statut `executee` n'est pas un résultat** ; (2) **une clôture de sous-fil peut être un fait sur le PROTOCOLE, pas sur l'hypothèse** ; (3) **« inerte » exige la vivacité du facteur établie** ; (4) **un plafond déclaré n'est pas une borne démontrée**.

La 241 ajoute quatre leçons d'**attestation** : (1) **une mission d'exécution qui ne consomme pas son quota rend zéro résultat, pas un résultat négatif** — la décision honnête est **NON_TESTEE** ; (2) **une attestation unique est suspecte** — il faut **deux mesures dont le désaccord est l'information** ; (3) **une valeur écrite par le producteur n'est pas une vérification** ; (4) **un témoin qui recalcule depuis les mêmes données ne peut pas détecter une fabrication en amont**.

La 244 ajoute quatre leçons de **désignation** : (1) **un novelty-check qui tranche le SENS n'interdit pas le fil — il en déplace la revendication** vers ce qui n'est pas établi (l'existence locale du seuil de charge sur le prototype) ; (2) **une réserve consignée dans le rapport ne protège rien** : le défaut de conformité (phrase de finalité hors des marqueurs) et l'option non attestée (coût via `etat_vers`) doivent être **corrigés dans le texte lancé** (R268) ; (3) **une mission de décision qui n'a rien mesuré doit le dire** — zéro résultat expérimental nouveau, et un statut de registre périmé relevé (268) ; (4) **la couverture des preuves reste nulle** : 94 expériences valides non relues, aucune relue.

## Notes de vérification

Repères : 084 (240 VALID) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114/115/117 (266/268/270-271 VALID) ; 126 (278) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (2×2 CLOS) ; 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 206 (331) ; 207 (332) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341).

**225** : banc **342** VALID ; 2,241 USD. **226** : désignation pure ; 1,0935 USD. **227** : relecture de **343** ; fil rejeu/β/position **CLOS sur fait lu** ; 1,4965 USD. **228** : désignation pure ; recalcul par graine de 330 ; **proposition 229 NON PRODUITE** ; 1,5460 USD. **231** : méta-évaluation ; **P1 SANS DÉCISION** ⇒ HOLD ; 1,8352 USD. **232** : stratégie étape 3 ; 1,5390 USD. **233** : proposition 234 ; LIVRABLE_OK ; 0,9421 USD. **234** : p002 **NON GELÉ** ; 0,5333 USD. **235** : HOLD ; 0,7552 USD. **236** : registre **VIDE** ; LIVRABLE_REJECTED. **237** : deux bancs **INVALID à 0 enregistrement** ; **P1 NON-CONCLUANTE** ; LIVRABLE_OK ; 0,7486 USD. **238** : désignation ; **P1 SOUTENUE** ; HOLD (`inference_validation`) ; 0,7451 USD. **239** : **v001 (237) et v002 (239, `b45b2333c7f8e03a`) `executee`**, aucune `evaluee`, référence courante **aucune** ; cycle 425 **vide** ; **sous-fil prototype CLOS** ; **P1 sans décision** ⇒ HOLD ; 0,7361 USD ; 94 valides non relues. **240** : proposition 241 ; **P1 SOUTENUE** ; HOLD (`inf-2-Critique-1`) ; 0,5207 USD. **241** : **zéro soumission**, **zéro expérience**, **P1 NON_TESTEE**, LIVRABLE_OK, DRIFT_NONE ; 0,9130 USD ; inférences : une réfutée (delta d'état), une retirée (`capacite=2`), une ouverte (conformité I4 lisible). **242** : proposition 243 ; **P1 SOUTENUE** ; HOLD (`infi-8-livrable-1`) ; 0,6779 USD. **244** : proposition 245 ; **P1 SOUTENUE** (trois décisions) ; **LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; 0,9937 USD (92 appels, 22 recherches web, 0 échec) ; **aucune expérience relue**, 94 non relues, un statut périmé (268) ; deux réserves consignées avant lancement (phrase de finalité hors marqueurs ; coût via `etat_vers` non attesté).
