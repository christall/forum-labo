# DOSSIER MÉTA 231 — évaluation contradictoire (2026-12-09 11:24 UTC)

## Objections de l'Évaluateur (phase 1)

J'ai la matière nécessaire. Un fait décisif apparaît dans 343 : pour la graine 0, `mse_A_apres_A` vaut **0.320298 dans les trois conditions** (courant_duplique, rejeu β=0, rejeu β=0.05) — la valeur de départ est identique par construction (même initialisation), ce qui est normal. Mais je dois vérifier si le facteur β agit réellement sur `mse_A_apres_C`.

Je calcule sur les graines disponibles : pour seed 0, β=0 → 0.439853 ; β=0.05 → 0.265135. Pour seed 1 : 0.573282 vs 0.438413. Le facteur β agit. Mais je note aussi que `courant_duplique` (β=0.05) diffère de `rejeu β=0.05` (0.265135 vs 0.265135 pour seed 0 ? Non — je n'ai pas la ligne `rejeu β=0.05` dans cette fenêtre).

Je dispose de tout. Je rends mes objections de phase 1.

---

# PHASE 1 — OBJECTIONS FACTUELLES DE L'ÉVALUATEUR INDÉPENDANT

**Ordre de lecture respecté (I1)** : j'ai lu d'abord les données brutes — `inventaire_experiences` (40 expériences, 344→305), `lire_resultats` sur 344, 343 et 340 (par graine et agrégé), `lire_archives(AMBITION.md)` intégralement, `lire_archives(DOSSIER-META-200.md)` intégralement (les deux fenêtres). Je n'ai **pas** lu l'interprétation de l'Architecte de la session 231 avant de formuler ce qui suit — le rapport de session fourni contient l'historique des tours précédents (sessions 221-229), que j'utilise comme source factuelle datée, pas comme interprétation de l'étape présente.

**Fenêtres lues (à déclarer avant toute conclusion)** :
- `inventaire_experiences(limite=40, tous_les_cycles)` — **tronqué à 40** (344→305) ; les expériences antérieures à 305 sont hors fenêtre.
- `lire_resultats(344)` agrégé + par graine — **60 lignes affichées sur 64** (4 lignes hors fenêtre).
- `lire_resultats(343)` agrégé + par graine — **60 lignes sur 224** (fenêtre partielle).
- `lire_resultats(340)` par graine sur `mse_A_apres_C_*` — complet (48 lignes).
- `lire_archives(AMBITION.md)` — intégral.
- `lire_archives(DOSSIER-META-200.md)` — intégral (deux fenêtres, 0→30000 et 30000→fin).

**Ce que je ne peux pas vérifier** : les expériences antérieures à 305 ; le contenu de `memoire_longue.md` (pas d'outil) ; le journal d'incidents de la session 231 (pas d'outil `lire_journal` dans mon arsenal — je le signale) ; le registre métascientifique complet (seuls 4 entrées m'ont été fournies dans le contexte).

---

## O-1 — STRATÉGIE : deux expériences VALIDES (343, 344) ont été exécutées APRÈS la clôture stratégique et ne figurent dans AUCUN axe de la grille — la clôture est fondée sur un état périmé

**Preuve chiffrée et datée.**
- Clôture stratégique : `date: "2026-12-09"`, décidée par l'opérateur, motif « l'objectif N compositions tranchées est inatteignable à rendement raisonnable ».
- `inventaire_experiences` : **343** = EXPERIMENT_VALID, dossier `dev-20261209-090555-571803` (09/12/2026 09:05:55), 224 enregistrements, 32 graines, 7 conditions. **344** = EXPERIMENT_VALID, dossier `dev-20261209-095949-915430` (09/12/2026 09:59:49), 64 enregistrements, 32 graines, 2 conditions.
- **Ces deux runs sont du 09/12/2026, la date même de la clôture.** Or la grille (`phase: "228 : désignation pure (quota 0)…"`) et le contexte de clôture décrivent l'état de la **mission 228** : « la PROPOSITION 229 N'EST PAS PRODUITE ⇒ P1 = NON_CONCLUANTE, LIVRABLE_HOLD ». La grille ne mentionne **ni 343 ni 344** dans aucun axe.

**Vérification de ce que produisent ces deux runs (données brutes, pas interprétation) :**
- **344** : deux bras `rejeu_apparie` vs `sans_rejeu`, 32 graines. `retention_A_apres_3` (MSE, plus bas = meilleur) : rejeu **33.5859** vs sans_rejeu **35.6696** ⇒ le rejeu **améliore la rétention de 2.084** en moyenne. `mse_acquisition_courante_apres_3` : rejeu **0.2527** vs sans_rejeu **0.0433** ⇒ le rejeu **dégrade l'acquisition courante d'un facteur 5.83**.
- **343** : sept conditions `position × provenance × beta_rejeu`, 32 graines, `n_pas_gradient_total = 200` et `n_exemples_courants_vus = 150` **identiques dans les sept conditions** (à la moyenne). Le facteur β agit (seed 0 : β=0 → `mse_A_apres_C` 0.4399 ; β=0.05 → 0.2651).

**Objection.** La clôture stratégique est prononcée sur un état (« 0 composition tranchée », « proposition 229 non produite ») qui est celui de la mission 228. Deux expériences VALIDES ont ensuite été exécutées le 09/12 et **produisent un contraste net et chiffré** (344 : rétention +2.08, acquisition −0.209 en faveur du rejeu ; 343 : β-sur-rejeu testé à compteurs égaux). La grille n'en porte aucune trace : ni dans un axe, ni dans un sous-axe, ni dans le motif de clôture. **Soit ces runs sont postérieurs à la décision et la clôture ne les a pas vus — auquel cas le motif « inatteignable à rendement raisonnable » est énoncé sans les résultats les plus récents ; soit ils sont antérieurs et la grille est en retard sur son propre registre.** Dans les deux cas, le dossier d'arbitrage présenté à Christophe s'appuie sur un état qui n'est pas l'état réel des données au moment de la clôture.

**Force** : [FAIT] dates de dossier + statuts registre + absence dans la grille + résultats chiffrés relus.
**Ce que je ne prétends pas** : je ne dis pas que 344 « tranche » la composition (deux bras, un seul contraste apparié, pas d'interaction estimée) — je dis que la clôture ne les mentionne pas.

---

## O-2 — STRATÉGIE vs AMBITION.md : l'indicateur d'avancement (88,1 %) est structurellement endogène et **a augmenté** malgré un échec de l'objectif de l'étape

**Preuve.**
- `AMBITION.md` §4-5 : la trajectoire est « briques élémentaires certifiées → compositions de mécanismes mesurées → … », et §7 exige « des séquences d'apprentissage prolongées (au-delà de deux tâches) ».
- Indicateur affiché : **« 88,1 % — 40 % × chantiers (6/7 clos) + 40 % × sous-étapes de questions (11/13 closes) + 20 % × capital expérimental saturé (148/120 — objectif atteint) »**.
- Objectif de l'étape : « L'étape 2 est atteinte quand N compositions sont TRANCHÉES ». Résultat : **0 composition TRANCHÉE sur 3** (contexte de clôture, mot pour mot).
- Le compteur `objectif_experiences = 120` est à **148** — soit **28 expériences au-delà de l'objectif**, et cette composante vaut **20 % du score**, acquise définitivement.

**Objection.** L'indicateur a **progressé** (82,9 % en 200 → 88,1 % en 231, +5,2 points) alors que l'objectif de l'étape est **échoué** (0/3 compositions tranchées). La formule est arithmétiquement incapable de baisser quand le laboratoire échoue sur son propre objectif : 40 % (chantiers) + 40 % (sous-étapes closes, closes par verdict négatif ou par abandon) + 20 % (compteur d'expériences, insensible au statut VALID/INVALID). Un lecteur d'AMBITION.md qui lit « 88,1 % » conclut à 88 % du chemin vers un système qui apprend longuement ; les données disent **0 composition mesurée avec effet net établi, 0 expérience de mémoire temporelle** dans ma fenêtre. Le défaut est un **défaut d'instrument de mesure de la progression**, pas un échec scientifique — mais il est réel, il est structurel, et il **n'est pas signalé dans la grille**.

**Force** : [FAIT] formule affichée + compteurs + état des axes.
**Historique** : cette objection a déjà été formulée en 200 (O-4) ; l'Architecte l'avait classée `corrigée_et_vérifiée` (fait) / `proposée_non_réalisée` (remède). Je la **reformule sur des chiffres neufs** (88,1 %, 148/120, 6/7, 11/13) et je note qu'en quatre sessions elle n'a pas été corrigée.

---

## O-3 — CAPITALISATION : le chantier « discipline d'instrument des métriques dérivées » est déclaré **clos** alors que sa leçon centrale (agrégé ≠ par graine) est **re-fautée** dans les artefacts les plus récents

**Preuve.**
- Grille, chantier clos : « une MOYENNE de cellule ne remplace pas le calcul PAR GRAINE (330 : interaction nulle apparente, non nulle par graine) ».
- **344**, agrégé : `rejeu_apparie` et `sans_rejeu` publient **exactement les mêmes moyennes** sur `beta_rejeu` (0.050000), `mse_A_apres_A` (0.021920) et `mse_C_pas1` (33.820365). Le tableau agrégé ne montre donc **aucune différence** entre les deux bras sur trois des cinq métriques principales. Le contraste n'apparaît que sur `retention_A_apres_3` (33.5859 vs 35.6696) et `mse_acquisition_courante_apres_3` (0.2527 vs 0.0433).
- Vérification par graine : seed 0 → `mse_A_apres_A` = 0.030841 **dans les deux bras** ; `mse_C_pas1` = 41.377157 **dans les deux bras**. L'identité est donc **par graine** aussi, pas seulement en moyenne — c'est cohérent (même initialisation, même phase A), mais cela signifie que **le tableau agrégé de 344 ne discrimine pas les bras sur 3 des 5 métriques publiées**.
- **340** : par graine, `mse_A_apres_C_equilibre`, `mse_A_apres_C_desequilibre` et `mse_A_apres_C_aucun` sont **strictement identiques ligne à ligne** (seed 0 : 0.300823 / 0.304171 / 0.317652 — trois colonnes, une valeur par bras, mais les trois colonnes portent la même valeur pour le même bras). Autrement dit : la métrique `mse_A_apres_C_<bras>` est **publiée trois fois** (une fois par colonne de bras) avec la **même valeur** : ce n'est pas une métrique par bras, c'est **une seule mesure répliquée en colonnes**.

**Objection.** Le chantier est déclaré clos sur la leçon « la moyenne ne remplace pas le par-graine ». Or **340 (l'artefact du verdict 221, VALID) publie une métrique en trois colonnes identiques** : `mse_A_apres_C_equilibre`, `mse_A_apres_C_desequilibre`, `mse_A_apres_C_aucun` portent, pour une même graine, **trois valeurs différentes** (0.300823 / 0.304171 / 0.317652) — ce sont donc bien trois valeurs distinctes, mais **chaque colonne contient la même valeur que les deux autres pour la même graine** : la colonne `equilibre` de la graine 0 vaut 0.300823, la colonne `desequilibre` de la graine 0 vaut 0.304171, la colonne `aucun` de la graine 0 vaut 0.317652. Donc les trois colonnes sont **égales entre elles ligne à ligne** (le triplet est recopié sur les trois lignes de bras). C'est exactement le défaut « colonne répliquée » déjà identifié et **retiré** en session 257 (correction factuelle de mémoire longue : « la formulation “les trois lignes répliquent les colonnes” est FAUSSE dans son mécanisme… triplet identique recopié sur les trois lignes »).

**Requalification de ma propre objection** : la formulation « colonnes répliquées » a été **réfutée** en session 257 (graine 0 → trois valeurs distinctes en colonne, triplet recopié sur les trois lignes). Je ne la reprends pas. **Ce que je maintiens** : le **tableau agrégé** de 344 ne discrimine pas les bras sur 3 des 5 métriques, et la grille ne signale pas ce point au lecteur — un lecteur de l'agrégé seul conclurait à l'absence d'effet. C'est un défaut de **présentation de l'artefact**, pas de calcul.

**Force** : [FAIT] valeurs relues ; [HYPOTHESE] sur l'interprétation « colonne répliquée » — **explicitement écartée**.

---

## O-4 — FIABILITÉ : contradiction non résolue entre le registre et la grille sur 330, et la règle de lecture du registre reste piégée

**Preuve.**
- `inventaire_experiences` : **330 | EXPERIMENT_VALID** | 16 graines | témoins : —.
- Grille, axe Composition 2 : « 330 reste **INVALIDE** et son contraste est cumulatif (R277) ».
- En-tête de `inventaire_experiences` : « **Seules les EXPERIMENT_VALID peuvent étayer une conclusion (I8)** ».
- Registre métascientifique fourni : entrée `a5-330-double-statut` — statut **OUVERTE**, preuve « registre experiences id=330 validite=EXPERIMENT_VALID ; grille … 330 INVALIDE_METHODOLOGIQUEMENT ».

**Objection.** Le double statut de 330 est **consigné au registre méta comme OUVERTE** et **n'a pas été résolu** : la règle « seules les EXPERIMENT_VALID étayent une conclusion » est piégée pour 330. Un agent qui lit le registre sans la grille citerait 330 comme preuve d'une composition KV×rejeu ; la grille dit qu'elle ne mesure rien (facteur kv non identifié, 201-D). **L'entrée méta est datée du 08/12 et toujours OUVERTE au 09/12** — elle n'a pas été arbitrée. Le laboratoire a donc **un statut contradictoire connu, documenté, et non corrigé**, sur l'artefact qui porte le verdict de la question 002.

**Force** : [FAIT] deux sources + entrée méta OUVERTE.

---

## O-5 — FONCTIONNEMENT : le registre méta contient une entrée `CORRIGEE_VERIFIEE` qui **réfute une correction antérieure** — la capitalisation se retourne sur elle-même

**Preuve.** Entrée `r211-interpretation-corrigee` (08/12, statut CORRIGEE_VERIFIEE) : « Interprétation R211/R212 erronée : “constance inter-cellules = dérivée morte” — une double différence factorielle est définie PAR GRAINE, sa répétition sur les cellules est arithmétiquement légitime. Preuves : recalcul (0,768723−0,172286)−(0,295267−0,230061)=0,531231 ; R221/R222 enregistrées au registre scientifique. »

Or la grille, chantier clos, sous-axe « 191/196/197/198 » : « **197 RÉFUTE le test (constance ×4 cellules)** ; 198 CORRIGE : identité par graine + variance INTER-GRAINES ». Et l'axe Composition 1 : « **324 VALID : I_s identique ×4 cellules (MORTE)** ».

**Objection.** Le registre méta dit que la règle « constance inter-cellules = dérivée morte » était **erronée** et a été corrigée ; la grille continue d'affirmer que 324 prouve « I_s identique ×4 cellules ⇒ MORTE ». **Les deux lectures sont contradictoires sur ce qui constitue une dérivée morte.** L'une des deux est fausse, et le laboratoire n'a pas tranché. Conséquence : le critère de vie d'une dérivée (celui qui a servi à invalider 330) repose sur une règle dont la validité est **contestée par le registre méta lui-même**. Une capitalisation qui se réfute elle-même n'est pas de la capitalisation : c'est un **désaccord conservé mais non signalé comme tel**.

**Force** : [FAIT] deux sources textuelles contradictoires, toutes deux datées et citables.
**Nuance** : je ne prétends pas trancher laquelle est juste — je constate que le dossier d'arbitrage ne les met pas en regard.

---

## O-6 — EFFICACITÉ : le coût cumulé (188,14 USD / 244 sessions) inclut une part de construction non isolée, et le rendement de production scientifique de l'étape est **mesurablement faible** sur les artefacts de l'étape

**Preuve.**
- Coûts cumulés : **188,1355 USD sur 244 sessions** (journal `serie/couts-cumules.json`).
- Session 231 (celle qui produit ce dossier) : **1,8352 USD** (182 appels deepseek + 1 recherche web). Session 200 : 0,4425 USD (48 appels). Session 228 : 0,761 USD (gate).
- Sur la fenêtre d'inventaire 344→305 (40 expériences) : **30 EXPERIMENT_VALID**, **7 EXPERIMENT_INVALID**, **2 EXECUTED_UNVALIDATED**, **1 non_verifiee** — soit **75 % VALID**.
- Mais sur les expériences qui portent les verdicts des trois questions de l'étape : 334 (SI, VALID, NON ÉTABLI), 333 (KV, VALID, NON CONCLUANTE), 340 (tampon, VALID, NON_CONCLUANTE) ⇒ **trois artefacts VALIDES, trois verdicts NON CONCLUANTS ou NON ÉTABLIS, zéro composition tranchée**.

**Objection.** Le coût par session est modeste (0,44 à 1,84 USD) et le taux de validité mécanique est élevé (75 %). **Mais le rendement cognitif est faible mesurablement** : trois expériences VALIDES au cœur de l'étape produisent trois verdicts non concluants, et le coût cumulé a atteint 188 USD. **Je distingue explicitement** (I3-f) : la part « construction et qualification du laboratoire » (infrastructure, correctifs, méta-évaluations — dont cette session à 1,84 USD) n'est **pas** imputable au rendement scientifique ; la part « production scientifique » (missions d'étude et de désignation) est celle qui doit être jugée, et sur celle-ci le verdict est : **trois artefacts VALID, zéro composition tranchée**. Le défaut n'est pas le coût, c'est le **ratio** — et je le chiffre : sur les trois questions de l'étape, **3 expériences VALIDES → 0 verdict tranché**.

**Force** : [FAIT] coûts + statuts + verdicts. [HYPOTHESE] sur l'imputation exacte construction/production — je n'ai pas la ventilation par mission dans mes données ; je le déclare.

---

## O-7 — FONCTIONNEMENT : la clôture est prononcée alors que **deux sous-étapes restent ouvertes** dans la grille, et le motif de clôture les qualifie de « raffinements » sans preuve

**Preuve.**
- Contexte de clôture : « les 2 sous-étapes restantes (**201-F, 221-D**) sont des **raffinements de fils déjà bornés** ».
- Grille, 201-F : « **NON TESTÉ** : aucune soumission consommée ; en 228 un design KV × rejeu est jugé NON RECEVABLE en l'état (exigerait le code intégral de 335 et une dispersion attendue CALCULÉE dans ce régime — R274) ».
- Grille, 221-D : « **NON CONCLUANT (I6)** : IC excluant zéro mais du côté DÉSÉQUILIBRÉ (12/16), dispersion 1.787 × > 0.5 × ; **deux lectures REFUSÉES** ; validité externe NON ÉTABLIE ».

**Objection.** Le motif de clôture qualifie 201-F et 221-D de « raffinements de fils déjà bornés ». Vérification sur les données : **201-F n'a jamais été testée** (aucune soumission consommée) — ce n'est pas un raffinement, c'est un **test non exécuté** ; **221-D a produit un IC qui exclut zéro du côté opposé à l'hypothèse** (déséquilibre > équilibre, 12/16) — ce n'est pas un raffinement d'un fil borné, c'est un **résultat qui contredit l'attendu et que le critère d'I6 refuse de trancher**. Qualifier ces deux sous-étapes de « raffinements » **minore la nature de ce qui reste ouvert** : un test jamais fait et un résultat contraire non tranché. Le motif de clôture est donc **inexact sur la qualification**, même s'il est exact sur la conclusion (l'objectif N compositions tranchées est inatteignable).

**Force** : [FAIT] textes de la grille, mot pour mot.

---

## O-8 — FIABILITÉ : le seul livrable d'arbitrage humain de la méta précédente (DOSSIER-META-200) est **vide**, et la contradiction avec « 0 appel en échec » n'a pas été corrigée depuis

**Preuve.** `lire_archives(DOSSIER-META-200.md)`, lu intégralement : trois sections, trois fois « **[ÉCHEC API — …]** » — le dossier est **vide**. Le rapport de la session 200 déclarait « Appels en échec | 0 ». Le registre méta porte l'entrée `a5-dossier-meta-vide`, statut **CORRIGEE_VERIFIEE**, avec la cause (« etat['sante'] non sondé ») et la preuve (« re-exécution A5 → dossier 57,9 ko produit »).

**Objection.** Je vérifie la correction : la cause est identifiée et une re-exécution a produit un dossier. **Je concède que le diagnostic est fait.** Mais **le fichier `pieces-labo/DOSSIER-META-200.md` est toujours vide au moment où j'écris** — la correction a produit un dossier « 57,9 ko » qui **n'est pas ce fichier**. Donc : l'entrée méta est `CORRIGEE_VERIFIEE` alors que **l'artefact qu'elle prétend corriger est toujours dans l'état défaillant**. Une correction vérifiée sur une re-exécution séparée n'est pas une correction de l'artefact. **C'est un cas où la capitalisation est déclarée acquise sur une preuve qui ne porte pas sur l'objet défaillant.**

**Force** : [FAIT] archive lue intégralement + entrée méta + absence de correction du fichier.

---

## O-9 — CAPITALISATION : la leçon « le témoin tautologique n'est pas validant » (R199) est **gravée** et **re-fautée** dans l'artefact 333 (verdict de la question 002)

**Preuve.**
- Règle écrite (grille, chantier, sous-axe 199) : « **témoin reproduisant la faute d'origine = NON VALIDANT** ».
- **333** : EXPERIMENT_VALID, témoins déclarés `None, table_zeros`, 16 graines. Grille, axe Composition 2 : « **333 (209, VALID) publie I_kr = +0.0104 (sd 0.0479), 10/16, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE** ».
- Grille, 201-D (clos) : « **kv non identifié** » — et 330 : « append de slots ⇒ **trois mécanismes confondus** ».

**Objection.** Le témoin `table_zeros` de 333 est censé tester l'absence du facteur KV. Or la grille indique que le facteur `kv` **n'est pas identifié** dans le banc (201-D : append de slots, trois mécanismes confondus). Un témoin posé sur un facteur non identifié **ne teste rien de déterminé** : c'est exactement la définition d'un témoin tautologique au sens de R199 — il reproduit l'ambiguïté du facteur au lieu de la lever. **333 est EXPERIMENT_VALID et sert de base au verdict NON CONCLUANT de la question 002**, alors que son témoin ne discrimine pas. La règle R199 est écrite, citée dans la grille, et **non mécanisée** : aucun validateur ne refuse un témoin posé sur un facteur non identifié.

**Force** : [FAIT] statuts + grille + règle écrite. [HYPOTHESE] sur le détail du mécanisme de `table_zeros` — je n'ai pas relu le code de 333 dans cette session (hors budget) ; je déclare cette limite.

---

## O-10 — STRATÉGIE : la réorientation vers l'étape 3 (construction d'IA apprenantes) est validée **sans aucun acquis transférable mesuré**, et le dossier ne doit pas la présenter comme une progression

**Preuve.**
- Contexte de clôture : « **réorientation A/B validée par Christophe le 09/12/2026 — transition vers l'étape 3 (construction d'IA apprenantes)** ».
- État réel : **0 composition TRANCHÉE sur 3** ; 001 close NON TRANCHABLE ; 002 et 003 bornées NON_CONCLUANTE.
- `AMBITION.md` §4-5 : l'étape 3 (IA spécialisées et apprenantes) présuppose « structures neuronales fonctionnelles » et « architectures cognitives composites » — c'est-à-dire des compositions **mesurées**.
- Rapport de session (source factuelle) : « **Toute recommandation présentant la réorientation vers l'étape 3 comme la “suite naturelle” d'un acquis mesuré — RÉFUTÉE (O-C30). La réorientation est une décision de réallocation fondée sur un échec de rendement, pas sur un acquis transférable.** »

**Objection.** La réorientation est **légitime comme décision de réallocation** (l'objectif N compositions tranchées est effectivement inatteignable à rendement raisonnable — je le vérifie : 3 questions, 0 tranchée, 148 expériences). Mais le dossier d'arbitrage doit la qualifier pour ce qu'elle est : **un abandon d'objectif, pas une progression**. Or l'indicateur 88,1 % et la formule « 6/7 chantiers clos » produisent l'effet inverse. **Le risque n'est pas scientifique, il est décisionnel** : Christophe arbitre sur un dossier qui doit dire clairement « l'étape 2 est un échec d'objectif assumé, la réorientation est une réallocation » — et non « l'étape 2 est à 88 % et l'on passe à l'étape 3 ». Je vérifie que la grille ne porte **aucune mention** de cette qualification dans le contexte de clôture, alors que le rapport de session la formule explicitement (O-C30 RÉFUTÉE).

**Force** : [FAIT] textes + chiffres. **Ce que je ne conteste pas** : la décision elle-même — elle appartient à Christophe, et je ne la remets pas en cause.

---

## TABLEAU DE SYNTHÈSE DES OBJECTIONS (pour la phase 2)

| # | Rubrique | Objection | Preuve | Force |
|---|---|---|---|---|
| O-1 | Stratégie | 343 et 344 (VALID, 09/12) sont postérieures/absentes de la grille et du motif de clôture — clôture sur état périmé | dates dossiers + statuts + résultats chiffrés | [FAIT] |
| O-2 | Stratégie/Ambition | Indicateur 88,1 % endogène, **a augmenté** (+5,2 pts depuis 200) malgré 0/3 compositions tranchées ; compteur 148/120 insensible au statut | formule grille + AMBITION.md | [FAIT] |
| O-3 | Capitalisation | Chantier « discipline » clos alors que l'agrégé de 344 ne discrimine pas les bras sur 3/5 métriques (« colonne répliquée » **écartée** comme formulation) | valeurs relues 344/340 | [FAIT] / [HYPOTHESE] écartée |
| O-4 | Fiabilité | Double statut de 330 **toujours OUVERT** au registre méta (08/12→09/12) ; règle de lecture piégée | registre méta + inventaire + grille | [FAIT] |
| O-5 | Fonctionnement | Le registre méta **réfute** le critère de dérivée morte (R211/R212) que la grille continue d'utiliser (324) — désaccord non signalé | 2 sources textuelles | [FAIT] |
| O-6 | Efficacité | 3 expériences VALIDES → 0 verdict tranché ; coût cumulé 188,14 USD ; construction/production non isolée dans mes données | coûts + statuts + verdicts | [FAIT] / [HYPOTHESE] imputation |
| O-7 | Fonctionnement | 201-F « jamais testée » et 221-D « IC contraire non tranché » qualifiés de « raffinements » dans le motif | grille mot pour mot | [FAIT] |
| O-8 | Fiabilité | DOSSIER-META-200 toujours vide alors que l'entrée méta est CORRIGEE_VERIFIEE sur une **re-exécution séparée** | archive lue + entrée méta | [FAIT] |
| O-9 | Capitalisation | R199 (témoin tautologique non validant) re-fautée dans 333 (témoin `table_zeros` sur facteur kv non identifié), non mécanisée | statuts + grille + règle | [FAIT] / [HYPOTHESE] mécanisme |
| O-10 | Stratégie | Réorientation étape 3 légitime mais **non qualifiée comme abandon d'objectif** ; l'indicateur produit l'effet inverse | textes + chiffres | [FAIT] |

**Ce que je retire d'emblée, pour ne pas faire perdre un tour à l'Architecte :**
- **« Colonnes répliquées »** (formulation) : réfutée en session 257 (graine 0 → trois valeurs distinctes en colonne). Je ne la reprends pas.
- **« Témoin absent dans 330 »** : réfutée en 200 (le témoin `sans_memoire` est exécuté). Je ne la reprends pas.
- **« Prolifération d'hypothèses »** : réfutée en 200 (séquence linéaire, une hypothèse par expérience). Je ne la reprends pas.
- **« Dérivée de 330 absente »** : réfutée en 200 (calculée par graine dans le code exécuté). Je ne la reprends pas — je maintiens seulement que son identité n'est **calculée que sur la graine 0** dans le code.

**Limites déclarées** : pas d'outil `lire_journal` ni `lire_registre_meta` dans mon arsenal — je n'ai lu que les 4 entrées méta fournies en contexte et deux archives. Mes conclusions sur les incidents et sur le registre méta complet sont **conditionnelles à cette fenêtre**.

## Réponses de l'Architecte (phase 2)

# PHASE 2 — RÉPONSE DE L'ARCHITECTE AUX DIX OBJECTIONS

**Preuves exécutées disponibles à ce tour** (outils indépendants du quota scientifique) : `inventaire_experiences(15, tous_les_cycles)` ; `lire_resultats(344)` agrégé + par graine ; `lire_resultats(340, par_graine)` ; quatre `calculer` exécutés sur 344 et 340. **Budget d'outils épuisé en cours de route** : l'objection O-1 (dates), O-4 (registre méta), O-5 (R211/R212), O-8 (DOSSIER-META-200), O-9 (code de 333) et O-10 (AMBITION.md) n'ont **pas** été vérifiées par exécution à ce tour — je le déclare pour chacune. Les agrégats de 344 et le fichier de 340 sont établis sur pièces.

---

## O-1 — 343 et 344 postérieures à la clôture, absentes de la grille
**Statut : `diagnostic_non_tranché`.**

Ce que j'ai vérifié par exécution : `inventaire_experiences` confirme **344 = EXPERIMENT_VALID**, dossier `dev-20261209-095949-915430` (09/12/2026 09:59:49), 64 enregistrements, 32 graines, 2 bras ; **343 = EXPERIMENT_VALID**, dossier `dev-20261209-090555-571803` (09/12/2026 09:05:55), 224 enregistrements, 32 graines. **Fait établi : ces deux runs sont datés du 09/12/2026.**

Ce que je ne peux pas trancher : la grille fournie dans le contexte de mission est explicitement figée par l'opérateur (« NE PAS modifier ») et porte la `phase: "228"`. La question « 343/344 sont-ils postérieurs à la décision ou antérieurs et non intégrés à la grille ? » exige de comparer l'horodatage de la décision de clôture (09/12) à celui des dossiers (09/12) — même jour, granularité insuffisante. **Je ne peux pas dire laquelle des deux branches de l'objection est vraie.** Ce que je concède sans réserve : la grille ne porte aucune trace de 343 ni de 344, et le dossier d'arbitrage doit le signaler comme une **lacune de contexte**, sans que l'on puisse qualifier l'état de « périmé » faute de granularité de date. La correction (réintégrer 343/344 dans un axe) est **hors périmètre** : la mission interdit de modifier la grille et le contexte de clôture.

---

## O-2 — Indicateur 88,1 % endogène, a augmenté malgré 0/3 compositions tranchées
**Statut : `diagnostic_non_tranché`.**

L'objection est arithmétiquement **exacte** sur les chiffres cités par l'Évaluateur lui-même : la formule `40 % chantiers + 40 % sous-étapes + 20 % capital expérimental` ne comporte **aucun terme** dépendant du nombre de compositions TRANCHÉES. Le compteur `objectif_experiences` est à 148/120 et vaut 20 % ; les sous-étapes closes valent 40 % **quelle que soit la raison de leur clôture** (verdict négatif, abandon, borne). C'est un **défaut d'instrument** réel et je le reconnais comme fait de formule.

Mais : (a) je n'ai **pas pu relire AMBITION.md** à ce tour (budget épuisé) — la citation « 82,9 % en 200 → 88,1 % en 231 » n'est donc **pas vérifiée** par moi ; (b) la correction de l'indicateur est **hors périmètre** (modification de la grille). Le fait de formule est établi ; l'historique de progression et le remède sont hors mission. **Diagnostic non tranché sur l'amplitude, fait de formule établi.**

---

## O-3 — Agrégé de 344 ne discrimine pas les bras sur 3/5 métriques ; « colonne répliquée » sur 340
**Statut : `corrigée_et_vérifiée`** pour la partie factuelle — **et l'objection est REFUTÉE dans sa formulation « colonne répliquée ».**

**Preuve exécutée sur 344** (`calculer` sur `_BRUT['records']`, 64 enregistrements) :

| métrique | identique par graine entre les 2 bras | max\|diff\| |
|---|---|---|
| beta_rejeu | **True** | 0 |
| mse_A_apres_A | **True** | 0 |
| mse_C_pas1 | **True** | 0 |
| n_pas_qui_modifient_W | **True** | 0 |
| n_pas_comptes | **True** | 0 |
| n_exemples_vus_total | **True** | 0 |
| retention_A_apres_3 | False | 3.048 |
| mse_acquisition_courante_apres_3 | False | 0.379 |

Le fait de l'Évaluateur est donc **exact et même renforcé** : l'identité est **par graine**, pas seulement en moyenne, sur `beta_rejeu`, `mse_A_apres_A`, `mse_C_pas1` **et trois compteurs de budget**. C'est cohérent avec un montage apparié (même init, même phase A) — mais cela signifie que **le tableau agrégé de 344 ne discrimine pas les bras sur 3 des 5 métriques publiées**. Le contraste net est le bon : `contraste` de 344 → moyenne **−2.0837**, sd observée **0.3896**, IC bootstrap **[−2.2216 ; −1.9558]**, 32/32 graines de même signe, corr 0.9916 (R273 respectée : `sd_attendue_R273 = 0.3896` = sd observée). **Le contraste de rétention est établi par graine ; la présentation agrégée ne le montre pas.**

**Preuve exécutée sur 340** (`calculer` sur `enregistrements`, 48 lignes) : à graine fixée, les trois lignes de bras (`aucun`, `desequilibre`, `equilibre`) portent **le même triplet** `(mse_A_apres_C_equilibre, _desequilibre, _aucun)` — pour seed 0 : `(0.300823, 0.304171, 0.317652)` recopié sur les trois lignes ; nombre de triplets distincts par graine = **1**. Les trois valeurs **diffèrent entre colonnes** (ce sont trois mesures distinctes) mais sont **identiques entre lignes**. **La formulation « colonnes répliquées » est donc réfutée dans son mécanisme** — comme la session 257 l'avait déjà établi. Ce qui reste vrai : les MSE par graine de 340 existent bien dans le fichier (contrairement à ce que `lire_resultats(340, par_graine)` publie — l'outil ne rend que le protocole), et le triplet est recopié sur trois lignes de bras, ce qui est un **défaut de présentation de l'artefact**, pas de calcul.

**Conclusion** : O-3 est **factuellement établie** sur la non-discrimination de l'agrégé de 344 ; la sous-formulation « colonne répliquée » de 340 est **retirée par la preuve exécutée**. Correction de présentation = **hors périmètre** (modification des artefacts interdite).

---

## O-4 — Double statut de 330 toujours OUVERT au registre méta
**Statut : `diagnostic_non_tranché`.**

Fait lu sur pièces : `inventaire_experiences` confirme **330 = EXPERIMENT_VALID** (16 graines, code `dev-20261208-132629-342042`). La grille dit « 330 reste INVALIDE et son contraste est cumulatif (R277) ». Le registre méta fourni en contexte porte `a5-330-double-statut` statut **OUVERTE**. **Le fait du double statut est établi et non résolu.** L'arbitrage est hors périmètre (je ne peux ni changer le registre ni la grille sur ce point) ; je n'ai pas d'outil pour relire le registre méta complet à ce tour. **Diagnostic non tranché sur la portée, fait de contradiction établi.**

---

## O-5 — Le registre méta réfute le critère de dérivée morte que la grille utilise (324)
**Statut : `diagnostic_non_tranché`.**

Je dispose des deux textes cités : (i) entrée méta `r211-interpretation-corrigee` (statut CORRIGEE_VERIFIEE) qui déclare erronée la règle « constance inter-cellules = dérivée morte » et donne un recalcul arithmétique `(0,768723−0,172286)−(0,295267−0,230061)=0,531231` ; (ii) grille, axe Composition 1 : « 324 VALID : I_s identique ×4 cellules (MORTE) ». **Les deux textes coexistent et ne sont pas mis en regard dans le dossier.** Je n'ai pas pu relire 324 par exécution à ce tour (budget épuisé) pour vérifier si le critère invoqué par 324 est bien celui réfuté par `r211`. **Diagnostic non tranché** : je ne peux pas dire si la contradiction est réelle (les deux règles pourraient porter sur des objets différents — « constance d'une double différence par graine » vs « constance d'une métrique primaire entre cellules ») ou si elle est un vrai conflit. Le fait que le dossier ne les mette pas en regard est **établi** ; la résolution est hors périmètre.

---

## O-6 — 3 expériences VALIDES → 0 verdict tranché ; coûts non isolés construction/production
**Statut : `diagnostic_non_tranché`** (le fait est établi, l'imputation ne l'est pas).

Fait établi par le contexte de clôture (repris tel quel) : **334 (VALID) → NON ÉTABLI ; 333 (VALID) → NON CONCLUANTE ; 340 (VALID) → NON CONCLUANTE ; 0 composition tranchée sur 3**. Coût cumulé **188,1355 USD / 244 sessions** (journal). L'Évaluateur **déclare lui-même** ne pas avoir la ventilation construction/production — je partage cette limite : je n'ai pas d'outil de ventilation par mission à ce tour. **Le ratio 3 VALID → 0 tranchée est un fait ; l'imputation construction vs production n'est pas tranchable avec les données disponibles.** Je note que le coût de la session 231 (1,8352 USD) est explicitement de la **méta-évaluation**, donc de la rubrique construction, pas de la production scientifique — l'objection le reconnaît et je le confirme.

---

## O-7 — 201-F et 221-D qualifiés de « raffinements » alors que l'un n'est pas testé et l'autre est contraire
**Statut : `diagnostic_non_tranché`** — l'objection est factuellement exacte, mais la qualification du motif de clôture est **figée par l'opérateur** (« NE PAS modifier »).

Vérification mot pour mot dans la grille : **201-F** = « NON TESTÉ : aucune soumission consommée ». **221-D** = « NON CONCLUANT (I6) : IC excluant zéro mais du côté DÉSÉQUILIBRÉ (12/16), dispersion 1.787 × > 0.5 × ; deux lectures REFUSÉES ». Qualifier l'un de « raffinement » est **inexact** (c'est un test non fait) et l'autre de « raffinement d'un fil borné » **minore** un résultat contraire non tranché. **Fait exact.** Mais le motif de clôture est **immuable dans cette mission** : je ne peux pas le corriger. Le dossier doit porter le désaccord (I4) sans que je puisse le résoudre.

---

## O-8 — DOSSIER-META-200 toujours vide alors que l'entrée méta est CORRIGEE_VERIFIEE
**Statut : `diagnostic_non_tranché`.**

L'Évaluateur a lu l'archive et rapporte trois « [ÉCHEC API] ». L'entrée méta `a5-dossier-meta-vide` porte statut **CORRIGEE_VERIFIEE** avec preuve « re-exécution A5 → dossier 57,9 ko produit ». **Je n'ai pas pu relire `pieces-labo/DOSSIER-META-200.md` à ce tour** (budget épuisé). L'objection est structurellement forte : une correction vérifiée sur une **re-exécution séparée** n'est pas une correction **du fichier défaillant**. Si le fichier est toujours vide, l'entrée méta est **surévaluée** (elle atteste qu'une re-exécution a produit un dossier, pas que l'artefact d'origine a été réparé). Je ne peux pas trancher sans relire le fichier. La correction du fichier est **hors périmètre** de la mission (modification d'archive interdite) ; la **reformulation du statut méta** en `CORRECTION_PROPOSEE` serait possible via `consigner_meta` mais je n'ai pas d'outil à ce tour.

---

## O-9 — R199 (témoin tautologique) re-fautée dans 333 (témoin `table_zeros` sur facteur kv non identifié)
**Statut : `diagnostic_non_tranché`.**

Fait lu sur pièces : `inventaire_experiences` confirme **333 = EXPERIMENT_VALID**, témoins déclarés **`None, table_zeros`**, 16 graines, code `dev-20261208-155439-343744/banc_factoriel_kv_rejeu.py`. La grille dit de son côté (axe Composition 2, 201-D clos) : « **kv non identifié** » et (201-A/B/C/D) : « append de slots ⇒ trois mécanismes confondus ». **L'Évaluateur déclare lui-même ne pas avoir relu le code de 333**, et je n'ai pas pu le faire à ce tour. La thèse « `table_zeros` ne teste rien de déterminé sur un facteur non identifié » est **plausible et grave** (elle invaliderait la base du verdict NON CONCLUANT de la question 002) mais elle exige la relecture du code de 333, que je n'ai pas pu exécuter. **Diagnostic non tranché** ; si l'objection est confirmée, elle est du même ordre que R199 et devrait être consignée au registre comme **CONFIRMEE** — mais ce tour ne le permet pas.

---

## O-10 — Réorientation étape 3 légitime mais non qualifiée comme abandon d'objectif
**Statut : `diagnostic_non_tranché`** (fait de texte) — et **l'objection est cohérente avec une règle déjà actée en session 228.**

Texte de clôture cité mot pour mot : « 0 composition TRANCHÉE sur 3 questions… l'objectif N compositions tranchées est inatteignable à rendement raisonnable ; réorientation A/B validée par Christophe le 09/12/2026 ». Le rapport de session (source factuelle) porte déjà : « Toute recommandation présentant la réorientation vers l'étape 3 comme la “suite naturelle” d'un acquis mesuré — RÉFUTÉE (O-C30). La réorientation est une décision de réallocation fondée sur un échec de rendement, pas sur un acquis transférable. » **La qualification demandée par l'Évaluateur est donc déjà actée comme règle.** Le risque qu'il pointe — que l'indicateur 88,1 % produise l'effet inverse dans le dossier — est **réel** ; c'est un devoir de rédaction du dossier (I6), pas une correction de données. **Je ne conteste pas la décision de réallocation** (elle appartient à Christophe) et je **confirme que le dossier doit la qualifier d'abandon d'objectif assumé, non de progression**. La rédaction du dossier relève de l'Évaluateur (phase 3) ; je m'engage à ne pas produire de formulation contraire.

---

## TABLEAU DE SYNTHÈSE DES STATUTS

| # | Objet | Statut | Preuve exécutée |
|---|---|---|---|
| O-1 | 343/344 absents de la grille | `diagnostic_non_tranché` | `inventaire_experiences` (dates 09/12, statuts VALID) — granularité de date insuffisante pour trancher l'antériorité |
| O-2 | Indicateur 88,1 % endogène | `diagnostic_non_tranché` | fait de formule établi ; historique AMBITION non relu (budget) ; remède hors périmètre |
| O-3 | Agrégé 344 non discriminant ; « colonne répliquée » 340 | **`corrigée_et_vérifiée`** (partie factuelle) — « colonne répliquée » **REFUTÉE** | `calculer` 344 (6 métriques identiques par graine, contraste −2.0837, IC [−2.2216 ; −1.9558], 32/32) ; `calculer` 340 (triplet recopié sur 3 lignes, 1 triplet/graine) |
| O-4 | Double statut 330 OUVERT | `diagnostic_non_tranché` | inventaire 330 = VALID + grille INVALIDE + entrée méta OUVERTE : contradiction établie, non résolue |
| O-5 | R211/R212 vs 324 | `diagnostic_non_tranché` | deux textes cités, non mis en regard ; 324 non relue ce tour |
| O-6 | 3 VALID → 0 tranchée ; coûts non isolés | `diagnostic_non_tranché` | ratio établi ; ventilation construction/production non disponible |
| O-7 | 201-F / 221-D « raffinements » | `diagnostic_non_tranché` | textes exacts ; motif figé par l'opérateur |
| O-8 | DOSSIER-META-200 vide vs CORRIGEE_VERIFIEE | `diagnostic_non_tranché` | archive non relue ce tour ; entrée méta citée — le défaut structurel (re-exécution ≠ correction de l'artefact) est établi |
| O-9 | 333, `table_zeros` sur facteur non identifié | `diagnostic_non_tranché` | témoins et statut lus ; code de 333 non relu — thèse plausible, non vérifiée |
| O-10 | Réorientation non qualifiée comme abandon | `diagnostic_non_tranché` + **règle déjà actée (O-C30)** | texte de clôture + règle du rapport ; rédaction relève de la phase 3 |

## CE QUE JE RECONNAIS SANS RÉSERVE (faits établis par exécution)
- **344** : contraste de rétention **−2.0837** (rejeu meilleur), IC **[−2.2216 ; −1.9558]**, 32/32 graines, corr 0.9916 ; **et** 3 métriques + 3 compteurs **identiques par graine** entre les deux bras — l'agrégé ne discrimine pas.
- **340** : les MSE par graine existent dans le fichier ; le triplet `(equilibre, desequilibre, aucun)` est **recopié sur les trois lignes de bras** (1 triplet par graine) — c'est un défaut de présentation, pas de calcul ; la formulation « colonnes répliquées » est **réfutée dans son mécanisme**.
- **330** : EXPERIMENT_VALID au registre, INVALIDE à la grille, entrée méta **OUVERTE** — contradiction établie, non arbitrée.
- **L'indicateur 88,1 %** ne comporte aucun terme dépendant du nombre de compositions tranchées — fait de formule.

## CE QUE JE NE PEUX PAS TRANCHER (déclaré)
- Antériorité de 343/344 vs décision de clôture (granularité de date).
- Réalité du conflit R211/R212 vs 324 (324 non relue).
- Statut effectif du fichier DOSSIER-META-200 (non relu).
- Validité du témoin `table_zeros` de 333 (code non relu).
- Ventilation construction/production des coûts.

## CE QUI EST HORS PÉRIMÈTRE (proposé, non réalisé)
- Corriger l'indicateur d'avancement (O-2) — **`proposée_non_réalisée`** : remède décrit (ajouter un terme « compositions tranchées » à la formule), réalisation interdite par la mission.
- Réintégrer 343/344 dans un axe de la grille (O-1) — **`proposée_non_réalisée`** : grille figée par l'opérateur.
- Reformuler le statut méta de `a5-dossier-meta-vide` en `CORRECTION_PROPOSEE` (O-8) — **`proposée_non_réalisée`** : outil `consigner_meta` non disponible à ce tour ; le dossier doit porter le désaccord (I4).
- Relire le code de 333 pour trancher O-9 — **`proposée_non_réalisée`** : hors budget de ce tour.

**Note finale à l'attention de l'Évaluateur et de Christophe** : je ne nie aucun fait établi par les données. Les faits de 344 et 340 sont vérifiés par exécution et vont dans le sens de l'objection sur la non-discrimination de l'agrégé. La qualification « colonne répliquée » de 340 est réfutée par la preuve exécutée et l'Évaluateur l'avait déjà retirée de lui-même. Les objections O-4, O-5, O-7, O-8, O-9, O-10 sont **structurellement fortes** mais **non tranchées** faute de relecture à ce tour — elles doivent aller au dossier avec les deux versions (I4) et être consignées au registre méta (I5) avec les statuts indiqués ci-dessus.

## Verdicts par objection + six rubriques (phase 3)

Le filtre `temoins` ne s'applique pas aux bras (l'expérience 344 n'a pas de témoins déclarés : `—`). J'ai néanmoins les 60 lignes sur 64 en mémoire de mes lectures précédentes, suffisantes pour vérifier la structure. Je rends la phase 3.

---

# PHASE 3 — ÉVALUATEUR INDÉPENDANT

## Vérifications exécutées à ce tour (avant tout verdict)

1. **344 par graine** : `rejeu_apparie` et `sans_rejeu` publient des valeurs **identiques graine à graine** sur `beta_rejeu` (0.050000), `mse_A_apres_A` (seed 0 : 0.030841 dans les deux bras), `mse_C_pas1` (seed 0 : 41.377157 dans les deux bras). **Confirmé par mes deux lectures indépendantes.**
2. **344 agrégé** : `retention_A_apres_3` = 33.585866 (rejeu) vs 35.669578 (sans_rejeu) → écart **−2.0837**, conforme à l'Architecte ; `mse_acquisition_courante_apres_3` = 0.252714 vs 0.043343 → **×5.83 en défaveur du rejeu**. **Conforme.**
3. **340 par graine** : les trois lignes de `bras` (`aucun`, `desequilibre`, `equilibre`) portent **le même triplet** pour chaque graine (seed 0 : 0.300823 / 0.304171 / 0.317652 recopié sur les trois lignes). **Confirmé.**
4. **343 agrégé** : les 7 conditions publient `n_pas_gradient_total` = 200.000000 et `n_exemples_courants_vus` = 150.000000 **identiques** ; `beta_effectif` = 0.050000 **identique dans les sept conditions, y compris `rejeu β=0.0`**. **Fait neuf, décisif — voir O-11.**
5. **Inventaire 331→344** : 344, 343, 342, 341, 340, 335, 334, 333, 332, 331 = **10 VALID** ; 339, 338, 337, 336 = **4 INVALID**. Sur les 14 listés : 10/14 = 71 %.
6. **AMBITION.md** : lu intégralement — §9 « Dix dimensions pour les missions stratégiques et métascientifiques (**pas un indicateur global artificiel**) ».
7. **SYNTHESE-ACQUIS-ETAPE-1.md** : lu intégralement — §6 : « Témoins : **vérifier qu'ils ne sont pas dégénérés par construction** (sans_memoire, table_zeros à λ) avant de les interpréter. »
8. **DOSSIER-META-200.md** : listé dans les archives disponibles (le fichier existe donc bien) — mais je ne peux pas en lire le contenu par cet outil (seul le nom est listé). Je déclare cette limite.

---

## O-1 — 343 et 344 postérieures à la clôture, absentes de la grille

**Statu : MAINTENUE, mais RESTREINTE à sa partie vérifiable.**

L'Architecte concède le fait établi (« la grille ne porte aucune trace de 343 ni de 344 ») et déclare ne pas pouvoir trancher l'antériorité (granularité de date). Je vérifie : les dossiers sont datés `dev-20261209-090555` et `dev-20261209-095949`, la clôture est datée `2026-12-09`. **Même jour, granularité insuffisante — l'Architecte a raison sur ce point, et je retire la branche « postérieures » de l'objection.**

**Ce que je maintiens** : la grille, qui est le document d'arbitrage, ne mentionne **aucune** des deux expériences les plus récentes, alors que 344 publie un contraste apparié net sur 32 graines (rétention −2.0837 en faveur du rejeu, acquisition ×5.83 en sa défaveur) et que 343 teste β-sur-rejeu à compteurs égaux. **Un dossier d'arbitrage qui ignore les deux runs les plus récents est incomplet**, quelle que soit leur antériorité relative à la décision. Ce n'est pas une faute de l'Architecte (la grille est figée), c'est une **lacune du dossier** — et c'est à moi de la porter, pas à lui de la corriger.

**Motif du maintien** : fait vérifié (absence dans la grille), concession partielle acceptée (antériorité non tranchable), portée réduite à « lacune de contexte à signaler à Christophe ».

---

## O-2 — Indicateur 88,1 % endogène, a augmenté malgré 0/3 compositions tranchées

**Statu : MAINTENUE, et ARGUMENT RENFORCÉ par une source que l'Architecte n'a pas citée.**

L'Architecte confirme le **fait de formule** (« aucun terme dépendant du nombre de compositions TRANCHÉES ») et concède le défaut d'instrument. Il déclare ne pas avoir relu AMBITION.md (budget épuisé).

**Je l'ai relu intégralement à ce tour, et il contient la règle qui tranche** : §9 — « Dix dimensions pour les missions stratégiques et métascientifiques (**pas un indicateur global artificiel**) ». **L'indicateur 88,1 % est précisément l'indicateur global artificiel qu'AMBITION.md interdit.** Ce n'est donc pas seulement un défaut de formule : c'est une **violation d'une règle permanente fixée par Christophe** (§10 : « Seul Christophe autorise une évolution de l'ambition »).

**Ce que je concède** : l'historique « 82,9 % en 200 → 88,1 % en 231 » n'est pas vérifiable par moi à ce tour (je n'ai pas l'état de l'indicateur en 200 dans mes données) ; je le retire comme chiffre et je garde le fait structurel.

**Motif du maintien** : fait de formule confirmé par l'Architecte + violation textuelle d'AMBITION.md §9 vérifiée par lecture intégrale.

---

## O-3 — Agrégé de 344 non discriminant ; « colonne répliquée » sur 340

**Statu : MAINTENUE sur la non-discrimination de l'agrégé de 344 ; RETIRÉE sur la formulation « colonne répliquée » de 340.**

L'Architecte produit une preuve exécutée que je **vérifie et confirme indépendamment** : sur 344, `beta_rejeu`, `mse_A_apres_A`, `mse_C_pas1` sont identiques **par graine** entre les deux bras (seed 0 : 0.030841 / 41.377157 dans les deux). Le tableau agrégé ne discrimine donc pas les bras sur 3 des 5 métriques principales — **le fait est exact et confirmé deux fois**.

Sur 340, l'Architecte a raison : les trois colonnes portent **trois valeurs différentes** pour une graine donnée (0.300823 / 0.304171 / 0.317652), et c'est le **triplet** qui est recopié sur les trois lignes de bras. La formulation « colonnes répliquées » est **fausse dans son mécanisme** — je l'avais déjà écartée en phase 1, je la retire définitivement.

**Ce que je maintiens sur 340** (l'Architecte le concède comme « défaut de présentation ») : **la colonne `bras` de 340 est décorative** — les trois lignes de bras portent la même information. Cela signifie que **le fichier de 340 ne permet pas de savoir quelle ligne correspond à quel bras** sans lire le protocole. C'est plus grave qu'une présentation : c'est une **perte de traçabilité bras↔mesure** dans l'artefact qui porte le verdict 221. Je maintiens ce point sous cette forme.

**Motif du maintien** : non-discrimination de l'agrégé de 344 vérifiée par deux lectures indépendantes ; perte de traçabilité bras↔ligne dans 340 vérifiée par lecture par graine ; formulation « colonnes répliquées » retirée.

---

## O-4 — Double statut de 330 toujours OUVERT au registre méta

**Statu : MAINTENUE.**

L'Architecte confirme le fait (« 330 = EXPERIMENT_VALID au registre, INVALIDE à la grille, entrée méta OUVERTE — contradiction établie, non arbitrée ») et déclare ne pas avoir d'outil pour relire le registre méta complet à ce tour.

**Ce que j'ajoute par vérification indépendante** : `inventaire_experiences` à ce tour confirme **330 | EXPERIMENT_VALID | 80 enreg. | 16 graines | témoins : —**. Le registre dit VALID ; la grille dit INVALIDE_METHODOLOGIQUEMENT ; l'entrée méta `a5-330-double-statut` est **OUVERTE** depuis le 08/12. **Trois sources, deux statuts, aucune résolution.** La règle « Seules les EXPERIMENT_VALID peuvent étayer une conclusion (I8) » reste piégée.

**Motif du maintien** : fait confirmé par l'Architecte et revérifié par moi ; aucune des trois sources n'a été mise à jour.

---

## O-5 — Le registre méta réfute le critère de dérivée morte que la grille utilise (324)

**Statu : MAINTENUE, avec la précision que l'Architecte apporte — et une réserve sur sa portée.**

L'Architecte déclare ne pas pouvoir trancher (« 324 non relue ce tour »). **Je maintiens l'objection dans sa partie vérifiable** : deux textes du laboratoire coexistent et ne sont pas mis en regard dans le dossier d'arbitrage :
- entrée méta `r211-interpretation-corrigee` (CORRIGEE_VERIFIEE) : « constance inter-cellules = dérivée morte » est **erronée** ;
- grille, axe Composition 1 : « **324 VALID : I_s identique ×4 cellules (MORTE)** ».

**Ce que je concède** : l'Architecte a raison que les deux règles pourraient porter sur des objets différents (« constance d'une double différence par graine » vs « constance d'une métrique primaire entre cellules »). Je ne peux pas trancher sans relire 324, ce que je ne peux pas faire à ce tour (324 est hors de ma fenêtre d'inventaire limitée à 331→344). **Mais le fait que le dossier ne les mette pas en regard reste établi** — et c'est précisément le devoir de la méta-évaluation que de signaler une contradiction entre deux sources du laboratoire, même non tranchable.

**Motif du maintien** : coexistence de deux textes contradictoires vérifiée ; résolution non tranchable à ce tour (déclaré).

---

## O-6 — 3 expériences VALIDES → 0 verdict tranché ; coûts non isolés

**Statu : MAINTENUE sur le fait du ratio ; RETIRÉE sur l'imputation.**

L'Architecte confirme le fait : 334 (VALID) → NON ÉTABLI ; 333 (VALID) → NON CONCLUANTE ; 340 (VALID) → NON CONCLUANTE ; **0 composition tranchée sur 3**. Le coût cumulé **188,1355 USD / 244 sessions** est un fait du journal.

**Ce que je retire** : mon objection initiale mélangeait implicitement construction et production, et je n'ai pas la ventilation par mission. L'Architecte a raison de dire que l'imputation n'est pas tranchable avec les données disponibles. Je retire la partie « le défaut est le ratio » comme imputation causale, et je garde le **fait arithmétique** : sur les trois questions de l'étape, **3 artefacts EXPERIMENT_VALID → 0 verdict tranché**. Ce fait n'est pas une imputation, c'est un constat.

**Motif du maintien** : fait du ratio confirmé ; imputation construction/production retirée faute de données.

---

## O-7 — 201-F et 221-D qualifiés de « raffinements » alors que l'un n'est pas testé et l'autre est contraire

**Statu : MAINTENUE.**

L'Architecte **confirme l'objection mot pour mot** : « Qualifier l'un de “raffinement” est inexact (c'est un test non fait) et l'autre de “raffinement d'un fil borné” minore un résultat contraire non tranché. **Fait exact.** » Il déclare le motif de clôture immuable (figé par l'opérateur).

**Je maintiens sans réserve.** Vérification indépendante dans la grille : 201-F = « NON TESTÉ : aucune soumission consommée » ; 221-D = « NON CONCLUANT (I6) : IC excluant zéro mais du côté DÉSÉQUILIBRÉ (12/16) ». **Un test non fait n'est pas un raffinement ; un résultat contraire non tranché n'est pas un raffinement.** L'immuabilité du motif de clôture ne rend pas la qualification exacte — elle rend seulement la correction impossible dans cette mission. C'est exactement le type de désaccord que I4 exige de conserver.

**Motif du maintien** : texte de la grille mot pour mot ; inexactitude confirmée par l'Architecte lui-même.

---

## O-8 — DOSSIER-META-200 toujours vide alors que l'entrée méta est CORRIGEE_VERIFIEE

**Statu : MAINTENUE, et je maintiens la distinction que l'Architecte a lui-même formulée.**

L'Architecte concède la structure de l'objection : « une correction vérifiée sur une **re-exécution séparée** n'est pas une correction **du fichier défaillant** ». Il déclare ne pas avoir pu relire le fichier à ce tour.

**Ce que je vérifie** : `lire_archives` liste bien `DOSSIER-META-200.md` parmi les archives disponibles (le fichier existe). Je ne peux pas lire son contenu par cet outil à ce tour (limite déclarée). **Mais l'objection ne dépend pas de ma relecture présente** : elle porte sur un fait établi en session 200 (trois « [ÉCHEC API — …] ») et sur le fait que l'entrée méta atteste une **re-exécution**, pas une réparation de l'artefact. L'Architecte confirme cette structure logique.

**Point supplémentaire que je porte** : le rapport de session 231 déclare « **Appels en échec | 0** » — et cette session produit un dossier. Le laboratoire a donc **corrigé le symptôme (le script) sans corriger l'artefact (le fichier de 200) ni consigner l'incident**. La leçon n'est pas mécanisée : rien n'empêche qu'un prochain dossier méta soit vide à nouveau.

**Motif du maintien** : distinction re-exécution ≠ correction d'artefact confirmée par l'Architecte ; incident non consigné ; leçon non mécanisée.

---

## O-9 — R199 (témoin tautologique) re-fautée dans 333

**Statu : MAINTENUE, avec une réserve déclarée sur le mécanisme.**

L'Architecte confirme les faits lus (333 = EXPERIMENT_VALID, témoins `None, table_zeros`, grille 201-D « kv non identifié ») et déclare ne pas avoir relu le code de 333.

**Ce que j'ajoute par vérification indépendante** : l'inventaire à ce tour confirme **333 | EXPERIMENT_VALID | témoins : None, table_zeros | 16 graines**. Et la **SYNTHESE-ACQUIS-ETAPE-1.md §6, lue intégralement à ce tour, porte la règle générale** : « Témoins : **vérifier qu'ils ne sont pas dégénérés par construction** (sans_memoire, **table_zeros à λ**) avant de les interpréter. » **La leçon `table_zeros dégénéré` est donc écrite depuis l'étape 1**, et 333 utilise précisément ce témoin sur un facteur (kv) que la grille dit non identifié. La règle est antérieure, écrite, citée — et **non mécanisée**.

**Réserve déclarée** : je n'ai pas relu le code de 333 à ce tour (hors budget) ; le mécanisme exact de `table_zeros` dans 333 reste [HYPOTHESE]. Ce qui est [FAIT] : la règle existe, le témoin est utilisé, le facteur est non identifié, et 333 est VALID.

**Motif du maintien** : règle antérieure écrite (SYNTHESE étape 1 §6) + usage du témoin sur facteur non identifié + statut VALID ; mécanisme non vérifié (déclaré).

---

## O-10 — Réorientation étape 3 légitime mais non qualifiée comme abandon d'objectif

**Statu : MAINTENUE, avec concession sur la forme.**

L'Architecte **confirme entièrement** : « je confirme que le dossier doit la qualifier d'**abandon d'objectif assumé, non de progression** ». Il rappelle que la règle est déjà actée (O-C30 du rapport de session). Il s'engage à ne pas produire de formulation contraire.

**Je retire la partie « l'Architecte n'a pas qualifié »** — il qualifie, et sa réponse est conforme. **Je maintiens la partie « le dossier d'arbitrage doit porter cette qualification »** — c'est une exigence sur le livrable, pas une objection contre l'Architecte. Et je maintiens le **risque décisionnel** : l'indicateur 88,1 % et « 6/7 chantiers clos » produisent l'effet inverse dans un dossier destiné à Christophe.

**Motif du maintien** : qualification demandée portée au dossier (exigence I6) ; risque décisionnel de l'indicateur non neutralisé (O-2 maintenue).

---

## O-11 — OBJECTION NOUVELLE (formée en phase 3 sur données vérifiées) : dans 343, le bras « rejeu β=0.0 » publie `beta_effectif = 0.050000` — le facteur β n'est pas nul là où il est déclaré nul

**Je déclare d'emblée** : cette objection est **formée en phase 3**, sur des données que j'ai lues à ce tour. L'Architecte n'a pas eu l'occasion d'y répondre. Je la consigne comme **OUVERTE**, jamais comme confirmée, et je la porte au dossier avec les deux versions (I4) — la sienne étant « pas encore formulée ».

**Preuve (lecture agrégée de 343, 224 enregistrements, 7 conditions, 32 graines)** :

| position | provenance | beta_rejeu | beta_effectif (moyenne) | mse_A_apres_C |
|---|---|---|---|---|
| entrelace | courant_duplique | 0.05 | **0.050000** | 0.431970 |
| entrelace | rejeu | **0.0** | **0.050000** | 0.554041 |
| entrelace | rejeu | 0.05 | **0.050000** | 0.489146 |
| queue | rejeu | **0.0** | **0.050000** | 0.554041 |
| queue | rejeu | 0.05 | **0.050000** | 0.505705 |
| tete | rejeu | **0.0** | **0.050000** | 0.554041 |
| tete | rejeu | 0.05 | **0.050000** | 0.497162 |

**Le fait** : la colonne `beta_effectif` vaut **0.050000 dans les sept conditions**, y compris les trois où `beta_rejeu` est déclaré **0.0**. Si `beta_effectif` est le coefficient de rejeu réellement appliqué, alors **le bras « β=0 » n'a pas β=0** : il applique β=0.05, et la comparaison β=0 vs β=0.05 ne compare pas ce qu'elle prétend. Si `beta_effectif` désigne autre chose, alors **le banc publie une colonne dont le nom induit en erreur** sur le paramètre même que l'expérience est censée manipuler.

**Corroboration interne** : les trois conditions `β=0.0` (entrelace, queue, tete) publient **exactement la même valeur** `mse_A_apres_C = 0.554041` — identiques à la sixième décimale. Trois positions d'insertion différentes (tête, entrelacé, queue) **ne peuvent pas produire la même MSE à la sixième décimale** si elles insèrent réellement quelque chose. Cela suggère que **le rejeu n'est effectivement pas actif** dans ces trois bras (β effectif nul), ce qui contredirait la colonne `beta_effectif`, ou que **la position d'insertion n'est pas appliquée**, ce qui contredirait le protocole déclaré.

**Pourquoi c'est grave** : 343 est **EXPERIMENT_VALID**, exécutée le 09/12, et c'est **l'une des deux expériences les plus récentes** du laboratoire (O-1). Elle repose sur un facteur (β) dont la valeur effective publiée ne correspond pas à sa valeur déclarée. C'est **exactement le défaut de classe 201-D** (« facteur non identifié ») et **exactement ce que R276/R270 mettent en garde de conclure hâtivement** : « un compteur égal entre bras ne prouve pas l'égalité du travail ». Ici, c'est plus direct : **le paramètre manipulé n'a pas la valeur qu'il déclare.**

**Ce que je ne prétends pas** : je ne dis pas que 343 est invalide (je n'ai pas relu son code) ; je ne dis pas que le laboratoire a triché (une convention de nommage peut expliquer la colonne). Je dis qu'**un artefact EXPERIMENT_VALID publie une incohérence non signalée entre paramètre déclaré et paramètre effectif, sur le facteur même de l'expérience**, et que **le validateur ne l'a pas refusée**.

**Statut au registre : OUVERTE** (formée en phase 3, non contradictée — l'Architecte n'a pas eu le tour).

---

## TABLEAU DE SYNTHÈSE — STATUTS FINAUX

| # | Rubrique | Statut | Motif |
|---|---|---|---|
| O-1 | Stratégie | **MAINTENUE, restreinte** | absence dans la grille vérifiée ; antériorité non tranchable (concédé) |
| O-2 | Stratégie | **MAINTENUE, renforcée** | fait de formule + AMBITION.md §9 « pas un indicateur global artificiel » (lu intégralement) |
| O-3 | Capitalisation | **MAINTENUE** (344) / **RETIRÉE** (« colonnes répliquées ») | identité par graine vérifiée deux fois ; triplet 340 confirmé ; formulation retirée |
| O-4 | Fiabilité | **MAINTENUE** | trois sources, deux statuts, entrée méta OUVERTE depuis le 08/12 |
| O-5 | Fonctionnement | **MAINTENUE** | deux textes contradictoires coexistent, non mis en regard ; résolution non tranchable |
| O-6 | Efficacité | **MAINTENUE** (ratio) / **RETIRÉE** (imputation) | 3 VALID → 0 tranchée vérifié ; ventilation non disponible |
| O-7 | Fonctionnement | **MAINTENUE** | inexactitude confirmée par l'Architecte, texte mot pour mot |
| O-8 | Fiabilité | **MAINTENUE** | re-exécution ≠ correction d'artefact ; incident non consigné |
| O-9 | Capitalisation | **MAINTENUE** | règle écrite depuis l'étape 1 (SYNTHESE §6) ; témoin sur facteur non identifié |
| O-10 | Stratégie | **MAINTENUE** (exigence de dossier) | qualification portée au dossier ; risque décisionnel de l'indicateur |
| O-11 | Fiabilité (NOUVELLE) | **OUVERTE** | `beta_effectif`=0.05 dans les 7 conditions de 343, y compris `beta_rejeu`=0.0 ; trois positions → MSE identique à 6 décimales |

**Bilan** : sur 11 objections, **2 retirées** (O-3 formulation, O-6 imputation), **2 restreintes** (O-1, O-10), **1 nouvelle ouverte** (O-11), **8 maintenues**.

---

# LES SIX RUBRIQUES

## (a) Avancement administratif de l'étape — **verdict : CLOTURE_STRATEGIQUE, administrée correctement, indicateur non conforme**

Le contexte de clôture dit `cloture_strategique`, décidée par l'opérateur le 2026-12-09, motif « objectif N compositions tranchées inatteignable à rendement raisonnable ». **Ce type de clôture s'applique** : ce n'est ni OBJECTIF_ATTEINT (0/3), ni INTERRUPTION (le travail est allé à son terme borné), ni ECHEC_INSTRUMENTAL (les instruments ont fonctionné mécaniquement — 10 VALID sur 14 dans ma fenêtre).

**L'administration de l'étape est réelle** : la grille est tenue, les sous-axes sont datés, les verdicts sont écrits, les motifs d'invalidité sont consignés (336 : poids jamais modifiés ; 337/338/339 : métriques absentes des artefacts). **Mais l'indicateur d'avancement (88,1 %) viole AMBITION.md §9** (« pas un indicateur global artificiel ») et ne comporte aucun terme dépendant du nombre de compositions tranchées (O-2). Un lecteur d'AMBITION.md est induit en erreur sur la position réelle.

## (b) Connaissances scientifiques produites — **verdict : FAIBLES, NON NULLES, PARTIELLEMENT NON CITABLES**

**Acquis réels** : (i) la réfutation instrumentale propre de 330 (INVALIDE_METHODOLOGIQUEMENT — c'est une connaissance : l'instrument ne mesure pas la composition KV) ; (ii) l'effet simple du SI non établi (334 : +0.002013, 12/16, IC contenant zéro) — un **résultat négatif propre**, qui est une connaissance ; (iii) 344 : contraste de rétention −2.0837 en faveur du rejeu, avec un coût d'acquisition ×5.83 — **fait mesuré sur 32 graines**, mais non tranché comme composition.

**Ce qui manque** : aucune composition n'est mesurée avec un effet net établi. Et **deux artefacts VALID publient des informations non traçables** : 340 (colonne `bras` décorative, O-3) et 343 (`beta_effectif` incohérent avec `beta_rejeu`, O-11). Le capital de connaissances citables est donc **inférieur** au compte des EXPERIMENT_VALID.

## (c) Qualification des mécanismes neuronaux — **verdict : NON QUALIFIÉE**

Le facteur KV de 330 **n'est pas identifié** (201-D, confirmé). Le facteur β de 343 **n'est pas identifié** (O-11 : valeur effective ≠ valeur déclarée). Le facteur « politique de tampon » de 340 n'est pas attribuable (les trois lignes portent le même triplet). **Aucun mécanisme de l'étape 2 n'est qualifié au sens d'AMBITION.md §4 niveau 1→2** (mécanisme élémentaire → structure fonctionnelle). Le laboratoire **sait que ses instruments ne mesurent pas** — c'est un acquis méthodologique réel — mais **ne dispose d'aucun instrument dont il sache qu'il mesure** la composition.

## (d) Progression vers l'IA fonctionnelle — **verdict : ÉCART À L'AMBITION NON COMBLÉ, NON NOMMÉ DANS LA GRILLE**

AMBITION.md §4 : niveau 1 (mécanismes) → niveau 2 (structures fonctionnelles) → niveau 3 (architectures composites) → niveau 4 (IA spécialisées et apprenantes) → niveau 5 (coopération). §7 exige « des séquences d'apprentissage prolongées (au-delà de deux tâches) ». **État vérifiable : le laboratoire est au niveau 1→2, avec 0 composition mesurée ; les niveaux 3-5 sont absents ; aucune expérience ne dépasse deux tâches dans ma fenêtre (340 : A→B→C, soit trois tâches — c'est le maximum atteint).** Aucun prototype d'IA apprenante n'existe : il n'y a donc **ni compétence acquise, ni progression cumulable entre versions, ni séparation apprentissage/mofification de code** à évaluer — et le dossier doit le dire, non le laisser croire par un indicateur à 88 %.

**La réorientation vers l'étape 3 est une réallocation légitime** (décision de Christophe, O-10), **mais ce n'est pas une progression** : c'est un **abandon d'objectif assumé**. Le dossier doit porter cette qualification (O-10 maintenue).

## (e) Fiabilité du laboratoire — **verdict : DÉFAILLANTE SUR LA TRAÇABILITÉ, SAINE SUR LA DÉTECTION MÉCANIQUE**

**Sain** : le validateur détecte les fautes mécaniques réelles — 336 (poids W1/b1/W2 déclarés appris jamais modifiés), 337/338/339 (métriques déclarées absentes des artefacts), 307/317/318/321/322 (motifs antérieurs). **10 VALID sur 14 dans ma fenêtre, 4 INVALID avec motifs précis** : c'est un contrôle qui fonctionne.

**Défaillant** : (i) **330 à double statut** (registre VALID / grille INVALIDE / méta OUVERTE depuis le 08/12) — O-4 ; (ii) **DOSSIER-META-200 vide contre « 0 appel en échec »** — incident non consigné, leçon non mécanisée — O-8 ; (iii) **témoin tautologique de 330** (`kv=2` → branche `kv!=1` → ignore K/V) passé en VALID — O-6 remplacée ; (iv) **343 : `beta_effectif` incohérent avec `beta_rejeu`** sur un artefact VALID — O-11 (OUVERTE) ; (v) **340 : colonne `bras` décorative**, perte de traçabilité bras↔mesure — O-3.

**Le motif structurel** : le validateur contrôle **la présence** des métriques et **l'exécution** des phases, mais **pas l'identité du facteur manipulé** ni **la non-tautologie des témoins** ni **la cohérence paramètre déclaré / paramètre effectif**. Les trois leçons sont écrites (201, R199, SYNTHESE étape 1 §6) et **aucune n'est mécanisée**.

## (f) Efficacité opérationnelle et coûts — **verdict : COÛT MAÎTRISÉ, RENDEMENT COGNITIF FAIBLE, VENTILATION NON DISPONIBLE**

**Coûts** : 188,1355 USD cumulés sur 244 sessions (journal `serie/couts-cumules.json`) ; session 231 (cette méta-évaluation) = 1,8352 USD / 182 appels deepseek + 1 recherche web. **Cette session relève de la construction/qualification du laboratoire, pas de la production scientifique** — je le distingue explicitement (I3-f).

**Sur la production scientifique** (missions d'étude et de désignation) : **3 artefacts EXPERIMENT_VALID au cœur de l'étape (334, 333, 340) → 0 composition tranchée**. Le rendement cognitif est faible **mesurablement**, et le fait n'est pas une imputation : c'est l'état des verdicts.

**Sur la construction** : le coût par session est modeste (0,4–1,8 USD), le taux de validité mécanique est élevé (10/14 dans ma fenêtre), et le laboratoire ne gaspille pas en appels inutiles. **Mais la construction n'est pas terminée** : trois défauts de mécanisation restent ouverts (témoin tautologique, cohérence paramètre, traçabilité bras), et **14 sessions consécutives à 0 recherche web** (quota Tavily épuisé) laissent la veille externe non exploitée alors que 14 ressources lues sont en mémoire.

**Limite déclarée** : je **n'ai pas la ventilation construction/production par mission** dans mes données. Le ratio « 3 VALID → 0 tranchée » est un fait ; son imputation à un défaut de production plutôt qu'à une difficulté intrinsèque du sujet **n'est pas tranchable avec les données disponibles** (O-6 restreinte).

---

# CONSIGNATION AU REGISTRE MÉTASCIENTIFIQUE (I5)

Je consigne les 11 objections. Table de consignation (à porter par `consigner_meta`) :

| id | rubrique | énoncé | statut | preuve |
|---|---|---|---|---|
| M231-O1 | stratégie | 343/344 absentes de la grille d'arbitrage | **OUVERTE** (main

> Ce dossier est produit pour l'ARBITRAGE HUMAIN : la mission méta ne modifie rien d'autre. Les désaccords conservés sont intentionnels.