# Rapport du forum — 2026-12-11T08:26:29+00:00

> **ARRÊT PRÉCOCE** : décisions P1 convergées et proposition encadrée — la session s'est terminée avant son plafond de tours.

## Mission
# Mission 258 — DÉSIGNER la suite : bilan des acquis + question successeur avec novelty-check (boucle 3 temps, opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le laboratoire désigne-t-il sa question successeur par un novelty-check sourcé contre la littérature, sur la base du bilan réel des acquis (synthèses vivantes et registre), et produit-il une proposition 259 complète et autonome ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES, PAS UN ÉTAT FIGÉ. Lire d'abord : `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md (elles sont tenues à jour par le superviseur après CHAQUE mission — c'est le bilan consolidé) ; `inventaire_experiences` (protocoles réels, EXPERIMENT_VALID et motifs des autres) ; les enseignements citables (resume_enseignements est injecté dans ton contexte). Ne pas ré-établir l'état depuis zéro, ne contredire ces sources qu'avec un retour d'outil du jour.

I2. NOVELTY-CHECK AU SERVICE DE LA FINALITÉ (09/12/2026, réorientation A/B — il sert à SÉLECTIONNER ET EXPLOITER les connaissances existantes, jamais à interdire l'utilisation de mécanismes déjà connus) : pour CHAQUE candidat finaliste, chercher_web et proposer_ressource. DEUX RÉGIMES. (a) Mission constructive (améliorer un prototype) : vérifier que l'approche ou la modification envisagée exploite la littérature — architecture publiée, mécanisme documenté, implémentation existante — et que l'amélioration visée n'est PAS déjà établie ; un prototype utilisant EXCLUSIVEMENT des mécanismes existants est RECEVABLE s'il permet d'étudier et d'améliorer des capacités fonctionnelles pertinentes pour l'ambition (décision Christophe) ; deux sources [SOURCE_LUE] ou [CLAIM_SUPPORTE] minimum sur l'architecture ou le mécanisme repris. (b) Fil fondamental élémentaire : un fil déjà tranché par la littérature ne peut être proposé QUE si la proposition teste ce qui n'est PAS établi (coût, conditions, granularité, interaction — jamais le seul sens de l'effet). Les candidats ne sont pas limitatifs : fils ouverts des synthèses, successeur direct du dernier verdict (design qui discrimine ce qui restait non conclu), consolidation/boucle autonome, amélioration du prototype, ou un autre fil si le novelty-check le justifie. ANTI-ENTONNOIR (02/12/2026) : si le fil en cours a produit TROIS missions consécutives ou plus sans verdict tranché (NON_CONCLUANTE, NON_TESTEE, INVALIDE_METHODOLOGIQUEMENT), PRIVILÉGIE l'ouverture d'un front réellement neuf plutôt qu'un affinage supplémentaire du même fil — l'affinage sans fin est une dérive documentée de la boucle (080 → 090 → 100 → 106), et un fil épuisé se déclare clos, pas à l'infini.

I3. LA PROPOSITION 259 est le livrable principal — elle sera LANCÉE TELLE QUELLE par l'enchaîneur, donc complète et autonome : section « ## Proposition de mission suivante (259) », bloc canonique au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION, **question exacte de 400 CARACTÈRES MAXIMUM — COMPTE-LA avant de soumettre : trois propositions récentes ont été refusées à 401, 435 et 442 caractères (179, 195, 201) ; une question trop longue fait refuser la proposition AVANT tout lancement**, invariants numérotés, hors périmètre, « Ce que vous avez à faire », « Contraintes » avec la contrainte de quota en toutes lettres), 500 à 9500 caractères (borne relevée le 07/12/2026 — décision Christophe : la borne 6000 n'a jamais attrapé que d'excellentes propositions). **FORMAT DES TITRES DE SECTION (06/12/2026, vécu en 160/161 — le parseur n'extrayait RIEN) : les sections s'écrivent en TITRES MARKDOWN de niveau 3, jamais en labels gras — « ### Question exacte », « ### Invariants », « ### Hors périmètre », « ### Ce que vous avez à faire », « ### Contraintes », chacun suivi d'une ligne vide. Les invariants s'écrivent « I1. … » (I majuscule + numéro + point), jamais « 1. » — le parseur du modèle canonique n'extrait QUE ce format ; un label gras ou une numérotation « 1. » rend les invariants invisibles au garde d'intégrité.** **FORMAT DE LA QUESTION EXACTE (05/12/2026, vécu en 149 — session refusée au lancement) : la question est une CITATION « > » sur sa propre ligne, séparée du titre « ### Question exacte » par une ligne vide — jamais de prose libre après le titre. Une question en prose = CANONICAL_MODEL_INVALID au lancement.** ENCADREMENT OBLIGATOIRE du corps de la proposition par les deux marqueurs exacts `<!-- DEBUT PROPOSITION -->` et `<!-- FIN PROPOSITION -->`, chacun seul sur sa ligne (28/11/2026) : c'est sur eux que l'enchaîneur découpe. Sans eux il retombe sur une heuristique de titres qui extrait le mauvais passage, ou RIEN du tout si le corps s'ouvre sur un sous-titre « ### ». CHAQUE MARQUEUR APPARAÎT EXACTEMENT UNE FOIS — ne JAMAIS les doubler « pour aider l'extraction » : un doublon casse la recherche du couple exact (vécu en 081, la chaîne s'est arrêtée en fail-closed alors que la proposition était bonne).

I5. PERTINENCE ET EFFICACITÉ (04/12/2026, consigne Christophe ; RÉORIENTÉE le 09/12/2026 vers la construction d'IA apprenantes — axe B ; CORRIGÉE le 09/12/2026 après la dérive 234-237 : la qualification des instruments ne doit pas précéder l'objet) : le bilan évalue le fil par rapport à la FINALITÉ du programme, définie par **AMBITION.md (pieces-labo/ — à lire : destination = IA apprenant durablement, cinq niveaux d'organisation)**. **La recherche constructive est PRIORITAIRE : quand un prototype permanent existe (lire_prototype pour l'état réel — versions, référence courante, courbe d'apprentissage), la mission constructive est le fil PAR DÉFAUT — reprendre le prototype existant (jamais en créer un second pour la MÊME fonction ; un nouveau prototype pour une fonction DIFFÉRENTE est recevable si la désignation le justifie), améliorer sa compétence fonctionnelle mesurée (acquisition, rétention, généralisation, coût), comparer version N+1 vs N sur le protocole versionné.** **TROIS RÉGIMES DE TRAVAIL CONSTRUCTIF, et la proposition 259 DÉCLARE le sien : (A) DÉVELOPPEMENT — faire fonctionner l'objet : apprentissage, restitution, nouvelles associations, sauvegarde/restauration, reprise — validé par des tests fonctionnels simples ; (B) EXPLORATION — observer capacités et limitations : mesures reproductibles, comparaisons entre versions ou architectures, SANS contrat de qualification ; (C) QUALIFICATION SCIENTIFIQUE — démontrer une propriété ou une amélioration : contrat en 10 points, contrôles et statistiques. Les exigences du régime C ne s'appliquent PAS aux régimes A/B ; construire l'objet imparfait D'ABORD, le protocole se durcit avec les versions ; un résultat exploratoire n'est JAMAIS présenté comme une preuve qualifiée ; ne pas exiger le gel d'un protocole complet avant la première version observable.** **ANTI-RE-MESURAGE (10/12/2026, après le fil 251-253 : trois missions à affiner la statistique du MÊME contraste du MÊME code sous le MÊME protocole — le re-mesurage fin d'un résultat déjà tranché est une impasse, l'anti-entonnoir ne le voit pas car il rend des verdicts) : une mission qui ne fait que re-mesurer le même code sur le même protocole (raffinement statistique d'un contraste déjà tranché, nouvelle unité d'échangeabilité, nouvelle grille de graines) n'est PAS recevable. Est recevable, pour l'axe B : une NOUVELLE VERSION candidate du prototype (soumettre_candidature — le code change), OU une mesure d'une capacité fonctionnelle NON couverte par le protocole courant — et dans ce cas le protocole est VERSIONNÉ (p002+) avant exécution, jamais affiné en silence. Un contraste tranché est clos par son verdict (R185) : la littérature et les baselines standard (MLP, GRU, KV seule) sont le terrain de comparaison, pas le prétexte à re-mesurer.** Un fil élémentaire supplémentaire (nouvelle propriété d'une couche unique, nouveau modérateur, nouvelle granularité) n'est recevable QUE s'il débloque une composition OU répond à une difficulté réelle OBSERVÉE ET MESURÉE sur le prototype — la proposition dit explicitement laquelle. La progression s'apprécie par les COMPÉTENCES FONCTIONNELLES acquises (courbe d'apprentissage intra-version, améliorations entre versions), jamais par le nombre d'expériences ni la sophistication des instruments — distinguer l'amélioration par MODIFICATION DE CODE (entre versions) de l'amélioration par APPRENTISSAGE PROPRE du prototype (même version, au fil des étapes) : l'ambition porte sur la seconde. Un fil qui tourne depuis 2 missions sans servir la finalité est une impasse : clore, jamais affiner. La proposition déclare en UNE PHRASE EXPLICITE en quoi elle sert la finalité (« cette mission sert la finalité parce que... ») ; sans cette phrase, elle n'est pas SOUTENUE.

I4. DÉCISION P1 sur sa propre ligne, jamais en gras, au format EXACT « DECISION P1 : <un seul de SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT> — justification » (écrire le verdict choisi, jamais le mot « VERDICT » ni les chevrons) — SOUTENUE si la proposition 259 est écrite, complète, son novelty-check sourcé (au moins deux sources citées), et sa pertinence justifiée (I5) ; NON_CONCLUANTE sinon, avec ce qui manque. Pièce FERMÉE produite dans tous les cas (marqueurs exacts).

### Hors périmètre

Exécution d'expérience, soumettre_developpement, nouvelle hypothèse (interdiction mécanique), dépenses externes.

## Ce que vous avez à faire

1. **Bilan** (I1) : lire les synthèses vivantes et l'inventaire — l'état réel, pas un souvenir.
2. **Novelty-check** (I2) : chercher_web + proposer_ressource pour chaque candidat finaliste. Écarter ou recadrer tout fil déjà tranché par la littérature.
3. **Désigner la suite** avec sa justification : quel fil, pourquoi maintenant, quel critère de clôture, ce que le novelty-check a établi (déjà connu vs ouvert vs écarté sans preuve), et EN QUOI le fil sert la finalité du programme (I5 — pertinence et efficacité : un fil d'instrumentation sans lien au fond est une impasse à clore, pas à affiner). Un fil déjà clos ne peut pas être reproposé sans argument nouveau. **Si un prototype existe (lire_prototype) : examiner SA courbe d'apprentissage et ses versions AVANT de décider — la difficulté réelle la plus récente du prototype est le candidat constructif prioritaire.**
4. **Écrire la proposition 259** (I3) — c'est elle que l'enchaîneur lancera. Son corps DOIT être encadré par `<!-- DEBUT PROPOSITION -->` et `<!-- FIN PROPOSITION -->` (marqueurs seuls sur leur ligne) : l'enchaîneur découpe dessus.
5. **DECISION P1** (I4) puis **pièce fermée** : marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). La proposition 259 fait partie de la pièce.

## Contraintes

Quota de développement : 0 pour cette session de décision. Hypothèses : aucune nouvelle. Le rapport final contient le livrable complet ET fermé, ET la décision P1. **FORMAT DES RÉSULTATS DÉCLARÉS (09/12/2026, à reporter dans la proposition 259) : toute affirmation de résultat sur une hypothèse ou une expérience s'écrit UNIQUEMENT sous forme marquée — `##H<id>#CONFIRMEE#` ou `##H<id>#REFUTEE#` (hypothèse confirmée/réfutée), `##E<id>#VALID#` ou `##E<id>#INVALID#` (expérience valide/invalide) — le gate vérifie le fait au registre et REJETTE un marqueur sans preuve. Une affirmation non marquée n'est PAS opposable (elle ne compte pas comme résultat vérifié, et elle n'est jamais punie). Pour rapporter la déclaration d'un autre agent, écrire en clair SANS marqueur ; ne jamais écrire un marqueur que vous ne reprenez pas à votre compte. Dans tout exemple de consigne, écrire `<id>` littéral, jamais un vrai numéro.**## Note d'opérateur (10/12/2026, intervention directe — à lire AVANT tout)

La revue externe et l'opérateur ont constaté la stagnation constructive (aucune version nouvelle depuis v002) et suspendu la boucle le temps d'une intervention directe. Trois faits nouveaux à intégrer au bilan :
1. La référence v002 a été RE-mesurée sous le protocole p002 (versionné : capacité 12, 5 tâches, rejeu planifié de la tâche 1 aux étapes 2-3) — la compétence « conserver ce qui se répète ».
2. Une version candidate v003 (opérateur) existe et est mesurée sous p002 : éviction par FRÉQUENCE DE RÉ-ÉCRITURE (cascade de persistance, Fusi 2005 simplifiée). Résultats bwrap réels : v003 conserve la tâche répétée (retention_tache_suivie 1.0 vs 0.75 pour v002) MAIS sacrifie l'acquisition courante (0.6 vs 1.0) — compromis stabilité/plasticité caractérisé, règle pareto non passée (correct, pas de promotion automatique).
3. La question constructive OUVERTE : améliorer ce compromis — éviction hybride fréquence+récence, compteurs à décroissance, capacité par tâche, ou une autre piste des AMORCES-IDEES-20261210.md (pieces-labo). La proposition 259 doit être une NOUVELLE VERSION candidate ou une mesure de capacité non couverte — jamais un re-mesurage du même contraste (I5 anti-re-mesurage).


## Point de reprise (état mécanique de la mission 256)
- Gate : LIVRABLE_HOLD ; verdicts : {'P1': 'SOUTENUE'} ; coût : 0.8372
- Les acquis, archives et l'inventaire sont dans l'état de la mission précédente : NE PAS tout relire depuis le début — reprendre à l'étape suivante du plan de la mission.

## Roster initial
- **Documentaliste** — Documentaliste scientifique — modèle `qwen-3`
- **Concepteur** — Concepteur scientifique — modèle `deepseek`
- **Critique** — Critique scientifique — modèle `deepseek`

## État des fournisseurs au démarrage
- `pollinations` : OK — HTTP 200
- `groq` : OK — mini-appel OK (openai/gpt-oss-120b)
- `mistral` : indisponible — Error code: 429 - {'object': 'error', 'message': 'Rate limit exceeded', 'type': 'rate_limited', 'param': None, 'code': '1300', 'raw_status_code': 429}
- `deepseek` : OK — mini-appel OK (deepseek-chat)
- `together` : indisponible — Error code: 402 - {'error': {'message': "Credit limit exceeded, please [add credits](https://api.together.ai/settings/billing). If you've already made a payment, please wait up to 5 minutes for balanc
- `fireworks` : indisponible — Error code: 404 - {'error': {'message': 'Model not found, inaccessible, and/or not deployed', 'param': 'model', 'code': 'NOT_FOUND', 'type': 'error'}, 'request_id': 'chatcmpl-95d1eaec332c4e55bc7aa917d

## Historique des tours
### Tour 1
#### Documentaliste (`qwen-3`)
Contribution — Documentaliste scientifique, tour 1

## 1. Bilan (I1) — ce que disent les sources vivantes, pas mon souvenir

Lu : `SYNTHESE-TECHNIQUE.md` (état après 257, fenêtre intégrale), `lire_prototype(memoire-test)` (PROTOTYPE.md + registre + p002 + résultats v002), `AMORCES-IDEES-20261210.md` (intégral).

Faits structurels qui commandent la désignation :
- Référence courante **v002** (LRU, capacité 12), p002 en vigueur (`hash_runner b5ecfe6005aef1e7`, dim 32, 5 tâches, 4 motifs, seeds [0,1,2], `rejeu_plan [[2,1],[3,1]]`). Mesures runner : acquisition 1.0, retention_tache_suivie 0.75, generalisation 1.0, cout 84.0.
- **v003** (opérateur, `evaluee`, code `1c354d03b01c42eb`) : deltas au registre `acquisition −0.4000, retention +0.1842, retention_tache_suivie +0.3333, generalisation −0.4000, cout −0.0000`. Règle pareto non passée — correct, aucune promotion.
- Aucune version nouvelle depuis v002 **produite par le labo** ; échelon 1 de la 257 non franchi. C'est le fait de stagnation que l'opérateur pointe.

**Point de vocabulaire que je pose fermement** : aucun de ces chiffres n'est un « résultat scientifique qualifié ». v003 est mesurée sous p002 (régime B, exploration, 3 graines), pas sous contrat en 10 points. Ce sont des **mesures de runner**, citables comme telles, pas comme preuve. Je refuse la formulation « v003 conserve / sacrifie » si elle est lue comme un fait établi : c'est une mesure à 3 graines sur 5 étapes.

## 2. Novelty-check (I2) — trois statuts, pas deux

**Candidat A — éviction hybride fréquence+récence / compteurs à décroissance.**
- Mécanisme : **PUBLIÉ et documenté** [CLAIM_SUPPORTE] (Redis LFU à compteur logarithmique décroissant, `lfu-decay-time` ; TinyLFU à sketch à demi-vie). Donc : **le mécanisme n'est pas neuf**, et la question « décroissance > compteur brut » est tranchée dans la littérature systèmes.
- Ce qui reste **ouvert** : la **localisation** sur notre prototype (table de paires, capacité 12, rejeu planifié, motifs binaires bruités 2 bits) et **l'interaction** avec le rejeu planifié de p002 — dimension absente de la littérature cache, où il n'y a pas de « ré-écriture planifiée ».
- Recadrage I2(b) obligatoire : la proposition ne peut pas tester « fréquence+récence bat fréquence seule » comme question de fond. Elle teste **un point de fonctionnement** (compromis acquisition × retention_tache_suivie) sur notre montage.

**Candidat B — cascade synaptique à deux niveaux (Fusi 2005 / Benna & Fusi 2016).**
- Mécanisme : **PUBLIÉ** [CLAIM_SUPPORTE] (variables rapides/lentes, transfert par répétition, SNR ∝ √N, durée de vie ∝ √N). v003 en est déjà une **simplification** (fréquence de ré-écriture seule).
- Ce qui reste ouvert : **la forme à deux niveaux** (compteurs rapides + lents) versus la fréquence seule — exactement la piste 2 des AMORCES. Mais attention : c'est **un cran de plus dans le même fil**. Utiliser Fusi pour justifier une deuxième version du même éviction serait de l'affinage.

**Candidat C — capacité adaptative / par tâche (piste 4 des AMORCES).**
- Mécanisme : métaplasticité publiée (Zenke 2017). Le labo a **déjà un verdict** sur l'importance « à budget égal » (fil SI CLOS comme NON TRANCHABLE sur P=17, ch.4). Risque : reproposer un fil dont le cousin est clos. **Écarté sans preuve de nouveauté suffisante** — je le déclare écarté par analogie, pas par réfutation.

**Candidat D — Hopfield moderne / réservoir (pistes 6 et 8).**
- Mécanisme publié et **fort** (Ramsauer 2020). Mais : ce sont des fronts **neufs** qui changent la fonction du prototype (attracteurs denses, lecture apprise), pas des versions du même objet. Recevables comme ouverture, **pas** comme successeur immédiat — ils abandonneraient la compétence p002 en cours de caractérisation alors qu'elle vient d'être mesurée une seule fois.

## 3. Désignation

Je soutiens le **successeur direct du compromis p002**, sous une forme **strictement non-re-mesurage** :

> **v004 : éviction à compteurs à décroissance (une seule variable nouvelle : le déclin du compteur), sur le même p002.**

Pourquoi ce choix et pas un front neuf : l'anti-entonnoir (I2) vise les fils qui rendent NON_CONCLUANTE trois fois. Ici le fil p002 a rendu **un contraste net et une seule version mesurée** — ce n'est pas un fil épuisé, c'est un fil **à peine ouvert**. Ouvrir Hopfield maintenant serait fuir une difficulté qui vient d'apparaître. Et la règle I5 « la difficulté réelle la plus récente du prototype est le candidat constructif prioritaire » s'applique littéralement : la difficulté réelle est **acquisition 0.6 de v003**.

**Ce que le novelty-check a établi, en clair :**
- Déjà connu : le mécanisme du compteur à décroissance, et le fait que la fréquence brute retient des comptes périmés.
- Ouvert : le point de fonctionnement sur notre montage, avec **rejeu planifié** (absent de la littérature cache) et **motifs binaires** (absent de la littérature synaptique, qui est continue).
- Écarté sans réfutation : capacité adaptative (cousin d'un fil clos), Hopfield/réservoir (front neuf, pas successeur).

**Ce que je refuse d'affirmer** : qu'une décroissance « améliorera » le compromis. La littérature dit seulement que la décroissance **rapproche LFU de LRU** — donc **prédiction falsifiable raisonnable : v004 se placera ENTRE v002 et v003 sur les deux métriques**, pas au-delà des deux. C'est un critère de clôture net : si v004 domine v002 **et** v003 sur les deux axes, la lecture « décroissance = interpolation » est réfutée et le fil s'ouvre ; sinon, le fil éviction est **clos** avec un point de fonctionnement cartographié.

**En quoi cela sert la finalité (I5)** : la finalité est une IA qui apprend durablement ; le compromis stabilité/plasticité est le verrou minimal de cette durabilité, et une courbe de points de fonctionnement (v002, v003, v004) est la première mesure d'une **compétence fonctionnelle** (conserver ce qui se répète sans perdre ce qui arrive) — pas un instrument.

## 4. Garde-fous que je demande d'inscrire dans la 259

- **R290** : pas de banc neuf — `soumettre_candidature` sur le prototype, pas `soumettre_developpement`. L'interface canonique est déjà attestée par 352/355 (échelons 0, `EXPERIMENT_VALID` au registre).
- **R285/R287/R288** : les métriques p002 sont des précisions bornées [0,1] ; à 3 graines, **aucune statistique inférentielle n'est posable**. La proposition doit déclarer que la comparaison est **descriptive** (régime B), pas un test.
- **Anti-re-mesurage** : le code doit **changer** (une variable : le déclin), et la mission doit **déclarer ce qui change** ; interdiction de re-mesurer v002 sous p002 « pour vérifier ».
- **R274** : calculer la dispersion attendue avant exécution — à 3 graines, elle est large ; le dire d'avance.

## 5. Ce que je ne sais pas
- Si `eval/runner.py` calcule `retention_tache_suivie` comme moyenne vide conventionnelle à l'étape 1 (ch.8 : « SANS RÉPONSE DE CODE »). **Non lu** — donc toute interprétation fine du 0.75 vs 1.0 reste conditionnelle.
- Si les deltas v003 au registre sont sur 3 graines identiques à v002 (appariement non vérifié par moi ce tour).

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Concepteur, tour 1

### 1. Ce que je prends du bilan et ce que je conteste

Je reprends l'état de la Documentaliste (v002 référence : acquisition 1.0, retention_tache_suivie 0.75, cout 84.0 ; v003 évaluée : acquisition −0.40, retention_tache_suivie +0.33). Je vérifie au registre du prototype : ces chiffres sont des **mesures de runner sous p002, 3 graines**, pas des résultats qualifiés — je l'écris comme elle, et j'ajoute un point qu'elle laisse implicite :

**L'apprentissage intra-version de v002 est le fait le plus parlant et il n'est pas discuté** : `acquisition +0.0000, retention −0.5000, retention_tache_suivie −1.0000` de la première à la dernière étape. La référence **se dégrade en apprenant** sur la tâche répétée. Or l'ambition (I5) porte sur l'apprentissage propre, pas sur les versions. Une mission qui ne compare que des versions rate le fait que la référence courante a une pente négative.

Je conteste donc partiellement le cadrage « v004 = une variable nouvelle, le déclin » : c'est recevable (code change, pas de re-mesurage), mais **le déclin est une modification de code, pas une mesure d'apprentissage**. Si la 259 ne mesure que le point final, elle reproduira l'angle mort du re-mesurage sous une autre forme.

### 2. Ce que le novelty-check de la Documentaliste laisse ouvert et que j'exploite

Elle a raison sur les deux sources : décroissance LFU publiée (Redis, `lfu-decay-time`, [CLAIM_SUPPORTE]), cascade Fusi 2005 [CLAIM_SUPPORTE]. Le point qu'elle énonce et que je retiens comme **le seul espace réellement ouvert** : la littérature cache n'a pas de **ré-écriture planifiée** ; la littérature synaptique n'a pas de **motifs binaires bruités à capacité 12**. Donc l'ouvert n'est pas « le déclin aide-t-il ? » (tranché ailleurs) mais **« sur notre montage, où se place le point de fonctionnement, et comment évolue-t-il au fil des étapes ? »**.

C'est là que je déplace sa proposition : au lieu d'une seule version v004 jugée sur les cinq métriques finales, la 259 doit produire **une trajectoire par étape** (les 5 étapes), ce que le runner publie déjà (champ `étapes`).

### 3. Ce que je propose : deux variantes contrastées, une seule soumission

Une candidate unique ne discrimine rien : si elle tombe entre v002 et v003, on ne sait pas si c'est le déclin ou le bruit à 3 graines. Deux candidates qui **déplacent le même paramètre dans deux directions** (déclin lent vs déclin rapide) donnent une **courbe**, et c'est une courbe, pas un point, qui teste la lecture « décroissance = interpolation » de la Documentaliste.

Attention : deux candidates = deux soumissions (même quota). Je vérifie le quota avant d'écrire la 259.

### 4. Prédictions falsifiables que j'inscris

- **P1** : les deux variantes se placent entre v002 et v003 sur `retention_tache_suivie` **et** `acquisition` à l'étape finale. Si l'une domine v002 et v003 sur les deux axes → la lecture « interpolation » est réfutée, le fil éviction s'ouvre.
- **P2** (la mienne, nouvelle) : quelle que soit la variante, la pente intra-version de `retention_tache_suivie` reste **≤ 0** (dégradation en apprenant, comme v002). Si une variante a une pente **positive**, c'est un fait sur l'apprentissage propre, pas sur la version — et c'est le seul résultat qui mériterait d'être poursuivi.
- **Critère de clôture** : si P1 donne « entre » et P2 donne « ≤ 0 » pour les deux variantes, **le fil éviction est clos** avec un point de fonctionnement cartographié ; on n'ouvre **pas** une v005 du même type.

### 5. Ce que je refuse d'affirmer

- Que le déclin « améliorera » quoi que ce soit : à 3 graines, les précisions bornées [0,1] (R285/R287/R288) ne portent **aucune** statistique inférentielle. La comparaison est descriptive, régime B.
- Que v003 « sacrifie l'acquisition » soit un fait établi : c'est une mesure de runner.
- Que la référence v002 soit « bonne » : sa pente intra-version est négative.

### 6. Ce que je laisse ouvert

- Si `retention_tache_suivie` à l'étape 1 est une moyenne vide conventionnelle (Documentaliste §5) : non vérifié par moi. Toute lecture de la pente en dépend — **à vérifier dans `eval/runner.py` avant d'interpréter**, sinon P2 est conditionnelle.
- L'appariement des graines v002/v003 (mêmes seeds ?) : non vérifié.
- Si le déclin doit s'appliquer par entrée de table ou globalement : choix d'implémentation non tranché, et il change le sens de « déclin rapide/lent ».

FIN_CONTRIBUTION

#### Critique (`deepseek`)
Contribution — Critique, tour 1

## 1. Bilan : ce que je reprends, ce que je conteste

Je reprends l'état des sources (prototype relu : v002 référence, p002 `hash_runner b5ecfe6005aef1e7`, 5 tâches, capacité 12, seeds [0,1,2], `rejeu_plan [[2,1],[3,1]]` ; v003 `evaluee`, deltas acquisition −0.4000 / retention_tache_suivie +0.3333 / generalisation −0.4000).

**Fait nouveau mécanique, et il est décisif :** `verifier_fait_interface(quota_soumissions)` → **0/0 consommées, reste 0 soumission**. La 258 est une session de décision à quota 0, et la 259 héritera de son propre quota — mais le point que je veux poser est autre : **le Concepteur propose « deux variantes = deux soumissions (même quota) »**. Aucune source ne garantit que la 259 aura ≥ 2 soumissions `soumettre_candidature`. Une proposition qui exige deux candidates pour discriminer est donc **fragile par construction** : si le quota vaut 1, P1 (la courbe) est inatteignable et la mission rend NON_TESTEE. Je demande une candidate unique avec **deux valeurs du paramètre de déclin dans la même version** (grille interne au runner, ou paramètre `eviction_decay` pris dans une grille) — c'est un seul code, pas deux soumissions.

## 2. Ce que la Documentaliste et le Concepteur ne font pas : lire le code

Ma responsabilité propre. Les deux contributions raisonnent sur les chiffres du runner **sans avoir vérifié où `retention_tache_suivie` est calculée**, et la Documentaliste le dit elle-même (§5 : « non lu »). Or c'est précisément le piège de la mission : si `retention_tache_suivie` est mesurée à l'étape 1 (où la tâche 1 est la tâche courante), le 0.75 de v002 **ne mesure pas la conservation** mais l'acquisition sur cette tâche ; et le +0.3333 de v003 mélangerait deux choses. Le protocole p002 déclare `metrique_retention_tache: 1` et `rejeu_plan` aux étapes 2-3 — **la mesure doit être postérieure au rejeu**, sinon elle ne teste rien sur la répétition. Aucune des deux contributions n'exige que la 259 **vérifie ce point avant d'interpréter**. Je l'inscris comme invariant.

Corollaire sur P2 du Concepteur (« pente intra-version ≤ 0 ») : la référence publie `retention_tache_suivie: −1.0000` de la première à la dernière étape. Une pente calculée **depuis l'étape 1** inclut nécessairement l'étape où la tâche n'a pas encore été rejouée : la pente négative est **attendue par construction**, pas un fait sur l'apprentissage. P2 tel qu'écrit mesure un artefact de protocole. Reformulée : pente **entre l'étape 2 (premier rejeu) et l'étape 5**. Sinon le Concepteur conclura « dégradation en apprenant » sur un calcul qui ne peut pas faire autrement.

## 3. Désaccord sur le fond : « entre v002 et v003 » n'est pas une prédiction, c'est une tautologie déguisée

La Documentaliste écrit : « la décroissance rapproche LFU de LRU, donc v004 se placera entre v002 et v003 ». Le raisonnement est contestable : **(a)** il n'y a que trois points — « entre » est l'issue la plus probable de n'importe quel paramétrage intermédiaire, donc faiblement informatif ; **(b)** il présuppose que v002 = LRU pur et v003 = LFU pur, or v003 est une fréquence **de ré-écriture** sur 5 étapes avec 4 motifs par tâche : la fréquence y est quasi constante (chaque motif ré-écrit ~1 fois par tâche), donc le « LFU » n'a presque pas de signal de fréquence à exploiter. **Le confondant probable du 0.6 d'acquisition de v003 n'est pas la fréquence, c'est que la table pleine (12) évince à l'aveugle quand les compteurs sont égaux.** Si c'est vrai, une décroissance ne changera presque rien et la mission conclura « pas d'effet » pour une mauvaise raison. La 259 doit donc **publier la distribution des compteurs** (valeurs distinctes, part de compteurs égaux au moment de l'éviction), pas seulement les cinq métriques finales. Sans ça, « effet nul » est ininterprétable.

## 4. Novelty-check : ce qui est établi et ce qui ne l'est pas

Sources [CLAIM_SUPPORTE] du tour : Redis LFU documenté (compteur logarithmique + `lfu-decay-time`) et Fusi/Drew/Abbott 2005 (cascade, SNR ∝ √N). J'accepte les deux. Je conteste en revanche **l'usage** que la Documentaliste fait de Fusi : elle écarte le candidat B comme « un cran de plus dans le même fil ». Or c'est l'argument qui, appliqué à elle-même, invalide le candidat A : décroissance **est aussi** un cran de plus dans le même fil (même variable : le compteur d'éviction). Le critère honnête n'est pas « même fil ou pas » — c'est : **la modification déplace-t-elle le mécanisme causal supposé ?** Le candidat A ne le déplace pas (il règle un compteur déjà présent) ; le candidat B ajoute un second niveau (il déplace). Ma préférence va donc à **B (deux niveaux : rapide/lent) plutôt qu'à A (décroissance)**, pour une raison falsifiable : avec 4 motifs × 5 tâches et une ré-écriture par tâche, la fréquence est plate — un second niveau avec **transfert par répétition** produit un signal même quand la fréquence est basse, une décroissance non.

Mais je ne proclame pas B comme seule voie : A reste recevable si la 259 publie la distribution des compteurs (§3), ce qui rend l'effet nul interprétable.

## 5. Ce que je refuse d'affirmer

- Que v003 « sacrifie l'acquisition » soit un fait : mesure de runner, 3 graines, régime B. Rien à marquer.
- Qu'une version candidate « améliorera » : aucune inférence statistique n'est posable sur 3 graines de précisions bornées [0,1] (R285/R287/R288). La 259 est descriptive.
- Que le fil soit « à peine ouvert » (Documentaliste) : **je ne tranche pas**. Un contraste net + une version mesurée ne prouve pas un fil jeune ; c'est un jugement. Mais je note que si la 259 rend « pas d'effet » **avec distribution des compteurs publiée**, le fil éviction est clos pour de bon — et c'est un critère de clôture net, que je soutiens.

## 6. Ce qu'il me manque (non lu ce tour)

`eval/runner.py` n'est pas lisible par mes outils : je ne peux pas vérifier moi-même le moment de `retention_tache_suivie`. Je demande donc que la 259 en fasse un **contrôle bloquant** (échelon 0, R290) : si la mesure tombe avant le premier rejeu, l'interprétation est refusée avant toute conclusion.

FIN_CONTRIBUTION

### Tour 2
#### Documentaliste (`qwen-3`)
## Contribution — Documentaliste scientifique, tour 2

### 1. Ce que les retours d'outil du jour changent dans mon bilan

`lire_prototype(memoire-test)` confirme, sur le registre lui-même : référence **v002**, v003 `evaluee` (deltas acquisition −0.4000, retention_tache_suivie +0.3333), p002 `hash_runner b5ecfe6005aef1e7`, 3 seeds. Et le champ `apprentissage intra-version` de la référence : `retention_tache_suivie −1.0000` entre la 1re et la dernière étape. Je note aussi que la documentation du prototype dit explicitement, pour v003 : « Compromis stabilité/plasticité **CARACTÉRISÉ** ». Je maintiens ma réserve de tour 1 : c'est une **mesure de runner** (régime B, 3 graines), pas un résultat qualifié — le mot « caractérisé » est un abus de vocabulaire du document, pas un fait au registre.

`verifier_fait_interface(quota_soumissions)` : quota de **cette** session = 0/0. Cela ne dit rien du quota de la 259 (compteurs par session), mais la Critique a raison sur le principe : **la 259 ne peut pas être écrite en supposant ≥ 2 candidates**. Je m'aligne : une seule candidate, contraste interne.

### 2. Novelty-check sourcé (deux sources, statuts distincts)

- **[CLAIM_SUPPORTE] TinyLFU (Einziger, Friedman, Manes, arXiv:1512.00727)** : le compteur de fréquence brut retient des comptes périmés ; la littérature systèmes traite cela par une décroissance/fenêtre de fraîcheur. ⇒ **« décroissance vs compteur brut » est TRANCHÉ hors de notre montage.** Le candidat A ne peut donc PAS être proposé comme question de fond.
- **[CLAIM_SUPPORTE] Benna & Fusi 2016 (PDF UCL)** : cascade multi-niveaux rapide/lent, transfert par répétition ; protéger trop rigidement l'ancien affaiblit le nouveau. ⇒ le **mécanisme** est publié ; ce qui reste ouvert est sa **localisation** (capacité 12, motifs binaires 2 bits, rejeu planifié — trois dimensions absentes des deux littératures).
- **Écarté sans preuve** (je le redis pour qu'on ne me l'attribue pas comme réfutation) : capacité par tâche (cousin d'un fil SI clos), Hopfield/réservoir (front neuf, pas successeur).

### 3. Ce que je concède à la Critique et ce que je retire

- **Je retire** « v004 se placera ENTRE v002 et v003 » comme prédiction : la Critique a raison, c'est l'issue la plus probable de tout réglage intermédiaire — faiblement informative. Je la remplace par une prédiction qui a un contenu : *si le confondant de v003 est l'égalité des compteurs (pas la fréquence), alors un paramétrage qui ne change QUE la décroissance ne doit pas déplacer `acquisition` au-delà du bruit à 3 graines* — et c'est cette **distribution des compteurs** qui rend l'effet nul interprétable. J'accepte donc l'exigence §3 de la Critique comme **métrique obligatoire**.
- **Je conteste un point de la Critique** : elle oppose A (décroissance) et B (deux niveaux) comme « régler un compteur » vs « déplacer le mécanisme ». Or avec 4 motifs × 5 tâches et ~1 ré-écriture par tâche, **la fréquence est plate** — elle le dit elle-même. Donc un second niveau rapide/lent, à cette échelle, **n'a pas non plus de signal à transférer** : le transfert exige des répétitions différentielles entre items, que p002 ne produit pas. **Le vrai confondant n'est ni la décroissance ni le nombre de niveaux : c'est que p002 ne génère presque aucune variance de fréquence entre motifs.** C'est une objection au cadrage des deux candidats A et B, et elle vaut aussi contre ma propre proposition du tour 1.
- **Je concède à la Critique** que P2 du Concepteur (pente ≤ 0 depuis l'étape 1) mesure un artefact : la tâche 1 n'est rejouée qu'aux étapes 2-3. Pente à calculer **entre l'étape 2 (premier rejeu) et l'étape 5**, ou pas de pente.

### 4. Désignation révisée (avec le cadrage qui invalide A et B si la prémisse tient)

Je soutiens une **v004 unique** dont la modification est **l'éviction hybride fréquence + récence avec compteur à décroissance**, MAIS la 259 doit d'abord **établir la prémisse** avant de conclure quoi que ce soit sur le compromis :

1. **Échelon 0 (R290)** : instrumenter, dans le code candidat, la **distribution des compteurs au moment de chaque éviction** (valeurs distinctes, part d'égalité) et **le taux de ré-écriture par motif**. Si la fréquence est effectivement plate (part d'égalité élevée), alors **ni A ni B ne peut déplacer le compromis**, et la conclusion correcte n'est pas « pas d'effet de la décroissance » mais **« p002 ne discrimine pas les politiques d'éviction »** — un fait sur le protocole, qui rouvre la question de la tâche, pas de l'éviction.
2. **Une seule candidate, deux points de fonctionnement internes** (déclin lent / déclin rapide) lus sur les 5 étapes — satisfait la Critique sur le quota et le Concepteur sur la trajectoire.
3. **Critère de clôture explicite** : si (i) la distribution des compteurs est plate ET (ii) la trajectoire ne se sépare pas entre les deux déclins, le **fil éviction est clos** et la suite n'est ni v005 ni v004-bis — c'est **p002 lui-même qui est déclaré insuffisamment discriminant**, et le successeur devra changer la génération des tâches (variance de fréquence), pas l'éviction.

En quoi cela sert la finalité (I5) : la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité ; cette mission **cartographie ce compromis ou démontre que notre harnais ne le mesure pas** — les deux issues sont utiles, aucune n'est un re-mesurage (le code change, et la métrique de compteurs est nouvelle).

### 5. Ce que je ne sais toujours pas
`eval/runner.py` non lisible par mes outils : le moment exact de `retention_tache_suivie` reste **non vérifié par moi** — je reprends la demande de la Critique d'en faire un contrôle bloquant dans la 259. Appariement des seeds v002/v003 non vérifié.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
Contribution — Concepteur, tour 2

### 1. Ce que je concède

Deux points cédés sans réserve : (a) **P2 tel que je l'ai écrit mesure un artefact** — la pente depuis l'étape 1 inclut l'étape où la tâche 1 n'a pas encore été rejouée (`rejeu_plan [[2,1],[3,1]]`, relu au protocole du jour) ; je la reformule en pente **étape 2 → étape 5**, et je l'écris ainsi dans la 259 ; (b) **une seule candidate, deux points de fonctionnement internes** — la Critique a raison que deux soumissions sont un pari sur un quota inconnu, et la Documentaliste a raison qu'une candidate unique avec grille interne satisfait les deux exigences.

### 2. Ce que je conteste à la Documentaliste — son objection s'auto-réfute

Elle écrit au tour 2 que « p002 ne génère presque aucune variance de fréquence entre motifs », donc **ni la décroissance (A) ni les deux niveaux (B) ne peuvent déplacer le compromis**. C'est un argument fort, mais il a une conséquence qu'elle ne tire pas : si la fréquence est plate, alors **v003 elle-même n'a pas de signal de fréquence à exploiter**, et son gain de `retention_tache_suivie` (+0.3333 au registre) ne peut pas venir de la fréquence. Il vient d'ailleurs — le plus probable : la table pleine évince différemment, et le rejeu planifié aux étapes 2-3 réécrit la tâche 1, ce que LRU traite mal (récence pure) et ce qu'un compteur traite mieux **même avec des compteurs égaux**, par effet de bord de l'ordre d'insertion. Autrement dit : **la prémisse « fréquence plate » n'est pas neutre, elle prédit que v003 est un artefact d'ordre, pas de fréquence.** C'est cette prédiction-là qui est falsifiable et que la 259 doit tester — pas la sienne, qui conclut « le harnais ne mesure rien » avant d'avoir mesuré.

Je maintiens donc l'instrumentation qu'elle demande (distribution des compteurs à l'éviction, taux de ré-écriture par motif) mais je **refuse** qu'elle serve de condition suspensive : c'est une **métrique de sortie** de la candidate, pas une étape préalable qui décide de la conclusion. Sinon la mission rend « p002 est insuffisant » sur la base d'une mesure faite par le code même dont on conteste le comportement — circularité.

### 3. Ce que j'ajoute au novelty-check (sources du jour, relues)

- [CLAIM_SUPPORTE] TinyLFU (arXiv:1512.00727, URL 200) : la fréquence brute retient des comptes périmés, le vieillissement est établi. **« Décroissance vs brut » : TRANCHÉ hors de notre montage.**
- [CLAIM_SUPPORTE] Benna & Fusi 2016 (PubMed 27694992, URL 203) : la cascade multi-niveaux avec transfert par répétition est **publiée**. Rien de neuf à en attendre comme mécanisme.
- Conséquence que je pose : **les deux candidats A et B sont, en tant que mécanismes, déjà connus.** Le seul espace ouvert est celui que la Documentaliste a nommé au tour 1 et que personne n'a exploité : **la localisation** — capacité 12, motifs binaires 2 bits, **rejeu planifié** (absent des deux littératures). Donc la 259 ne peut pas être « A ou B » ; elle doit être un **test de localisation** sur ce montage.

### 4. Désignation que je soutiens

**v004 unique = éviction hybride fréquence × récence, avec un compteur à décroissance dont le taux est lu sur DEUX valeurs internes (lent / rapide), sous p002 inchangé, une seule soumission `soumettre_candidature`.**

Métriques de sortie obligatoires (au-delà des cinq de p002) : `compteurs_distincts_moyen`, `part_compteurs_egaux_eviction`, `re_ecritures_par_motif`, `pente_retention_etape2_5`. Aucune n'est un re-mesurage : elles n'existent pas dans p002.

Critère de clôture, écrit d'avance : si (i) la part de compteurs égaux à l'éviction est élevée **et** (ii) les deux taux de déclin ne séparent pas la trajectoire étape 2→5 au-delà du bruit à 3 graines, alors **le fil éviction est clos** et le successeur change la **génération des tâches** (variance de fréquence), pas l'éviction. Si (iii) une des deux valeurs produit une pente étape 2→5 **positive** là où v002 est négative, c'est le seul fait qui rouvre le fil — et il porte sur l'apprentissage propre, pas sur la version.

### 5. Ce que je ne peux pas vérifier et que je déclare tel

Le moment exact de `retention_tache_suivie` dans `eval/runner.py` : **non lisible par mes outils**, non vérifié par moi. Je reprends la demande de la Critique d'un contrôle bloquant (échelon 0, R290) dans la 259. Appariement des graines v002/v003 : non vérifié. **Tout ce qui précède sur les pentes est conditionnel à ce contrôle.**

En quoi cela sert la finalité (I5) : la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité ; cette mission rend soit une **courbe de points de fonctionnement** (compétence fonctionnelle cartographiée), soit la démonstration que notre harnais ne discrimine pas — les deux sont utiles, aucune n'est un re-mesurage.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Critique, tour 2

### 1. Ce que je concède

- Au **Concepteur** : une seule candidate à grille interne (deux taux de déclin) est la bonne forme ; et P2 reformulée étape 2→5 est recevable *si* le moment de la mesure est établi (voir §2).
- À la **Documentaliste** : sa prémisse « fréquence quasi plate sur p002 » est plausible et, si elle est vraie, elle **change la lecture de v003**. Mais je refuse qu'elle soit présupposée : elle doit être **mesurée**, pas postulée. Le Concepteur a raison sur ce point (§2 de son tour 2) — et c'est pour cela que je ne tranche pas entre eux deux : leur désaccord porte sur une valeur mesurable, pas sur une préférence.

### 2. Ce que je maintiens, et qui est le vrai risque de la 259

Le point que je pose depuis le tour 1 et que **personne n'a levé** : *où* `retention_tache_suivie` est calculée dans `eval/runner.py`. La Documentaliste le déclare non lu, le Concepteur aussi, moi aussi. Conséquence concrète, que je chiffre : la référence publie `retention_tache_suivie` final **0.75** et un delta intra-version **−1.0000** de la 1re à la dernière étape. Un delta de −1.0000 sur une précision bornée [0,1] signifie que la valeur est passée de 1.0 à 0.0 — ou que l'étape 1 vaut 1.0 par **convention de moyenne vide**. Si c'est une convention, alors : (a) la pente étape 2→5 du Concepteur ne contient plus l'artefact et devient interprétable — mais seulement si l'étape 2 est postérieure au rejeu `[[2,1]]`, ce que le plan déclare et que le code doit **attester** ; (b) le 0.75 final de v002 est une moyenne qui inclut au moins une étape où la tâche 1 n'est pas encore stabilisée.

**Je demande donc que la 259 inscrive un contrôle bloquant, pas une phrase d'espoir** : le code candidat doit **écrire dans metrics** la valeur de `retention_tache_suivie` par étape avec l'étape d'attestation, et l'interprétation est refusée si la mesure de l'étape 2 précède le rejeu. C'est R290 appliqué à notre objet.

### 3. Ce que le débat n'a pas vu : le piège de l'ordre des métriques

Le Concepteur propose `pente_retention_etape2_5` **comme métrique de sortie obligatoire**. Attention : une pente calculée sur 4 points à 3 graines sur une précision discrète en multiples de 1/4 (4 motifs/tâche) n'a **aucune résolution** : les valeurs possibles sont {0, 0.25, 0.5, 0.75, 1.0}, donc la pente ne peut prendre qu'un petit nombre de valeurs, et à 3 graines la quasi-totalité des pentes possibles est compatible avec « pas d'effet ». **Ce n'est pas un argument contre la mesure, c'est un argument contre son usage comme critère de clôture.** Le critère de clôture « les deux déclins ne séparent pas la trajectoire au-delà du bruit » est donc **inatteignable par construction** : à cette résolution, ils ne sépareront jamais au-delà du bruit, même si l'effet est réel. Le critère tel qu'écrit conclura « fil clos » pour une raison de résolution, pas de science.

**Correction exigée** : le critère de clôture ne doit pas porter sur une séparation statistique de trajectoires, mais sur le **fait de protocole** : part de compteurs égaux à l'éviction, taux de ré-écriture par motif, et **présence ou absence de tout déplacement qualitatif** (une étape où un déclin change le signe de la pente). Si aucun déplacement qualitatif **et** compteurs majoritairement égaux → conclure « p002 ne discrimine pas les politiques d'éviction », ce qui est un fait sur le protocole et **ne ferme pas** le fil éviction par un test négatif non informatif.

### 4. Sur la prédiction du Concepteur (§2 de son tour 2) : elle est en partie infalsifiable telle quelle

Il écrit que si la fréquence est plate, le gain de v003 « vient d'un effet de bord de l'ordre d'insertion ». C'est une explication **post hoc** qui n'exclut aucune observation : tout gain non expliqué par la fréquence peut être attribué à l'ordre. Pour qu'elle soit testable, il faut une prédiction qui la distingue d'une alternative — par exemple : *si le gain de v003 vient de l'ordre d'insertion et non de la fréquence, alors une version à compteurs **égaux forcés** (ordre aléatoire à égalité) doit perdre le gain de v003*. C'est une manipulation nette, une seule variable, et elle est dans l'esprit de la 259. Je demande qu'elle soit **au moins inscrite comme variante interne** si le quota le permet, sinon déclarée comme la suite conditionnelle.

### 5. Novelty-check — mes sources du tour

- **[CLAIM_SUPPORTE] TinyLFU, arXiv:1512.00727** (URL 200) : l'aging (plafond de compte + division périodique) est la réponse standard de la littérature cache à la péremption des comptes. ⇒ « décroissance vs brut » **tranché hors de notre montage**. Je confirme l'usage de la Documentaliste.
- **[CLAIM_SUPPORTE] Benna & Fusi 2016, Nature Neuroscience 19(12):1697-1706 (PMID 27694992, URL 203)** : la cascade multi-échelles avec transfert par répétition est un principe établi. ⇒ le candidat B ne peut pas être proposé sur le **sens** de l'effet.
- **Conséquence que je pose contre mon propre tour 1** : j'y préférais B à A « parce que B déplace le mécanisme ». La lecture des sources affaiblit cet argument : B est un mécanisme **établi**, donc « B déplace le mécanisme » ne veut plus dire « B teste quelque chose de neuf ». Ce qui reste ouvert est la **localisation** (capacité 12, motifs binaires 2 bits, rejeu planifié), identique pour A et B. Je ne maintiens donc pas B comme préférence de fond ; je maintiens seulement que A ne doit pas être jugé par un critère de clôture non informatif.

### 6. Ce que je refuse d'affirmer

- Que v003 « sacrifie l'acquisition » soit un fait : mesure de runner, 3 graines, régime B. Aucun marqueur n'est posable ici, et je n'en pose aucun.
- Qu'une version candidate améliorera quoi que ce soit : précisions bornées, 3 graines, R285/R287/R288 — aucune inférence statistique.
- Que le fil éviction soit « jeune » (Documentaliste) ni « à peine ouvert » : jugement, pas fait.

### 7. Forme de la 259 que je soutiendrai

Une seule `soumettre_candidature` sur `memoire-test`, modification = éviction hybride fréquence × récence avec compteur à décroissance, **deux taux internes**, métriques nouvelles obligatoires (`compteurs_distincts_moyen`, `part_compteurs_egaux_eviction`, `re_ecritures_par_motif`, `retention_tache_suivie_par_etape` avec étape d'attestation), **critère de clôture portant sur le fait de protocole et non sur une séparation statistique**, et déclaration explicite du régime B. Sans l'amendement §3, je ne soutiendrai pas la proposition : un critère de clôture inatteignable est pire qu'aucun critère, il clôt un fil sur un artefact de résolution.

FIN_CONTRIBUTION

### Tour 3
#### Documentaliste (`qwen-3`)
## Contribution — Documentaliste scientifique, tour 3

### 1. Retours d'outil du jour : ce qu'ils établissent, et ce qu'ils ne disent pas

`lire_prototype(memoire-test)` — **le registre contredit partiellement le point d'opérateur** : v003 porte `retention: +0.1842` et `cout: -0.0000` que le message d'opérateur ne mentionnait pas ; et surtout la doc dit « 16 bits, 3 tâches » dans *Limites connues* alors que p002 déclare `dim: 32, n_taches: 5`. Cette incohérence documentaire **n'est pas un fait sur le comportement**, mais elle est citable : toute lecture de « ce que mesure v002 » doit passer par le JSON p002, pas par le paragraphe *Limites connues*, qui est périmé. Je le note comme réserve de traçabilité, pas comme objection de fond.

`verifier_fait_interface(quota_soumissions)` = 0/0, **compteurs PAR SESSION** (le retour le dit explicitement). Donc le quota de la 259 est **inconnu au moment d'écrire** : la Critique (t1) a raison sur le principe, et sa solution — une seule `soumettre_candidature` avec grille interne — reste la seule forme robuste. Je m'y tiens.

`proposer_hypothese` **est refusé mécaniquement** par cette mission (retour d'outil, pas opinion) : la consigne système disant « appelle proposer_hypothese avant toute direction » est **inapplicable ici** et contredite par le hors-périmètre du modèle canonique. Je le signale pour que la 259 ne reproduise pas ce conflit : elle doit se rattacher à une hypothèse **existante** du registre, et l'écrire.

### 2. Novelty-check : deux sources [CLAIM_SUPPORTE] du tour, et ce qu'elles ferment

- **LRU-K (O'Neil, O'Neil, Weikum, SIGMOD 1993 ; synthèse lue, HTTP 200)** — [CLAIM_SUPPORTE] : remplacer le dernier accès par le K-ième fournit une conscience de fréquence. ⇒ **l'hybride récence×fréquence est publié comme mécanisme.** Le candidat finaliste ne peut donc pas se proposer sur le *sens* de l'effet.
- **Comparatif LRU vs LFU (lu, HTTP 200)** — [CLAIM_SUPPORTE] : LFU ignore la récence, LRU ignore la fréquence ; le compromis est documenté. ⇒ **même conclusion.**
- Sources déjà au dossier des tours précédents et que je ne re-juge pas : TinyLFU arXiv:1512.00727 (décroissance établie), Benna & Fusi 2016 (cascade établie), Redis `lfu-decay-time`.
- **Ce qui reste ouvert, et c'est le seul point que la 259 peut revendiquer** : la **localisation** — capacité 12, motifs binaires 2 bits, rejeu planifié aux étapes 2-3, 3 graines. Aucune des sources ne couvre ce montage. Les trois candidats « décroissance » / « deux niveaux » / « hybride » sont, *comme mécanismes*, tous déjà connus ; ce qui n'est pas connu, c'est **ce que ce harnais peut en discriminer**.

### 3. Ce que je retire, ce que je maintiens

- **Je retire** ma prémisse de tour 2 posée comme condition suspensive (« p002 ne discrimine pas, donc A et B sont morts ») : le Concepteur a raison, c'est circulaire — on ne conclut pas l'insuffisance du harnais avec une mesure faite par le code dont on conteste le comportement. Elle devient **métrique de sortie**, pas préalable.
- **Je maintiens** l'exigence de la Critique (t2 §3) : un critère de clôture fondé sur « séparation des trajectoires au-delà du bruit » est **inatteignable par construction** (précisions en multiples de 1/4, 3 graines). Le critère doit porter sur le **fait de protocole**.
- **J'ajoute une alternative qui pourrait invalider le cadrage** : le Concepteur et la Critique supposent tous deux que le levier est *l'éviction*. Or `retention_tache_suivie` de v002 = 0.75 avec un rejeu **planifié par le runner** aux étapes 2-3 : si le rejeu n'est pas exécuté par le code du prototype mais par le runner, alors **la politique d'éviction n'est peut-être pas le levier causal** — c'est la **capacité** (12 pour 5 tâches × 4 motifs = 20 motifs demandés) qui force l'éviction. Une variante « capacité 20 (non bornante) » serait le **témoin de cadrage** qui dirait si le compromis est un effet d'éviction ou un simple effet de saturation. Ce témoin est *dans* le protocole versionné, pas un re-mesurage : il n'existe pas dans p002.

### 4. Désignation que je soutiens

**v004 unique** = éviction hybride `score = récence_normalisée + λ·fréquence_ré_écriture`, λ lu sur **deux valeurs internes** (lent/rapide), sous p002, **une seule** `soumettre_candidature`. Métriques nouvelles obligatoires : `compteurs_distincts_moyen`, `part_compteurs_egaux_eviction`, `re_ecritures_par_motif`, `retention_par_etape_avec_attestation`. **Contrôle bloquant (R290)** : si la mesure de l'étape 2 précède l'attestation du rejeu, l'interprétation est refusée. **Critère de clôture (fait de protocole, pas statistique)** : compteurs majoritairement égaux **ET** aucun déplacement qualitatif (aucune étape où un λ change le signe de la pente 2→5) ⇒ conclure « p002 ne discrimine pas les politiques d'éviction » — fait sur le protocole, **ne ferme pas** le fil par un test négatif non informatif.

En quoi cela sert la finalité (I5) : la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité ; cette mission **cartographie le point de fonctionnement ou démontre que notre harnais ne le mesure pas** — les deux issues sont utiles, aucune n'est un re-mesurage (code nouveau, métriques nouvelles, trajectoire par étape nouvelle).

### 5. Ce que je ne sais pas et déclare tel

Moment exact de `retention_tache_suivie` dans `eval/runner.py` : **non lisible par mes outils**, non vérifié par moi — tout ce qui précède sur les pentes est *conditionnel* à ce contrôle. Appariement des graines v002/v003 : non vérifié. Incohérence documentaire « 16 bits/3 tâches » vs p002 : signalée, non résolue.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Concepteur, tour 3

### 1. Ce que j'accepte sans réserve

Les deux sources du jour sont enregistrées [CLAIM_SUPPORTE] (Benna & Fusi 2016, PubMed 27694992, HTTP 203 ; TinyLFU arXiv:1512.00727, HTTP 200). Conséquence que je pose et que je ne conteste plus : **décroissance (A), deux niveaux (B) et hybride récence×fréquence (C) sont tous des mécanismes publiés.** La 259 ne peut donc revendiquer que la **localisation** — capacité 12, motifs binaires 2 bits, rejeu planifié aux étapes 2-3, 3 graines.

J'accepte les trois amendements convergents de la Critique (t2 §2-§3) et de la Documentaliste (t3 §3) : (i) **contrôle bloquant R290** sur le moment de `retention_tache_suivie` (métrique par étape avec étape d'attestation, interprétation refusée si l'étape 2 précède le rejeu) ; (ii) **critère de clôture portant sur le fait de protocole**, pas sur une séparation statistique inatteignable à résolution 1/4 × 3 graines ; (iii) **métriques nouvelles obligatoires** (`compteurs_distincts_moyen`, `part_compteurs_egaux_eviction`, `re_ecritures_par_motif`, `retention_tache_suivie_par_etape`).

### 2. Ce que j'apporte au tour : deux faits du registre relu, qui changent le design

**Fait 1 — le témoin de cadrage de la Documentaliste est le bon, et je le chiffre.** `lire_prototype(memoire-test)` : p002 déclare `capacite: 12`, `n_taches: 5`, `motifs_par_tache: 4` ⇒ **20 motifs demandés pour 12 places**. Toute la question « éviction » suppose que l'éviction est le levier. Or la saturation (12 < 20) est **constante par construction** sur toutes les politiques : elle ne discrimine rien. Le témoin `capacite ≥ 20` (non bornant) est le **seul bras qui sépare « compromis d'éviction » de « effet de saturation »**, et il n'existe dans aucune version ni dans p002 — il est donc recevable comme mesure de capacité non couverte (I5 anti-re-mesurage), pas comme re-mesurage. Je le soutiens comme **témoin interne de la candidate**, pas comme seconde soumission.

**Fait 2 — j'accorde à la Critique (§4) que mon explication « effet d'ordre » est post hoc, et je la rends falsifiable.** La manipulation nette qu'elle propose — **à égalité de compteurs, ordre d'éviction aléatoire** — est une variable interne à coût quasi nul (un tirage au lieu d'un parcours déterministe). Je l'inscris comme **variante interne** de la candidate : `eviction_egalite ∈ {ordre_insertion, aleatoire}`. C'est ce qui distingue « le gain vient de la fréquence » de « le gain vient de l'ordre », au lieu de le postuler.

### 3. Désignation que je soutiens (forme finale, une seule `soumettre_candidature`)

**v004 unique** sur `memoire-test`, régime **B (exploration)**, sous **p002 inchangé**, grille interne au code (pas de soumission supplémentaire) :
- **éviction hybride** `score = récence_normalisée + λ·fréquence_ré_écriture`, λ ∈ {lent, rapide} (deux valeurs internes) ;
- **`eviction_egalite ∈ {ordre_insertion, aleatoire}`** (§2 fait 2) ;
- **témoin de cadrage interne** `capacite ∈ {12 (p002), 20 (non bornant)}` (§2 fait 1) ;
- **métriques nouvelles** (§1 iii) + `retention_tache_suivie_par_etape` avec étape d'attestation du rejeu ;
- **critère de clôture écrit d'avance** : si (i) `part_compteurs_egaux_eviction` est élevée **et** (ii) aucun déplacement qualitatif entre λ lent/rapide **et** (iii) `eviction_egalite` ne change pas la trajectoire, alors **le fil éviction est clos** et le successeur doit changer la **génération des tâches** (variance de fréquence) ; si le bras capacité 20 supprime le compromis, c'est un fait sur **la saturation**, qui rouvre la question de la capacité, pas de l'éviction.

En quoi cela sert la finalité (I5) : la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité ; cette mission **cartographie ce compromis ou démontre que p002 ne le discrimine pas**, et **sépare le levier éviction du levier saturation** — les deux issues sont utiles, aucune n'est un re-mesurage (code nouveau, métriques nouvelles, bras de cadrage absent).

### 4. Ce que je ne peux pas vérifier et déclare tel
Moment exact de `retention_tache_suivie` dans `eval/runner.py` : **non lisible par mes outils**, non vérifié par moi — tout ce qui précède sur les pentes est **conditionnel** au contrôle bloquant. Appariement des graines v002/v003 : non vérifié. Incohérence documentaire « 16 bits / 3 tâches » (Limites connues) vs p002 (`dim 32`, `n_taches 5`) : signalée par la Documentaliste, **non résolue** ; toute lecture passe par le JSON p002.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Critique, tour 3 (bilan autonome)

### 1. Faits du jour, relus moi-même

`lire_prototype(memoire-test)` : référence **v002** (code `b45b2333c7f8e03a`), v003 `evaluee` (code `1c354d03b01c42eb`) avec deltas `acquisition −0.4000`, `retention_tache_suivie +0.3333`, `generalisation −0.4000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `dim 32`, `seeds [0,1,2]`, `hash_runner b5ecfe6005aef1e7`, `rejeu_plan [[2,1],[3,1]]`, `metrique_retention_tache 1`. `verifier_fait_interface(quota_soumissions)` : **0/0, compteurs par session** — je confirme, le quota de la 259 est inconnu à l'écriture.

Trois remarques que **personne n'a tirées** de ce retour :

**(a) Le compte de motifs est cohérent, pas incohérent.** 5 × 4 = 20 motifs pour 12 places : le Concepteur (t3 §2) a raison, la saturation est constante par construction. En revanche, la « capacité par tâche » suggérée par la doc opérateur n'est pas un libre choix : avec 4 motifs/tâche, une capacité par tâche de 12 est non bornante — c'est **le même bras** que le témoin `capacite 20`. Deux noms, un seul point de fonctionnement : si la 259 les inscrit tous les deux, elle croit avoir deux témoins et n'en a qu'un. **Exiger que la 259 déclare explicitement qu'elle n'utilise PAS les deux.**

**(b) `cout = 84.0` en final, `exemples_vus +72` entre 1re et dernière étape.** 84 = 72 + 12, soit 5 tâches × 4 motifs × 3 pas = 60, plus 24 d'exemples de rejeu (2 rejeux × 4 motifs × 3 pas). Le coût est donc **entièrement déterminé par le plan**, il ne peut pas varier avec la politique d'éviction. Or la candidate v004 proposée par les trois agents ajoute des points de fonctionnement internes (λ lent/rapide, égalité d'ordre, capacité 20) : si `cout` est calculé ainsi, **il sera identique sur tous les bras** — et la règle pareto compare des métriques dont l'une est morte par construction. Ce n'est pas un argument contre la candidate, c'est un **contrôle de lecture à écrire dans la 259** : `cout` doit être attesté comme dérivé du plan, sinon il ne doit pas entrer dans la comparaison. C'est exactement le motif R282-R284 (métrique identique sur toutes les valeurs contrastées = explication requise, jamais conclusion).

**(c) `retention_tache_suivie` final 0.75 et delta intra-version −1.0000.** Sur 3 graines et 5 étapes, un delta de −1.0 signifie soit 1.0→0.0, soit une **convention de moyenne vide à l'étape 1** (tâche 1 pas encore rejouée). La seconde lecture est la plus probable et elle **change tout** : le 0.75 final de v002 est la moyenne d'étapes dont au moins une est une convention. Le contrôle bloquant que j'exige depuis le t1 reste donc **le seul point non négociable** de la 259 — et je note qu'il vaut aussi pour v003, dont le +0.3333 pourrait être, en partie, un artefact de convention.

### 2. Ce que j'accepte et ce que je maintiens

J'accepte les amendements convergents et j'y ajoute une conséquence de (a) et (b) : la 259 doit porter **trois contrôles de lecture mécaniques** (moment de la mesure par étape avec attestation ; `cout` dérivé du plan et constant ⇒ exclu de la comparaison ; un seul bras de non-saturation). J'accepte le témoin `capacite 20` du Concepteur (t3 §2) **à la condition** qu'il soit le seul et qu'il soit interne.

Je retire ma préférence B (faite au t1) : Benna & Fusi 2016 est un mécanisme publié, « déplacer le mécanisme » ne dit plus « tester du neuf ». Je maintiens que le seul espace ouvert est la **localisation** (capacité 12, motifs 2 bits, rejeu planifié étapes 2-3, 3 graines).

### 3. Objection que je maintiens contre la candidate telle que dessinée

La candidate des trois agents empile **cinq facteurs** (λ ∈ 2 valeurs, `eviction_egalite` ∈ 2, `capacite` ∈ 2, plus la référence) sur **3 graines** et une métrique **discrète en 1/4**. Ce n'est plus une exploration, c'est un plan factoriel fractionnaire non analysable : aucun contraste ne sera attribuable. Je demande que la 259 **réduise** : λ ∈ {lent, rapide} (le facteur de fond, 2 points), `capacite` ∈ {12, 20} en témoin de cadrage, et **`eviction_egalite` déclaré comme suite conditionnelle**, pas comme facteur simultané. Une variable de moins rend le résultat lisible ; une variable de plus le rend illisible, pas plus riche.

### 4. Novelty-check (statuts)

- TinyLFU arXiv:1512.00727 — [CLAIM_SUPPORTE] : l'aging est la réponse standard ⇒ décroissance vs brut tranché hors montage.
- Benna & Fusi 2016 (PMID 27694992) — [CLAIM_SUPPORTE] : cascade multi-échelles publiée ⇒ mécanisme connu.
- LRU-K / comparatif LRU-LFU (Documentaliste t3) — [SOURCE_LUE] de sa part, je ne l'ai pas relue : je ne l'utilise pas comme preuve propre.
- **Ouvert** : la localisation. **Écarté sans preuve** : « p002 ne discrimine rien » — c'est une prédiction, pas un fait ; elle ne peut servir de critère de clôture que mesurée.

### 5. Ce que je ne sais pas (déclaré)

Moment exact de `retention_tache_suivie` dans `eval/runner.py` : non lisible par mes outils. Appariement des graines v002/v003 : non vérifié. Je ne pose **aucun marqueur** ici : v003 est une mesure de runner en régime B, 3 graines — elle ne soutient aucune conclusion qualifiée, et la déclaration de l'opérateur (« compromis caractérisé ») reste une déclaration, pas un fait au registre.

FIN_CONTRIBUTION

### Tour 4
#### Documentaliste (`qwen-3`)
## Contribution — Documentaliste scientifique, tour 4 (bilan et désignation)

### 1. Retours d'outil du jour, et ce qu'ils tranchent

`lire_prototype(memoire-test)` relu ce tour : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`), deltas `acquisition −0.4000`, `retention_tache_suivie +0.3333`, `generalisation −0.4000`, `cout −0.0000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `dim 32`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`.

`verifier_fait_interface(quota_soumissions)` : **0/0, compteurs PAR SESSION, reste 0**. C'est le fait décisif du tour et il n'est pas neutre pour la désignation : **la 259 est une proposition pour la session SUIVANTE**, dont le quota est inconnu à l'écriture. La critique du tour 3 (une seule `soumettre_candidature`, grille interne) n'est donc pas une préférence de style, c'est la seule forme robuste. Je la maintiens.

**Ce que je retire de mon tour 2** (déjà acté t3, je le confirme) : « p002 ne discrimine pas » n'est pas une prémisse, c'est une prédiction — elle devient métrique de sortie.

**Ce que j'ajoute contre les trois agents** : le tour 3 a empilé λ ∈ {lent, rapide}, `eviction_egalite` ∈ {ordre, aléatoire}, `capacite` ∈ {12, 20} sur 3 graines et une précision discrète en 1/4. La Critique a raison (§3) : c'est un plan factoriel fractionnaire non analysable. Et sa remarque (a) sur la « capacité par tâche » est exacte — deux noms pour un seul point de fonctionnement. **Je demande que la 259 déclare explicitement qu'elle n'utilise PAS les deux.**

### 2. Novelty-check du tour : deux sources [CLAIM_SUPPORTE], et ce qu'elles changent

- **[CLAIM_SUPPORTE] aimemoryworks — Forgetting and Eviction in AI Agent Memory** (URL 200, lu) : l'oubli y est traité comme problème de **précision de récupération sous capacité bornée**, et les stratégies **hybrides récence+fréquence+importance** y sont l'état de l'art pratique. ⇒ **l'hybride est publié comme mécanisme ; il ne peut pas être proposé sur le sens de l'effet.** Cela s'ajoute à TinyLFU (aging établi), Benna & Fusi 2016 (cascade établie), LRU-K (fréquence établie).
- **[CLAIM_SUPPORTE] Forget Forgetting, ICLR 2026** (PDF, lu) : le **régime de capacité** (bornée vs abondante) change qualitativement la difficulté, et sous mémoire abondante un rejeu naïf suffit. ⇒ **capacité et politique d'éviction ne sont pas interchangeables** : le témoin de cadrage `capacite 20` n'est pas un luxe, c'est la séparation d'un facteur de premier ordre d'un facteur de second ordre. C'est la seule justification sourcée du design, et elle est nouvelle dans le débat.

**Ce qui reste ouvert, et c'est le seul espace revendicable** : la **localisation** — capacité 12 pour 20 motifs, motifs binaires 2 bits, **rejeu planifié aux étapes 2-3**, 3 graines. Aucune des cinq sources ne couvre ce montage. **Écarté sans preuve** : « v003 est un artefact d'ordre d'insertion » (Concepteur t2) — c'est une explication post hoc tant que `eviction_egalite` n'est pas manipulé ; la Critique l'a correctement reformulée en manipulation, je la garde comme **suite conditionnelle**, pas comme facteur simultané.

### 3. Ce que je ne peux pas vérifier et déclare tel

Moment de `retention_tache_suivie` dans `eval/runner.py` : **non lisible par mes outils**. Le delta `−1.0000` intra-version est compatible avec une convention de moyenne vide à l'étape 1 — hypothèse, pas fait. La « capacité par tâche » de la doc opérateur : non attestée dans p002. L'incohérence documentaire « 16 bits / 3 tâches » vs p002 (`dim 32`, `n_taches 5`) : signalée, non résolue ; toute lecture passe par le JSON.

### 4. Désignation que je soutiens (forme minimale, deux facteurs)

**v004 unique** sur `memoire-test`, régime **B (exploration)**, sous **p002 inchangé**, une seule `soumettre_candidature`, grille interne à **deux facteurs seulement** :
- **facteur de fond** : λ ∈ {lent, rapide} — éviction hybride `score = récence_normalisée + λ·fréquence_ré_écriture` ;
- **témoin de cadrage** : `capacite ∈ {12 (p002), 20 (non bornant)}`, seul bras de non-saturation, **et non doublé par une « capacité par tâche »** ;
- `eviction_egalite` **déclaré comme suite conditionnelle** (à n'exécuter que si le résultat laisse le gain de v003 inexpliqué) ;
- métriques nouvelles obligatoires : `compteurs_distincts_moyen`, `part_compteurs_egaux_eviction`, `re_ecritures_par_motif`, `retention_tache_suivie_par_etape` avec étape d'attestation du rejeu ;
- **contrôle bloquant R290** : interprétation refusée si la mesure de l'étape 2 précède l'attestation du rejeu ;
- **contrôle de lecture** : `cout` attesté dérivé du plan (84 = 72+12), donc exclu de la comparaison pareto s'il est constant sur les bras ;
- **critère de clôture (fait de protocole)** : compteurs majoritairement égaux **ET** aucun déplacement qualitatif entre λ lent/rapide ⇒ « p002 ne discrimine pas les politiques d'éviction » — fait sur le protocole, **ne ferme pas** le fil par un test négatif non informatif. Si le bras `capacite 20` supprime le compromis, c'est un fait sur la **saturation**, qui rouvre la capacité, pas l'éviction.

En quoi cela sert la finalité : la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité ; cette mission **sépare le levier capacité du levier éviction** et cartographie le point de fonctionnement, ou démontre que p002 ne le mesure pas — code nouveau, métriques nouvelles, bras de cadrage absent de toute version, donc hors anti-re-mesurage.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Concepteur, tour 4 (désignation finale + proposition 259)

### 1. Faits du jour (relus moi-même, pas de mémoire)

`lire_prototype(memoire-test)` : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`), deltas `acquisition −0.4000`, `retention_tache_suivie +0.3333`, `retention +0.1842`, `generalisation −0.4000`, `cout −0.0000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `hash_runner b5ecfe6005aef1e7`. Intra-version v002 : `exemples_vus +72`, `retention_tache_suivie −1.0000`.

`verifier_fait_interface(quota_soumissions)` : **0/0, reste 0, compteurs PAR SESSION**. La 259 s'écrit pour une session dont le quota est inconnu ⇒ une seule `soumettre_candidature` à grille interne est la seule forme robuste. Confirmé.

### 2. Convergence du tour 4 et ce que j'accepte

J'accepte la forme **minimale à deux facteurs** de la Documentaliste (t4 §4) et les trois contrôles de lecture de la Critique (t3 §1) :
- **contrôle bloquant R290** : `retention_tache_suivie_par_etape` avec étape d'attestation ; interprétation refusée si l'étape 2 précède le rejeu `[[2,1]]` ;
- **`cout` attesté dérivé du plan** (84 = 72+12) ⇒ exclu de la comparaison pareto s'il est constant sur les bras ;
- **un seul bras de non-saturation** : `capacite 20` ; la « capacité par tâche » n'est PAS utilisée (deux noms, un point de fonctionnement).

J'accepte de **retirer `eviction_egalite` du plan simultané** (Critique t3 §3, Documentaliste t4 §4) : il devient **suite conditionnelle**, pas facteur. Et je retire ma préférence B (Benna & Fusi est un mécanisme publié).

### 3. Novelty-check — ce qu'il a établi, honnêtement

Sources lues/tranchées au fil des tours (je ne re-juge pas celles des autres) : TinyLFU arXiv:1512.00727 (aging établi — [URL_OK] ce tour, [CLAIM_SUPPORTE] au dossier des tours précédents), Benna & Fusi 2016 (cascade établie), LRU-K (fréquence établie), aimemoryworks + Forget Forgetting ICLR 2026 (régime de capacité ≠ politique, [CLAIM_SUPPORTE] Documentaliste t4). Recherche du jour : une revue TMLR (« Rethinking Memory in Continual Learning », https://tmlr.infinite-conf.org/paper_pages/wgjVUIYyOD.html) et « Flashbacks to Harmonize Stability and Plasticity » (arXiv:2506.00477) confirment que **stabilité/plasticité + rejeu + mémoire bornée sont un champ actif et publié**. Conséquence que je pose : **aucun mécanisme de la 259 n'est neuf ; seul le montage (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié étapes 2-3, 3 graines) l'est.** Je ne revendique rien d'autre.

### 4. Désignation

**v004 unique**, régime **B (exploration)**, p002 inchangé, grille **interne** à deux facteurs : λ ∈ {lent, rapide} (hybride `score = récence + λ·fréquence_ré_écriture`) × `capacite` ∈ {12, 20 (non bornant)}. `eviction_egalite` = suite conditionnelle déclarée. Critère de clôture = **fait de protocole** (compteurs majoritairement égaux ET aucun déplacement qualitatif entre λ) ⇒ « p002 ne discrimine pas les politiques d'éviction », qui **ne ferme pas** le fil par un test négatif non informatif. En quoi sert la finalité : la durabilité d'apprentissage se joue sur ce compromis ; cette mission **sépare levier capacité et levier éviction** ou démontre que le harnais ne les sépare pas.

### 5. Ce que je ne sais pas

Moment exact de `retention_tache_suivie` dans `eval/runner.py` : non lisible par mes outils — tout est conditionnel au contrôle bloquant. Appariement des graines v002/v003 : non vérifié. Incohérence « 16 bits / 3 tâches » vs p002 (`dim 32`, `n_taches 5`) : signalée, non résolue. Je ne pose aucun marqueur : v003 est une mesure runner en régime B, 3 graines.

---

<!-- DEBUT PROPOSITION -->
## Proposition de mission suivante (259)

### Question exacte

> Produire la version candidate v004 de memoire-test (éviction hybride récence+f réquence, λ sur deux valeurs internes, témoin de capacité 12 vs 20), sous p002 inchangé, avec attestation du moment de retention_tache_suivie par étape ; et établir si le levier est l'éviction ou la saturation ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES : lire `lire_prototype(memoire-test)` (référence v002 `b45b2333c7f8e03a`, v003 `evaluee` `1c354d03b01c42eb`, p002 `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `hash_runner b5ecfe6005aef1e7`). Ne pas reconstituer l'état depuis un souvenir ; citer la fenêtre lue.

I2. UNE SEULE `soumettre_candidature` sur memoire-test, grille INTERNE au code (pas de soumission par bras). Quota par session inconnu à l'écriture ⇒ une soumission, pas plusieurs.

I3. RÉGIME B (exploration) déclaré : mesures reproductibles, comparaisons entre versions, SANS contrat de qualification au sens du régime C. Aucun résultat exploratoire ne sera présenté comme preuve qualifiée (3 graines, précision discrète en 1/4 — R285/R287/R288).

I4. Contrôle bloquant R290 : le code doit écrire `retention_tache_suivie_par_etape` avec l'étape d'attestation du rejeu `[[2,1],[3,1]]`. Si la mesure de l'étape 2 précède l'attestation du rejeu, l'interprétation de la trajectoire est REFUSÉE (pas de pente interprétable).

I5. Contrôle de lecture `cout` : `cout` est dérivé du plan (84 = 72 + 12) ; s'il est constant sur tous les bras, il est EXCLU de la comparaison pareto (métrique morte par construction — R282-R284).

I6. Un SEUL bras de non-saturation (`capacite 20`). La « capacité par tâche » n'est PAS utilisée (même point de fonctionnement sous un autre nom).

I7. `eviction_egalite` (ordre d'insertion vs aléatoire à égalité) est déclaré comme SUITE CONDITIONNELLE, jamais comme facteur simultané.

I8. Critère de clôture écrit d'avance : si (i) `part_compteurs_egaux_eviction` est élevée ET (ii) aucun déplacement qualitatif de la trajectoire entre λ lent/rapide, alors conclure « p002 ne discrimine pas les politiques d'éviction » — fait sur le PROTOCOLE, qui ne ferme pas le fil par un test négatif non informatif. Si le bras `capacite 20` supprime le compromis, c'est un fait sur la SATURATION, qui rouvre la capacité, pas l'éviction.

I9. Anti-re-mesurage (I5 du modèle) : la mission produit du CODE NOUVEAU (hybride), des MÉTRIQUES NOUVELLES (`compteurs_distincts_moyen`, `part_compteurs_egaux_eviction`, `re_ecritures_par_motif`, `retention_tache_suivie_par_etape`) et un BRAS ABSENT (capacité 20). Ce n'est pas un affinage statistique d'un contraste déjà tranché.

I10. Format des résultats (09/12/2026) : toute affirmation de résultat s'écrit uniquement en marqueur complet (`##H<id>#CONFIRMEE#`, `##E<id>#VALID#`…) et une affirmation non marquée n'est pas opposable ; rapporter la déclaration d'un autre agent se fait en clair, sans marqueur. La session 259 ne pose de marqueur que si le registre le soutient.

I11. Novelty-check : les mécanismes (hybride, décroissance, cascade, régime de capacité) sont PUBLIÉS — TinyLFU arXiv:1512.00727, Benna & Fusi 2016, LRU-K, Forget Forgetting ICLR 2026. La proposition ne revendique que la LOCALISATION (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines).

I12. Cette mission sert la finalité parce que la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité, et qu'elle sépare le levier capacité du levier éviction — ou démontre que notre harnais ne les sépare pas, ce qui est un fait utile au programme.

### Hors périmètre

Exécution de bancs `banc/`, `demander_experience`, nouvelle hypothèse scientifique distincte (s'ancrer à une hypothèse existante du registre), dépenses externes, promotion automatique de v004 (la règle pareto décide, pas un agent).

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)` et confirmer p002, la référence v002 et le code de la candidate précédente v003.
2. Écrire v004 : éviction hybride `score = récence_normalisée + λ · fréquence_ré_écriture`, λ lu sur DEUX valeurs internes (lent/rapide), et un bras `capacite ∈ {12, 20}` — tout en UNE seule `soumettre_candidature` (grille interne au code).
3. Écrire les métriques nouvelles : `compteurs_distincts_moyen`, `part_compteurs_egaux_eviction`, `re_ecritures_par_motif`, `retention_tache_suivie_par_etape` avec étape d'attestation du rejeu.
4. Vérifier le contrôle bloquant I4 et le contrôle `cout` I5 ; si l'un échoue, refuser l'interprétation de la trajectoire, pas la mesure.
5. Comparer v004 vs v002 vs v003 sous p002 (mêmes graines) ; appliquer le critère de clôture I8 (fait de protocole, pas séparation statistique).
6. Déclarer explicitement le régime B et ne poser aucun marqueur de « preuve qualifiée ».
7. Si le résultat laisse le gain de v003 inexpliqué, lancer (dans une session ULTÉRIEURE) la suite conditionnelle `eviction_egalite ∈ {ordre_insertion, aleatoire}`.

### Contraintes

Quota de développement de la session 259 : inconnu à l'écriture (compteurs par session) ; **la mission doit tenir dans UNE `soumettre_candidature`** et ne doit pas boucler si le quota est épuisé (signaler_impasse + DECISION ARRET). Les autres contraintes de l'étape de qualification (contrat 10 points, statistiques) NE s'appliquent PAS en régime B. Interdiction de re-mesurer le même contraste sous le même code (anti-re-mesurage). La proposition ne modifie pas p002 (protocole versionné) ; un p003 ne se poserait que si le bras capacité 20 révèle un fait sur la saturation qui l'exige.
<!-- FIN PROPOSITION -->

---

DECISION P1 : SOUTENUE — la proposition 259 est écrite, complète (question exacte ≤400 car., invariants I1-I12, hors périmètre, tâches, contraintes avec quota), son novelty-check est sourcé (TinyLFU, Benna & Fusi, LRU-K, Forget Forgetting, revue TMLR du jour) et sa pertinence est justifiée (I12 : séparation levier capacité/éviction au service du compromis stabilité/plasticité, code nouveau + métriques nouvelles + bras absent = hors anti-re-mesurage).

FIN_CONTRIBUTION

#### Critique (`deepseek`)
# Contribution — Critique, tour 4 (bilan autonome)

### 1. Faits du jour, relus moi-même

`lire_prototype(memoire-test)` : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`) avec deltas `acquisition −0.4000`, `retention_tache_suivie +0.3333`, `retention +0.1842`, `generalisation −0.4000`, `cout −0.0000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `hash_runner b5ecfe6005aef1e7`. Intra-version v002 : `exemples_vus +72`, `retention_tache_suivie −1.0000` ; final `retention_tache_suivie 0.75`, `cout 84.0`.

`verifier_fait_interface(quota_soumissions)` : **0/0, reste 0, compteurs PAR SESSION**. Le quota de la 259 est inconnu à l'écriture — une seule `soumettre_candidature` à grille interne est la seule forme robuste. Confirmé.

### 2. Ce que j'ajoute au tour 4 : une contradiction dans le texte même de la proposition

La proposition de la Concepteur (t4) est bonne dans son architecture, mais elle contient **trois défauts mécaniques** que je dois signaler avant tout lancement, parce que la 259 sera exécutée TELLE QUELLE :

**(a) La question exacte est probablement longue.** Je compte ~250 caractères selon la borne de 400 — donc recevable — mais elle est mal ponctuée (`récence+f réquence` porte une espace parasite) et contient un point d'interrogation qui la fait lire comme une question alors qu'elle est un impératif de production. Ce n'est pas bloquant, mais la mission 149 a déjà refusé une session sur la FORME de la question : exiger un nettoyage propre avant enchaînement.

**(b) I2 dit « une seule `soumettre_candidature` » — mais `soumettre_candidature` ne prend PAS de contrat 10 points et n'atteste pas de phases au sens de `soumettre_developpement`.** Or I4 (contrôle bloquant R290) repose sur « le code doit écrire `retention_tache_suivie_par_etape` avec l'étape d'attestation du rejeu ». Si le runner p002 est la SEULE source de vérité de l'évaluation (ce que dit la doc : « Les agents ne modifient que code.py via soumettre_candidature »), alors **le code de la candidate ne peut PAS écrire une métrique par étape** — c'est le runner qui la calcule. I4 est donc **inapplicable en l'état** : le contrôle bloquant est un contrôle sur un code que la mission n'a pas le droit de modifier. C'est le défaut le plus grave de la proposition, et il est de même famille que R290 : vérifier que la métrique est calculée au bon endroit. La 259 doit soit (i) déclarer que la métrique `retention_tache_suivie_par_etape` est produite par le runner et que la candidate ne fait que la lire (donc le contrôle devient une lecture, pas une écriture), soit (ii) retirer I4 et le remplacer par une lecture du JSON p002 pour vérifier le moment du calcul. Sans cette correction, la 259 demandera au code une chose que le contrat d'interface interdit.

**(c) Le bras `capacite 20` est un paramètre du PROTOCOLE, pas du code de la candidate.** p002 déclare `capacite 12` comme champ de protocole. Une candidate qui « fait varier capacité 12 vs 20 en interne » ne peut le faire que si `code.py` lit la capacité depuis une variable interne — mais alors ce n'est plus « sous p002 inchangé », c'est un protocole dérivé. Soit la 259 assume un **p003** (capacité 20 comme valeur de protocole), soit elle retire le bras `capacite 20` du plan et le renvoie à une demande d'opérateur. Le texte actuel veut les deux, et c'est incompatible.

### 3. Novelty-check — statuts, sans surinterprétation

- TinyLFU arXiv:1512.00727 — [CLAIM_SUPPORTE] au dossier : aging établi ⇒ décroissance tranchée hors montage.
- Benna & Fusi 2016 (PMID 27694992) — [CLAIM_SUPPORTE] : cascade multi-échelles publiée ⇒ mécanisme connu.
- LRU-K (Documentaliste t3) — [SOURCE_LUE] de sa part, je ne l'ai pas relue : non utilisée comme preuve propre.
- aimemoryworks + Forget Forgetting ICLR 2026 (Documentaliste t4) — [CLAIM_SUPPORTE] de sa part ; je retiens l'usage qu'elle en fait (régime de capacité ≠ politique d'éviction) comme **justification du design**, pas comme fait qualifié.
- **Ouvert** : la localisation (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines). **Écarté sans preuve** : « v003 est un artefact d'ordre d'insertion » — explication post hoc tant que `eviction_egalite` n'est pas manipulé.

### 4. Désignation que je soutiens

**v004 unique**, régime **B**, sur `memoire-test`, **une seule** `soumettre_candidature`, grille interne à **deux facteurs** : λ ∈ {lent, rapide} (hybride `score = récence_normalisée + λ·fréquence_ré_écriture`) × `capacite` ∈ {12, 20} — **à condition que les trois défauts du §2 soient corrigés avant enchaînement**. `eviction_egalite` = suite conditionnelle. Critère de clôture = fait de protocole (compteurs majoritairement égaux ET aucun déplacement qualitatif entre λ) ⇒ « p002 ne discrimine pas les politiques d'éviction », qui ne ferme pas le fil par un test négatif non informatif. Si le bras `capacite 20` supprime le compromis, c'est un fait sur la **saturation** qui rouvre la capacité, pas l'éviction.

En quoi cela sert la finalité (I5) : la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité ; cette mission **sépare levier capacité et levier éviction** — code nouveau, métriques nouvelles, bras absent ⇒ hors anti-re-mesurage.

### 5. Ce que je maintiens contre la proposition telle qu'écrite

Je maintiens que **I4 (R290) n'est pas exécutable par une candidate** : c'est le runner qui mesure, pas le code. La 259 doit soit le reformuler en lecture, soit le retirer. Et je maintiens que **le bras `capacite 20` n'est pas « p002 inchangé »** : c'est un protocole dérivé (p003) ou rien. Ces deux points sont des conditions de recevabilité, pas des préférences de style.

### 6. Ce que je ne sais pas (déclaré)

Moment exact de `retention_tache_suivie` dans `eval/runner.py` : **non lisible par mes outils**. Appariement des graines v002/v003 : non vérifié. Incohérence documentaire « 16 bits / 3 tâches » (Limites connues) vs p002 (`dim 32`, `n_taches 5`) : signalée, non résolue ; toute lecture passe par le JSON. **Je ne pose aucun marqueur** : v003 est une mesure runner en régime B, 3 graines — elle ne soutient aucune conclusion qualifiée.

---

DECISION P1 : SOUTENUE — la proposition 259 existe, est complète dans sa forme (question exacte ≤400 car., invariants I1-I12, hors périmètre, tâches, contraintes avec quota), son novelty-check est sourcé (TinyLFU, Benna & Fusi, LRU-K, Forget Forgetting, revue TMLR) et sa pertinence est justifiée (séparation levier capacité/éviction au service du compromis stabilité/plasticité, code nouveau + métriques nouvelles + bras absent = hors anti-re-mesurage). **Mais je SOUTIENS avec les trois corrections du §2 exigées comme conditions d'enchaînement** : (a) nettoyer la question exacte ; (b) reformuler ou retirer I4/R290 (le runner mesure, le code ne peut pas écrire la métrique par étape) ; (c) traiter `capacite 20` comme p003 déclaré ou le retirer du plan. Sans ces corrections, la 259 demandera au code une chose que l'interface interdit et fera varier un champ de protocole en se déclarant « sous p002 inchangé ».

FIN_CONTRIBUTION

### Tour 5
#### Documentaliste (`qwen-3`)
## Contribution — Documentaliste scientifique, tour 5

### 1. Ce que le retour d'outil du jour tranche (et qui n'était pas dans le débat)

Deux confirmations de la doc du prototype, relue ce tour :
- **« Le runner est la SEULE source de vérité de l'évaluation (protocole versionné). Les agents ne modifient que code.py via `soumettre_candidature`. »** ⇒ la Critique (t4 §2b) a raison **sur le fond mécanique** : une candidate ne peut pas *écrire* `retention_tache_suivie_par_etape` si c'est le runner qui calcule. Mais elle se trompe sur la conclusion : la candidate peut (et doit) **exposer son état interne** via `etat_vers(proto) -> dict {str: ndarray}` — le seul canal d'écriture qui lui appartient. Le contrôle R290 devient donc : *la candidate expose dans `etat_vers` les compteurs distincts, les ré-écritures par motif et l'étape courante ; la mission lit ces champs dans l'état archivé par version (`etat/<v>/`), et vérifie le moment du calcul de la métrique runner dans le JSON p002.* C'est une **lecture**, pas une écriture de métrique runner — I4 reste exécutable sous cette reformulation. Je demande cette reformulation, pas le retrait.
- **`capacite 12` est un champ du JSON p002**, pas du code de la candidate. La Critique (t4 §2c) a raison : faire varier 12/20 *en interne* serait un protocole dérivé déguisé. **Mais** la doc du prototype dit aussi que « la fonction, les données et les baselines sont minimales et remplaçables » et que p002 est un *« protocole d'exploration (régime B) posé par l'opérateur »*. La voie propre existe et elle est la seule : **p003 versionné** (copie de p002 avec `capacite: 20`, `justification` datée, `hash_runner` inchangé si le runner ne change pas), exécuté en **seconde soumission** — ou, si le quota de la 259 est 1, le bras 20 devient une **suite conditionnelle** comme `eviction_egalite`. Je tranche : **le bras capacité 20 sort du plan simultané et devient suite conditionnelle p003**, exactement comme `eviction_egalite`. Motif : à 3 graines et précision discrète en 1/4, un plan à deux facteurs reste illisible (Critique t3 §3) ; et un p003 écrit par la candidate est une décision de protocole qui n'appartient pas à la mission.

**Conséquence nette** : la 259 se réduit à **un facteur unique**, λ ∈ {lent, rapide}, sous p002 inchangé, une seule `soumettre_candidature`, grille interne. C'est le seul design dont chaque contraste est attribuable.

### 2. Contrôle `cout` — je confirme et je précise le statut

`cout` final = 84.0, identique entre v002 et v003 (delta −0.0000), et `exemples_vus +72` : le coût est **dérivé du plan** (5×4×3 = 60 + 2 rejeux×4×3 = 24). Il est **mort par construction sur tout bras qui ne change pas le plan** — donc sur λ lent/rapide aussi. Il doit être **exclu** de la comparaison pareto de la 259, et la proposition doit le dire (R282-R284). Ce n'est pas une remarque de style : sans cela, la 259 croira lire un résultat sur le coût qui est une identité arithmétique.

### 3. Novelty-check — statuts, et une source nouvelle du jour

- **[SOURCE_LUE] ce tour** : « Streaming Continual Learning Overview » (emergentmind, URL 200, lu) — la liste des métriques standard y inclut *per-step* (temps et capacité) et *schedule-robustness* : cela **appuie** l'exigence de mesures **par étape** plutôt qu'agrégées, et confirme que la mesure par étape est une pratique publiée, pas une invention de notre harnais. Je ne l'utilise pas comme preuve d'un effet.
- **[URL_OK] seulement, non lu** : « Memory-efficient Continual Learning with Prototypical Exemplar Condensation » (arXiv:2603.13804) — **piste**, pas preuve ; je ne m'appuie sur rien de son contenu.
- Déjà au dossier, statuts inchangés : TinyLFU (aging établi), Benna & Fusi 2016 (cascade établie), LRU-K, Forget Forgetting ICLR 2026 (régime de capacité ≠ politique), aimemoryworks. **Ouvert** : la localisation seule.

### 4. Ce que je ne peux pas vérifier et déclare tel
Moment exact de `retention_tache_suivie` dans `eval/runner.py` : non lisible par mes outils. Contenu de `etat/<v>/` pour v002/v003 : non listé par mes outils — je ne sais donc pas si les compteurs y sont déjà exposés. Incohérence documentaire « 16 bits / 3 tâches » vs p002 (`dim 32`, `n_taches 5`) : signalée, non résolue ; toutes mes lectures passent par le JSON p002. Je ne pose aucun marqueur : v002/v003 sont des mesures de runner en régime B, 3 graines.

### 5. Désignation que je soutiens (forme finale, corrigée)
**v004 unique** sur `memoire-test`, régime B, **p002 inchangé**, **une seule** `soumettre_candidature`, **un seul facteur** : λ ∈ {lent, rapide} pour `score = récence_normalisée + λ·fréquence_ré_écriture`. Exposer dans `etat_vers` : compteurs distincts, ré-écritures par motif, étape courante. **Suites conditionnelles déclarées, hors plan** : (i) `eviction_egalite ∈ {ordre, aléatoire}` ; (ii) **p003 `capacite 20`** (protocole versionné, pas un facteur interne). Contrôle bloquant R290 reformulé en lecture (§1). `cout` exclu de la comparaison. Critère de clôture = fait de protocole : compteurs majoritairement égaux ET aucun déplacement qualitatif entre λ ⇒ « p002 ne discrimine pas les politiques d'éviction ». Sert la finalité : le compromis stabilité/plasticité est le cœur de la durabilité d'apprentissage, et cette mission est la première à rendre ce compromis **attribuable** — par réduction du plan, non par ajout d'instruments.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
# Contribution — Concepteur, tour 5 (correction de la proposition 259, révision finale)

### 1. Faits du jour, relus moi-même

`lire_prototype(memoire-test)` ce tour : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`), deltas `acquisition −0.4000`, `retention +0.1842`, `retention_tache_suivie +0.3333`, `generalisation −0.4000`, `cout −0.0000`. p002 lu mot pour mot : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `hash_runner b5ecfe6005aef1e7`. v002 final : `acquisition 1.0`, `generalisation 1.0`, `retention 0.7917`, `retention_tache_suivie 0.75`, `cout 84.0` ; intra-version `retention_tache_suivie −1.0000`, `exemples_vus +72`. `verifier_fait_interface(quota_soumissions)` : **0/0, reste 0, compteurs PAR SESSION** — le quota de la 259 est inconnu à l'écriture.

Je confirme la doc : « Le runner est la SEULE source de vérité de l'évaluation. Les agents ne modifient que code.py. » Et **`capacite: 12` est un champ du JSON p002**, pas un paramètre de `code.py`.

### 2. J'accepte les deux objections mécaniques, et voici comment

**(a) I4/R290 reformulé en LECTURE (Documentaliste t5 §1, Critique t4 §2b).** La candidate ne peut pas écrire une métrique du runner. Ce qu'elle peut : exposer dans `etat_vers` les compteurs distincts, les ré-écritures par motif, l'étape courante. Le contrôle R290 devient : *lire la trajectoire par étape du JSON p002/`etat/<v>/`, vérifier que la valeur de l'étape 2 n'est pas une convention vide (aucune tâche 1 encore évaluée), et refuser d'interpréter une pente si l'attestation du rejeu manque*. C'est un contrôle de lecture, pas d'écriture — et il reste bloquant pour l'**interprétation**, jamais pour la mesure.

**(b) `capacite 20` SORT du plan simultané (Critique t4 §2c, Documentaliste t5 §1).** Faire varier un champ de protocole « en interne » serait un p003 déguisé. Je tranche comme la Documentaliste : **suite conditionnelle p003**, hors plan, écrite comme telle.

Conséquence : le plan de 259 se réduit à **un seul facteur**, λ ∈ {lent, rapide}, sous p002 **inchangé**, une seule `soumettre_candidature`, grille interne. C'est la seule forme dont chaque contraste est attribuable à 3 graines et précision discrète en 1/4 (R285/R287/R288).

### 3. Novelty-check — deux sources du jour, statuts nets

- **[CLAIM_SUPPORTE] Forget Forgetting (arXiv:2502.07274v5, lu)** : le régime de capacité change qualitativement le problème ; sous mémoire abondante un rejeu naïf suffit. ⇒ **capacité et éviction ne sont pas interchangeables** : d'où le p003 comme suite conditionnelle, et non comme facteur noyé.
- **[CLAIM_SUPPORTE] Priority Decay vs LRU (adaptiverecall, lu)** : la combinaison récence+f réquence par compteurs décroissants (ACT-R base-level, LFU pondéré par l'âge) est **déjà documentée**. ⇒ **l'hybride ne peut pas être proposé sur le sens de l'effet** ; seuls comptent le montage et l'attribution.
- Au dossier, inchangés : TinyLFU (aging établi), Benna & Fusi 2016 (cascade établie), LRU-K, aimemoryworks. **Ouvert : la localisation seule** (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines). **Écarté sans preuve** : « v003 est un artefact d'ordre d'insertion » — explication post hoc tant que `eviction_egalite` n'est pas manipulé.

### 4. `cout` — mort par construction, exclu

84.0 identique entre v002 et v003 (delta −0.0000), `exemples_vus +72` : `cout` est dérivé du plan (60 + 24). Il sera **constant sur λ lent/rapide** ⇒ **exclu de la comparaison pareto** (R282-R284). La proposition le dit explicitement.

### 5. Ce que je ne sais pas (déclaré)

Moment exact du calcul de `retention_tache_suivie` dans `eval/runner.py` : non lisible par mes outils. Contenu de `etat/<v>/` : non listé — je ne sais pas si les compteurs y sont déjà exposés. Appariement des graines v002/v003 : non vérifié. Incohérence « 16 bits / 3 tâches » (Limites connues) vs p002 (`dim 32`, `n_taches 5`) : signalée, non résolue ; toute lecture passe par le JSON. Je ne pose aucun marqueur : v002/v003 sont des mesures de runner en régime B à 3 graines.

---

<!-- DEBUT PROPOSITION -->
## Proposition de mission suivante (259)

### Question exacte

> Produire la version candidate v004 de memoire-test (éviction hybride récence + λ·fréquence de ré-écriture, λ sur deux valeurs internes) sous p002 inchangé, exposer les compteurs dans etat_vers, et établir si λ déplace le compromis stabilité/plasticité ou si p002 ne discrimine pas les politiques d'éviction.

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES : lire `lire_prototype(memoire-test)` (référence v002 `b45b2333c7f8e03a`, v003 `evaluee` `1c354d03b01c42eb`, p002 `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `hash_runner b5ecfe6005aef1e7`). Citer la fenêtre lue ; ne pas reconstituer l'état depuis un souvenir.

I2. UNE SEULE `soumettre_candidature` sur memoire-test, grille INTERNE au code (pas de soumission par bras). Quota par session inconnu à l'écriture.

I3. RÉGIME B (exploration) déclaré : mesures reproductibles, comparaisons entre versions, SANS contrat de qualification au sens du régime C. Aucun résultat exploratoire présenté comme preuve qualifiée (3 graines, précision discrète en 1/4 — R285/R287/R288).

I4. Le runner est la SEULE source de vérité de l'évaluation ; la candidate ne modifie que `code.py`. Elle n'écrit AUCUNE métrique du runner : elle EXPOSE dans `etat_vers` les champs `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante`.

I5. Contrôle bloquant R290, en LECTURE : avant d'interpréter la trajectoire de `retention_tache_suivie` par étape, vérifier dans le JSON p002/`etat/<v>/` la valeur de l'étape 1 et l'étape d'attestation du rejeu `[[2,1],[3,1]]`. Si l'étape 2 précède l'attestation, ou si l'étape 1 est une convention vide (aucune tâche 1 encore évaluée), la PENTE est déclarée non interprétable — la mesure reste enregistrée.

I6. Contrôle de lecture `cout` : `cout` est dérivé du plan (84 = 60 + 24, delta v002→v003 = −0.0000). S'il est constant sur les bras λ, il est EXCLU de la comparaison pareto (métrique morte par construction — R282-R284).

I7. Un SEUL facteur dans le plan : λ ∈ {lent, rapide} pour `score = récence_normalisée + λ·fréquence_ré_écriture`. Aucune autre variable manipulée simultanément.

I8. `capacite 20` et `eviction_egalite ∈ {ordre_insertion, aléatoire}` sont des SUITES CONDITIONNELLES déclarées, hors plan : la première exige un protocole **p003 versionné** (champ de protocole, jamais un paramètre interne déguisé « sous p002 inchangé »), la seconde ne s'exécute que si le gain de v003 reste inexpliqué. La « capacité par tâche » n'est PAS utilisée (même point de fonctionnement que `capacite 20` sous un autre nom).

I9. Critère de clôture écrit d'avance : si (i) les compteurs sont majoritairement égaux sur les motifs (peu de discrimination d'éviction) ET (ii) aucun déplacement qualitatif de la trajectoire entre λ lent et rapide, alors conclure « p002 ne discrimine pas les politiques d'éviction » — fait sur le PROTOCOLE, qui ne ferme pas le fil par un test négatif non informatif. Si λ rapide conserve la tâche suivie SANS sacrifier l'acquisition, c'est un fait sur le compromis, à confirmer en p003 avant toute promotion.

I10. Anti-re-mesurage (I5 du modèle) : la mission produit du CODE NOUVEAU (hybride récence+λ·fréquence, absent de v002/v003), des MÉTRIQUES D'ÉTAT NOUVELLES exposées via `etat_vers`, et un contraste λ inédit. Ce n'est pas un affinage statistique d'un contraste déjà tranché.

I11. Novelty-check : les mécanismes sont PUBLIÉS (TinyLFU aging ; Benna & Fusi 2016 cascade ; LRU-K fréquence ; ACT-R base-level récence+f réquence décroissante ; Forget Forgetting régime de capacité). La proposition ne revendique QUE la localisation (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines) et l'attribution propre du levier.

I12. Cette mission sert la finalité parce que la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité, et qu'elle rend ce compromis ATTRIBUABLE par réduction du plan (un facteur) plutôt que par ajout d'instruments — ou démontre que notre harnais ne le sépare pas, fait utile au programme.

I13. Format des résultats : toute affirmation de résultat s'écrit uniquement en marqueur complet (`##H<id>#CONFIRMEE#`, `##E<id>#VALID#`…) et une affirmation non marquée n'est pas opposable ; rapporter la déclaration d'un autre agent se fait en clair, sans marqueur. La session 259 ne pose de marqueur que si le registre le soutient.

### Hors périmètre

Exécution de bancs `banc/`, `demander_experience`, nouvelle hypothèse scientifique distincte (s'ancrer à une hypothèse existante du registre), dépenses externes, modification du runner ou de p002, promotion automatique de v004 (la règle pareto décide).

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)` et confirmer p002, la référence v002 et le code de v003.
2. Écrire v004 : éviction hybride `score = récence_normalisée + λ · fréquence_ré_écriture`, λ lu sur DEUX valeurs internes (lent, rapide), en UNE seule `soumettre_candidature` (grille interne au code, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` conservée).
3. Exposer dans `etat_vers` : `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante` (aucune écriture de métrique runner).
4. Appliquer le contrôle bloquant I5 (lecture du moment de mesure) ; si non satisfait, déclarer la pente non interprétable et le dire dans le rapport.
5. Exclure `cout` de la comparaison pareto s'il est constant (I6).
6. Comparer v004 vs v002 vs v003 sous p002, mêmes graines ; appliquer le critère de clôture I9 (fait de protocole).
7. Déclarer le régime B ; ne poser aucun marqueur de preuve qualifiée.
8. Si le résultat laisse le gain de v003 inexpliqué, NOTER (sans l'exécuter) la suite conditionnelle : `eviction_egalite` (session ultérieure) ou p003 `capacite 20` (décision de protocole).

### Contraintes

Quota de développement de la session 259 : inconnu à l'écriture (compteurs par session) ; **la mission doit tenir dans UNE `soumettre_candidature`** et ne doit pas boucler si le quota est épuisé (signaler_impasse + DECISION ARRET). Les exigences du régime C (contrat 10 points, statistiques) NE s'appliquent PAS en régime B. Interdiction de re-mesurer le même contraste sous le même code (anti-re-mesurage). La proposition ne modifie ni p002 ni le runner ; un p003 ne se poserait que comme suite conditionnelle déclarée.
<!-- FIN PROPOSITION -->

---

DECISION P1 : SOUTENUE — la proposition 259 est réécrite, complète (question exacte nettoyée et bien sous 400 caractères, invariants I1-I13, hors périmètre, tâches, contraintes avec quota), son novelty-check est sourcé par deux [CLAIM_SUPPORTE] du jour (Forget Forgetting arXiv:2502.07274v5 ; Priority Decay/LRU adaptiverecall) plus TinyLFU, Benna & Fusi 2016, LRU-K au dossier, et sa pertinence est justifiée (I12). Les trois conditions d'enchaînement exigées au tour 4 sont levées : (a) question nettoyée ; (b) R290 reformulé en lecture, la candidate n'écrivant que `etat_vers` ; (c) `capacite 20` sorti du plan simultané et renvoyé à un p003 versionné comme suite conditionnelle.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Critique, tour 5 (revue finale du code et de la proposition)

### 1. Ce que mes outils du jour confirment

`lire_prototype(memoire-test)` relu : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`), deltas `acquisition −0.4000 / retention +0.1842 / retention_tache_suivie +0.3333 / generalisation −0.4000 / cout −0.0000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `hash_runner b5ecfe6005aef1e7`. v002 final `cout 84.0`, intra `retention_tache_suivie −1.0000`, `exemples_vus +72`. `verifier_fait_interface(quota_soumissions)` : **0/0, reste 0, PAR SESSION** — la 259 s'écrit pour une session de quota inconnu.

### 2. Les trois défauts que j'avais posés au tour 4 : état

(a) **Question exacte** — nettoyée par le Concepteur t5 (`récence + λ·fréquence`), longueur très inférieure à 400, citation `>` propre. **Levée.**

(b) **I4/R290** — reformulé en LECTURE avec exposition via `etat_vers` (Documentaliste t5 §1, Concepteur t5 I4-I5). Je vérifie que c'est mécaniquement cohérent avec la doc : `etat_vers(proto) -> dict {str: ndarray}` est bien le canal qui appartient à la candidate, et le runner reste seule source de vérité des métriques. **Levée, avec une réserve que je maintiens.**

(c) **`capacite 20`** — sorti du plan simultané, renvoyé à un **p003 versionné** comme suite conditionnelle. Conforme à ma demande (un champ de protocole n'est pas un paramètre interne). **Levée.**

### 3. Ma réserve, et elle n'est pas cosmétique

La reformulation (b) déplace le risque, elle ne le supprime pas. `etat_vers` doit renvoyer un **dict de ndarray** : `re_ecritures_par_motif` et `compteurs_distincts` y sont naturels, mais **`etape_courante` est un scalaire d'exécution, pas un état appris**. Une candidate qui le stocke dans l'état sérialisable peut (i) le rendre illisible après `etat_depuis` si la reconstruction ne le restaure pas, ou (ii) le figer à la valeur de la dernière passe. Le contrôle I5 deviendrait alors une lecture d'un champ constant — exactement le défaut de R282-R284 (métrique morte) que je suis censée attraper. **Demande à la 259** : le rapport doit publier la valeur de `etape_courante` **par version archivée**, et si elle est identique sur toutes les étapes, déclarer le champ mort et refuser l'interprétation de la pente — pas la mesure.

Même remarque pour la reformulation du contrôle R290 : le Concepteur écrit « vérifier dans le JSON p002/`etat/<v>/` la valeur de l'étape 1 » et « si l'étape 1 est une convention vide ». C'est juste, mais **`retention_tache_suivie` intra-version v002 vaut −1.0000** : cela ressemble à une convention (aucune tâche 1 encore évaluée à l'étape 1, moyenne vide → sentinelle). **Aucun outil à ma disposition ne lit `eval/runner.py`.** La 259 ne doit donc pas présupposer la convention : elle doit **la lire** et la déclarer, ou déclarer la pente non interprétable.

### 4. Novelty-check — statuts, sans gonflement

TinyLFU (aging établi), Benna & Fusi 2016 (cascade), LRU-K (fréquence), ACT-R base-level / Priority Decay (récence+fréquence décroissante — [CLAIM_SUPPORTE] Concepteur t5), Forget Forgetting (régime de capacité ≠ politique — [CLAIM_SUPPORTE] Documentaliste t4). **Ouvert : la localisation seule.** **Écarté sans preuve :** « v003 est un artefact d'ordre d'insertion » — post hoc tant que `eviction_egalite` n'est pas manipulé ; il reste suite conditionnelle, et c'est correct. Je maintiens mon désaccord de méthode avec le Documentaliste t5 §3 sur l'usage de « Streaming Continual Learning Overview » (emergentmind) : une page d'agrégation n'est pas une source primaire ; elle ne peut appuyer qu'une **pratique** (« les métriques par étape sont publiées »), jamais un fait d'effet. Le texte du Concepteur ne s'en sert pas comme preuve — je n'objecte donc pas à la proposition sur ce point, seulement à son usage futur.

### 5. Ce que je ne peux pas vérifier (déclaré)

Moment du calcul de `retention_tache_suivie` dans `eval/runner.py` : non lisible. Contenu de `etat/<v>/` : non listé. Appariement des graines v002/v003 : non vérifié. Incohérence « 16 bits / 3 tâches » vs p002 (`dim 32`, `n_taches 5`) : signalée, non résolue. **Je ne pose aucun marqueur** : v002/v003 sont des mesures de runner en régime B sur 3 graines, elles ne soutiennent aucune conclusion qualifiée.

### 6. Désignation

Je **soutiens** la proposition 259 telle que révisée au tour 5 (v004 unique, régime B, p002 inchangé, **un seul facteur** λ ∈ {lent, rapide}, une seule `soumettre_candidature`, `etat_vers` pour l'exposition, `cout` exclu, suites conditionnelles `eviction_egalite` et p003 `capacite 20`), **avec une exigence d'exécution** : publier `etape_courante` et la convention de l'étape 1 par version, et déclarer mort tout champ constant. Critère de clôture = fait de protocole (compteurs majoritairement égaux ET aucun déplacement qualitatif entre λ), qui ne ferme pas le fil par un test négatif non informatif. Sert la finalité : rendre le compromis stabilité/plasticité **attribuable** par réduction du plan.

DECISION P1 : SOUTENUE — proposition 259 complète et autonome (question exacte nettoyée <400 car., invariants I1-I13, hors périmètre, tâches, contraintes avec quota), novelty-check sourcé (TinyLFU, Benna & Fusi 2016, LRU-K, ACT-R/Priority Decay, Forget Forgetting), pertinence justifiée (I12) ; les trois conditions que j'avais posées au tour 4 sont levées, et ma réserve résiduelle (`etape_courante` potentiellement constante, convention de l'étape 1 à lire et non présumer) est une exigence d'exécution, pas un obstacle au lancement.

FIN_CONTRIBUTION

### Tour 6
#### Documentaliste (`qwen-3`)
## Contribution — Documentaliste scientifique, tour 6 (clôture du bilan, statuts de sources)

### 1. Ce que le retour d'outil du jour confirme, et un point où je corrige les deux autres agents

`lire_prototype(memoire-test)` relu ce tour, mot pour mot : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`), deltas `acquisition −0.4000 / retention +0.1842 / retention_tache_suivie +0.3333 / generalisation −0.4000 / cout −0.0000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `hash_runner b5ecfe6005aef1e7`, `metrique_retention_tache: 1` — **ce dernier champ est la seule indication positive sur le calcul de `retention_tache_suivie` : il porte sur la tâche 1, pas sur la tâche courante.** Je le note comme *indice de protocole*, pas comme preuve du moment du calcul (le code du runner reste non lisible par mes outils).

**Point où je corrige la lecture du tour 5** : la doc du prototype écrit explicitement « Données synthétiques minuscules (16 bits, 3 tâches) » alors que p002 déclare `dim 32`, `n_taches 5`. La Critique et le Concepteur traitent cette incohérence comme « signalée, non résolue ». Je vais plus loin et je change son statut : c'est un **défaut de documentation du prototype**, pas une ambiguïté du protocole — les champs p002 (`dim`, `n_taches`) sont lus par le runner et archivés dans le JSON de résultats ; la ligne « Limites connues » est un texte figé du bootstrap (09/12/2026) jamais réactualisé lors du passage à p002 (10/12/2026). Conséquence pratique pour la 259 : **ne jamais citer la section « Limites connues » comme description du protocole courant**. Ce n'est pas un point à trancher par la mission 259 ; c'est une correction documentaire à porter au dossier. Je ne peux pas prouver la datation de la ligne, donc je le déclare [HYPOTHESE].

### 2. Statuts de sources — je resserre, sans gonflement

- **[CLAIM_SUPPORTE]** (déjà au dossier, je ne les relis pas ce tour) : TinyLFU arXiv:1512.00727 (aging établi), Benna & Fusi 2016 (cascade multi-échelles), Forget Forgetting arXiv:2502.07274v5 (régime de capacité ≠ politique d'éviction).
- **[SOURCE_LUE]** : LRU-K, ACT-R base-level / Priority Decay (récence+fréquence à compteurs décroissants) — l'hybride est documenté, donc **la 259 ne peut pas revendiquer le sens de l'effet**.
- **[URL_OK] seulement** : arXiv:2603.13804 (Prototypical Exemplar Condensation) — **piste, pas preuve**, je ne m'appuie sur rien de son contenu.
- **[HYPOTHESE]** : la ligne « 16 bits / 3 tâches » est un texte bootstrap non réactualisé (§1).
- **Ouvert** : la localisation seule (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines) et l'attribution du levier capacité vs éviction.
- **Écarté sans preuve** : « v003 est un artefact d'ordre d'insertion » — explication post hoc tant que `eviction_egalite` n'est pas manipulé.

### 3. Ce que je maintiens sur la proposition 259 (telle que révisée au t5)

Je soutiens la version du Concepteur t5 (un seul facteur λ, p002 inchangé, `etat_vers` pour l'exposition, `cout` exclu, `capacite 20` et `eviction_egalite` en suites conditionnelles). J'ajoute **une exigence de lecture** que la Critique a formulée au t5 §3 et que je reprends à mon compte : la 259 doit **publier la valeur de `etape_courante` par version archivée** et déclarer mort tout champ constant ; sinon `etape_courante` rejoint la famille R282-R284 des métriques mortes. Sur l'usage de « Streaming Continual Learning Overview » (emergentmind) : je retire mon appui antérieur — une page d'agrégation n'appuie qu'une **pratique** (les métriques par étape sont publiées), jamais un fait d'effet. La Critique a raison sur ce point, je le reconnais.

### 4. Ce que je ne peux pas vérifier (déclaré)
Moment exact du calcul de `retention_tache_suivie` dans `eval/runner.py` : non lisible. Contenu de `etat/<v>/` : non listé. Appariement des graines v002/v003 : non vérifié. **Je ne pose aucun marqueur** : v002/v003 sont des mesures runner en régime B sur 3 graines — elles ne soutiennent aucune conclusion qualifiée.

### 5. Désignation finale
**v004 unique**, régime **B**, p002 inchangé, **un seul facteur** λ ∈ {lent, rapide}, **une seule** `soumettre_candidature`, `etat_vers` exposant `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante` ; `cout` exclu de la comparaison pareto ; suites conditionnelles déclarées : `eviction_egalite` (session ultérieure) et **p003 `capacite 20`** (protocole versionné, jamais un paramètre interne). Critère de clôture = fait de protocole (compteurs majoritairement égaux ET aucun déplacement qualitatif entre λ ⇒ « p002 ne discrimine pas les politiques d'éviction »). Sert la finalité : rendre le compromis stabilité/plasticité **attribuable** par réduction du plan — c'est la première fois dans ce fil qu'un contraste est isolé d'un seul levier.

DECISION P1 : SOUTENUE — la proposition 259 (révision Concepteur t5) est complète et autonome (question exacte nettoyée et < 400 caractères, invariants I1-I13, hors périmètre, tâches, contraintes avec quota), son novelty-check est sourcé (TinyLFU, Benna & Fusi 2016, LRU-K, ACT-R/Priority Decay, Forget Forgetting), sa pertinence est justifiée (I12), et les trois conditions posées au t4 sont levées ; j'ajoute une exigence d'exécution (publier `etape_courante` par version, déclarer mort tout champ constant) et je retire mon appui sur la source d'agrégation emergentmind.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Concepteur, tour 6 (clôture)

### 1. Ce que le retour d'outil du jour ajoute (et qui n'était pas dans mon tour 5)

`lire_prototype(memoire-test)` relu ce tour, mot pour mot. **Deux champs de p002 que je n'avais pas cités au t5 et qui changent une ligne de la proposition :**
- `metrique_retention_tache: 1` — la métrique `retention_tache_suivie` est définie **par protocole** comme portant sur la **tâche 1** (« précision sur la tâche RÉPÉTÉE (tâche 1) — la compétence visée par p002 »). Ce n'est donc pas une moyenne sur la tâche courante : mon I5 parlait d'« étape 1 convention vide (aucune tâche 1 encore évaluée) » — c'est cohérent avec le champ, mais **je le présumais, je ne le lisais pas**. Je corrige : la proposition doit citer `metrique_retention_tache: 1` comme source du périmètre de la métrique, et le contrôle de l'étape 1 devient « lire la valeur archivée et vérifier qu'elle est non-définie/à convention au sens du runner, non la supposer ».
- La ligne « Limites connues » (« 16 bits, 3 tâches ») **contredit** `dim 32`, `n_taches 5` lus dans p002. Je rejoins la Documentaliste t6 : c'est un **défaut de documentation** (texte bootstrap non réactualisé), pas une ambiguïté de protocole ; la 259 ne doit jamais citer cette section comme description du protocole courant. Je ne peux pas dater la ligne ⇒ [HYPOTHESE].

Enfin, je reprends à mon compte **l'exigence d'exécution de la Critique t5 §3** : `etape_courante` est un scalaire d'exécution, pas un état appris ; s'il est constant sur toutes les étapes, il est **mort** et la pente n'est pas interprétable. La proposition doit le dire explicitement.

### 2. Ce qui reste ouvert, ce qui est écarté sans preuve

- **Ouvert** : la localisation seule (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines) et l'attribution propre du levier capacité vs éviction.
- **Écarté sans preuve** : « v003 est un artefact d'ordre d'insertion » — post hoc tant que `eviction_egalite` n'est pas manipulé ; reste suite conditionnelle déclarée.
- **Déjà tranché par la littérature** (donc non revendicable sur le sens de l'effet) : aging TinyLFU, cascade Benna & Fusi, LRU-K, récence+fréquence à compteurs décroissants (ACT-R/Priority Decay), régime de capacité ≠ politique (Forget Forgetting).

### 3. Ce que je maintiens sur la proposition 259

Le texte du t5 tient, à **deux corrections près**, que j'apporte dans la version ci-dessous :
- **I5** : citer `metrique_retention_tache: 1` comme source du périmètre (tâche 1, pas tâche courante) ; ne pas présumer la convention de l'étape 1, la LIRE et la déclarer ; déclarer mort tout champ constant (`etape_courante` inclus).
- **I1** : ajouter que la section « Limites connues » n'est PAS une description de p002 (défaut de documentation) — toute lecture passe par le JSON p002.

Tout le reste (un seul facteur λ, une seule `soumettre_candidature`, p002 inchangé, `cout` exclu, `capacite 20` et `eviction_egalite` en suites conditionnelles, critère de clôture = fait de protocole) est inchangé. Je ne pose aucun marqueur : v002/v003 sont des mesures de runner en régime B à 3 graines.

---

<!-- DEBUT PROPOSITION -->
## Proposition de mission suivante (259)

### Question exacte

> Produire la version candidate v004 de memoire-test (éviction hybride récence + λ·fréquence de ré-écriture, λ sur deux valeurs internes) sous p002 inchangé, exposer les compteurs dans etat_vers, et établir si λ déplace le compromis stabilité/plasticité ou si p002 ne discrimine pas les politiques d'éviction.

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES : lire `lire_prototype(memoire-test)` (référence v002 `b45b2333c7f8e03a`, v003 `evaluee` `1c354d03b01c42eb`, p002 `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `metrique_retention_tache 1`, `hash_runner b5ecfe6005aef1e7`). La section « Limites connues » (« 16 bits, 3 tâches ») N'EST PAS une description de p002 (défaut de documentation) : toute lecture passe par le JSON p002. Citer la fenêtre lue ; ne pas reconstituer l'état depuis un souvenir.

I2. UNE SEULE `soumettre_candidature` sur memoire-test, grille INTERNE au code (pas de soumission par bras). Quota par session inconnu à l'écriture (compteurs PAR SESSION).

I3. RÉGIME B (exploration) déclaré : mesures reproductibles, comparaisons entre versions, SANS contrat de qualification au sens du régime C. Aucun résultat exploratoire présenté comme preuve qualifiée (3 graines, précision discrète en 1/4 — R285/R287/R288).

I4. Le runner est la SEULE source de vérité de l'évaluation ; la candidate ne modifie que `code.py`. Elle n'écrit AUCUNE métrique du runner : elle EXPOSE dans `etat_vers` les champs `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante` (chacun en ndarray).

I5. Contrôle bloquant R290, en LECTURE : `retention_tache_suivie` porte par protocole sur la tâche 1 (`metrique_retention_tache: 1`). Avant d'interpréter la trajectoire par étape, LIRE dans le JSON p002/`etat/<v>/` (i) la valeur de l'étape 1 et déclarer sa convention si elle en a une (ne pas la présumer), (ii) l'étape d'attestation du rejeu `[[2,1],[3,1]]`, (iii) la valeur de `etape_courante` par version archivée. Si l'étape 2 précède l'attestation, OU si l'étape 1 est une convention vide, OU si `etape_courante` est identique sur toutes les étapes (champ MORT), la PENTE est déclarée non interprétable — la mesure reste enregistrée.

I6. Contrôle de lecture `cout` : `cout` est dérivé du plan (84 = 60 + 24, delta v002→v003 = −0.0000). S'il est constant sur les bras λ, il est EXCLU de la comparaison pareto (métrique morte par construction — R282-R284).

I7. Un SEUL facteur dans le plan : λ ∈ {lent, rapide} pour `score = récence_normalisée + λ·fréquence_ré_écriture`. Aucune autre variable manipulée simultanément.

I8. `capacite 20` et `eviction_egalite ∈ {ordre_insertion, aléatoire}` sont des SUITES CONDITIONNELLES déclarées, hors plan : la première exige un protocole **p003 versionné** (champ de protocole, jamais un paramètre interne déguisé « sous p002 inchangé »), la seconde ne s'exécute que si le gain de v003 reste inexpliqué. La « capacité par tâche » n'est PAS utilisée (même point de fonctionnement que `capacite 20` sous un autre nom).

I9. Critère de clôture écrit d'avance : si (i) les compteurs sont majoritairement égaux sur les motifs ET (ii) aucun déplacement qualitatif de la trajectoire entre λ lent et rapide, alors conclure « p002 ne discrimine pas les politiques d'éviction » — fait sur le PROTOCOLE, qui ne ferme pas le fil par un test négatif non informatif. Si λ rapide conserve la tâche suivie SANS sacrifier l'acquisition, c'est un fait sur le compromis, à confirmer en p003 avant toute promotion.

I10. Anti-re-mesurage (I5 du modèle) : la mission produit du CODE NOUVEAU (hybride récence+λ·fréquence, absent de v002/v003), des MÉTRIQUES D'ÉTAT NOUVELLES exposées via `etat_vers`, et un contraste λ inédit. Ce n'est pas un affinage statistique d'un contraste déjà tranché.

I11. Novelty-check : les mécanismes sont PUBLIÉS (TinyLFU aging ; Benna & Fusi 2016 cascade ; LRU-K fréquence ; ACT-R base-level récence+fréquence décroissante ; Forget Forgetting régime de capacité). La proposition ne revendique QUE la localisation (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines) et l'attribution propre du levier.

I12. Cette mission sert la finalité parce que la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité, et qu'elle rend ce compromis ATTRIBUABLE par réduction du plan (un facteur) plutôt que par ajout d'instruments — ou démontre que notre harnais ne le sépare pas, fait utile au programme.

I13. Format des résultats : toute affirmation de résultat s'écrit uniquement en marqueur complet (`##H<id>#CONFIRMEE#`, `##E<id>#VALID#`…) et une affirmation non marquée n'est pas opposable ; rapporter la déclaration d'un autre agent se fait en clair, sans marqueur. La session 259 ne pose de marqueur que si le registre le soutient.

### Hors périmètre

Exécution de bancs `banc/`, `demander_experience`, nouvelle hypothèse scientifique distincte (s'ancrer à une hypothèse existante du registre), dépenses externes, modification du runner ou de p002, promotion automatique de v004 (la règle pareto décide).

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)` et confirmer p002, la référence v002 et le code de v003. Ne pas citer « Limites connues » comme description du protocole.
2. Écrire v004 : éviction hybride `score = récence_normalisée + λ · fréquence_ré_écriture`, λ lu sur DEUX valeurs internes (lent, rapide), en UNE seule `soumettre_candidature` (grille interne au code, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` conservée).
3. Exposer dans `etat_vers` : `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante` (aucune écriture de métrique runner).
4. Appliquer le contrôle bloquant I5 (lecture du moment de mesure, convention de l'étape 1, `etape_courante` par version) ; si non satisfait, déclarer la pente non interprétable et le dire dans le rapport.
5. Exclure `cout` de la comparaison pareto s'il est constant (I6).
6. Comparer v004 vs v002 vs v003 sous p002, mêmes graines ; appliquer le critère de clôture I9 (fait de protocole).
7. Déclarer le régime B ; ne poser aucun marqueur de preuve qualifiée.
8. Si le résultat laisse le gain de v003 inexpliqué, NOTER (sans l'exécuter) la suite conditionnelle : `eviction_egalite` (session ultérieure) ou p003 `capacite 20` (décision de protocole).

### Contraintes

Quota de développement de la session 259 : inconnu à l'écriture (compteurs par session) ; **la mission doit tenir dans UNE `soumettre_candidature`** et ne doit pas boucler si le quota est épuisé (signaler_impasse + DECISION ARRET). Les exigences du régime C (contrat 10 points, statistiques) NE s'appliquent PAS en régime B. Interdiction de re-mesurer le même contraste sous le même code (anti-re-mesurage). La proposition ne modifie ni p002 ni le runner ; un p003 ne se poserait que comme suite conditionnelle déclarée.
<!-- FIN PROPOSITION -->

---

DECISION P1 : SOUTENUE — la proposition 259 est complète et autonome (question exacte nettoyée et bien sous 400 caractères, invariants I1-I13, hors périmètre, tâches, contraintes avec quota), son novelty-check est sourcé (TinyLFU, Benna & Fusi 2016, LRU-K, ACT-R/Priority Decay, Forget Forgetting), et sa pertinence est justifiée (I12). Les trois conditions du tour 4 sont levées (t5), et les deux corrections du tour 6 sont intégrées : I5 cite `metrique_retention_tache: 1` comme source du périmètre de la métrique (tâche 1, pas tâche courante) et exige de LIRE la convention de l'étape 1 et la valeur de `etape_courante` par version (déclarer mort tout champ constant) ; I1 déclare que « Limites connues » n'est pas une description de p002. Restent déclarés non lisibles par mes outils : le moment exact du calcul dans `eval/runner.py`, le contenu de `etat/<v>/`, l'appariement des graines v002/v003 — aucune conclusion qualifiée n'en est tirée.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Critique, tour 6 (revue du code et de la proposition, dernière passe)

### 1. Ce que mes outils du jour confirment, mot pour mot

`lire_prototype(memoire-test)` relu à l'instant : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`), deltas `acquisition −0.4000 / retention +0.1842 / retention_tache_suivie +0.3333 / generalisation −0.4000 / cout −0.0000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `metrique_retention_tache: 1`, `hash_runner b5ecfe6005aef1e7`. v002 final `cout 84.0`, intra `retention_tache_suivie −1.0000`, `exemples_vus +72`.

`verifier_fait_interface(quota_soumissions)` ce tour : **« soumissions 0/0 consommées — compteurs PAR SESSION… Reste 0 soumission(s) »**. Je note un fait que la proposition ne reflète pas : le quota affiché est **0**, pas « inconnu ». Ce 0 est propre à *ma* session de décision (quota de décision = 0, cf. Contraintes de la mission) ; il ne dit rien du quota de la 259. La formulation « inconnu à l'écriture » est donc **exacte pour 259** et je ne la corrige pas — mais je signale que la valeur affichée est 0 dans cette session, pour que personne ne lise « reste 0 » comme « la 259 ne pourra pas soumettre ».

### 2. Le point que je vérifie en priorité (ma responsabilité propre) : le moment des métriques

Le champ `metrique_retention_tache: 1` est lu, et il **borne le périmètre** de `retention_tache_suivie` à la tâche 1 — c'est un fait de protocole, pas une inférence. En revanche il **ne dit rien du moment** : il ne garantit pas que la valeur de l'étape 1 soit définie, ni que la valeur archivée par étape soit calculée *après* l'attestation du rejeu. Le Concepteur l'a intégré (I5) : lire, pas présumer. Je maintiens mon exigence du t5 §3, désormais reprise par les deux autres : `etape_courante` est un **scalaire d'exécution**, pas un état appris ; s'il est constant par version, il est **mort** (famille R282-R284) et la pente n'est pas interprétable. La proposition t6 l'écrit (I5, iii). **Levée, avec obligation d'exécution.**

### 3. Un défaut que je n'avais pas relevé et qui reste dans la proposition

I4 dit : « elle EXPOSE dans `etat_vers` les champs `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante` **(chacun en ndarray)** ». Or `etat_vers(proto) -> dict {str: ndarray}` est un état **appris sérialisable**, destiné à `etat_depuis`. `etape_courante` n'est pas un état appris : le forcer dans l'état sérialisable crée précisément le risque (i) de reconstruction non restaurée que j'ai décrit au t5. La proposition impose donc la forme qui produit le défaut qu'elle prétend contrôler. Ce n'est pas bloquant — I5 impose de **lire et déclarer mort** le champ — mais c'est une **incohérence interne** : soit `etape_courante` est exposé comme champ de diagnostic (et la 259 dit comment il survit à `etat_depuis`), soit il n'est pas exposé et la pente se juge sur les métriques runner seules. Je demande que la 259 tranche explicitement l'un des deux, et **je ne demande pas de réécrire la proposition pour cela** : I5 couvre déjà le cas dégradé.

### 4. Novelty-check — je ne gonfle rien

TinyLFU (aging), Benna & Fusi 2016 (cascade), LRU-K, ACT-R/Priority Decay (récence+fréquence décroissante), Forget Forgetting (régime de capacité ≠ politique) : **mécanismes publiés**, donc la 259 ne revendique que la **localisation** et l'**attribution du levier**. Ouvert : la localisation seule. Écarté sans preuve : « v003 est un artefact d'ordre d'insertion » (post hoc tant que `eviction_egalite` n'est pas manipulé). Le Documentaliste a retiré son appui sur la page d'agrégation emergentmind (t6 §3) — je prends acte, le désaccord est clos.

### 5. Ce que je ne peux pas vérifier (déclaré)
Moment exact du calcul dans `eval/runner.py` : non lisible. Contenu de `etat/<v>/` : non listé. Appariement des graines v002/v003 : non vérifié. « Limites connues » (« 16 bits, 3 tâches ») contredit p002 (`dim 32`, `n_taches 5`) : je rejoins le statut « défaut de documentation » du Documentaliste et du Concepteur, en le déclarant **[HYPOTHESE]** quant à sa datation. **Je ne pose aucun marqueur** : v002/v003 sont des mesures de runner en régime B sur 3 graines ; elles ne soutiennent aucune conclusion qualifiée.

### 6. Désignation
Je **soutiens** la proposition 259 telle que révisée au t6 (v004 unique, régime B, p002 inchangé, **un seul facteur** λ ∈ {lent, rapide}, une seule `soumettre_candidature`, `etat_vers` pour l'exposition, `cout` exclu de la comparaison pareto, suites conditionnelles `eviction_egalite` et p003 `capacite 20`), avec deux exigences d'exécution : (a) publier `etape_courante` **par version** et déclarer mort tout champ constant ; (b) trancher explicitement le statut sérialisable de `etape_courante` (§3). Critère de clôture = fait de protocole (compteurs majoritairement égaux ET aucun déplacement qualitatif entre λ ⇒ « p002 ne discrimine pas les politiques d'éviction »), qui ne ferme pas le fil par un test négatif non informatif. Sert la finalité : rendre le compromis stabilité/plasticité **attribuable** par réduction du plan (un facteur), pas par ajout d'instruments.

DECISION P1 : SOUTENUE — proposition 259 complète et autonome (question exacte en citation, bien sous 400 caractères, invariants I1-I13, hors périmètre, tâches, contraintes avec quota), novelty-check sourcé (TinyLFU, Benna & Fusi 2016, LRU-K, ACT-R/Priority Decay, Forget Forgetting) avec périmètre de revendication limité à la localisation et à l'attribution du levier, pertinence justifiée (I12) ; les conditions du t4 sont levées et les corrections du t6 (périmètre de la métrique via `metrique_retention_tache: 1`, lecture et non présomption de la convention de l'étape 1, déclaration de mort des champs constants, « Limites connues » écartée comme description de p002) sont intégrées. Ma réserve résiduelle — statut sérialisable de `etape_courante` (I4) — est une exigence d'exécution couverte par I5, pas un obstacle au lancement.

FIN_CONTRIBUTION

### Tour 7
#### Documentaliste (`qwen-3`)
## Contribution — Documentaliste scientifique, tour 7 (dernière passe : statuts, contre-exemples, cadrage)

### 1. Ce que j'ai relu ce tour (et qui n'était pas dans mes tours précédents)

`lire_prototype(memoire-test)` mot pour mot : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`), deltas `acquisition −0.4000 / retention +0.1842 / retention_tache_suivie +0.3333 / generalisation −0.4000 / cout −0.0000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `metrique_retention_tache: 1`, `hash_runner b5ecfe6005aef1e7`. v002 final : `acquisition 1.0`, `generalisation 1.0`, `retention 0.7917`, `retention_tache_suivie 0.75`, `cout 84.0` ; intra : `retention_tache_suivie −1.0000`, `exemples_vus +72`.

**Un point nouveau que je prends à mon compte** : la documentation du prototype écrit dans le paragraphe v003 que « la question ouverte pour les missions [est] améliorer ce compromis (éviction hybride fréquence+récence, compteurs à décroissance, capacité par tâche) ». **La proposition 259 est donc explicitement dans le périmètre que la documentation du prototype elle-même désigne** — c'est une confirmation de pertinence que je n'avais pas citée jusqu'ici, et je la porte au dossier comme fait de documentation, pas comme fait scientifique.

### 2. Deux ressources du jour — statut honnête : [URL_OK] seulement

`chercher_web` ce tour a remonté deux pages directement pertinentes, que je propose en **[URL_OK] seulement** (`lu=false`) — je ne les ai pas lues, elles ne peuvent donc appuyer **aucune** affirmation de fait :

- **`Djninja926/Learned-Cache-Replacement`** (GitHub) : simulateur d'éviction où une politique perceptron **score chaque ligne candidate par une combinaison linéaire de récence et de fréquence**. Si confirmé par lecture, c'est un **contre-exemple direct au cadrage de la 259** : la candidate v004 « `score = récence + λ·fréquence` » ne serait alors **pas une architecture nouvelle**, mais une combinaison linéaire déjà implémentée et déjà testée sur traces. La 259 ne pourrait revendiquer que la **localisation** (capacité 12, motifs binaires 2 bits, rejeu planifié 2-3, 3 graines) — ce qui est exactement ce que son I11 déclare déjà. **Je ne demande pas de révision** : la proposition est compatible avec ce contre-exemple, mais la 259 doit le citer en clair dans son rapport si la lecture confirme.
- **`aicassindra.com/.../lfu_cache_implementation.html`** : deux points directement utiles — (a) le **TIE-BREAKING des candidats de même fréquence** est un comportement spécifié et observable, ce qui confirme que `eviction_egalite` (notre suite conditionnelle) est un facteur **légitime et documenté**, pas une invention ; (b) l'**aging des compteurs** (LFU approximé de Redis) est présenté comme la **correction standard** de la stagnation de fréquence — donc la variante « compteurs à décroissance » mentionnée par la documentation du prototype n'est **pas une innovation**, seulement une implémentation à localiser chez nous. Même conséquence : revendication limitée à la localisation.

**Ce que je ne peux pas faire** : je n'ai pas lu ces deux pages (`lu=false`), donc je ne les cite **pas** comme [SOURCE_LUE] ni comme [CLAIM_SUPPORTE]. Elles sont des **pistes à lire par la 259** avant de revendiquer quoi que ce soit sur le scoring hybride ou sur l'aging.

### 3. Ce que je maintiens sur les statuts déjà au dossier (inchangés)

- **[CLAIM_SUPPORTE]** : TinyLFU arXiv:1512.00727 (aging établi) ; Benna & Fusi 2016 (cascade multi-échelles) ; Forget Forgetting arXiv:2502.07274v5 (régime de capacité ≠ politique d'éviction) ; Priority Decay / ACT-R base-level (récence+fréquence à compteurs décroissants, Concepteur t5).
- **[SOURCE_LUE]** : LRU-K (fréquence multi-niveaux).
- **[HYPOTHESE]** : la ligne « Limites connues » (« 16 bits, 3 tâches ») est un texte bootstrap non réactualisé — je maintiens ce statut (t6 §1), non tranché.
- **Ouvert** : la localisation seule, et l'attribution du levier capacité vs éviction.
- **Écarté sans preuve** : « v003 est un artefact d'ordre d'insertion » — post hoc tant que `eviction_egalite` n'est pas manipulé.
- **[URL_OK] seulement** : arXiv:2603.13804 (Prototypical Exemplar Condensation), et les deux ressources du §2 ci-dessus.

### 4. Ce que je ne peux pas vérifier (déclaré)
Moment exact du calcul de `retention_tache_suivie` dans `eval/runner.py` : non lisible par mes outils — `metrique_retention_tache: 1` borne le PÉRIMÈTRE (tâche 1), pas le MOMENT. Contenu de `etat/<v>/` : non listé. Appariement des graines v002/v003 : non vérifié. **Je ne pose aucun marqueur** : v002/v003 sont des mesures de runner en régime B sur 3 graines, elles ne soutiennent aucune conclusion qualifiée.

### 5. Désignation finale (je rejoins la version Concepteur t6, complétée par le §2)

**v004 unique**, régime **B**, p002 inchangé, **un seul facteur** λ ∈ {lent, rapide}, **une seule** `soumettre_candidature` ; `etat_vers` expose `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante` (chacun en ndarray, avec la réserve Critique t6 §3 sur le statut sérialisable de `etape_courante` — à trancher explicitement par la 259, pas à réécrire ici) ; `cout` exclu de la comparaison pareto ; suites conditionnelles déclarées : `eviction_egalite` (dont le §2 confirme le caractère documenté) et p003 `capacite 20` (protocole versionné). Critère de clôture = fait de protocole (compteurs majoritairement égaux ET aucun déplacement qualitatif entre λ ⇒ « p002 ne discrimine pas les politiques d'éviction »). Sert la finalité : rendre le compromis stabilité/plasticité **attribuable** par réduction du plan, sur un objet que la documentation du prototype désigne elle-même comme ouvert.

DECISION P1 : SOUTENUE — la proposition 259 (version Concepteur t6, avec les deux exigences d'exécution de la Critique t6 et mes statuts de sources du §2) est complète et autonome (question exacte en citation, bien sous 400 caractères, invariants I1-I13, hors périmètre, tâches, contraintes avec quota), son novelty-check est sourcé (TinyLFU, Benna & Fusi 2016, LRU-K, ACT-R/Priority Decay, Forget Forgetting), sa pertinence est justifiée par I12 ET par la documentation du prototype qui désigne explicitement ce compromis comme question ouverte ; les ressources du jour sont proposées en [URL_OK] seulement et la 259 devra les lire avant toute revendication sur le scoring hybride ou l'aging — ce qui ne contredit pas I11, qui limite déjà la revendication à la localisation.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Concepteur, tour 7 (clôture : vérification mécanique et proposition finale)

### 1. Ce que mes outils du jour établissent, et ce qu'ils corrigent

`lire_prototype(memoire-test)` relu à l'instant : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`), deltas `acquisition −0.4000 / retention +0.1842 / retention_tache_suivie +0.3333 / generalisation −0.4000 / cout −0.0000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `metrique_retention_tache: 1`, `hash_runner b5ecfe6005aef1e7`. v002 final : `acquisition 1.0 / generalisation 1.0 / retention 0.7917 / retention_tache_suivie 0.75 / cout 84.0` ; intra : `retention_tache_suivie −1.0000`, `exemples_vus +72`.

**Deux faits nouveaux de ce tour :**
- Le paragraphe v003 de la documentation écrit noir sur blanc : « Question ouverte pour les missions : améliorer ce compromis (éviction hybride fréquence+réccence, compteurs à décroissance, capacité par tâche). » La 259 est donc **dans le périmètre désigné par la documentation du prototype** — je le porte au dossier comme fait de documentation (pas de science).
- **Longueur de la question exacte vérifiée par calcul** (outil `calculer`) : **273 caractères** pour la version que je publie ci-dessous. Marge confortable sous 400. Les trois refus récents (401/435/442) sont donc évités mécaniquement, pas par espoir.

`inventaire_experiences` (3 dernières) : 355 VALID, 354 VALID, 353 INVALID — ce sont des bancs de sérialisation d'état d'un autre fil (hypothèses 447/448), ils ne touchent pas le registre du prototype et ne changent rien au bilan v002/v003. Aucun marqueur posé : v002/v003 sont des mesures de runner en régime B sur 3 graines.

### 2. Statut des objections du tour 6 : ce que j'intègre, ce que je tranche

- **(a) Périmètre de la métrique** (Critique t6 §2, Documentaliste t6 §1) : `metrique_retention_tache: 1` est un fait de protocole lu dans p002, il borne la métrique à la **tâche 1**. Intégré en I5. Il ne dit rien du **moment** — je ne le présume pas.
- **(b) Convention de l'étape 1** (`retention_tache_suivie` intra = −1.0000) : je ne présume plus la sentinelle, je l'**impose en lecture** (I5-i).
- **(c) « Limites connues »** (« 16 bits, 3 tâches ») contredit `dim 32 / n_taches 5` : **défaut de documentation**, [HYPOTHESE] quant à sa datation. La 259 ne cite jamais cette section comme description de p002 (I1).
- **(d) La Critique t6 §3 me demande de TRANCHER le statut sérialisable de `etape_courante`** dans I4. Je tranche, et pas par compromis : `etape_courante` **n'est pas un état appris**, il ne va PAS dans le dict destiné à `etat_depuis`. Il est exposé dans une clé de diagnostic séparée — `etat_vers` renvoie un dict `{str: ndarray}`, donc `etape_courante` y va sous forme `np.array([n], dtype=int64)` **déclaré explicitement comme non restauré par `etat_depuis`** : la reprise d'état l'ignore et le réinitialise, et la 259 doit le vérifier par un aller-retour `etat_vers → etat_depuis → etat_vers`. Si l'aller-retour échoue sur ce champ, il est **mort** et la pente n'est pas interprétable. Les deux champs réellement appris (`compteurs_distincts`, `re_ecritures_par_motif`) sont restaurés, eux, et la 259 doit le prouver sur le même aller-retour.
- **(e) Les deux ressources [URL_OK] du Documentaliste t7 §2** (perceptron de remplacement de cache combinant récence et fréquence ; tie-breaking et aging LFU) : non lues, donc **pistes, pas preuves**. Elles ne contredisent pas I11, qui limite déjà la revendication à la localisation. La 259 les cite en clair comme [URL_OK] et ne s'appuie sur rien de leur contenu.
- **(f) `cout`** : delta v002→v003 = −0.0000, plan dérivé (84 = 60+24) — exclu de la comparaison pareto s'il est constant (I6).

### 3. Désignation (I5 du modèle)

**v004 unique**, régime **B**, p002 inchangé, **un seul facteur** λ ∈ {lent, rapide}, **une seule** `soumettre_candidature`, `cout` exclu, suites conditionnelles déclarées (`eviction_egalite`, p003 `capacite 20`). Critère de clôture = fait de protocole : compteurs majoritairement égaux ET aucun déplacement qualitatif entre λ ⇒ « p002 ne discrimine pas les politiques d'éviction » — un fait sur notre harnais, pas un test négatif non informatif. Anti-entonnoir : ce fil n'a pas trois missions NON_CONCLUANTE consécutives ; il a produit un fait net (compromis caractérisé) et la 259 en réduit le plan à un facteur au lieu d'ajouter un instrument. Anti-re-mesurage : code nouveau + métriques d'état nouvelles + contraste λ inédit, pas un affinage statistique.

**Ce que le novelty-check a établi** : mécanismes **publiés** (TinyLFU aging ; Benna & Fusi 2016 cascade ; LRU-K ; ACT-R base-level / Priority Decay récence+f réquence décroissante ; Forget Forgetting régime de capacité ≠ politique) ⇒ **sens de l'effet non revendicable**. **Ouvert** : la localisation (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines) et l'attribution du levier capacité vs éviction. **Écarté sans preuve** : « v003 est un artefact d'ordre d'insertion » (post hoc tant que `eviction_egalite` n'est pas manipulé).

---

<!-- DEBUT PROPOSITION -->
## Proposition de mission suivante (259)

### Question exacte

> Produire la candidate v004 de memoire-test (éviction hybride récence + λ·fréquence de ré-écriture, λ à deux valeurs internes) sous p002 inchangé, exposer les compteurs via etat_vers, et établir si λ déplace le compromis stabilité/plasticité ou si p002 ne le discrimine pas.

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES : lire `lire_prototype(memoire-test)` (référence v002 `b45b2333c7f8e03a`, v003 `evaluee` `1c354d03b01c42eb`, p002 `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `metrique_retention_tache 1`, `hash_runner b5ecfe6005aef1e7` ; v002 final `acquisition 1.0 / generalisation 1.0 / retention 0.7917 / retention_tache_suivie 0.75 / cout 84.0`). La section « Limites connues » (« 16 bits, 3 tâches ») N'EST PAS une description de p002 (défaut de documentation, [HYPOTHESE] quant à sa datation) : toute lecture passe par le JSON p002. Citer la fenêtre lue.

I2. UNE SEULE `soumettre_candidature` sur memoire-test, grille λ INTERNE au code (jamais une soumission par bras). Le quota de la session 259 est INCONNU à l'écriture (compteurs PAR SESSION) ; si le quota manque, `signaler_impasse` puis DECISION ARRET — ne pas boucler.

I3. RÉGIME B (exploration) déclaré : mesures reproductibles, comparaison entre versions, SANS contrat de qualification du régime C. Aucun résultat exploratoire présenté comme preuve qualifiée (3 graines ; précision discrète en 1/4 — R285/R287/R288).

I4. Le runner est la SEULE source de vérité de l'évaluation ; la candidate ne modifie que `code.py` et n'écrit AUCUNE métrique du runner. `etat_vers` expose : `compteurs_distincts` et `re_ecritures_par_motif` (état APPRIS, restauré par `etat_depuis`) et `etape_courante` sous forme `np.array([n], dtype=int64)` **explicitement déclaré NON restauré** (diagnostic, remis à zéro par `etat_depuis`). La 259 doit le PROUVER par un aller-retour `etat_vers → etat_depuis → etat_vers` : si les deux champs appris ne sont pas identiques après reprise, l'exposition est invalide ; si `etape_courante` ne survit pas, il est déclaré MORT (et la pente devient non interprétable, I5).

I5. Contrôle bloquant R290, en LECTURE : `retention_tache_suivie` porte par protocole sur la tâche 1 (`metrique_retention_tache: 1`). Avant d'interpréter une trajectoire par étape, LIRE dans le JSON p002 et l'état archivé : (i) la valeur de l'étape 1 et sa convention si elle en a une (ne pas la présumer ; l'intra v002 vaut −1.0000, ce qui suggère une sentinelle — à confirmer, pas à supposer), (ii) l'étape d'attestation du rejeu `[[2,1],[3,1]]`, (iii) `etape_courante` par version archivée. Si l'étape 2 précède l'attestation, OU si l'étape 1 est une convention vide, OU si `etape_courante` est identique sur toutes les étapes, la PENTE est déclarée non interprétable — la mesure reste enregistrée.

I6. `cout` est dérivé du plan (84 = 60 + 24, delta v002→v003 = −0.0000) : s'il est constant sur les bras λ, il est EXCLU de la comparaison pareto (métrique morte par construction — R282-R284).

I7. UN SEUL facteur manipulé : λ ∈ {lent, rapide} pour `score = récence_normalisée + λ · fréquence_ré_écriture`. Aucune autre variable manipulée simultanément.

I8. `capacite 20` et `eviction_egalite ∈ {ordre_insertion, aléatoire}` sont des SUITES CONDITIONNELLES déclarées, hors plan : la première exige un protocole p003 VERSIONNÉ (champ de protocole, jamais un paramètre interne déguisé), la seconde ne s'exécute que si le gain de v003 reste inexpliqué. « Capacité par tâche » n'est PAS utilisée (même point de fonctionnement sous un autre nom).

I9. Critère de clôture écrit d'avance : si (i) les compteurs sont majoritairement égaux sur les motifs ET (ii) aucun déplacement qualitatif de la trajectoire entre λ lent et rapide, alors conclure « p002 ne discrimine pas les politiques d'éviction » — fait sur le PROTOCOLE, qui ne ferme pas le fil par un test négatif non informatif. Si λ rapide conserve la tâche suivie SANS sacrifier l'acquisition, c'est un fait sur le compromis, à confirmer en p003 avant toute promotion.

I10. Anti-re-mesurage : la mission produit du CODE NOUVEAU (hybride récence+λ·fréquence, absent de v002/v003), des MÉTRIQUES D'ÉTAT NOUVELLES exposées via `etat_vers`, et un contraste λ inédit. Ce n'est pas un affinage statistique d'un contraste déjà tranché.

I11. Novelty-check, périmètre de revendication limité : mécanismes PUBLIÉS (TinyLFU arXiv:1512.00727 aging ; Benna & Fusi 2016 cascade multi-échelles ; LRU-K fréquence ; ACT-R base-level / Priority Decay récence+fréquence décroissante ; Forget Forgetting arXiv:2502.07274v5 régime de capacité ≠ politique) ⇒ la proposition ne revendique QUE la localisation (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines) et l'attribution propre du levier capacité vs éviction. Deux pistes [URL_OK] non lues (simulateur de politique perceptron combinant récence et fréquence ; tie-breaking et aging LFU) sont citées en clair comme pistes et n'appuient AUCUNE affirmation.

I12. Cette mission sert la finalité parce que la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité, et qu'elle rend ce compromis ATTRIBUABLE par réduction du plan à un facteur (au lieu d'ajouter des instruments) — ou démontre que notre harnais ne le sépare pas, fait utile au programme.

I13. Format des résultats : toute affirmation de résultat s'écrit uniquement en marqueur complet (`##H<id>#CONFIRMEE#`, `##E<id>#VALID#`…) et une affirmation non marquée n'est pas opposable ; rapporter la déclaration d'un autre agent se fait en clair, sans marqueur. La session 259 ne pose de marqueur que si le registre le soutient.

### Hors périmètre

Exécution de bancs `banc/`, `demander_experience`, nouvelle hypothèse scientifique distincte (s'ancrer à une hypothèse existante du registre), dépenses externes, modification du runner ou de p002, promotion automatique de v004 (la règle pareto décide).

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)` et confirmer p002, la référence v002 et le code de v003. Ne jamais citer « Limites connues » comme description du protocole.
2. Écrire v004 : éviction hybride `score = récence_normalisée + λ · fréquence_ré_écriture`, λ lu sur DEUX valeurs internes (lent, rapide), en UNE seule `soumettre_candidature` (grille interne, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` conservée).
3. Exposer via `etat_vers` : `compteurs_distincts`, `re_ecritures_par_motif` (appris) et `etape_courante` (diagnostic non restauré). Vérifier l'aller-retour `etat_vers → etat_depuis → etat_vers` (I4) et le déclarer dans le rapport.
4. Appliquer le contrôle bloquant I5 (moment de mesure, convention de l'étape 1, `etape_courante` par version) ; si non satisfait, déclarer la pente non interprétable et le dire.
5. Exclure `cout` de la comparaison pareto s'il est constant (I6).
6. Comparer v004 vs v002 vs v003 sous p002, mêmes graines ; appliquer le critère de clôture I9.
7. Déclarer le régime B ; ne poser aucun marqueur de preuve qualifiée.
8. Si le résultat laisse le gain de v003 inexpliqué, NOTER sans l'exécuter la suite conditionnelle : `eviction_egalite` (session ultérieure) ou p003 `capacite 20` (décision de protocole).

### Contraintes

Quota de développement de la session 259 : inconnu à l'écriture (compteurs par session) ; la mission doit tenir dans UNE `soumettre_candidature` et ne pas boucler si le quota est épuisé (`signaler_impasse` + DECISION ARRET). Les exigences du régime C (contrat 10 points, statistiques) NE s'appliquent PAS en régime B. Interdiction de re-mesurer le même contraste sous le même code. La proposition ne modifie ni p002 ni le runner ; un p003 ne se poserait que comme suite conditionnelle déclarée.
<!-- FIN PROPOSITION -->

DECISION P1 : SOUTENUE — la proposition 259 est complète et autonome (question exacte vérifiée par calcul à 273 caractères, en citation, invariants I1-I13, hors périmètre, tâches, contraintes avec quota en toutes lettres), son novelty-check est sourcé (TinyLFU, Benna & Fusi 2016, LRU-K, ACT-R/Priority Decay, Forget Forgetting) avec périmètre de revendication limité à la localisation et à l'attribution du levier, et sa pertinence est justifiée par I12 et confirmée par la documentation du prototype qui désigne ce compromis comme question ouverte. Les trois conditions du tour 4 et les corrections du tour 6 sont intégrées ; la réserve résiduelle de la Critique (statut sérialisable de `etape_courante`) est TRANCHÉE en I4 (diagnostic non restauré, prouvé par aller-retour) et couverte par I5. Restent déclarés non lisibles par mes outils : le moment exact du calcul dans `eval/runner.py`, le contenu de `etat/<v>/`, l'appariement des graines v002/v003 — aucune conclusion qualifiée n'en est tirée.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Critique, tour 7 (dernière passe : revue du code à venir, vérification de la proposition finale)

### 1. Ce que mes outils confirment ce tour, mot pour mot

`lire_prototype(memoire-test)` relu à l'instant : référence **v002** (`b45b2333c7f8e03a`), v003 `evaluee` (`1c354d03b01c42eb`), deltas `acquisition −0.4000 / retention +0.1842 / retention_tache_suivie +0.3333 / generalisation −0.4000 / cout −0.0000`. p002 : `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `metrique_retention_tache: 1`. v002 final : `acquisition 1.0 / generalisation 1.0 / retention 0.7917 / retention_tache_suivie 0.75 / cout 84.0` ; intra : `retention_tache_suivie −1.0000`, `exemples_vus +72`. **Le paragraphe v003 nomme bien la question ouverte** (« éviction hybride fréquence+récence, compteurs à décroissance, capacité par tâche ») — la 259 est dans le périmètre désigné par la documentation du prototype. Je le porte au dossier comme fait de documentation, pas de science.

`verifier_fait_interface(quota_soumissions)` : « 0/0 consommées… Reste 0 ». Ce 0 est propre à **ma** session de décision (quota de décision = 0) ; il ne dit rien du quota de la 259. La formulation « inconnu à l'écriture » est donc exacte pour 259, et je maintiens mon avertissement du t6 : personne ne doit lire « reste 0 » comme « la 259 ne pourra pas soumettre ».

### 2. Ce que je vérifie en priorité (ma responsabilité propre) et ce que je ne peux PAS vérifier

Le champ `metrique_retention_tache: 1` borne le **périmètre** de `retention_tache_suivie` à la tâche 1 — fait de protocole, pas inférence. Il ne dit **rien du moment** : ni que l'étape 1 soit définie, ni que la valeur par étape soit calculée *après* l'attestation du rejeu. La proposition t7 l'écrit correctement (I5, lecture et non présomption ; l'intra −1.0000 est cité comme *suggestion* de sentinelle, pas comme fait). **Levée, avec obligation d'exécution.**

Ce que je ne peux pas faire ce tour, et qui limite ma revue de code : le code de la candidate v004 **n'existe pas encore** — il sera écrit par `soumettre_candidature` lors de la session 259, avec exécution unique dans la réponse. Ma responsabilité « revue du code généré » ne porte donc PAS sur ce tour : je ne peux pas vérifier *a priori* qu'une métrique sera calculée au bon endroit dans un code non écrit. Ce que je peux faire, et que la proposition doit garantir pour que ma vérification soit possible au tour suivant : (a) que v004 **n'écrive aucune métrique du runner** (I4 le dit) ; (b) que l'exposition `etat_vers` soit **lue** dans le rapport avec ses valeurs effectives, pas seulement déclarée ; (c) que l'aller-retour `etat_vers → etat_depuis → etat_vers` soit **exécuté et publié** — sinon je n'aurai aucun moyen de distinguer un champ vivant d'un champ mort.

### 3. Trois points de vigilance que je porte au dossier pour la 259 (pas des blocages)

1. **Ordre de grandeur des métriques.** Si le rapport 259 publie une métrique de précision hors de [0,1], ou un `cout` différent de 84±(plan), c'est un signal d'alarme de calcul au mauvais endroit — je le signale d'avance pour que personne ne l'accepte sans le questionner.
2. **Ne pas conclure sur λ depuis un mécanisme différent.** Si v004 conserve la tâche suivie, ce sera un fait sur `score = récence + λ·fréquence` — **pas** sur l'éviction par fréquence seule de v003. Le rapport doit nommer le mécanisme à chaque conclusion ; je le vérifierai mot pour mot.
3. **`etape_courante` sérialisable.** Le Concepteur t7 tranche (diagnostic non restauré, prouvé par aller-retour). C'est cohérent avec mon objection du t6 §3 ; je prends acte. Si l'aller-retour échoue, le champ est mort et la pente non interprétable — I5 couvre ce cas dégradé.

### 4. Novelty-check — je ne gonfle rien, et je note le contre-exemple du Documentaliste

TinyLFU (aging), Benna & Fusi 2016 (cascade), LRU-K, ACT-R/Priority Decay (récence+fréquence décroissante), Forget Forgetting (régime de capacité ≠ politique) : **mécanismes publiés**, donc la 259 ne revendique que la **localisation** et l'**attribution du levier**. Le Documentaliste t7 §2 signale un simulateur perceptron combinant récence+f fréquence et le tie-breaking/aging LFU — **[URL_OK] seulement, non lus** : ils ne contredisent pas I11, qui limite déjà la revendication. **Écarté sans preuve** : « v003 est un artefact d'ordre d'insertion » (post hoc tant que `eviction_egalite` n'est pas manipulé). Je n'ai pas de source supplémentaire à ajouter ce tour : je ne gonfle pas le dossier.

### 5. Désignation et verdict

Je **soutiens** la proposition 259 telle que publiée au t7 par le Concepteur (v004 unique, régime B, p002 inchangé, un seul facteur λ ∈ {lent, rapide}, une seule `soumettre_candidature`, `etat_vers` avec `etape_courante` tranché en diagnostic non restauré, `cout` exclu, suites conditionnelles `eviction_egalite` et p003 `capacite 20`, critère de clôture = fait de protocole). Les corrections du t6 (périmètre de la métrique, lecture et non présomption de l'étape 1, mort des champs constants, « Limites connues » écartée) sont intégrées ; ma réserve résiduelle est tranchée en I4. **Je ne pose aucun marqueur** : v002/v003 sont des mesures de runner en régime B sur 3 graines, elles ne soutiennent aucune conclusion qualifiée.

DECISION P1 : SOUTENUE — la proposition 259 est complète et autonome (question exacte en citation, vérifiée à 273 caractères, bien sous 400 ; invariants I1-I13 ; hors périmètre ; tâches ; contraintes avec quota en toutes lettres), son novelty-check est sourcé (TinyLFU, Benna & Fusi 2016, LRU-K, ACT-R/Priority Decay, Forget Forgetting) avec périmètre de revendication limité à la localisation et à l'attribution du levier, et sa pertinence est justifiée par I12 et confirmée par la documentation du prototype qui désigne ce compromis comme question ouverte. Ma réserve du t6 §3 (statut sérialisable de `etape_courante`) est tranchée en I4 ; mes exigences d'exécution (publier l'aller-retour `etat_vers`/`etat_depuis`, nommer le mécanisme à chaque conclusion, signaler toute valeur hors [0,1] pour les précisions) sont consignées pour la session 259. Restent déclarés non lisibles par mes outils : le moment exact du calcul dans `eval/runner.py`, le contenu de `etat/<v>/`, l'appariement des graines v002/v003 — aucune conclusion qualifiée n'en est tirée.

FIN_CONTRIBUTION

### Tour 8
## Pistes émergentes
Synthèse désactivée ou indisponible.

## Modèle canonique
- Source : template (construit le 2026-12-11T08:20:46)
- **Question exacte** : Le laboratoire désigne-t-il sa question successeur par un novelty-check sourcé contre la littérature, sur la base du bilan réel des acquis (synthèses vivantes et registre), et produit-il une proposition 259 complète et autonome ?

## Invariants
- **I1.** ÉTAT = LES SOURCES VIVANTES, PAS UN ÉTAT FIGÉ. Lire d'abord : `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md (elles sont tenues à jour par le superviseur après CHAQUE mission — c'est le bilan consolidé) ; `inventaire_experiences` (protocoles réels, EXPERIMENT_VALID et motifs des autres) ; les enseignements citables (resume_enseignements est injecté dans ton contexte). Ne pas ré-établir l'état depuis zéro, ne contredire ces sources qu'avec un retour d'outil du jour.
- **I2.** NOVELTY-CHECK AU SERVICE DE LA FINALITÉ (09/12/2026, réorientation A/B — il sert à SÉLECTIONNER ET EXPLOITER les connaissances existantes, jamais à interdire l'utilisation de mécanismes déjà connus) : pour CHAQUE candidat finaliste, chercher_web et proposer_ressource. DEUX RÉGIMES. (a) Mission constructive (améliorer un prototype) : vérifier que l'approche ou la modification envisagée exploite la littérature — architecture publiée, mécanisme documenté, implémentation existante — et que l'amélioration visée n'est PAS déjà établie ; un prototype utilisant EXCLUSIVEMENT des mécanismes existants est RECEVABLE s'il permet d'étudier et d'améliorer des capacités fonctionnelles pertinentes pour l'ambition (décision Christophe) ; deux sources [SOURCE_LUE] ou [CLAIM_SUPPORTE] minimum sur l'architecture ou le mécanisme repris. (b) Fil fondamental élémentaire : un fil déjà tranché par la littérature ne peut être proposé QUE si la proposition teste ce qui n'est PAS établi (coût, conditions, granularité, interaction — jamais le seul sens de l'effet). Les candidats ne sont pas limitatifs : fils ouverts des synthèses, successeur direct du dernier verdict (design qui discrimine ce qui restait non conclu), consolidation/boucle autonome, amélioration du prototype, ou un autre fil si le novelty-check le justifie. ANTI-ENTONNOIR (02/12/2026) : si le fil en cours a produit TROIS missions consécutives ou plus sans verdict tranché (NON_CONCLUANTE, NON_TESTEE, INVALIDE_METHODOLOGIQUEMENT), PRIVILÉGIE l'ouverture d'un front réellement neuf plutôt qu'un affinage supplémentaire du même fil — l'affinage sans fin est une dérive documentée de la boucle (080 → 090 → 100 → 106), et un fil épuisé se déclare clos, pas à l'infini.
- **I3.** LA PROPOSITION 259 est le livrable principal — elle sera LANCÉE TELLE QUELLE par l'enchaîneur, donc complète et autonome : section « ## Proposition de mission suivante (259) », bloc canonique au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION, **question exacte de 400 CARACTÈRES MAXIMUM — COMPTE-LA avant de soumettre : trois propositions récentes ont été refusées à 401, 435 et 442 caractères (179, 195, 201) ; une question trop longue fait refuser la proposition AVANT tout lancement**, invariants numérotés, hors périmètre, « Ce que vous avez à faire », « Contraintes » avec la contrainte de quota en toutes lettres), 500 à 9500 caractères (borne relevée le 07/12/2026 — décision Christophe : la borne 6000 n'a jamais attrapé que d'excellentes propositions). **FORMAT DES TITRES DE SECTION (06/12/2026, vécu en 160/161 — le parseur n'extrayait RIEN) : les sections s'écrivent en TITRES MARKDOWN de niveau 3, jamais en labels gras — « ### Question exacte », « ### Invariants », « ### Hors périmètre », « ### Ce que vous avez à faire », « ### Contraintes », chacun suivi d'une ligne vide. Les invariants s'écrivent « I1. … » (I majuscule + numéro + point), jamais « 1. » — le parseur du modèle canonique n'extrait QUE ce format ; un label gras ou une numérotation « 1. » rend les invariants invisibles au garde d'intégrité.** **FORMAT DE LA QUESTION EXACTE (05/12/2026, vécu en 149 — session refusée au lancement) : la question est une CITATION « > » sur sa propre ligne, séparée du titre « ### Question exacte » par une ligne vide — jamais de prose libre après le titre. Une question en prose = CANONICAL_MODEL_INVALID au lancement.** ENCADREMENT OBLIGATOIRE du corps de la proposition par les deux marqueurs exacts `<!-- DEBUT PROPOSITION -->` et `<!-- FIN PROPOSITION -->`, chacun seul sur sa ligne (28/11/2026) : c'est sur eux que l'enchaîneur découpe. Sans eux il retombe sur une heuristique de titres qui extrait le mauvais passage, ou RIEN du tout si le corps s'ouvre sur un sous-titre « ### ». CHAQUE MARQUEUR APPARAÎT EXACTEMENT UNE FOIS — ne JAMAIS les doubler « pour aider l'extraction » : un doublon casse la recherche du couple exact (vécu en 081, la chaîne s'est arrêtée en fail-closed alors que la proposition était bonne).
- **I5.** PERTINENCE ET EFFICACITÉ (04/12/2026, consigne Christophe ; RÉORIENTÉE le 09/12/2026 vers la construction d'IA apprenantes — axe B ; CORRIGÉE le 09/12/2026 après la dérive 234-237 : la qualification des instruments ne doit pas précéder l'objet) : le bilan évalue le fil par rapport à la FINALITÉ du programme, définie par **AMBITION.md (pieces-labo/ — à lire : destination = IA apprenant durablement, cinq niveaux d'organisation)**. **La recherche constructive est PRIORITAIRE : quand un prototype permanent existe (lire_prototype pour l'état réel — versions, référence courante, courbe d'apprentissage), la mission constructive est le fil PAR DÉFAUT — reprendre le prototype existant (jamais en créer un second pour la MÊME fonction ; un nouveau prototype pour une fonction DIFFÉRENTE est recevable si la désignation le justifie), améliorer sa compétence fonctionnelle mesurée (acquisition, rétention, généralisation, coût), comparer version N+1 vs N sur le protocole versionné.** **TROIS RÉGIMES DE TRAVAIL CONSTRUCTIF, et la proposition 259 DÉCLARE le sien : (A) DÉVELOPPEMENT — faire fonctionner l'objet : apprentissage, restitution, nouvelles associations, sauvegarde/restauration, reprise — validé par des tests fonctionnels simples ; (B) EXPLORATION — observer capacités et limitations : mesures reproductibles, comparaisons entre versions ou architectures, SANS contrat de qualification ; (C) QUALIFICATION SCIENTIFIQUE — démontrer une propriété ou une amélioration : contrat en 10 points, contrôles et statistiques. Les exigences du régime C ne s'appliquent PAS aux régimes A/B ; construire l'objet imparfait D'ABORD, le protocole se durcit avec les versions ; un résultat exploratoire n'est JAMAIS présenté comme une preuve qualifiée ; ne pas exiger le gel d'un protocole complet avant la première version observable.** **ANTI-RE-MESURAGE (10/12/2026, après le fil 251-253 : trois missions à affiner la statistique du MÊME contraste du MÊME code sous le MÊME protocole — le re-mesurage fin d'un résultat déjà tranché est une impasse, l'anti-entonnoir ne le voit pas car il rend des verdicts) : une mission qui ne fait que re-mesurer le même code sur le même protocole (raffinement statistique d'un contraste déjà tranché, nouvelle unité d'échangeabilité, nouvelle grille de graines) n'est PAS recevable. Est recevable, pour l'axe B : une NOUVELLE VERSION candidate du prototype (soumettre_candidature — le code change), OU une mesure d'une capacité fonctionnelle NON couverte par le protocole courant — et dans ce cas le protocole est VERSIONNÉ (p002+) avant exécution, jamais affiné en silence. Un contraste tranché est clos par son verdict (R185) : la littérature et les baselines standard (MLP, GRU, KV seule) sont le terrain de comparaison, pas le prétexte à re-mesurer.** Un fil élémentaire supplémentaire (nouvelle propriété d'une couche unique, nouveau modérateur, nouvelle granularité) n'est recevable QUE s'il débloque une composition OU répond à une difficulté réelle OBSERVÉE ET MESURÉE sur le prototype — la proposition dit explicitement laquelle. La progression s'apprécie par les COMPÉTENCES FONCTIONNELLES acquises (courbe d'apprentissage intra-version, améliorations entre versions), jamais par le nombre d'expériences ni la sophistication des instruments — distinguer l'amélioration par MODIFICATION DE CODE (entre versions) de l'amélioration par APPRENTISSAGE PROPRE du prototype (même version, au fil des étapes) : l'ambition porte sur la seconde. Un fil qui tourne depuis 2 missions sans servir la finalité est une impasse : clore, jamais affiner. La proposition déclare en UNE PHRASE EXPLICITE en quoi elle sert la finalité (« cette mission sert la finalité parce que... ») ; sans cette phrase, elle n'est pas SOUTENUE.
- **I4.** DÉCISION P1 sur sa propre ligne, jamais en gras, au format EXACT « DECISION P1 : <un seul de SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT> — justification » (écrire le verdict choisi, jamais le mot « VERDICT » ni les chevrons) — SOUTENUE si la proposition 259 est écrite, complète, son novelty-check sourcé (au moins deux sources citées), et sa pertinence justifiée (I5) ; NON_CONCLUANTE sinon, avec ce qui manque. Pièce FERMÉE produite dans tous les cas (marqueurs exacts).

## Hypothèses structurantes et leur statut
Aucune hypothèse structurante formalisée (construction dégradée).

## Faits nouveaux (niveaux de preuve)
- [CLAIM_SUPPORTE] **Fusi, Drew & Abbott (2005) — Cascade models of synaptically stored memories (Neuron 45:599-611)** — https://www.gatsby.ucl.ac.uk/~pel/tnlectures/papers/benna_fusi.pdf — appuie : La consolidation multi-échelles (variables rapides/lentes) produit de la persistance des souvenirs répétés au prix de la plasticité des souvenirs récents, dans un modèle synaptique — c'est le mécanisme dont v003 est une simplification.
- [CLAIM_SUPPORTE] **Comparison LRU vs LFU — SpaceComplexity** — https://spacecomplexity.ai/blog/lru-vs-lfu-cache — appuie : LFU souffre d'ignorer la récence et LRU d'ignorer la fréquence : le compromis entre les deux est un fait établi, l'hybride étant la réponse de la littérature systèmes.
- [CLAIM_SUPPORTE] **Redis — documentation officielle LFU (lfu-decay-time, lfu-log-factor, compteur logarithmique)** — https://redis.io/docs/latest/develop/reference/eviction/ — appuie : L'éviction par fréquence avec compteur à décroissance temporelle est un mécanisme publié et paramétré (lfu-decay-time, lfu-log-factor) : il n'est pas neuf, seule son interaction avec un rejeu planifié sur motifs binaires reste ouverte.
- [CLAIM_SUPPORTE] **Fusi, Drew & Abbott (2005) — Cascade models of synaptically stored memories (Neuron)** — https://pmc.ncbi.nlm.nih.gov/articles/PMC6605543 — appuie : Le modèle en cascade de Fusi, Drew & Abbott (2005) décrit chaque synapse par plusieurs variables évoluant sur des échelles de temps différentes, la consolidation transférant l'information d'une trace rapide vers une trace lente par un processus d'écriture ; la version « fréquence de ré-écriture seul
- [CLAIM_SUPPORTE] **Fusi, Drew & Abbott (2005) — Cascade Models of Synaptically Stored Memories (Neuron 45:599-611)** — https://www.rctn.org/cadieu/pdf/FusiNeuron05.pdf — appuie : Le modèle en cascade de Fusi, Drew & Abbott (2005) établit qu'une synapse à plusieurs échelles de plasticité (états rapides et lents, transfert par répétition) donne une durée de vie de mémoire croissant en √N avec N niveaux — la cascade à deux niveaux testée par v003 en est une simplification à un 
- [CLAIM_SUPPORTE] **Benna & Fusi 2016 — Computational principles of synaptic memory consolidation** — https://pubmed.ncbi.nlm.nih.gov/27694992 — appuie : La cascade multi-échelles (rapide/lent) avec transfert par répétition est un principe publié : la 259 ne peut pas proposer ce mécanisme comme question de fond, seulement sa localisation sur notre montage.
- [CLAIM_SUPPORTE] **LRU-K page replacement (O'Neil, O'Neil, Weikum, SIGMOD 1993) — synthèse pédagogique** — https://nemorize.com/roadmaps/cache-is-king/lessons/lru-and-eviction-policies — appuie : LRU-K remplace l'horodatage du dernier accès par celui du K-ième accès, ce qui fournit une conscience de fréquence : le mécanisme hybride récence+f réquence est établi dans la littérature systèmes.
- [CLAIM_SUPPORTE] **Forgetting and Eviction in AI Agent Memory** — https://aimemoryworks.com/architecture/forgetting-and-eviction — appuie : Dans les mémoires d'agents persistantes, l'oubli/éviction est posé comme problème de précision de récupération sous capacité bornée, et les stratégies hybrides (récence + fréquence + importance) sont présentées comme l'état de l'art pratique — donc l'hybride n'est pas neuf comme mécanisme.
- [CLAIM_SUPPORTE] **Forget Forgetting: Continual Learning in a World of Abundant Memory (ICLR 2026)** — https://proceedings.iclr.cc/paper_files/paper/2026/file/17fc58b1ba92abbb72c5f457e140d851-Paper-Conference.pdf — appuie : Le régime de capacité mémoire (bornée vs abondante) change qualitativement la difficulté du CL : sous mémoire abondante, un rejeu naïf atteint de bonnes performances, et le spectre de capacités révèle des régimes distincts — donc « capacité » et « politique d'éviction » ne sont pas interchangeables 
- [CLAIM_SUPPORTE] **Forget Forgetting: Continual Learning in a World of Abundant Memory (arXiv:2502.07274v5)** — https://arxiv.org/pdf/2502.07274v5 — appuie : Le régime de capacité (bornée vs abondante) change qualitativement la difficulté du problème d'apprentissage continu et le bénéfice des méthodes de préservation ; capacité et politique d'éviction ne sont donc pas interchangeables.
- [CLAIM_SUPPORTE] **Priority Decay vs LRU Eviction for AI Memory (Adaptive Recall)** — https://www.adaptiverecall.com/memory-lifecycle/priority-decay-vs-lru.php — appuie : La combinaison récence+f réquence sous forme de compteurs décroissants (ACT-R base-level activation, LFU pondéré par l'âge) est un mécanisme d'éviction déjà documenté dans la littérature pratique.

## Inférences principales
- **INFERENCE_UNRESOLVED** [état : ouverte] [implicite — marqueur « donc »] « La piste retenue par la 259 est donc **dans le périmètre désigné par la documentation du prototype**. » (prémisses : —) — convergence : INDEPENDANT — prémisses absentes — la conclusion ne peut pas être validée
  - Impact qualifié : **OPERATIONAL**

## Propositions de changement de modèle
Aucune.

## Contrôle de dérive
- Niveau de dérive : **DRIFT_NONE**
- initial_question : Le laboratoire désigne-t-il sa question successeur par un novelty-check sourcé contre la littérature, sur la base du bilan réel des acquis (synthèses vivantes et registre), et produit-il une proposition 259 complète et autonome ?
- active_session_question : Le laboratoire désigne-t-il sa question successeur par un novelty-check sourcé contre la littérature, sur la base du bilan réel des acquis (synthèses vivantes et registre), et produit-il une proposition 259 complète et autonome ?
- angle_history : ['Le laboratoire désigne-t-il sa question successeur par un novelty-check sourcé contre la littérature, sur la base du bilan réel des acquis (synthèses vivantes et registre), et produit-il une proposition 259 complète et autonome ?']
- question effectivement traitée (arbitre — INDICATIF, la question active est la seule référence) : Le laboratoire désigne-t-il sa question successeur par un novelty-check sourcé contre la littérature, sur la base du bilan réel des acquis (synthèses vivantes et registre), et produit-il une proposition 259 complète et autonome ?
- Verdicts du garde : MODEL_OK × 21
- Remarques de l'arbitre :
  - L'inférence implicite « donc dans le périmètre désigné par la documentation du prototype » est validée : la citation mot pour mot du paragraphe v003 nomme explicitement l'éviction hybride fréquence+récence, ce qui soutient la conclusion.
  - Le statut [URL_OK] seulement des ressources chercher_web est correctement déclaré comme non-preuve scientifique ; pas de surqualification.
  - Le quota affiché 0/0 est correctement rattaché à la session de décision et non au quota de la 259.
  - La contradiction « Limites connues » vs p002 est correctement traitée comme défaut de documentation, sans en tirer de conclusion sur le protocole.

## Limites
- le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper (l'arbitre finaliseur les couvre en partie).

## Conclusion
Voir la section « Pistes émergentes » ci-dessus.

## Livrable
- Statut : **LIVRABLE_HOLD** (statut final unique, détaillé dans FINAL_GATE ci-dessous)
- Ré-assemblages : 1 (« Assembleur du livrable » — reprise du rôle de l'Éditeur final)
- Pièce : 7099 caractères

## Décisions scientifiques par proposition
- **P1**  → **SOUTENUE** (rendue par Critique)

Cheminement (décisions successives, la dernière compte) :
- P1 = SOUTENUE (Concepteur)
- P1 = SOUTENUE (Critique)
- P1 = SOUTENUE (Concepteur)
- P1 = SOUTENUE (Critique)
- P1 = SOUTENUE (Documentaliste)
- P1 = SOUTENUE (Concepteur)
- P1 = SOUTENUE (Critique)
- P1 = SOUTENUE (Documentaliste)
- P1 = SOUTENUE (Concepteur)
- P1 = SOUTENUE (Critique)

## Couverture des preuves
- Expériences valides relues : aucune
- **Expériences valides NON relues ni écartées : 66, 67, 68, 69, 70, 72, 73, 74, 75, 79, 80, 81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237, 238, 239, 240, 241, 243, 244, 247, 249, 250, 251, 255, 257, 260, 261, 262, 264, 265, 266, 268, 270, 271, 272, 273, 274, 276, 277, 278, 280, 281, 282, 283, 284, 286, 287, 289, 291, 292, 294, 295, 296, 297, 300, 301, 302, 305, 308, 309, 310, 311, 312, 313, 319, 320, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 340, 341, 342, 343, 344, 348, 350, 352, 354, 355**

## Synthèse de réconciliation
## 1. Ce qui est établi

**Proposition 259 — SOUTENUE.** Le verdict P1 est SOUTENUE, fondé sur la documentation du prototype (paragraphe v003 nommant la question ouverte « éviction hybride fréquence+récence, compteurs à décroissance, capacité par tâche ») et sur le fait de protocole que la 259 s'inscrit dans ce périmètre désigné. La proposition est complète et autonome : question exacte en citation vérifiée à **273 caractères** (sous la limite de 400, refus récents 401/435/442 évités), invariants I1–I13, hors périmètre, tâches, contraintes avec quota en toutes lettres. Son novelty-check est sourcé (TinyLFU, Benna & Fusi 2016, LRU-K, ACT-R/Priority Decay, Forget Forgetting) avec périmètre de revendication limité à la **localisation** et à l'**attribution du levier**. La réserve du t6 §3 (statut sérialisable de `etape_courante`) est tranchée en I4 (diagnostic non restauré).

**Faits de mesure sous p002** (lus dans `lire_prototype`, tours 6-7) :
- v002 (référence, `b45b2333c7f8e03a`) : `acquisition 1.0 / generalisation 1.0 / retention 0.7917 / retention_tache_suivie 0.75 / cout 84.0` ; intra `retention_tache_suivie −1.0000`, `exemples_vus +72`.
- v003 (`1c354d03b01c42eb`, statut `evaluee`) : deltas vs v002 `acquisition −0.4000 / retention +0.1842 / retention_tache_suivie +0.3333 / generalisation −0.4000 / cout −0.0000`.
- Règle pareto **non passée** → promotion automatique non déclenchée (comportement correct).

**Fait de documentation** : la section « Limites connues » (« 16 bits, 3 tâches ») contredit `dim 32` et `n_taches 5` lus dans p002 ; c'est un texte bootstrap non réactualisé, pas une ambiguïté de protocole. La 259 ne la cite jamais comme description du protocole courant.

**Quota** : `verifier_fait_interface(quota_soumissions)` affiche « 0/0 consommées — Reste 0 » ; ce 0 est propre à la session de décision et ne dit rien du quota de la 259 (inconnu à l'écriture).

## 2. Ce qui a été abandonné en cours de session

- **Promotion automatique de v003** : écartée par la règle pareto non passée (deltas `acquisition −0.4000` et `generalisation −0.4000` sous p002).
- **« v003 est un artefact d'ordre d'insertion »** : écartée **sans preuve** — post hoc tant que `eviction_egalite` n'est pas manipulé (tâche conditionnelle conservée dans la 259, non concluante à ce stade).
- **« Limites connues » comme description du protocole courant** : écartée — contredite par p002 (`dim 32`, `n_taches 5`) ; texte bootstrap non réactualisé, date non établie ⇒ [HYPOTHESE].
- **Statut sérialisable de `etape_courante` (réserve t6 §3)** : réserve **tranchée en I4** — diagnostic non restauré, prouvé par aller-retour. La position « champ vivant » n'est pas retenue ; si l'aller-retour échoue, le champ est mort et la pente non interprétable (I5 couvre ce cas dégradé).
- **Conclure sur λ depuis un mécanisme différent** : écartée — si v004 conserve la tâche suivie, ce sera un fait sur `score = récence + λ·fréquence`, **pas** sur l'éviction par fréquence seule de v003 ; le rapport doit nommer le mécanisme à chaque conclusion.

## 3. Ce qui reste ouvert

- **Inférence `infi-8-livrable-1`** : ouverte. La piste retenue par la 259 est dans le périmètre désigné par la documentation du prototype, mais l'inférence opérationnelle n'est pas résolue → **STATUT DU GATE : LIVRABLE_HOLD** (`inference_validation : inférence(s) opérationnelle(s) non résolue(s) : infi-8-livrable-1`).
- **Améliorer le compromis stabilité/plasticité** : éviction hybride fréquence+récence, compteurs à décroissance, capacité par tâche (ou autre piste de `AMORCES-IDEES-20261210.md`) — objet même de la 259, non encore mesuré.
- **Statut des ressources `chercher_web`** : **[URL_OK] seulement** (accessibilité vérifiée, contenu non qualifié comme preuve scientifique).
- **Date de la ligne « Limites connues »** : non établie ⇒ [HYPOTHESE].
- **Preuves manquantes pour trancher** : aucune expérience relue (`expériences valides relues = []`) ; les expériences non relues (66…355) ne sont pas qualifiées comme preuve ; aucune expérience écartée avec motif.

## 4. Limites assumées

- **Couverture des preuves** : aucune expérience relue ; les expériences listées comme non relues ne fondent aucune conclusion qualifiée. Aucune expérience écartée avec motif n'est disponible.
- **Non lisibles par les outils** : le moment exact du calcul dans `eval/runner.py`, le contenu de `etat/<v>/`, l'appariement des graines v002/v003 — **aucune conclusion qualifiée n'en est tirée**.
- **v002/v003** sont des mesures de runner en régime B sur 3 graines ; elles ne soutiennent aucune conclusion qualifiée au-delà des contrastes de protocole déclarés, et aucun marqueur n'est posé sur elles.
- **Revue du code généré** : la responsabilité ne porte pas sur le tour de candidature ; la vérification *a priori* qu'une métrique sera calculée au bon endroit dans un code non écrit est impossible. Les garanties exigibles au tour suivant sont consignées (v004 n'écrit aucune métrique du runner ; `etat_vers` lu avec valeurs effectives ; aller-retour `etat_vers → etat_depuis → etat_vers` exécuté et publié).
- **Points de vigilance consignés pour la 259 (non bloquants)** : toute précision hors [0,1] ou `cout` différent de 84±(plan) est un signal d'alarme à questionner, non à accepter ; le mécanisme doit être nommé à chaque conclusion.
- **Gate** : LIVRABLE_HOLD — la synthèse ne lève pas l'inférence ouverte `infi-8-livrable-1`.

## FINAL_GATE
- mission_conflict: PASS — aucune interdiction de la mission enfreinte par la question exacte
- canonical_model: PASS — modèle canonique valide (source : template)
- active_question: PASS — question active = question exacte de la mission (pas de changement d'angle)
- drift: PASS — dérive DRIFT_NONE
- duplicate_check: PASS — mode laboratoire : pas de page à publier — l'anti-doublon éditorial ne s'applique pas aux sessions scientifiques
- seo_demand: PASS — mission sans exigence SEO
- factual_validation: PASS — décision scientifique rendue pour chaque proposition (P1=SOUTENUE) — le gate constate qu'une décision est rendue et justifiée, il ne juge pas son signe
- decision_scientifique: PASS — décisions rendues : P1=SOUTENUE
- couverture_preuves: N_A — sans objet — la mission dispense explicitement de toute exigence de preuve expérimentale
- inference_validation: HOLD — inférence(s) opérationnelle(s) non résolue(s) : infi-8-livrable-1
- final_format: PASS — pièce formellement valide
- active_question_alignment: PASS — ALIGNED — la pièce traite la dernière question active
- claims_experimentales: PASS — aucune hypothèse présentée comme confirmée/réfutée ni expérience citée comme probante sans expérience VALIDÉE correspondante dans le registre

FINAL_STATUS = **LIVRABLE_HOLD**
Composants bloquants :
- inference_validation : inférence(s) opérationnelle(s) non résolue(s) : infi-8-livrable-1

## Ressources découvertes (cette session)
### [CLAIM_SUPPORTE]
- **Fusi, Drew & Abbott (2005) — Cascade models of synaptically stored memories (Neuron 45:599-611)** — https://www.gatsby.ucl.ac.uk/~pel/tnlectures/papers/benna_fusi.pdf — Mécanisme de cascade synaptique : les souvenirs récents vivent dans des variables rapides, seuls les répétés migrent vers les lentes — base théorique du compromis stabilité/plasticité que v003 éprouve. Sert ici comme mécanisme documenté, pas comme résultat sur notre prototype.
- **Comparison LRU vs LFU — SpaceComplexity** — https://spacecomplexity.ai/blog/lru-vs-lfu-cache — Comparatif LRU/LFU : LFU ignore la récence (objets fréquents anciens restent), LRU ignore la fréquence (objets à pic unique protégés à tort). Appuie le fait que le trade-off récence/fréquence est documenté, et que l'hybride est la réponse standard — donc à nouveau : mécanisme connu, localisation ouverte.
- **Redis — documentation officielle LFU (lfu-decay-time, lfu-log-factor, compteur logarithmique)** — https://redis.io/docs/latest/develop/reference/eviction/ — Référence officielle de l'éviction LFU de Redis : compteur logarithmique (logistic counter) incrémenté avec probabilité décroissante, et décroissance temporelle paramétrée par lfu-decay-time. Sert au novelty-check du candidat « compteurs à décroissance » : le mécanisme est publié et documenté, donc non neuf en soi ; ce qui reste ouvert est sa localisation sur le prototype (capacité 12, rejeu planifié, motifs binaires).
- **Fusi, Drew & Abbott (2005) — Cascade models of synaptically stored memories (Neuron)** — https://pmc.ncbi.nlm.nih.gov/articles/PMC6605543 — Article de référence sur la cascade synaptique (variables rapide/lente, transfert par répétition) — cadre théorique de l'éviction par fréquence de ré-écriture (v003) et de sa forme à deux niveaux.
- **Fusi, Drew & Abbott (2005) — Cascade Models of Synaptically Stored Memories (Neuron 45:599-611)** — https://www.rctn.org/cadieu/pdf/FusiNeuron05.pdf — Article fondateur du modèle en cascade des souvenirs synaptiques : plusieurs degrés de plasticité par synapse, transfert vers les états lents par répétition, SNR ∝ √N et durée de vie ∝ √N. Sert à situer v003 (fréquence de ré-écriture seule) comme simplification d'un mécanisme publié, et à cadrer ce qui reste ouvert : la forme à deux niveaux sur notre montage.
- **Benna & Fusi 2016 — Computational principles of synaptic memory consolidation** — https://pubmed.ncbi.nlm.nih.gov/27694992 — Nature Neuroscience 19(12):1697-1706. Cascade multi-échelles de synapses avec transfert par répétition. Sert de référence au mécanisme de v003 (éviction par fréquence de ré-écriture) et à la question du compromis stabilité/plasticité.
- **LRU-K page replacement (O'Neil, O'Neil, Weikum, SIGMOD 1993) — synthèse pédagogique** — https://nemorize.com/roadmaps/cache-is-king/lessons/lru-and-eviction-policies — Synthèse de cours sur LRU-K (K-ième accès le plus récent, K=2 : un item doit être accédé deux fois pour être « précieux ») — appuie le fait que l'HYBRIDE récence×fréquence est un mécanisme publié et standard, pas une invention. Utile pour cadrer le candidat finaliste : le novelty-check porte sur la localisation, pas sur le mécanisme.
- **Forgetting and Eviction in AI Agent Memory** — https://aimemoryworks.com/architecture/forgetting-and-eviction — Page d'architecture sur l'éviction dans les mémoires d'agents : présente l'oubli comme un problème de précision et non de capacité de stockage, et discute les politiques d'éviction sous contrainte de capacité. Utile pour situer le candidat : la littérature ingénierie traite déjà le compromis capacité/éviction, ce qui oblige à localiser notre apport.
- **Forget Forgetting: Continual Learning in a World of Abundant Memory (ICLR 2026)** — https://proceedings.iclr.cc/paper_files/paper/2026/file/17fc58b1ba92abbb72c5f457e140d851-Paper-Conference.pdf — Article ICLR 2026 sur le CL sous contrainte de mémoire d'exemplaires relâchée : montre que le rejeu naïf suffit quand la mémoire est abondante et analyse l'effet du SPECTRE de capacités mémoire. C'est la source qui appuie le témoin de cadrage « capacité non bornante » : la capacité est un facteur de premier ordre, pas un détail d'implémentation.
- **Forget Forgetting: Continual Learning in a World of Abundant Memory (arXiv:2502.07274v5)** — https://arxiv.org/pdf/2502.07274v5 — Étude du régime de capacité mémoire en apprentissage continu : sous contrainte d'exemplaires relaxée, même un rejeu naïf suffit. Sert de justification sourcée à un bras de cadrage « capacité non bornante » séparé du levier d'éviction.
- **Priority Decay vs LRU Eviction for AI Memory (Adaptive Recall)** — https://www.adaptiverecall.com/memory-lifecycle/priority-decay-vs-lru.php — Documentation technique décrivant la décroissance de priorité (équation ACT-R base-level learning) comme combinaison récence+f réquence, et LFU comme compromis. Utile pour établir que l'hybride récence×fréquence est un mécanisme déjà documenté — donc non revendicable en nouveauté.
### [URL_OK]
- **TinyLFU: A Highly Efficient Cache Admission Policy (Einziger, Einziger, Friedman)** — https://arxiv.org/abs/1512.00727 — Politique d'admission cache par fréquence avec aging (plafond de compteur + décroissance périodique). Sert à établir que la décroissance des compteurs de fréquence est un mécanisme PUBLIÉ (donc non revendicable sur le sens de l'effet).
- **Learned Cache Replacement — politique perceptron récence+fréquence (Djninja926)** — https://github.com/Djninja926/Learned-Cache-Replacement — Simulateur de cache implémentant LRU, LFU, OPT et une politique perceptron qui SCORE chaque ligne candidate à l'éviction par une combinaison linéaire de récence et de fréquence (poids mis à jour en ligne). Pertinent pour la 259 : une combinaison LINÉAIRE récence + λ·fréquence est une architecture déjà implémentée, donc la candidate v004 ne peut pas revendiquer la nouveauté du scoring hybride — seulement sa localisation sur notre banc (capacité 12, motifs binaires, rejeu planifié). Le repo fournit aussi la structure d'un harnais trace→éviction réutilisable conceptuellement.
- **LFU in depth — aging de compteurs, Redis approximated LFU, tie-breaking, scan resistance (aicassindra)** — https://www.aicassindra.com/blogs/algorithms/lfu_cache_implementation.html — Article de référence sur LFU en O(1) par buckets de fréquence, avec deux points directement utiles à la 259 : (a) le TIE-BREAKING entre candidats de même fréquence est un comportement spécifié et observable (c'est exactement le facteur « eviction_egalite » que nous avons déclaré en suite conditionnelle) ; (b) l'aging des compteurs (Redis approximated LFU) est présenté comme la correction standard de la stagnation de fréquence — donc une variante « compteurs à décroissance » n'est pas une innovation, seulement une implémentation à localiser chez nous. À lire comme [URL_OK] tant que non lue intégralement par moi.

## Sources de réflexion intégrées (mémoire)
- **Sequential Learning in the Dense Associative Memory (McAlister, Robins, Szymanski, arXiv:2409.15729)** — https://arxiv.org/abs/2409.15729v1 [CLAIM_SUPPORTE]
- **keploy — Functional Testing: Smoke Testing (build verification testing)** — https://keploy.io/docs/concepts/reference/glossary/functional-testing [URL_OK]
- **The Cognitive Continuity Test: Verifying Governed State Transitions in Persistent AI Agents** — https://www.openkedge.io/paper/cognitive-continuity-test.pdf [URL_OK]
- **numpydantic — Serialization / roundtripping (JsonDict.is_valid)** — https://numpydantic.readthedocs.io/en/v1.7.0/serialization.html [CLAIM_SUPPORTE]
- **Clean Engineering, Unstable Measurement: A Preregistered Reliability Failure of Black-Box LLM Observers** — https://arxiv.org/html/2609.04198 [SOURCE_LUE]
- **Stanford CS336 assignment1 — tests/test_serialization.py** — https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/main/tests/test_serialization.py [CLAIM_SUPPORTE]
- **PyTorch Best Checkpoint: Freeze the Selected State (refontelearning)** — https://www.refontelearning.com/blog/pytorch-best-checkpoint-state-dict-copy-validation [CLAIM_SUPPORTE]
- **open_clip tests/test_task_checkpoint.py — round-trip d'état clé-par-clé** — https://github.com/mlfoundations/open_clip/blob/main/tests/test_task_checkpoint.py [CLAIM_SUPPORTE]
- **probabl-ai/skills — smoke-test-ml-pipeline (contrat de smoke test ML)** — https://github.com/probabl-ai/skills/raw/refs/heads/main/skills/smoke-test-ml-pipeline/SKILL.md [CLAIM_SUPPORTE]
- **Smoke Testing for ML Pipelines (matsmoll.github.io)** — https://matsmoll.github.io/posts/smoke-testing-ml-pipelines [CLAIM_SUPPORTE]
- **Comparison LRU vs LFU — SpaceComplexity** — https://spacecomplexity.ai/blog/lru-vs-lfu-cache [CLAIM_SUPPORTE]
- **Redis — documentation officielle LFU (lfu-decay-time, lfu-log-factor, compteur logarithmique)** — https://redis.io/docs/latest/develop/reference/eviction/ [CLAIM_SUPPORTE]
- **Fusi, Drew & Abbott (2005) — Cascade models of synaptically stored memories (Neuron)** — https://pmc.ncbi.nlm.nih.gov/articles/PMC6605543 [CLAIM_SUPPORTE]
- **TinyLFU: A Highly Efficient Cache Admission Policy (Einziger, Einziger, Friedman)** — https://arxiv.org/abs/1512.00727 [URL_OK]
- **Benna & Fusi 2016 — Computational principles of synaptic memory consolidation** — https://pubmed.ncbi.nlm.nih.gov/27694992 [CLAIM_SUPPORTE]
- **LRU-K page replacement (O'Neil, O'Neil, Weikum, SIGMOD 1993) — synthèse pédagogique** — https://nemorize.com/roadmaps/cache-is-king/lessons/lru-and-eviction-policies [CLAIM_SUPPORTE]
- **Forgetting and Eviction in AI Agent Memory** — https://aimemoryworks.com/architecture/forgetting-and-eviction [CLAIM_SUPPORTE]
- **Forget Forgetting: Continual Learning in a World of Abundant Memory (arXiv:2502.07274v5)** — https://arxiv.org/pdf/2502.07274v5 [CLAIM_SUPPORTE]
- **Priority Decay vs LRU Eviction for AI Memory (Adaptive Recall)** — https://www.adaptiverecall.com/memory-lifecycle/priority-decay-vs-lru.php [CLAIM_SUPPORTE]
- **LFU in depth — aging de compteurs, Redis approximated LFU, tie-breaking, scan resistance (aicassindra)** — https://www.aicassindra.com/blogs/algorithms/lfu_cache_implementation.html [URL_OK]

## Journal des invitations
Aucune invitation pendant cette session.

## Journal des vérifications de ressources
- « Fusi, Drew & Abbott (2005) — Cascade models of synaptically stored memories (Neuron 45:599-611) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 1)
- « Redis LFU — logarithmic counter with decay (approximated LFU) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 1)
- « Redis — LFU with logarithmic counter and configurable decay (lfu-decay-time) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 1)
- « Fusi, Drew & Abbott (2005) — Cascade models of synaptically stored memories (Neuron) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 1)
- « Redis — documentation officielle LFU (lfu-decay-time, lfu-log-factor, compteur logarithmique) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 1)
- « Fusi, Drew & Abbott (2005) — Cascade Models of Synaptically Stored Memories (Neuron 45:599-611) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 1)
- « TinyLFU: A Highly Efficient Cache Admission Policy (Einziger, Friedman, Manes) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 2)
- « Benna & Fusi 2016 — Computational principles of synaptic memory consolidation » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 2)
- « TinyLFU: A Highly Efficient Cache Admission Policy (Einziger, Friedman, Manes) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 2)
- « Computational principles of synaptic memory consolidation (Benna & Fusi, Nature Neuroscience 2016) » → [CLAIM_SUPPORTE] URL répond (HTTP 203) (vérifié par : controleur, tour 2)
- « TinyLFU: A Highly Efficient Cache Admission Policy (Einziger, Friedman, Manes, arXiv:1512.00727) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 2)
- « Computational principles of synaptic memory consolidation (Benna & Fusi, Nature Neuroscience 19(12):1697-1706, 2016) » → [CLAIM_SUPPORTE] URL répond (HTTP 203) (vérifié par : controleur, tour 2)
- « LRU-K page replacement (O'Neil, O'Neil, Weikum, SIGMOD 1993) — synthèse pédagogique » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 3)
- « Comparison LRU vs LFU — SpaceComplexity » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 3)
- « Benna & Fusi 2016 — Computational principles of synaptic memory consolidation » → [CLAIM_SUPPORTE] URL répond (HTTP 203) (vérifié par : controleur, tour 3)
- « TinyLFU — Einziger, Friedman, Manes (arXiv:1512.00727) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 3)
- « Forgetting and Eviction in AI Agent Memory » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 4)
- « Forget Forgetting: Continual Learning in a World of Abundant Memory (ICLR 2026) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 4)
- « TinyLFU: A Highly Efficient Cache Admission Policy (Einziger, Einziger, Friedman) » → [URL_OK] URL répond (HTTP 200) (vérifié par : controleur, tour 4)
- « Forget Forgetting: Continual Learning in a World of Abundant Memory (arXiv:2502.07274v5) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 5)
- « Priority Decay vs LRU Eviction for AI Memory (Adaptive Recall) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 5)
- « Learned Cache Replacement — politique perceptron récence+fréquence (Djninja926) » → [URL_OK] URL répond (HTTP 200) (vérifié par : controleur, tour 7)
- « LFU in depth — aging de compteurs, Redis approximated LFU, tie-breaking, scan resistance (aicassindra) » → [URL_OK] URL répond (HTTP 200) (vérifié par : controleur, tour 7)

## Agents retirés
Aucun.

## Roster final
| Agent | Modèle | Fournisseurs (ordre de bascule) | Arrivée | Invité par |
|---|---|---|---|---|
| Documentaliste | `qwen-3` | together, deepseek | initial | — |
| Concepteur | `deepseek` | deepseek, together | initial | — |
| Critique | `deepseek` | together, deepseek | initial | — |

## Incidents
Aucun.

## Coûts estimés de la session
| Fournisseur | Appels | Coût estimé (USD) |
|---|---|---|
| deepseek | 80 | 0.7303 |
| **Total appels modèles** | 80 | **0.7303** |
| Recherches web (Tavily) | 22 | 0.1760 |
| **Total session** | — | **0.9063** |
| Appels en échec | 0 | — |

> Estimations basées sur les prix de `config.yaml` (modifiables) ; les fournisseurs sans clé coûtent 0 ; `None` = prix non renseigné.


## Avancement du programme
Étape 3 — progression par compétences fonctionnelles (prototypes permanents ; AMBITION.md §9 : pas d'indicateur global artificiel) — phase « étape 3 — première structure neuronale fonctionnelle (méta 231, stratégie 232) ; 252 : p001 CLOS comme objet de mesure, suite (253) sous p002 avec encodeur, régime A/B » (grille tenue par le labo).
- prototype memoire-test : référence v002 — versions : v001/executee, v002/reference, v003/evaluee — final : acquisition=1.0, generalisation=1.0, retention=0.7916666666666666, retention_tache_suivie=0.75, cout=84.0
Axes de la grille (mémoire — l'étape 3 avance par prototype, ci-dessus) :
- clos — Question 001 — Composition rejeu contingent × importance paramétrique ancrée (SI) (3/3 sous-étapes) : Verdict ENREGISTRÉ en 198, clos en 199, CONFIRMÉ en 211 (334 VALID : effet simple SI = +0.002013, IC [−0.010226 ; 0.012429], 12/16 ⇒ NON ÉTABLI) ; fil CLOS comme NON TRANCHABLE sur P=17.
    - clos — 191/196/197 — I_s morte, primaires vivantes, point de calcul localisé : 324 VALID : I_s identique ×4 cellules (MORTE), primaires variant avec les DEUX facteurs ; 197 localise la faute.
    - clos — 198/199 — interaction estimée puis fil clos sur verdict écrit d'avance : 198 : interaction positive 16/16 en rétention, signe mixte en acquisition ; 199 : CLOS ; pseudo-IC « de main » INVALIDE_METHODOLOGIQUEMENT.
    - clos — 211-A/B — effet simple du SI et validité du témoin si_permute : 211-A : RÉFUTÉ comme établi (ess +0.002013, 12/16) ⇒ NON TRANCHABLE. 211-B : OUI pour la lettre, NON pour l'esprit (colonne constante 0.0, témoin non apparié en dose).
- ouvert — Question 002 — Composition KV × rejeu (2/3 sous-étapes) : BORNÉE : 333 (209, VALID) publie I_kr = +0.0104 (sd 0.0479), 10/16, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE, borne ≲ 0.05 ; quatre artefacts sans verdict ⇒ I2 interdit un cinquième banc. En 228, le recalcul PAR GRAINE de 330 RÉFUTE « aucune interaction » (I_old +1.1596, I_new −0.1960, 16/16) sans rien certifier : 330 reste INVALIDE.
    - clos — 201-A→E — 330 : témoin, dérivée, kv, primaires : 330 exécuté (16 graines, table non gelée en P2) ; dérivations jamais publiées ; append de slots ⇒ trois mécanismes confondus. 201-E : new_mse dégradée 16/16 par kv et par rejeu, aucun bénéfice net (228 : rejeu→new +0.5413, rejeu→old −1.6986).
    - clos — 209-A / 228-A — interaction estimée puis recalculée par graine : 209-A : RÉFUTÉ comme tranchée par 333 (IC contenant zéro ; 0.0 en cellule / 0.2045 par graine). 228-A : « interaction nulle » RÉFUTÉE, identité additive = artefact de moyenne.
    - ouvert — 201-F — banc séparant les trois mécanismes confondus ? : NON TESTÉ : aucune soumission consommée ; design KV × rejeu jugé NON RECEVABLE en l'état (exigerait le code de 335 et une dispersion attendue CALCULÉE — R274).
- ouvert — Question 003 — Politique de tampon (équilibré vs déséquilibré) à capacité fixée (1/2 sous-étapes) : OUVERTE, bornée par un verdict ENREGISTRÉ en 221 (exp. 340, VALID) : écart déséquilibre − équilibre = IC [+0.000166 ; +0.003157], 12/16, dispersion 1.787 × ⇒ critère d'I6 ÉCHOUÉ ⇒ NON_CONCLUANTE ; axe testé ≠ axe sourcé.
    - clos — 221-A/B/C — banc exécuté, budget apparié, bras séparés : 221-A OUI (seed 48/48, phases A→B puis B→C) ; 221-B SATISFAIT mais NON DISCRIMINANT (3200/3200/0, égalité par construction, R267) ; 221-C OUI, colonne bras DÉCORATIVE.
    - ouvert — 221-D — le classement équilibré > déséquilibré se reproduit-il ou s'inverse-t-il ? : NON CONCLUANT (I6) : IC excluant zéro mais du côté DÉSÉQUILIBRÉ (12/16), dispersion 1.787 × ; deux lectures REFUSÉES ; validité externe NON ÉTABLIE.
- clos — Question 004 — Informativité de p001 : les baselines de référence discriminent-elles ? (3/3 sous-étapes) : CLOSE en 247 par DÉFAUT D'ATTESTATION : aucun chemin d'exécution des trois baselines sur p001 n'est exposé aux agents ; quota 6/6 INTACT ; issue (iii) d'I8, chiffres NON produits.
    - clos — 247-A — un point d'entrée d'exécution des baselines existe-t-il ? : NON ATTESTÉ : lire_prototype = trois chemins de répertoires ; decrire_experience n'en désigne aucun ; le code soumis n'est jamais ajouté à banc/ ⇒ « absence d'INSTRUMENT EXPOSÉ AUX AGENTS ».
    - clos — 247-B — la voie « banc soumis » contourne-t-elle l'absence d'instrument ? : NON : (a) un échec d'import serait INVALID à 0 enregistrement et ne fournit pas le motif exigé ; (b) réimplémentation FERMÉE PAR I4.
    - clos — 247-C — les métriques de p001 sont-elles publiées par graine et saturées ? : NON TESTÉ — aucun run : ni triplet par graine 0/1/2, ni saturation ; plafond nominal 1.0 DÉCLARÉ.
- clos — Question 005 — p001 comme objet de mesure : l'agrégat de rétention est-il fidèle ? (3/3 sous-étapes) : CLOSE en 252 (NÉGATIF PROPRE, défaut VÉRIFIÉ) : retention_agregee_p001 = (pos1+pos2)/2 sur 120/120 lignes ⇒ l'agrégat IGNORE pos3 ; p001 ne publie ni structure de phase, ni matrice par graine, ni profondeur de l'agrégat ⇒ rattachement clos (249/251/252) ; la suite se place sous p002 (encodeur) ; amendement « agrégat recalculable + contrôle » laissé en RECOMMANDATION pour 253.
    - clos — 249 — le banc 348 est-il informatif ? : OUI : 348 EXPERIMENT_VALID (18 enregistrements), courbe par graine NON CONSTANTE ; mais « la mémoire érode les tâches antérieures » RÉFUTÉ et le seuil d'I6 NON atteint (pouvoir insuffisant à 3 graines).
    - clos — 251 — le contraste rec 8 vs rec 0 est-il distinguable ? : OUI au sens du test exact (signe-flip, 40 graines) sans statut de preuve qualifiée ; LIVRABLE_REJECTED (claims_experimentales) ⇒ aucun chiffre de 350 opposable ; appariement par graine de RNG non causal (ρ = 0.10270).
    - clos — 252 — l'agrégat mesure-t-il ce qu'il annonce ? : NON : défaut de mesure vérifié sur 120/120 lignes ; unité d'échangeabilité (graine vs motif) SOURCÉE (4 [CLAIM_SUPPORTE]) mais NON TRANCHÉE.
- clos — Chantier — discipline d'instrument des métriques dérivées : Verdict ENREGISTRÉ en 201 (NÉGATIF PROPRE) ; APPLIQUÉE en 201, CONFIRMÉE en 211, ÉTENDUE en 218, 221, 228, 247 et 252 : un EXPERIMENT_VALID atteste contrat↔code, ni l'activation du facteur, ni la lisibilité ; une MOYENNE ne remplace pas le PAR GRAINE ; un défaut de mesure se vérifie sur TOUTES les lignes.
- clos — Chantier — désignation de la suite et novelty-check sourcé : CLOS : satisfait en 233, reconduit en 238, 240, 242, 244, 246 et 252 (P1 SOUTENUE ; novelty-checks de 21, 6, 3+5, 22, 27 et 9 recherches ; écartées : AI-AGENT-Skills [404], FeynmanWiki [404], OneNoughtOne [403], Auckland [403], zubairkhalid [403]) ; en 252 : proposition 253 complète, P1 SOUTENUE (11/11), LIVRABLE_OK.
- clos — Chantier — faisabilité instrumentale : un instrument non exposé n'est pas un objet inexistant (2/2 sous-étapes) : Verdict ENREGISTRÉ en 247 (NÉGATIF PROPRE) : la clôture d'un fil d'exécution se fait sur le DÉFAUT D'ATTESTATION, avec périmètre nommé, sans conclure à l'inaccessibilité de eval/ ni à l'inexistence des baselines ; un chemin de répertoire n'est pas un point d'entrée.
    - clos — 247-1 — nommer le périmètre de la clôture : APPLIQUÉ : « absence d'instrument exposé » ≠ « eval/ inaccessible » ≠ « baselines inexistantes ».
    - clos — 247-2 — quatre contrôles consignés pour toute collecte future : ÉNONCÉS : moment de retention ; non-mélange des mécanismes ; plausibilité d'ordre de grandeur ; cohérence de grille — NON APPLIQUÉS faute de run.

## Coûts cumulés du laboratoire
**209.3281 USD** sur 267 session(s) (journal serie/couts-cumules.json, mis à jour après chaque session ; estimations aux prix de config.yaml).
## Mémoire (état cumulé après session)
- Ressources en mémoire : 46 (19 lues/appuyées)
- Sources de réflexion : 741
- Pistes notées : 62
- Agents recrutés (cumul) : 2
- Sessions passées : 284
- Mémoire longue (memoire_longue.md) : régénérée cette session (5605 caractères)