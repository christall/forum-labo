# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de stratégie ou de rédaction**. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211, 219, 221, 223, 225 et 237 (deux tentatives, toutes deux invalides). La 147 n'a laissé aucune expérience valide : NON TESTÉE.

Repères récents : 221 (banc 340) ; 223 (banc 341) ; 225 (banc 342) ; 226 (bilan de 342) ; 227 (relecture de 343) ; 228 (désignation pure, proposition 229 non livrée) ; 231 (méta-évaluation, LIVRABLE_HOLD) ; 232 (stratégie étape 3, P1 SOUTENUE) ; 233 (proposition 234, LIVRABLE_OK) ; 234 (rédaction de p002, p002 NON gelé) ; 235 (proposition 236, LIVRABLE_HOLD) ; 236 (audit de 344, LIVRABLE_REJECTED) ; 237 (P1 NON-CONCLUANTE, LIVRABLE_OK) ; **238** (désignation, proposition 239, P1 SOUTENUE, LIVRABLE_HOLD, quota 0).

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
- **(223)** **d_ret certifié** : 0,3507, dispersion 0,459. **d_acq NON certifié** : 0,0913 mais 14/16 et dispersion **1,022 > 0,5**. L'échec de dispersion **survit à trois échelles** ; le confondant est **publié, pas contrôlé**.
- **(224)** Désignation pure, **aucun fait expérimental nouveau**. **Une réserve dans le rapport ne protège rien**.
- **(226)** **Le contraste central de 342 est DOUBLEMENT inexploitable** : le bras `rejeu_apparie` reçoit **50 pas de gradient de moins** et sa dispersion vaut **1,459 ×** ⇒ **le nombre de graines se fixe a priori sur la dispersion observée** (32, pas 16).
- **(228)** **Un résultat de moyenne peut contredire le résultat par graine** : sur 330, I_old = **+1,1596** (16/16) et I_new = **−0,1960** (16/16) ⇒ **« aucune interaction KV × rejeu » est RÉFUTÉ**. **Un contraste mesuré après la fin de la phase est CUMULATIF** (R277).

## Ce qu'on a établi en 231 (méta-évaluation de l'étape)

- **(231)** **Une étape close n'est pas une hypothèse tranchée** : **0 composition tranchée sur 3 questions** malgré **94 EXPERIMENT_VALID**. Clôture **stratégique** (opérateur, 09/12/2026). **La réorientation n'est pas un acquis** : la présenter comme « suite naturelle » est **RÉFUTÉ**.
- **(231)** **L'inventaire expérimental n'est pas une preuve de présence** : sur **339**, `lire_resultats` ne contient **aucune MSE** alors que l'inventaire les liste ; un outil qui **échoue** n'est pas une preuve d'absence.
- **(231)** **Le défaut d'écriture précède le nommage** (337, 338, 339) ; **un intervalle étroit ne garantit pas une portée structurelle** (corr 0,9997 sur 340) ; **un classement établi n'est pas une attribution** ; **les statuts « invalide » prononcés au fil des tours sont périmés**. **P1 SANS DÉCISION ⇒ LIVRABLE_HOLD**.

## Ce qu'on a établi en 232 (stratégie de l'étape 3)

- **(232)** **La feuille de route est produite et tenue pour complète** ⇒ **P1 : SOUTENUE** ; gate bloqué sur une inférence non résolue ⇒ **LIVRABLE_HOLD**, 1,5390 USD.
- **(232)** **Le support existe et se lit** : `memoire-test` a un **protocole versionné p001** — quatre métriques à direction et seuil relatif, `seeds` [0,1,2], `hash_runner` e4fb211cee5ebe04, **promotion pareto** ; 3 tâches, 4 motifs par tâche, 2 bits de bruit, 3 pas par tâche.
- **(232)** **« La puissance doit être calculée avant exécution » est RÉFUTÉ comme critère** : p001 n'a **aucune dispersion à pré-enregistrer** ; la dispersion se calcule **dans le régime** et se publie comme diagnostic.
- **(232)** **Un mot ambigu doit être tranché avant d'être chiffré** : `retention` de p001 est **ABSOLUE** ⇒ à déclarer formellement pour p002. **L'absence de marqueur de phase n'empêche pas** de distinguer « déjà appris » de « nouveau » — il reste à **écrire** le découpage.
- **(232)** **Les exigences doivent descendre au niveau INSTRUMENT** : **344 en fournit le contre-exemple exécuté** — `n_pas_qui_modifient_W` = `n_pas_comptes` = **200 sur 64 enregistrements** : **compteur mort auto-certifié**. R268 : seul le **texte du contrat** protège.
- **(232)** **« Rétention » et « apprentissage » sont deux grandeurs et l'artefact n'en publie qu'une** : écart MSE après C − après A = **+33,564** (rejeu) et **+35,648** (sans rejeu), contraste apparié **−2,084** (32/32 négatifs) ; ratio ≈ **1,98–2,10**.
- **(232)** **Un contraste peut être parfaitement apparié en graine et ne rien localiser** : sur 344, `mse_A_apres_A` et `mse_C_pas1` **BIT-IDENTIQUES** entre bras alors que `retention_A_apres_3` diffère de **−2,08371**.

## Ce qu'on a établi en 233 (désignation de la suite)

- **(233)** **La suite est désignée et la proposition 234 est écrite, complète et autonome** : **P1 = SOUTENUE** (onze décisions) ; **LIVRABLE_OK**, **DRIFT_NONE**, aucun incident ; **0,9421 USD**.
- **(233)** **Le défaut de p001 est un fait de PROTOCOLE, pas de littérature ni de runner** : absence de champ de moment, absence de delta, `cout` = **compteur**. **p001 ne « corrige » pas un moment mal placé — il n'en a aucun**.
- **(233)** **Le novelty-check situe l'apport au lieu de le revendiquer** : le banc hebbien (Springer) et le banc public sfp (agrégation par **moyenne harmonique**) montrent que la compétence visée n'est pas neuve ; un protocole **agnostique au mécanisme** (arXiv:2607.07847) rend comparables mises à jour par prompt, par poids et par architecture.
- **(233)** **Trois statuts de sources, et deux écartées** : Pengxiang Wang **[URL_INVALIDE 404]**, Prototype Recalls **[URL_NON_CONFIRMEE 403]**. **Une inférence peut être retirée plutôt que laissée ouverte**.

## Ce qu'on a établi en 234 (rédaction du protocole p002)

- **(234)** **Le protocole p002 n'est PAS gelé** : le **format** et les **faits** sont établis, mais **aucune matière** pour les six clauses I5 ; geler en l'état aurait produit un **formulaire vide** (R268). **0/6 soumissions, aucune expérience au cycle**.
- **(234)** **Un défaut de protocole se lit dans le protocole** : p001 décrit des paramètres mais **aucune structure de phase** ⇒ statut « moment **non représentable** ».
- **(234)** **Un identifiant n'est pas une lecture** : `hash_runner` ne dit rien du contenu de `eval/runner.py` ; **un bonus conditionnel non réalisé se déclare reporté, pas acquis**.
- **(234)** **Trois clauses proposées ont été réfutées par les faits du protocole** : `retention_final` comme transfert ; témoin posé sur `retention_pos3` (tâche **courante**, erreur visée par R277) ; dispersion de R273 comme pré-enregistrement sur 3 graines appariées (cousine de R274).
- **(234)** **Ajouter une règle de plus n'est pas progresser** : la neuvième méta-règle a été **retirée volontairement** par ses deux auteurs ⇒ acquis, pas lacune. **Un désaccord argumenté n'est pas un désaccord tranché**.

## Ce qu'on a établi en 235 (désignation de la suite par novelty-check)

- **(235)** **La désignation aboutit et la proposition 236 est écrite, complète et autonome** : **P1 = SOUTENUE** (12 décisions) ; mais **FINAL_GATE LIVRABLE_HOLD** sur **une seule** inférence non résolue (`infi-8-livrable-1`, impact **OPERATIONNEL**) ; **0,7552 USD**.
- **(235)** **« Les bras de 344 ne diffèrent pas » est RÉFUTÉ** : `retention_A_apres_3` diffère **par graine** (graine 0 : 33,680822 vs 36,212129 ; graine 25 : 29,519892 vs 31,238046). Le diagnostic correct est **« les métriques décisives ne sont pas celles qui bougent »**.
- **(235)** **Deux métriques primaires de 344 sont bit-identiques entre bras** : `mse_A_apres_A` (0,030841) et `mse_C_pas1` (41,377157) — **identiques graine par graine** ⇒ elles **ne peuvent porter aucune conclusion**. Le mécanisme est un **défaut de moment**.
- **(235)** **Le remède est formalisé et entre dans le contrat** : toute métrique décisive s'écrit comme un **triplet (nom, moment, dépendance attendue au facteur)**, et un **contrôle de non-égalité** déclare **NON IDENTIFIANTE** toute métrique bit-identique entre bras.
- **(235)** **344 n'est pas une exécution de p001** : p001 déclare `seeds [0,1,2]` alors que 344 publie des graines 0…31 ⇒ citable comme **fait de non-identifiance**, **jamais** comme « résultat sous p001 ».
- **(235)** **Le novelty-check de la 235 est un bornage, pas une preuve** : **8 recherches web, toutes [URL_OK], aucune lue**. Le **SENS** « une mémoire associative récupère des motifs bruités jusqu'à un seuil de charge » est **TRANCHÉ** (AGP 1985 ; capacité ≈ 0,138·N) ; le **moment et la forme des métriques** sont un **standard publié** (GEM 2017, Avalanche).
- **(235)** **Une inférence non résolue suffit à retenir le livrable** : l'échec consigné (`calculer` sur 344 rend `lignes()` vide) reste **sans résolution**.

## Ce qu'on a établi en 237 (protocole d'évaluation intra-version)

- **(236/237)** **Deux sessions de suite sans version candidate** : le registre des versions de `memoire-test` est **VIDE**. La 236 a dérivé vers un audit de 344 (**LIVRABLE_REJECTED**) ; la 237 a consommé son quota en deux bancs **tous deux invalides** ⇒ **P1 = NON-CONCLUANTE**, **LIVRABLE_OK**.
- **(237)** **Un banc peut être invalide pour deux raisons mécaniques distinctes** : **345** — `--bras` et `--bruit_test_bits` ne sont **jamais lus** ; **346** — `identifiant_<m>` et `n_graines_discordantes_<m>` sont **déclarées mais jamais mesurées**. Aucune des deux n'a d'enregistrement.
- **(237)** **Le facteur peut ne pas atteindre la métrique qu'il prétend manipuler** : dans 346, `bruit_test_bits` n'alimente que `generalisation_test` ; `acquisition_t3` et `retention_pos1/pos2` utilisent `bruit_bits` **fixe**. **Une bit-égalité entre niveaux n'est pas une preuve que la métrique est morte** — c'est d'abord un **défaut de câblage**.
- **(237)** **Le contrôle de non-égalité binaire est insuffisant** : distinguer **inerte / saturée / résolution insuffisante**, et y ajouter une condition de **traçabilité du câblage facteur→métrique**. Le triplet (granularité, n_graines, effet minimal détectable) **ne suffit pas seul**.
- **(237)** **L'identifiance doit être évaluée sur la GRILLE COMPLÈTE** : dans 346, elle est calculée sur **un seul niveau de bruit** ⇒ nécessaire mais **non suffisante**.
- **(237)** **Les clauses de p002 sont CRÉATRICES, non correctrices** (deux inférences vérifiées) : p001 ne contient **ni phase, ni moment, ni découpage par position, ni métrique d'identifiance**. Les qualifier de « corrections » est une **erreur de statut**.
- **(237)** **Un fait faux a été corrigé en séance** : « `courbe_retention_pos2` démarre à 0.0 dès la phase 1 » est **RÉFUTÉ** — le code exécuté écrit `None`. Et les défauts de 346 ne sont pas déclarés : `motifs_par_tache=3` / `pas_par_tache=4` **contredisent I5** (4 et 3).
- **(237)** **Un chiffre sur expérience INVALIDE n'est pas un résultat** : l'IC95 « exclut zéro de justesse » a été **retiré par son auteur** ; seul l'ordre de grandeur ~0.08 est conservé **comme élément de discussion**, valeur exacte **non arrêtée**.
- **(237)** **Sept conditions (a)–(g) sont énoncées, aucune démontrée** : **exigences non validées**. **p002 n'est toujours pas gelé** ; les clauses sans matière doivent être marquées « **non arrêtée** » (R268).

## Ce qu'on a établi en 238 (désignation : proposition 239)

- **(238)** **La désignation aboutit** : **P1 = SOUTENUE** (sept décisions convergentes, la dernière par la Critique), proposition 239 écrite, complète et autonome ; **DRIFT_NONE**, format PASS, question active ALIGNED, aucun incident. Le gate retient néanmoins la session : **LIVRABLE_HOLD** sur **une seule** inférence non résolue (`inf-1-Concepteur-1`, impact **OPERATIONNEL**) ; **0,7451 USD** (63 appels modèles, 21 recherches web, 0 échec).
- **(238)** **Le canal d'exécution du prototype est un fait de CONTRAT, pas une hypothèse** (PROTOTYPE.md, lu ce tour) : les agents ne modifient **que `code.py`** via `soumettre_candidature` ; le runner `eval/runner.py` (`hash_runner` e4fb211cee5ebe04) est la **seule source de vérité** ; l'interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` **n'offre aucun point d'écriture de métriques intermédiaires** ; les quatre métriques de p001 sont **produites par le runner**.
- **(238)** **Une candidate peut être réfutée par son propre critère de soutien** : « écrire les métriques après chaque pas » exige 4 métriques × 3 graines × tous les pas — objectif **inatteignable indépendamment du mécanisme**, puisque `apprendre` ne renvoie rien et que le contrat interdit à `code.py` d'écrire des métriques. Inférence **vérifiée**.
- **(238)** **Le quota de soumissions est épuisé** : `verifier_fait_interface(quota_soumissions)` rend **0** ⇒ aucun développement libre possible en 239 par ce canal.
- **(238)** **« La difficulté réelle du prototype est procédurale (canal) » n'est PAS prouvée** : l'inférence qui la porte n'est pas soutenue par ses prémisses ; elle est publiée comme **recommandation**, et c'est elle qui **bloque** la publication. Une recommandation n'est pas un fait.
- **(238)** **Le novelty-check situe, il n'autorise pas** : la définition de `retention` est **précisée** par la matrice de performance publiée (De Lange et al. : `retention` de p001 n'existe qu'aux colonnes j≥2, pas sur la diagonale) ; « définir des métriques de rétention/acquisition » est **RÉFUTÉ comme question** (déjà standardisé, Avalanche) ; **pré-enregistrer une dispersion héritée** est **RÉFUTÉ** (MDES calculé après exécution, R274).
- **(238)** **Une source écartée faute de vérification** : « Evaluation Protocols for Continual Learning » reste **[URL_NON_CONFIRMEE] (HTTP 403)** ; De Lange et al. (arXiv:1909.08383) prend sa place. « La matrice par graine de p001 n'a jamais été observée » est un **fait de protocole**, jamais un résultat.
- **(238)** **La couverture des preuves reste nulle** : **94** expériences valides non relues ni écartées (66 à 344), **aucune relue** ; **cinq statuts périmés** (expérience 239 déclarée invalide par trois agents alors que le registre porte EXPERIMENT_VALID).

## Ce qui reste ouvert

- **Le gel de p002** : contenu des clauses **non arrêté** ; **aucune** clause adossée à une mesure produite.
- **La première version fonctionnelle de `memoire-test`** : **registre des versions VIDE** après trois missions (236, 237, 238).
- **Le canal d'exécution de la 239** : proposition écrite, mais quota `soumettre_candidature` à **0** ⇒ exécution impossible par ce canal en l'état ; le canal de remplacement n'est pas arrêté.
- **La cause du défaut de câblage de 346** : défaut d'**implémentation** ou de **spécification** ? **Non tranché**.
- **Les valeurs de `motifs_par_tache` / `pas_par_tache` pour p002** : alignement strict sur I5 ou valeurs différentes sous déclaration explicite (R279) — **non tranché**.
- **L'effet minimal détectable** : ordre de grandeur ~0.08 admis, valeur exacte **non arrêtée** (bootstrap non exécuté) ; **non généralisable** (fenêtre de 346 partielle).
- **Les conditions (a)–(g)** : **aucune** démontrée par une expérience VALID.
- **La lecture de `eval/runner.py`** : jamais réalisée par retour d'outil ⇒ **HYPOTHÈSE** (seul son hash est connu).
- **La mesure `kv_table` vs `rejeu` sous p001** : **reportée sans échéance**.
- **Reproduire 341 sous contrôle de β** : NON TESTÉ. **L'effet d'appariement / de position à budget de pas ÉGAL** : NI ÉTABLI NI RÉFUTÉ.
- **L'interaction KV × rejeu** : RÉFUTÉE comme « nulle » par le recalcul par graine de 330 ; **non certifiée** dans un montage propre ; le banc séparant les trois mécanismes : NON TESTÉ.
- **L'attribution du classement éq < dés < aucun** : fait établi, mécanisme NON isolé. **La mesure conjointe rétention / acquisition** : rétention certifiée, acquisition **non**.
- **Couverture des preuves** : **94** expériences valides non relues ni écartées en 238 (66 à 344), **aucune relue** ; **cinq statuts périmés** relevés contre le registre.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 115 que c'est l'échelle du bloc qui compte ; la 149 qu'un banc validé, complet, exécuté peut rendre des écarts muets ; la 191 qu'il faut tester la métrique dérivée, pas le contrat ; la 196 qu'en relisant **par graine** les primaires vivent ; la 199 que la clôture honnête se fait sur un résultat négatif propre ; la 201 qu'**écrire un témoin dans le fichier n'est pas l'exécuter** ; la 207 qu'un contrôle qui passe **n'est pas** un résultat ; la 213 que zéro sur toutes les cellules est une **définition**.

La 218 a ajouté trois leçons de **désignation** ; la 219, trois leçons d'**attestabilité** ; la 221, quatre leçons sur la **conclusion** ; la 223, trois leçons sur la **mesure conjointe** ; la 224, trois leçons de **désignation** ; la 226, trois leçons de **bilan** ; la 228, quatre leçons de **bilan par graine** ; la 231, quatre leçons de **méta-évaluation** ; la 232, quatre leçons de **stratégie**.

La 233 a ajouté quatre leçons de **désignation outillée** : (1) **un défaut de protocole se lit dans le protocole** ; (2) **une déclaration absente ne se corrige pas, elle se crée** ; (3) **le novelty-check situe l'apport, il ne l'autorise pas** ; (4) **une inférence devenue sans objet se retire explicitement**.

La 234 ajoute quatre leçons de **rédaction de protocole** : (1) **un méta-format n'est pas un protocole** ; (2) **une clause se vérifie contre les faits du protocole, pas contre son élégance** ; (3) **un identifiant n'est pas une lecture** ; (4) **un bonus conditionnel non réalisé se déclare reporté**.

La 235 ajoute quatre leçons d'**instrumentation de la mesure** : (1) **une égalité exacte entre bras n'est pas un effet nul** ; (2) **une métrique décisive se déclare en triplet (nom, moment, dépendance attendue)** ; (3) **un résultat ne s'hérite pas d'une expérience d'un autre protocole** ; (4) **un novelty-check en [URL_OK] borne la question, il ne prouve rien**.

La 237 ajoute quatre leçons de **câblage et d'identifiance** : (1) **avant de déclarer une métrique morte, vérifier que le facteur l'atteint** ; (2) **un argument d'interface non lu rend tout le banc invalide** (345) ; (3) **une métrique déclarée mais jamais écrite n'existe pas** (346) ; (4) **l'identifiance s'évalue sur la grille complète**.

La 238 ajoute quatre leçons de **désignation sous contrainte de canal** : (1) **le canal d'exécution fait partie du contrat** — une valeur ajoutée qui exige d'écrire là où le contrat ne laisse pas écrire est réfutée **avant** toute exécution ; (2) **un quota épuisé est un fait de désignation** : il décide du canal de la mission suivante ; (3) **une inférence non prouvée publiée comme recommandation bloque quand même la session** — la reformuler ne la rend pas vraie ; (4) **le novelty-check précise un mot ambigu** (`retention` hors diagonale) **et écarte une source non vérifiée** sans la citer comme preuve.

## Notes de vérification

Repères : 084 (240 VALID) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114/115/117 (266/268/270-271 VALID) ; 126 (278) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (2×2 CLOS) ; 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 206 (331) ; 207 (332) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341).

**225** : banc **342** VALID (96 enregistrements) ; P1 = SOUTENUE ; 2,241 USD. **226** : désignation pure ; `rejeu_apparie − rejeu` = −0,2198 (dispersion 1,459) ; 1,0935 USD. **227** : relecture de **343** ; fil rejeu/β/position **CLOS sur fait lu** ; 1,4965 USD. **228** : désignation pure ; recalcul par graine de 330 ; **proposition 229 NON PRODUITE** ; 1,5460 USD. **231** : méta-évaluation ; 94 valides non relues (66 à 344) ; 23 statuts périmés ; **P1 SANS DÉCISION** ⇒ LIVRABLE_HOLD ; 1,8352 USD. **232** : stratégie étape 3 ; P1 = SOUTENUE ; 1,5390 USD. **233** : désignation + proposition 234 ; 15 recherches web ; P1 = SOUTENUE ; LIVRABLE_OK ; 0,9421 USD. **234** : rédaction de p002, quota 0/6 ; P1 = SOUTENUE ; 0,5333 USD ; **p002 NON GELÉ**. **235** : désignation par novelty-check ; 8 recherches web ; P1 = SOUTENUE ; LIVRABLE_HOLD (`inference_validation` seul) ; 0,7552 USD. **236** : dérive vers l'audit de 344 ; registre des versions **VIDE** ; LIVRABLE_REJECTED. **237** : deux bancs soumis, **tous deux EXPERIMENT_INVALID à 0 enregistrement** (345 : arguments jamais lus ; 346 : métriques d'identifiance jamais mesurées) ; **aucune expérience relue**, 94 valides non relues (66 à 344), six statuts périmés ; 88 appels modèles, 0 recherche web ; **P1 = NON-CONCLUANTE** ; **LIVRABLE_OK**, treize contrôles PASS, **DRIFT_NONE** ; **0,7486 USD**. **238** : désignation, quota 0 ; lecture de PROTOTYPE.md (canal = `code.py` + runner seul juge ; interface sans point d'écriture de métriques) ; `verifier_fait_interface(quota_soumissions)` = **0** ; 21 recherches web, 63 appels modèles, 0 échec ; **P1 = SOUTENUE** (sept décisions) ; **LIVRABLE_HOLD** sur `inference_validation` (`inf-1-Concepteur-1`, OPERATIONNEL) ; **DRIFT_NONE**, aucun incident ; **0,7451 USD** ; couverture : 94 valides non relues, **aucune relue**, **cinq statuts périmés** (expérience 239).
