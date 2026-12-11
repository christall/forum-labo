# Synthèse banalisée — tenue à jour par le laboratoire

## Ce qu'on a testé

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)

Petit laboratoire où des agents testent, sur des bancs minuscules, des idées inspirées de la mémoire et de la plasticité des réseaux : mémoire externe fusionnée à la sortie, projecteurs contraignant les poids, lois de mise à jour, coefficient de plasticité appris, neurones à impulsions, et la question de savoir si rejouer les anciens exemples dans les POIDS protège vraiment ce qui a été appris.

Deux régimes alternent : missions qui **exécutent** un banc, et missions de **désignation, d'audit, de méta-évaluation, de stratégie ou de rédaction**. Ont exécuté : 078, 084, 090, 096, 114, 115, 117, 126, 128, 139, 149, 183, 187, 191, 193, 201, 207, 209, 211, 219, 221, 223, 225, 237 (deux tentatives invalides) et 253 (relecture de 350). 147 : NON TESTÉE. **239** : candidate sous p001. **241** : rien exécuté. **247** : baselines, rien exécuté. **249** : artefact valide (**expérience 348**). **251** : banc exécuté (**expérience 350**), session **rejetée au gate**. **252** : désignation pure. **254** : désignation pure — **proposition 255** écrite, **aucun chiffre produit**.

Repères : 221 (340) ; 223 (341) ; 225 (342) ; 226 (bilan) ; 227 (relecture de 343) ; 228 (désignation) ; 231 (méta-évaluation) ; 232 (stratégie) ; 233 (proposition 234) ; 234 (p002 NON gelé) ; 235 (HOLD) ; 236 (audit de 344) ; 237 (deux bancs invalides) ; 238 (désignation) ; 239 (v002 `executee`, sous-fil prototype CLOS) ; 240 (proposition 241) ; 241 (zéro exécution) ; 244 (proposition 245) ; 246 (proposition 247) ; 247 (baselines : fil CLOS sur l'issue (iii)) ; 249 (banc 348, LIVRABLE_HOLD) ; **251** (banc 350, LIVRABLE_REJECTED) ; **252** (bilan, clôture de p001 comme objet de mesure, proposition 253) ; **253** (relecture par graine de 350, méthodes) ; **254** (bilan, novelty-check, **proposition 255**, LIVRABLE_OK).

## Ce qu'on a établi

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

## Ce qu'on a établi en 231 à 238 (méta-évaluation, stratégie, protocole, instrumentation)

- **(231)** **Une étape close n'est pas une hypothèse tranchée** : **0 composition tranchée sur 3 questions** malgré **94 EXPERIMENT_VALID** ; **un outil qui échoue n'est pas une preuve d'absence** ; **le défaut d'écriture précède le nommage** ; **un intervalle étroit ne garantit pas une portée structurelle** ; **les statuts « invalide » prononcés au fil des tours sont périmés** ; **P1 SANS DÉCISION ⇒ LIVRABLE_HOLD**.
- **(232)** **protocole versionné p001** (quatre métriques, `seeds [0,1,2]`, `hash_runner` e4fb211cee5ebe04, promotion pareto) ; `retention` de p001 est **ABSOLUE** ; **les exigences doivent descendre au niveau INSTRUMENT** (R268) ; **un contraste apparié en graine peut ne rien localiser** (344).
- **(233)** Proposition 234 écrite et autonome ; **le défaut de p001 est un fait de PROTOCOLE** ; **une inférence peut être retirée plutôt que laissée ouverte**.
- **(234)** **p002 n'est PAS gelé** : geler aurait produit un **formulaire vide** (R268) ; **un défaut de protocole se lit dans le protocole** ; **ajouter une règle de plus n'est pas progresser**.
- **(235)** **« les bras de 344 ne diffèrent pas » RÉFUTÉ** ⇒ **les métriques décisives ne sont pas celles qui bougent** ; le **SENS** « mémoire associative à seuil de charge » est **TRANCHÉ** (AGP 1985, ≈ 0,138·N).
- **(236/237)** Registre des versions **VIDE** ; deux bancs **tous deux invalides** (345 : `--bras` et `--bruit_test_bits` jamais lus ; 346 : `identifiant_<m>`/`n_graines_discordantes_<m>` jamais mesurées) ; **une bit-égalité entre niveaux n'est pas une preuve que la métrique est morte — c'est d'abord un défaut de câblage** ; **l'identifiance s'évalue sur la GRILLE COMPLÈTE**.
- **(238)** **le canal d'exécution est un fait de CONTRAT** (seul `code.py` modifiable, le runner seule source de vérité) ; **« la difficulté réelle est procédurale » n'est PAS prouvée**.

## Ce qu'on a établi en 239 (exécution sous p001 : la candidate à table bornée)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

- **(239)** **La candidate a été soumise, le runner a exécuté, et il n'y a rien à lire** : **v002** au statut **`executee`**, **jamais `evaluee`**, référence courante **aucune**. Le sous-fil « faire tourner le prototype » est **CLOS** non par un échec, mais parce que **p001 ne publie pas ce que la question demande**.
- **(239)** **La cause est un fait d'ARTEFACT** : p001 ne déclare que **quatre métriques scalaires**, **sans dimension graine ni capacité, sans matrice tâche×tâche**.
- **(239)** **« Facteur inerte » n'est pas prononçable** ; **`retention` = 1.0 ne veut pas dire « rien n'a été oublié »** ; la limite déclarée de p001 est un **plafond déclaré, pas une borne démontrée**.

## Ce qu'on a établi en 241, 244, 246 et 247

- **(241)** **Une mission d'exécution peut se terminer sans une seule exécution** : **zéro run**, cycle 425 **VIDE**. **Un contrat non exécuté ne vaut pas un contrat refusé : il vaut zéro résultat.** **Une attestation unique n'atteste pas ce qu'on croit** ⇒ attestation **DOUBLE**.
- **(244)** **Le novelty-check situe le fil, il ne l'interdit pas** ; **deux réserves consignées AVANT lancement** ; **la session ne mesure rien**.
- **(246)** **La difficulté réelle du prototype n'est pas la plomberie du statut `evaluee`, c'est la non-informativité de p001** — inférence **VÉRIFIÉE dans son périmètre strict** ; **le remède se place avant la compétence**.
- **(247)** **Aucun chemin d'exécution des trois baselines (`mlp/`, `rejeu/`, `kv_table/`) sur p001 n'est exposé aux agents** : `lire_prototype` ne les nomme que comme **trois chemins de répertoires** ; `decrire_experience` n'en désigne **aucun** ; le code soumis s'exécute **une fois** dans `dev-*` et **n'est jamais ajouté à `banc/`**. Fil **CLOS sur l'issue (iii) d'I8**, **par défaut d'attestation**.
- **(247)** **Le quota n'était pas le blocage** (**6/6 disponibles**, **aucune consommée**). **Un chemin de répertoire n'est pas un point d'entrée** ; « absence d'instrument exposé » **≠** « `eval/` inaccessible » **≠** « les baselines n'existent pas ».
- **(247)** **Rien n'a été mesuré — et c'est publié comme tel** : aucun triplet par graine ⇒ ni dispersion, ni saturation ; **plafond nominal 1.0 DÉCLARÉ**. **Aucune convergence indépendante** : quatre voix, mêmes retours d'outil ⇒ répétition.

## Ce qu'on a établi en 249 (rendre memoire-test informatif : le banc 348)

- **(249)** **Réponse positive sur le critère (i) : le banc est INFORMATIF.** Expérience **348** (`dev-20261209-195823-444916`), **EXPERIMENT_VALID**, **18 enregistrements**, régime **B** ; **courbe par graine NON CONSTANTE** : `retention_pos3` = **0.50 / 1.00 / 0.50** à rec 0, **0.50 / 0.75 / 0.75** à rec 4, **0.00 / 0.25 / 0.00** à rec 8.
- **(249)** **La provenance des métriques a été portée par le contrat** : le banc **recalcule** `retention_pos1..3` (bornée [0,1] — I12 vérifiée) et publie **en regard** les MSE et l'agrégat p001, **jamais substitués** (I5). Point faible : sortie de `repondre` **non documentée**.
- **(249)** **Un mot de la mission a été pris en défaut** : `retention_pos_finale` **n'est pas** la dernière position antérieure — **identique à `retention_pos3`** ; l'agrégat p001 = moyenne pos1..pos2 ⇒ sous `n_taches=3`, **pos3 est la tâche courante** (R277).
- **(249)** **« La mémoire érode les tâches antérieures » RÉFUTÉ** : 348 appuie **« le rappel de la tâche la plus récente chute avec le recouvrement »**.
- **(249)** **Le seuil écrit d'avance n'est PAS atteint, et c'était attendu** : `pos2` de **signe opposé** graine 1, IC **touche zéro** ⇒ **« mesure lisible, pouvoir discriminant insuffisant à 3 graines »** ; successeur = **montée en graines**, **pas un quatrième banc**.
- **(249)** **A1 et A4 NON OBSERVÉS** ; `acquisition_pos3` = **0.5** à rec 8 avec pos1/pos2 ≥ 0.75 : **fait majeur non expliqué**. **Deux clauses non servies** : `n_bits_communs_effectifs` (I11) **absent** ; `temoin_canal` **constant à 1**. **H433 NON TESTÉE**. **LIVRABLE_HOLD** ; **0,7874 USD**.

## Ce qu'on a établi en 251 (banc 350 : 40 graines, rec 8 vs rec 0)

- **(251)** **Le contraste apparié rec 8 − rec 0 est DISTINGUABLE au sens du test exact** : à `n_taches = 3`, sur 40 graines, le test de permutation à retournement de signe rend p < 0.05. **Seul statut revendiqué** : ni « certifié », ni « preuve qualifiée » ; régime **B (EXPLORATION)**.
- **(251)** **Ce que cela NE dit PAS** : **rien** sur la robustesse ; **rien** dans 350 ne mesure l'« érosion ». L'appariement par graine de RNG est **non causal** (ρ = 0.10270).
- **(251)** **La session est REJETÉE au gate** : 350 est citée comme montrant un résultat sans être EXPERIMENT_VALID enregistrée ⇒ **aucun chiffre de 350 n'est opposable**. **P1 SOUTENUE** ; DRIFT_NONE ; **1,1119 USD**.
- **(251)** **Un nom de métrique peut emprunter une identité** : `retention_agregee_p001` **n'existe pas dans p001**.
- **(251)** **Une prévision écrite d'avance peut être fausse deux fois** (R274) : demi-largeur annoncée 0.098, support à **8** valeurs, sd **héritée, jamais calculée** ; valeur descriptive avec la sd observée : **0.0641**. **I5 réfuté**.
- **(251)** **Le diagnostic obligatoire est en partie muet** : l'**inter-motifs décroît**, l'**intra-motif bruitée est constante à 4.0** ⇒ **non informative**. Attribution causale **RETIRÉE** (R277).
- **(251)** **Deux mesures attendues manquent** : `retention_pos_finale` **absente** ; témoin `sans_memoire` **non informatif**. Lecture « effet des nuls » **RETIRÉE**. **Une extension non publiée n'est pas une rupture de protocole** : `bruit_test_bits` attesté mais **absent des lignes de métriques** ⇒ défaut de **traçabilité**.
- **(251)** **Rattachement à p001 clos par défaut d'instrument** : `seeds [0,1,2]`, plancher 2⁻³ = 0.125 ⇒ **incapable** d'atteindre p < 0.05 ; toute extension doit être **déclarée avant exécution** (I7.γ **non tranchée**).
- **(251)** **Question de fond ouverte** : **l'unité d'appariement** — graine de RNG ou motif ? Si l'échangeabilité pertinente est celle des motifs, la p actuelle **n'est pas la bonne p-value**.

## Ce qu'on a établi en 252 et 253 (bilan, puis relecture par graine)

- **(252)** **La mission a produit un livrable, pas un résultat** : **proposition 253 écrite, complète et autonome**, **P1 SOUTENUE** (11 décisions), **LIVRABLE_OK**, DRIFT_NONE, **0,7867 USD**.
- **(252)** **Le défaut de mesure de l'agrégat p001 est VÉRIFIÉ, pas supposé** : `retention_agregee_p001` = (pos1+pos2)/2 sur **120/120 lignes** ⇒ **l'agrégat ignore pos3**. **p001 est CLOS comme objet de mesure** ; la suite se place **sous p002** (encodeur).
- **(252)** **La question de l'unité d'échangeabilité est SOURCÉE sans être tranchée** : quatre sources [CLAIM_SUPPORTE] établissent que **le choix de l'unité expérimentale fonde la validité du test**, aucune ne tranche notre cas. **L'anti-entonnoir a été appliqué** : front neuf, pas un quatrième banc sur p001.
- **(253)** **Sur une métrique bornée [0,1], les paires au plafond sont CENSURÉES PAR CONSTRUCTION** : une paire dont la valeur de référence vaut 1.0 ne peut porter de différence positive ; la censure du signe est **BILATÉRALE** (R287, R288).
- **(253)** **Les différences par graine sont discrètes en multiples de 1/k** (k = 4 motifs) et **très asymétriques** (−0.75 ×3, −0.5 ×12, …) (R281) ; **18/40 paires censurées** est un **fait matériel recalculé** sur l'artefact validé, non tranché par débat (R286).
- **(253)** **Avant toute statistique de support, filtrer PAR TÉMOIN** : le support global mélange des témoins à variance nulle (`sans_memoire` = 0.0) ⇒ statistique globale **non interprétable** (R284). **L'unité « motif » est déjà moyennée** dans la métrique (R283). **Un flux RNG unique ne permet pas de « réinitialiser le bruit »** : scinder la RNG (R282).
- **(253)** **`dist_min_inter_motifs` = 3.40 / 2.00 / 0.75 ne sont pas des constantes de construction** mais des **moyennes par graine** : rec0 ∈ {0..5} (médiane 3), rec4 ∈ {0..3} (médiane 2), rec8 ∈ {0,1,2} (médiane 1) ; intra bruitée = 4.00 exactement sur 120 lignes. **Le banc 350 reste informatif mais graduellement dégradé** (3 > 2 > 1).

## Ce qu'on a établi en 254 (bilan, novelty-check, désignation de la suite)

- **(254)** **La mission a produit un livrable, pas un résultat** : aucune expérience soumise, aucun chiffre produit ; **proposition 255 écrite, complète et autonome** ; **P1 SOUTENUE** après sept tours NON_CONCLUANTE ; **FINAL_GATE LIVRABLE_OK** (13 contrôles PASS), DRIFT_NONE, aucun incident, **0,8296 USD** (66 appels, 16 recherches web).
- **(254)** **Le seuil I2 n'est PAS atteint au sens strict — et la proposition l'écrit ainsi** : les deux sources lues portent sur les **conditions de validité de la mesure** (format binaire préservant dtype et shape ; « stability gap » / moment d'évaluation), **zéro source** sur le mécanisme testé, **zéro source** tranchant la question de fond. C'est une correction rédactionnelle adoptée par tous les tours suivants, pas un désaccord résiduel.
- **(254)** **Un mécanisme publié ne peut pas être présenté comme un front neuf** : « projection aléatoire fixe + tête simple » est **déjà tranché dans son sens** (RanPAC, NeurIPS 2023 ; RanDumb, NeurIPS 2024) ⇒ recadrage I2(b) : seule la **localisation** (dimension, recouvrement) reste ouverte.
- **(254)** **La littérature contredit l'hypothèse implicite du montage** : en régime « hautement dimensionnel, faible nombre d'échantillons », le plus proche voisin se **dégrade** ; « la géométrie est triviale donc la projection ne peut pas nuire » n'est **pas** une prémisse sûre.
- **(254)** **Un théorème ne s'applique pas hors de son domaine** : l'inférence « d ∈ {16, 8, 4} ne franchit aucun régime JL » a été **retirée huit fois** puis **réouverte** au dernier tour — Johnson-Lindenstrauss porte sur **n points**, pas sur un protocole séquentiel bruité ; le paramètre décisif est le rapport d/d_in combiné à la **distance inter-motifs, non contrôlée**. Elle entre dans 255 comme **prédiction à réfuter**, jamais comme acquis.
- **(254)** **Le SENS « capacité critique d'une mémoire associative » est TRANCHÉ** (α_c ≈ 0.138·N) ⇒ non reproposable comme question de fond. **Le contrat de reprise a un précédent méthodologique** (égalité **exacte** au rechargement, distincte de la dérive numérique tolérée), mais **aucune source ne décrit la sérialisation d'une mémoire associative du prototype** ⇒ la question de fond reste **ouverte**.
- **(254)** **L'anti-entonnoir a été appliqué** : la suite n'est **ni** un quatrième banc sur p001, **ni** un affinage de KV × rejeu (quatre artefacts sans verdict ⇒ I2 interdit un cinquième banc), **ni** une reprise du fil rejeu × SI (clos, non tranchable sur P=17).
- **(254)** **Un désaccord consigné n'est pas une conclusion** : la durabilité « continuer d'apprendre après reprise » reste **non tranchée** ; aucune conclusion abusive n'a été publiée. Les précisions de code sont des **exigences de contenu** de la 255, pas des amendements d'invariants.

## Ce qui reste ouvert

- **L'unité d'appariement** (graine de RNG vs motif) : sourcée, **non tranchée** — elle conditionne le verdict de la 251.
- **La traçabilité du canal de bruit** : `bruit_bits`/`bruit_test_bits` absents de `metrics` ; exigence **prospective**.
- **La profondeur de l'agrégat** : nommer « profondeur 2 et 1 » ou ajouter `retention_pos_finale`.
- **Le rattachement à p001** : clos par défaut d'instrument **et** par défaut de mesure, sauf extension déclarée avant exécution.
- **Le mécanisme « bascule de voisinage »** (H433) : **non testé**. **Le compteur de recouvrement effectif** : non publié. **Le témoin canal alterné** : jamais satisfait.
- **Le format de `sortie` de `repondre`** : inconnu. **`acquisition_pos3` = 0.5 à rec 8** : fait majeur non expliqué.
- **L'exécution des baselines de p001** : aucune. **La saturation de p001** : déclarée, non observée. **Le gel de p002** : clauses non arrêtées.
- **La lecture de `eval/runner.py`** : jamais réalisée ⇒ HYPOTHÈSE. **L'interaction KV × rejeu** : réfutée comme « nulle » par le recalcul par graine de 330 ; non certifiée dans un montage propre.
- **La prédiction JL sur la dimension** : **à réfuter**, ce n'est pas un acquis (254).
- **La sérialisation/restauration d'une mémoire associative du prototype** : **aucune source lue** ne la décrit ; la durabilité après reprise reste une question de fond ouverte.

## Pourquoi c'est utile

Chaque mission a rendu l'erreur suivante moins probable. La 081 a montré qu'un banc peut être incapable par construction ; la 115 que c'est l'échelle du bloc qui compte ; la 149 qu'un banc validé et exécuté peut rendre des écarts muets ; la 191 qu'il faut tester la métrique dérivée, pas le contrat ; la 196 qu'en relisant **par graine** les primaires vivent ; la 199 que la clôture honnête se fait sur un résultat négatif propre ; la 201 qu'**écrire un témoin dans le fichier n'est pas l'exécuter** ; la 207 qu'un contrôle qui passe **n'est pas** un résultat ; la 213 que zéro sur toutes les cellules est une **définition**.

La 218 a ajouté trois leçons de **désignation** ; la 219, trois d'**attestabilité** ; la 221, quatre sur la **conclusion** ; la 223, trois sur la **mesure conjointe** ; la 224, trois de **désignation** ; la 226, trois de **bilan** ; la 228, quatre de **bilan par graine** ; la 231, quatre de **méta-évaluation** ; la 232, quatre de **stratégie** ; la 233, quatre de **désignation outillée** ; la 234, quatre de **rédaction de protocole** ; la 235, quatre d'**instrumentation de la mesure** ; la 237, quatre de **câblage et d'identifiance** ; la 238, quatre de **désignation sous contrainte de canal**.

La 239 ajoute quatre leçons d'**exécution sous protocole insuffisant** : (1) **un statut `executee` n'est pas un résultat** ; (2) **une clôture de sous-fil peut être un fait sur le PROTOCOLE** ; (3) **« inerte » exige la vivacité du facteur établie** ; (4) **un plafond déclaré n'est pas une borne démontrée**.

La 241 ajoute quatre leçons d'**attestation** ; la 244, quatre de **désignation** ; la 246, quatre d'**évaluation de prototype** ; la 247, quatre de **faisabilité instrumentale** ; la 249, quatre d'**informativité d'un protocole** ; la 251, quatre de **statistique pré-enregistrée** ; la 252, quatre de **désignation après bilan**.

La 253 ajoute quatre leçons de **statistique sur métrique bornée** : (1) **une paire au plafond est censurée par construction** — vérifier la censure avant le test du signe ; (2) **le support d'une métrique se lit par témoin**, jamais en mélangeant des témoins à variance nulle ; (3) **un chiffre contesté se tranche par recalcul**, pas par débat ; (4) **une métrique de précision sur k items a déjà moyenné ses items** — on ne peut pas redescendre à l'item.

La 254 ajoute quatre leçons de **désignation sous novelty-check** : (1) **un mécanisme publié n'est pas un front neuf** — le novelty-check recadre sur la localisation, il n'interdit pas le fil ; (2) **un théorème appliqué hors de son domaine ne fonde rien** — JL ne dit rien d'un protocole séquentiel bruité ; (3) **un novelty-check qui ne porte que sur les conditions de validité de la mesure ne satisfait pas le seuil** — et le dire vaut mieux que le maquiller ; (4) **une inférence contestée sans outil reste ouverte et visible** : elle entre dans la mission suivante comme prédiction à réfuter, pas comme acquis.

## Notes de vérification

Repères : 084 (240 VALID) ; 090 (245 INVALID, 244 VALID) ; 096 (250 VALID) ; 114/115/117 (266/268/270-271 VALID) ; 126 (278) ; 128 (282) ; 139 (NON_TESTEE) ; 147 (REJECTED) ; 149 (295 VALID) ; 183 (317/318 INVALID) ; 188 (2×2 CLOS) ; 191 (324 VALID) ; 193 (325/326 VALID) ; 197 (329) ; 199 (fil rejeu × SI CLOS) ; 201 (330 INVALIDE) ; 206 (331) ; 207 (332) ; 209 (333) ; 211 (334) ; 213 (335) ; 219 (337 INVALID) ; 221 (340) ; 223 (341) ; 225 (342 VALID) ; 226 : désignation pure ; 227 : relecture de 343 ; 228 : recalcul par graine de 330 ; 231 : méta-évaluation, HOLD ; 232 : stratégie ; 233 : LIVRABLE_OK ; 234 : p002 NON GELÉ ; 235 : HOLD ; 236 : registre VIDE, REJECTED ; 237 : deux bancs INVALID à 0 enregistrement ; 238 : HOLD ; 239 : v002 `executee`, sous-fil prototype CLOS ; 240 : HOLD ; 241 : zéro soumission ; 242 : HOLD ; 244 : LIVRABLE_OK ; 246 : LIVRABLE_OK ; 247 : aucun chemin d'exécution des baselines, LIVRABLE_OK, 0,7696 USD ; 249 : banc 348 VALID (18 enregistrements), LIVRABLE_HOLD, 0,7874 USD ; 251 : banc 350 (40 graines, rec 0 vs 8), LIVRABLE_REJECTED (`claims_experimentales`), 1,1119 USD, 95 valides non relues, 4 statuts périmés ; **252** : désignation pure, proposition 253 complète, P1 SOUTENUE (11/11), LIVRABLE_OK, 0,7867 USD ; **253** : relecture par graine de 350, R281–R288, P1 SOUTENUE, LIVRABLE_OK ; **254** : désignation pure, aucun acquis expérimental, proposition 255 complète, P1 SOUTENUE (SOUTENUE aux tours 8 à 15), FINAL_GATE LIVRABLE_OK (13 PASS), DRIFT_NONE, aucun incident, 0,8296 USD (66 appels, 16 recherches web), 96 valides non relues (66 à 350), aucun statut périmé.
