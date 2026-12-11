# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de stratégie ou de rédaction**. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211, **219**, **221**, **223** et **225**. La 147 n'a laissé aucune expérience valide : NON TESTÉE.

La **221** a exécuté le banc trois tâches / trois bras de politique de tampon (**expérience 340**) ; **P1 = NON-CONCLUANTE**. La **223** a exécuté le banc des **deux dimensions dans la même exécution** (**341**) ; **P1 = NON-CONCLUANTE**. La **225** a exécuté **342** ; la **226** en a fait le bilan ; la **227** a relu **343**. La **228** fut une désignation pure : **proposition 229 non livrée**, **P1 = NON-CONCLUANTE**. La **231** fut la **méta-évaluation contradictoire de l'étape** : **LIVRABLE_HOLD** faute de décision P1 au format canonique.

La **232** fut la **stratégie de l'étape 3** (quota 0, aucun banc) : **P1 = SOUTENUE** ; gate **LIVRABLE_HOLD** sur `inference_validation` seul. La **233** fut la **désignation de la suite** : bilan, novelty-check sourcé (15 recherches web) et **proposition 234** ; **P1 = SOUTENUE**, **LIVRABLE_OK**, 0,9421 USD.

La **234** devait **rédiger et geler le protocole p002** de `memoire-test` (quota **0/6 consommé**, **aucun banc**). Elle a produit le **format** des clauses et établi les **faits de protocole**, mais **p002 n'a pas été gelé** ; **P1 = SOUTENUE**, **LIVRABLE_OK**, 0,5333 USD.

La **235** fut la **désignation de la suite par novelty-check** (quota 0, aucun banc) : **proposition 236** produite, **P1 = SOUTENUE** (12 décisions), mais gate **LIVRABLE_HOLD** sur **une** inférence non résolue d'impact opérationnel ; 0,7552 USD.

## Ce qu'on a établi

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La mémoire externe protège la sortie, pas les poids** ; le contenu de la table compte ; le banc historique ne peut pas tester le rejeu dans les poids.
- **Le rejeu contingent à norme égale bat le non contingent** (exp. 228), le bras gelé servant de plancher.
- **Les projecteurs sur les poids n'ont pas d'avantage spécifique** ; la loi de mise à jour a été abandonnée ; un coefficient de plasticité appris ne bat pas un réglage fixe à effort égal.
- **Le « contenu nul » n'est pas neuf (077)** : établi dès 1995 et plus faible que le rejeu sur vraies données.
- **(081/084/090/096)** Un banc peut être incapable par construction ; un delta mal ancré ne mesure pas ce qu'il annonce ; trois métriques mentent.
- **(087→103)** La littérature a tranché le SENS de l'oubli mais **aucune source** ne mesure un profil d'érosion fonctionnelle par bloc à dose appariée.
- **(114/115/117)** La sonde fonctionnelle rend un résultat NÉGATIF propre ; **c'est l'échelle du bloc qui organise la perte** ; un design peut **supposer** ce qu'il prétend tester.
- **(121/122/123/126/128/129)** Toute indirection de nommage casse la validation ; un statut VALID n'atteste pas que la métrique décisive a été confrontée ; le testing métamorphique n'est pas neuf.
- **(139/146/147/148/149/150)** Le fil de granularité est clos faute d'expérience valide ; **un banc VALID peut avoir des chiffres qui ne veulent rien dire**.
- **(151/152/167/183/184/188)** Un format de décision est un verrou ; le banc 2×2 a tourné et **n'a rien mesuré** ; trois missions sans verdict tranché ⇒ montage **CLOS**.
- **(190/191/192/194)** Le plan 320 est déséquilibré ; la métrique d'interaction de 324 est morte ; 325 injecte un **oracle** de A et 326 gèle la table.
- **(196/197/198/199)** En relisant **par graine**, les primaires vivent ; l'interaction rejeu × SI **est estimée** ; le fil est **DÉCLARÉ CLOS** sur un résultat négatif propre.
- **(201/202/203)** Le banc KV × rejeu a tourné (330) et les primaires vivent ⇒ **aucun bénéfice net revendicable** ; banc INVALIDE_METHODOLOGIQUEMENT. `diff_simple` est une **simple différence** ; l'artefact publie **ONZE clés**.
- **(206/207/208)** Le facteur masque de 331 est un **gel total** ; la perturbation des poids à dose contrôlée a un effet non nul mais hétérogène, **signe non certifié**.
- **(209/210/211)** `I_kr` = **+0,0104** (10/16, IC (−0,0126 ; 0,0327)) ⇒ NON CONCLUANTE, borne ≲ 0,05 ; `I_s` **est exactement** B − A ; l'effet simple du SI sans rejeu vaut **+0,0020** (12/16) ⇒ **pas établi**, fil SI **clos comme NON TRANCHABLE sur P=17**.
- **(213)** Dans 335, `retention_pos3` vaut **0 exactement sur 32/32 cellules** : mesurer la rétention à un moment unique la rend confondue avec la récence.
- **(218/219)** Le rejeu de 335 n'est pas une substitution de pas ; 337 produit un budget substitué **attestable** mais reste EXPERIMENT_INVALID.
- **(221)** Le classement « tampon équilibré > déséquilibré » **n'est ni reproduit ni inversé de façon certifiée** : IC excluant zéro mais **du côté déséquilibré**, 12/16, dispersion **1,787 ×**. **Un `EXPERIMENT_VALID` n'est pas une garantie de résultat.**
- **(223)** **d_ret certifié** : 0,3507, dispersion 0,459. **d_acq NON certifié** : 0,0913 mais 14/16 et dispersion **1,022 > 0,5**. L'échec de dispersion **survit à trois échelles** ; le confondant est **publié, pas contrôlé**.
- **(224)** Désignation pure, **aucun fait expérimental nouveau**. **Une réserve dans le rapport ne protège rien**.
- **(226)** **Le contraste central de 342 est DOUBLEMENT inexploitable** : le bras `rejeu_apparie` reçoit **50 pas de gradient de moins** et sa dispersion vaut **1,459 ×** ⇒ **le nombre de graines se fixe a priori sur la dispersion observée** (32, pas 16).
- **(228)** **Un résultat de moyenne peut contredire le résultat par graine** : sur 330, I_old = **+1,1596** (16/16) et I_new = **−0,1960** (16/16) ⇒ **« aucune interaction KV × rejeu » est RÉFUTÉ**. **Un contraste mesuré après la fin de la phase est CUMULATIF** (R277).

## Ce qu'on a établi en 231 (méta-évaluation de l'étape)

- **(231)** **Une étape close n'est pas une hypothèse tranchée** : **0 composition tranchée sur 3 questions** malgré **94 EXPERIMENT_VALID**. Clôture **stratégique** (opérateur, 09/12/2026). **La réorientation n'est pas un acquis** : la présenter comme « suite naturelle » est **RÉFUTÉ** — c'est une **décision de réallocation fondée sur un échec de rendement**.
- **(231)** **L'inventaire expérimental n'est pas une preuve de présence** : sur **339**, `lire_resultats` ne contient **aucune MSE** alors que l'inventaire les liste ; un outil qui **échoue** n'est pas une preuve d'absence. **Ampleur non mesurée**.
- **(231)** **Le défaut d'écriture précède le nommage** (337, 338, 339) ; **un intervalle étroit ne garantit pas une portée structurelle** (corr 0,9997 sur 340) ; **un classement établi n'est pas une attribution** ; **les statuts « invalide » prononcés au fil des tours sont périmés** (23 occurrences contre le registre). **P1 SANS DÉCISION ⇒ LIVRABLE_HOLD**.

## Ce qu'on a établi en 232 (stratégie de l'étape 3)

- **(232)** **La feuille de route est produite et tenue pour complète** ⇒ **P1 : SOUTENUE** ; gate bloqué sur une inférence non résolue ⇒ **LIVRABLE_HOLD**, 1,5390 USD.
- **(232)** **Le support existe et se lit** : `memoire-test` a un **protocole versionné p001** — quatre métriques à direction et seuil relatif, `seeds` [0,1,2], `hash_runner` e4fb211cee5ebe04, **promotion pareto** ; 3 tâches, 4 motifs par tâche, 2 bits de bruit, 3 pas par tâche.
- **(232)** **« La puissance doit être calculée avant exécution » est RÉFUTÉ comme critère** : p001 n'a **aucune dispersion à pré-enregistrer** ; la dispersion se calcule **dans le régime** et se publie comme diagnostic.
- **(232)** **Un mot ambigu doit être tranché avant d'être chiffré** : `retention` de p001 est **ABSOLUE** ⇒ à déclarer formellement pour p002. **L'absence de marqueur de phase n'empêche pas** de distinguer « déjà appris » de « nouveau » — il reste à **écrire** le découpage.
- **(232)** **Les exigences doivent descendre au niveau INSTRUMENT** : **344 en fournit le contre-exemple exécuté** — `n_pas_qui_modifient_W` = `n_pas_comptes` = **200 sur 64 enregistrements** : **compteur mort auto-certifié**. R268 : seul le **texte du contrat** protège.
- **(232)** **« Rétention » et « apprentissage » sont deux grandeurs et l'artefact n'en publie qu'une** : écart MSE après C − après A = **+33,564** (rejeu) et **+35,648** (sans rejeu), contraste apparié **−2,084** (32/32 négatifs) ; ratio ≈ **1,98–2,10** ⇒ **les deux bras prédisent ~2× pire que zéro**.
- **(232)** **Un contraste peut être parfaitement apparié en graine et ne rien localiser** : sur 344, `mse_A_apres_A` et `mse_C_pas1` **BIT-IDENTIQUES** entre bras alors que `retention_A_apres_3` diffère de **−2,08371**.

## Ce qu'on a établi en 233 (désignation de la suite)

- **(233)** **La suite est désignée et la proposition 234 est écrite, complète et autonome** : **P1 = SOUTENUE** (onze décisions) ; **LIVRABLE_OK**, douze contrôles PASS, **DRIFT_NONE**, aucun incident ; **0,9421 USD**.
- **(233)** **Le défaut de p001 est un fait de PROTOCOLE, pas de littérature ni de runner** : absence de champ de moment, absence de delta, `cout` = **compteur**. **p001 ne « corrige » pas un moment mal placé — il n'en a aucun** : la 234 **crée** la déclaration absente.
- **(233)** **Le novelty-check situe l'apport au lieu de le revendiquer** : le banc hebbien (Springer) et le banc public sfp (agrégation par **moyenne harmonique**, pour qu'une méthode « ne rien faire » ne puisse pas bien scorer) montrent que la compétence visée n'est pas neuve ; un protocole **agnostique au mécanisme** (arXiv:2607.07847) rend comparables mises à jour par prompt, par poids et par architecture.
- **(233)** **Trois statuts de sources, et deux écartées** : Pengxiang Wang **[URL_INVALIDE 404]**, Prototype Recalls **[URL_NON_CONFIRMEE 403]**. **Une inférence peut être retirée plutôt que laissée ouverte** (inf-8-Critique-1, retirée par son auteur).

## Ce qu'on a établi en 234 (rédaction du protocole p002)

- **(234)** **Le protocole p002 n'est PAS gelé** : le **format** et les **faits** sont établis, mais **aucune matière** pour les six clauses I5 ; geler en l'état aurait produit un **formulaire vide** (R268). **0/6 soumissions, aucune expérience au cycle**.
- **(234)** **Un défaut de protocole se lit dans le protocole** : p001 décrit des paramètres mais **aucune structure de phase** ⇒ statut « moment **non représentable** ».
- **(234)** **Un identifiant n'est pas une lecture** : `hash_runner` ne dit rien du contenu de `eval/runner.py` ; **un bonus conditionnel non réalisé se déclare reporté, pas acquis**.
- **(234)** **Trois clauses proposées ont été réfutées par les faits du protocole** : `retention_final` comme transfert (rétention déguisée sous `n_taches=3`) ; témoin posé sur `retention_pos3` (tâche **courante**, erreur visée par R277) ; dispersion de R273 comme pré-enregistrement sur 3 graines appariées (cousine de R274).
- **(234)** **Ajouter une règle de plus n'est pas progresser** : la neuvième méta-règle a été **retirée volontairement** par ses deux auteurs ⇒ acquis, pas lacune. **Un désaccord argumenté n'est pas un désaccord tranché** : sur I5(b), (e), (f), la rédaction corrigée n'existe pas.

## Ce qu'on a établi en 235 (désignation de la suite par novelty-check)

- **(235)** **La désignation aboutit et la proposition 236 est écrite, complète et autonome** : **P1 = SOUTENUE** (12 décisions, la dernière par la Critique) ; mais **FINAL_GATE LIVRABLE_HOLD** sur **une seule** inférence non résolue (`infi-8-livrable-1`, impact **OPERATIONNEL**) — onze autres contrôles PASS, **DRIFT_NONE**, aucun incident ; **0,7552 USD** (82 appels modèles, 8 recherches web, 0 échec).
- **(235)** **« Les bras de 344 ne diffèrent pas » est RÉFUTÉ** : `retention_A_apres_3` diffère **par graine** (graine 0 : 33,680822 vs 36,212129 ; graine 25 : 29,519892 vs 31,238046). Le diagnostic correct n'est pas « pas de séparation » mais **« les métriques décisives ne sont pas celles qui bougent »**.
- **(235)** **Deux métriques primaires de 344 sont bit-identiques entre bras** : `mse_A_apres_A` (0,030841 sur les deux bras à la graine 0) et `mse_C_pas1` (41,377157 sur les deux bras) — **identiques graine par graine** (0…25 lues) ⇒ elles **ne peuvent porter aucune conclusion, ni dans un sens ni dans l'autre**. Le mécanisme est un **défaut de moment** : la mesure est prise avant que le facteur puisse agir.
- **(235)** **Le remède est formalisé et entre dans le contrat** : toute métrique décisive s'écrit comme un **triplet (nom, moment, dépendance attendue au facteur)**, et un **contrôle de non-égalité** déclare **NON IDENTIFIANTE** toute métrique bit-identique entre bras. Intégré à la proposition 236 (I3c et I5).
- **(235)** **344 n'est pas une exécution de p001** : p001 déclare `seeds [0,1,2]` (3 graines) alors que 344 publie des graines 0…31 ⇒ 344 est citable comme **fait de non-identifiance de métriques**, **jamais** comme « résultat sous p001 ». Sa grille de graines ne doit pas être héritée silencieusement.
- **(235)** **Le novelty-check de la 235 est un bornage, pas une preuve** : **8 recherches web, toutes [URL_OK], aucune lue** — donc aucune source [SOURCE_LUE] ni [CLAIM_SUPPORTE], et **aucune revendication factuelle au nom d'une source** (conforme à I2). Ce qu'il établit : le **SENS** « une mémoire associative récupère des motifs bruités jusqu'à un seuil de charge » est **TRANCHÉ** par la littérature (Amit-Gutfreund-Sompolinsky 1985 ; capacité ≈ 0,138·N) ⇒ **non reproposable comme question** ; le **moment et la forme des métriques** d'apprentissage continu sont un **standard publié** (GEM 2017, Avalanche, Diaz-Rodriguez et al.) ⇒ la clause de moment de p002 **reprend** un standard, elle ne l'invente pas. Restent **ouverts** : notre régime (16 bits, 3 tâches, 4 motifs/tâche, bruit 2 bits) et la comparaison aux baselines.
- **(235)** **Une inférence non résolue suffit à retenir le livrable** : l'échec consigné (`calculer` sur 344 rend `lignes()` vide ⇒ recalcul sur valeurs **recopiées** de la fenêtre lue) reste **sans résolution** ; le gate le qualifie d'**opérationnel** et retient la session, alors que la proposition est SOUTENUE.

## Ce qui reste ouvert

- **Le gel de p002** : contenu des six clauses **non arrêté** ; la rédaction corrigée (I5(b), (e), (f) confrontées à `n_taches=3` et `seeds=[0,1,2]`) **n'existe pas**.
- **La lecture de `eval/runner.py`** : jamais réalisée par retour d'outil ; toute affirmation sur son comportement reste une **HYPOTHÈSE**.
- **La mesure `kv_table` vs `rejeu` sous p001** : **reportée sans échéance**.
- **Le triplet (nom, moment, dépendance) et le contrôle de non-égalité** : **écrits au contrat** dans la proposition 236, **non encore exécutés** — aucune expérience ne les a éprouvés.
- **L'échec de `calculer` sur 344** : non résolu (seule inférence ouverte du gate 235).
- **Les conditions opposables de p002** : clause d'identification du facteur (témoin par graine sur `pos1`/`pos2`), déclaration formelle de `retention` (absolue ou type BWT), écriture du découpage des tâches, déclaration du moment d'évaluation — **déclarées**, non **exécutées**.
- **Reproduire 341 sous contrôle de β** : NON TESTÉ. **L'effet d'appariement / de position à budget de pas ÉGAL** : NI ÉTABLI NI RÉFUTÉ.
- **L'interaction KV × rejeu** : RÉFUTÉE comme « nulle » par le recalcul par graine de 330 ; **non certifiée** dans un montage propre ; le banc séparant les trois mécanismes : NON TESTÉ.
- **L'attribution du classement éq < dés < aucun** : fait établi, mécanisme NON isolé. **La mesure conjointe rétention / acquisition** : rétention certifiée, acquisition **non**.
- **La fermeture du chantier 201** : clôture sans contrôle sur l'écriture effective des métriques ? Preuve manquante. **L'ampleur de la non-fiabilité de l'inventaire** : NON MESURÉE.
- **Couverture des preuves** : **94** expériences valides non relues ni écartées en 235 (66 à 344), **aucune** écartée avec motif ; incohérence de vocabulaire récurrente sur les statuts.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 115 que c'est l'échelle du bloc qui compte ; la 149 qu'un banc validé, complet, exécuté peut rendre des écarts muets ; la 191 qu'il faut tester la métrique dérivée, pas le contrat ; la 196 qu'en relisant **par graine** les primaires vivent ; la 199 que la clôture honnête se fait sur un résultat négatif propre ; la 201 qu'**écrire un témoin dans le fichier n'est pas l'exécuter** ; la 207 qu'un contrôle qui passe **n'est pas** un résultat ; la 213 que zéro sur toutes les cellules est une **définition**.

La 218 a ajouté trois leçons de **désignation** ; la 219, trois leçons d'**attestabilité** ; la 221, quatre leçons sur la **conclusion** ; la 223, trois leçons sur la **mesure conjointe** ; la 224, trois leçons de **désignation** ; la 226, trois leçons de **bilan** ; la 228, quatre leçons de **bilan par graine** ; la 231, quatre leçons de **méta-évaluation** ; la 232, quatre leçons de **stratégie**.

La 233 a ajouté quatre leçons de **désignation outillée** : (1) **un défaut de protocole se lit dans le protocole** ; (2) **une déclaration absente ne se corrige pas, elle se crée** ; (3) **le novelty-check situe l'apport, il ne l'autorise pas** ; (4) **une inférence devenue sans objet se retire explicitement**.

La 234 ajoute quatre leçons de **rédaction de protocole** : (1) **un méta-format n'est pas un protocole** ; (2) **une clause se vérifie contre les faits du protocole, pas contre son élégance** ; (3) **un identifiant n'est pas une lecture** ; (4) **un bonus conditionnel non réalisé se déclare reporté**.

La 235 ajoute quatre leçons d'**instrumentation de la mesure** : (1) **une égalité exacte entre bras n'est pas un effet nul** — c'est une mesure prise à un moment où le facteur n'agit pas, donc une métrique **non identifiante** ; (2) **une métrique décisive se déclare en triplet (nom, moment, dépendance attendue)** — sans le moment, le contrat ne peut pas détecter l'angle mort ; (3) **un résultat ne s'hérite pas d'une expérience d'un autre protocole** — 344 (32 graines) n'est pas p001 (3 graines) ; (4) **un novelty-check en [URL_OK] borne la question, il ne prouve rien** — et un SENS déjà tranché par la littérature ne se repropose pas, seul notre régime reste ouvert.

## Notes de vérification

Voir la synthèse technique et le dossier de preuves pour le détail des chiffres. Repères : 084 (240 VALID) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114/115/117 (266/268/270-271 VALID) ; 126 (278) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (2×2 CLOS) ; 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 206 (331) ; 207 (332) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341) ; 224.

**225** : banc **342** exécuté (`experiences_labo/dev-20261209-080739-838133/sortie`, EXPERIMENT_VALID, **96 enregistrements = 32 graines × 3 bras**) ; P1 = SOUTENUE ; LIVRABLE_HOLD ; 2,241 USD.

**226** : désignation pure, **quota 0**, **aucune expérience nouvelle**, `couverture_preuves` = N_A (90 valides non relues, 66 à 340) ; relevés sur 342 : `n_pas_gradient_total` 200/150/150, `n_exemples_totaux_vus` 200/150/150, `n_pas_tache_courante` 150/100/150, `n_exemples_reinjectes` 50/50/0 ; `rejeu_apparie − rejeu` = **−0,2198** (sd 0,3208, dispersion 1,459) ; `rejeu − sans_rejeu` = **−0,1542** (dispersion 2,305) ; **P1 = SOUTENUE** ; **LIVRABLE_HOLD** ; 1,0935 USD.

**227** : relecture du banc **343** (224 enregistrements, fenêtre 60/224) ; `n_pas_gradient_total` = 200 partout mais `beta_effectif` = 0,050000 sur `beta_rejeu=0.0` ⇒ égalité du travail d'apprentissage **RÉFUTÉE** (R276) ; écart inter-bras **CUMULATIF** (R277) ; fil rejeu/β/position **CLOS sur fait lu** ; **P1 = NON-CONCLUANTE** ; 1,4965 USD.

**228** : désignation pure, **quota 0**, **18 recherches web** ; recalcul **par graine** de 330 : I_old = +1,1596 (16/16), I_new = −0,1960 (16/16) ; **P1 = NON-CONCLUANTE** ; **proposition 229 NON PRODUITE** ; **LIVRABLE_HOLD** ; 1,5460 USD.

**231** : **méta-évaluation contradictoire de l'étape**, **quota 0**, **aucun banc** ; **94 valides non relues (66 à 344)** ; **23 STATUTS PÉRIMÉS** ; **P1 SANS DÉCISION** ⇒ **LIVRABLE_HOLD** ; 1,8352 USD.

**232** : **stratégie de l'étape 3**, **quota 0**, **aucun banc** ; `couverture_preuves` = N_A (66 valides non relues ; 344 relue) ; **9 recherches web**, 153 appels modèles ; **P1 = SOUTENUE** (16 décisions) ; **LIVRABLE_HOLD** ; **1,5390 USD**.

**233** : **désignation de la suite et proposition 234**, **quota 0**, **aucun banc** ; `couverture_preuves` = N_A (94 valides non relues, 66 à 344) ; **15 recherches web**, 92 appels modèles, **0 échec** ; **P1 = SOUTENUE** ; **LIVRABLE_OK**, **DRIFT_NONE** ; **0,9421 USD**. Faits lus : `lire_prototype(memoire-test)` — p001 **sans** phase déclarée, **sans** champ de moment, **sans** delta, `cout` = compteur ; registre append-only **vide**.

**234** : **rédaction du protocole p002**, **quota 0/6 consommé**, **aucun banc**, **aucune expérience au cycle**, **0 recherche web** ; `couverture_preuves` = N_A (94 valides non relues, 66 à 344) ; **P1 = SOUTENUE** (24 décisions) ; **LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; **0,5333 USD**. **p002 NON GELÉ**.

**235** : **désignation de la suite par novelty-check**, **quota 0**, **aucun banc**, **aucune hypothèse nouvelle**, **aucune soumission** ; `couverture_preuves` = N_A (94 valides non relues ni écartées, 66 à 344 ; **aucune** relue) ; **8 recherches web**, 82 appels modèles, **0 échec** ; **P1 = SOUTENUE** (12 décisions, dernière par la Critique) ; **FINAL_GATE LIVRABLE_HOLD** sur `inference_validation` SEUL (`infi-8-livrable-1`, OPERATIONAL), onze autres contrôles PASS, **DRIFT_NONE**, **MODEL_OK × 12**, aucun incident ; **0,7552 USD**. Faits relus : `lire_prototype("memoire-test")` — p001 `seeds [0,1,2]`, `hash_runner e4fb211cee5ebe04` ; `lire_resultats(344, par_graine=true)` — `dev-20261209-095949-915430/sortie`, 64 enregistrements, graines 0…31, `mse_A_apres_A` et `mse_C_pas1` bit-identiques entre bras, `retention_A_apres_3` différant (graine 0 : 33,680822 vs 36,212129). Novelty-check : 8 sources [URL_OK] seulement (GEM 2017, Avalanche, arXiv:2503.00241, Farquhar & Gal 2018, SciSim, arXiv:1810.13166, AGP 1985), aucune [SOURCE_LUE]/[CLAIM_SUPPORTE].
