# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation ou d'audit** qui font le bilan et écrivent la proposition suivante. Désignations jusqu'à la 218 : 077, 079, 081, 085, 087, 089, 093, 098, 103, 113, 116, 123, 129, 144, 146, 148, 150, 151, 152, 167, 184, 188, 190, 192, 194, 196, 197, 198, 199, 200, 202, 203, 206, 208, 210, 218. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211 et **219**. La 147 n'a laissé aucune expérience valide : NON TESTÉE.

La **191** est la **première exécution de la composition** rejeu × SI (324 VALID, dérivée `I_s` morte) ; la **193** exécute le banc KV × rejeu (325/326 VALID) ; la **196** relit 324 par graine et corrige : les primaires vivent, seule la dérivée est morte ; la **197** exécute 329 et retourne le diagnostic ; la **198** établit l'interaction rejeu × SI (positive 16/16 en rétention, signe mixte en acquisition) ; la **199** déclare le fil rejeu × SI **CLOS**.

La **201** est la première exécution du banc KV × rejeu (330) : **P1 = INVALIDE_METHODOLOGIQUEMENT** ; la **202** audite 329 ; la **203** tranche la formule par lecture du code ; la **206** fait le bilan de 331. La **207** exécute 332 (perturbation des poids à dose contrôlée) : **P1 = NON_CONCLUANTE**. La **208** est une désignation pure (proposition 209, **SOUTENUE**). La **209** exécute 333 (KV × rejeu) : **LIVRABLE_HOLD**, aucune décision P1 canonique. La **210** est une désignation pure (proposition 211, **NON_CONCLUANTE**). La **211** exécute 334 (rejeu × SI avec témoin permuté) : **334 ne tranche pas**, résultat négatif propre sur l'instrument, **HOLD**. La **213** relit 335 : **P1 = NON_CONCLUANTE**, **LIVRABLE_OK**.

La **218** est une **désignation pure** (quota 0) : bilan, **novelty-check web sourcé** (14 recherches, 22 ressources vérifiées), écriture de la **proposition 219**. **Aucun fait expérimental nouveau** — et elle le dit. **P1 = NON_CONCLUANTE** (Assembleur du livrable) ; **LIVRABLE_HOLD** : seul bloquant `inference_validation` (deux inférences restées ouvertes).

La **219** est une **exécution**, mais **la question canonique y a été déclarée INTERDITE** au démarrage (clause « pas d'effet donc nul ») : un **changement d'angle** a été accepté, et la session a traité une question de **reconstructibilité** — la MSE d'une tâche nommée à moment apparié est-elle reconstructible depuis les seules primaires publiées, et la **substitution de pas** est-elle attestable par des compteurs plutôt que par construction dans le code ? Un banc neuf a été soumis et exécuté (**expérience 337**, `dev-20261208-204517-255924/sortie`) : 2 compositions × 2 ordres × 16 graines, projection dure active, compteurs par bras, phases `apres_<tache>`. **337 est EXPERIMENT_INVALID au registre.** **P1 = INVALIDE_METHODOLOGIQUEMENT** (23 décisions, la dernière par la Critique) ; **LIVRABLE_OK**.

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
- **(202)** La dérivée publiée par 329 **n'est pas recalculable** sur au moins une graine (seed 8).
- **(203)** **La question de la formule est tranchée par le code** : `diff_simple` est une **simple différence** ; la **double différence existe et est publiée sous son nom propre** ; l'artefact publie **ONZE clés**, pas trois.
- **(206)** Le facteur masque de 331 est un **gel total** : « masque informé sans avantage » est un **artefact de construction**. Et un effet principal de régularisation **peut changer de signe selon le régime**.
- **(207)** Le terme de perturbation des poids, isolé du shrink, a été testé à **dose contrôlée** : le **contrôle no-op passe** (il valide le code, pas un résultat) ; l'**effet est non nul mais hétérogène** ; le **signe n'est pas certifié**.
- **(208)** La session de désignation **n'établit AUCUN fait expérimental nouveau** — et le dit. Une ressource proposée s'est révélée **inexistante** (HTTP 404) et a été **écartée**.
- **(209)** L'interaction **KV × rejeu sur la rétention de A est NON CONCLUANTE**, résultat négatif propre : `I_kr` moyenne **+0,0104**, écart-type **0,0479**, **10/16** graines positives, intervalle bootstrap **(−0,0126 ; 0,0327)** ⇒ **aucun signe publié**, borne ≲ 0,05. **Arithmétique** passe ; **non-réécriture** vaut **0,2045 au niveau graine** mais **0,0 au niveau cellule**. Le motif « manque de puissance » est **écarté comme cause unique** (corrélation 0,9668).
- **(210)** Sur le fil rejeu × SI, la **double différence n'est pas la quantité informative** : recalculée sur 329, `I_s` **est exactement** B − A (écart max 0,00e+00), avec A = effet du SI **sans** rejeu = **−0,3237** (16/16 négatifs, intervalle **(−0,4238 ; −0,2311)**) et B = +0,0639 (14/16). La quantité à lire est **l'effet simple du SI sans rejeu**.
- **(210)** C'est aussi la **seule quantité du fil que la littérature lue ne prédit pas** : aucune source n'annonce que le régularisateur seul **dégrade la rétention de la tâche ancienne**.
- **(210)** Deux règles de méthode ont été **partiellement corrigées sur la lettre** : sur 329, la valeur publiée **est bien** la double différence, **au signe près** (corrélation −1,000). Ce qui est mort dans 329, c'est **la cellule comme unité de calcul**.
- **(210)** **Anti-entonnoir appliqué** : quatre artefacts KV × rejeu (325, 326, 330, 333) tous EXPERIMENT_VALID et **aucun ne tranche** ⇒ I2 impose un **front neuf**.
- **(211)** La question « mécanisme ou artefact d'instrument » **n'est PAS tranchée par 334**. L'**effet simple du SI sans rejeu** y vaut **+0,0020**, intervalle **[−0,0102 ; +0,0124]**, **12/16** positives, p du signe exact **0,0768**, corrélation avec l'échelle de la ligne de base **−0,49** ⇒ **pas établi**.
- **(211)** **Ce n'est pas une réplication de 329** : la cellule (rejeu=0, si=0) vaut **1,4285** dans 334 contre **0,7748** dans 329 (facteur ~1,8), cause **non expliquée**.
- **(211)** **Le témoin permuté est réellement distinct** — mais il faut le **recalculer** : la colonne publiée `max_abs_ecart_temoin_principal` vaut **0,0 sur 16/16 graines** (zéros structurels) alors que le recalcul donne une médiane de **7,0e-04** et un maximum de **8,2e-02** ; filtrée sur `permute`, **0/16** nulle. La faute de 329 **n'est pas reproduite**.
- **(211)** **L'effet contre témoin n'est pas significatif** : `esp` = **+0,00166**, intervalle **[−0,00035 ; +0,00443]**, 10/16 ; **effet simple − effet témoin = +0,00035**, intervalle **[−0,0135 ; +0,0116]**, 11/16 ⇒ **indiscernables**.
- **(211)** **L'instrument a trois défauts mesurés** : témoin construit par **répétition cyclique** (`np.resize`) ; **dose non appariée** (norme du témoin ~1,4× plus faible, sans λ publié) ; **Ω sous-résolu** (~3,6e-04 contre des déplacements de 0,55 à 1,29).
- **(211)** **Les dérivées de 334 ne sont pas réécrites** : max|publié − recalculé| = **0,000e+00**, 16 valeurs distinctes sur 16 graines.
- **(211)** **Branche de clôture atteinte : `criteres_ouverte`** ⇒ le fil « SI comme mécanisme de rétention sur P=17 » est **clos comme NON TRANCHABLE sur P=17** ; aucune quatrième passe. Trois formulations sont **interdites** : « SI n'a pas d'effet sur P=17 » ; « non significatif donc nul » ; « effet isolé à dose constante ».
- **(213)** Dans le banc **335**, `retention_pos3` est **structurellement** l'oubli de la dernière tâche : **0 exactement sur 32/32 cellules**. La clé « rétention par position » mesurée **en fin de séquence** est **mécaniquement confondue avec la récence** — et le **code exécuté le confirme en 218** : `mesurer_retention` n'est appelée **qu'une fois**, après la dernière phase.
- **(213)** La contribution de **l'identité de tâche** à l'écart d'ordre sur B est **partielle, non dominante** : **0,059 sur 0,248**, environ le quart. « Dominé par l'identité de tâche » et « contrôle pur de l'identité de tâche » sont **RETIRÉES / RÉFUTÉES**.
- **(218)** **Aucun fait expérimental nouveau** : désignation pure (quota 0). Les seuls faits ajoutés sont **documentaires** et **méthodologiques**.
- **(218)** **Le rejeu de 335 n'est pas une substitution de pas** : `n_pas__rare == n_pas__nul` **par construction** — le rejeu est un **slot contingent DANS chaque pas**. Le protocole « budget apparié par substitution de pas » reste **JAMAIS EXÉCUTÉ au laboratoire**.
- **(218)** **Le gel partiel n'a aucune dose mesurée au registre** : 331 gèle **17/17** paramètres. Seule une **contrainte dure active** (projection, mesurable en nombre de projections et en norme empêchée) a une dose comptable.
- **(218)** **Une inférence de conception a été RETIRÉE** (et non réfutée) : « ordre pur, mêmes lois = test à résultat anticipé » — prémisse non vérifiée par outil. Le choix « lois identiques vs lois différentes » reste **ouvert**.
- **(218)** **Une inférence a été REMPLACÉE** : « appariable par substitution de pas » est **mécaniquement FAUX** pour le banc existant ; remplacée par l'exigence d'une **projection dure à dose publiée** comme condition d'interprétabilité.
- **(218)** **Une inférence a été VÉRIFIÉE** : l'appellation « mécanisme certifié » ne peut pas couvrir la projection — la synthèse dit « **pas d'avantage spécifique** », ce qui **affaiblit** la justification de finalité de la 219.
- **(218)** **Deux inférences sont restées OUVERTES** (infi-8-livrable-1, infi-8-livrable-2) : **seul** bloquant du gate. **LIVRABLE_HOLD**, pas un rejet.
- **(219)** **La question canonique de la 219 a été déclarée INTERDITE** au démarrage (clause « pas d'effet donc nul ») : la session a été **réorientée par un angle accepté** vers une question de **reconstructibilité**. Fait de gouvernance, pas fait expérimental.
- **(219)** **335 ne peut porter ni la quantité de la mission ni un appariement attesté** : `n_pas_effectues` = 600 sur 32/32 mais `n_rejeu_effectues` = 0 en nul contre 32–42 en rare ⇒ **~38 pas SGD de plus** en rare (écart rare−nul **confondu avec un budget supérieur**) ; `seed` vide sur 32/32 ; `retention_pos1` = **A en fixe / C en permuté** ⇒ les deux « 8/8 » portent sur des **tâches différentes**.
- **(219)** **Le banc neuf 337 produit, dans son fichier, un budget substitué attestable par compteurs** : `n_pas_sgd_effectues` = **1800/1800** entre bras, `n_pas_rejeu` **600 vs 0**, `n_pas_tache_courante` **1800 vs 1200**, graines **0..15 appariées** dans les quatre cellules. Mais **337 est EXPERIMENT_INVALID au registre** (contrat en gabarits) ⇒ **attestabilité POSSIBLE, certification ABSENTE**.
- **(219)** **Les compteurs de 337 ne se lisent pas dans une ligne** : chaque ligne ne porte que les clés de son bras (5 noms × 2 instanciations = 10 clés, jamais co-présentes) ; un filtre par bras rend des `None` qui ne sont pas des valeurs calculées.
- **(219)** **La quantité de la mission n'est pas produite par 337** : la moyenne « tâches non-dernières » compare **C@A,C@B contre B@A,B@C** (zéro tâche commune en slot) ⇒ non appariée. L'écart substitue − slot **change de signe entre ordres** : fixe **−0,3141** (IC −0,655 ; +0,075, 4/16), permuté **+0,2105** (IC −0,113 ; +0,598, 8/16) ; sur le terme commun A seul : fixe **−0,603** (4/16), permuté **+0,2271** (7/16), reproduits à ±0,001 par deux agents.
- **(219)** **Le facteur ordre est inerte sur la phase 1** : A@A **bit-identique** entre ordres — il n'agit que sur les phases postérieures.
- **(219)** **La projection dure est bien ACTIVE** (dose non nulle : 1115–1161 / 361–444 / 1150–1166 / 431–469, 0/64 zéros) — **pas d'échec d'instrument par projection inactive** — mais sa **dose n'est pas appariée** entre compositions (≈2,65× / 1,75×) : elle est **confondue avec le volume d'entraînement et le mini-lot**.
- **(219)** **Aucune EMD appariée n'a été déclarée avant exécution** ⇒ la règle « instrument sous-puissant » n'est **pas prononçable** et le critère de clôture écrit d'avance n'est **pas applicable**. Une estimation a posteriori (≈0,77 à n=16, ≈0,55 à n=32) est **invalide au sens de la règle**.
- **(219)** **`instrument_echec=False` est auto-déclaré par le banc** : ce n'est pas un contrôle.
- **(219)** **Cinq défauts indépendants et structurels** (quantité non appariée, ordre inerte en phase 1, compteurs illisibles intra-ligne, dose de projection non appariée, EMD non déclarée) ⇒ **aucune cinquième passe** n'est recommandée et **aucun verdict de mécanisme n'est tiré** : c'est un **résultat négatif propre sur l'INSTRUMENT**.

## Ce qui reste ouvert

- **La question « mécanisme ou artefact d'instrument »** : NON TRANCHÉE par 334 — il manque un protocole qui distinguerait les deux (λ publié, dose contrôlée, résolution déclarée d'avance).
- **La composition KV × rejeu** : OUVERTE. Aucune des quatre expériences (325, 326, 330, 333) ne la tranche ; 333 établit seulement une **borne supérieure**.
- **La cause de la corrélation −0,37 entre les deux primaires** : ignorée.
- **`new_mse_B` : mécanisme ou variance ?** — non tranché.
- **La part de V_P1 dans `old_mse_fusionne`** : non mesurable depuis les primaires seules.
- **Le banc séparant les trois mécanismes KV confondus de 330** : NON TESTÉ.
- **La position dans la séquence** : NI ÉTABLIE NI RÉFUTÉE. Dans 335, l'effet conjoint n'est **pas séparé** du simple ordre d'apprentissage ; l'origine du résidu de −0,248 sur `retention_pos2` reste **OUVERTE**.
- **Le régime de rejeu RARE** : jamais exercé (332 avec rejeu=0, 333 avec rejeu plein, 334 avec rejeu ∈ {0,1}) — piste ouverte.
- **Le budget d'état apparié par substitution de pas** : **jamais CERTIFIÉ** — 337 le produit dans son fichier (1800/1800, rejeu 600 vs 0) mais est EXPERIMENT_INVALID au registre ; 335 ne le fait pas (rejeu en slot).
- **La divergence `substitue`** : mini-lot de taille 1, volume d'entraînement (1800 vs 1200 pas courants) ou dose de projection ? **Aucune preuve ne départage** ces trois explications.
- **La tranchabilité d'un design alternatif** (tâche commune et ordre actif coexistant, colonnes non suffixées, n=32) : **inconnue**, non vérifiée ; l'estimation déclarée (EMD ≈ 0,55) suggère un risque « sous-puissant » élevé.
- **L'intégrité de la dérivée de 329** : non recalculable sur la graine 8, cause non lue.
- **Le contrat d'interface de `I_s_cellule`** : deux formules sous un même nom ; `vivacite_controle` mal câblé.
- **Le signe de l'effet de la perturbation des poids** : non certifié ; **la non-monotonie de l'optimum de bruit** : non tranchable avec deux doses proportionnelles ; **le régime `rejeu > 0`** pour ce mécanisme : non exercé.
- **Une inférence de la 211** : restée ouverte (inf-7-Concepteur-1) — sans effet sur le verdict scientifique.
- **Deux inférences de la 218** : restées ouvertes — bloquant du LIVRABLE_HOLD de la 218, pas un défaut de la proposition 219.
- **La décision P1 formelle des 209 et 211** : aucune décision rendue au format canonique, d'où le **HOLD** ; celles des 213 et 218 sont **NON_CONCLUANTE** (recevables), celle de la 219 est **INVALIDE_METHODOLOGIQUEMENT** (recevable).
- **Couverture des preuves** : **88** expériences valides non relues ni écartées ; incohérence de vocabulaire récurrente (325, 326, 329, 330, 333, 334, 335, 249, 66, 79, 262 déclarées « invalides » par des agents, EXPERIMENT_VALID au registre).

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 090 a donné la leçon la plus concrète du fil — un delta mal ancré ne mesure pas ce qu'il annonce. La 115 a montré que c'est l'échelle du bloc qui compte ; la 117 qu'un design peut **supposer** ce qu'il prétend tester. La 149 a apporté la pièce amère : **un banc validé, complet, exécuté — et des écarts muets**.

La 191 est la leçon la plus **précise** : elle a fait exactement ce que la 190 avait écrit et **tout cela n'a pas suffi** — c'est la métrique dérivée qu'il faut tester, pas le contrat. La 196 ajoute : en relisant **par graine**, le laboratoire découvre que les primaires vivent. La 197 pousse la correction dans l'autre sens : **une dérivée répétée ×4 cellules à graine fixée n'est pas une preuve de mort**. La 199 est la leçon de la **clôture honnête d'un fil mesuré à moitié**.

La 201 apporte : **écrire un témoin dans le fichier de résultats n'est pas l'exécuter au sens du contrat**, et **trois agents qui lisent le même fichier ne font pas trois preuves**. La 203 ajoute : **une colonne constante entre cellules n'est pas une colonne morte**. La 207 ajoute : un contrôle d'implémentation qui passe **n'est pas** un résultat.

La 208 apporte deux leçons de **désignation** : un **novelty-check sourcé** consiste à établir **ce que la littérature a déjà tranché**, ce qui **interdit** certaines propositions ; et une désignation peut être **SOUTENUE sans produire un seul fait** — à condition de le dire.

La 209 apporte trois leçons sur la **mesure d'une interaction** : le contrôle de non-réécriture ne se lit pas en binaire ; une dérivée peut être **très précise sans que le banc soit puissant** ; et une session peut produire un **résultat négatif propre** et **échouer quand même** sur le format de décision.

La 210 apporte trois leçons sur les **dérivées** : une double différence **est arithmétiquement** le contraste de deux effets simples — quand l'un domine, c'est **l'effet simple** qu'il faut lire ; la seule quantité intéressante est celle que **la littérature ne prédit pas** ; et une règle consignée peut être **fausse sur la lettre** sans être fausse sur le fond.

La 211 apporte quatre leçons sur la **discrimination contre témoin** : un témoin « distinct » peut l'être **en valeur** et **invalide en esprit** ; une colonne de contrôle peut être **constante par construction** ; une **absence d'effet n'est pas un résultat sur le mécanisme** quand la dose n'est ni appariée ni publiée ; et un critère de clôture **écrit d'avance** fonctionne.

La 213 apporte la leçon de l'**identité structurelle d'une métrique** : quand une clé vaut zéro **exactement sur toutes les cellules**, c'est sa **définition** — mesurer la rétention à un **moment unique** la rend confondue avec la récence. Et une contribution **partielle** (le quart) ne s'écrit pas comme **dominante**.

La 218 apporte trois leçons de **désignation** : (1) **une inférence dont la prémisse n'a pas été vérifiée par outil doit être RETIRÉE, pas réfutée** ; (2) **une prémisse « mécanique » se vérifie dans le code exécuté** ; (3) **une désignation peut rendre un livrable HOLD sans que la proposition soit fautive**.

La 219 apporte trois leçons d'**attestabilité** : (1) **un compteur qui prouve l'égalité des budgets peut exister sans certifier quoi que ce soit** — 337 publie 1800/1800 et reste EXPERIMENT_INVALID ; (2) **des compteurs par bras ne se lisent pas dans une ligne** : chaque ligne ne porte que son bras, et le `None` d'un filtre n'est pas une valeur calculée ; (3) **une question canonique peut être interdite par la mission elle-même** : mieux vaut un angle de reconstructibilité explicite qu'un verdict déguisé en « pas d'effet donc nul ».

## Notes de vérification

Voir la synthèse technique et le dossier de preuves. Repères antérieurs : 084 (240 VALID, NON_CONCLUANTE) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114 (266 VALID) ; 115 (268 VALID) ; 117 (270/271 VALID) ; 126 (278, détection 0,0) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 148/151/152/167 (SOUTENUE) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (montage 2×2 CLOS) ; 191 (P1 INVALIDE_METHODOLOGIQUEMENT, 324 VALID) ; 193 (325/326 VALID) ; 194 (NON_CONCLUANTE) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330, P1 INVALIDE_METHODOLOGIQUEMENT) ; 206 (331 = gel total) ; 207 (332, NON_CONCLUANTE) ; 208 (SOUTENUE, 13 recherches) ; 209 (333, HOLD, 1,4151 USD) ; 210 (désignation, 1,3147 USD) ; 211 (334, ess +0,002013, esp +0,001662, ess−esp +0,000351, fil SI clos NON TRANCHABLE, HOLD) ; 213 (335, P1 NON_CONCLUANTE, LIVRABLE_OK, 1,1798 USD) ; 218 (désignation pure, P1 NON_CONCLUANTE, HOLD sur `inference_validation`, 1,1183 USD).

**219** : **337** (`dev-20261208-204517-255924/sortie`, EXPERIMENT_INVALID au registre) ; budget substitué attestable par compteurs (1800/1800, rejeu 600 vs 0, pas courants 1800 vs 1200) mais **non certifié** ; réconciliation des noms 9/9 sans nom de rang ; phases `apres_<tache>` émises avant mesure ; projection active (0/64 zéros) mais dose non appariée ; écart substitue − slot de signe inverse entre ordres (fixe −0,3141 ; permuté +0,2105) ; EMD non déclarée ⇒ critère de clôture inapplicable ; **P1 = INVALIDE_METHODOLOGIQUEMENT** ; **LIVRABLE_OK** ; 229 appels (2,1775 USD) + 4 recherches (0,0320 USD) = **2,2095 USD**.
