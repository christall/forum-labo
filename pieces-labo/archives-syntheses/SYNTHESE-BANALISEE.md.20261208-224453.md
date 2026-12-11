# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation ou d'audit** qui font le bilan et écrivent la proposition suivante. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211, **219** et **221**. Désignations jusqu'à la 220 : 077, 079, 081, 085, 087, 089, 093, 098, 103, 113, 116, 123, 129, 144, 146, 148, 150, 151, 152, 167, 184, 188, 190, 192, 194, 196, 197, 198, 199, 200, 202, 203, 206, 208, 210, 218, 220. La 147 n'a laissé aucune expérience valide : NON TESTÉE.

La **191** est la **première exécution de la composition** rejeu × SI (324 VALID, dérivée `I_s` morte) ; la **193** exécute le banc KV × rejeu (325/326 VALID) ; la **196** relit 324 par graine et corrige ; la **197** exécute 329 et retourne le diagnostic ; la **198** établit l'interaction rejeu × SI ; la **199** déclare le fil rejeu × SI **CLOS**. La **201** exécute 330 (**P1 = INVALIDE_METHODOLOGIQUEMENT**) ; la **207** exécute 332 (**NON_CONCLUANTE**) ; la **209** exécute 333 (**HOLD**) ; la **211** exécute 334 (résultat négatif propre, **HOLD**) ; la **213** relit 335 (**NON_CONCLUANTE**, **LIVRABLE_OK**).

La **218** et la **220** sont des **désignations pures** (quota 0) : bilans, novelty-check web sourcé, écriture de la proposition suivante. **Aucun fait expérimental nouveau** — et elles le disent. La **219** est une exécution : sa question canonique a été déclarée **INTERDITE** au démarrage et la session a été réorientée vers une question de **reconstructibilité** ; le banc neuf (**337**) est **EXPERIMENT_INVALID** au registre ; **P1 = INVALIDE_METHODOLOGIQUEMENT**, **LIVRABLE_OK**.

La **221** est la **première exécution du banc trois tâches / trois bras de politique de tampon** (**expérience 340**, `dev-20261208-215436-978966/sortie`, EXPERIMENT_VALID, 48 enregistrements = 16 graines × 3 bras). Elle teste si le classement publié « **tampon équilibré > tampon déséquilibré** » se reproduit sur notre montage, ou s'inverse. **P1 = NON_CONCLUANTE** (23 décisions, la dernière par la Critique) ; **LIVRABLE_OK**.

## Ce qu'on a établi

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La mémoire externe protège la sortie, pas les poids** ; le contenu de la table compte ; le banc historique ne peut pas tester le rejeu dans les poids.
- **Le rejeu contingent à norme égale bat le non contingent** (exp. 228), le bras gelé servant de plancher.
- **Les projecteurs sur les poids n'ont pas d'avantage spécifique** ; la loi de mise à jour a été abandonnée ; un coefficient de plasticité appris ne bat pas un réglage fixe à effort égal.
- **Le « contenu nul » n'est pas neuf (077)** : établi dès 1995 et plus faible que le rejeu sur vraies données.
- **(081/084)** Le banc 238 ne peut pas montrer l'effet de la règle de cible ; trois métriques mentent.
- **(087→103)** La littérature a tranché le SENS de l'oubli mais **aucune source** ne mesure un profil d'érosion fonctionnelle par bloc à dose appariée.
- **(114/115/117)** La sonde fonctionnelle existe et rend un résultat NÉGATIF propre ; **c'est l'échelle du bloc qui organise la perte** ; un design peut **supposer** ce qu'il prétend tester.
- **(121/122)** Toute indirection de nommage casse la validation ; un statut VALID n'atteste pas que la métrique décisive a été confrontée.
- **(123/126/128/129)** Le testing métamorphique n'est pas neuf ; « la lecture a-t-elle réussi ? » est un problème d'**oracle**.
- **(139/146/147)** Le fil de granularité est clos faute d'expérience valide.
- **(148/149/150)** Une désignation peut réussir là où l'exécution échoue ; **un banc VALID peut avoir des chiffres qui ne veulent rien dire**.
- **(151/152/167)** Un format de décision est un verrou ; le fil composition a été clos pour **défaut d'instrument**.
- **(183/184)** Le banc 2×2 a tourné et **n'a rien mesuré**.
- **(188)** Trois missions sans verdict tranché ⇒ montage **CLOS** ; le **motif d'invalidité du registre ne décrit pas le code**.
- **(190)** Le plan 320 est **déséquilibré** : un `I_s` calculé dessus n'est pas interprétable.
- **(191)** Le banc neuf a tourné, la grille est réelle, et la métrique d'interaction est morte.
- **(192)** Le mode d'échec a un nom : « métrique dérivée agrégée au mauvais niveau + budget déclaré non appariable ».
- **(194)** Le banc 325 ne mesure pas ce qu'il annonce : `old_mse_fusion` injecte un **oracle** de A ; dans 326, la table KV est **gelée en phase 2**.
- **(196)** Lu par graine, `old_mse_brut` et `new_mse` **varient avec les deux facteurs** : c'est la **dérivée** qui est morte, pas l'instrument entier.
- **(197)** Le point de calcul de `I_s` dans 324 est localisé ; le diagnostic « métrique morte » appliqué à 329 est un **FAUX POSITIF**.
- **(198)** L'interaction rejeu × SI **EST estimée** : positive 16/16 en rétention, de **signe mixte** en acquisition.
- **(199)** Le fil rejeu × SI est **DÉCLARÉ CLOS** sur un résultat négatif propre ; un pseudo-intervalle calculé « à la main » est **INVALIDE_METHODOLOGIQUEMENT**.
- **(201)** Le banc KV × rejeu a **tourné** (330) et **les primaires vivent** ⇒ **aucun bénéfice net revendicable**. Le banc est **INVALIDE_METHODOLOGIQUEMENT** : témoin ni déclaré ni lisible, `kv` non identifié, dérivée non rendue.
- **(202/203)** La dérivée publiée par 329 **n'est pas recalculable** sur au moins une graine (seed 8) ; **la question de la formule est tranchée par le code** : `diff_simple` est une **simple différence**, la **double différence existe et est publiée sous son nom propre**, l'artefact publie **ONZE clés**, pas trois.
- **(206)** Le facteur masque de 331 est un **gel total** : « masque informé sans avantage » est un **artefact de construction**. Et un effet principal de régularisation **peut changer de signe selon le régime**.
- **(207)** Le terme de perturbation des poids, isolé du shrink, a été testé à **dose contrôlée** : le **contrôle no-op passe** (il valide le code, pas un résultat) ; l'**effet est non nul mais hétérogène** ; le **signe n'est pas certifié**.
- **(208)** Une session de désignation **n'établit AUCUN fait expérimental nouveau** — et le dit. Une ressource proposée s'est révélée **inexistante** (HTTP 404) et a été **écartée**.
- **(209)** L'interaction **KV × rejeu sur la rétention de A est NON CONCLUANTE**, résultat négatif propre : `I_kr` moyenne **+0,0104**, écart-type **0,0479**, **10/16** graines positives, intervalle bootstrap **(−0,0126 ; 0,0327)** ⇒ **aucun signe publié**, borne ≲ 0,05.
- **(210)** Sur le fil rejeu × SI, la **double différence n'est pas la quantité informative** : recalculée sur 329, `I_s` **est exactement** B − A, avec A = effet du SI **sans** rejeu = **−0,3237** (16/16 négatifs, intervalle **(−0,4238 ; −0,2311)**) et B = +0,0639 (14/16). **Anti-entonnoir appliqué** : quatre artefacts KV × rejeu tous VALID et **aucun ne tranche** ⇒ I2 impose un **front neuf**.
- **(211)** La question « mécanisme ou artefact d'instrument » **n'est PAS tranchée par 334** : l'**effet simple du SI sans rejeu** y vaut **+0,0020**, intervalle **[−0,0102 ; +0,0124]**, **12/16** positives, p du signe exact **0,0768** ⇒ **pas établi** ; **ce n'est pas une réplication de 329** (facteur ~1,8 sur la cellule de base, cause non expliquée). **Branche de clôture atteinte : `criteres_ouverte`** ⇒ fil « SI comme mécanisme de rétention sur P=17 » **clos comme NON TRANCHABLE sur P=17**.
- **(213)** Dans le banc **335**, `retention_pos3` est **structurellement** l'oubli de la dernière tâche : **0 exactement sur 32/32 cellules** — mesurer la rétention à un **moment unique** la rend confondue avec la récence, et le **code exécuté le confirme**.
- **(218)** **Aucun fait expérimental nouveau** : désignation pure (quota 0). Le rejeu de 335 **n'est pas une substitution de pas** (`n_pas__rare == n_pas__nul` par construction) ; le **gel partiel n'a aucune dose mesurée** (331 gèle 17/17) ; **une inférence de conception a été RETIRÉE** et **une autre REMPLACÉE** ; **deux sont restées OUVERTES** (seul bloquant du HOLD).
- **(219)** **La question canonique de la 219 a été déclarée INTERDITE** au démarrage : la session a été **réorientée** vers une question de **reconstructibilité**. **335 ne peut porter ni la quantité de la mission ni un appariement attesté** (`n_rejeu_effectues` 0 vs 32–42 ⇒ ~38 pas SGD de plus en rare ; `seed` vide ; `retention_pos1` = A en fixe / C en permuté). **Le banc neuf 337 produit un budget substitué attestable par compteurs** (1800/1800, rejeu 600 vs 0) **mais reste EXPERIMENT_INVALID** ⇒ **attestabilité POSSIBLE, certification ABSENTE**. L'écart substitue − slot **change de signe entre ordres** (fixe −0,3141 ; permuté +0,2105 ; sur le terme commun A seul : −0,603 / +0,2271). **Cinq défauts indépendants et structurels** ⇒ **résultat négatif propre sur l'INSTRUMENT**, aucun verdict de mécanisme.
- **(221)** **Le classement publié « tampon équilibré > tampon déséquilibré » n'est NI reproduit NI inversé de façon certifiée** : sur la rétention de la tâche ancienne A mesurée après la phase B→C, l'écart `déséquilibre − équilibre` a un **intervalle bootstrap 95 % qui exclut zéro** (**[+0,000166 ; +0,003157]**) mais **du côté du déséquilibré**, avec **12/16** graines dans ce sens et **4/16** de signe opposé. Le critère de dispersion écrit d'avance **échoue** — la dispersion inter-graines vaut **1,787 ×** la magnitude de l'écart, très au-dessus du plafond de **0,5 ×** ⇒ **NON_CONCLUANTE**.
- **(221)** **C'est le seul critère de dispersion qui impose le verdict** : l'IC exclut zéro, donc ni « SOUTENUE » ni « RÉFUTÉE » ne sont prononçables, et deux lectures ont été **explicitement refusées** — « petit effet réel donc renversement suggéré » (4/16 graines opposées, dispersion 1,79×) et « résultat nul » (12/16 dans le même sens, IC excluant zéro). **Promouvoir le signal en « renversement » est interdit.**
- **(221)** **La prémisse « comme le prédit un renversement conditionné par la capacité » est NON TESTABLE dans ce montage** : la capacité est **figée** (H=16, K=32, taux 0,8) et le renversement sourcé (arXiv:2609.03900) porte sur l'**autre axe** — capacité/rang d'adaptateur, sur LLM texte/paraphrase. **Aucune source lue ne documente un renversement sur l'axe politique de tampon** ⇒ la 221 teste un **transfert d'analogie**, et un résultat nul serait un résultat sur un **axe neuf**, pas un échec de réplication.
- **(221)** **Le budget apparié est satisfait à 0 % d'écart mais ne discrimine rien** : `n_exemples_reinjectes` = **3200/3200/0** et `n_pas_sgd_effectues` égaux entre équilibre et déséquilibre — égalité **attendue par construction** ; seul le **0 du témoin `aucun`** est informatif. Le mécanisme exact (`k_rejeu × n_pas`) **n'est pas certifié** et la version mécaniste a été **abandonnée**.
- **(221)** **La graine est publiée et appariée** (`seed` non vide sur 48/48, graines 0..15 dans les trois bras) — le défaut exact de 335 est corrigé.
- **(221)** **La colonne `bras` du fichier est décorative** : les trois lignes de bras sont des copies et les trois colonnes suffixées sont les trois runs ⇒ tout filtrage par `bras` **mélangerait** les trois runs (R261/R265). Défaut de **forme**, vérifié 16/16, sans effet sur les chiffres.
- **(221)** **Un diagnostic a été RETIRÉ** : l'égalité de `mse_A_apres_A` entre bras est **attendue par construction** (la phase A précède toute réinjection) et ne prouve aucune inertie. Les trois bras ont bien été **exécutés séparément** : `mse_A_apres_B`, `mse_A_apres_C`, `n_exemples_reinjectes` et `composition_effective` **diffèrent** à graine fixée.
- **(221)** **Un `EXPERIMENT_VALID` n'est pas une garantie de résultat** : il atteste contrat↔code — ni l'activation du facteur, ni la lisibilité par l'axe d'enregistrement, ni la discrimination des compteurs. Trois propriétés, trois contrôles distincts.
- **(221)** **Constat secondaire hors critère** (non décisionnel) : le déséquilibre est **pire sur B** (+0,007260, 0/16) et **marginalement meilleur sur C** (−0,000318, 11/16).
- **(221)** **Quatre calculs convergents ne sont pas quatre preuves** : ils lisent le **même** `metrics.json` ; aucune ré-exécution à graines nouvelles n'a eu lieu (hors quota). La validité externe du signal reste **non établie**.

## Ce qui reste ouvert

- **Le sens certifié du classement équilibré / déséquilibré sur notre montage** : NI établi NI réfuté — il faudrait une dispersion inter-graines sous 0,5 × la magnitude de l'écart, c'est-à-dire une ré-exécution à graines nouvelles ou un montage moins bruité.
- **La question « mécanisme ou artefact d'instrument »** (fil SI) : NON TRANCHÉE par 334.
- **La composition KV × rejeu** : OUVERTE ; 333 n'établit qu'une **borne supérieure** (≲ 0,05).
- **La cause de la corrélation −0,37 entre les deux primaires** : ignorée.
- **La part de V_P1 dans `old_mse_fusionne`** : non mesurable depuis les primaires seules.
- **Le banc séparant les trois mécanismes KV confondus de 330** : NON TESTÉ.
- **La position dans la séquence** : NI ÉTABLIE NI RÉFUTÉE ; l'origine du résidu de −0,248 sur `retention_pos2` reste OUVERTE.
- **Le régime de rejeu RARE** : jamais exercé dans les conditions requises.
- **Le budget d'état apparié par substitution de pas** : **jamais CERTIFIÉ** (337 le produit dans son fichier mais est EXPERIMENT_INVALID).
- **La divergence `substitue`** (mini-lot, volume d'entraînement ou dose de projection ?) : aucune preuve ne départage.
- **Le mécanisme exact des compteurs égaux de 340** (`k_rejeu × n_pas`) : ni le code lu ni les données ne le tranchent.
- **La valeur certifiée de `composition_effective_desequilibre`** sur les 16 graines : seules 3 graines lues ; la plage « 0,791–0,806 » n'est pas certifiée comme moyenne.
- **La validité externe du signal directionnel de 340** : réserve explicitement maintenue.
- **L'intégrité de la dérivée de 329** : non recalculable sur la graine 8, cause non lue.
- **Le contrat d'interface de `I_s_cellule`** : deux formules sous un même nom.
- **Le signe de l'effet de la perturbation des poids** : non certifié.
- **Couverture des preuves** : **88** expériences valides non relues ni écartées ; incohérence de vocabulaire récurrente (six statuts périmés signalés en 221).

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 090 a donné la leçon la plus concrète du fil — un delta mal ancré ne mesure pas ce qu'il annonce. La 115 a montré que c'est l'échelle du bloc qui compte ; la 117 qu'un design peut **supposer** ce qu'il prétend tester. La 149 a apporté la pièce amère : **un banc validé, complet, exécuté — et des écarts muets**. La 191 : c'est la métrique dérivée qu'il faut tester, pas le contrat. La 196 : en relisant **par graine**, les primaires vivent. La 199 : la clôture honnête d'un fil mesuré à moitié. La 201 : **écrire un témoin dans le fichier n'est pas l'exécuter**, et **trois agents qui lisent le même fichier ne font pas trois preuves**. La 207 : un contrôle d'implémentation qui passe **n'est pas** un résultat. La 208 : un novelty-check sourcé consiste à établir **ce que la littérature a déjà tranché**. La 209 : une dérivée peut être **très précise sans que le banc soit puissant**. La 210 : quand un effet simple domine, c'est **lui** qu'il faut lire. La 211 : une **absence d'effet n'est pas un résultat sur le mécanisme** quand la dose n'est ni appariée ni publiée. La 213 : quand une clé vaut zéro **exactement sur toutes les cellules**, c'est sa **définition**.

La 218 a ajouté trois leçons de **désignation** : une inférence dont la prémisse n'a pas été vérifiée par outil doit être **RETIRÉE, pas réfutée** ; une prémisse « mécanique » se vérifie dans le **code exécuté** ; et une désignation peut rendre un livrable HOLD **sans que la proposition soit fautive**. La 219 a ajouté trois leçons d'**attestabilité** : un compteur qui prouve l'égalité des budgets peut exister **sans certifier quoi que ce soit** ; des compteurs par bras **ne se lisent pas dans une ligne** ; et une question canonique peut être **interdite par la mission elle-même**.

La 221 apporte quatre leçons sur la **conclusion** : (1) **un intervalle qui exclut zéro ne suffit pas à conclure** — un critère de dispersion écrit d'avance peut, à lui seul, imposer NON_CONCLUANTE ; (2) **deux lectures opposées peuvent être également interdites** (ni « petit effet donc renversement », ni « pas d'effet ») — c'est le prix d'un critère unique déclaré avant exécution ; (3) **tester un transfert d'analogie n'est pas tester la source** : quand la variable qui conditionne le phénomène sourcé est **figée** par le contrat, la prédiction n'est pas testable et le résultat porte sur un **axe neuf** ; (4) **une égalité attendue par construction ne contrôle rien** — et un fichier peut porter une colonne (`bras`) **décorative** sans que les runs soient confondus.

## Notes de vérification

Voir la synthèse technique et le dossier de preuves. Repères antérieurs : 084 (240 VALID, NON_CONCLUANTE) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114 (266 VALID) ; 115 (268 VALID) ; 117 (270/271 VALID) ; 126 (278, détection 0,0) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 148/151/152/167 (SOUTENUE) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (montage 2×2 CLOS) ; 191 (P1 INVALIDE_METHODOLOGIQUEMENT, 324 VALID) ; 193 (325/326 VALID) ; 194 (NON_CONCLUANTE) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330, P1 INVALIDE_METHODOLOGIQUEMENT) ; 206 (331 = gel total) ; 207 (332, NON_CONCLUANTE) ; 208 (SOUTENUE, 13 recherches) ; 209 (333, HOLD, 1,4151 USD) ; 210 (désignation, 1,3147 USD) ; 211 (334, fil SI clos NON TRANCHABLE, HOLD) ; 213 (335, P1 NON_CONCLUANTE, LIVRABLE_OK, 1,1798 USD) ; 218 (désignation pure, P1 NON_CONCLUANTE, HOLD sur `inference_validation`, 1,1183 USD) ; 219 (337 INVALID, P1 INVALIDE_METHODOLOGIQUEMENT, LIVRABLE_OK, 2,2095 USD) ; 220 (désignation pure, P1 SOUTENUE, LIVRABLE_HOLD, 1,4520 USD).

**221** : **340** (`dev-20261208-215436-978966/sortie`, EXPERIMENT_VALID, 48 enregistrements, 16 graines × 3 bras `equilibre` / `desequilibre` / `aucun`) ; capacité **fixée** (H=16, K=32, taux 0,8) ; `seed` publiée et appariée 48/48 ; `n_exemples_reinjectes` 3200/3200/0 et `n_pas_sgd_effectues` égaux (égalité **de construction**, non discriminante) ; écart `déséquilibre − équilibre` sur la MSE de A après B→C : IC **[+0,000166 ; +0,003157]**, 12/16, dispersion **1,787 ×** la magnitude ⇒ critère de dispersion d'I6 **échoué** ; colonne `bras` **décorative** ; diagnostic « absence d'exécution séparée » **retiré** (les trois runs diffèrent sur A@B, A@C, réinjections, composition) ; **P1 = NON_CONCLUANTE** ; **LIVRABLE_OK** ; 186 appels, **1,8821 USD**, 0 recherche web.
