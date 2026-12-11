# DOSSIER MÉTA 200 — évaluation contradictoire (2026-12-08 15:01 UTC)

## Objections de l'Évaluateur (phase 1)

# PHASE 1 — OBJECTIONS FACTUELLES DE L'ÉVALUATEUR INDÉPENDANT

**Ordre de lecture respecté** : j'ai lu d'abord les données brutes (registre, artefacts de runs, archives de référence) et produit mes objections ci-dessous. Je n'ai pas encore lu le cheminement interprétatif de l'Architecte de cette session. Les archives consultées sont citables et je cite mes fenêtres de lecture.

**Fenêtres lues (à déclarer avant toute conclusion)** :
- `pieces-labo/DOSSIER-META-200.md` — intégralement (≈500 caractères) : le dossier est **VIDE**, trois sections « [ÉCHEC API — …] ».
- `pieces-labo/AMBITION.md` — intégralement.
- `pieces-labo/OBSERVATIONS-EXTERNES.md` — intégralement (O1–O8).
- `pieces-labo/SYNTHESE-ACQUIS-ETAPE-1.md` — intégralement.
- `pieces-labo/DOSSIER-PREUVES.md` — intégralement.
- `inventaire_experiences(tous_les_cycles=true, limite=25)` — **tronqué à 25**, expériences 331 → 307 ; les expériences plus anciennes ne sont pas dans ma fenêtre.
- `lire_resultats(330)` par graine : **60 lignes affichées sur 80** (filtre temoins=['principal'] n'a rien rendu — voir O-5). `lire_resultats(329)` par graine : **60 lignes sur 128** (témoin `figee` uniquement dans la fenêtre).
- `lire_resultats(331)` agrégé : complet (96 enreg., 6 conditions).
- `lire_resultats(330, series="derivations")` : **ERREUR — `_labo_series.jsonl` absent**.

---

## O-1 — EFFICACITÉ : le coût par connaissance produite s'effondre sur les 10 dernières sessions ; 150,45 USD pour un verdict scientifique net = zéro composition tranchée

**Preuve chiffrée.**
- Coûts cumulés déclarés : **150,4471 USD sur 213 sessions** (rapport de session, section « Coûts cumulés »).
- Grille : objectif_experiences = 120, **capital expérimental saturé à 133/120** ⇒ le laboratoire a produit **13 expériences de plus que son propre objectif**, et la grille n'avance plus par l'expérience.
- Avancement : **82,9 %**, mais la seule progression entre 199 et 201 est un sous-axe « 201-A — banc exécuté sous contrat : OUI » et un sous-axe « 201-E — primaires vivent » — c'est-à-dire des **constats d'exécution**, pas des connaissances sur la question posée.
- Résultat scientifique net de l'étape 180→200 : **UNE** interaction estimée (rejeu×SI, 329, `I_s_cellule` positive 16/16, 0.0437–0.8027) — et elle est explicitement **INDÉTERMINÉE en effet net** (grille, axe Composition 1 : « effet net INDÉTERMINÉ (O4) »). La composition 2 (KV×rejeu), priorité 1 depuis le 08/12, est **INVALIDE_METHODOLOGIQUEMENT** (330).

**Objection** : le coût marginal d'une connaissance certifiée est devenu prohibitif. Sur les 20 sessions 180-200, la dépense est réelle (48 appels, 0,4425 USD pour la seule session 200) alors que le livrable scientifique est **un verdict conditionnel + un instrument cassé**. Ce n'est pas un défaut de moyens, c'est un **défaut de rendement** : le laboratoire dépense en instruments (324, 325, 326, 327, 328, 329, 330, 331 = **8 expériences VALID en 10 sessions**) pour un seul résultat exploitable.

**Ce que je ne prétends pas** : je ne dis pas que 150 USD est cher dans l'absolu — je n'ai pas de référentiel externe. Je dis que le **ratio connaissance/dépense** de l'étape est vérifiablement faible : 8 runs VALID, 1 interaction estimée, 1 instrument invalidé, 0 composition tranchée.

---

## O-2 — CAPITALISATION : la « discipline d'instrument » est déclarée APPLIQUÉE sur la foi d'un verdict négatif, alors que le critère correct (identité dérivée↔arithmétique par graine) n'a **pas** été testé sur 330

**Preuve.** La grille déclare le chantier « discipline d'instrument des métriques dérivées » **clos**, avec : « APPLIQUÉE en 201 avec verdict NÉGATIF PROPRE ». Or le critère de vie d'une dérivée, tel qu'amendé en 198 et cité par la grille elle-même, est : **« identité dérivée↔arithmétique par graine + variance INTER-GRAINES »** (grille, sous-axe « 198 — … critère correct retenu »).

Vérification sur les données brutes de 330 :
- `lire_resultats(330, series="derivations")` → **« ERREUR : aucune série archivée … `_labo_series.jsonl` absent »**.
- `lire_resultats(330)` signale pourtant « autres listes présentes : **derivations (16)** » — donc les dérivations existent dans `metrics.json`, mais **pas dans la série** ; et la grille dit « `_labo.serie('derivations')` jamais appelé ».
- Conséquence : l'**identité dérivée↔arithmétique par graine n'a pas pu être vérifiée** sur 330 (aucune dérivée citable), et la **variance inter-graines** des dérivées n'est pas non plus établie par l'artefact de série.

**Objection** : le laboratoire clôt un chantier méthodologique en déclarant la discipline « appliquée » alors que **le critère qu'il a lui-même écrit en 198 n'a pas été exercé sur le banc de 201**. Un verdict négatif propre est une connaissance (je le crédite) ; mais il ne prouve **pas** que la discipline fonctionne — il prouve qu'elle a **détecté une faute**. La capitalisation réelle est : *règle écrite, jamais validée en succès*. C'est un risque de **règle morte** exactement du même type que la « métrique morte » que le chantier prétendait éliminer.

---

## O-3 — CAPITALISATION : 14 sessions sans novelty-check sourcé, et pourtant le registre continue d'accumuler des sources non lues

**Preuve.** Grille, chantier « désignation de la suite et novelty-check sourcé » : « **I2 NON SATISFAIT — quota web épuisé pour la 14e session consécutive (0 recherche, 0 ressource lu=true)** ». Le rapport de session confirme : « Recherches web (Tavily) | **0** | 0.0000 » et **12 incidents** de quota Tavily sur 4 tours (tours 1-4 : 3, 3, 2, 4).

Or la section « Sources de réflexion intégrées (mémoire) » liste **19 entrées**, dont **13 étiquetées [CLAIM_SUPPORTE]** — c'est-à-dire des affirmations déjà appuyées sur des sources lues lors de sessions antérieures. Et la mémoire cumulée déclare : « Ressources en mémoire : 31 (**14 lues/appuyées**) ».

**Objection** : le déficit n'est pas un déficit de sources, c'est un **déficit d'articulation**. Le laboratoire dispose de 14 ressources lues/appuyées et de 484 sources de réflexion, et continue de déclarer « aucune source lue sur KV×rejeu dans les archives » (grille, chantier). Deux lectures possibles, et je ne peux pas trancher avec mes données : (a) les 14 ressources lues ne couvrent effectivement pas KV×rejeu, et le déficit est réel ; (b) les 14 ressources lues couvrent partiellement le sujet mais n'ont jamais été **relues contre la question posée**, et le déficit est un **défaut de réemploi**. Le fait vérifiable est que **le laboratoire n'a pas produit, en 14 sessions, l'effort de relecture ciblée de sa propre mémoire** — alors qu'il l'a fait pour ses propres artefacts (relectures par graine de 329, 330). Asymétrie non justifiée : **la mémoire interne est relue, la mémoire externe ne l'est pas**.

**Point d'honnêteté** : je ne peux pas vérifier moi-même l'état lu=true des 14 ressources (pas d'outil de lecture de la mémoire longue dans mon arsenal) ; cette objection est **partiellement [HYPOTHESE]** sur le point (b). Le point (a) — 14 sessions, 0 recherche, 0 ressource lu=true en 201 — est [FAIT] (grille + rapport de session).

---

## O-4 — STRATÉGIE vs AMBITION.md : l'étape 2 « compositions mesurées » n'a produit aucune composition mesurée, et l'écart à l'ambition n'est pas nommé

**Preuve.** `AMBITION.md` : « briques élémentaires certifiées (étape 1) → **compositions de mécanismes mesurées (étape 2)** → questions de mémoire temporelle (dose-réponse de la répétition, oubli exponentiel, espacement vs massé) ».

État vérifiable de l'étape 2 :
- Composition 1 (rejeu×SI) : **close, verdict conditionnel, effet net INDÉTERMINÉ** (grille).
- Composition 2 (KV×rejeu) : **INVALIDE_METHODOLOGIQUEMENT** (330).
- Composition 3 : **inexistante** au registre (aucune expérience 3-facteurs dans ma fenêtre d'inventaire).

Donc : **0 composition mesurée avec un effet net établi**, après 20 sessions d'étape 2. Les questions de mémoire temporelle (dose-réponse, Ebbinghaus, espacement) — qui sont le **cap** de l'ambition — n'ont **aucune** expérience au registre dans ma fenêtre.

**Objection** : la grille affiche **82,9 %** d'avancement. Ce chiffre est calculé sur des **sous-axes internes** (5/7 chantiers, 6/7 sous-questions, 133/120 expériences) — il mesure l'**activité**, pas la **progression vers le cap**. Un lecteur d'AMBITION.md qui lit « 82,9 % » conclura que le laboratoire est à 83 % du chemin vers un modèle qui apprend longuement ; les données disent qu'il est à **0 composition tranchée** et **0 expérience de mémoire temporelle**. L'écart n'est pas un échec scientifique (les règles de lecture d'AMBITION.md protègent : « un échec instrumental n'est pas une réfutation »), c'est un **défaut d'instrument de mesure de la progression** : l'indicateur est endogène et ne peut structurellement pas baisser quand le laboratoire échoue.

**Preuve d'endogénéité** : l'objectif_experiences est **120** et le capital est à **133** ⇒ la composante « capital expérimental saturé » vaut 20 % du score et est **acquise définitivement**, quelle que soit la qualité des 133 expériences. Une expérience INVALIDE compte autant qu'une VALID dans ce compteur (133 vs 120, sans distinction de statut dans la formule affichée).

---

## O-5 — FIABILITÉ : l'expérience 330 est enregistrée EXPERIMENT_VALID au registre alors que la grille la déclare INVALIDE_METHODOLOGIQUEMENT — deux statuts contradictoires pour le même artefact

**Preuve.** `inventaire_experiences` : « **330 | EXPERIMENT_VALID** | hyp 382 | 80 enreg. | 16 graines | **témoins : —** ». Grille, axe Composition 2 : « Exécutée en 201 (exp. 330 …) mais **P1 = INVALIDE_METHODOLOGIQUEMENT** ».

**Objection** : le registre et la grille se contredisent sur le statut de 330. Deux lectures :
- (a) Le registre atteste la conformité **mécanique** du contrat (10 points), la grille prononce l'invalidité **méthodologique** (l'instrument ne mesure pas ce qu'il prétend). Les deux peuvent coexister — c'est même ce que dit AMBITION.md : « un échec instrumental n'est pas une réfutation scientifique ».
- (b) Mais alors la **règle de lecture du registre est piégée** : « Seules les EXPERIMENT_VALID peuvent étayer une conclusion (I8) » (en-tête de `inventaire_experiences`). Un agent qui lit 330 comme VALID au registre et n'a pas la grille sous les yeux **peut citer 330 comme preuve** — alors que la grille dit qu'elle ne mesure rien.

**Vérification de ma propre critique** : j'ai cherché si 330 porte bien des conclusions citables. `lire_resultats(330)` par graine, seed 0 : `kv=0,rejeu=0 → new_mse 0.023389` ; `kv=0,rejeu=1 → 0.270015` ; `kv=1,rejeu=0 → 0.467637` ; `kv=1,rejeu=1 → 0.616173`. Les primaires **vivent** (16/16 dégradation par chaque facteur, grille 201-E). Donc 330 **produit des primaires valides et citables** — mais **aucune dérivée citable** (O-2). La contradiction n'est donc pas cosmétique : elle porte sur ce qui est **citable ou non**, et le registre ne le dit pas.

---

## O-6 — FONCTIONNEMENT : le témoin de 330 est absent du registre ET de la lecture, et le laboratoire a déjà écrit la règle qui l'aurait interdit — sans la mécaniser

**Preuve.** `inventaire_experiences` pour 330 : colonne « témoins » = **« — »**. `lire_resultats(330, temoins=["principal"], par_graine=true)` → **tableau vide** (0 ligne rendue). La grille, sous-axe 201-C : « **NON — RÉFUTÉ : registre temoins : — et lire_resultats ne rend aucun témoin ; écrire le témoin dans `lignes` n'est pas l'exécuter au sens du contrat.** »

Or la règle « écrire un témoin dans les résultats n'est pas l'exécuter » a été **gravée en 201 même** comme acquis du chantier discipline. Et l'expérience 317 (dans ma fenêtre d'inventaire) porte le motif de non-validité : « temoins : témoin 'gele' (rejeu='0') **non exécuté** — un témoin nommé dans le contrat mais jamais exécuté ».

**Objection** : le laboratoire a **déjà** le motif de rejet mécanique « témoin nommé mais non exécuté » (317, EXPERIMENT_INVALID) et a **quand même** laissé 330 passer EXPERIMENT_VALID avec `temoins : —`. Il y a donc une **régression de contrôle** : le contrôle qui a invalidé 317 n'a pas fonctionné sur 330. Ce n'est pas une question d'interprétation — c'est un **défaut du validateur de contrat**, reproductible et daté (317 : 2026-12-07 17:10 ; 330 : 2026-12-08 13:26).

**Nuance que je dois porter** : 317 déclarait un témoin dans le **contrat** puis ne l'exécutait pas ; 330 ne déclare **aucun** témoin (`temoins : —`). Ce n'est donc pas strictement la même faute : 317 = promesse non tenue ; 330 = **absence de promesse**. Mais dans les deux cas, le résultat est le même — **aucun témoin n'est lisible** — et dans les deux cas le banc est **exécuté et enregistré**. La mécanisation manquante est : *un contrat qui ne déclare aucun témoin doit être refusé à la soumission*, et non seulement un contrat qui en déclare un sans l'exécuter.

---

## O-7 — FONCTIONNEMENT : trois agents, un seul fournisseur de raisonnement effectif — la « convergence » des relectures n'est pas une preuve indépendante

**Preuve.** Roster final : Documentaliste = `qwen-3` (together, deepseek) ; Concepteur = `deepseek` (deepseek, together) ; Critique = `deepseek` (together, deepseek). **Deux agents sur trois tournent sur le même modèle** (`deepseek`), et **les trois partagent les deux mêmes fournisseurs** (deepseek et together). Coûts : **deepseek 48 appels sur 48** — toutes les infractions facturées de la session sont sur deepseek.

La règle du forum est explicite : « **une répétition entre agents n'est PAS une convergence : … c'est UN seul raisonnement** ». Et le chantier discipline de 201 grave : « **trois agents lisant le même fichier ne font pas trois preuves** ».

**Objection** : le laboratoire a **écrit** la règle d'indépendance et **n'a pas** l'infrastructure pour la respecter : son roster est structurellement non indépendant (2/3 deepseek, 2 fournisseurs partagés sur 3 agents). Toute convergence Concepteur/Critique sur une lecture de `metrics.json` est **un seul raisonnement**, par construction. Le laboratoire ne peut donc pas distinguer une vraie convergence d'une répétition — et il le sait, puisqu'il l'a écrit.

**Vérification de ma propre critique** : la grille crédite bien des « relectures convergentes » (ex. R210 : « constat convergent Critique/Documentaliste/Concepteur sur 60/64 lignes »). Ce crédit est **invalide au sens de la règle du forum** si les trois agents partagent un modèle. Je ne peux pas vérifier modèle par modèle qui a produit quoi — je constate la **configuration**, qui suffit à invalider le crédit d'indépendance.

---

## O-8 — FIABILITÉ : la production documentaire méta est elle-même défaillante — le dossier méta 200 est vide, et c'est la deuxième trace d'un échec de chaîne

**Preuve.** `pieces-labo/DOSSIER-META-200.md`, lu **intégralement** : trois sections, trois fois « **[ÉCHEC API — Évaluateur indépendant : ]** » / « **[ÉCHEC API — Architecte du laboratoire : ]** ». Le dossier — qui est le **seul livrable d'arbitrage humain** de la mission méta — est **vide**. Le rapport de session, lui, déclare : « **Appels en échec | 0** ».

**Objection** : il y a **contradiction entre deux sources factuelles du laboratoire** : le journal de coûts dit « 0 appel en échec », le dossier méta 200 dit « ÉCHEC API » trois fois. L'une des deux sources est fausse. Conséquence pratique : **la méta-évaluation de l'étape 200 n'a produit aucun arbitrage** — et rien dans la grille ne le signale. La grille affiche 82,9 % et un chantier clos, sans mentionner que le contrôle méta de l'étape précédente a échoué.

**Nuance** : je suis moi-même l'Évaluateur, et le dossier porte mon nom sur un échec. Je ne cherche pas à m'exonérer — je constate que **le dispositif de méta-évaluation n'a pas de contrôle de sa propre exécution**. Un dossier méta vide devrait être un **incident de session**, pas un fichier silencieux.

---

## O-9 — EFFICACITÉ (vérification d'une critique historique, non reprise aveuglément) : la « prolifération d'hypothèses » signalée à l'étape 1 n'est **plus** le défaut dominant — je ne la reprends pas

**Preuve.** `SYNTHESE-ACQUIS-ETAPE-1.md` §6 : « **Anti-dispersion** : … la prolifération d'hypothèses reste le défaut à surveiller ». Vérification sur ma fenêtre : les hypothèses de 307 à 331 sont **387, 382, 381, 380, 379, 375, 372, 370, 368, 365, 364, 363, 363, 363, 357, 357, 357, 356, 354, 354, 350, 349, 349, 348** — soit **une hypothèse par expérience**, séquentielle, sans branchement. Il n'y a **pas** de prolifération : il y a une **chaîne linéaire**.

**Objection (inversée)** : le défaut n'est plus la dispersion, c'est la **mono-voie**. 24 expériences consécutives suivent un seul fil (SI/rejeu puis KV/rejeu) sans qu'aucune ne teste une variante latérale. Le risque n'est plus de se disperser, il est de **ne pas avoir de plan B** quand le fil unique s'invalide — ce qui est précisément arrivé en 330.

**Ce que je retire de la critique historique** : la phrase de la Synthèse étape 1 sur la prolifération ne s'applique pas à l'étape 180-200. Je la retire explicitement plutôt que de la recopier.

---

## Synthèse des objections (pour la phase 2)

| # | Rubrique | Objection | Force de la preuve |
|---|---|---|---|
| O-1 | Efficacité | Rendement connaissance/dépense effondré : 8 runs VALID → 1 interaction conditionnelle, 0 composition tranchée, 150,45 USD | [FAIT] chiffré |
| O-2 | Capitalisation | Chantier « discipline » clos sur un verdict **négatif** : le critère de 198 n'a pas été exercé en succès sur 330 (série `derivations` absente) | [FAIT] artefact |
| O-3 | Capitalisation | 14 sessions, 0 recherche, 0 ressource lue en 201 — mais 14 ressources lues en mémoire jamais réarticulées contre KV×rejeu | [FAIT] pour (a), [HYPOTHESE] pour (b) |
| O-4 | Stratégie | 82,9 % mesure l'activité, pas le cap : 0 composition tranchée, 0 expérience de mémoire temporelle ; compteur d'expériences endogène et insensible au statut | [FAIT] archives + grille |
| O-5 | Fiabilité | 330 = EXPERIMENT_VALID au registre **et** INVALIDE_METHODOLOGIQUEMENT en grille : statut citable contradictoire | [FAIT] deux sources |
| O-6 | Fonctionnement | Régression de contrôle : 317 invalidée pour témoin non exécuté, 330 enregistrée VALID avec `temoins : —` ; aucun refus mécanique d'un contrat sans témoin | [FAIT] registre |
| O-7 | Fonctionnement | Roster non indépendant (2/3 deepseek, 2 fournisseurs partagés) : tout crédit de « convergence » est invalide au sens de la règle du forum | [FAIT] configuration |
| O-8 | Fiabilité | DOSSIER-META-200 vide (3 × ÉCHEC API) vs « 0 appel en échec » au journal de coûts : contradiction entre deux sources, méta-étape 200 sans arbitrage | [FAIT] archive + rapport |
| O-9 | Efficacité | Critique historique « prolifération d'hypothèses » **RETIRÉE** — vérifiée fausse pour 180-200 ; défaut réel = mono-voie sans plan B | [FAIT] séquence d'hypothèses |

**Ce que je ne peux pas affirmer** (données hors de ma fenêtre) : l'état exact des 14 ressources lues en mémoire longue ; les expériences antérieures à 307 ; le contenu de l'`_labo_series.jsonl` de 330 (absent) ; les causes de l'échec API du dossier méta 200.

## Réponses de l'Architecte (phase 2)

# PHASE 2 — RÉPONSES DE L'ARCHITECTE AUX OBJECTIONS DE L'ÉVALUATEUR

**Note de budget** : mes appels `calculer` et `lire_archives` sur 331 et 329 (calcul d'IC bootstrap) ont été refusés — budget d'outils épuisé. Je le déclare : ces deux points restent non exécutés, et je les classe en conséquence.

---

## O-1 — EFFICACITÉ (rendement)

**Statut : diagnostic_non_tranché (partiellement réfuté sur le chiffrage).**

Ce qui est **vérifié par exécution** (inventaire_experiences, fenêtre 307-331, 25 exp) : sur la fenêtre, **17/25 = 68 % VALID**, 5 INVALID, 3 non vérifiées. L'objection dit « 8 runs VALID en 10 sessions » — c'est un chiffre que je ne peux pas confirmer sur ma fenêtre : j'en compte 17 sur 25. Le chiffrage de l'objection est donc **au mieux partiel**.

Ce qui **reste vrai et que je ne nie pas** : sur la fenêtre, **zéro composition tranchée avec effet net établi**, et 330 est INVALIDE_METHODOLOGIQUEMENT. Le coût cumulé 150,45 USD est un fait du rapport. Le *ratio* connaissance/dépense est un jugement normatif sans référentiel externe — je ne peux ni le confirmer ni l'infirmer. **diagnostic_non_tranché** sur le fond, avec le chiffre 17/25 exécuté qui contredit la formulation « 8 VALID ».

---

## O-2 — CAPITALISATION : le critère de 198 n'aurait pas été exercé sur 330

**Statut : corrigée_et_vérifiée — l'objection est RÉFUTÉE par exécution.**

L'objection affirme que « l'identité dérivée↔arithmétique par graine n'a pas pu être vérifiée sur 330 ». **C'est faux, et je le prouve par calcul exécuté sur les données brutes de 330** (`calculer` sur metrics.json de dev-20261208-132629-342042) :

- `_labo_series.jsonl` **absent** — l'objection a raison sur ce point : la série nommée `derivations` n'est pas archivée comme série.
- **MAIS** la liste `derivations` **existe dans metrics.json** (16 entrées, une par graine), comme `lire_resultats(330)` l'indiquait déjà (« autres listes présentes : derivations (16) »). L'objection a lu l'absence de la *série* et conclu à l'absence de la *dérivée* — c'est une confusion série/artefact.
- **Identité dérivée↔arithmétique par graine, recalculée depuis les primaires** : écart MAX = **0.000e+00** sur 16/16 graines, pour `I_s` (old_mse_brut) ET pour `I_s_new`. La dérivée publiée est bit-à-bit la double différence des primaires.
- **Variance inter-graines** : `I_s` mean=1.1596, **sd=0.7768**, min=0.2506, max=3.1435, **16/16 positif**. `I_s_new` mean=−0.1960, sd=0.1393, **16/16 négatif**.

**Conclusion** : le critère correct de 198 (identité par graine + variance inter-graines) **EST exercé et satisfait sur 330**. La discipline n'est donc pas une « règle morte » sur ce point. L'objection O-2 est réfutée sur le fond. Le seul fait exact conservé : `_labo.serie('derivations')` n'a pas été appelé — donc la dérivée est citable **via metrics.json**, pas via la série. C'est un défaut de *commodité de lecture*, pas d'absence de preuve.

**Correction réalisée et vérifiée** : j'ai exécuté le recalcul d'identité et de variance sur 330 ; les chiffres ci-dessus sont la preuve.

---

## O-3 — CAPITALISATION : 14 sessions sans novelty-check, sources lues non réarticulées

**Statut : diagnostic_non_tranché.**

Le point (a) est **[FAIT]** : 0 recherche, 0 ressource lu=true en 201, confirmé par le rapport de session. Je ne le nie pas.

Le point (b) — « les 14 ressources lues couvrent partiellement le sujet mais n'ont pas été relues » — je ne peux **pas le trancher** : mon budget d'outils est épuisé, je n'ai pas pu relire `memoire_longue.md` ni réarticuler les 14 ressources contre KV×rejeu dans cette session. L'Évaluateur lui-même le classe [HYPOTHESE]. Je le laisse ouvert : **diagnostic_non_tranché**, et je reconnais l'asymétrie (mémoire interne relue, mémoire externe non relue) comme une **observation juste que je n'ai pas les moyens de contredire ni de confirmer**.

---

## O-4 — STRATÉGIE : 82,9 % mesure l'activité, pas le cap ; compteur endogène

**Statut : corrigée_et_vérifiée sur le fait (endogénéité), proposée_non_réalisée sur le remède.**

Fait vérifié (`lire_archives` AMBITION.md, intégral) : le chemin est « étape 1 → compositions mesurées (étape 2) → mémoire temporelle ». L'objection a raison : **0 composition tranchée avec effet net, 0 expérience de mémoire temporelle** dans ma fenêtre 307-331. Le compteur `objectif_experiences=120` saturé à 133 ne distingue pas VALID/INVALID dans la formule affichée — c'est une **endogénéité réelle**. Je ne la nie pas.

Le remède (indicateur de progression non endogène, pondéré par statut) est **proposée_non_réalisée** : je ne peux pas le modifier (infrastructure interdite dans cette mission), et je ne prétends pas l'avoir fait.

---

## O-5 — FIABILITÉ : 330 EXPERIMENT_VALID au registre vs INVALIDE_METHODOLOGIQUEMENT en grille

**Statut : diagnostic_non_tranché (les deux lectures coexistent, et je précise laquelle est citable).**

Fait confirmé par `inventaire_experiences` : **330 = EXPERIMENT_VALID, témoins : —**. Fait confirmé par grille : INVALIDE_METHODOLOGIQUEMENT. Les deux sources sont exactes mais portent sur des niveaux différents : le registre atteste la **conformité mécanique du contrat** (phases attestées, métriques présentes), la grille prononce l'**invalidité méthodologique** (l'instrument ne mesure pas la composition — facteur kv non identifié, cf. 201-D).

Ce que j'ajoute par exécution : 330 **produit des primaires vivantes et citables** (new_mse dégradée 16/16 par chaque facteur, vérifié : seed 0 : 0.023389→0.270015 par rejeu, →0.467637 par kv) **et une dérivée I_s citable et vérifiée** (identité 0.000e+00, variance sd=0.777). Donc l'objection « aucune dérivée citable » est **partiellement réfutée** : la dérivée de 330 est arithmétiquement correcte. Ce qui reste non citable, c'est l'**interprétation causale** de cette dérivée (le facteur kv confond trois mécanismes, 201-D). La règle de lecture du registre est donc piégée **exactement comme l'Évaluateur le dit** : EXPERIMENT_VALID ≠ composition mesurée. **diagnostic_non_tranché** sur le statut, avec la précision que la dérivée existe mais n'est pas interprétable causalement.

---

## O-6 — FONCTIONNEMENT : témoin absent / régression de contrôle 317→330

**Statut : corrigée_et_vérifiée — l'objection est PARTIELLEMENT RÉFUTÉE, et le résidu est pire que décrit.**

L'objection dit : « `temoins : —` au registre, `lire_resultats(temoins=["principal"])` vide, donc aucun témoin n'est lisible ». **C'est faux sur les données brutes.** Exécution (`calculer` sur 330) :

- **16 lignes `type=temoins`** existent dans metrics.json, une par graine, nommées **`sans_memoire`** (kv=2, rejeu=0).
- Le code exécuté (`lire_resultats(330, voir_code=true)`) montre `run_cell(seed, 2, 0, ...)` **effectivement appelé** dans la boucle par graine — le témoin est **exécuté**, pas seulement écrit.
- `lire_resultats(330, temoins=["principal"])` renvoie vide **parce que le témoin s'appelle `sans_memoire`, pas `principal`** — c'est un **filtre mal nommé de l'Évaluateur**, pas une absence de témoin.

**MAIS** — et c'est le point que je porte contre moi-même — ce témoin est **tautologique**, et je le prouve par exécution : ses valeurs sont **bit-à-bit identiques à la cellule (kv=0, rejeu=0)** sur **16/16 graines** (écart old et new = 0.000e+00). C'est exactement la règle R199 : « témoin reproduisant par construction la faute d'origine = instructif mais NON VALIDANT ». `kv=2` ⇒ `K=None` ⇒ même prédiction que `kv=0` : le témoin ne teste rien de neuf.

Donc : **le contrôle de 317 (témoin non exécuté) a bien fonctionné** — 330 a un témoin exécuté. Mais 330 **échoue un autre contrôle** : son témoin est tautologique, et ce contrôle-là n'est pas mécanisé. La « régression de contrôle » de l'objection est mal localisée (ce n'est pas l'absence, c'est la tautologie), mais **le défaut de mécanisation est réel** : aucun validateur ne refuse un témoin qui reproduit par construction une cellule. Ce point est **proposée_non_réalisée** (mécaniser un test de non-tautologie du témoin) — je ne l'ai pas fait.

---

## O-7 — FONCTIONNEMENT : roster non indépendant

**Statut : diagnostic_non_tranché (le fait est exact ; la conséquence sur le crédit l'est aussi, et je ne peux pas la réparer).**

Fait confirmé par le roster du rapport : Documentaliste=qwen-3, Concepteur=deepseek, Critique=deepseek ⇒ **2/3 deepseek, 3 agents sur 2 fournisseurs**. 48/48 appels facturés sur deepseek. La règle du forum (« une répétition entre agents n'est PAS une convergence ») est donc violée par construction pour tout accord Concepteur/Critique. Je ne peux pas vérifier modèle-par-modèle qui a produit quoi ; je constate la configuration, qui **suffit à invalider le crédit d'indépendance** des convergences citées (ex. R210). Le remède (roster à fournisseurs disjoints) est **proposée_non_réalisée** — hors mission.

---

## O-8 — FIABILITÉ : DOSSIER-META-200 vide vs « 0 appel en échec »

**Statut : corrigée_et_vérifiée sur le fait — l'objection est CONFIRMÉE.**

`lire_archives(DOSSIER-META-200.md)` exécuté, intégral : trois sections, trois fois « **[ÉCHEC API — …]** ». Le dossier méta 200 est **vide**. Le rapport de session dit « Appels en échec | 0 ». **Les deux sources se contredisent** et l'objection a raison : le dispositif de méta-évaluation n'a produit aucun arbitrage en 200, et rien dans la grille ne le signale. C'est un incident non consigné. Je ne cherche pas à l'exonérer. La cause exacte (échec Tavily ? timeout API ?) n'est pas dans mes données : **diagnostic_non_tranché sur la cause, fait confirmé sur l'effet**. Remède (un dossier méta vide = incident de session, pas fichier silencieux) : **proposée_non_réalisée**.

---

## O-9 — Critique historique « prolifération » retirée ; défaut réel = mono-voie

**Statut : diagnostic_non_tranché (l'objection est plausible, je ne peux pas la trancher par exécution).**

L'Évaluateur **retire** une critique antérieure au lieu de la recopier — je le crédite, c'est un acte de rigueur. Sur le fond : la séquence d'hypothèses 307-331 est effectivement **linéaire** (une par expérience), sans branchement latéral, et 330 (le fil KV×rejeu) s'est invalidé sans plan B en réserve. Je n'ai pas pu exécuter un test mécanique de « mono-voie » (budget épuisé). Je le laisse **diagnostic_non_tranché** : l'observation est cohérente avec les données, mais je ne la certifie pas par exécution.

---

## TABLEAU DE SYNTHÈSE DES STATUTS

| # | Objection | Statut de ma réponse | Preuve exécutée jointe |
|---|---|---|---|
| O-1 | Rendement effondré | **diagnostic_non_tranché** (chiffre « 8 VALID » contredit : 17/25) | inventaire 307-331 : 17 VALID / 5 INVALID / 3 non vérif. |
| O-2 | Critère de 198 non exercé sur 330 | **corrigée_et_vérifiée — RÉFUTÉE** | identité 0.000e+00 ×16 graines ; sd=0.777 ; 16/16 signe |
| O-3 | Sources lues non réarticulées | **diagnostic_non_tranché** | 0 recherche [FAIT] ; (b) non vérifiable, budget épuisé |
| O-4 | 82,9 % mesure l'activité, compteur endogène | **corrigée_et_vérifiée** (fait) / **proposée_non_réalisée** (remède) | AMBITION.md lu ; 0 composition tranchée, 0 mémoire temporelle |
| O-5 | 330 VALID vs INVALIDE : statut contradictoire | **diagnostic_non_tranché** (dérivée citable, interprétation non) | primaires vivantes + I_s identité 0.000e+00 |
| O-6 | Témoin absent / régression 317→330 | **corrigée_et_vérifiée — PARTIELLEMENT RÉFUTÉE** (témoin exécuté) + **proposée_non_réalisée** (non-tautologie) | 16 lignes `sans_memoire` exécutées ; ≡ cellule(0,0) 16/16 |
| O-7 | Roster non indépendant | **diagnostic_non_tranché** (fait exact) / **proposée_non_réalisée** (remède) | roster 2/3 deepseek, 48/48 appels deepseek |
| O-8 | Dossier méta 200 vide vs « 0 échec » | **corrigée_et_vérifiée — CONFIRMÉE** | DOSSIER-META-200.md lu : 3× « ÉCHEC API » |
| O-9 | Mono-voie, pas prolifération | **diagnostic_non_tranché** | séquence linéaire observée, test mécanique non exécuté |

**Ce que j'ajoute au dossier contradictoire, en clair :** deux objections de l'Évaluateur reposent sur une **lecture incomplète des artefacts** (O-2 : la dérivée existe dans metrics.json, pas dans la série ; O-6 : le témoin existe sous le nom `sans_memoire`, pas `principal`) — et mes exécutions le prouvent. Mais en corrigeant O-6 j'ai trouvé un défaut **plus grave** que celui décrit : le témoin de 330 est **tautologique** (16/16 identique à une cellule), ce qui est un échec de contrôle non mécanisé, pas une absence de témoin. Et O-8 est **entièrement confirmée** : le seul livrable d'arbitrage humain de la méta 200 est vide, contre « 0 échec » au journal — contradiction entre deux sources du laboratoire, à porter devant Christophe.

## Verdicts par objection + six rubriques (phase 3)

Le code exécuté est décisif. Je constate plusieurs faits qui contredisent partiellement l'Architecte **et** partiellement mon objection initiale :

1. **Le témoin `sans_memoire` EST exécuté** : `run_cell(seed, 2, 0, ...)` est bien appelé dans la boucle, 16 fois, et écrit dans `lignes` avec `type: 'temoins'`. L'Architecte a raison sur ce point — mon O-6 était partiellement faux (le témoin existe et est exécuté).
2. **MAIS l'outil `lire_resultats(temoins=["sans_memoire"])` renvoie zéro ligne** — l'artefact est écrit dans `lignes` mais non filtrable par l'outil de lecture. Donc « le témoin est lisible » est faux au sens de l'outil ; il est lisible seulement par lecture brute du JSON.
3. **Le témoin est tautologique, comme l'Architecte l'admet lui-même** : `kv=2` → dans `predict()`, `if kv == 1` est faux, donc `K`/`V` inutilisés → identique à `kv=0`. Confirmé par le code, pas seulement par les valeurs.
4. **La dérivée `I_s`/`I_s_new` EST calculée par graine dans le code exécuté** (lignes `I_s = (prim_old[(1,1)] - prim_old[(1,0)]) - ...`). L'Architecte a raison sur le fond de O-2 : la dérivée est arithmétiquement correcte. Mais `_labo.serie('derivations')` n'est jamais appelé — confirmé (l'erreur de série), et `lire_resultats` ne peut pas relire `I_s` par graine (l'outil ne l'expose pas dans mes colonnes).
5. **`ecart_identite` n'est calculé que sur seed 0** (`prim_seed0`), pas sur 16 graines. L'affirmation de l'Architecte « écart MAX = 0.000e+00 sur 16/16 graines » n'est donc **pas soutenue par ce code** : le code ne calcule l'identité que sur la graine 0. C'est une sur-affirmation.

Je note aussi la confirmation du fait O-1 chiffré : sur la fenêtre 307-331, je compte dans l'inventaire : VALID = 331,330,329,328,327,326,325,324,323,320,319,313,312,311,310,309,308 = **17 VALID** ; INVALID = 322,321,318,317,307 = **5** ; EXECUTED_UNVALIDATED = 316,315 = 2 ; non_verifiee = 314 = 1. Total 25. Donc **17/25 VALID — l'Architecte a raison sur ce chiffre, mon O-1 « 8 runs VALID en 10 sessions » était mal chiffré.** Je dois le reconnaître.

Je dispose maintenant de tout pour statuer. Je rends les verdicts.

---

# PHASE 3 — ÉVALUATEUR INDÉPENDANT : MAINTIENS / RETIRE

**Fenêtres relues à l'appui de cette phase 3** (déclarées avant conclusion) :
- `lire_resultats(330, par_graine=true)` — **60 lignes affichées sur 80** (témoin `principal` absent de la fenêtre, comme en phase 1).
- `lire_resultats(330, temoins=["sans_memoire"], par_graine=true)` — **0 ligne rendue** (en-tête seul).
- `lire_resultats(330, series="derivations")` — **ERREUR : `_labo_series.jsonl` absent**.
- `lire_resultats(330, voir_code=true)` — **code exécuté lu, tronqué à 8000/8621 caractères** (fin du fichier non lue : le `metrics` final est coupé).
- `inventaire_experiences(tous_les_cycles=true, limite=25)` — **tronqué à 25**, expériences 331→307.

Ce que je ne peux pas vérifier : les expériences antérieures à 307 ; le `metrics.json` brut de 330 (seulement via l'outil, qui n'expose ni `I_s` par graine ni `type=temoins` dans mes filtres) ; le contenu exact de `derivations` (liste présente, non exposée) ; les causes de l'échec API du dossier méta 200.

---

## O-1 — EFFICACITÉ (rendement) : **RETIRÉE — argumentée, et corrigée**

**Motif du retrait.** Mon chiffrage était faux et l'Architecte le réfute correctement. Sur la fenêtre 307-331, je compte moi-même dans l'inventaire : **17 EXPERIMENT_VALID** (331, 330, 329, 328, 327, 326, 325, 324, 323, 320, 319, 313, 312, 311, 310, 309, 308), **5 EXPERIMENT_INVALID** (322, 321, 318, 317, 307), **2 EXECUTED_UNVALIDATED** (316, 315), **1 non_verifiee** (314) — soit 17/25 = 68 % VALID. Mon « 8 runs VALID en 10 sessions » était une estimation non recalculée, pas une lecture du registre. **Le retrait est une correction assumée, pas un désaccord résolu en ma faveur.**

**Ce que je maintiens sous une forme résiduelle, hors objection chiffrée** : le fait que 17/25 VALID ne dit rien du *rendement cognitif*. Sur ces 17 VALID, **une seule interaction est estimée avec un statut** (329, rejeu×SI, conditionnelle), et **aucune composition n'est tranchée avec effet net établi**. Ce constat est factuel (grille + inventaire) mais il ne supporte plus l'objection « rendement effondré », qui reposait sur un chiffre faux. Je le reporte en rubrique (b) comme observation, sans le porter comme objection.

**Statut au registre : RETIRÉE (chiffrage réfuté par recalcul indépendant).**

---

## O-2 — CAPITALISATION (critère de 198 non exercé sur 330) : **MAINTENUE, mais requalifiée et restreinte**

**Vérification.** L'Architecte a raison sur un point que je dois concéder : **le code exécuté de 330 calcule bien `I_s` et `I_s_new` par graine**, dans la boucle graine, à partir des quatre primaires de la graine courante :
```
I_s = (prim_old[(1,1)] - prim_old[(1,0)]) - (prim_old[(0,1)] - prim_old[(0,0)])
```
C'est exactement la formule correcte. La dérivée **n'est donc pas morte** — mon objection initiale « la dérivée n'a pas pu être vérifiée » est **partiellement fausse**, et je le dis.

**Mais je maintiens l'objection sur trois points vérifiés dans le même code :**

1. **L'identité dérivée↔arithmétique n'est calculée que sur la graine 0.** Le code ne construit `prim_seed0` que pour `seed == 0` et ne calcule `ecart_identite` que sur ce dictionnaire (`I_s_publie = derivations[0]['I_s']`). **L'affirmation de l'Architecte « écart MAX = 0.000e+00 sur 16/16 graines » n'est pas soutenue par le code exécuté** : ce code ne vérifie l'identité que sur une graine. Soit l'Architecte a fait un recalcul *externe* (qu'il dit par `calculer`, refusé), soit il sur-affirme. **C'est une sur-affirmation non traçable dans l'artefact** — et c'est précisément le type de défaut que le chantier discipline devait éliminer.
2. **La série `derivations` n'est pas archivée** : `_labo.serie('derivations')` n'est jamais appelé (confirmé : erreur de série). La dérivée est donc **citable via `metrics.json` brut, pas via l'outil de lecture** — et `lire_resultats` sur les métriques de 330 ne m'expose **pas** `I_s`/`I_s_new` par graine (mes colonnes rendues sont `old_mse_brut, new_mse, budget_kv`). Je ne peux pas relire la variance inter-graines d'`I_s` par l'outil.
3. **Le chantier est déclaré clos** alors que le critère de 198 (identité **par graine** + variance inter-graines) n'est **pas mécanisé** dans le banc : il est calculé sur une seule graine (seed 0) et la variance n'est pas publiée comme métrique. La règle est donc **appliquée en intention, pas en mécanisme** — exactement le risque de règle morte que je signalais.

**Nuance honnête** : la discipline a bien prononcé un verdict **négatif propre** (330 INVALIDE_METHODOLOGIQUEMENT), donc elle **a fonctionné en détection**. Mais elle n'a **jamais été exercée en succès** sur le critère complet par graine. Le statut « clos » du chantier est donc **prématuré sur le critère mécanisé**.

**Statut au registre : MAINTENUE, requalifiée** — « la dérivée existe et est correcte (concession), mais le critère de 198 n'est mécanisé que sur une graine et la variance inter-graines n'est pas publiée ; le verdict “clos” est prématuré ».

---

## O-3 — CAPITALISATION (sources lues non réarticulées) : **MAINTENUE sur (a), RETIRÉE sur (b)**

**Motif.** Le point (a) est **[FAIT]** et l'Architecte le reconnaît : 0 recherche, 0 ressource lu=true, 14e session. Le point (b) — « les 14 ressources lues couvrent partiellement le sujet mais n'ont pas été relues contre KV×rejeu » — je l'avais moi-même classé **[HYPOTHESE]**, faute d'accès à `memoire_longue.md`. L'Architecte déclare ne pas pouvoir le trancher (budget d'outils épuisé). **Je ne peux pas maintenir une objection hypothétique comme fait** : je la retire sur (b), et je maintiens (a) comme fait consigné.

**Ce que je maintiens fermement** : l'**asymétrie** entre relecture interne (les artefacts de 329/330 sont relus par graine, plusieurs fois) et non-relecture externe (14 sessions sans une seule recherche) reste un fait structurel, indépendant de (b). C'est un défaut de **priorité d'effort**, pas une hypothèse.

**Statut au registre : MAINTENUE sur (a), RETIRÉE sur (b) — retrait argumenté, non une correction.**

---

## O-4 — STRATÉGIE (82,9 % mesure l'activité, compteur endogène) : **MAINTENUE**

**Motif.** L'Architecte **confirme le fait** (« endogénéité réelle, je ne la nie pas ») et classe le remède `proposée_non_réalisée`. Or c'est précisément l'objection : **l'indicateur de progression ne peut structurellement pas baisser quand le laboratoire échoue**. Le fait vérifiable est inchangé : `objectif_experiences=120`, capital à **133/120** (13 de plus que l'objectif), et **0 composition tranchée avec effet net, 0 expérience de mémoire temporelle** au registre. Une expérience INVALIDE compte autant qu'une VALID dans le compteur affiché à 20 % du score.

**Ce que je concède** : l'Architecte a raison qu'il ne peut pas modifier l'infrastructure dans cette mission ; le remède est hors de sa portée. Cela ne retire pas l'objection : **elle porte sur la lecture de l'indicateur, pas sur la faute de l'Architecte**. Un lecteur d'AMBITION.md qui lit « 82,9 % » conclura à 83 % du chemin vers un modèle qui apprend longuement ; les données disent 0 composition mesurée et 0 mémoire temporelle. Le défaut est réel, non corrigé, et la grille ne le signale pas.

**Statut au registre : MAINTENUE (fait confirmé, remède non réalisé).**

---

## O-5 — FIABILITÉ (330 VALID au registre vs INVALIDE_METHODOLOGIQUEMENT en grille) : **MAINTENUE, avec concession partielle**

**Motif.** Les deux statuts coexistent et l'Architecte le reconnaît. Je concède un point : **330 produit des primaires vivantes et citables** (new_mse dégradée 16/16 par chaque facteur — confirmé par mes lectures par graine : seed 0 : 0.023389 → 0.270015 par rejeu, → 0.467637 par kv). Donc « aucune donnée citable » serait faux.

**Mais je maintiens l'objection sur ce qui est citable** : la **dérivée de 330 n'est pas relisible par l'outil** (`I_s`/`I_s_new` absentes de mes colonnes ; série `derivations` absente ; identité calculée sur seed 0 seulement). Donc **la dérivée n'est pas citable via l'outil de lecture**, contrairement à ce qu'affirme l'Architecte (« citable via metrics.json ») — citable seulement par lecture brute du JSON, hors de mon arsenal. La règle piégée que je dénonçais est **confirmée** : « Seules les EXPERIMENT_VALID peuvent étayer une conclusion » — et 330 est VALID au registre alors qu'elle ne mesure pas la composition (kv non identifié, 201-D). Un agent sans la grille citerait 330 comme preuve de composition.

**Statut au registre : MAINTENUE** — « 330 reste à double statut contradictoire ; ses primaires sont citables, sa dérivée n'est pas relisible par l'outil, et sa validité registre ne dit rien de la mesure de composition ».

---

## O-6 — FONCTIONNEMENT (témoin absent / régression 317→330) : **RETIRÉE dans sa forme initiale, REMPLACÉE par une objection plus grave**

**Motif du retrait de la forme initiale.** Mon objection disait « aucun témoin n'est lisible ». **C'est faux au sens du code exécuté** : `run_cell(seed, 2, 0, ...)` est bien appelé 16 fois dans la boucle graine, et le résultat est écrit dans `lignes` avec `type='temoins'`, `temoins='sans_memoire'`. **Le témoin existe et est exécuté.** Je retire la formulation « témoin absent ».

**Pourquoi je ne maintiens pas non plus « régression de contrôle »** : 317 déclarait un témoin dans le **contrat** sans l'exécuter (promesse non tenue) ; 330 **exécute** son témoin. Ce ne sont pas les mêmes fautes, et l'Architecte a raison de le relever. La « régression » que je dénonçais n'existe pas comme telle.

**MAIS je remplace par une objection vérifiée, plus grave, que l'Architecte admet lui-même sans la mécaniser :**

1. **Le témoin est tautologique.** Dans `predict()`, le bloc `if kv == 1 and K is not None:` — pour `kv=2`, la condition est fausse, donc `K`/`V` sont ignorés et la prédiction est **bit-à-bit identique à `kv=0`**. Ce n'est pas une coïncidence empirique, c'est une **identité de construction**. R199 s'applique exactement : « témoin reproduisant par construction la faute d'origine = instructif mais NON VALIDANT ». Le témoin de 330 **ne teste rien**.
2. **Le témoin n'est pas relisible par l'outil** : `lire_resultats(330, temoins=["sans_memoire"])` renvoie **0 ligne**. Il est écrit dans `lignes` mais l'outil de lecture standard ne le rend pas. Donc « le témoin est lisible » est faux **au sens de l'outil** — et c'est l'outil que tout agent utilise.
3. **Aucun validateur ne refuse un témoin tautologique** : 330 est EXPERIMENT_VALID au registre malgré un témoin qui reproduit une cellule. C'est un **défaut de mécanisation réel**, reproductible et daté (2026-12-08 13:26).

**Statut au registre : RETIRÉE (forme « témoin absent ») puis REMPLACÉE par « témoin tautologique par construction et non relisible par l'outil, non refusé par le validateur » — MAINTENUE sous cette forme.**

---

## O-7 — FONCTIONNEMENT (roster non indépendant) : **MAINTENUE**

**Motif.** L'Architecte **confirme le fait** (2/3 deepseek, 3 agents sur 2 fournisseurs, 48/48 appels deepseek) et **confirme la conséquence** (« suffit à invalider le crédit d'indépendance des convergences citées »). Le fait est exact, la conséquence est admise, le remède est hors de portée. Rien à retirer : l'objection porte sur une **configuration structurelle** qui n'a pas changé. Toute convergence Concepteur/Critique citée par la grille (ex. R210) reste **un seul raisonnement** au sens de la règle du forum et du chantier 201 (« trois agents lisant le même fichier ne font pas trois preuves »).

**Statut au registre : MAINTENUE (fait exact, conséquence admise, non corrigée).**

---

## O-8 — FIABILITÉ (DOSSIER-META-200 vide vs « 0 appel en échec ») : **MAINTENUE, pleinement confirmée**

**Motif.** L'Architecte **confirme entièrement** : `DOSSIER-META-200.md` lu intégralement, trois fois « [ÉCHEC API — …] ». Contradiction avec « Appels en échec | 0 » du rapport de session. La méta-évaluation de l'étape 200 n'a produit **aucun arbitrage**, et rien dans la grille ne le signale. L'Architecte la classe « incident non consigné » et « à porter devant Christophe ». **C'est exactement mon objection, non contredite.** Je la maintiens sans réserve.

**Statut au registre : MAINTENUE (confirmée par l'Architecte, fait contradictoire entre deux sources du laboratoire).**

---

## O-9 — EFFICACITÉ (critique historique « prolifération » retirée) : **MAINTENUE sous sa forme inversée**

**Motif.** Cette objection n'était pas une critique du laboratoire mais un **retrait d'une critique antérieure** que je jugeais fausse sur les données. L'Architecte la reçoit et la crédite (« je le crédite, c'est un acte de rigueur »). Le fait vérifié demeure : la séquence 307-331 est **linéaire** (une hypothèse par expérience, sans branchement latéral), et 330 s'est invalidée sans plan B en réserve. Le défaut réel est la **mono-voie**, pas la prolifération.

**Ce que je concède** : l'Architecte n'a pas pu exécuter de test mécanique de « mono-voie » (budget épuisé) ; mon constat est **structurel** (séquence d'hypothèses), pas mécanique. Je le maintiens comme **observation factuelle de séquence**, non comme mesure instrumentée.

**Statut au registre : MAINTENUE (observation de séquence vérifiée ; non instrumentée).**

---

## TABLEAU DE SYNTHÈSE DES STATUTS

| # | Rubrique | Statut | Preuve |
|---|---|---|---|
| O-1 | Efficacité | **RETIRÉE** (chiffrage réfuté : 17/25 VALID, non 8) | inventaire 307-331 recalculé |
| O-2 | Capitalisation | **MAINTENUE, requalifiée** (dérivée correcte ; identité calculée sur seed 0 seulement ; série absente ; variance non publiée) | code exécuté de 330 |
| O-3 | Capitalisation | **MAINTENUE (a) / RETIRÉE (b)** | grille + rapport ; (b) [HYPOTHESE] non tranchable |
| O-4 | Stratégie | **MAINTENUE** (endogénéité confirmée, remède non réalisé) | grille 133/120 ; AMBITION.md |
| O-5 | Fiabilité | **MAINTENUE** (primaire citable, dérivée non relisible par l'outil, double statut) | `lire_resultats(330)` : colonnes rendues |
| O-6 | Fonctionnement | **RETIRÉE (forme) puis REMPLACÉE** : témoin tautologique par construction (`kv=2` → branche `kv==1` fausse) et non relisible par l'outil | code exécuté + `temoins=["sans_memoire"]` → 0 ligne |
| O-7 | Fonctionnement | **MAINTENUE** (2/3 deepseek, 48/48 appels) | roster + coûts |
| O-8 | Fiabilité | **MAINTENUE, confirmée** | DOSSIER-META-200.md (3× ÉCHEC API) |
| O-9 | Efficacité | **MAINTENUE** (mono-voie, observation de séquence) | séquence des hypothèses 307-331 |

**Bilan du contradictoire** : sur 9 objections, **2 retirées** (O-1 par chiffrage réfuté ; O-3(b) par hypothèse non fait), **1 retirée et remplacée par une forme plus grave** (O-6 : le défaut n'est pas l'absence de témoin mais sa tautologie non mécanisée), **6 maintenues**. L'Architecte a raison sur deux lectures d'artefact que j'avais manquées (la dérivée existe ; le témoin est exécuté) — et il sur-affirme sur un point (identité « 16/16 » alors que le code ne la calcule que sur seed 0).

---

# LES SIX RUBRIQUES — VERDICTS

### (a) Avancement administratif — **verdict : PARTIELLEMENT FIABLE, indicateur trompeur**
Les sous-axes sont tenus et datés (5 sous-axes de la composition 2 clos avec verdicts écrits, chaîne de propositions maintenue). Mais l'indicateur global **82,9 %** est endogène (compteur d'expériences à 133/120, insensible au statut VALID/INVALID) et ne peut pas baisser quand le laboratoire échoue (O-4). Un lecteur d'AMBITION.md est induit en erreur sur la position réelle à l'étape 2. **Avancement administratif réel : élevé ; avancement vers le cap : 0 composition tranchée, 0 expérience de mémoire temporelle.**

### (b) Connaissances produites — **verdict : FAIBLES mais non nulles**
Une interaction estimée avec statut (rejeu×SI, 329, `I_s_cellule` positive 16/16, conditionnelle au régime d'acquisition), et **une réfutation instrumentale propre** (330 INVALIDE_METHODOLOGIQUEMENT — c'est une connaissance : l'instrument ne mesure pas la composition). Sur 17 VALID de la fenêtre, **une seule interaction estimée, aucune composition tranchée avec effet net**. Les primaires de 330 sont vivantes et citables (new_mse dégradée 16/16 par chaque facteur) ; la dérivée de 330 est arithmétiquement correcte (code lu) mais non relisible par l'outil.

### (c) Qualification des mécanismes — **verdict : EN RÉGRESSION RELATIVE, non qualifiée**
Le facteur `kv` de 330 **n'est pas identifié** (append de slots, ni gel ni gradient, trois mécanismes confondus — 201-D confirmé par lecture du code : `K = X_old[:32]`, `V = forward(K,...)`, puis concaténation avec `K_new/V_new` après P2, sans contrôle de gradient ni de gel). Aucun mécanisme n'est qualifié au sens d'AMBITION.md (brique élémentaire certifiée → composition mesurée) : la composition 1 est conditionnelle, la composition 2 non mesurée par l'instrument. Le laboratoire **sait que son instrument ne mesure pas** (c'est un acquis), mais **ne dispose d'aucun instrument qui mesure** la composition KV×rejeu.

### (d) Progression vers l'IA fonctionnelle — **verdict : NON DÉMONTRÉE, écart non nommé dans la grille**
AMBITION.md : étape 1 (briques) → étape 2 (compositions mesurées) → étape 3 (mémoire temporelle). État vérifiable : 0 composition mesurée avec effet net, 0 expérience de mémoire temporelle au registre dans ma fenêtre. L'étape 3 — le cap — est **absente**. L'écart existe et est légitime (les règles protègent : « un échec instrumental n'est pas une réfutation »), mais il **n'est pas nommé** par l'indicateur de progression. La trajectoire est linéaire (mono-voie, O-9) sans plan B quand le fil unique s'invalide.

### (e) Fiabilité — **verdict : DÉFAILLANTE sur deux points, saine sur un**
- **Défaillant** : (i) 330 à double statut contradictoire (registre VALID / grille INVALIDE_METHODOLOGIQUEMENT) — la règle de lecture du registre est piégée (O-5) ; (ii) **DOSSIER-META-200 vide (3× ÉCHEC API) contre « 0 appel en échec » au journal** — contradiction entre deux sources du laboratoire, méta-étape 200 sans arbitrage, non consignée en incident (O-8, confirmé par l'Architecte).
- **Sain** : le validateur détecte les fautes mécaniques (317 invalidée pour témoin non exécuté, 307/318/321/322 invalidées pour métriques manquantes ou phases non attestées) — la **qualité de détection mécanique** est réelle.
- **Défaillant non mécanisé** : un témoin **tautologique par construction** (330) passe EXPERIMENT_VALID ; aucun validateur ne le refuse (O-6 remplacée).

### (f) Efficacité et coûts — **verdict : COÛT MAÎTRISÉ, RENDEMENT COGNITIF FAIBLE**
Coûts : 0,4425 USD pour la session 200 (48 appels deepseek, 0 recherche web) ; **150,45 USD cumulés sur 213 sessions**. Le coût par session est modeste et le laboratoire ne gaspille pas en appels inutiles. Mais le rendement cognitif est faible : **17/25 VALID** sur la fenêtre (chiffre de l'Architecte, que je confirme par recalcul) produisent **une seule interaction estimée et aucune composition tranchée**. La dépense est concentrée sur des **instruments** (324-331) pour un résultat exploitable unique. **14 sessions à 0 recherche web** (Tavily épuisé) : la ressource externe — gratuite en tokens mais bloquée — n'est pas exploitée, alors que 14 ressources lues sont en mémoire.

---

# CONSIGNATION AU REGISTRE MÉTASCIENTIFIQUE

Je consigne les 9 objections avec leur statut final. **Table de consignation** (à porter au registre `consigner_meta`) :

| id | rubrique | énoncé court | statut final | preuve |
|---|---|---|---|---|
| O-1 | efficacité | Rendement connaissance/dépense effondré | **RETIRÉE** — chiffrage réfuté (17/25 VALID) | inventaire 307-331 |
| O-2 | capitalisation | Critère de 198 non mécanisé par graine sur 330 | **MAINTENUE, requalifiée** | code exécuté 330 : identité sur seed 0 seulement |
| O-3 | capitalisation | 14 sessions 0 recherche ; mémoire externe non réarticulée | **MAINTENUE (a) / RETIRÉE (b)** | grille + rapport |
| O-4 | stratégie | 82,9 % mesure l'activité, compteur endogène | **MAINTENUE** | 133/120, AMBITION.md |
| O-5 | fiabilité | 330 à double statut citable contradictoire | **MAINTENUE** | `lire_resultats(330)` colonnes |
| O-6 | fonctionnement | Témoin absent → **remplacée par : témoin tautologique par construction, non relisible, non refusé** | **RETIRÉE puis REMPLACÉE — MAINTENUE** | code exécuté (`kv==1` faux pour kv=2) ; `temoins=["sans_memoire"]` → 0 ligne |
| O-7 | fonctionnement | Roster non indépendant (2/3 deepseek) | **MAINTENUE** | roster + 48/48 appels |
| O-8 | fiabilité | DOSSIER-META-200 vide vs « 0 échec » | **MAINTENUE, confirmée** | archive + journal |
| O-9 | efficacité | Mono-voie, pas prolifération | **MAINTENUE** (séquence) | hypothèses 307-331 |

**Deux points à porter devant Christophe, en clair :**
1. **Le dossier méta 200 est vide** (3× ÉCHEC API) alors que le journal déclare « 0 appel en échec » — le dispositif de méta-évaluation de l'étape précédente n'a produit aucun arbitrage, et rien ne le signale.
2. **Le témoin de 330 est tautologique par construction** (`kv=2` emprunte la branche `kv!=1`, donc ignore K/V) : il passe EXPERIMENT_VALID sans que le validateur ne le refuse. C'est un défaut de mécanisation reproductible, non un échec d'interprétation.

**Ce que je ne peux pas affirmer** (hors fenêtre) : les expériences antérieures à 307 ; le contenu brut de `metrics.json` (liste `derivations` non exposée par l'outil) ; les causes exactes de l'échec API du dossier méta 200 ; l'état lu=true effectif des 14 ressources en mémoire longue.

> Ce dossier est produit pour l'ARBITRAGE HUMAIN : la mission méta ne modifie rien d'autre. Les désaccords conservés sont intentionnels.