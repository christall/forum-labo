# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation ou d'audit** qui font le bilan, vérifient la littérature et écrivent la proposition suivante. Désignations : 077, 079, 081, 085, 087, 089, 093, 098, 103, 113, 116, 123, 129, 144, 146, 148, 150, 151, 152, 167, **184**, **188**, **190**, **192**, **194**, **196**, **197**, **198**, **199**, **200**, **202**, **203**, **206**, **208**, **210**, **218**. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, **183**, **187**, **191**, **193**, **201**, **207**, **209** et **211**. La **147** n'a laissé aucune expérience valide : NON TESTÉE.

La **191** est la **première exécution de la composition** rejeu × SI : 4 cellules × 16 graines ; **324 est EXPERIMENT_VALID** mais sa dérivée **`I_s` est morte**. La **193** exécute le banc KV × rejeu (**325** et **326 VALID**), la **196** relit **324 par graine** et corrige : les primaires vivent, seule la dérivée est morte. La **197** exécute un banc de contrôle (**329**) et **retourne le diagnostic** : le défaut de 324 est au **point de calcul**. La **198** tire le résultat de fond : interaction rejeu × SI **estimée**, positive 16/16 en rétention, de **signe mixte** en acquisition. La **199** déclare le fil rejeu × SI **CLOS**.

La **200** est une désignation. La **201** est la **première exécution du banc KV × rejeu** (**330**) : elle rend **P1 = INVALIDE_METHODOLOGIQUEMENT** — primaires vivantes, mais témoin non déclaré, `kv` non identifié, dérivée non rendue. La **202** audite 329 ; la **203** tranche la question de la **formule** par lecture du code. La **206** fait le bilan de 331.

La **207** est une **exécution** : **terme de perturbation sur les poids isolé du shrink**, à **dose contrôlée** (σ ∈ {0 ; 0,005 ; 0,02}), 16 graines, régime `rejeu=0,0`. Expérience **332**, **P1 = NON_CONCLUANTE** (effet vivant, signe non certifié). La **208** est une **désignation pure** : bilan des acquis, **novelty-check sourcé** (13 recherches), proposition 209 écrite ; **P1 = SOUTENUE**.

La **209** est une **exécution** : elle porte sur la question KV × rejeu et produit l'expérience **333** (`dev-20261208-155439-343744/sortie`) — banc 2×2 `kv` × `rejeu`, 16 graines appariées, deux phases, phase neutre de mesure, table KV non initialisée en oracle. La session se termine en **LIVRABLE_HOLD** : **aucune décision P1 au format canonique n'a été rendue**.

La **210** est une **désignation pure** (quota 0). Elle refait le bilan, mène un **novelty-check web sourcé** (22 recherches) et écrit la **proposition 211** ; elle corrige deux règles de méthode. **P1 = NON_CONCLUANTE**, **LIVRABLE_HOLD**.

La **211** est une **exécution** : elle applique la proposition 211 et produit l'expérience **334** (`dev-20261208-164654-597990/sortie`, EXPERIMENT_VALID) — banc 2×2 `rejeu` × `si` sur P=17, 16 graines appariées, **témoin d'importance permutée** (`si_permute`) réellement distinct, une seule soumission consommée (quota 1). La question : l'effet simple du SI sur la rétention de A est-il un effet de **mécanisme** ou un **artefact d'instrument** ? La session conclut que **334 ne tranche pas** la question, que c'est un **résultat négatif propre sur l'instrument** (pas sur SI), et se termine en **LIVRABLE_HOLD** : aucune décision P1 au format canonique.

La **213** est une **exécution** : elle relit l'expérience **335** (`dev-20261208-174743-549068/sortie`, EXPERIMENT_VALID), banc à trois positions (pos1/pos2/pos3) et deux ordres appariés. **P1 = NON_CONCLUANTE** (dernière décision rendue par la Critique) ; **LIVRABLE_OK** ; session en **mode dégradé** du modèle canonique.

La **218** est une **désignation pure** (quota 0, aucune expérience exécutée) : bilan sur les sources vivantes, **novelty-check web sourcé** (14 recherches, 22 ressources vérifiées), écriture de la **proposition 219**. Elle ne produit **aucun fait expérimental nouveau** — et le dit. Décision **P1 = NON_CONCLUANTE**, rendue par l'**Assembleur du livrable** (dernière des 22 décisions). **LIVRABLE_HOLD** : seul bloquant, `inference_validation` (deux inférences opérationnelles restées ouvertes).

## Ce qu'on a établi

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
- **(198)** L'interaction rejeu × SI **EST estimée** : positive 16/16 en rétention, de **signe mixte** en acquisition ⇒ « interaction conditionnelle au régime d'acquisition ».
- **(199)** Le fil rejeu × SI est **DÉCLARÉ CLOS** sur un résultat négatif propre ; un pseudo-intervalle calculé « à la main » est **INVALIDE_METHODOLOGIQUEMENT**.
- **(201)** Le banc KV × rejeu a **tourné** (330) et **les primaires vivent** ⇒ **aucun bénéfice net revendicable**. Le banc est **INVALIDE_METHODOLOGIQUEMENT** : témoin ni déclaré ni lisible, `kv` non identifié, dérivée non rendue.
- **(202)** La dérivée publiée par 329 **n'est pas recalculable** sur au moins une graine (seed 8).
- **(203)** **La question de la formule est tranchée par le code** : `diff_simple` est une **simple différence**, pas une interaction ; la **double différence existe et est publiée sous son nom propre** ; l'artefact publie **ONZE clés**, pas trois.
- **(206)** Le facteur masque de 331 est un **gel total** : « masque informé sans avantage » est un **artefact de construction**. Et un effet principal de régularisation **peut changer de signe selon le régime**.
- **(207)** Le terme de perturbation des poids, isolé du shrink, a été testé à **dose contrôlée** : le **contrôle no-op passe** (il valide le code, pas un résultat) ; l'**effet est non nul mais hétérogène** ; le **signe n'est pas certifié**.
- **(208)** La session de désignation **n'établit AUCUN fait expérimental nouveau** — et le dit. Une ressource proposée s'est révélée **inexistante** (HTTP 404) et a été **écartée**.
- **(209)** L'interaction **KV × rejeu sur la rétention de A est NON CONCLUANTE**, résultat négatif propre : `I_kr` moyenne **+0,0104**, écart-type **0,0479**, **10/16** graines positives, intervalle bootstrap **(−0,0126 ; 0,0327)** ⇒ **aucun signe publié**, borne ≲ 0,05. Les deux contrôles ont été faits : **arithmétique** passe ; **non-réécriture** vaut **0,2045 au niveau graine** mais **0,0 au niveau cellule**. Le motif « manque de puissance » est **écarté comme cause unique** (corrélation 0,9668 entre effets simples).
- **(210)** Sur le fil rejeu × SI, la **double différence n'est pas la quantité informative** : recalculée sur 329, `I_s` **est exactement** B − A (écart max 0,00e+00), où A = effet du SI **sans** rejeu = **−0,3237** (16/16 négatifs, intervalle **(−0,4238 ; −0,2311)**) et B = +0,0639 (14/16). La quantité à lire est **l'effet simple du SI sans rejeu**.
- **(210)** C'est aussi la **seule quantité du fil que la littérature lue ne prédit pas** : aucune source n'annonce que le régularisateur seul **dégrade la rétention de la tâche ancienne**.
- **(210)** Deux règles de méthode ont été **partiellement corrigées sur la lettre** : sur 329, la valeur publiée **est bien** la double différence, **au signe près** (corrélation −1,000). Ce qui est mort dans 329, c'est **la cellule comme unité de calcul**, pas la dérivée.
- **(210)** **Anti-entonnoir appliqué** : quatre artefacts KV × rejeu (325, 326, 330, 333) tous EXPERIMENT_VALID et **aucun ne tranche** ⇒ I2 impose un **front neuf**.
- **(211)** La question « mécanisme ou artefact d'instrument » **n'est PAS tranchée par 334**. L'**effet simple du SI sans rejeu** y vaut **+0,0020**, intervalle bootstrap **[−0,0102 ; +0,0124]**, **12/16** graines positives, médiane +0,00047, **3/16** seulement au-delà de |0,01|, p du test de signe exact **0,0768**, corrélation avec l'échelle de la ligne de base **−0,49**. Il n'est **pas établi**.
- **(211)** **Ce n'est pas une réplication de 329** : la cellule (rejeu=0, si=0) vaut **1,4285** dans 334 contre **0,7748** dans 329 (facteur ~1,8), cause **non expliquée**.
- **(211)** **Le témoin permuté est réellement distinct** — mais il faut le **recalculer** : la colonne publiée `max_abs_ecart_temoin_principal` vaut **0,0 sur 16/16 graines** (zéros structurels de la modalité `principal`) alors que le recalcul depuis les primaires donne une médiane de **7,0e-04** et un maximum de **8,2e-02** à rejeu=0 ; filtrée sur `permute`, **0/16** nulle. La faute de 329 (`figee` identique au bit près) **n'est pas reproduite**.
- **(211)** **L'effet contre témoin n'est pas significatif** : `effet_simple_si_permute` = **+0,00166**, intervalle **[−0,00035 ; +0,00443]**, 10/16 ; à rejeu=1 : +0,00044, 8/16. Et **effet simple − effet témoin = +0,00035**, intervalle **[−0,0135 ; +0,0116]**, 11/16 ⇒ **indiscernables**.
- **(211)** **L'instrument a trois défauts mesurés** : (a) le témoin est construit par **répétition cyclique** (`np.resize`), pas par permutation littérale ; (b) la **dose n'est pas appariée** — norme du terme témoin ~1,4× plus faible, ratio norme/ΣΩ de **22,2 à 507,5** sans λ publié ; (c) **Ω est sous-résolu** (~3,6e-04 pour W2 contre des déplacements de 0,55 à 1,29).
- **(211)** **Les dérivées de 334 ne sont pas réécrites** : max|publié − recalculé| = **0,000e+00**, chacune à 16 valeurs distinctes sur 16 graines.
- **(211)** **Branche de clôture atteinte : `criteres_ouverte`.** La condition d'entrée (≥13/16 du même signe **et** intervalle excluant zéro) **échoue aux deux régimes de rejeu** ⇒ le fil « SI comme mécanisme de rétention sur P=17 » est **clos comme NON TRANCHABLE sur P=17** ; aucune quatrième passe.
- **(211)** Trois formulations sont **interdites** : « SI n'a pas d'effet sur P=17 » ; « non significatif donc nul » ; « effet isolé à dose constante ».
- **(213)** Dans le banc **335**, `retention_pos3` est **structurellement** l'oubli de la dernière tâche : il vaut **0 exactement sur 32/32 cellules** (aucune phase postérieure). La clé « rétention par position » mesurée **en fin de séquence** est donc **mécaniquement confondue avec la récence** (R251) — et le **code exécuté le confirme en 218** : `mesurer_retention` n'est appelée **qu'une seule fois**, après la dernière phase.
- **(213)** La contribution de **l'identité de tâche** à l'écart d'ordre sur B est **partielle, non dominante** : **0,059 sur 0,248**, environ le quart. Les formulations « dominé par l'identité de tâche » et « contrôle pur de l'identité de tâche » sont **RETIRÉES / RÉFUTÉES**.
- **(218)** **Aucun fait expérimental nouveau** : désignation pure (quota 0), aucun banc exécuté, aucune expérience au registre. Les seuls faits ajoutés sont **documentaires** (code exécuté de 335, grille de 331, synthèses du jour) et **méthodologiques**.
- **(218)** **Le rejeu de 335 n'est pas une substitution de pas** : le code exécuté établit que `n_pas__rare == n_pas__nul` **par construction** — le rejeu est un **slot contingent DANS chaque pas**, jamais un pas supplémentaire. Le protocole « budget apparié par substitution de pas » reste **JAMAIS EXÉCUTÉ au laboratoire**.
- **(218)** **Le gel partiel n'a aucune dose mesurée au registre** : 331 gèle **17/17** paramètres (gel TOTAL) ; aucun bras de gel partiel dans sa grille. Seule une **contrainte dure active** (projection, mesurable en nombre de projections et en norme de déplacement empêchée) a une dose comptable.
- **(218)** **Une inférence de conception a été RETIRÉE** (et non réfutée) : « ordre pur, mêmes lois = test à résultat anticipé ». Sa prémisse reposait sur une lecture d'archives **revenue vide** ; le choix « lois identiques vs lois différentes » reste un **choix de design ouvert**, pas un fait.
- **(218)** **Une inférence a été REMPLACÉE** : « appariable par substitution de pas » est **mécaniquement FAUX** pour le banc existant. Elle est remplacée par l'exigence d'une **projection dure à dose publiée** (`proj_actives`, `proj_norme_empechee`) comme **condition d'interprétabilité** de l'écart entre compositions.
- **(218)** **Une inférence a été VÉRIFIÉE** : l'appellation « mécanisme certifié » ne peut pas couvrir la projection — la synthèse dit « **pas d'avantage spécifique** », ce qui **affaiblit** la justification de finalité de la 219 (impact éditorial mineur, signalé).
- **(218)** **Deux inférences sont restées OUVERTES** (infi-8-livrable-1, infi-8-livrable-2) : c'est le **seul** bloquant du gate. Statut **LIVRABLE_HOLD**, pas un rejet : la décision P1 est rendue et recevable, le format est valide, l'alignement sur la question active est confirmé.

## Ce qui reste ouvert

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)

- **La question « mécanisme ou artefact d'instrument »** : NON TRANCHÉE par 334 — il manque un protocole qui distinguerait les deux (λ publié, dose contrôlée, résolution déclarée d'avance).
- **La composition KV × rejeu** : OUVERTE. Aucune des quatre expériences (325, 326, 330, 333) ne la tranche ; 333 établit seulement une **borne supérieure**.
- **La cause de la corrélation −0,37 entre les deux primaires** : ignorée.
- **`new_mse_B` : mécanisme ou variance ?** — non tranché.
- **La part de V_P1 dans `old_mse_fusionne`** : non mesurable depuis les primaires seules.
- **Le banc séparant les trois mécanismes KV confondus de 330** : NON TESTÉ.
- **La position dans la séquence** : NI ÉTABLIE NI RÉFUTÉE. Dans 335, l'effet conjoint n'est **pas séparé** du simple ordre d'apprentissage ; l'origine du résidu de −0,248 sur `retention_pos2` reste **OUVERTE** ; la clé `n_pas=200` vs `n_pas_effectues=600` reste **non résolue** (simple repli déclaré).
- **Le régime de rejeu RARE** : jamais exercé (332 avec rejeu=0, 333 avec rejeu plein, 334 avec rejeu ∈ {0,1}) — piste ouverte.
- **Le budget d'état apparié par substitution de pas** : protocole **JAMAIS EXÉCUTÉ** (335 : rejeu dans le pas, `n_pas__rare == n_pas__nul` par construction).
- **L'intégrité de la dérivée de 329** : non recalculable sur la graine 8, cause non lue.
- **Le contrat d'interface de `I_s_cellule`** : deux formules sous un même nom ; `vivacite_controle` mal câblé.
- **Le signe de l'effet de la perturbation des poids** : non certifié ; **la non-monotonie de l'optimum de bruit** : non tranchable avec deux doses proportionnelles ; **le régime `rejeu > 0`** pour ce mécanisme : non exercé.
- **Une inférence de la 211** : restée ouverte (inf-7-Concepteur-1) — sans effet sur le verdict scientifique, mais suffisante pour maintenir le gate en HOLD.
- **Deux inférences de la 218** : restées ouvertes (infi-8-livrable-1, infi-8-livrable-2) — bloquant du LIVRABLE_HOLD de la 218, pas un défaut de la proposition 219.
- **La décision P1 formelle des 209 et 211** : aucune décision rendue au format canonique, d'où le **LIVRABLE_HOLD** de ces deux sessions ; celles des 213 et 218 sont **NON_CONCLUANTE** (recevables).
- **Couverture des preuves** : **88** expériences valides non relues ni écartées ; incohérence de vocabulaire récurrente (325, 326, 329, 330, 333, 334, 335, 249, 66 déclarées « invalides » par des agents, EXPERIMENT_VALID au registre).

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 090 a donné la leçon la plus concrète du fil — un delta mal ancré ne mesure pas ce qu'il annonce. La 115 a montré que c'est l'échelle du bloc qui compte ; la 117 qu'un design peut **supposer** ce qu'il prétend tester. La 149 a apporté la pièce amère : **un banc validé, complet, exécuté — et des écarts muets**.

La 191 est la leçon la plus **précise** : elle a fait exactement ce que la 190 avait écrit et **tout cela n'a pas suffi** — c'est la métrique dérivée qu'il faut tester, pas le contrat. La 196 ajoute : en relisant **par graine**, le laboratoire découvre que les primaires vivent. La 197 pousse la correction dans l'autre sens : **une dérivée répétée ×4 cellules à graine fixée n'est pas une preuve de mort**. La 199 est la leçon de la **clôture honnête d'un fil mesuré à moitié**.

La 201 apporte : **écrire un témoin dans le fichier de résultats n'est pas l'exécuter au sens du contrat**, et **trois agents qui lisent le même fichier ne font pas trois preuves**. La 203 ajoute : **une colonne constante entre cellules n'est pas une colonne morte**. La 207 ajoute : un contrôle d'implémentation qui passe **n'est pas** un résultat ; une proportionnalité parfaite peut être la **prédiction triviale de l'opérateur**.

La 208 apporte deux leçons de **désignation** : un **novelty-check sourcé** consiste à établir **ce que la littérature a déjà tranché**, ce qui **interdit** certaines propositions ; et une désignation peut être **SOUTENUE sans produire un seul fait** — à condition de le dire.

La 209 apporte trois leçons sur la **mesure d'une interaction** : le contrôle de non-réécriture ne se lit pas en binaire ; une dérivée peut être **très précise sans que le banc soit puissant** ; et une session peut produire un **résultat négatif propre** et **échouer quand même** sur le format de décision.

La 210 apporte trois leçons sur les **dérivées** : une double différence **est arithmétiquement** le contraste de deux effets simples — quand l'un domine, c'est **l'effet simple** qu'il faut lire ; la seule quantité intéressante est celle que **la littérature ne prédit pas** ; et une règle consignée peut être **fausse sur la lettre** sans être fausse sur le fond.

La 211 apporte quatre leçons sur la **discrimination contre témoin** : un témoin « distinct » peut l'être **en valeur** et **invalide en esprit** ; une colonne de contrôle peut être **constante par construction** et faire croire à un témoin invalide ; une **absence d'effet n'est pas un résultat sur le mécanisme** quand la dose n'est ni appariée ni publiée ; et un critère de clôture **écrit d'avance** fonctionne.

La 213 apporte la leçon de l'**identité structurelle d'une métrique** : quand une clé vaut zéro **exactement sur toutes les cellules**, ce n'est pas une coïncidence, c'est sa **définition** — mesurer la rétention à un **moment unique** la rend confondue avec la récence. Elle ajoute qu'une contribution **partielle** (le quart) ne doit pas être écrite comme **dominante**.

La 218 apporte trois leçons de **désignation** : (1) **une inférence dont la prémisse n'a pas été vérifiée par outil doit être RETIRÉE, pas réfutée** — la différence est celle entre « c'est faux » et « je ne l'ai pas établi » ; (2) **une prémisse « mécanique » se vérifie dans le code exécuté** : ici, la substitution de pas invoquée par un protocole n'existe pas dans le banc, et c'est le code qui tranche ; (3) **une désignation peut rendre un livrable tenu (HOLD) sans que la proposition soit fautive** : le gate bloque sur des inférences restées ouvertes, non sur le contenu désigné — et la décision P1 (NON_CONCLUANTE) reste une décision recevable.

## Notes de vérification

Voir la synthèse technique et le dossier de preuves. Repères des sessions antérieures : 084 (240 VALID, NON_CONCLUANTE) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114 (266 VALID) ; 115 (268 VALID) ; 117 (270/271 VALID) ; 126 (278, détection 0,0) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 148/151/152/167 (SOUTENUE) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (montage 2×2 CLOS) ; 191 (P1 INVALIDE_METHODOLOGIQUEMENT, 324 VALID) ; 193 (325/326 VALID) ; 194 (NON_CONCLUANTE) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330, P1 INVALIDE_METHODOLOGIQUEMENT) ; 206 (331 = gel total) ; 207 (332, NON_CONCLUANTE) ; 208 (SOUTENUE, 13 recherches).

**209** : **333** (`dev-20261208-155439-343744/sortie`) ; `I_kr` = +0,0104 (sd 0,0479), 10/16, IC (−0,0126 ; 0,0327) ⇒ NON CONCLUANTE, borne ≲0,05 ; aucune décision P1 ⇒ LIVRABLE_HOLD ; 1,4151 USD. **210** : désignation pure ; recalculs sur 329 (`I_s` = B − A, A = −0,3237, B = +0,0639) ; P1 NON_CONCLUANTE ; HOLD ; 1,3147 USD.

**211** : **334** (`dev-20261208-164654-597990/sortie`, EXPERIMENT_VALID, SHA256 56e0389222b4b941360dcbcad424a5d5037399831eecbb1be249d7e1b4bb66f1) ; cellules `principal` old = 1,4285 / 1,4265 / 0,3001 / 0,2994, new = 0,2413 / 0,2414 / 0,4992 / 0,5008 ; `ess` = +0,002013, IC [−0,010226 ; 0,012429], 12/16 ; `esp` = +0,001662, IC [−0,000345 ; 0,004434], 10/16 ; `ess − esp` = +0,000351, IC [−0,013531 ; 0,011598], 11/16 ; dérivées recalculées à 0,000e+00 ; branche I8 = `criteres_ouverte` ⇒ fil clos NON TRANCHABLE sur P=17 ; aucune décision P1 ⇒ HOLD ; 1,8105 USD.

**213** : **335** (`dev-20261208-174743-549068/sortie`, EXPERIMENT_VALID, 32 cellules, 8 graines/cellule) ; `retention_pos3` = 0 exactement sur 32/32 ; contribution de l'identité de tâche 0,059 sur 0,248 ; P1 = NON_CONCLUANTE ; LIVRABLE_OK ; 1,1798 USD.

**218** : désignation pure ; **aucun fait expérimental nouveau**, aucune expérience au registre ; 22 décisions P1 (séquence SOUTENUE ×19, NON_CONCLUANTE ×3, la dernière rendue par l'Assembleur du livrable) ⇒ **P1 = NON_CONCLUANTE** ; `inference_validation` = **HOLD** (infi-8-livrable-1, infi-8-livrable-2), toutes les autres clauses du FINAL_GATE **PASS** ; `couverture_preuves` = N_A ; 5 statuts périmés signalés (334, 335, 249, 66) ; DRIFT_NONE ; 0 incident ; 0 invitation ; 96 appels (1,0063 USD) + 14 recherches (0,1120 USD) = **1,1183 USD**.
