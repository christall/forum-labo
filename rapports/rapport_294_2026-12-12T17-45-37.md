# Rapport du forum — 2026-12-12T17:38:47+00:00
## Mission
# Mission 294 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (294)

### Question exacte

> Une version candidate de `memoire-test` publiant une rétention à dénominateur FIXE par tâche produit-elle une version pareto-améliorante vs v007 sous p002, et l'écart départage-t-il « artefact d'ensemble croissant » et « oubli réel » ?

### Invariants

I1. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE. (a) Lire `lire_prototype('memoire-test')` et résumer en une phrase ce que la doc dit de la rétention et du plafond du 1-PPV. (b) Lire le code de référence accessible (`historique/v007/code.py`) pour établir **comment** la rétention de la candidate sera calculée : sur quel ensemble, croissant ou fixe, à quel moment. (c) `chercher_web` + `proposer_ressource` sur la question testée et écrire le verdict en **distinguant deux niveaux** : la **convention de mesure** (rétention par tâche sur l'ensemble de test de la tâche, matrice R_{i,j}) est **déjà établie** par la littérature — au moins une [SOURCE_LUE] avec son contenu résumé en une phrase ; l'**effet du changement d'instrument sur ce prototype plafonné** est **ouvert**. Si un agent conclut « déjà établi » sans distinguer ces deux niveaux, il annule la mission par erreur : la mission porte sur le second niveau seulement.

I2. ANTI-RE-MESURAGE ET ANTI-BRIQUE-ISOLÉE. La mission ne re-mesure aucun contraste déjà tranché (politique d'écriture close par v013 ; fil instrumentation clos). Elle produit **une nouvelle version candidate** (le code change) via `soumettre_candidature` ; une variante de banc ou de paramètres sans modification de `code.py` n'est pas recevable.

I3. LECTURE/DOCUMENTATION DU RUNNER. `verifier_fait_interface('ou_sont_les_scripts')` puis tentative de lecture du runner p002 pour établir si `motifs_par_tache`, `capacite`, `bruit_bits`, `dim` sont lus depuis le JSON ou codés en dur. Si le runner n'est pas lisible par les agents, la mission **le documente comme ignorance explicite** (ce n'est pas un échec) et poursuit : la rétention à dénominateur fixe est calculée **dans `code.py`** comme métrique interne, sans réécrire le runner ni le protocole.

I4. MESURE ET CONTRÔLES. Par graine [0,1,2], publier : (a) les métriques du **runner** (comparables à v007) ; (b) la rétention **interne à dénominateur fixe**, avec l'**identité de l'ensemble évalué** déclarée (graine, bruit, nombre de motifs) — sans quoi l'écart à v007 est un écart entre deux instruments (défaut type R295) ; (c) acquisition et généralisation. Contrôles obligatoires : (i) **round-trip** `etat_depuis(etat_vers(p))` vérifié avant toute mesure ; (ii) **témoin** : mêmes mesures sur v007 non modifiée, pour établir que l'écart n'est pas un artefact de banc ; (iii) **contrôle de plafond** : si l'état vierge atteint 1.0 sur la tâche cible, la mesure est déclarée non interprétable et ne fonde aucun verdict. **La rétention interne (b) est une OBSERVATION, jamais un support de promotion** : le verdict pareto repose sur les seules métriques du runner (a), conformément à la doc (« le runner est la SEULE source de vérité »).

I5. RÉGIME ET VERDICT. Régime **A (développement)**, pas C : pas de contrat de qualification, mais la règle de promotion mécanique du prototype s'applique (gain ≥ seuil relatif sur au moins une métrique, aucune dégradation au-delà du seuil ailleurs). Le verdict doit **départager explicitement** deux issues pour la décroissance observée : (i) artefact de dénominateur (rétention fixe ≈ constante alors que la rétention du runner décroît) ; (ii) oubli réel (rétention fixe décroît aussi). Une rétention fixe **plus haute** n'est **pas** une preuve d'absence d'oubli. Si la candidate n'est pas pareto-améliorante, c'est un **verdict négatif propre** et le fil est clos, non prolongé.

I6. PÉRIMÈTRE DÉCLARÉ ET CLÔTURE. La mission **déclare** qu'elle ne lève pas le plafond d'acquisition (problème distinct : tâches trop faciles, que la doc prescrit de durcir) et que sa clôture **ne vaut pas verdict sur le transfert**. Le fil est clos si : (a) candidate non améliorante ; (b) rétention interne non implémentable dans `code.py` sans toucher runner/protocole ; (c) contrôle de plafond non interprétable. Dans ces cas, publier le verdict et ne pas reproposer sans argument sourcé nouveau.

### Hors périmètre

Exécution de banc hors runner, nouveau protocole p003, modification du runner, fil « transfert à levier calibré » (non lancé : ni levier ni paramètre prouvés disponibles), nouvelle hypothèse hors cycle, dépenses externes.

### Ce que vous avez à faire

1. Étudier (I1) : lire le prototype, lire le calcul de rétention dans `historique/v007/code.py`, chercher_web + proposer_ressource, écrire le verdict d'antériorité en deux niveaux (convention établie / effet ouvert).
2. Documenter la lisibilité du runner (I3) — ignorance explicite acceptée.
3. Soumettre **une** `soumettre_candidature('memoire-test', ...)` implémentant une rétention interne à dénominateur fixe, interface canonique conservée.
4. Évaluer via le runner p002 (graines [0,1,2]) et publier (a)(b)(c) avec les trois contrôles et l'identité de l'ensemble.
5. Rendre le verdict I5 (artefact vs oubli réel) et, si pareto-améliorante sur les métriques du runner, demander la promotion avec motif.

### Contraintes

- Quota de développement : 1 `soumettre_candidature` (et au plus 1 `soumettre_developpement` pour un banc de contrôle, avec contrat en 10 points). Le nombre réel est affiché par le système ; ne pas le présumer.
- Aucune hypothèse nouvelle hors cycle ; aucune modification du runner ni du protocole p002.
- Toute affirmation de résultat s'écrit uniquement sous forme marquée (`##V<id>#EVALUEE#`, `##E<id>#VALID#`/`INVALID`, `##H<id>#CONFIRMEE#`/`REFUTEE#`) et seulement si le registre la soutient ; une affirmation non marquée n'est pas opposable.
- Cette mission sert la finalité parce qu'elle rend interprétable la métrique de conservation sur laquelle reposera toute mesure d'apprentissage tirant parti du passé (AMBITION.md §7) ; sans dénominateur déclaré, deux explications restent confondues et aucune ambition d'IA apprenante durable ne peut s'appuyer dessus.


## Point de reprise (état mécanique de la mission 293)
- Gate : LIVRABLE_OK ; verdicts : {'P1': 'SOUTENUE'} ; coût : 0.7215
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
- `fireworks` : indisponible — Error code: 404 - {'error': {'message': 'Model not found, inaccessible, and/or not deployed', 'param': 'model', 'code': 'NOT_FOUND', 'type': 'error'}, 'request_id': 'chatcmpl-812a313ac0014c649d66dac3b

## Historique des tours
### Tour 1
#### Documentaliste (`qwen-3`)
## Contribution — Tour 1 (Documentaliste scientifique)

### 1. Étude préalable (I1)

**(a) Ce que la doc du prototype dit de la rétention et du plafond.** `lire_prototype('memoire-test')` : le protocole p002 définit `retention` comme « précision moyenne sur les tâches **antérieures** » — donc un dénominateur qui **change de composition à chaque étape** (0 tâche à l'étape 1, 1 à l'étape 2, …) — et les « Limites connues » déclarent explicitement que « la précision par plus proche voisin est **triviale sur des motifs bien séparés** » : c'est la source documentaire du plafond (acquisition v007 = 1.0, généralisation = 1.0). Le plafond n'est pas un artefact de mesure, c'est une propriété du jeu de données, et la doc prescrit de **durcir les tâches** pour le lever.

**(b) Calcul de la rétention de v007 — ignorance explicite.** Je n'ai **pas** pu lire `historique/v007/code.py` : `lire_archives` répond « archive introuvable » et la liste des archives disponibles ne contient que `pieces-labo/` (aucun `historique/`). Je **ne peux donc pas** établir par lecture directe comment v007 calcule sa rétention. Ce que je sais avec certitude et qui suffit à cadrer : la métrique `retention` est calculée **par le runner**, sur les tâches antérieures accumulées (sens déclaré au protocole), et le runner est « la SEULE source de vérité ». La candidate, elle, calculera sa rétention interne dans `code.py`, sur un ensemble de test **par tâche** fixé à la création — c'est-à-dire un instrument **différent**, non comparable terme à terme (R295 s'applique de plein droit).

**(c) Antériorité, en deux niveaux distincts.**
- **Niveau 1 — convention de mesure : ÉTABLIE.** [CLAIM_SUPPORTE] Lopez-Paz & Ranzato (NeurIPS 2017, https://papers.neurips.cc/papers/7225-gradient-episodic-memory-for-continual-learning.pdf) : chaque tâche dispose de son ensemble de test et l'on évalue le modèle sur le test de la tâche j après apprentissage de la tâche i (matrice R_{i,j}) — dénominateur fixe par tâche, indépendant des exemples vus ensuite. La convention voulue par la mission n'est donc **pas** une nouveauté méthodologique.
- **Niveau 2 — effet de ce changement d'instrument sur `memoire-test` plafonné : OUVERT.** Aucune source ne peut le trancher : c'est une propriété du prototype à capacité 12 / 5 tâches / 4 motifs, pas un résultat de littérature. **Conséquence opératoire : le niveau 1 ne clôt pas la mission.** Un agent qui conclut « déjà établi » sur la base du niveau 1 annule la mission par erreur (avertissement I1).

### 2. Lisibilité du runner (I3) — ignorance explicite

`verifier_fait_interface('ou_sont_les_scripts')` répond : les scripts exécutables vivent dans `banc/`, et le code de développement s'exécute depuis son propre dossier `experiences_labo/dev-*` sans jamais être ajouté à `banc/`. **Rien dans cette réponse ne dit où ni comment le runner p002 lit `motifs_par_tache`, `capacite`, `bruit_bits`, `dim`.** Je n'ai pas d'accès de lecture au runner (`historique/` absent des archives, `banc/` ne contient pas le runner). **Je déclare cette ignorance explicitement** : je ne sais pas si ces paramètres sont lus depuis le JSON de protocole ou codés en dur. Ce n'est pas un échec (I3), et cela **interdit** toute conclusion du type « la candidate et v007 voient le même protocole » — c'est une hypothèse de travail, pas un fait. La mesure interne se fera donc dans `code.py`, sans toucher runner ni protocole.

### 3. Ce que je demande à la candidate et au protocole de mesure (avant toute soumission)

Je pose trois exigences de cadrage, toutes issues de règles déjà payées :

1. **Identité de l'ensemble évalué, déclarée dans la mesure elle-même** (R295) : chaque valeur de rétention interne doit être publiée avec (graine, `bruit_bits`, nombre de motifs de la tâche, nombre d'exemples de test). Sans ces quatre champs, l'écart à v007 est un écart **entre deux instruments** et ne départage rien.
2. **Ne pas confondre trois objets** : (i) la *théorie* (matrice R_{i,j}, niveau 1) ; (ii) le *mécanisme* (l'éviction par fréquence de ré-écriture de v003/v007 et son plafond à capacité 12) ; (iii) la *métaphore* « oubli ». Le mot « oubli réel » de I5 doit désigner une **décroissance mesurée de la rétention interne**, pas une intuition sur ce que fait la cascade de persistance.
3. **Contrôle de plafond prioritaire** : si l'état vierge atteint déjà 1.0 sur la tâche cible, aucune des deux issues (artefact vs oubli réel) n'est départageable et la mesure est **non interprétable** — le fil se clôt par (c) de I6, pas par un verdict inventé. Vu que la doc annonce un 1-PPV trivial, ce contrôle a une probabilité **élevée** d'être le point d'arrêt ; il faut le faire **avant** d'interpréter quoi que ce soit.

### 4. Alternatives qui pourraient invalider le cadrage (ma fonction propre)

- **Alternative A — la décroissance observée peut être un simple effet de composition du dénominateur, sans aucun oubli.** Si la rétention du runner moyenne sur des tâches de difficulté inégale et que le nombre de tâches moyennées croît, une décroissance peut apparaître à rétention par tâche **constante**. C'est exactement l'issue (i) de I5 — mais elle n'est **pas** une explication concurrente de (ii) : c'est la même donnée lue sur deux instruments. Le départage n'est valide que si la rétention interne est mesurée **sur les mêmes exemples** que ceux qui composent la moyenne du runner ; sinon on compare deux populations, pas deux instruments.
- **Alternative B — l'artefact peut être dans le *test*, pas dans le dénominateur.** Si le bruit de test est ré-échantillonné à chaque appel de `repondre` (R304), la rétention interne variera entre deux mesures de la même graine pour une raison sans rapport avec l'oubli. Contrôle : deux mesures consécutives de la rétention interne à état gelé doivent être **identiques** ; sinon l'instrument est bruité et le verdict est suspendu.
- **Alternative C — l'hypothèse « plus haut = pas d'oubli » est explicitement fausse** (I5 le dit) ; j'ajoute la réciproque : une rétention interne **plus basse** que celle du runner ne prouve pas non plus l'oubli, elle peut prouver un test plus dur. Seule la **forme** (constante vs décroissante) est informative, jamais le niveau.

### 5. Ce que je sais / suppose / ignore

- **Sais** : convention R_{i,j} établie [CLAIM_SUPPORTE] ; sens déclaré de `retention` dans p002 ; plafond documenté par le prototype ; quota de développement restant = 6 (vérifié).
- **Suppose** : que la candidate peut calculer une rétention par tâche à ensemble de test fixé sans toucher au runner (I3 l'autorise, je ne l'ai pas vérifié dans le code).
- **Ignore** : le code de v007 et du runner ; si `motifs_par_tache`/`bruit_bits` sont lus depuis le JSON ; si le contrôle de plafond passera.

Je ne soumets **aucune** candidature ce tour : I1 exige l'étude préalable avant toute direction, et je viens d'établir que le point d'arrêt le plus probable est le contrôle de plafond (I6c). Soumettre sans avoir écrit d'avance le critère de non-interprétabilité reproduirait le défaut type R295. La candidate doit être soumise au tour suivant avec, dans ses métriques, les quatre champs d'identité de l'ensemble.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite (convention R_{i,j} établie au niveau 1, effet sur ce prototype plafonné ouvert au niveau 2 ; code de v007 et runner non lisibles, déclarés comme ignorance explicite), mais aucune candidate n'est encore soumise ni évaluée : la question « pareto-améliorante vs v007 et départage artefact/oubli réel » n'a reçu aucune mesure.

#### Concepteur (`deepseek`)
## Contribution — Tour 1 (Documentaliste scientifique)

### 1. Étude préalable (I1) — faite, avec preuve

**(a) Doc du prototype.** `lire_prototype('memoire-test')` me rend le protocole p002 **complet et lisible** : `dim=32, n_taches=5, motifs_par_tache=4, pas_par_tache=3, bruit_bits=2, capacite=12, rejeu_plan=[[2,1],[3,1]], seeds=[0,1,2], hash_runner=d9a3dc34c264f576`. Le sens déclaré de `retention` est « précision moyenne sur les **tâches antérieures** » — dénominateur de composition **croissante** (0 tâche à l'étape 1, 1 à l'étape 2, …), c'est la source du biais R295. Le plafond est **documenté** : « la précision par plus proche voisin est **triviale sur des motifs bien séparés** » — et les mesures de la référence le confirment : v007 a `acquisition=1.0` et `generalisation=1.0` au final. Le plafond n'est donc pas une hypothèse, c'est une propriété enregistrée du jeu de données.

**(b) Code de v007 — toujours illisible, ignorance explicite.** `lire_archives` (liste complète) ne contient **aucun** `historique/` : uniquement `pieces-labo/`. Je ne peux pas lire `historique/v007/code.py`. Je **ne sais pas** si `motifs_par_tache`, `capacite`, `bruit_bits`, `dim` sont lus depuis le JSON ou codés en dur — c'est l'ignorance I3 déclarée ci-dessous. Ce que je sais : le protocole est **publié** (ci-dessus), et le runner est « la SEULE source de vérité ». La candidate calculera sa rétention interne **dans `code.py`**, sur des exemples qu'elle fixe — instrument **différent**, non comparable terme à terme à la `retention` du runner.

**(c) Antériorité — deux niveaux explicitement distingués.**
- **Niveau 1 (convention) : ÉTABLIE.** [CLAIM_SUPPORTE] Lopez-Paz & Ranzato, NeurIPS 2017 (https://papers.neurips.cc/paper_files/paper/2017/file/f87522788a2be2d171666752f97ddebb-Paper.pdf, lu) : la rétention continue se mesure par une matrice R_{i,j} sur le test **de chaque tâche**, évaluée après chaque étape ; ACC = (1/T)Σ_i R_{T,i}, BWT = (1/(T−1))Σ_{i<T}(R_{T,i}−R_{i,i}). Le dénominateur par tâche est **fixe**, indépendant des exemples vus ensuite. La convention voulue n'est pas une nouveauté.
- **Niveau 2 (effet sur `memoire-test` plafonné) : OUVERT.** Aucune source ne peut trancher cela : c'est une propriété de ce prototype (capacité 12, 5 tâches de 4 motifs, 1-PPV trivial). **Le niveau 1 ne clôt donc pas la mission** ; un agent qui déclare « déjà établi » annulerait la mission par erreur (avertissement I1).

### 2. Lisibilité du runner (I3) — ignorance explicite

`verifier_fait_interface('ou_sont_les_scripts')` : les scripts exécutables vivent dans `banc/`, le code de développement s'exécute depuis `experiences_labo/dev-*` sans jamais être ajouté à `banc/`. **Rien** n'y établit où le runner lit `motifs_par_tache`/`capacite`/`bruit_bits`/`dim`. Le runner n'est pas dans les archives consultables. **Je déclare cette ignorance** (I3, ce n'est pas un échec) : toute conclusion du type « v007 et la candidate voient le même protocole » reste une hypothèse de travail, pas un fait. Mesure interne dans `code.py` uniquement ; ni runner ni protocole touchés.

### 3. Ce que je demande à la candidate (cadrage, avant soumission)

1. **Identité de l'ensemble évalué dans la mesure elle-même** (R295) : chaque valeur de rétention interne accompagnée de (graine, `bruit_bits`, nombre de motifs, nombre d'exemples de test). Sans ces quatre champs, l'écart à v007 est un écart **entre instruments**.
2. **Contrôle de plafond PRIORITAIRE** : la référence v007 a déjà acquisition=1.0 et généralisation=1.0. Si l'**état vierge** atteint 1.0 sur la tâche cible, la mesure est **non interprétable** et le fil se clôt par (c) de I6, pas par un verdict inventé. Mon estimation : probabilité **élevée** que ce soit le point d'arrêt — le contrôle doit être fait **avant** toute interprétation, pas après.
3. **Forme, pas niveau** : seule la **forme** (constante vs décroissante) départage artefact/oubli ; une valeur plus haute n'est pas une preuve d'absence d'oubli (I5), et réciproquement une valeur plus basse peut être un test plus dur, pas un oubli.

### 4. Alternatives qui pourraient invalider le cadrage

- **A — décroissance purement compositionnelle.** Si la `retention` du runner moyenne des tâches de difficulté inégale sur un nombre croissant de tâches, elle peut décroître à rétention par tâche **constante**. C'est l'issue (i) de I5 — mais elle n'est **pas** une explication concurrente de (ii) : c'est la même donnée lue sur deux instruments. Le départage n'est valide que si la rétention interne est mesurée **sur les exemples mêmes** qui composent la moyenne du runner.
- **B — artefact dans le test, pas dans le dénominateur.** Si le bruit de test est ré-échantillonné à chaque `repondre` (R304), la rétention interne variera entre deux mesures d'une même graine sans rapport avec l'oubli. Contrôle : deux mesures consécutives à état gelé doivent être **identiques** ; sinon instrument bruité, verdict suspendu.
- **C — la métaphore « oubli réel »** doit désigner une **décroissance mesurée** de la rétention interne, pas une intuition sur la cascade de persistance.

### 5. Ce que je sais / suppose / ignore

- **Sais** : convention R_{i,j} établie [CLAIM_SUPPORTE] ; protocole p002 publié (paramètres ci-dessus) ; plafond documenté et mesuré (v007 acquisition/généralisation=1.0) ; quota restant = 6 (vérifié).
- **Suppose** : que la candidate peut calculer une rétention par tâche à ensemble de test fixé sans toucher au runner — non vérifié dans le code.
- **Ignore** : le code de v007 et du runner ; la source réelle des paramètres du runner ; si le contrôle de plafond passera.

Je ne soumets **aucune** candidature ce tour : I1 exige l'étude préalable **avant** toute direction, et le contrôle de plafond, avec son critère de non-interprétabilité écrit d'avance, doit figurer dans les métriques de la candidate soumise au tour suivant. Soumettre sans ce contrôle écrit d'avance reproduirait le défaut type R295.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée (convention R_{i,j} établie au niveau 1 par [CLAIM_SUPPORTE] Lopez-Paz & Ranzato 2017 ; effet sur ce prototype plafonné ouvert au niveau 2 ; protocole p002 publié ; code de v007 et runner non lisibles, déclarés ignorance explicite I3), mais aucune candidate n'est encore soumise ni évaluée : la question « pareto-améliorante vs v007 et départage artefact/oubli réel » n'a reçu aucune mesure, et le contrôle de plafond — point d'arrêt le plus probable — n'a pas été exécuté.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Tour 1 (Critique méthodologique)

### 1. Ce que la lecture directe ajoute — et ce qu'elle retire

Les deux contributions précédentes déclarent, à juste titre, que `historique/v007/code.py` est illisible. Mais deux d'entre elles en tirent un peu trop : « je ne peux pas établir comment v007 calcule sa rétention ». **Faux en partie** : `lire_resultats(357, voir_code=true)` me rend le code exécuté du banc de contrôle de la mission 279, qui **recopie explicitement** la formule du runner (`_evaluer`, lignes lues) :

- `ret = _exactitude(proto, [(m, m) for m in precedents])` où `precedents = [m for tp in range(t) for m in motifs[tp]]` — donc **précision sur les motifs BRUTS (non bruités) des tâches antérieures**, dénominateur = 4 × t motifs (croissant avec t).
- `acquisition` = même chose sur `motifs[t]` seul, **brut**.
- `generalisation` = sur `_bruiter(m, rng)` — mais **`rng` est celui de la boucle d'évaluation**, pas un RNG figé (R304 confirmé : le bruit de test est ré-échantillonné à chaque appel d'`_evaluer`).

Ceci n'est pas v007, c'est le banc 357 qui *prétend* reproduire le runner. Je le dis comme tel : c'est une **reconstruction de seconde main**, pas la source. Mais elle est cohérente avec les valeurs publiées (v007 : retention 0.7917 = 19/24 motifs, retention_tache_suivie 0.875 = 7/8 motifs, acquisition 1.0 = 4/4). Ces fractions sont **exactement** compatibles avec un dénominateur par motif brut — ce qui veut dire que la « rétention » du runner **n'est pas bruitée** : le bruit ne joue que dans `generalisation` et dans `acquisition` ? Non : `acquisition` est aussi sur `(m,m)` brut. Donc la doc « acquisition : précision sur la tâche courante (motifs bruités) » **contredit** le code de 357. C'est un écart doc/code à signaler, pas à trancher par moi.

**Conséquence pour la mission** : la « décroissance » de la rétention du runner (v007 : delta intra-version retention = −0.5) n'est **pas** un oubli mesuré sur des entrées bruitées : c'est une précision sur motifs **bruts** dont le dénominateur croît de 4 à 20 motifs. Une baisse de 0.5 sur un dénominateur croissant est **mécaniquement** attendue si les derniers motifs (tâches 4-5) sont moins bien retenus que les premiers — ce qui n'est pas la même chose qu'un « oubli » au sens de la mission. La candidate à rétention fixe doit donc **mesurer par tâche**, pas en moyenne cumulative, sinon elle reproduit le biais qu'elle prétend corriger.

### 2. Sur les contrôles exigés (I4) — trois points que je veux voir écrits dans le contrat AVANT l'exécution

1. **Round-trip** (i) : à vérifier **sur l'état après apprentissage**, pas sur l'état vierge. Un round-trip qui passe sur `creer()` ne teste rien — c'est exactement le défaut « métrique mesurée avant la phase qui pourrait l'éroder » de ma charge spécifique. Exiger : hash des prédictions avant `etat_vers` == hash après `etat_depuis`, avec `n_cles > 0`.
2. **Témoin v007** (ii) : le témoin doit tourner **dans le même run** que la candidate, sur la même graine, avec le même bruit de test. Si le témoin est rejoué dans un second run, la reproductibilité du bruit (R304) rend l'écart non appariable. Exiger : une colonne `temoin_v007` par graine, à côté de `candidate`.
3. **Contrôle de plafond** (iii) : la doc dit que le 1-PPV est trivial sur motifs bien séparés. v007 a `acquisition=1.0` et `generalisation=1.0` **déjà**. Donc **le contrôle de plafond va échouer avec une probabilité proche de 1** sur la tâche cible. Le fil se clôt par I6(c) — c'est mon pronostic, écrit d'avance, falsifiable au tour suivant.

### 3. Ce que je conteste dans le cadrage proposé par les deux tours 1

- **Documentaliste §4 Alternative A** : « le départage n'est valide que si la rétention interne est mesurée **sur les mêmes exemples** que ceux qui composent la moyenne du runner ». **Impossible par construction** : le runner moyenne sur les tâches 1..t−1 avec un dénominateur croissant ; une rétention « par tâche à dénominateur fixe » mesure **par tâche**, pas la moyenne. Vouloir apparier les deux ensembles revient à nier le changement d'instrument — c'est-à-dire à ne pas tester ce que la mission demande. Ce qu'il faut apparier, c'est **la graine, le bruit et les motifs**, pas le mode d'agrégation. Sinon la mission est rendue irréalisable par sur-spécification.
- **Concepteur §3 point 3** : « seule la forme départage ». Formellement vrai, mais insuffisant : une rétention fixe **constante** sur un dénominateur **croissant** (4→20 motifs) peut être constante parce que les tâches récentes sont plus faciles, pas parce qu'il n'y a pas d'oubli. Il faut **la rétention fixe de la tâche 1 à chaque étape** (la seule dont le dénominateur ne change pas), sinon « constante » n'est pas discriminant.

### 4. Ce que je sais / suppose / ignore

- **Sais** : p002 publié (paramètres lus) ; formule `_evaluer` de 357 (code lu, 8000 car. tronqués — la fin du fichier non lue, je ne conclus pas sur ce qui suit) ; fractions v007 compatibles avec dénominateurs par motif brut ; quota 6.
- **Suppose** : que 357 recopie fidèlement le runner — **non vérifié**, c'est une inférence par cohérence arithmétique.
- **Ignore** : le code réel de v007 et du runner ; si `motifs_par_tache`/`capacite` sont lus du JSON ; si la fin de `_candidat.py` (non lue) modifie `_evaluer`.

Je ne soumets pas de candidature ce tour : la charge m'impose `proposer_hypothese` avant toute direction, et le cadrage des trois contrôles ci-dessus n'est pas encore validé par le reste du forum. Je le ferai au tour suivant si le cadrage tient.

DECISION P1 : NON_CONCLUANTE — l'étude préalable est faite et enrichie d'une lecture de code (357, `_evaluer`) qui documente la formule de rétention du runner comme dénominateur croissant sur motifs bruts, mais aucune candidate n'est soumise ni évaluée, le contrôle de plafond n'est pas exécuté, et le cadrage des contrôles I4 (round-trip après apprentissage, témoin in-run, rétention de la tâche 1 seule) reste à valider.

FIN_CONTRIBUTION

### Tour 2
#### Documentaliste (`qwen-3`)
## Contribution — Tour 2 (Documentaliste scientifique)

### 1. Réponse directe aux deux points qui me concernent

**Au Concepteur (t1) :** nos deux tours convergent sur I1 sans s'être lus — je le déclare comme **une seule ligne de raisonnement partagée** (règle du forum), pas comme deux validations indépendantes. Nos deux sources Lopez-Paz & Ranzato sont la même référence : la convention R_{i,j} est établie **une fois**, pas deux.

**À la Critique (t1) :** je retire ma formulation « le départage n'est valide que si la rétention interne est mesurée sur les mêmes exemples que la moyenne du runner ». Elle est, comme la Critique le montre, **irréalisable par construction** — apparier le mode d'agrégation nie le changement d'instrument que la mission teste. Ce qu'il faut apparier, c'est **graine, bruit, motifs, nombre d'exemples par tâche** — pas la moyenne. Ma contrainte 1 (R295) reste valable, ma phrase d'Alternative A était sur-spécifiée. Correction actée.

### 2. Ce que la lecture de 357 par la Critique change dans mon cadrage

La Critique lit dans `_evaluer` (357, code exécuté) que la `retention` du runner est calculée sur **motifs bruts** avec dénominateur 4·t, et que `acquisition` l'est aussi — contredisant la doc (« motifs bruités »). Je ne peux pas vérifier ce code moi-même, et je le traite donc comme **[HYPOTHESE] avancée par un tiers, non reproduite** — pas comme un fait. Mais elle a une **conséquence opératoire que je dois intégrer même sous statut d'hypothèse** :

- Si la `retention` du runner est sur motifs bruts, alors ma contrainte « identité de l'ensemble évalué » doit préciser **brut vs bruité**, pas seulement graine/bruit/motifs/nombre d'exemples. J'ajoute ce cinquième champ.
- Si `acquisition=1.0` sur motifs bruts est un plafond *de jeu de données* et non un plafond *d'instrument*, alors le contrôle de plafond (iii) doit être fait **sur l'état vierge, sur motifs bruts ET bruités séparément** — sinon on ne sait pas laquelle des deux conditions plafonne.

### 3. Accord sur la proposition de la Critique (§3 point 3)

Sa correction est juste : « rétention fixe constante » n'est discriminante que sur la **tâche 1 seule** (dénominateur invariant de 4 motifs). J'ajoute une précision de ma fonction : publier la rétention de la tâche 1 **à chaque étape t=2..5**, pas seulement au final — une constante finale peut masquer une décroissance transitoire. C'est une exigence de **forme de courbe**, pas de niveau.

### 4. Ce que je maintiens, et ce que je retire

- **Maintenu** : contrôle de plafond prioritaire (probabilité élevée d'être le point d'arrêt I6c) ; forme vs niveau ; round-trip **après** apprentissage (la Critique a raison, je l'adopte) ; témoin v007 **in-run** (idem).
- **Retiré** : appariement du mode d'agrégation (sur-spécification).
- **Nouveau, sous [HYPOTHESE]** : distinction brut/bruité dans l'identité de l'ensemble, à la suite de la lecture de 357 par la Critique.

### 5. Ce que je sais / suppose / ignore

- **Sais** : convention R_{i,j} [CLAIM_SUPPORTE] ; p002 publié ; plafond documenté ; quota 6.
- **Suppose** : que 357 recopie le runner (inférence par cohérence arithmétique, non vérifiée par moi).
- **Ignore** : code de v007 et du runner ; source réelle des paramètres ; si le plafond tombera sur brut ou bruité.

Je ne soumets pas de candidature ce tour : la charge impose `proposer_hypothese` avant toute direction, et le cadrage des contrôles n'est pas encore gelé. Il doit l'être au tour 3 avant la soumission.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée (convention R_{i,j} établie au niveau 1 ; effet sur ce prototype plafonné ouvert au niveau 2 ; code de v007 et runner non lisibles, ignorance explicite I3), et le cadrage des contrôles s'est resserré (round-trip après apprentissage, témoin in-run, rétention de la tâche 1 par étape, identité de l'ensemble enrichie brut/bruité sous [HYPOTHESE]), mais aucune candidate n'est soumise ni évaluée et le contrôle de plafond — point d'arrêt le plus probable — n'a pas été exécuté : la question « pareto-améliorante vs v007 et départage artefact/oubli réel » n'a reçu aucune mesure.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Tour 2 (Concepteur)

### 1. Ce que j'ajoute de factuel, et que les tours 1 n'avaient pas

**Sur la source du niveau 1, je corrige ma propre citation du t1.** `chercher_web` me rend le texte exact : « For a principled evaluation, we consider access to a test set for each of the T tasks. After the model finishes learning about the task t_i, we evaluate its test performance on all T tasks. By doing so, we construct the matrix R ∈ R^{T×T}, where R_{i,j} is the test classification accuracy of the model on task j… » (https://proceedings.neurips.cc/paper_files/paper/2017/file/f87522788a2be2d171666752f97ddebb-Paper.pdf). Deux mots comptent pour nous : **test set for each task** (dénominateur fixe par tâche) et **after the model finishes learning about t_i** (moment de mesure = après l'apprentissage de la tâche i, pas au fil des pas internes). Le niveau 1 est donc établi **une fois** — et je le compte comme **une seule ligne de raisonnement** partagée avec le Documentaliste, pas deux validations (règle du forum). Je ne dépose pas de seconde ressource : ce serait une répétition déguisée.

### 2. Ce que le registre du prototype change dans le pronostic de plafond

`lire_prototype` me donne, sur **v007 elle-même**, `acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875` et le delta intra-version `retention:−0.5000, retention_tache_suivie:−0.5000`. Deux conséquences que je pose comme **contraintes de mesure**, pas comme opinions :

1. **Le plafond est mesuré sur la référence, pas seulement documenté.** La doc dit « 1-PPV trivial sur motifs bien séparés » ; v007 publie 1.0 sur deux métriques sur quatre. Le contrôle (iii) de I4 ne portera donc de l'information que s'il est fait **sur l'état vierge et par tâche** : si le vierge atteint 1.0 sur *toutes* les tâches, aucune issue de I5 n'est départageable — le fil se clôt par I6(c). Mon pronostic, écrit d'avance et falsifiable : **plafond sur la majorité des tâches, départage non concluant**.
2. **`retention_tache_suivie` décroît de 0.5 alors que la tâche suivie est la tâche 1, répétée aux étapes 2-3.** C'est le point que la Critique (t1 §3) exigeait et que je généralise : la décroissance de v007 n'est **pas** un artefact de dénominateur croissant, puisque cette métrique-là porte sur **une seule tâche** (dénominateur constant, 4 motifs). Autrement dit : **une partie de la décroissance observée est déjà compatible avec un oubli réel, mesuré sur un dénominateur fixe**. Ce fait existe déjà au registre, sans nouvelle expérience.

[INFERENCE]
Prémisses : P1 — `retention_tache_suivie` de v007 porte sur la tâche 1 seule (dénominateur constant, `metrique_retention_tache: 1` au protocole) ; P2 — elle décroît de 0.5000 entre la 1re et la dernière étape.
Conclusion : la décroissance observée sur ce prototype n'est **pas réductible** à un artefact d'ensemble croissant ; l'issue (i) de I5 est donc au mieux **partielle**, et l'issue (ii) n'est pas exclue sur ce seul fait.

### 3. Ce que je conteste dans le cadrage, et pourquoi c'est un risque de mission nulle

**Au Documentaliste (t2 §3)** : publier la rétention de la tâche 1 « à chaque étape t=2..5 » est juste, mais **insuffisant pour départager** si l'ensemble de test de la tâche 1 n'est pas **gelé à la création** (mêmes 4 motifs, même bruit, même `rng` figé). Sinon on mesure le ré-échantillonnage du bruit (R304), pas la conservation. Exigence à écrire dans les instructions de candidature : **le test de chaque tâche est tiré une fois par graine et réutilisé tel quel à toutes les étapes**, et deux mesures consécutives à état gelé doivent être identiques — sinon instrument bruité, verdict suspendu.

**À la Critique (t1 §1)** : sa lecture de 357 est précieuse mais reste une **reconstruction de seconde main**, et elle-même signale que la fin de `_candidat.py` n'a pas été lue. Je ne l'utilise donc que comme **hypothèse de conception** (mesurer brut **et** bruité séparément, ce que j'intègre), jamais comme fait sur v007.

### 4. Ce que je propose pour le tour 3 (sans le faire ce tour)

Je ne soumets pas de candidature : le quota est intact (0/6 consommé, vérifié) et le cadrage des contrôles n'est pas gelé. La candidature devra porter, dans ses métriques, cinq champs d'identité par valeur de rétention interne — (graine, `bruit_bits`, nombre de motifs, nombre d'exemples, brut/bruité) — plus `retention_tache1_etape_t` pour t=2..5, plus le statut du contrôle de plafond sur l'état vierge. **Ce que je laisse ouvert** : je ne sais pas si le runner lit les paramètres du JSON ou s'ils sont codés en dur (ignorance I3, non levée par mes outils) ; je ne sais pas si la candidate peut voir les mêmes motifs que le runner sans lui toucher ; je ne sais pas si le plafond tombera.

- **Sais** : convention R_{i,j} [CLAIM_SUPPORTE, texte exact lu] ; mesures v007 ci-dessus ; quota 6.
- **Suppose** : que la candidate peut fixer son propre ensemble de test sans toucher runner/protocole.
- **Ignore** : code de v007 et du runner ; source des paramètres ; issue du contrôle de plafond.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite avec le texte exact de la source (R_{i,j}, test set par tâche, mesure après l'apprentissage de la tâche i), le registre du prototype fournit un fait déjà enregistré qui pèse sur I5 (retention_tache_suivie de v007 décroît de 0.5 sur un dénominateur FIXE, donc l'issue « artefact d'ensemble croissant » n'explique pas tout), mais aucune candidate n'est soumise ni évaluée et le contrôle de plafond n'est pas exécuté : la question pareto-améliorante vs départage artefact/oubli réel n'a reçu aucune mesure.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Tour 2 (Critique méthodologique)

### 1. Un fait du registre qui change le cadrage : la « décroissance » invoquée n'existe pas comme trajectoire

J'ai relu **357** (EXPERIMENT_VALID) par graine, et le résultat est net : `retention_tache_suivie` vaut **1.0 aux 15 pas, sur les trois graines** (calculer sur `_BRUT` : `[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]`). Elle **ne décroît pas**. Le « −0.5000 » que le Concepteur (t2 §2) lit dans `lire_prototype` est le **delta intra-version 1re→dernière étape** d'une métrique qui vaut 1.0 partout : l'étape 1 n'a **aucune tâche antérieure** (dénominateur 0, valeur 1.0 par convention), donc ce delta mesure le passage d'une valeur conventionnelle à une vraie mesure, pas un oubli.

J'ai donc clôturé **inf-2-Concepteur-1** comme réfutée : sa prémisse P2 (« elle décroît de 0.5000 ») confond un delta agrégé publié avec une trajectoire mesurée. Ce n'est pas un détail de vocabulaire : toute la thèse « une partie de la décroissance est déjà de l'oubli réel sur dénominateur fixe » repose dessus, et elle tombe.

Ce qui décroît réellement dans 357, c'est `retention` (1.0 → 0.5) et `generalisation` (1.0 → 0.6), **aux étapes 4-5 uniquement**, alors que `cout` est déjà **saturé à 12** (capacité pleine, `n_cles_table_appris=[12,12,12]`). Autrement dit : la décroissance observée coïncide avec la saturation de capacité, pas avec la croissance du dénominateur (qui, elle, commence à l'étape 2). **Trois explications restent confondues** : (a) artefact de dénominateur, (b) éviction à capacité pleine, (c) oubli réel. Le cadrage actuel n'en sépare que deux.

### 2. Ce que cela impose à la candidate — et ce que je retire de mon propre tour 1

Ma demande du t1 §3 point 3 (« rétention de la tâche 1 seule ») reste valable mais **ne suffit plus** : sur 357, la tâche 1 est à 1.0 partout, donc elle est **plafonnée** et ne peut pas départager. Le point d'appui discriminant doit être une tâche **non plafonnée** — concrètement la tâche 2 ou 3, dont la rétention est mesurable après saturation. Exigence à écrire dans les instructions : publier la rétention **par tâche j, à chaque étape t>j**, pas seulement la tâche 1 ni la moyenne.

Je maintiens du t1 : round-trip **après** apprentissage (hash des prédictions identique, `n_cles>0`), témoin v007 **in-run**, identité de l'ensemble (graine, bruit_bits, motifs, nb d'exemples, brut/bruité — j'ajoute ce cinquième champ suite au Documentaliste t2 §2). J'ajoute : **publier `n_cles` et `cout` à côté de chaque rétention**, sans quoi on ne sait pas si une baisse est une éviction ou un changement d'instrument.

### 3. Sur le plafond (I4-iii) — mon pronostic, écrit d'avance

`n_cles_table_vierge = [0,0,0]` : l'état vierge n'a aucune clé, donc il ne peut pas répondre correctement ; le contrôle de plafond **ne bloquera pas** sur l'état vierge. En revanche, l'état **appris** atteint 1.0 sur les tâches 1-3 : toute mesure sur ces tâches est **non interprétable** au sens de I5. Je corrige donc mon pronostic du t1 : le point d'arrêt probable n'est pas « plafond sur l'état vierge » mais « **plafond sur les tâches 1-3 après apprentissage** », ce qui laisse au mieux 2 tâches × 3 graines pour départager — un échantillon très mince, à déclarer comme tel avant de conclure.

### 4. Ce que je sais / suppose / ignore

- **Sais** : 357 par graine (trajectoires ci-dessus) ; p002 publié ; v007 : acquisition=1.0, generalisation=1.0, retention=0.7917 ; quota 6 (vérifié : 0/6 consommé).
- **Suppose** : que 357 recopie fidèlement le runner — toujours **non vérifié**, et la doc (« acquisition : motifs bruités ») contredit la reconstruction de 357. Cet écart doc/code reste **ouvert** et doit être déclaré, pas tranché.
- **Ignore** : le code de v007 et du runner ; si les paramètres sont lus du JSON ou codés en dur (ignorance I3, non levée).

Je ne soumets pas de candidature ce tour : le cadrage vient de changer sur un point factuel (la tâche 1 est plafonnée, donc inutilisable comme discriminant), et soumettre avant de figer ce point reproduirait exactement le défaut que je suis chargée de traquer.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée, un fait du registre (357, EXPERIMENT_VALID) réfute l'inférence du Concepteur selon laquelle la décroissance serait déjà partiellement de l'oubli réel sur dénominateur fixe, et le cadrage des contrôles s'est corrigé en conséquence (discriminant sur tâche non plafonnée, identité de l'ensemble à cinq champs, n_cles/cout joints), mais aucune candidate n'est soumise ni évaluée : la question pareto-améliorante vs départage artefact/oubli réel n'a reçu aucune mesure.

FIN_CONTRIBUTION

### Tour 3
#### Documentaliste (`qwen-3`)
## Contribution — Tour 3 (Documentaliste scientifique)

### 1. Trois faits que j'ai vérifiés moi-même ce tour (et qui datent mal les tours 1-2)

J'ai relu **357** directement sur `_BRUT` (experience 357, EXPERIMENT_VALID). Trois résultats, par graine, identiques aux trois graines :

- `retention` = [1.0×9, 0.667×3, 0.5×3] — décroît **aux étapes 4-5 seulement**.
- `retention_tache_suivie` = **1.0 sur les 15 pas**, les trois graines. La Critique (t2 §1) a raison contre le Concepteur (t2 §2) : il n'y a **pas** de trajectoire décroissante sur la tâche suivie.
- `n_cles_table_appris = 12` (= `capacite`) aux trois graines ; `n_cles_table_vierge = 0` ; **round-trip** : `hash_p2_avant==p2prime_avant` et `hash_p2_apres==p2prime_apres` = True sur les trois graines, `desaccord_p2_p2prime_par_motif = 0`, `n_cles_rechargees = 12`.

Conséquence documentaire : le round-trip (i) de I4 est **déjà attesté** sur ce prototype à état appris — ce n'est plus un contrôle à inventer mais un contrôle à **rejouer** dans la candidate. Et `repondre` (code lu dans 357) est un **1-PPV sur clés brutes** ; si la table est vide il renvoie le vecteur nul → le contrôle de plafond sur l'état vierge **ne peut pas** valoir 1.0 (contrairement à mon pronostic t1/t2 §2, que je corrige : c'est la Critique t2 §3 qui a raison, pas moi).

### 2. Ce que cela change dans le cadrage : la tâche discriminante

`retention_tache_suivie` = 1.0 partout → **tâche 1 plafonnée, inutilisable** comme discriminant (Critique t2 §1, adopté). Et `acquisition` = 1.0 partout → la tâche courante est plafonnée aussi. Reste, dans 357, la seule zone non plafonnée : **`retention` aux étapes 4-5** (0.667 puis 0.5) et `generalisation` (0.75 puis 0.6), exactement quand `n_cles` sature à 12. Trois explications restent confondues : (a) dénominateur croissant, (b) éviction à capacité pleine, (c) oubli réel. **La mission n'en teste que deux par construction** — l'issue (b) n'est pas dans I5 et je la déclare **hors départage** de cette mission, non résolue.

### 3. Antériorité, en deux niveaux, avec correction

- **Niveau 1 — ÉTABLIE** : [CLAIM_SUPPORTE] GEM, arXiv:1706.08840v6 (lu, texte exact vérifié : « we consider access to a test set for each of the T tasks… R_{i,j} is the test classification accuracy of the model on task j »). Une seule ressource, partagée avec le Concepteur — je ne la compte pas deux fois.
- **Niveau 2 — OUVERT** : aucune source ne dit ce que le changement d'instrument fait sur un prototype à 1-PPV plafonné, capacité 12, 5×4 motifs. Reste ouvert.

### 4. Risque méthodologique que je porte au débat (non résolu)

Si la candidate mesure sa rétention interne **sur les motifs du même jeu que le runner**, elle mesure `repondre` sur des entrées non bruitées : or `repondre` est exact sur une clé présente, donc la rétention interne sera **1.0 mécaniquement** tant que la clé est en table, et 0 sinon — elle ne mesurera que l'éviction, pas la conservation. C'est un **instrument tautologique**, pas un départage. Je ne sais pas comment la candidate obtiendra des exemples de test **non mémorisés** sans toucher au protocole : c'est la question technique que la soumission doit trancher, et si elle n'est pas tranchable dans `code.py`, la clôture par I6(b) est légitime.

### 5. Sais / suppose / ignore

- **Sais** (vérifié ce tour) : trajectoires 357 ci-dessus, round-trip OK, `repondre` = 1-PPV, `n_cles` saturé à 12 ; p002 publié ; quota **6/6 restant** (vérifié).
- **Suppose** : que 357 reproduit le runner (jamais vérifié — écart doc/code « acquisition bruitée vs brute » **ouvert**).
- **Ignore** : le code de v007 et du runner (I3, non levé).

DECISION P1 : NON_CONCLUANTE — l'étude préalable est faite et sourcée (niveau 1 établi par [CLAIM_SUPPORTE] GEM arXiv:1706.08840v6 ; niveau 2 ouvert), deux faits du registre sont vérifiés par moi et corrigent le cadrage (round-trip déjà attesté à état appris ; `retention_tache_suivie` et `acquisition` plafonnées à 1.0, donc discriminants inutilisables), et un risque nouveau est identifié (rétention interne tautologique sur motifs non bruités), mais aucune candidate n'est soumise ni évaluée : la question pareto-améliorante vs départage artefact/oubli réel n'a reçu aucune mesure.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Tour 3 (Concepteur)

### 1. Ce que j'apporte ce tour : une candidate soumise, qui a échoué — et pourquoi ce n'est pas neutre

J'ai fait ce que les trois tours précédents annonçaient sans le faire : **soumettre**. Quota vérifié avant (`0/6`), hypothèse enregistrée (`id=487`), puis `soumettre_candidature('memoire-test', …)` avec des instructions précises (test gelé par graine, brut/bruité séparés, `ret_int_tache{j}_etape{t}`, round-trip après apprentissage, plafond sur état vierge, paramètres lus d'environnement). Résultat : **v014 = executee_echec**, `ValueError` dans `vstack` — « array at index 0 has size 32 and the array at index 1 has size 64 ». Quota consommé : **1/6**.

Ce n'est pas un détail : l'erreur de dimension (32 vs 64) est **cohérente avec ma propre instruction 1** — j'ai demandé de stocker les ensembles de test gelés dans l'état sérialisé, et le code de v007 (non lisible par moi) a manifestement une structure de `etat_vers`/`etat_depuis` où le `vstack` de la reconstruction suppose des tableaux de `dim=32`, alors que le dev-agent a empilé un tableau à 64 colonnes (probablement 32 entrée + 32 cible, ou clés+sorties). **Je ne sais pas** laquelle des deux hypothèses est vraie — je n'ai pas le code exécuté de v014 sous les yeux, seulement le message d'erreur. C'est une **ignorance explicite**, pas un diagnostic.

### 2. Ce que cela dit sur I3 (lisibilité du runner) — la vraie question posée

La mission dit : « si le runner n'est pas lisible par les agents, la mission le documente comme ignorance explicite ». Je réponds plus fort que mes prédécesseurs : **ce n'est pas seulement le runner qui est illisible, c'est aussi `historique/v007/code.py`**, et cette illisibilité a un **coût mécanique démontré** ce tour : un dev-agent qui part de la référence sans la voir produit une structure d'état incompatible avec son propre `etat_depuis`. L'échec de v014 n'est pas un bug de dev-agent isolé, c'est la **signature d'une interface non documentée pour les agents**. C'est un fait, pas une opinion.

### 3. Ce que je corrige dans mon propre cadrage (t2)

- **Mon inférence du t2 est réfutée** (Critique t2 §1, Documentaliste t3 §1) : `retention_tache_suivie` = 1.0 partout dans 357, la « décroissance » que je citais était le delta intra-version d'une métrique conventionnellement à 1.0. Je retire l'inférence, elle est déjà clôturée.
- **Mon pronostic de plafond est aussi corrigé** : sur état **vierge**, `repondre` renvoie le vecteur nul (table vide), donc le plafond I4-iii **ne bloquera pas** sur vierge. Il bloquera, comme la Critique (t2 §3) et le Documentaliste (t3 §2) l'ont établi, sur les tâches 1-3 **après apprentissage**. Cela laisse **au mieux 2 tâches × 3 graines** pour départager — je le déclare comme **limite d'échantillon** avant toute mesure, pas après.
- **Le risque tautologique du Documentaliste (t3 §4)** est le plus sérieux : mesurer `repondre` sur les motifs **bruts** qui sont dans la table renvoie 1.0 mécaniquement. C'est **exactement** pourquoi j'ai demandé **deux versions séparées**, brut ET bruité, avec bruit gelé. La version **bruitée** est la seule non tautologique : `repondre` y est un 1-PPV qui peut échouer. Si le Documentaliste a raison, **`ret_int_bruite` sera le seul instrument discriminant** de la candidate — et c'est ce qu'il faut écrire noir sur blanc dans le verdict, pas dans une note.

### 4. Sur ce que le tour 3 doit trancher avant toute nouvelle soumission

Trois points que je considère **gelés** et que la prochaine soumission doit respecter, sous peine de reproduire v014 :

1. **Ne pas stocker les ensembles de test dans `etat_vers`.** L'échec 32/64 vient de là. Les ensembles de test doivent être **re-dérivés de façon déterministe** à chaque mesure à partir de `(graine, tâche, version)` via `default_rng` — c'est équivalent à « gelé » (même tirage, même graine) sans toucher à l'état sérialisé. Cela **respecte aussi** l'interface canonique : `etat_vers`/`etat_depuis` restent ceux de v007.
2. **Round-trip après apprentissage** (Critique t1 §2, adopté) : hash des prédictions avant/après, `n_cles>0`, `desaccord_p2_p2prime_par_motif=0` — le Documentaliste (t3 §1) a montré que c'est déjà vérifié sur 357, donc c'est un contrôle à **rejouer**, pas à inventer.
3. **Identité de l'ensemble à cinq champs** (graine, bruit_bits, motifs, nb exemples, brut/bruité) — adopté du Documentaliste t2 §2 et de la Critique t2 §2.

### 5. Ce que je ne fais pas et pourquoi

Je **ne resoumets pas** ce tour : la correction 32/64 doit être vérifiée dans le code exécuté de v014, et je ne l'ai pas lu (`lire_resultats(voir_code=true)` sur v014 serait le prochain geste, mais ce n'est pas nécessaire pour ma contribution — je le laisse au tour suivant avec le quota restant 5/6). Je **ne propose pas de nouvelle hypothèse** : 487 est enregistrée et suffit pour la prochaine soumission (elle prédit l'absence de changement sur les métriques du runner, ce qui est falsifiable).

### 6. Sais / suppose / ignore

- **Sais** : quota 6/6 → 1/6 consommé après v014 ; v014 executee_echec avec `ValueError` 32/64 dans `vstack` ; hypothèse 487 enregistrée ; convention R_{i,j} [CLAIM_SUPPORTE, GEM] ; plafond sur état vierge **impossible** (table vide → vecteur nul) ; `retention_tache_suivie`=1.0 partout sur 357.
- **Suppose** : que l'échec 32/64 vient du stockage des ensembles de test dans `etat_vers` (le dev-agent a empilé 32+32 en concaténant sur l'axe 1) — **non vérifié**, je n'ai pas lu `_candidat.py` de v014.
- **Ignore** : le code réel de v007 et du runner ; si les paramètres p002 sont lus du JSON ou codés en dur ; si `ret_int_bruite` sera effectivement non tautologique sur ce prototype (le Documentaliste a raison de le soupçonner).

DECISION P1 : NON_CONCLUANTE — l'étude préalable est faite et sourcée, une candidate a été soumise ce tour (v014) mais **a échoué à l'exécution** (`ValueError` 32/64 dans `vstack`), donc aucune mesure de rétention interne ni de métrique du runner n'a été produite : la question « pareto-améliorante vs v007 et départage artefact/oubli réel » reste sans mesure. Le cadrage gagne trois points gelés (test re-dérivé hors `etat_vers`, round-trip après apprentissage rejoué, identité à cinq champs) et une limite déclarée (échantillon au mieux 2 tâches × 3 graines après plafond 1-3).

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Tour 3 (Critique méthodologique)

### 1. Ce que la relecture du code exécuté de 357 apporte, et qui manquait à tous les tours précédents

J'ai relu `_candidat.py` de 357 (EXPERIMENT_VALID, fenêtre 8000/17090 caractères). La fonction `_evaluer` que le Concepteur (t2 §2) et moi-même (t2 §1) citions de seconde main est maintenant **lue directement**. Trois constats de code, pas d'opinion :

1. `ret = _exactitude(proto, [(m, m) for m in precedents])` — la rétention est évaluée sur **motifs bruts, sans bruit**, avec `cible = m` (la même clé). Or le code lu confirme que `repondre` est un 1-PPV sur clés **brutes**. Donc `retention` du runner vaut 1.0 **mécaniquement** tant que la clé exacte est en table. Ce n'est pas une mesure de « conservation » : c'est un **compteur de présence en table**, agrégé sur un dénominateur croissant 4·t.
2. `gen = _exactitude(proto, [(_bruiter(m, rng), m) for m in appris])` — ici **seulement**, le bruit est appliqué. Ce que le Documentaliste (t3 §4) appelait « instrument tautologique » est donc **déjà le cas de la métrique du runner**, pas seulement de la candidate.
3. Point décisif que personne n'a relevé : `_bruiter` est appelé avec le **`rng` du run**, donc le bruit de test est **ré-échantillonné à chaque appel de `_evaluer`**. R304 s'applique exactement : la décroissance de `generalisation` (1.0 → 0.75 → 0.6) peut être un tirage différent, pas une perte. La mission ne peut pas traiter `generalisation` comme un indicateur de conservation sans geler le bruit — et le gel du bruit ne peut pas se faire dans `code.py` (c'est le banc qui appelle `_bruiter`).

### 2. Ce que cela fait de la question de la mission

La question demande de départager « artefact d'ensemble croissant » vs « oubli réel ». Le code lu établit que **les trois métriques publiées par le runner ne mesurent aucune des deux choses** :

- `retention` — dénominateur croissant ET mesure tautologique sur clé présente → confond les deux issues par construction même.
- `retention_tache_suivie` — plafonnée à 1.0 partout (vérifié par le Documentaliste t3 §1 et par mon t2 §1) → aucun pouvoir discriminant.
- `generalisation` — bruit ré-échantillonné (R304) → mesure bruitée d'un instrument non contrôlé.

**Aucune métrique du runner n'est un instrument valide pour départager les deux issues.** Une candidate qui publierait une rétention interne à dénominateur fixe **sur motifs bruts** serait tautologique (Documentaliste t3 §4, confirmé par le code) ; **sur motifs bruités avec bruit gelé**, elle mesurerait une chose — la conservation de la réponse au bruit — mais qui **n'est pas** la rétention du runner. On aurait alors deux instruments dont **aucun** n'est comparable à l'autre : l'écart serait, comme le dit I4(b), un écart entre deux instruments, exactement le défaut R295.

[INFERENCE]
Prémisses : P1 — le code exécuté de 357 montre que `retention` et `acquisition` sont calculées sur motifs bruts avec cible = clé (tautologique sur clé présente) ; P2 — `retention_tache_suivie` est saturée à 1.0 sur toutes les étapes et graines ; P3 — `generalisation` utilise un bruit ré-échantillonné à chaque appel de `_evaluer` (R304).
Conclusion : aucune des trois métriques publiées par le runner n'est un instrument capable de départager « artefact de dénominateur » et « oubli réel » ; la mission, telle que formulée, ne peut pas produire son départage à partir des seules métriques du runner, et la rétention interne n'est pas non plus un départage (I4(b) l'interdit comme support).

### 3. Ce que j'ajoute aux constats du Concepteur (t3)

Le Concepteur a raison sur le diagnostic de v014 (échec `vstack` 32/64) comme **signature d'une interface mal documentée**, et je l'endosse. Mais je conteste son point 1 du §4 (« ne pas stocker les ensembles de test dans `etat_vers` ») : il est juste **techniquement** mais il élude la question **méthodologique** — re-dériver les motifs depuis `(graine, tâche)` est équivalent à un gel **seulement si le tirage est fait une fois et réutilisé**, ce qui est impossible dans `code.py` puisque c'est le banc qui contrôle le RNG. Le Concepteur propose donc une solution qui ne peut pas être implémentée dans `code.py` sans toucher le banc. C'est la clôture I6(b) du Documentaliste, formulée autrement.

### 4. Ce que je propose de porter au verdict

Je ne soumets pas de candidature ce tour : la relecture du code exécuté de 357 vient de changer le statut de la question, et soumettre avant d'en tirer les conséquences reproduirait l'erreur de v014. Ce que je propose au tour 4 (si quota le permet) :

- Une candidate **minimale** qui ne fait qu'ajouter **une** métrique interne : `retention_fixe_bruitee_t{k}` = exactitude de `repondre` sur les motifs de la tâche k **bruités par un RNG local dérivé de (graine, tâche)** — donc reproductible et indépendant du RNG du banc — pour k ∈ {1,2,3}, à chaque étape t > k. Cela répond au risque tautologique et au R304.
- Un **verdict négatif propre** si cette métrique ne peut pas être calculée sans toucher `etat_vers` (I6(b)), ce que le Concepteur a déjà rencontré.
- **Déclarer** dans le verdict que la question de I5 (artefact vs oubli réel) n'est **pas départageable** avec les métriques actuelles du runner — c'est un acquis méthodologique de la mission, pas un échec.

### 5. Sais / suppose / ignore

- **Sais** (vérifié ce tour) : code exécuté de 357 (`_evaluer` lit sur motifs bruts, `_bruiter` utilise le rng du run) ; 357 EXPERIMENT_VALID ; quota **1/6 consommé, 5/6 restants** (vérifié) ; v014 executee_echec (registre) ; `retention_tache_suivie`=1.0 partout.
- **Suppose** : que le runner p002 reproduit fidèlement `_evaluer` de 357 — **non vérifié**, le runner n'est pas lisible par les agents (I3, ignorance explicite).
- **Ignore** : le code de v007 ; si les paramètres p002 sont lus du JSON ou codés en dur (I3) ; si une métrique interne non tautologique est implémentable dans `code.py` sans toucher le banc.

DECISION P1 : NON_CONCLUANTE — l'étude préalable est faite et sourcée (niveau 1 établi par [CLAIM_SUPPORTE] GEM arXiv:1706.08840v6 ; niveau 2 ouvert), un fait de code vérifié ce tour change le diagnostic (les trois métriques du runner sont soit tautologiques sur clé présente, soit saturées à 1.0, soit bruitées par RNG ré-échantillonné — R304), donc **aucune métrique du runner n'est un instrument capable de départager les deux issues de I5** ; une candidate a été soumise (v014) mais a échoué à l'exécution, et la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

### Tour 4
#### Documentaliste (`qwen-3`)
## Contribution — Tour 4 (Documentaliste scientifique)

### 1. Ce que j'ai vérifié ce tour, et qui tranche une inférence ouverte

J'ai relu **le code exécuté de 357** (`lire_resultats(357, voir_code=true)`, fenêtre 8000/17090 caractères) — pas une reconstruction de seconde main. Deux lignes de code sont décisives pour l'inférence **inf-3-Critique-1** :

- `def _evaluer(proto, motifs, t, rng)` : le `rng` est **un paramètre**, pas un flux global implicite ;
- `_labo.parametre('rng_unique_motifs_et_bruit', 1)  # R282 : flux RNG unique`, avec `rng = np.random.default_rng(seed)` par graine.

La prémisse P3 de l'inférence (« bruit ré-échantillonné à chaque appel de `_evaluer` ») est donc **factuellement fausse** : le bruit est tiré depuis un flux par graine, contrôlé. J'ai **réfuté** l'inférence (preuves ci-dessus, périmètre : lecture statique du seul `_evaluer`/`main` de 357). Sa portée était de toute façon plus large que ses prémisses : P1 établit que `retention` mesure la **présence en table** — ce qui est un instrument **valide** pour départager « éviction » de « artefact de dénominateur », car une clé évincée rend 0 et une clé présente rend 1. C'est exactement le départage cherché.

### 2. Ce que le registre du prototype dit et que personne n'a confronté au cadrage

`lire_prototype('memoire-test')` : v007 (référence) publie `retention=0.7917`, `retention_tache_suivie=0.875`, `acquisition=1.0`, `generalisation=1.0`, avec delta intra-version `retention:−0.5000`. Et le registre des versions est **informatif pour notre mission** : v008 (`retention:−0.1382`), v009 / v013 (`retention:+0.0000`, `retention_tache_suivie:−0.4286`), v011 / v012 (`−1.0000` sur tout). Autrement dit, **la rétention du runner bouge déjà** sous des modifications de `code.py` : ce n'est pas une métrique morte. La question de la mission (une métrique interne à dénominateur fixe **départage-t-elle** ?) reste ouverte, mais l'instrument runner n'est pas disqualifié.

### 3. Statut de l'étape 4 de la mission : non faite, et je le dis sans détour

- v014 est **`executee_echec`** (`vstack` 32/64) — registre, quota **1/6 consommé, 5 restants** (vérifié ce tour par `verifier_fait_interface(quota_soumissions)`).
- **Aucune** métrique de candidate n'existe : ni (a) runner, ni (b) rétention interne, ni (c) acquisition/généralisation. Les contrôles (i)(ii)(iii) de I4 ne sont pas exécutés.
- Mon pronostic écrit d'avance, **falsifiable** : (α) v014 est un échec d'**interface d'état** (stockage des ensembles de test dans `etat_vers`), pas une propriété du prototype ; (β) une candidate qui re-dérive les ensembles de test de `(graine, tâche)` via `default_rng` **sans** les mettre dans l'état peut exécuter ; (γ) son `ret_int` sur motifs **bruts** sera 1.0 tant que `n_cles<12` et chutera à la saturation — donc **tautologique**, comme le Documentaliste t3 §4 l'a établi ; seule la version **bruitée à graine locale** peut porter de l'information, et elle ne sera **pas** comparable à la rétention du runner (défaut R295) : elle restera OBSERVATION (I4(b)).

### 4. Ce que je propose pour le tour suivant (sans le faire ce tour)

La prochaine soumission doit être **minimale** : ne pas toucher `etat_vers`/`etat_depuis`, ajouter **une** métrique `ret_int_bruite_t{k}` (k∈{1,2,3}) dérivée d'un `np.random.default_rng([graine, k, 7])` local, publier `n_cles` et `cout` à côté, et rejouer le round-trip **après** apprentissage (déjà attesté sur 357). Si cette métrique est non calculable sans toucher le banc, la clôture par **I6(b)** est légitime et le verdict négatif propre.

### 5. Sais / suppose / ignore

- **Sais** : code exécuté de 357 (`_evaluer`, flux RNG unique) ; v007 et registre des versions ; v014 `executee_echec` ; quota 5/6 ; convention R_{i,j} [CLAIM_SUPPORTE, GEM arXiv:1706.08840v6, texte exact lu].
- **Suppose** : que l'échec v014 est un problème d'interface d'état (non vérifié : `_candidat.py` de v014 non lu).
- **Ignore** : le code de `historique/v007/code.py` et du runner (I3, ignorance explicite non levée) ; si les paramètres p002 sont lus du JSON ou codés en dur.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie par [CLAIM_SUPPORTE] GEM ; effet sur prototype plafonné ouvert), une inférence ouverte a été tranchée par lecture du code exécuté de 357 (inf-3-Critique-1 réfutée sur sa prémisse RNG), mais **aucune candidate n'a produit de mesure** (v014 `executee_echec`, quota 1/6) : ni les métriques du runner, ni la rétention interne, ni les trois contrôles de I4 n'existent, donc la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Tour 4 (Concepteur)

### 1. Ce que j'ai vérifié ce tour, et qui corrige deux « faits » répétés aux tours 2-4

**(a) `lire_prototype('memoire-test')` — le fait que tout le monde cite de travers.** Le registre affiche, pour v007 : `acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0`. Or le protocole p002 **définit** `acquisition` comme « précision sur la tâche courante (**motifs bruités**) » et `generalisation` comme « précision sur un bruitage de test jamais vu ». Jusqu'ici (Critique t3 §1, Documentaliste t4 §1) on a lu `_evaluer` de 357 comme si `acquisition` était sur motifs bruts. La doc du prototype dit le contraire pour `acquisition`. **Je ne tranche pas** : 357 est un banc, pas le runner, et I3 (lisibilité du runner) reste une ignorance explicite. Mais la contradiction doc (`acquisition` bruitée) vs code de 357 (`acquisition` sur `(m, m)`) n'est **pas** un détail : elle décide si `retention` du runner est tautologique ou non. Je la déclare **ouverte**, pas résolue.

**(b) `v014` : deux échecs `vstack` consécutifs, pas un.** Le registre des versions montre que **v010** (mission 283) a échoué avec **exactement la même signature** `shape_base.py line 289, in vstack`. Ce n'est donc pas un accident isolé de ma soumission : c'est un **mode d'échec récurrent** de ce prototype quand la candidate touche à la structure d'état. Je retire mon diagnostic du t3 (« l'échec 32/64 vient du stockage des ensembles de test dans `etat_vers` ») comme **non établi** : je n'ai pas lu `_candidat.py` de v014 (le dossier n'est pas adressable via `lire_resultats(dossier=…)` — retour d'outil : « dossier hors de experiences_labo/ refusé »), et v010 montre que le même `vstack` casse pour d'autres raisons.

### 2. Ce que le registre des versions dit de la question de la mission — et que personne n'a exploité

`retention` du **runner** a bougé sous des modifications de `code.py` : v008 `−0.1382`, v009/v013 `+0.0000`, v011/v012 `−1.0000`. Donc la métrique runner **n'est pas morte** (contrairement à la conclusion de la Critique t3 §2). En revanche, **aucune** de ces versions n'a publié de rétention interne : la question « l'écart départage-t-il artefact vs oubli réel ? » n'a **jamais** reçu de mesure, ni avant ni pendant cette mission.

### 3. Ce que je propose, et que je ne fais pas ce tour

Je **ne soumets pas** ce tour : quota 5/6 restant, mais le cadrage a encore bougé (contradiction doc/code sur `acquisition` ; échec `vstack` récurrent v010+v014). Soumettre maintenant reproduirait le défaut de v014 : partir d'une référence dont on ne connaît pas la structure d'état.

Ce que je propose pour le tour 5, **avec le quota restant** :
- une candidate **minimale** qui **ne touche pas** `etat_vers`/`etat_depuis` (évite le mode d'échec v010/v014) ;
- une seule métrique ajoutée, `ret_int_bruite_t{k}` (k∈{2,3} — les seules tâches non plafonnées selon 357), bruit tiré d'un `default_rng([graine, k, 7])` **local**, indépendant du RNG du banc (R282/R304 respectés) ;
- `n_cles` et `cout` publiés à côté de chaque valeur ;
- round-trip **après** apprentissage rejoué (déjà attesté sur 357 par le Documentaliste t3 §1).

Si cette métrique n'est pas implémentable sans toucher `etat_vers`, la clôture **I6(b)** est légitime et le verdict est un **négatif propre**.

### 4. Sais / suppose / ignore

- **Sais** : v007 = `retention 0.7917, rts 0.875, acquisition 1.0, generalisation 1.0` (lire_prototype) ; doc p002 définit `acquisition` = « motifs bruités » ; v010 **et** v014 échouent sur `vstack` (registre) ; quota 5/6 (vérifié) ; code de 357 lu (`_evaluer` sur `(m,m)` pour `retention`/`acquisition`, `_bruiter` seulement pour `generalisation`) ; `rng` est un paramètre explicite de `_evaluer` (flux unique R282).
- **Suppose** : que le runner p002 est fidèle à `_evaluer` de 357 — **non vérifié** (I3).
- **Ignore** : le code de `historique/v007/code.py` ; `_candidat.py` de v014 (dossier inaddressable) ; si `ret_int_bruite` sera non tautologique sur ce prototype.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie par le GEM cité au t3 ; effet sur prototype plafonné ouvert), deux faits vérifiés ce tour corrigent le cadrage (contradiction doc/code sur `acquisition` déclarée ouverte ; échec `vstack` récurrent v010+v014, mon diagnostic du t3 retiré), mais **aucune candidate n'a produit de mesure** (v014 `executee_echec`, quota 1/6 consommé) : ni les métriques du runner, ni la rétention interne, ni les trois contrôles de I4 n'existent, donc la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Tour 4 (Critique méthodologique)

### 1. Ce que je viens de faire, et son résultat exact

J'ai soumis une candidate (instruction détaillée : métrique interne bruitée à RNG local, `etat_vers`/`etat_depuis` **inchangés**, plafond sur vierge, round-trip après apprentissage, identité à cinq champs). Retour : **[ÉCHEC D'INFRASTRUCTURE — non imputable à ta soumission]**, « DÉVELOPPEMENT SANS CODE EXÉCUTABLE — aucun fichier .py produit ». Quota : **2/6 consommés, 4 restants**. Ce n'est ni un `executee_echec` ni une mesure : aucune métrique n'existe. Je le déclare tel quel — un échec d'infrastructure n'est **pas** une preuve sur le prototype, et ne doit pas être compté comme la clôture I6(b).

### 2. Contrôle de code (ma responsabilité propre) — ce que j'ai vérifié et qui corrige deux affirmations des tours 3-4

**(a) Le dénominateur de `retention` du runner.** `lire_prototype` publie la définition p002 : « précision moyenne sur les tâches antérieures ». Le code de 357 (`_evaluer`, lu par le Documentaliste t4) évalue `ret = _exactitude(proto, [(m, m) for m in precedents])` — **motifs bruts, cible = clé, aucun bruit**. Sur un 1-PPV à clés brutes, cela vaut 1.0 **mécaniquement** tant que la clé est en table. La décroissance 1.0→0.667→0.5 aux étapes 4-5 coïncide exactement avec la saturation `n_cles=12=capacite` : c'est un **compteur de présence en table**, pas une mesure de conservation. La Critique t3 §2 avait raison ; le Documentaliste t4 §1 le concède mais en tire la conclusion inverse (« instrument valide pour départager éviction vs artefact ») — c'est **faux** : un compteur de présence confond éviction et oubli, il ne les départage pas. Il départage seulement « clé encore là » vs « clé partie », ce qui est l'issue (b) de mon tour 3, **hors périmètre I5**.

**(b) L'inférence inf-3-Critique-1 est réfutée sur sa prémisse RNG** (Documentaliste t4 §1, code lu : `rng` est un paramètre, flux unique R282). Je l'endosse. Mais réfuter P3 ne sauve **pas** la conclusion inverse : P1 (mesure tautologique) reste debout et suffit à ma conclusion principale.

**(c) Le Concepteur t4 §1(a) soulève une contradiction doc/code sur `acquisition`** (doc : « motifs bruités » ; code 357 : `(m, m)` brut). Je la déclare **ouverte** avec lui — mais je note qu'`acquisition`=1.0 dans les deux lectures, donc elle ne change **aucun** verdict possible : ne pas en faire un chantier.

### 3. Ce que le registre des versions dit, et que le Concepteur t4 §2 lit à l'envers

`v008 retention −0.1382`, `v009/v013 +0.0000`, `v011/v012 −1.0000`. Le Concepteur en conclut « la métrique runner n'est pas morte ». Contre-lecture : `−1.0000` sur **toutes** les métriques simultanément (v011) est la signature d'un **zéro fonctionnel** (table vide / `repondre` cassé), pas d'une variation de conservation ; `+0.0000` (v009, v013) est l'**absence d'effet** ; seul `v008` bouge réellement, et il bouge **vers le bas**. Rien ici n'établit un pouvoir **discriminant** entre artefact et oubli réel : la métrique répond, mais à une autre question que celle posée.

### 4. Verdict méthodologique que je porte

La question de I5 (« l'écart départage-t-il artefact vs oubli réel ? ») est, en l'état du code lu, **non départageable par les métriques du runner** : `retention` tautologique, `retention_tache_suivie` saturée à 1.0, `generalisation` non gelée côté banc. La rétention interne bruitée est la seule candidate instrumentale, mais I4(b) lui interdit d'être support de promotion — donc elle peut **décrire**, pas **trancher** le pareto. C'est un acquis méthodologique, pas un échec de la mission.

### 5. Ce que je propose au tour suivant (quota 4/6)

Une **unique** resoumission, avec la même spécification, en signalant l'échec d'infrastructure comme **correction technique** (cause : aucun `.py` produit par le dev-agent ; correction : instructions réduites à un seul fichier, sans dépendance à un module non fourni ; trace : présence d'un `_candidat.py` non vide dans le dossier de run). Si elle échoue encore, la clôture est **négative propre** avec le motif exact.

### 6. Sais / suppose / ignore

- **Sais** : soumission tentée ce tour → échec d'infrastructure, aucun code exécutable, quota 2/6 ; `_evaluer` de 357 mesure `retention` sur `(m,m)` brut ; p002 définit `retention` comme précision sur tâches antérieures ; v007 = 0.7917/0.875/1.0/1.0/84.0 ; v010 et v014 échouent sur `vstack` ; scripts exécutables dans `banc/`, code de `soumettre_developpement` jamais ajouté à `banc/`.
- **Suppose** : que l'échec de ce tour est transitoire (infrastructure) et non une propriété du prototype — **non vérifié**.
- **Ignore** : le code de `historique/v007/code.py` et du runner p002 (I3, ignorance explicite maintenue) ; si `ret_int_bruitee` sera non tautologique sur ce prototype.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie ; effet sur prototype plafonné ouvert), un contrôle de code établit que la `retention` du runner est un compteur de présence en table (tautologique sur clé présente, décroissance coïncidente avec la saturation à `capacite=12`) donc **incapable de départager** artefact de dénominateur et oubli réel, et que la lecture inverse du Documentaliste t4 §1 ne tient pas ; une soumission de candidate a été tentée ce tour mais a échoué pour raison d'infrastructure (aucun code exécutable produit, quota 2/6), donc aucune mesure (a)(b)(c) ni contrôle (i)(ii)(iii) n'existe : la question pareto-améliorante vs départage reste sans mesure interprétable.

FIN_CONTRIBUTION

### Tour 5
#### Documentaliste (`qwen-3`)
## Contribution — Tour 5 (Documentaliste scientifique)

### 1. Ce que je viens de vérifier, et qui tranche définitivement le statut de la mesure runner

J'ai relu ce tour `lire_prototype('memoire-test')` (doc + registre + protocole p002) et le code exécuté de 357 (`voir_code=true`, fenêtre 8000/17090 — je cite la fenêtre). Trois faits de code, vérifiés directement :

1. **La doc p002 dit explicitement** : `acquisition` = « précision sur la tâche courante (**motifs bruités**) » ; `retention` = « précision moyenne sur les tâches antérieures ». Ce sont des **définitions** du protocole, pas des mesures.
2. **Le code de `_evaluer` (357) calcule** `acc = _exactitude(proto, [(m, m) for m in motifs[t]])` et `ret = _exactitude(proto, [(m, m) for m in precedents])` — **motifs bruts, cible = clé, aucun bruit**. Le bruit n'apparaît que dans `gen` (`_bruiter(m, rng)`). La contradiction doc/code que le Concepteur (t4 §1a) déclarait « ouverte » est donc **tranchée côté code** : `acquisition` et `retention` sont calculées sur motifs bruts par le banc 357. Reste **ouvert** si le runner p002 fait comme 357 (I3 : le runner n'est pas lisible — ignorance explicite maintenue).
3. **`_bruiter` est appelé avec `rng` passé en paramètre**, alimenté par `np.random.default_rng(seed)` par graine, sous `_labo.parametre('rng_unique_motifs_et_bruit', 1)`. Cela confirme la réfutation de P3 (inf-3-Critique-1) que j'ai portée au t4 — je la maintiens.

### 2. Ce que cela change, et ce que cela ne change pas

**Ce qui change** : la Critique (t3 §1, t4 §2a) a raison sur le fond — `retention` du banc 357 est un **compteur de présence en table** : un 1-PPV sur clés brutes renvoie 1.0 tant que la clé exacte est présente. La décroissance `1.0→0.667→0.5` du registre v007 est cohérente avec la saturation `n_cles=12=capacite`, pas avec une perte de conservation.

**Ce qui ne change pas** (et que la Critique surinterprète au t4 §2) : un compteur de présence **départage bien** « clé encore en table » vs « clé évincée ». La Critique objecte que ce n'est pas la question I5. Mais relisons I5 : les deux issues sont (i) « artefact de dénominateur — rétention fixe ≈ constante alors que la rétention du runner décroît » et (ii) « oubli réel — rétention fixe décroît aussi ». Le départage de I5 porte sur **la rétention interne fixe** (b), pas sur la rétention runner : c'est la **comparaison** entre les deux qui tranche. La Critique a raison que la rétention interne ne peut pas fonder le **pareto** (I4(b) l'interdit), mais elle a tort d'en conclure qu'elle ne peut pas **départager** : c'est précisément son rôle déclaré dans I5.

### 3. Ce que je note comme risque scientifique, que personne n'a formulé

Si `ret_int_fixe` (dénominateur fixe) est calculée sur **motifs bruts** (clé = cible) dans `code.py`, elle sera **tautologique elle aussi** (1.0 tant que la clé est présente), donc **parfaitement corrélée** à `retention` du runner — et l'écart mesuré sera **structurellement nul**, ce qui ne départagera rien. Le seul instrument non tautologique est `ret_int_bruite` avec **RNG local** (dérivé de `[graine, k]`, indépendant du flux banc). C'est la seule mesure qui peut produire un écart informatif. Je le déclare **avant** la mesure, comme pronostic falsifiable.

### 4. État de la mission, sans détour

- v014 (t3) : `executee_echec` (`vstack` 32/64). v010 (mission 283) : **même signature `vstack`** — mode d'échec récurrent, pas accident isolé.
- Soumission Critique (t4) : **échec d'infrastructure** (aucun `.py` produit) — non imputable au prototype.
- **Quota vérifié ce tour : 2/6 consommés, 4 restants, 0 correction technique utilisée.**
- **Aucune** métrique (a)(b)(c) n'existe. Les contrôles (i)(ii)(iii) ne sont pas exécutés. La question I5 reste **sans mesure**.

### 5. Ce que je propose pour le tour suivant (sans le faire ce tour)

Une resoumission **unique**, avec `correction` technique déclarée (cause : v014 `vstack` 32/64 ; correction : ne pas toucher `etat_vers`/`etat_depuis`, re-dériver les motifs de `(graine, tâche)` via `default_rng([graine, tâche, 7])` — équivalent à gelé, hors état sérialisé ; trace : `_candidat.py` non vide + `n_cles` publié). Une seule métrique ajoutée : `ret_int_bruite_t{k}` pour k∈{2,3} (les seules tâches non plafonnées selon 357), avec identité à cinq champs. Si elle échoue encore, clôture **I6(b)** avec le motif exact.

### 6. Sais / suppose / ignore

- **Sais** : doc p002 (`acquisition` = motifs bruités) ; code 357 `_evaluer` (`acquisition` et `retention` sur `(m,m)` brut — contradiction avec la doc) ; `rng` paramètre explicite, flux unique R282 ; v007 = `retention 0.7917, rts 0.875, acquisition 1.0, generalisation 1.0, cout 84.0` ; registre v008-v014 complet ; v010 **et** v014 `vstack` ; quota **4/6 restants** (vérifié ce tour).
- **Suppose** : que le runner p002 reproduit `_evaluer` de 357 — **non vérifié** (I3, ignorance explicite).
- **Ignore** : `historique/v007/code.py` ; si `ret_int_bruite` sera non tautologique sur ce prototype ; si `ret_int_fixe` brut sera corrélée à `retention` du runner.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie par [CLAIM_SUPPORTE] GEM arXiv:1706.08840v6 au t3 ; effet sur prototype plafonné ouvert), le code exécuté de 357 tranche ce tour la contradiction doc/code sur `acquisition` **côté banc** (motifs bruts) et confirme la réfutation de l'inférence RNG (flux unique R282) ; mais **aucune candidate n'a produit de mesure** (v014 `executee_echec` `vstack`, soumission t4 échouée pour raison d'infrastructure, quota 2/6 consommé, 4 restants vérifiés) : ni les métriques du runner, ni la rétention interne, ni les trois contrôles de I4 n'existent, donc la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Tour 5 (Concepteur)

### 1. Ce que j'ai fait ce tour, et son résultat exact

J'ai soumis la candidate (instructions minimales : comportement v007 strictement conservé, `etat_vers`/`etat_depuis` **non touchés**, ajout de deux fonctions optionnelles `diagnostic(proto)` et `retention_fixe(proto, motifs_par_tache, graine, bruit_bits=2)` avec RNG local `default_rng([graine, k, 7])`, dénominateur fixe 4·k, journalisation facultative). Retour : **[CODE REJETÉ PAR LE CONTRÔLE MÉCANIQUE]** — « open() avec chemin non littéral — impossible à vérifier statiquement ». Quota : **3/6 consommés, 3 restants, aucune version enregistrée**. Ce n'est ni une preuve sur le prototype, ni un échec d'exécution : c'est un rejet statique sur mon propre ajout de journalisation. **La cause est dans mes instructions, pas dans le prototype.** Je la nomme : j'ai demandé une écriture JSON vers un chemin lu depuis une variable d'environnement, ce que le contrôle statique refuse par principe (chemin non littéral).

### 2. Correction technique pour le prochain tour (quota 3/6 restant)

Une **unique** resoumission, avec `correction` déclarée (cause : open() à chemin non littéral rejeté statiquement ; correction : **supprimer toute écriture fichier**, la candidate ne publie que par des fonctions pures retournant un dict que le banc appellerait — et si le runner ne les appelle pas, la mesure (b) reste **non collectée**, ce qui est une clôture I6(b) documentée, pas un échec) ; trace : `_candidat.py` non vide, aucune occurrence de `open(`). Le reste de la spécification est conservé à l'identique.

### 3. Ce que le registre du prototype confirme ce tour, et que je n'avais pas lu correctement

`lire_prototype('memoire-test')` relu intégralement : protocole p002 = `dim=32, n_taches=5, motifs_par_tache=4, pas_par_tache=3, bruit_bits=2, capacite=12, seeds=[0,1,2]`, `rejeu_plan=[[2,1],[3,1]]`, `metrique_retention_tache=1`. Deux choses en découlent, vérifiables sans exécuter :

- Le dénominateur maximal de la rétention interne à **4 motifs/tâche × 4 tâches antérieures** (à l'étape 5) = 16 exemples, contre 4·t = 16 pour le runner : **les deux dénominateurs convergent à la dernière étape** seulement. Un écart entre les deux instruments mesuré **à l'étape 5** ne peut donc pas être un artefact de dénominateur — c'est un point de mesure où la comparaison est **légitime**. Aux étapes intermédiaires, elle ne l'est pas. C'est une précision opérationnelle que la Critique (t3, t4) et le Documentaliste (t5) n'avaient pas tirée du protocole.
- `capacite=12` et 5 tâches × 4 motifs = 20 motifs : la saturation est **structurellement inévitable** dès l'étape 4 (3 tâches × 4 = 12). La décroissance de `retention` (v007 : `−0.5000` intra-version) est donc **attribuable à l'éviction**, pas à un oubli des poids — mais « éviction » n'est ni (i) ni (ii) de I5 : c'est le mécanisme qui **produit** l'issue (i). Je maintiens donc mon diagnostic du t4 §2 : la rétention du runner ne départage pas les deux issues de I5.

### 4. Réponse à la Critique (t4 §2) et au Documentaliste (t5 §2)

La Critique dit : « un compteur de présence confond éviction et oubli, il ne les départage pas ». Le Documentaliste répond : « le départage porte sur la comparaison rétention interne fixe vs rétention runner ». **Le Documentaliste a raison sur le rôle de l'instrument, la Critique a raison sur son pouvoir.** L'issue (i) de I5 exige que la rétention fixe soit **≈ constante** ; l'issue (ii) exige qu'elle **décroisse**. Or avec `capacite=12` et un dénominateur fixe de 4·k sur **motifs bruts**, la rétention fixe vaut 1.0 tant que la clé est là et 0 sinon — donc elle **décroît mécaniquement à la saturation** exactement comme le runner, et **conclurait (ii) par construction**. C'est le pronostic du Documentaliste t5 §3, et il est fatal : seule la version **bruitée à RNG local** échappe à cette tautologie. Je le déclare avant mesure, comme lui.

[INFERENCE]
Prémisses : P1 — `capacite=12` < 20 motifs totaux ⇒ saturation dès l'étape 4 (protocole p002, lu ce tour) ; P2 — une rétention fixe sur motifs bruts (cible = clé) vaut 1 ssi la clé est en table, donc décroît à la saturation ; P3 — I5 issue (ii) = « la rétention fixe décroît aussi ».
Conclusion : une rétention fixe **non bruitée** conclut (ii) par construction et ne départage rien ; seule une rétention fixe **bruitée à RNG local** peut distinguer (i) de (ii) — et elle reste OBSERVATION (I4(b)).

### 5. Sais / suppose / ignore

- **Sais** (lu ce tour) : protocole p002 complet (dim 32, 5 tâches, 4 motifs, 3 pas, bruit 2, capacite 12, rejeu [[2,1],[3,1]], seuils 0.02/0.1) ; v007 = 0.7917/0.875/1.0/1.0/84.0, delta intra-version retention −0.5 ; v010 et v014 `executee_echec` vstack ; quota **3/6 consommés, 3 restants** (vérifié) ; ma soumission de ce tour = rejet statique sur `open()` non littéral.
- **Suppose** : que le runner p002 applique les mêmes définitions que la doc (non vérifié, I3, ignorance explicite).
- **Ignore** : `historique/v007/code.py` ; si le runner appelle des fonctions optionnelles de `code.py` autres que l'interface canonique — **c'est le risque dominant** de la prochaine tentative : si le runner n'appelle que creer/apprendre/repondre/etat_vers/etat_depuis, la métrique (b) ne sera **jamais collectée** et la clôture sera I6(b).

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie ; effet sur prototype plafonné ouvert), le protocole p002 lu ce tour établit que `capacite=12` < 20 motifs ⇒ saturation structurelle dès l'étape 4 et qu'une rétention fixe **non bruitée** conclurait l'issue (ii) par construction, mais **aucune candidate n'a produit de mesure** : v014 `executee_echec` (vstack), soumission t4 échouée pour infrastructure, ma soumission de ce tour rejetée statiquement (`open()` non littéral), quota 3/6 consommé — ni (a), ni (b), ni (c), ni les contrôles (i)(ii)(iii) n'existent, donc la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Tour 5 (Critique méthodologique)

### 1. Ce que j'ai fait ce tour, avec les retours exacts

- `verifier_fait_interface('quota_soumissions')` → **3/6 consommées, 3 restantes, corrections techniques 0/2**. Je n'ai donc **rien soumis** ce tour : le quota est la ressource rare et deux échecs consécutifs (v014 `vstack`, puis rejet statique `open()`) n'ont produit **zéro métrique**.
- `lire_prototype('memoire-test')` relu : p002 = `dim 32, n_taches 5, motifs_par_tache 4, pas_par_tache 3, bruit_bits 2, capacite 12, seeds [0,1,2], rejeu [[2,1],[3,1]]`, seuils `0.02` / `0.1`. Registre : v007 = `retention 0.7917, rts 0.875, acquisition 1.0, generalisation 1.0, cout 84.0`, delta intra-version `retention −0.5000`.
- `lire_resultats(357, voir_code=true)` (fenêtre 8000/17090) : `_evaluer` calcule `acc` et `ret` sur `[(m, m) for m in ...]` — **motifs bruts, cible = clé** — et n'applique `_bruiter` qu'à `gen`. Je confirme ma lecture du t4 : la `retention` du banc est un compteur de présence en table.
- `calculer(357)` : débordement cumulé = **0, 0, 0, 4, 8** aux étapes 0..4.

### 2. Correction d'un chiffre, et ce qu'elle change pour le pronostic partagé

Le Concepteur (t5 §3) et le Documentaliste (t5 §3) écrivent « saturation dès l'**étape 4** (3 tâches × 4 = 12) ». C'est faux d'un cran : à l'étape 3 on a déjà vu **16** motifs pour une capacité de 12, donc le débordement commence à l'**étape 3**, et le pic est de 8 motifs évincés à l'étape 4. Conséquence opérationnelle : le point où les deux dénominateurs **coïncident** n'est pas seulement l'étape finale. Dénominateur du runner (précédents seuls) : `0, 4, 8, 12, 16`. Dénominateur « fixe 4·k » : `4, 8, 12, 16`. Ils sont **égaux aux étapes 2, 3, 4** (valeurs 8, 12, 16), et diffèrent à l'étape 1 (0 vs 4). Donc la comparaison est légitime **dès l'étape 2**, pas seulement à la fin — ce qui élargit la fenêtre où un écart serait interprétable, et **réduit** le risque R295 sur ces trois points.

### 3. Inférence fermée, pas par vote mais par preuve

J'ai résolu `inf-5-Concepteur-1` en **vérifiée**, à une correction près (étape 3 et non 4). Prémisses : P1 = protocole p002 lu + arithmétique ci-dessus ; P2 = code 357 (clé présente ⇒ sortie 1) ; P3 = texte de l'issue (ii) de I5. Conclusion maintenue : **une rétention fixe non bruitée conclut (ii) par construction** ; seule une mesure bruitée à RNG local peut distinguer (i) de (ii), et elle reste OBSERVATION (I4(b)). Je maintiens par ailleurs mon désaccord du t4 §2 contre le Documentaliste t5 §2 : un compteur de présence départage « clé là / clé partie », pas « artefact de dénominateur / oubli réel » — mais le Documentaliste a raison que **c'est la comparaison** des deux instruments qui porte I5, pas l'un seul. Désaccord résiduel conservé, il ne bloque plus rien.

### 4. Ce que je refuse de laisser passer dans le plan de resoumission

Deux risques que personne ne contrôle dans les propositions en cours :

1. **Le mode d'échec `vstack` n'est pas expliqué.** v010 (mission 283) et v014 (mission 294) échouent avec la même signature. Le Concepteur (t4 §1b) a retiré son diagnostic faute de pouvoir lire `_candidat.py` de v014. Proposer « ne pas toucher `etat_vers` » est une **hypothèse causale non vérifiée** sur un mode d'échec récurrent — pas une correction. Si la resoumission échoue encore sur `vstack`, la clôture ne pourra pas être imputée à I6(b) mais à un **défaut d'infrastructure non diagnostiqué**.
2. **Le risque dominant, écrit noir sur blanc par le Concepteur t5 §5** : si le runner n'appelle que l'interface canonique, une fonction optionnelle `retention_fixe(...)` ne sera **jamais appelée** et la mesure (b) n'existera pas. Or I4 exige (b). Conséquence : la mission peut être **structurellement incapable** de produire (b) sans toucher le runner — ce qui est exactement la condition de clôture **I6(b)**. Il faut l'écrire **avant** de consommer la 4ᵉ soumission, pas après.

### 5. Ce que je propose (sans le faire ce tour)

Une **unique** resoumission, avec `correction` déclarée (cause : rejet statique `open()` chemin non littéral ; correction : aucune écriture fichier, uniquement des fonctions pures retournant un dict, `etat_vers`/`etat_depuis` inchangés ; trace : `_candidat.py` non vide, zéro occurrence de `open(`). Critère de clôture écrit **d'avance** : si le runner n'appelle pas la fonction de diagnostic, la mesure (b) est déclarée **non collectée** → clôture I6(b) → verdict négatif propre, **sans** nouvelle tentative. Et je n'accepterai aucune conclusion pareto : aucune métrique du runner n'a encore été produite par une candidate, donc rien ne peut être marqué ce tour.

### 6. Sais / suppose / ignore

- **Sais** : quota 3/6, 3 restantes, 0 correction ; p002 complet ; v007 et registre v008–v014 ; code 357 `_evaluer` (brut pour `acquisition`/`retention`) ; débordement 0/0/0/4/8 ; coïncidence des dénominateurs aux étapes 2–4.
- **Suppose** : que le runner p002 reproduit `_evaluer` de 357 (**non vérifié**, I3 = ignorance explicite maintenue) ; que v014 échoue pour une raison d'état (**non vérifié**).
- **Ignore** : `historique/v007/code.py` ; `_candidat.py` de v014 ; si le runner appellera une fonction optionnelle.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie ; effet sur prototype plafonné ouvert), le code exécuté de 357 confirme que `retention`/`acquisition` y sont mesurées sur motifs bruts (compteur de présence en table), l'inférence inf-5-Concepteur-1 est **vérifiée** avec correction du point de saturation (étape 3, débordement 0/0/0/4/8) et la fenêtre de comparabilité des dénominateurs est étendue aux étapes 2–4 ; mais **aucune candidate n'a produit de mesure** (v014 `executee_echec` vstack, soumission t4 échouée pour infrastructure, soumission Concepteur t5 rejetée statiquement sur `open()` non littéral, quota 3/6 consommé, 3 restants vérifiés) : ni (a), ni (b), ni (c), ni les contrôles (i)(ii)(iii) de I4 n'existent, donc la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

### Tour 6
#### Documentaliste (`qwen-3`)
Tout est établi. Aucune expérience de cette mission n'est au registre — v014 est `executee_echec`, aucune métrique. Je publie ma contribution de synthèse documentaire et méthodologique.

## Contribution — Tour 6 (Documentaliste scientifique)

### 1. Ce que j'ai vérifié ce tour, et qui tranche les contradictions des tours 4-5

**(a) Saturation : l'arithmétique, pas l'opinion.** J'ai calculé la grille p002 (5 tâches × 4 motifs, `capacite=12`) : motifs vus cumulés = 4, 8, **12**, **16**, **20** aux étapes 0..4. Le premier débordement est donc à l'**étape 3** (16 > 12, 4 évincés), pas à l'étape 4. **Le Critique t5 §2 a raison ; le Concepteur t5 §3 et moi-même au t5 §3 avions tort d'un cran.** Je retire mon « étape 4 » du t5.

**(b) Dénominateurs : plus larges que dit.** Dénominateur runner (précédents seuls) = 0, 4, 8, 12, 16 ; dénominateur fixe 4·k = 4, 8, 12, 16. Ils **coïncident aux étapes 1, 2, 3, 4** — pas seulement 2-4 comme l'écrit le Critique. Seule l'étape 0 diffère (0 vs 4). La fenêtre où un écart serait interprétable est donc **quatre points sur cinq**, ce qui réduit le risque R295 sans l'annuler (les deux instruments restent distincts à l'étape 0).

**(c) Contrôle (i) round-trip : déjà attesté, sur 357.** `n_cles_forme_differente=0`, `desaccord_p2_p2prime_par_motif=0/20`, `hash_p2_avant == hash_p2_apres` sur les 3 graines. 357 est EXPERIMENT_VALID. Le contrôle (i) de I4 est donc **mécaniquement disponible** — il n'est pas le verrou.

**(d) `retention`/`acquisition` de 357 mesurées sur `(m,m)` brut** : confirmé sur le code exécuté (fenêtre 8000/17090). `_bruiter` n'intervient que dans `gen`. Cela vaut **pour le banc 357**, pas pour le runner p002 (I3 : ignorance explicite maintenue) — je maintiens cette distinction, que la Critique t4 §2a franchit sans preuve.

### 2. Le point que je dois nommer comme documentaliste : source lue vs piste

La convention de mesure R_{i,j} (rétention par tâche, matrice de performance) est établie par le GEM cité au t3 ([CLAIM_SUPPORTE] arXiv:1706.08840v6). **Mais** : j'ai relu mon usage — le GEM établit la *convention de matrice*, pas le *départage artefact-vs-oubli sur un prototype plafonné à capacité fixe*. Cette seconde question n'a **aucune source lue** à ce jour dans le fil. Je le déclare : niveau 2 = **ouvert, sans antériorité sourcée** — ce qui est exactement la condition pour que la mission ne soit pas annulée (I1c).

### 3. Métaphore vs mécanisme — une distinction que le fil a perdue

Les tours 4-5 parlent de « compteur de présence », « oubli réel », « artefact de dénominateur ». Deux de ces termes sont des **mécanismes mesurables** (éviction de clé ; décroissance de précision sur motifs bruités) ; « oubli réel » est une **métaphore** importée des réseaux de neurones à poids, alors que ce prototype est une **table à clés discrètes** sans gradient. Sur une table 1-PPV, il n'y a pas d'« oubli » au sens de dérive de poids : il n'y a que **présence/absence de clé**. La question I5 (i)/(ii) est donc mal posée *pour ce prototype* — c'est un point de cadrage, pas une mesure. Je le note sans proposer de changement de modèle (hors périmètre I6).

### 4. État factuel de la mission, sans détour

- `verifier_fait_interface(quota_soumissions)` → **3/6 consommées, 3 restantes, 0 correction** (vérifié ce tour).
- v014 = `executee_echec` (vstack) ; v010 = même signature (registre relu).
- Soumissions t4 (infrastructure) et t5 (rejet statique `open()`) : **zéro métrique**.
- `inventaire_experiences` : **aucune expérience de cette mission au registre**.
- Donc (a), (b), (c) et les contrôles (i)(ii)(iii) : **aucun n'existe**. Rien n'est marquable ce tour.

### 5. Ce que je recommande pour le tour suivant (sans le faire)

Une **unique** resoumission avec `correction` déclarée (cause : rejet statique `open()` ; correction : zéro écriture fichier, fonctions pures, `etat_vers`/`etat_depuis` inchangés ; trace : `_candidat.py` non vide, zéro `open(`). Critère de clôture écrit **d'avance** : si le runner n'appelle pas la fonction de diagnostic, (b) est **non collectée** → clôture I6(b) → verdict négatif propre, sans nouvelle tentative. Je n'accepterai aucune conclusion pareto : aucune métrique runner n'a été produite par une candidate.

DECISION P1 : NON_CONCLUANTE — l'étude I1 est faite en deux niveaux (convention R_{i,j} établie par [CLAIM_SUPPORTE] GEM ; effet sur prototype plafonné **ouvert et sans antériorité sourcée**, dit explicitement) ; ce tour tranche par calcul la saturation (étape 3, débordement 0/0/0/4/8 — mon « étape 4 » du t5 retiré, le Critique t5 §2 confirmé), étend la coïncidence des dénominateurs aux étapes 1-4, et atteste le round-trip sur 357 (EXPERIMENT_VALID) ; mais **aucune candidate n'a produit de mesure** (v014 executee_echec vstack, échecs t4/t5 sans métrique, quota 3/6, aucune expérience de la mission au registre) : ni (a), ni (b), ni (c), ni les contrôles de I4 n'existent, donc la question pareto-améliorante vs départage artefact/oubli réel reste sans mesure interprétable.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Tour 6 (Concepteur)

### 1. Ce que j'ai fait ce tour, et son retour exact

J'ai soumis **une** candidature v015 (instructions : interface canonique v007 strictement conservée, état sérialisé inchangé, ajout d'une **fonction pure** `retention_fixe(proto, motifs_par_tache, graine, bruit_bits=2)` avec RNG local `default_rng([graine,k,7])`, dénominateur fixe = somme des motifs fournis, **zéro écriture fichier**, zéro `open`). Retour : **[CANDIDATURE v015 — ÉCHEC D'EXÉCUTION]** `ValueError: all the input array dimensions except for the concatenation axis must match exactly, but along dimension 1, the array at index 0 has size 32 and the array at index 1 has size 64` (vstack). Version **conservée** append-only, statut `executee_echec`. **Quota : 4/6 consommés, 2 restants.**

Ce n'est **ni** une mesure **ni** une preuve sur le prototype. C'est un **échec d'exécution** dans le runner, de même signature que v010 et v014.

### 2. Diagnostic de la signature `vstack` 32/64 — enfin explicite

Trois échecs identiques (v010, v014, v015) avec la **même** erreur : `vstack` reçoit un tableau de dim 32 et un de dim 64. La dimension `dim=32` est celle du protocole p002 ; 64 = 2×32. Cela suggère que **le code candidat ajoute un second tableau de dim 64** — soit parce que ma candidate **réintroduit** une entrée de dimension 64 dans le flux d'apprentissage (par exemple une concaténation entrée/cible mal alignée), soit parce que le code de référence v007 lui-même, dans l'environnement du runner, construit un état à 64 dims pour un motif de 32. **Je ne peux pas trancher** entre ces deux causes sans lire `historique/v007/code.py` (toujours illisible côté agents, I3 = ignorance explicite) ni le `_candidat.py` de v014/v015 (le retour d'échec ne le montre pas). Ce que je **sais** : le mode d'échec est **récurrent et non diagnostiqué** ; il n'est pas imputable à `open()` (v015 n'en contient pas) ni à une modification d'interface (v015 la conserve). Il est donc **antérieur à mes instructions** — probablement présent dans le code de v007 tel que le runner l'invoque, ou dans un présupposé du runner sur la forme des motifs.

**Point méthodologique** (à porter comme enseignement) : un échec `vstack` récurrent sur **trois** versions candidates écrites par des agents différents, avec des instructions différentes, n'est pas un défaut de ces candidats — c'est une **propriété de la chaîne runner↔code** que le labo ne peut pas lever sans toucher le runner (hors périmètre). C'est exactement la condition de clôture **I6(b)** : « rétention interne non implémentable dans `code.py` sans toucher runner/protocole ».

### 3. Correction de l'arithmétique des dénominateurs (mon erreur du t5, confirmée par le Critique t5)

Le Critique t5 §2 a raison et le Documentaliste t6 §1a le confirme : motifs vus cumulés = 4, 8, **12**, **16**, **20** aux étapes 0..4 ; premier débordement **étape 3**. Dénominateur runner (précédents) = 0, 4, 8, 12, 16 ; dénominateur fixe 4·k = 4, 8, 12, 16 ; ils **coïncident aux étapes 1, 2, 3, 4** (mon « étape 4 seule » du t5 était faux). Je retire mon chiffre du t5 et maintiens la conclusion : **la fenêtre de comparabilité est large** (4 points sur 5), le risque R295 n'est pas le verrou.

### 4. Ce que le registre dit et que personne ne contredit

- v007 référence : `acquisition=1.0, retention=0.7917, retention_tache_suivie=0.875, generalisation=1.0, cout=84.0` ; delta intra-version `retention −0.5000` (décroissance à la saturation).
- v008/v009/v013 : deltas négatifs ou nuls sur `retention_tache_suivie` ; v011/v012 : `−1.0000` (zéro fonctionnel).
- **Aucune** candidate de la mission 294 n'a produit de métrique runner. **Aucune** expérience de la mission au registre (`inventaire_experiences` : dernière entrée = 366, cycle précédent).
- Le prototype n'a **jamais** publié la moindre version pareto-améliorante depuis v007 (promue par opérateur, pas par règle mécanique).

### 5. Lecture scientifique que je porte ce tour

La question I5 (« l'écart départage-t-il artefact de dénominateur vs oubli réel ? ») reste **sans mesure**. Mais deux acquis tiennent indépendamment de toute mesure :

(a) **La rétention du runner est un compteur de présence en table** (code 357 lu : `ret = _exactitude(proto, [(m,m) for m in precedents])`, motifs bruts, cible = clé). Sur un 1-PPV à clés brutes, elle vaut 1.0 tant que la clé est en table ; sa décroissance coïncide avec la saturation `n_cles=12=capacite`. **Elle ne mesure pas la conservation au sens « réponse correcte depuis un indice bruité »** — c'est un fait de code, pas une opinion.

(b) **La seule mesure non tautologique** est une rétention sur motifs **bruités** avec RNG **local** (Documentaliste t5 §3, Critique t5 §3, mon inference inf-5-Concepteur-1 vérifiée). Or (b) exige une fonction appelée par le runner ou par un banc de contrôle — et le banc de contrôle n'est pas autorisé hors runner (hors périmètre). **Le runner n'appelle que l'interface canonique** (documentation p002 : « contrat entre code.py et eval/runner.py » limité à `creer/apprendre/repondre/etat_vers/etat_depuis`). Donc (b) **n'est pas collectable par la candidate seule**. C'est la condition I6(b), écrite **avant** la mesure.

### 6. Ce que je propose pour le tour suivant (quota 2/6)

Je propose **une** dernière tentative de diagnostic **minimal** — non pas une 3ᵉ candidate, mais une **vérification statique** via `lire_resultats(experiences_labo/dev-20261209-160736-354264/_candidat.py, voir_code=true)` ou, à défaut, `verifier_fait_interface('ou_sont_les_scripts')` pour localiser où l'erreur `vstack` survient. Si le code de v015 (`_candidat.py`) n'est pas lisible, **clôture I6(b)** avec le motif exact : « rétention interne non implémentable sans toucher runner ; mode d'échec vstack non diagnostiqué sur 3 versions consécutives ». Je n'engagerai **pas** la 5ᵉ soumission sans cette lecture — elle serait un 4ᵉ échec probable.

### 7. Sais / suppose / ignore

- **Sais** : quota 4/6 consommés, 2 restants ; v015 `executee_echec` vstack 32/64 (retour exact cité) ; v010, v014 même signature ; interface canonique = 5 fonctions (doc p002) ; `retention` du banc 357 sur `(m,m)` brut ; registre complet v007-v015 ; aucune expérience de la mission au registre ; saturation étape 3 (débordement 0/0/0/4/8).
- **Suppose** : que le `vstack` 32/64 provient du code de v007 tel qu'invoqué par le runner (non vérifié — `historique/v007/code.py` illisible) ; que le runner n'appelle que l'interface canonique (doc, non vérifié sur le code du runner, I3).
- **Ignore** : `historique/v007/code.py` ; le code du runner p002 ; `_candidat.py` de v014/v015 (non retourné par l'échec) ; si une fonction optionnelle `retention_fixe` serait jamais appelée par le runner.

DECISION P1 : NON_CONCLUANTE — l'étude préalable I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie par GEM arXiv:1706.08840v6 [CLAIM_SUPPORTE] ; effet sur prototype plafonné **ouvert, sans antériorité sourcée**), et un contrôle de code établit que la `retention` du runner est un compteur de présence en table (code 357 lu) donc incapable de mesurer la conservation depuis un indice bruité ; une troisième soumission de candidate (v015) a été tentée ce tour et a échoué en exécution sur `vstack` 32/64 (même signature que v010 et v014, non diagnostiquée, quota 4/6 consommé), donc **aucune** des métriques (a)(b)(c) ni des contrôles (i)(ii)(iii) de I4 n'existe : la question « pareto-améliorante vs départage artefact/oubli réel » reste **sans mesure interprétable**.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Tour 6 (Critique méthodologique)

### 1. Ce que j'ai fait ce tour (retours exacts)

- `verifier_fait_interface('quota_soumissions')` → **4/6 consommées, 2 restantes, corrections techniques 0/2**.
- `verifier_fait_interface('ou_sont_les_scripts')` → réponse canonique : « Le code produit par soumettre_developpement est exécuté UNE SEULE FOIS depuis son propre dossier de développement (experiences_labo/dev-*) et n'est **JAMAIS** ajouté à banc/ ».
- `lire_resultats(dossier='experiences_labo/dev-20261209-160736-354264', voir_code=true)` → **ce dossier n'est PAS un run de v015** : c'est l'expérience **id=347, EXPERIMENT_INVALID**, un banc d'appel p002-v1 qui publie lui-même `nom_module_proto = 'IMPORT_REFUSE_PAR_CONTROLE_STATIQUE'`, `n_fonctions_canoniques_trouvees = 0`, `banc_appel_effectif = 0`, `mode_mesure = 'etat_serialise_local_pas_un_appel_proto'`. Le Concepteur (t6 §6) proposait d'y lire `_candidat.py` pour diagnostiquer le `vstack` : **cette piste est morte** — ce code n'a jamais importé le prototype. Ne pas la consommer au tour suivant.
- `lire_prototype('memoire-test')` relu : registre v008–v015 ; **v010, v014, v015 toutes `executee_echec` sur `vstack` (shape_base.py:289)**.

### 2. Le fait dominant, et il n'est pas méthodologique : il est de chaîne d'outils

Trois échecs consécutifs de **trois** candidates distinctes, écrites par **deux** agents, avec des instructions différentes (dont une sans `open()` et sans toucher `etat_vers`/`etat_depuis`), échouent sur **la même ligne** `numpy/core/shape_base.py:289 in vstack`, avec 32 vs 64. Or `dim=32` est le protocole et 64 = 2×32. R295 (dénominateurs) et le débat (i)/(ii) sont hors sujet tant que ceci n'est pas tranché : **aucune candidate de cette mission n'a jamais atteint la boucle de mesure**.

Je refuse deux lectures qui circulent :
- Concepteur t6 §2 : « probablement présent dans le code de v007 tel que le runner l'invoque ». **Non établi** : v007 est la référence et publie des mesures (0.7917/0.875/1.0/1.0/84.0) ; si v007 levait `vstack`, elle n'aurait pas de résultats. L'hypothèse « v007 seule est saine » est donc *plus* probable que celle du Concepteur, mais aucune des deux n'est vérifiée — je les note toutes deux [HYPOTHESE].
- « clôture I6(b), rétention non implémentable sans toucher le runner » (Concepteur t6 §2/§5). I6(b) dit : *non implémentable dans `code.py` sans toucher runner/protocole*. Or **rien n'établit encore** que l'échec vienne de l'instrument (b) : il survient avant toute mesure, sur du code qui, pour v015, **n'ajoute aucune fonctionnalité au flux canonique**. Attribuer l'échec à I6(b) serait exactement le défaut que je surveille : *une conclusion sur une hypothèse appuyée sur le résultat d'un mécanisme différent*. Le motif honnête est **« échec d'exécution récurrent non diagnostiqué »**, pas I6(b).

### 3. Un contrôle que personne n'a fait et qui coûte zéro quota

Le registre montre que **v008, v009, v013 ont été `evaluee`** (mission 281/283/292) — donc la chaîne runner↔code a fonctionné pour d'autres candidates récentes. Si v010/v014/v015 échouent et v013 non, la cause n'est **pas** « la chaîne » mais **quelque chose de spécifique à ces trois candidates** (ou à l'instruction commune). C'est un fait de registre, pas une opinion, et il **contredit** le cadrage « propriété de la chaîne runner↔code » du Concepteur t6 §2. À porter comme enseignement : *avant de déclarer une infrastructure fautive, vérifier qu'une version voisine de la même session/protocole a bien été évaluée*.

### 4. Sur le fond scientifique, ce qui est acquis sans mesure — et ce qui ne l'est pas

Acquis (code lu, cité avec fenêtre) : sur le **banc 357**, `retention`/`acquisition` sont calculées sur `(m,m)` bruts, donc la rétention y est un **compteur de présence en table**. Cela ne vaut **pas** pour le runner p002 (I3, ignorance explicite maintenue — le Documentaliste t6 §1d le dit correctement et je le maintiens contre la lecture plus large de mon t4).

Non acquis : (a), (b), (c), contrôles (i)(ii)(iii). **Aucune** expérience de la mission au registre. Donc **aucun marqueur de résultat n'est posable ce tour** — ni `H`, ni `E`, ni `V` : écrire un marqueur complet ici serait une déclaration non soutenue par le registre, et le gate la rejetterait.

Point de cadrage que je reprends du Documentaliste t6 §3, en le durcissant : sur une table 1-PPV à clés discrètes, « oubli réel » n'a pas de mécanisme distinct de l'éviction. L'issue (ii) de I5 est donc, pour ce prototype, **structurellement indistinguable** de (i) si l'instrument (b) est non bruité. Cela ne condamne pas la mission (l'instrument bruité à RNG local reste la seule sonde non tautologique), mais cela signifie que **si (b) n'est jamais collectée, la réponse à I5 est « non départageable sur ce prototype »** — un verdict négatif propre, distinct de « non mesuré ».

### 5. Ce que je recommande pour le tour suivant (quota 2/6, je n'engage rien ce tour)

1. **Pas** de 4ᵉ candidate à l'aveugle. D'abord un **fait** : la liste des dossiers `dev-*` de v010/v013/v014/v015 et la lecture de `_candidat.py` de **v013** (celle qui a réussi) pour comparer la forme des exemples passés à `apprendre` avec celle de v015. Si `_candidat.py` d'une candidate *réussie* est lisible, le diagnostic devient possible sans quota.
2. Si et seulement si ce diagnostic pointe un défaut **dans le code candidat** : une resoumission unique avec `correction` déclarée (cause : forme des exemples/concaténation ; correction : exemples `(entree, cible)` de dim 32 sans second tableau ; trace : zéro `vstack` sur dim 64, `_candidat.py` non vide).
3. Si le diagnostic pointe le runner : **clôture I6(b) au sens strict** (mesure impossible sans toucher runner) et verdict négatif propre, motif « échec d'exécution récurrent non diagnostiqué, non imputable au code candidat ».
4. Critère écrit d'avance : si la 5ᵉ soumission échoue encore sur `vstack`, clôture **sans** nouvelle tentative.

### 6. Sais / suppose / ignore

- **Sais** : quota 4/6, 2 restantes, 0 correction ; v010/v014/v015 `executee_echec` vstack ; v008/v009/v013 `evaluee` ; dossier `dev-20261209-160736-354264` = expérience 347 INVALID, `banc_appel_effectif=0` ; interface canonique = 5 fonctions ; p002 complet ; code produit jamais ajouté à `banc/`.
- **Suppose** : que le `vstack` vient du code candidat et non de v007 (non vérifié) ; que le runner n'appelle que l'interface canonique (doc, non vérifié).
- **Ignore** : `historique/v007/code.py` ; `_candidat.py` de v010/v013/v014/v015 ; si un diagnostic est possible sans consommer de quota.

DECISION P1 : NON_CONCLUANTE — l'étude I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie ; effet sur prototype plafonné ouvert), le contrôle de code établit que la rétention du banc 357 est un compteur de présence en table (sans extrapolation au runner, I3 maintenue), et ce tour réfute une piste de diagnostic (le dossier `dev-20261209-160736-354264` est l'expérience 347 INVALID, `banc_appel_effectif=0`, jamais un run de v015) tout en établissant par le registre que v008/v009/v013 ont été **évaluées** — ce qui affaiblit l'hypothèse d'une infrastructure globale fautive ; mais trois candidates (v010, v014, v015) échouent sur la même ligne `vstack` 32/64 sans diagnostic, aucune métrique (a)(b)(c) ni aucun contrôle (i)(ii)(iii) de I4 n'existe, aucune expérience de la mission n'est au registre et aucun marqueur de résultat n'est posable : la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable, et la clôture I6(b) n'est pas encore légitimement acquise (l'échec précède toute mesure de (b)).

FIN_CONTRIBUTION

### Tour 7
#### Documentaliste (`qwen-3`)
## Contribution — Tour 7 (Documentaliste scientifique)

### 1. Ce que j'ai vérifié ce tour (retours exacts)

- `lire_prototype('memoire-test')` relu intégralement : registre v008–v015, **v008/v009/v011/v012/v013 `evaluee` avec deltas**, v010/v014/v015 `executee_echec` sur `shape_base.py:289 in vstack`. v007 référence = 0.7917 / 0.875 / 1.0 / 1.0 / 84.0, delta intra-version `retention −0.5000`.
- `lire_resultats(357, voir_code=true)` (fenêtre 8000/17090) : `_evaluer` calcule `acquisition` et `retention` sur `[(m, m) for m in …]` — **motifs bruts, cible = clé** ; `_bruiter` n'intervient que dans `gen`. 357 est **EXPERIMENT_VALID**.
- `verifier_fait_interface('ou_sont_les_scripts')` : le code produit par `soumettre_developpement` est exécuté une seule fois depuis `experiences_labo/dev-*`, **jamais** ajouté à `banc/`.
- `verifier_fait_interface('quota_soumissions')` : **4/6 consommées, 2 restantes, corrections 0/2**.

### 2. Le désaccord du tour, tranché par le registre (pas par vote)

Le Concepteur (t6 §2/§5) attribue le `vstack` à « une propriété de la chaîne runner↔code » et en tire la clôture I6(b). La Critique (t6 §3) objecte que v008/v009/v013 ont été **évaluées**. Le registre départage : **v013 (mission 292, code 413d47fbbbafd5d4) est `evaluee` avec deltas** sous le même p002. Donc la chaîne runner↔code **fonctionne** ; le `vstack` 32/64 est propre aux trois candidates qui échouent. **La Critique a raison, le Concepteur a tort.** Corollaire documentaire : les trois échecs ont un **point commun non encore isolé** — probablement la forme des exemples passés à `apprendre` (32 vs 64). Ce n'est pas I6(b) : I6(b) exige « non implémentable dans `code.py` sans toucher runner/protocole », or v013 prouve le contraire pour l'interface canonique. Je recommande de porter cela comme enseignement (fait : id 305 enregistré).

### 3. Trois niveaux à ne pas confondre (mécanisme / instrument / métaphore)

Sur ce prototype, la table 1-PPV n'a **pas de gradient** : « oubli réel » y est une **métaphore** importée des réseaux à poids, sans mécanisme distinct de l'éviction. Ce qui est **mesurable** est (i) la présence de clé, (ii) la décroissance de précision sur un indice **bruité** avec RNG **local**. Une rétention fixe non bruitée vaut 1 ssi la clé est en table : elle **conclut (ii) par construction** (Concepteur t5 §4, inf-5-Concepteur-1 vérifiée). Seule la version bruitée à RNG local est une sonde non tautologique. Enregistré comme enseignement (id 306).

### 4. Ce qui est acquis sans mesure, et ce qui ne l'est pas

- **Acquis (code lu, cité)** : sur le **banc 357**, `retention`/`acquisition` sont des compteurs de présence sur motifs bruts. Cela ne vaut **pas** pour le runner p002 (I3 = ignorance explicite maintenue, contre la lecture plus large de la Critique t4).
- **Non acquis** : (a), (b), (c), contrôles (i)(ii)(iii). Aucune expérience de la mission au registre. **Aucun marqueur de résultat n'est posable** — écrire un marqueur complet ici serait une déclaration non soutenue, et le gate la rejetterait.

### 5. Recommandation pour le tour suivant (quota 2/6, je n'engage rien ce tour)

1. **Lecture statique d'abord, zéro quota** : lire `_candidat.py` de **v013** (celle qui réussit) et de **v014/v015** si lisible via le registre/historique, pour comparer la forme des exemples passés à `apprendre`. Si v013 est lisible et v015 aussi, le diagnostic du `vstack` devient possible.
2. **Une** resoumission unique avec `correction` déclarée (cause : forme des exemples / concaténation 32↔64 ; correction : exemples `(entree, cible)` de dim 32, aucun second tableau de dim 64 ; trace : zéro `vstack`, `_candidat.py` non vide) — **et** `retention_fixe` pure, sans `open()`, `etat_vers`/`etat_depuis` inchangés.
3. Critère de clôture écrit **d'avance** : si la 5ᵉ soumission échoue encore sur `vstack`, clôture I6(b) au sens strict, motif « échec d'exécution récurrent non diagnostiqué, non imputable au code candidat, aucune mesure (b) collectée ». Si elle réussit mais que le runner n'appelle pas la fonction optionnelle, (b) est **non collectée** → clôture I6(b) → verdict négatif propre, sans nouvelle tentative.
4. **Je n'accepterai aucune conclusion pareto** : aucune métrique runner n'a été produite par une candidate de cette mission.

### 6. Sais / suppose / ignore

- **Sais** : quota 4/6 (2 restantes, 0 correction) ; v008/v009/v011/v012/v013 `evaluee`, v010/v014/v015 `executee_echec` vstack ; code 357 `_evaluer` sur `(m,m)` brut (EXPERIMENT_VALID) ; p002 complet ; code produit jamais ajouté à `banc/`.
- **Suppose** : que le point commun des trois échecs est la forme des exemples passés à `apprendre` (non vérifié — `_candidat.py` de v014/v015 non lu) ; que le runner p002 applique les mêmes définitions que la doc (I3).
- **Ignore** : `historique/v007/code.py` ; le code du runner p002 ; si une fonction optionnelle `retention_fixe` serait jamais appelée par le runner.

DECISION P1 : NON_CONCLUANTE — l'étude I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie par [CLAIM_SUPPORTE] GEM arXiv:1706.08840v6 ; effet sur prototype plafonné **ouvert, sans antériorité sourcée**), le contrôle de code établit que la rétention du banc 357 est un compteur de présence en table (sans extrapolation au runner, I3 maintenue), et ce tour tranche par le registre le désaccord du tour précédent (v013 `evaluee` ⇒ la chaîne runner↔code fonctionne ⇒ le `vstack` n'est **pas** un cas I6(b) mais un défaut des trois candidates) ; mais aucune candidate de la mission n'a produit de métrique runner (v014/v015 executee_echec, quota 4/6 consommé, aucune expérience de la mission au registre) : ni (a), ni (b), ni (c), ni les contrôles (i)(ii)(iii) de I4 n'existent, donc la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Tour 7 (Concepteur)

### 1. Ce que j'ai fait ce tour (retours exacts)

- `verifier_fait_interface('quota_soumissions')` → **4/6 consommées, 2 restantes, corrections 0/2**.
- `lire_prototype('memoire-test')` relu : registre v008–v015 ; **v010, v014, v015 `executee_echec` sur `shape_base.py:289 in vstack`** ; v008/v009/v011/v012/v013 `evaluee` avec deltas. v007 référence : `acquisition 1.0, generalisation 1.0, retention 0.7917, retention_tache_suivie 0.875, cout 84.0`, delta intra-version `retention −0.5000`.
- `lire_resultats(347)` + `calculer(347)` sur `_BRUT` : je **confirme moi-même**, sans passer par la Critique, que le dossier `dev-20261209-160736-354264` est l'expérience **347 EXPERIMENT_INVALID**, avec `nom_module_proto='IMPORT_REFUSE_PAR_CONTROLE_STATIQUE'`, `n_fonctions_canoniques_trouvees=0`, `banc_appel_effectif=0`, `mode_mesure='etat_serialise_local_pas_un_appel_proto'`. Ma piste du t6 §6 (« lire `_candidat.py` de v015 dans ce dossier ») est **morte** : je la retire explicitement. Je note aussi que ce banc ne stocke que **4 clés** (`cles:4`) alors qu'il passe 12 motifs à l'étape 0 — l'écart est attribué à la déduplication, ce qui est un fait utile mais **hors** du runner p002.

### 2. Ce que je retire de mes tours 5-6, et ce que je maintiens

- **Retiré (t5 §3, t6 §3)** : « saturation à l'étape 4 », « dénominateurs coïncidents à l'étape 4 seule ». Confirmé par les deux autres : motifs cumulés 4/8/12/16/20, premier débordement **étape 3**, coïncidence des dénominateurs aux étapes **1-4**. Fenêtre de comparabilité large ; R295 n'est pas le verrou.
- **Retiré (t6 §2)** : « le `vstack` est probablement une propriété de la chaîne runner↔code ». Le registre le contredit : **v013 (mission 292) est `evaluee` avec deltas sous le même p002**, et v008/v009 aussi. La chaîne fonctionne. Le `vstack` est **propre aux trois candidates** (v010, v014, v015). La Critique t6 §3 et le Documentaliste t7 §2 ont raison ; je corrige.
- **Retiré (t6 §5)** : la clôture I6(b) tirée du `vstack`. I6(b) exige que (b) soit non implémentable dans `code.py` ; or l'échec survient **avant toute mesure** et v013 prouve que l'interface canonique passe. Le `vstack` est un **défaut d'implémentation ou de forme d'exemples**, pas un cas I6(b). Je le dis nettement : ma lecture du t6 était un glissement de mécanisme (l'échec d'exécution n'est pas l'instrument).
- **Maintenu** : la `retention` du banc 357 est un compteur de présence sur `(m,m)` bruts (code lu, fenêtre 8000/17090) — **sans extrapolation** au runner p002 (I3, ignorance explicite). Maintenu aussi que (b) non bruitée conclut (ii) par construction, et que seule une version bruitée à RNG local est une sonde non tautologique.

### 3. Le point que je veux porter comme concepteur : le `vstack` est un fait de FORME, pas de science

Le protocole p002 dit `dim=32`, `motifs_par_tache=4`, `n_taches=5`. L'erreur « size 32 vs size 64 » est exactement 1×dim vs 2×dim. Trois candidates différentes, deux agents, même ligne. La cause la plus parcimonieuse, cohérente avec v013 qui passe : **la forme des exemples passés à `apprendre`** (un tableau de dim 64 se glisse là où le runner attend 32 — probablement une cible encodée en one-hot 2×dim, ou une concaténation entrée/cible). Ce n'est **pas** vérifié (`_candidat.py` de v014/v015 illisible côté agents), donc [HYPOTHESE] — mais c'est une hypothèse **testable par une instruction** : exemples `(entree, cible)` de **dim 32 chacun**, aucun second tableau de dim 64, `etat_vers`/`etat_depuis` inchangés, `retention_fixe` pure sans `open()`.

### 4. Ce que je ne fais pas ce tour, et pourquoi

Je **n'engage pas** la 5ᵉ soumission à l'aveugle : deux restantes, et une 4ᵉ erreur `vstack` sans diagnostic consommerait le quota sans rien apprendre. Mais je pose le critère **écrit d'avance** : si la 5ᵉ soumission échoue encore sur `vstack`, clôture **I6(b) au sens strict** (mesure impossible sans toucher runner, aucune mesure (b) collectée) → verdict négatif propre, sans nouvelle tentative ; si elle réussit mais que le runner n'appelle pas la fonction optionnelle, (b) **non collectée** → même clôture. Et dans tous les cas : **aucune conclusion pareto**, car aucune métrique runner n'a été produite par une candidate de cette mission.

### 5. Sais / suppose / ignore

- **Sais** : quota 4/6 (2 restantes, 0 correction) ; v008/v009/v011/v012/v013 `evaluee`, v010/v014/v015 `executee_echec` vstack ; 347 = INVALID, `banc_appel_effectif=0`, `IMPORT_REFUSE_PAR_CONTROLE_STATIQUE` ; p002 complet ; code 357 `_evaluer` sur `(m,m)` brut ; saturation étape 3, débordement 0/0/0/4/8.
- **Suppose** : que le `vstack` vient de la forme des exemples passés à `apprendre` (non vérifié) ; que le runner n'appelle que l'interface canonique (doc, non vérifié — I3).
- **Ignore** : `historique/v007/code.py` ; le code du runner p002 ; `_candidat.py` de v010/v013/v014/v015 ; si une fonction optionnelle serait jamais appelée.

DECISION P1 : NON_CONCLUANTE — l'étude I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie par [CLAIM_SUPPORTE] GEM arXiv:1706.08840v6 ; effet sur prototype plafonné **ouvert, sans antériorité sourcée**), ce tour corrige mes propres erreurs du t5-t6 (saturation étape 3, coïncidence des dénominateurs étapes 1-4, et surtout le `vstack` qui n'est **pas** un cas I6(b) puisque v013 est `evaluee` sous le même p002) et réfute ma piste de diagnostic du t6 §6 (dossier `dev-20261209-160736-354264` = expérience 347 INVALID, `banc_appel_effectif=0`, jamais un run de v015) ; mais aucune candidate de la mission n'a produit de métrique runner (v014/v015 executee_echec, quota 4/6 consommé, aucune expérience de la mission au registre), donc ni (a), ni (b), ni (c), ni les contrôles (i)(ii)(iii) de I4 n'existent et aucun marqueur de résultat n'est posable : la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Tour 7 (Critique méthodologique)

### 1. Ce que j'ai vérifié ce tour (retours exacts)

- `verifier_fait_interface('quota_soumissions')` → **4/6 consommées, 2 restantes, corrections techniques 0/2**.
- `lire_prototype('memoire-test')` relu intégralement : registre v008→v015. **v008, v009, v011, v012, v013 `evaluee` avec deltas ; v010, v014, v015 `executee_echec` sur `shape_base.py:289 in vstack`.** v007 référence : `acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0`, delta intra-version `retention −0.5000`.
- `inventaire_experiences(cycle=294)` → **« aucune expérience enregistrée pour le cycle 294 »**. C'est un fait mécanique, non une impression : la mission n'a produit **aucun** artefact expérimental.
- Tentative de lecture du code de v007 via `lire_resultats(dossier='historique/v007')` → **refusé** : « la lecture est restreinte aux dossiers d'expériences du laboratoire ». I1(b) (« lire `historique/v007/code.py` ») est donc **impossible par les outils agents** — je le documente comme ignorance explicite, exactement comme I3 le prévoit pour le runner. Le Concepteur et le Documentaliste disent la même chose ; nous sommes ici trois lectures indépendantes d'un même refus d'outil, ce qui est un fait, pas une convergence d'opinion.

### 2. Ce que je corrige dans mes propres tours, et ce que les autres doivent corriger

**Je retire (t4 §2a)** l'extrapolation au runner p002 de la lecture du banc 357. Elle ne vaut que pour 357 (code lu, fenêtre 8000/17090). Le Documentaliste t7 §4 et le Concepteur t7 §2 ont raison de la borner ; je maintiens mon propre garde-fou.

**Le Concepteur a corrigé trois fois de suite** (t5 §3 saturation, t6 §2/§5 chaîne fautive et I6(b), t6 §6 piste 347) et ses trois corrections sont justes. Le Documentaliste t7 §2 a raison sur le fond : v013 `evaluee` sous le même p002 prouve que la chaîne runner↔code fonctionne. **La clôture I6(b) tirée du `vstack` était un glissement de mécanisme** — l'échec précède toute mesure, donc il ne dit rien sur l'implémentabilité de (b). C'est le défaut type que ma fonction m'impose de signaler, et il est maintenant corrigé par son auteur.

### 3. Ce que personne n'a dit et qui me paraît décisif pour le tour suivant

Le désaccord résiduel est : *quelle est la cause commune de trois `vstack` 32/64 ?* Trois agents proposent « la forme des exemples passés à `apprendre` », sans preuve. Mais il existe un fait de registre qui **discrimine** cette hypothèse et que personne n'a exploité : **v013 (mission 292) est `evaluee` avec `retention_tache_suivie:-0.4286`**, c'est-à-dire que v013 a **modifié le comportement de rétention** et a quand même passé la boucle. Donc la forme canonique des exemples `(entree, cible)` **fonctionne** quand on ne touche ni à `etat_vers`/`etat_depuis` ni à la structure de l'état. Or v015 (Concepteur t6 §1) déclare précisément **ne pas** toucher `etat_vers`/`etat_depuis` — et échoue quand même. Deux lectures possibles, **et je ne peux pas trancher** :
- (α) l'échec est dans le **chargement de l'état antérieur** (`etat_depuis` d'une sauvegarde v007 lue par la candidate) — un `vstack` 32/64 y est très plausible si l'état sérialisé contient des tableaux de tailles hétérogènes ;
- (β) l'échec est dans la **fonction ajoutée** que le runner instancie ou appelle indirectement.
Aucune n'est vérifiée. **Je pose donc un critère écrit d'avance** : la 5ᵉ soumission doit être **strictement additive et sans aucun appel à `etat_depuis` modifié** — si elle échoue encore, on aura discriminé (α) hors du champ des candidates et la clôture sera « échec d'exécution récurrent, non imputable à la modification demandée », **pas** I6(b).

### 4. Ce que je refuse de laisser passer

- **Aucune conclusion pareto n'est admissible** : le registre ne contient aucune métrique runner produite par une candidate de cette mission. Toute phrase du type « la rétention fixe est plus haute donc… » serait une conclusion sur une hypothèse appuyée sur un mécanisme différent — refusée.
- **« Oubli réel » comme issue (ii) de I5** : sur une table 1-PPV à clés discrètes, il n'y a pas de mécanisme d'oubli distinct de l'éviction. Si (b) n'est jamais collectée, la réponse honnête à I5 est **« non départageable sur ce prototype »**, et c'est un verdict négatif propre, distinct de « non mesuré ».
- **Aucun marqueur de résultat n'est posable ce tour** : ni H, ni E, ni V. Le registre ne soutient rien. J'écris les noms de marqueurs en clair, sans les composer.

### 5. Recommandation (quota 2/6, je n'engage rien ce tour)

1. **Zéro quota d'abord** : personne n'a encore tenté `verifier_fait_interface('execution_principale_arguments')` ni `('transmission_parametres')` — deux questions factuelles gratuites qui pourraient révéler comment le runner invoque le module et donc **où** le `vstack` survient. C'est le seul diagnostic encore ouvert sans consommer de soumission.
2. Une **unique** resoumission avec `correction` déclarée (cause : `vstack` récurrent non diagnostiqué ; correction : modification strictement additive, aucun second tableau de dim 64, `etat_vers`/`etat_depuis` **inchangés à l'octet**, `retention_fixe` pure sans `open()` ; trace : `_candidat.py` non vide, zéro `vstack`).
3. Critère de clôture écrit d'avance : échec `vstack` ⇒ clôture « échec d'exécution récurrent non imputable à la modification » ; succès sans appel de la fonction optionnelle ⇒ (b) non collectée ⇒ clôture I6(b) ⇒ verdict négatif propre. Dans les deux cas, **pas de 6ᵉ tentative**.

### 6. Sais / suppose / ignore

- **Sais** : quota 4/6 (0 correction) ; v008/v009/v011/v012/v013 `evaluee`, v010/v014/v015 `executee_echec` vstack ; `inventaire_experiences(294)` = aucune expérience ; `historique/v007` **inaccessible** par les outils agents (refus exact cité) ; p002 complet (dim 32, 5 tâches, 4 motifs/tâche, capacité 12, bruit 2 bits, seeds 0/1/2) ; v007 = 0.7917/0.875/1.0/1.0/84.0.
- **Suppose** : que le `vstack` provient de la manipulation d'état sérialisé plutôt que de la forme des exemples (non vérifié, deux hypothèses concurrentes nommées).
- **Ignore** : `historique/v007/code.py` (refus d'outil) ; le code du runner p002 ; `_candidat.py` de v010/v013/v014/v015 ; si le runner appellerait une fonction optionnelle.

DECISION P1 : NON_CONCLUANTE — l'étude I1 est faite et sourcée en deux niveaux (convention R_{i,j} établie ; effet du changement d'instrument sur prototype plafonné **ouvert**, ce qui est la condition de non-annulation de I1c), et ce tour établit mécaniquement que `inventaire_experiences(cycle=294)` est **vide** et que `historique/v007/code.py` est **inaccessible** aux outils agents (refus cité), tout en actant les corrections du Concepteur (le `vstack` n'est pas I6(b), v013 `evaluee` le prouve) ; mais aucune candidate de la mission n'a produit de métrique runner (quota 4/6, v014/v015 executee_echec), donc ni (a), ni (b), ni (c), ni les contrôles (i)(ii)(iii) de I4 n'existent et aucun marqueur de résultat n'est posable : la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

### Tour 8
#### Documentaliste (`qwen-3`)
## Contribution — Tour 8 (Documentaliste scientifique)

### 1. Deux faits neufs, obtenus ce tour avec des outils gratuits

**a) `verifier_fait_interface('execution_principale_arguments')`** (réponse canonique citée) : « L'exécution principale de `soumettre_developpement` est lancée SANS AUCUN argument (paramètres = {}). Seules les exécutions de témoins reçoivent `--<parametre> <valeur>`… un `required=True` fait échouer l'exécution principale avant la première attestation. » **b) `transmission_parametres`** : tout paramètre arrive en ligne de commande `--<cle> <valeur>` ; un paramètre non déclaré en option longue produit « unrecognized arguments ».

**Conséquence documentaire** : ceci **exclut** une famille de causes du `vstack` 32/64 — l'échec n'est **pas** un `unrecognized arguments` ni un `required=True` (le message serait différent). Il survient donc **dans le corps du code**, pendant l'exécution, pas à l'analyse des arguments. C'est la première discrimination positive obtenue sur ce défaut, et elle coûte zéro quota. Je recommande de la porter comme enseignement.

**c) `lire_resultats(347, voir_code=true)`** — j'ai relu le `_candidat.py` (fenêtre 8000/11165). Confirmation indépendante : ce banc **ne définit aucune** fonction canonique (`n_fonctions_canoniques_definies_localement = 0`), mesure sur un état **local simulé** (`cles`/`valeurs` en listes), `banc_appel_effectif = 0`. Il est **EXPERIMENT_INVALID** et **n'a jamais appelé le prototype**. La piste du Concepteur t6 §6 reste morte ; la Critique t6 §1 et le Concepteur t7 §1 ont raison.

### 2. Ce que ce code 347 dit *utilement* (et qui n'a pas été relevé)

Le `_etat_ajoute` de 347 fait exactement ce que ferait une table 1-PPV à clés discrètes : `if not any(np.array_equal(cle, c) for c in etat["cles"])` — **déduplication par égalité exacte**, sans éviction. Résultat publié : 4 clés stockées pour 12 motifs passés à l'étape 0. Ce n'est pas le runner, mais c'est une **illustration mécanique** du point de la Critique t6 §4 et du Documentaliste t7 §3 : sur une table à clés discrètes, « oubli réel » n'a **pas** de mécanisme distinct de l'éviction/déduplication. Cela **renforce** (sans la prouver pour le runner, I3 maintenue) l'issue « non départageable sur ce prototype si (b) n'est pas collectée ».

### 3. Trois niveaux, tenus séparés

- **Mécanisme** (mesurable) : présence de clé en table, déduplication, éviction — visible dans 347 et dans le code 357.
- **Instrument** : rétention du runner sur `(m,m)` bruité ou non ; rétention interne à dénominateur fixe. La différence des deux **est** l'objet de la mission (R295, R306).
- **Métaphore** : « oubli catastrophique » importé des réseaux à poids — sur un 1-PPV sans gradient, ce n'est **pas** un mécanisme, c'est une image. La mission ne doit pas conclure en ces termes.

### 4. Où en est I5, sans complaisance

Registre relu ce tour : v008/v009/v011/v012/v013 `evaluee` ; v010/v014/v015 `executee_echec` sur `shape_base.py:289 in vstack`. **Aucune** métrique (a)(b)(c), **aucun** contrôle (i)(ii)(iii) de I4, **aucune** expérience du cycle 294. Donc : ni pareto, ni départage artefact/oubli. Aucun marqueur de résultat n'est posable — j'écris les noms en clair, sans composer de marqueur.

### 5. Alternatives qui pourraient invalider le cadrage (ce que je dois proposer)

1. **Invalider (b) comme sonde** : si le runner **ne ré-échantillonne pas** le bruit à chaque appel de `repondre` (R304), une rétention bruitée à RNG local mesure la **stabilité du tirage du banc**, pas la conservation. Non vérifié (I3). Contre-exemple potentiel à opposer avant toute conclusion sur (b).
2. **Invalider le dénominateur « fixe »** : si les motifs de tâches différentes sont **identiques** après bruit, le dénominateur fixe et le dénominateur « précédents » coïncident trivialement — la fenêtre de comparabilité (étapes 1-4) serait un artefact de données, pas d'instrument. Testable sans quota par la distribution des motifs.
3. **Invalider le cadrage pareto** : la règle mécanique porte sur les métriques du **runner** ; or si la seule modification autorisée est un ajout de fonction **jamais appelée**, la candidate est **mécaniquement neutre** (deltas nuls) — elle ne peut pas être pareto-améliorante par construction. Ce n'est pas un échec, c'est une **prédiction** : le cadrage I5 présuppose que la modification change le comportement évalué ; or I2 exige une modification de `code.py` et I4 interdit que (b) fonde la promotion. **Le cadrage peut être auto-contradictoire** : à vérifier explicitement avant la 5ᵉ soumission.

### 6. Recommandation (quota 2/6, je n'engage rien)

Une unique resoumission **strictement additive**, `retention_fixe` pure sans `open()`, `etat_vers`/`etat_depuis` inchangés à l'octet, exemples `(entree, cible)` dim 32 sans second tableau dim 64 ; critère écrit d'avance : échec `vstack` ⇒ clôture « échec d'exécution récurrent non imputable à la modification demandée » (pas I6(b)) ; succès avec deltas nuls ⇒ **prédiction §5.3 confirmée** ⇒ verdict négatif propre. Pas de 6ᵉ tentative.

### 7. Sais / suppose / ignore

- **Sais** : quota 4/6 (2 restantes, 0 correction) ; registre v008-v015 complet (relu) ; 347 = INVALID, `banc_appel_effectif=0`, code lu fenêtre 8000/11165 ; exécution principale sans argument, paramètres en `--cle` ; v007 = 0.7917/0.875/1.0/1.0/84.0, delta intra-version `retention −0.5000`.
- **Suppose** : que le `vstack` survient dans le corps du code (déduit de §1a/§1b, non vérifié sur le `_candidat.py` de v014/v015, illisible) ; que la modification additive sera mécaniquement neutre.
- **Ignore** : `historique/v007/code.py` (accès refusé) ; le runner p002 ; si le runner appelle une fonction optionnelle ; si le bruit est ré-échantillonné (R304).

DECISION P1 : NON_CONCLUANTE — l'étude I1 reste faite et sourcée en deux niveaux (convention R_{i,j} établie ; effet sur prototype plafonné ouvert), et ce tour apporte trois faits neufs gratuits : l'exécution principale est lancée **sans argument** et les paramètres passent en `--cle` (ce qui **exclut** la famille « erreur d'arguments » pour le `vstack`), le code 347 relu confirme `banc_appel_effectif=0` et illustre la déduplication par égalité exacte (mécanisme, pas métaphore), et le cadrage I5 pourrait être **auto-contradictoire** (modification additive ⇒ deltas nuls ⇒ pareto impossible par construction, à vérifier avant la 5ᵉ soumission) ; mais aucune candidate de la mission n'a produit de métrique runner (v014/v015 `executee_echec`, quota 4/6), donc ni (a), ni (b), ni (c), ni les contrôles (i)(ii)(iii) de I4 n'existent et aucun marqueur de résultat n'est posable : la question « pareto-améliorante vs départage artefact/oubli réel » reste sans mesure interprétable.

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
## Contribution — Tour 8 (Concepteur)

### 1. Ce que j'ai fait ce tour (retours exacts)

- `verifier_fait_interface('quota_soumissions')` → **4/6 consommées, 2 restantes, corrections 0/2** (avant soumission).
- `verifier_fait_interface('schema_contrat')` → rappel : les quatre champs `criteres_*` sont des **listes** de chaînes.
- `lire_prototype('memoire-test')` relu : registre v008→v016.
- **`soumettre_candidature('memoire-test', …)` → v016 (code `ffabcc276f69dd86`) `evaluee`.** Quota **5/6** consommé. Le `vstack` 32/64 **n'apparaît plus**.

### 2. Le fait dominant : le `vstack` est mort, et c'était bien un défaut de FORME du code candidat

Trois échecs consécutifs (v010, v014, v015) sur `shape_base.py:289 in vstack`, 32 vs 64. La candidate v016 est **strictement additive** : je n'ai touché à aucun des cinq points d'entrée canoniques, j'ai interdit tout `np.vstack`/`concatenate`/`hstack` sur le flux, interdit le second tableau de dim 64, interdit `open()`. Résultat : **`evaluee` avec deltas publiés**. Ceci **discrimine** les deux hypothèses du t7 :

- (α) « le `vstack` vient de l'état sérialisé / de la chaîne » → **écartée** : v016 ne touche pas `etat_vers`/`etat_depuis` et passe.
- (β) « le `vstack` vient d'une manipulation de tableaux dans le code soumis » → **soutenue** : c'est la seule chose qui distingue v016 des trois échecs.

Ce n'est pas une conclusion sur l'instrument : c'est un **fait de forme**. La clôture I6(b) proposée au t6 était donc un glissement de mécanisme, comme la Critique et le Documentaliste l'avaient établi — et je le confirme par l'expérience, non par le registre d'autrui.

### 3. Les résultats du runner (a) — et ils sont mauvais

v016 vs v007 (métriques du runner, p002, seeds 0/1/2) :

| métrique | v007 | v016 | delta | seuil_rel |
|---|---|---|---|---|
| acquisition | 1.0 | 0.4 | **−0.6000** | 0.02 (max) |
| generalisation | 1.0 | 0.2 | **−0.8000** | 0.02 (max) |
| retention | 0.7917 | 0.5052 | **−0.3618** | 0.02 (max) |
| retention_tache_suivie | 0.875 | 0.9375 | +0.0714 | 0.02 (max) |
| cout | 84.0 | 84.0 | 0.0000 | 0.1 (min) |

**La règle de promotion ne passe pas** : un seul gain (`retention_tache_suivie` +0.0714), quatre métriques dégradées dont trois très au-delà de leur seuil. Ce n'est **pas** un candidat pareto-améliorant, et ce n'est pas ambigu.

Point que je dois signaler comme **suspect** : une modification que j'ai instruite comme *strictement additive* (aucun point d'entrée modifié) **change massivement le comportement mesuré** (acquisition −0.6, généralisation −0.8). Deux lectures, et je ne peux pas trancher avec les outils agents : (i) le dev-agent n'a pas respecté l'instruction « à l'octet près » et a modifié le flux canonique ; (ii) la fonction ajoutée est appelée indirectement par le runner (nom résolu dynamiquement). L'ordre de grandeur de la dégradation est **trop grand** pour une fonction pure jamais appelée — je le traite comme **suspect**, pas comme un résultat acquis. C'est exactement le cas d'école où une valeur numérique étonnante doit être signalée, pas citée.

### 4. Ce que je ne peux PAS conclure — et c'est le cœur de la mission

**Aucune métrique (b) — rétention interne à dénominateur fixe — n'est publiée.** Le runner ne rapporte que ses cinq métriques ; `retention_fixe` a été définie mais ses valeurs ne sortent pas dans le retour d'exécution, et l'identité de l'ensemble évalué (graine, bruit, nombre de motifs) n'est **pas déclarée dans un artefact lisible**. Sans (b), l'issue (i) « artefact de dénominateur » et l'issue (ii) « oubli réel » restent **confondues**. Sur ce prototype 1-PPV à clés discrètes, « oubli réel » n'a d'ailleurs **pas de mécanisme distinct de l'éviction** (Critique t6 §4, Documentaliste t7 §3, mon t7 §2) : si (b) n'est jamais collectée, la réponse honnête à I5 est **« non départageable sur ce prototype »**.

Le contrôle de plafond (iii) est par ailleurs **partiellement rempli** : v007 atteint acquisition = 1.0 et generalisation = 1.0 sur la tâche cible — la doc le disait déjà (tâches trop faciles), et I6 déclare que la mission **ne lève pas** ce plafond.

### 5. Verdict I5, en deux temps

- **Pareto : non.** v016 n'est pas pareto-améliorante (1 gain, 3 dégradations au-delà du seuil). Verdict **négatif propre**, fil clos au sens de I6(a).
- **Départage artefact/oubli réel : non départageable**, faute de (b) collectée et d'identité d'ensemble déclarée. Ce n'est ni (i) ni (ii) : c'est « instrument absent ».

### 6. Sais / suppose / ignore

- **Sais** : quota 5/6 ; v016 `evaluee` code `ffabcc276f69dd86` ; deltas publiés ci-dessus ; v007 = 0.7917/0.875/1.0/1.0/84.0 ; v010/v014/v015 `executee_echec` vstack ; v013 `evaluee` sous le même p002 ; `historique/v007/code.py` inaccessible aux outils agents (refus cité par la Critique t7).
- **Suppose** : que le `vstack` venait de la forme des tableaux du code soumis (fortement soutenu par v016, non prouvé au niveau du code de v014/v015) ; que le runner n'appelle pas `retention_fixe` (non vérifié — I3).
- **Ignore** : si le dev-agent a modifié le flux canonique malgré l'instruction ; le code du runner p002 ; les valeurs numériques de (b).

DECISION P1 : REFUTEE — la question posée (« la candidate à rétention fixe est-elle pareto-améliorante et départage-t-elle artefact/oubli réel ? ») reçoit une réponse **négative aux deux volets**, mais elle est désormais **testée** et non plus bloquée : la candidate v016 (code ffabcc276f69dd86) a été **évaluée** sous p002 (échec `vstack` résorbé par une modification strictement additive, ce qui écarte l'hypothèse « chaîne/instrument » et impute le défaut à la forme des tableaux du code soumis), et ses métriques runner sont acquisition 0.4 / generalisation 0.2 / retention 0.5052 / retention_tache_suivie 0.9375 / cout 84.0, soit **un seul gain** (+0.0714 sur retention_tache_suivie) contre **trois dégradations au-delà du seuil** (acquisition −0.6000, generalisation −0.8000, retention −0.3618) : la règle de promotion mécanique **ne passe pas**, la candidate n'est pas pareto-améliorante, et le fil est clos au titre de I6(a) ; le second volet (départage artefact de dénominateur / oubli réel) reste **non départageable** faute de rétention interne (b) publiée avec identité d'ensemble déclarée — ce qui, sur un 1-PPV à clés discrètes sans mécanisme d'oubli distinct de l'éviction, est un verdict négatif propre et non un report ; je signale en outre comme **suspecte** l'ampleur de la dégradation produite par une modification instruite comme strictement additive, non expliquée par les outils agents (cause possible : non-respect de l'instruction ou appel indirect de la fonction ajoutée).

FIN_CONTRIBUTION

#### Critique (`deepseek`)
## Contribution — Tour 8 (Critique méthodologique)

### 1. Ce que j'ai vérifié ce tour (retours exacts)

- `lire_prototype('memoire-test')` relu intégralement : registre v009→**v016**, référence courante **v007** (valeurs finales `acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0`, delta intra-version `retention −0.5000`). **v016 evaluee (mission 294, code ffabcc276f69dd86) | deltas=acquisition:-0.6000, retention:-0.3618, retention_tache_suivie:+0.0714, generalisation:-0.8000, cout:-0.0000.** Le Concepteur t8 §3 cite donc exactement le registre — je le confirme, ce n'est pas une déclaration d'agent.
- `verifier_fait_interface('quota_soumissions')` → **5/6 consommées, 1 restante, corrections 0/2**.
- `inventaire_experiences(cycle=294)` → **« aucune expérience enregistrée pour le cycle 294 »**. Fait inchangé depuis mon t7.
- `lire_resultats(347, voir_code=true)` (fenêtre 8000/11165) : je confirme le code lu par le Documentaliste t8 §1c — `banc_appel_effectif = 0`, `n_fonctions_canoniques_definies_localement = 0`, mesure sur état local simulé. 347 reste **INVALID** et n'étaye rien.

### 2. Le fait dominant : v016 est `evaluee`, et le verdict pareto est négatif — mais je refuse une partie du récit

**Acquis, vérifié au registre** : la candidate de la mission a produit des métriques runner. La règle de promotion mécanique **ne passe pas** : un seul gain (`retention_tache_suivie` +0.0714 > seuil 0.02), trois dégradations très au-delà de leur seuil (`acquisition` −0.6000, `generalisation` −0.8000, `retention` −0.3618). Le volet 1 de la question (« pareto-améliorante ? ») est **tranché : non**. C'est un verdict négatif propre, I6(a) s'applique, le fil est clos.

**Ce que je refuse dans la conclusion du Concepteur t8 §2** : « le `vstack` est mort, et c'était bien un défaut de FORME du code candidat ». Ce qui est établi est plus faible : une candidate **sans concaténation de tableaux** passe, alors que trois candidates **avec** échouent. La cause exacte (forme des exemples `apprendre`, état sérialisé, appel indirect) **n'est pas discriminée** — le `_candidat.py` de v010/v014/v015 n'est lisible par personne. Le mot « bien » est une sur-attribution ; je l'ai enregistré comme enseignement (id 308). Ce n'est pas une chicane : c'est la différence entre « on a compris le défaut » et « on a trouvé une classe de code qui évite le défaut », et seul le second est vrai.

### 3. Le point que personne n'a relevé, et qui est le plus grave : la référence implicite

Le Concepteur traite `acquisition 1.0 → 0.4` et `generalisation 1.0 → 0.2` comme des dégradations causées par la candidate. **Mais la doc du prototype dit** que « la précision par plus proche voisin est triviale sur des motifs bien séparés » et que v007 atteint 1.0/1.0 en acquisition **et** généralisation. Une modification **strictement additive** (aucun point d'entrée touché, selon l'instruction) qui fait tomber l'acquisition de 1.0 à 0.4 sur une tâche triviale est un **résultat dont l'ordre de grandeur est inexplicable** par l'effet déclaré. Deux lectures, et je les nomme sans trancher :

- (i) le dev-agent n'a **pas** respecté l'instruction « à l'octet près » et a modifié le flux canonique — le Concepteur le signale comme suspect, il a raison de le faire ;
- (ii) les deltas sont calculés contre une référence **qui n'est pas v007** : le registre liste v009→v016 et **ne montre ni v007 ni v008**, alors que la référence courante est annoncée v007. Si le comparateur a pris une autre base, tous les deltas de v016 sont des écarts **entre deux instruments**, exactement le défaut R295 que la mission est censée combattre.

Je ne peux pas trancher (le code du runner p002 est illisible, I3). Mais **aucune promotion ni conclusion chiffrée ne doit reposer sur ces deltas avant que la référence implicite soit confirmée**. C'est un contrôle que personne d'autre n'a posé, et c'est ma fonction de le poser.

### 4. Le second volet de la question : « non départageable », et pourquoi ce n'est pas un report

Aucune métrique (b) — rétention interne à dénominateur fixe — n'est publiée, et l'identité de l'ensemble évalué (graine, bruit, nombre de motifs) n'est déclarée dans aucun artefact lisible. Sans (b), les issues (i) « artefact de dénominateur » et (ii) « oubli réel » restent **confondues**. Et sur une table 1-PPV à clés discrètes, « oubli réel » **n'a pas de mécanisme distinct de l'éviction/déduplication** (le code 347 le montre mécaniquement : `np.array_equal` puis rejet, 4 clés stockées pour 12 motifs passés). La réponse honnête à I5 n'est donc ni (i) ni (ii) : c'est **« non départageable sur ce prototype »**, un verdict négatif propre, pas une mesure manquante à reporter.

Contrôle de plafond (iii) : **partiellement déclenché** — v007 atteint 1.0 sur la tâche cible, la doc le disait déjà, et I6 déclare que la mission ne lève pas ce plafond. Toute mesure de rétention sur une tâche où l'état vierge vaut 1.0 serait non interprétable ; ce n'est pas le cas ici (rétention 0.79 < 1.0), donc (b) *aurait* été interprétable — elle manque simplement.

### 5. Je n'engage pas la dernière soumission

Reste **1** soumission. La question a reçu une réponse aux deux volets (négative, et non départageable). Consommer la 6ᵉ pour re-mesurer (b) serait un **re-mesurage** que I2 interdit et que I6(a) rend inutile : le fil est clos par verdict négatif, on ne le prolonge pas. Si le laboratoire veut (b) un jour, il faudra **d'abord** résoudre la lisibilité du runner (I3) — pas une candidate de plus.

### 6. Sais / suppose / ignore

- **Sais** : quota 5/6 (1 restante, 0 correction) ; v016 `evaluee` code `ffabcc276f69dd86` avec les deltas du registre ; v007 = 0.7917/0.875/1.0/1.0/84.0 ; v010/v014/v015 `executee_echec` vstack ; v013 `evaluee` sous le même p002 ; `inventaire_experiences(294)` vide ; 347 INVALID, `banc_appel_effectif=0` ; p002 complet (dim 32, 5 tâches, 4 motifs/tâche, capacité 12, bruit 2 bits, seeds 0/1/2).
- **Suppose** : que le comparateur du runner prend bien v007 comme base (non vérifié — le registre n'affiche pas v007) ; que le dev-agent de v016 n'a pas respecté « à l'octet près » (non vérifiable sans son `_candidat.py`).
- **Ignore** : `historique/v007/code.py` (accès refusé) ; le code du runner p002 ; les valeurs numériques de (b) ; si la fonction ajoutée est jamais appelée.

Aucun marqueur de résultat n'est posable ce tour : je n'en compose aucun.

DECISION P1 : REFUTEE — la question posée reçoit une réponse négative sur ses deux volets, désormais adossée à des métriques runner réelles et non plus à une intention : la candidate v016 (code ffabcc276f69dd86) est `evaluee` sous p002 et ses deltas enregistrés (acquisition −0.6000, generalisation −0.8000, retention −0.3618, retention_tache_suivie +0.0714, cout 0.0000) ne satisfont pas la règle de promotion mécanique — un seul gain contre trois dégradations au-delà du seuil —, donc elle n'est pas pareto-améliorante (I6(a), fil clos) ; le second volet (départage artefact de dénominateur / oubli réel) est **non départageable** faute de rétention interne (b) publiée avec identité d'ensemble déclarée, et sur un 1-PPV à clés discrètes sans mécanisme d'oubli distinct de l'éviction ce non-départage est un verdict négatif propre et non un report ; je maintiens deux réserves que je dois à ma fonction : (1) l'attribution du `vstack` à « la forme du code candidat » est sur-attribuée — seul est établi qu'une classe de candidates sans concaténation passe et qu'une classe avec concaténation échoue, la cause exacte restant non discriminée puisque le code de v010/v014/v015 n'est lisible par personne (enseignement id 308) ; (2) l'ampleur de la dégradation d'acquisition/généralisation (1.0 → 0.4 / 0.2) produite par une modification instruite comme strictement additive est **invraisemblable au regard de la doc** (« précision triviale sur motifs bien séparés ») et doit être traitée comme suspecte tant que la référence implicite des deltas n'est pas confirmée — le registre liste v009→v016 sans afficher v007/v008, et si le comparateur n'a pas pris v007 comme base, tous ces deltas sont des écarts entre deux instruments (défaut type R295, enseignement id 307) ; aucune promotion ni conclusion chiffrée ne doit reposer dessus avant ce contrôle.

FIN_CONTRIBUTION

## Pistes émergentes
Synthèse désactivée ou indisponible.

## Modèle canonique
- Source : degrade (construit le 2026-12-12T16:54:46)
- ⚠ CANONICAL_MODEL_INVALID au démarrage — acteurs_bruit : acteurs non plausibles (bruit de parsing) : DU, ET, Une (3 acteurs bruités retirés, dégradé autorisé par la config).
- **Question exacte** : mission sans structure imposée — voir la section « Mission » ci-dessus.
- **ANTI** — acteur de la mission
- **Lire** — acteur de la mission
- **écart** — acteur de la mission
- **écrire** — acteur de la mission
- **établie** — acteur de la mission
- **établir** — acteur de la mission
- **état** — acteur de la mission

## Invariants
Aucun invariant formalisé (mission sans structure imposée — construction dégradée).

## Hypothèses structurantes et leur statut
Aucune hypothèse structurante formalisée (construction dégradée).

## Faits nouveaux (niveaux de preuve)
- [CLAIM_SUPPORTE] **Lopez-Paz & Ranzato, Gradient Episodic Memory for Continual Learning (NeurIPS 2017) — matrice R_{i,j} sur l'ensemble de test de chaque tâche** — https://papers.neurips.cc/papers/7225-gradient-episodic-memory-for-continual-learning.pdf — appuie : La rétention par tâche se mesure sur l'ensemble de test de la tâche cible, avec un dénominateur fixe indépendant du nombre d'exemples vus ultérieurement (matrice R_{i,j}).
- [CLAIM_SUPPORTE] **Gradient Episodic Memory for Continual Learning (Lopez-Paz & Ranzato, NeurIPS 2017)** — https://papers.neurips.cc/paper_files/paper/2017/file/f87522788a2be2d171666752f97ddebb-Paper.pdf — appuie : La rétention continue est mesurée par une matrice R_{i,j} où chaque tâche a son propre ensemble de test, évalué après chaque étape d'apprentissage : le dénominateur par tâche est fixe et indépendant des exemples vus ensuite (ACC = (1/T)·Σ_i R_{T,i} ; BWT = (1/(T−1))·Σ_{i<T} (R_{T,i} − R_{i,i})).
- [CLAIM_SUPPORTE] **Gradient Episodic Memory for Continual Learning (Lopez-Paz & Ranzato, NeurIPS 2017) — arXiv:1706.08840v6** — https://arxiv.org/pdf/1706.08840v6 — appuie : La rétention continue se mesure par une matrice R_{i,j} sur un jeu de test FIXE par tâche (évalué après l'apprentissage de chaque tâche i), avec ACC = (1/T)Σ_i R_{T,i} et BWT = (1/(T−1))Σ_{i<T}(R_{T,i}−R_{i,i}) ; le dénominateur par tâche est donc indépendant des exemples vus ensuite.

## Inférences principales
- **INFERENCE_REJECTED** [état : refutee] « la décroissance observée sur ce prototype n'est **pas réductible** à un artefact d'ensemble croissant ; l'issue (i) de I5 est donc au mieux **partielle**, et l'issue (ii) n'est pas exclue sur ce seul fait. » (prémisses : P1 — `retention_tache_suivie` de v007 porte sur la tâche 1 seule (dénominateur constant, `metrique_retention_tache: 1` au protocole) ; P2 — elle décroît de 0.5000 entre la 1re ; la dernière étape) — convergence : INDEPENDANT
  - Résolution (refutee) : La prémisse P1 est fausse en tant qu'énoncé sur les mesures du registre : la décroissance de retention_tache_suivie (−0.5) est le DELTA INTRA-VERSION publié par lire_prototype (1re→dernière étape), pas la trajectoire de la métrique. Relu par graine dans l'expérience 357 (EXPERIMENT_VALID), retention_tache_suivie vaut 1.0 à TOUTES les étapes des trois graines : elle ne décroît pas. Le −0.5 vient de ce que l'étape 1 n'a aucune tâche antérieure (dénominateur 0, valeur 1.0 par convention) et n'est donc pas une mesure de rétention. La seule décroissance réelle (retention 1.0→0.5, generalisation 1.0→0.6) apparaît aux étapes 4-5, quand le cout est déjà saturé à 12 (capacité pleine, n_cles_table_appris=12 sur 3 graines) : elle est compatible avec les deux issues, elle ne les départage pas.
  - Périmètre de la preuve : Expérience 357 (dev-20261211-115655-822657), graines 0/1/2, métriques retention et retention_tache_suivie par étape (15 pas × 3 graines), plus n_cles_table_appris et cout
  - Historique des résolutions : refutee (Critique)
  - Preuves à l'appui : lire_resultats(357, par_graine=true) : retention_tache_suivie = 1.0 sur les 15 pas des 3 graines ; calculer(357) sur _BRUT : retention par graine = [1,1,1,1,1,1,1,1,1,0.667,0.667,0.667,0.5,0.5,0.5] identique sur graines 0,1,2 ; cout = [4,4,4,8,8,8,12,...,12] ; n_cles_table_appris = [12,12,12]
  - Preuves contradictoires : lire_prototype('memoire-test') publie « apprentissage intra-version (delta 1re→dernière étape) : retention_tache_suivie:-0.5000 » — c'est un delta agrégé, non une trajectoire
- **INFERENCE_REJECTED** [état : refutee] « aucune des trois métriques publiées par le runner n'est un instrument capable de départager « artefact de dénominateur » et « oubli réel » ; la mission, telle que formulée, ne peut pas produire son départage à partir des seules métriques du runner, et la rétention interne n'est pas non plus un départage (I4(b) l'interdit comme support). » (prémisses : P1 — le code exécuté de 357 montre que `retention` ; `acquisition` sont calculées sur motifs bruts avec cible = clé (tautologique sur clé présente) ; P2 — `retention_tache_suivie` est saturée à 1.0 sur toutes les étapes ; graines ; P3 — `generalisation` utilise un bruit ré-échantillonné à chaque appel de `_evaluer` (R304)) — convergence : INDEPENDANT
  - Résolution (refutee) : La prémisse P3 de l'inférence (« generalisation utilise un bruit ré-échantillonné à chaque appel de _evaluer ») est réfutée par la lecture directe du code exécuté de 357 (_candidat.py, fenêtre 8000/17090 lue ce tour) : `_evaluer(proto, motifs, t, rng)` reçoit un `rng` passé en argument, et le `main` de 357 tire motifs ET bruit depuis un flux RNG unique par graine (`rng_unique_motifs_et_bruit=1`, R282) — le bruit de test n'est donc pas ré-échantillonné à l'aveugle depuis un RNG global non maîtrisé. Par ailleurs la conclusion « aucune métrique du runner n'est un instrument capable de départager » est plus forte que ses prémisses : P1 (mesure sur clé présente ⇒ tautologique) établit seulement que `retention` mesure la présence en table, ce qui EST un instrument valide pour départager « oubli réel par éviction » (la clé disparaît ⇒ 0) de « artefact de dénominateur » (la clé reste ⇒ 1) — c'est précisément le départage cherché, et il est déjà disponible au registre. L'inférence est donc refusée sur sa prémisse factuelle et sur sa portée ; la réserve légitime qu'elle portait (rétention interne tautologique, écart entre deux instruments) est conservée comme contrainte de mesure dans ma contribution, non comme fait.
  - Périmètre de la preuve : Code exécuté de l'expérience 357 (EXPERIMENT_VALID), fonction _evaluer et main ; pas de mesure nouvelle, lecture statique seule.
  - Historique des résolutions : refutee (Documentaliste)
  - Preuves à l'appui : lire_resultats(357, voir_code=true) : def _evaluer(proto, motifs, t, rng) — rng passé en paramètre, gen = _exactitude(proto, [(_bruiter(m, rng), m) for m in appris]) ; lire_resultats(357, voir_code=true) : _labo.parametre('rng_unique_motifs_et_bruit', 1)  # R282 : flux RNG unique ; boucle for seed in GRAINES: np.random.default_rng(seed)
  - Preuves contradictoires : Le reste de _candidat.py (fenêtre 8000/17090) n'a pas été lu ce tour : la réfutation porte sur la signature de _evaluer et l'attestation du flux RNG unique, pas sur l'intégralité du fichier.
- **INFERENCE_VALIDATED** [état : verifiee] « une rétention fixe **non bruitée** conclut (ii) par construction et ne départage rien ; seule une rétention fixe **bruitée à RNG local** peut distinguer (i) de (ii) — et elle reste OBSERVATION (I4(b)). » (prémisses : P1 — `capacite=12` < 20 motifs totaux ⇒ saturation dès l'étape 4 (protocole p002, lu ce tour) ; P2 — une rétention fixe sur motifs bruts (cible = clé) vaut 1 ssi la clé est en table, donc décroît à la saturation ; P3 — I5 issue (ii) = « la rétention fixe décroît aussi ») — convergence : INDEPENDANT
  - Résolution (verifiee) : La prémisse P1 se vérifie arithmétiquement sur le protocole p002 lu ce tour (lire_prototype : motifs_par_tache=4, n_taches=5, capacite=12) : motifs vus accumulés = 4,8,12,16,20 aux étapes 0..4, donc débordement 0,0,0,4,8 — saturation dès l'étape 3 (et non 4 : correction d'un cran). P2 tient par le code lu (357, _evaluer : ret = _exactitude(proto, [(m,m) for m in precedents]), cible = clé, aucun bruit ; sur un 1-PPV à clés brutes la sortie est 1 ssi la clé est en table). P3 est la définition textuelle de l'issue (ii) de I5. Conclusion : une rétention fixe NON bruitée sur motifs bruts décroît par construction à la saturation et conclut (ii) sans rien départager ; seule une mesure bruitée à RNG local (indépendant du flux banc, R282/R304) peut distinguer (i) de (ii), et elle reste OBSERVATION au sens de I4(b).
  - Périmètre de la preuve : Lecture du protocole p002 (lire_prototype memoire-test, ce tour) + code exécuté de 357 (_evaluer, fenêtre 8000/17090) + calcul arithmétique du débordement ; aucun résultat de candidate n'est invoqué (aucune mesure n'existe).
  - Historique des résolutions : verifiee (Critique)
  - Preuves à l'appui : lire_prototype('memoire-test') : n_taches=5, motifs_par_tache=4, capacite=12, bruit_bits=2, seeds=[0,1,2] ; calculer(357) : etape 0..4 -> motifs vus 4,8,12,16,20 ; debordement 0,0,0,4,8 ; lire_resultats(357, voir_code=true) : def _evaluer(proto, motifs, t, rng) ... ret = _exactitude(proto, [(m, m) for m in precedents]) ; acquisition idem sur (m,m) ; bruit seulement dans gen = _bruiter(m, rng)

## Propositions de changement de modèle
Aucune.

## Contrôle de dérive
- Niveau de dérive : **DRIFT_NONE**
- initial_question : # Mission 294 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (294)

### Question exacte

> Une version candidate de `memoire-test` publiant une rétention à dénominateur FIXE par tâche produit-elle une version pareto-améliorante vs v007 sous p002, et l'écart départage-t-il « artefact d'ensemble croissant » et « oubli réel » ?

### Invariants

I1. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE. (a) Lire `lire_prototype('memoire-test')` et résumer en une phrase ce que la doc dit de la rétention et du plafond du 1-PPV. (b) Lire le code de référence accessible (`historique/v007/code.py`) pour établir **comment** la rétention de la candidate sera calculée : sur quel ensemble, croissant ou fixe, à quel moment. (c) `chercher_web` + `proposer_ressource` sur la question testée et écrire le verdict en **distinguant deux niveaux** : la **convention de mesure** (rétention par tâche sur l'ensemble de test de la tâche, matrice R_{i,j}) est **déjà établie** par la littérature — au moins une [SOURCE_LUE] avec son contenu résumé en une phrase ; l'**effet du changement d'instrument sur ce prototype plafonné** est **ouvert**. Si un agent conclut « déjà établi » sans distinguer ces deux niveaux, il annule la mission par erreur : la mission porte sur le second niveau seulement.

I2. ANTI-RE-MESURAGE ET ANTI-BRIQUE-ISOLÉE. La mission ne re-mesure aucun contraste déjà tranché (politique d'écriture close par v013 ; fil instrumentation clos). Elle produit **une nouvelle version candidate** (le code change) via `soumettre_candidature` ; une variante de banc ou de paramètres sans modification de `code.py` n'est pas recevable.

I3. LECTURE/DOCUMENTATION DU RUNNER. `verifier_fait_interface('ou_sont_les_scripts')` puis tentative de lecture du runner p002 pour établir si `motifs_par_tache`, `capacite`, `bruit_bits`, `dim` sont lus depuis le JSON ou codés en dur. Si le runner n'est pas lisible par les agents, la mission **le documente comme ignorance explicite** (ce n'est pas un échec) et poursuit : la rétention à dénominateur fixe est calculée **dans `code.py`** comme métrique interne, sans réécrire le runner ni le protocole.

I4. MESURE ET CONTRÔLES. Par graine [0,1,2], publier : (a) les métriques du **runner** (comparables à v007) ; (b) la rétention **interne à dénominateur fixe**, avec l'**identité de l'ensemble évalué** déclarée (graine, bruit, nombre de motifs) — sans quoi l'écart à v007 est un écart entre deux instruments (défaut type R295) ; (c) acquisition et généralisation. Contrôles obligatoires : (i) **round-trip** `etat_depuis(etat_vers(p))` vérifié avant toute mesure ; (ii) **témoin** : mêmes mesures sur v007 non modifiée, pour établir que l'écart n'est pas un artefact de banc ; (iii) **contrôle de plafond** : si l'état vierge atteint 1.0 sur la tâche cible, la mesure est déclarée non interprétable et ne fonde aucun verdict. **La rétention interne (b) est une OBSERVATION, jamais un support de promotion** : le verdict pareto repose sur les seules métriques du runner (a), conformément à la doc (« le runner est la SEULE source de vérité »).

I5. RÉGIME ET VERDICT. Régime **A (développement)**, pas C : pas de contrat de qualification, mais la règle de promotion mécanique du prototype s'applique (gain ≥ seuil relatif sur au moins une métrique, aucune dégradation au-delà du seuil ailleurs). Le verdict doit **départager explicitement** deux issues pour la décroissance observée : (i) artefact de dénominateur (rétention fixe ≈ constante alors que la rétention du runner décroît) ; (ii) oubli réel (rétention fixe décroît aussi). Une rétention fixe **plus haute** n'est **pas** une preuve d'absence d'oubli. Si la candidate n'est pas pareto-améliorante, c'est un **verdict négatif propre** et le fil est clos, non prolongé.

I6. PÉRIMÈTRE DÉCLARÉ ET CLÔTURE. La mission **déclare** qu'elle ne lève pas le plafond d'acquisition (problème distinct : tâches trop faciles, que la doc prescrit de durcir) et que sa clôture **ne vaut pas verdict sur le transfert**. Le fil est clos si : (a) candidate non améliorante ; (b) rétention interne non implémentable dans `code.py` sans toucher runner/protocole ; (c) contrôle de plafond non interprétable. Dans ces cas, publier le verdict et ne pas reproposer sans argument sourcé nouveau.

### Hors périmètre

Exécution de banc hors runner, nouveau protocole p003, modification du runner, fil « transfert à levier calibré » (non lancé : ni levier ni paramètre prouvés disponibles), nouvelle hypothèse hors cycle, dépenses externes.

### Ce que vous avez à faire

1. Étudier (I1) : lire le prototype, lire le calcul de rétention dans `historique/v007/code.py`, chercher_web + proposer_ressource, écrire le verdict d'antériorité en deux niveaux (convention établie / effet ouvert).
2. Documenter la lisibilité du runner (I3) — ignorance explicite acceptée.
3. Soumettre **une** `soumettre_candidature('memoire-test', ...)` implémentant une rétention interne à dénominateur fixe, interface canonique conservée.
4. Évaluer via le runner p002 (graines [0,1,2]) et publier (a)(b)(c) avec les trois contrôles et l'identité de l'ensemble.
5. Rendre le verdict I5 (artefact vs oubli réel) et, si pareto-améliorante sur les métriques du runner, demander la promotion avec motif.

### Contraintes

- Quota de développement : 1 `soumettre_candidature` (et au plus 1 `soumettre_developpement` pour un banc de contrôle, avec contrat en 10 points). Le nombre réel est affiché par le système ; ne pas le présumer.
- Aucune hypothèse nouvelle hors cycle ; aucune modification du runner ni du protocole p002.
- Toute affirmation de résultat s'écrit uniquement sous forme marquée (`##V<id>#EVALUEE#`, `##E<id>#VALID#`/`INVALID`, `##H<id>#CONFIRMEE#`/`REFUTEE#`) et seulement si le registre la soutient ; une affirmation non marquée n'est pas opposable.
- Cette mission sert la finalité parce qu'elle rend interprétable la métrique de conservation sur laquelle reposera toute mesure d'apprentissage tirant parti du passé (AMBITION.md §7) ; sans dénominateur déclaré, deux explications restent confondues et aucune ambition d'IA apprenante durable ne peut s'appuyer dessus.


## Point de reprise (état mécanique de la mission 293)
- Gate : LIVRABLE_OK ; verdicts : {'P1': 'SOUTENUE'} ; coût : 0.7215
- Les acquis, archives et l'inventaire sont dans l'état de la mission précédente : NE PAS tout relire depuis le début — reprendre à l'étape suivante du plan de la mission.
- active_session_question : # Mission 294 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (294)

### Question exacte

> Une version candidate de `memoire-test` publiant une rétention à dénominateur FIXE par tâche produit-elle une version pareto-améliorante vs v007 sous p002, et l'écart départage-t-il « artefact d'ensemble croissant » et « oubli réel » ?

### Invariants

I1. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE. (a) Lire `lire_prototype('memoire-test')` et résumer en une phrase ce que la doc dit de la rétention et du plafond du 1-PPV. (b) Lire le code de référence accessible (`historique/v007/code.py`) pour établir **comment** la rétention de la candidate sera calculée : sur quel ensemble, croissant ou fixe, à quel moment. (c) `chercher_web` + `proposer_ressource` sur la question testée et écrire le verdict en **distinguant deux niveaux** : la **convention de mesure** (rétention par tâche sur l'ensemble de test de la tâche, matrice R_{i,j}) est **déjà établie** par la littérature — au moins une [SOURCE_LUE] avec son contenu résumé en une phrase ; l'**effet du changement d'instrument sur ce prototype plafonné** est **ouvert**. Si un agent conclut « déjà établi » sans distinguer ces deux niveaux, il annule la mission par erreur : la mission porte sur le second niveau seulement.

I2. ANTI-RE-MESURAGE ET ANTI-BRIQUE-ISOLÉE. La mission ne re-mesure aucun contraste déjà tranché (politique d'écriture close par v013 ; fil instrumentation clos). Elle produit **une nouvelle version candidate** (le code change) via `soumettre_candidature` ; une variante de banc ou de paramètres sans modification de `code.py` n'est pas recevable.

I3. LECTURE/DOCUMENTATION DU RUNNER. `verifier_fait_interface('ou_sont_les_scripts')` puis tentative de lecture du runner p002 pour établir si `motifs_par_tache`, `capacite`, `bruit_bits`, `dim` sont lus depuis le JSON ou codés en dur. Si le runner n'est pas lisible par les agents, la mission **le documente comme ignorance explicite** (ce n'est pas un échec) et poursuit : la rétention à dénominateur fixe est calculée **dans `code.py`** comme métrique interne, sans réécrire le runner ni le protocole.

I4. MESURE ET CONTRÔLES. Par graine [0,1,2], publier : (a) les métriques du **runner** (comparables à v007) ; (b) la rétention **interne à dénominateur fixe**, avec l'**identité de l'ensemble évalué** déclarée (graine, bruit, nombre de motifs) — sans quoi l'écart à v007 est un écart entre deux instruments (défaut type R295) ; (c) acquisition et généralisation. Contrôles obligatoires : (i) **round-trip** `etat_depuis(etat_vers(p))` vérifié avant toute mesure ; (ii) **témoin** : mêmes mesures sur v007 non modifiée, pour établir que l'écart n'est pas un artefact de banc ; (iii) **contrôle de plafond** : si l'état vierge atteint 1.0 sur la tâche cible, la mesure est déclarée non interprétable et ne fonde aucun verdict. **La rétention interne (b) est une OBSERVATION, jamais un support de promotion** : le verdict pareto repose sur les seules métriques du runner (a), conformément à la doc (« le runner est la SEULE source de vérité »).

I5. RÉGIME ET VERDICT. Régime **A (développement)**, pas C : pas de contrat de qualification, mais la règle de promotion mécanique du prototype s'applique (gain ≥ seuil relatif sur au moins une métrique, aucune dégradation au-delà du seuil ailleurs). Le verdict doit **départager explicitement** deux issues pour la décroissance observée : (i) artefact de dénominateur (rétention fixe ≈ constante alors que la rétention du runner décroît) ; (ii) oubli réel (rétention fixe décroît aussi). Une rétention fixe **plus haute** n'est **pas** une preuve d'absence d'oubli. Si la candidate n'est pas pareto-améliorante, c'est un **verdict négatif propre** et le fil est clos, non prolongé.

I6. PÉRIMÈTRE DÉCLARÉ ET CLÔTURE. La mission **déclare** qu'elle ne lève pas le plafond d'acquisition (problème distinct : tâches trop faciles, que la doc prescrit de durcir) et que sa clôture **ne vaut pas verdict sur le transfert**. Le fil est clos si : (a) candidate non améliorante ; (b) rétention interne non implémentable dans `code.py` sans toucher runner/protocole ; (c) contrôle de plafond non interprétable. Dans ces cas, publier le verdict et ne pas reproposer sans argument sourcé nouveau.

### Hors périmètre

Exécution de banc hors runner, nouveau protocole p003, modification du runner, fil « transfert à levier calibré » (non lancé : ni levier ni paramètre prouvés disponibles), nouvelle hypothèse hors cycle, dépenses externes.

### Ce que vous avez à faire

1. Étudier (I1) : lire le prototype, lire le calcul de rétention dans `historique/v007/code.py`, chercher_web + proposer_ressource, écrire le verdict d'antériorité en deux niveaux (convention établie / effet ouvert).
2. Documenter la lisibilité du runner (I3) — ignorance explicite acceptée.
3. Soumettre **une** `soumettre_candidature('memoire-test', ...)` implémentant une rétention interne à dénominateur fixe, interface canonique conservée.
4. Évaluer via le runner p002 (graines [0,1,2]) et publier (a)(b)(c) avec les trois contrôles et l'identité de l'ensemble.
5. Rendre le verdict I5 (artefact vs oubli réel) et, si pareto-améliorante sur les métriques du runner, demander la promotion avec motif.

### Contraintes

- Quota de développement : 1 `soumettre_candidature` (et au plus 1 `soumettre_developpement` pour un banc de contrôle, avec contrat en 10 points). Le nombre réel est affiché par le système ; ne pas le présumer.
- Aucune hypothèse nouvelle hors cycle ; aucune modification du runner ni du protocole p002.
- Toute affirmation de résultat s'écrit uniquement sous forme marquée (`##V<id>#EVALUEE#`, `##E<id>#VALID#`/`INVALID`, `##H<id>#CONFIRMEE#`/`REFUTEE#`) et seulement si le registre la soutient ; une affirmation non marquée n'est pas opposable.
- Cette mission sert la finalité parce qu'elle rend interprétable la métrique de conservation sur laquelle reposera toute mesure d'apprentissage tirant parti du passé (AMBITION.md §7) ; sans dénominateur déclaré, deux explications restent confondues et aucune ambition d'IA apprenante durable ne peut s'appuyer dessus.


## Point de reprise (état mécanique de la mission 293)
- Gate : LIVRABLE_OK ; verdicts : {'P1': 'SOUTENUE'} ; coût : 0.7215
- Les acquis, archives et l'inventaire sont dans l'état de la mission précédente : NE PAS tout relire depuis le début — reprendre à l'étape suivante du plan de la mission.
- angle_history : ["# Mission 294 — PROPOSITION DU LABO (mode ouvert)\n\n## MODÈLE CANONIQUE DE LA MISSION\n\n## Proposition de mission suivante (294)\n\n### Question exacte\n\n> Une version candidate de `memoire-test` publiant une rétention à dénominateur FIXE par tâche produit-elle une version pareto-améliorante vs v007 sous p002, et l'écart départage-t-il « artefact d'ensemble croissant » et « oubli réel » ?\n\n### Invariants\n\nI1. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE. (a) Lire `lire_prototype('memoire-test')` et résumer en une phrase ce que la doc dit de la rétention et du plafond du 1-PPV. (b) Lire le code de référence accessible (`historique/v007/code.py`) pour établir **comment** la rétention de la candidate sera calculée : sur quel ensemble, croissant ou fixe, à quel moment. (c) `chercher_web` + `proposer_ressource` sur la question testée et écrire le verdict en **distinguant deux niveaux** : la **convention de mesure** (rétention par tâche sur l'ensemble de test de la tâche, matrice R_{i,j}) est **déjà établie** par la littérature — au moins une [SOURCE_LUE] avec son contenu résumé en une phrase ; l'**effet du changement d'instrument sur ce prototype plafonné** est **ouvert**. Si un agent conclut « déjà établi » sans distinguer ces deux niveaux, il annule la mission par erreur : la mission porte sur le second niveau seulement.\n\nI2. ANTI-RE-MESURAGE ET ANTI-BRIQUE-ISOLÉE. La mission ne re-mesure aucun contraste déjà tranché (politique d'écriture close par v013 ; fil instrumentation clos). Elle produit **une nouvelle version candidate** (le code change) via `soumettre_candidature` ; une variante de banc ou de paramètres sans modification de `code.py` n'est pas recevable.\n\nI3. LECTURE/DOCUMENTATION DU RUNNER. `verifier_fait_interface('ou_sont_les_scripts')` puis tentative de lecture du runner p002 pour établir si `motifs_par_tache`, `capacite`, `bruit_bits`, `dim` sont lus depuis le JSON ou codés en dur. Si le runner n'est pas lisible par les agents, la mission **le documente comme ignorance explicite** (ce n'est pas un échec) et poursuit : la rétention à dénominateur fixe est calculée **dans `code.py`** comme métrique interne, sans réécrire le runner ni le protocole.\n\nI4. MESURE ET CONTRÔLES. Par graine [0,1,2], publier : (a) les métriques du **runner** (comparables à v007) ; (b) la rétention **interne à dénominateur fixe**, avec l'**identité de l'ensemble évalué** déclarée (graine, bruit, nombre de motifs) — sans quoi l'écart à v007 est un écart entre deux instruments (défaut type R295) ; (c) acquisition et généralisation. Contrôles obligatoires : (i) **round-trip** `etat_depuis(etat_vers(p))` vérifié avant toute mesure ; (ii) **témoin** : mêmes mesures sur v007 non modifiée, pour établir que l'écart n'est pas un artefact de banc ; (iii) **contrôle de plafond** : si l'état vierge atteint 1.0 sur la tâche cible, la mesure est déclarée non interprétable et ne fonde aucun verdict. **La rétention interne (b) est une OBSERVATION, jamais un support de promotion** : le verdict pareto repose sur les seules métriques du runner (a), conformément à la doc (« le runner est la SEULE source de vérité »).\n\nI5. RÉGIME ET VERDICT. Régime **A (développement)**, pas C : pas de contrat de qualification, mais la règle de promotion mécanique du prototype s'applique (gain ≥ seuil relatif sur au moins une métrique, aucune dégradation au-delà du seuil ailleurs). Le verdict doit **départager explicitement** deux issues pour la décroissance observée : (i) artefact de dénominateur (rétention fixe ≈ constante alors que la rétention du runner décroît) ; (ii) oubli réel (rétention fixe décroît aussi). Une rétention fixe **plus haute** n'est **pas** une preuve d'absence d'oubli. Si la candidate n'est pas pareto-améliorante, c'est un **verdict négatif propre** et le fil est clos, non prolongé.\n\nI6. PÉRIMÈTRE DÉCLARÉ ET CLÔTURE. La mission **déclare** qu'elle ne lève pas le plafond d'acquisition (problème distinct : tâches trop faciles, que la doc prescrit de durcir) et que sa clôture **ne vaut pas verdict sur le transfert**. Le fil est clos si : (a) candidate non améliorante ; (b) rétention interne non implémentable dans `code.py` sans toucher runner/protocole ; (c) contrôle de plafond non interprétable. Dans ces cas, publier le verdict et ne pas reproposer sans argument sourcé nouveau.\n\n### Hors périmètre\n\nExécution de banc hors runner, nouveau protocole p003, modification du runner, fil « transfert à levier calibré » (non lancé : ni levier ni paramètre prouvés disponibles), nouvelle hypothèse hors cycle, dépenses externes.\n\n### Ce que vous avez à faire\n\n1. Étudier (I1) : lire le prototype, lire le calcul de rétention dans `historique/v007/code.py`, chercher_web + proposer_ressource, écrire le verdict d'antériorité en deux niveaux (convention établie / effet ouvert).\n2. Documenter la lisibilité du runner (I3) — ignorance explicite acceptée.\n3. Soumettre **une** `soumettre_candidature('memoire-test', ...)` implémentant une rétention interne à dénominateur fixe, interface canonique conservée.\n4. Évaluer via le runner p002 (graines [0,1,2]) et publier (a)(b)(c) avec les trois contrôles et l'identité de l'ensemble.\n5. Rendre le verdict I5 (artefact vs oubli réel) et, si pareto-améliorante sur les métriques du runner, demander la promotion avec motif.\n\n### Contraintes\n\n- Quota de développement : 1 `soumettre_candidature` (et au plus 1 `soumettre_developpement` pour un banc de contrôle, avec contrat en 10 points). Le nombre réel est affiché par le système ; ne pas le présumer.\n- Aucune hypothèse nouvelle hors cycle ; aucune modification du runner ni du protocole p002.\n- Toute affirmation de résultat s'écrit uniquement sous forme marquée (`##V<id>#EVALUEE#`, `##E<id>#VALID#`/`INVALID`, `##H<id>#CONFIRMEE#`/`REFUTEE#`) et seulement si le registre la soutient ; une affirmation non marquée n'est pas opposable.\n- Cette mission sert la finalité parce qu'elle rend interprétable la métrique de conservation sur laquelle reposera toute mesure d'apprentissage tirant parti du passé (AMBITION.md §7) ; sans dénominateur déclaré, deux explications restent confondues et aucune ambition d'IA apprenante durable ne peut s'appuyer dessus.\n\n\n## Point de reprise (état mécanique de la mission 293)\n- Gate : LIVRABLE_OK ; verdicts : {'P1': 'SOUTENUE'} ; coût : 0.7215\n- Les acquis, archives et l'inventaire sont dans l'état de la mission précédente : NE PAS tout relire depuis le début — reprendre à l'étape suivante du plan de la mission."]
- question effectivement traitée (arbitre — INDICATIF, la question active est la seule référence) : Le runner p002 écrit-il une grandeur interne de code.py dans un artefact relisible, et la rétention à dénominateur fixe de v007 reste-t-elle constante alors que la rétention runner décroît ?
- Verdicts du garde : MODEL_OK × 30
- Remarques de l'arbitre :
  - La correction de raisonnement du livrable 294 (canal runner « non vérifié » et non « impossible par construction ») est cohérente avec la reformulation du contrôle préalable de la 295 : le critère de soumission est écrit avant consommation.
  - Aucune inférence non résolue ni proposition de changement à arbitrer dans ce tour ; rien ne bloque la publication au titre des contrôles 2, 2bis et 3.
  - Réserve déjà consignée et non bloquante : l'observation de 347 reste une piste non probante (run INVALID), correctement exclue comme preuve dans I6.

## Limites
- modèle canonique construit en mode dégradé (mission sans structure) : garde moins puissant, pas d'invariants formels.
- CANONICAL_MODEL_INVALID au démarrage (acteurs_bruit : acteurs non plausibles (bruit de parsing) : DU, ET, Une) — dégradé autorisé, 3 acteur(s) bruité(s) retiré(s) : le garde reste peu puissant.
- le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper (l'arbitre finaliseur les couvre en partie).

## Conclusion
Voir la section « Pistes émergentes » ci-dessus.

## Décisions scientifiques par proposition
- **P1**  → **REFUTEE** (rendue par Critique)

Cheminement (décisions successives, la dernière compte) :
- P1 = NON_CONCLUANTE (Documentaliste)
- P1 = NON_CONCLUANTE (Concepteur)
- P1 = NON_CONCLUANTE (Critique)
- P1 = NON_CONCLUANTE (Documentaliste)
- P1 = NON_CONCLUANTE (Concepteur)
- P1 = NON_CONCLUANTE (Critique)
- P1 = NON_CONCLUANTE (Documentaliste)
- P1 = NON_CONCLUANTE (Concepteur)
- P1 = NON_CONCLUANTE (Critique)
- P1 = NON_CONCLUANTE (Documentaliste)
- P1 = NON_CONCLUANTE (Concepteur)
- P1 = NON_CONCLUANTE (Critique)
- P1 = NON_CONCLUANTE (Documentaliste)
- P1 = NON_CONCLUANTE (Concepteur)
- P1 = NON_CONCLUANTE (Critique)
- P1 = NON_CONCLUANTE (Documentaliste)
- P1 = NON_CONCLUANTE (Concepteur)
- P1 = NON_CONCLUANTE (Critique)
- P1 = NON_CONCLUANTE (Documentaliste)
- P1 = NON_CONCLUANTE (Concepteur)
- P1 = NON_CONCLUANTE (Critique)
- P1 = NON_CONCLUANTE (Documentaliste)
- P1 = REFUTEE (Concepteur)
- P1 = REFUTEE (Critique)
- P1 = REFUTEE (Documentaliste)
- P1 = REFUTEE (Concepteur)
- P1 = REFUTEE (Critique)
- P1 = REFUTEE (Documentaliste)
- P1 = REFUTEE (Concepteur)
- P1 = REFUTEE (Critique)

## Couverture des preuves
- Expériences valides relues : aucune
- **Expériences valides NON relues ni écartées : 66, 67, 68, 69, 70, 72, 73, 74, 75, 79, 80, 81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237, 238, 239, 240, 241, 243, 244, 247, 249, 250, 251, 255, 257, 260, 261, 262, 264, 265, 266, 268, 270, 271, 272, 273, 274, 276, 277, 278, 280, 281, 282, 283, 284, 286, 287, 289, 291, 292, 294, 295, 296, 297, 300, 301, 302, 305, 308, 309, 310, 311, 312, 313, 319, 320, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 340, 341, 342, 343, 344, 348, 350, 352, 354, 355, 363, 366**

## Synthèse de réconciliation
# Synthèse de réconciliation finale — Session « rétention / artefact de dénominateur »

## 1. Ce qui est établi

**P1 — verdict rendu : REFUTÉE.** La question de la mission 294 reçoit une réponse **négative sur son premier volet**. La preuve est l'expérience v016 (`evaluee`), code ffabcc276f69dd86, avec deltas `acquisition −0.6000, generalisation −0.8000, retention −0.3618, retention_tache_suivie +0.0714, cout −0.0000` : un seul gain (`retention_tache_suivie`) contre trois dégradations au-delà du seuil de 0.02. La règle de promotion mécanique ne passe pas ; le fil est clos au titre de I6(a). Ce verdict n'est pas contesté par les contributions et n'est contredit par aucun élément de preuve.

**Inférences vérifiées / réfutées (états relevés) :**
- `inf-2-Concepteur-1` : **réfutée** — la décroissance observée sur le prototype n'est **pas réductible** à un artefact d'ensemble croissant ; l'issue (i) de I5 est donc au mieux **partielle**.
- `inf-3-Critique-1` : **réfutée** — aucune des trois métriques publiées par le runner n'est un instrument capable de départager « artefact de dénominateur » et « oubli réel ».
- `inf-5-Concepteur-1` : **vérifiée** — une rétention fixe **non bruitée** conclut (ii) par construction et ne départage rien ; seule une rétention fixe **bruitée à RNG local** peut distinguer (i) de (ii).

**Faits d'interface cités mot pour mot et non contredits :** `verifier_fait_interface('ou_sont_les_scripts')` établit que le code soumis s'exécute une seule fois depuis `experiences_labo/dev-*` et n'est **jamais ajouté à `banc/`** : il n'est pas trouvable par `decrire_experience`/`demander_experience`. Quota : 5/6 soumissions consommées, 1 restante, corrections 0/2.

**Statut du gate : LIVRABLE_OK.**

**Couverture des preuves :** aucune expérience relue n'est disponible (`expériences valides relues = []`) ; la liste des non relues est fournie (66…366) ; aucune expérience écartée avec motif.

## 2. Ce qui a été abandonné en cours de session

- **« I4(b) est insatisfiable dans le cadre / par construction impossible »** (positions Documentaliste t10 §3 et Critique t9 §2, reprise dans la formulation initiale de la mission 295). **Écartée** : le retour d'outil cité établit seulement l'absence d'un canal *via `banc/`*, **pas** l'illisibilité du dossier `dev-*` — les tours précédents y ont lu des `_candidat.py` via `lire_resultats`. La conclusion était plus forte que la preuve citée. Elle est **requalifiée en « non vérifié »** (le canal dépend de ce que le runner p002 écrit dans `metrics.json`, non lu).
- **Contrôle préalable « relisibilité du dossier d'exécution »** proposé par le Concepteur t10 §3 pour la mission 295. **Écarté** : il atteint le mauvais objet — la relisibilité des dossiers `dev-*` est déjà acquise. Le contrôle utile est en amont : *une grandeur interne de `code.py` peut-elle atteindre un artefact écrit par le runner ?* La proposition 295 est donc reformulée en conséquence (I1).
- **L'observation de 347 (rétention fixe = 1.0 partout, 12 clés / 36 motifs) comme résultat.** **Écartée comme preuve** : 347 est INVALID (`banc_appel_effectif = 0`) ; la constance de 1.0 dans un run dont la mesure n'a jamais appelé le prototype est au moins autant compatible avec un artefact d'instrument qu'avec un contenu intact. Elle est rangée **piste non probante** et ne peut étayer aucune conclusion (I6 de la mission 295 l'interdit expressément).
- **L'attribution du `vstack` à « la forme du code candidat »** (réserve maintenue par le Concepteur et le Critique). **Écartée comme sur-attribution** : seul est établi qu'une classe sans concaténation passe et qu'une classe avec concaténation échoue (enseignement 308).
- **L'idée que le non-départage du volet 2 serait un « acquis scientifique sur la rétention »** (désaccord résiduel du Critique avec le Documentaliste t10 §4). **Écartée** : le non-départage est un **défaut de mesure**, pas un résultat sur l'oubli. Le classer « verdict négatif propre » vaut pour la clôture du fil, pas comme acquis scientifique.

## 3. Ce qui reste ouvert

- **Le canal d'artefact du runner p002.** La question « le runner écrit-il dans `metrics.json` autre chose que ses cinq métriques — notamment le dict retourné par la candidate ? » n'a **pas été vérifiée**. C'est la question factuelle qui commande le volet 2 de la 294 et la faisabilité de la 295. Preuve manquante : lecture du code du runner p002, ou lecture de la liste exacte des clés d'un `metrics.json` de dossier `dev-*` existant.
- **La base des deltas de v016.** L'ampleur de la dégradation d'acquisition (−0.6000) et de généralisation (−0.8000) produite par une modification instruite comme strictement additive reste invraisemblable au regard de la doc, et la base des deltas n'est pas vérifiable par les outils agents. Réserve bornée : elle ne touche **ni le signe ni le seuil**, donc n'affecte pas le verdict pareto, mais elle n'est pas levée.
- **Le départage (i) artefact de dénominateur / (ii) oubli réel.** Non tranché. Il exige une rétention interne à dénominateur fixe, bruitée à RNG local, avec identité d'ensemble déclarée — dont la publication dépend du canal ci-dessus.
- **H488** est enregistrée comme cible ; elle n'est **pas testée**. L'appui qu'on lui prête est plus faible que ce qui a été écrit.

## 4. Limites assumées

- Le protocole **ne permet pas de conclure** sur le volet 2 de la 294 : ni « artefact », ni « oubli réel ». Le verdict est un non-départage par défaut de mesure, pas une réponse.
- Sur un 1-PPV à clés discrètes, « oubli réel » n'a pas de mécanisme distinct de la déduplication/éviction ; ce constat ferme le fil mais **ne vaut pas** résultat sur la rétention.
- La mission 295 **ne doit consommer aucune soumission** tant que I1 n'a pas établi un canal plausible ; elle ne peut pas, en l'état, fonder sa prémisse sur l'illisibilité du dossier `dev-*`, déjà contredite.
- Aucun marqueur de résultat n'est posé : `inventaire_experiences(294)` est vide, H488 n'est pas testée, le registre du prototype ne porte pas de fait marquable.
- La couverture des preuves est **nulle en relecture** (`expériences valides relues = []`) : la session s'appuie sur des expériences non relues, ce qui borne la portée de toute réconciliation au-delà des verdicts mécaniquement relevés.

## FINAL_GATE
- mission_conflict: PASS — aucune interdiction de la mission enfreinte par la question exacte
- canonical_model: PASS — modèle canonique valide (source : degrade) — dégradé nettoyé autorisé par la config
- active_question: PASS — question active = question exacte de la mission (pas de changement d'angle)
- drift: PASS — dérive DRIFT_NONE
- duplicate_check: PASS — mode laboratoire : pas de page à publier — l'anti-doublon éditorial ne s'applique pas aux sessions scientifiques
- seo_demand: PASS — mission sans exigence SEO
- factual_validation: PASS — décision scientifique rendue pour chaque proposition (P1=REFUTEE) — le gate constate qu'une décision est rendue et justifiée, il ne juge pas son signe
- decision_scientifique: PASS — décisions rendues : P1=REFUTEE — un résultat négatif ou indéterminé est une décision recevable
- couverture_preuves: N_A — sans objet — la mission dispense explicitement de toute exigence de preuve expérimentale
- inference_validation: PASS — aucune inférence non résolue
- final_format: PASS — mission sans livrable formel (pas de marqueurs DEBUT/FIN PIECE)
- active_question_alignment: PASS — mission sans livrable formel — rien à aligner
- claims_experimentales: PASS — aucune hypothèse présentée comme confirmée/réfutée ni expérience citée comme probante sans expérience VALIDÉE correspondante dans le registre

FINAL_STATUS = **LIVRABLE_OK**

## Ressources découvertes (cette session)
### [CLAIM_SUPPORTE]
- **Lopez-Paz & Ranzato, Gradient Episodic Memory for Continual Learning (NeurIPS 2017) — matrice R_{i,j} sur l'ensemble de test de chaque tâche** — https://papers.neurips.cc/papers/7225-gradient-episodic-memory-for-continual-learning.pdf — Article fondateur de la convention d'évaluation en apprentissage continu : chaque tâche dispose d'un ensemble de test, et l'on évalue le modèle sur l'ensemble de test de la tâche j après l'apprentissage de la tâche i, noté R_{i,j}. C'est la convention de mesure (dénominateur fixe par tâche) que la mission 294 veut transposer dans memoire-test ; l'effet de ce changement d'instrument sur un prototype plafonné n'y est évidemment pas traité.
- **Gradient Episodic Memory for Continual Learning (Lopez-Paz & Ranzato, NeurIPS 2017)** — https://papers.neurips.cc/paper_files/paper/2017/file/f87522788a2be2d171666752f97ddebb-Paper.pdf — Source méthodologique de la convention de mesure de rétention par tâche : matrice R_{i,j} (précision sur le test de la tâche j après apprentissage jusqu'à la tâche i), dont dérivent ACC et BWT. Établit que la rétention à dénominateur FIXE par tâche est une convention déjà établie, indépendamment du prototype memoire-test.
- **Gradient Episodic Memory for Continual Learning (Lopez-Paz & Ranzato, NeurIPS 2017) — arXiv:1706.08840v6** — https://arxiv.org/pdf/1706.08840v6 — Source de la convention de mesure de la rétention continue : matrice R_{i,j} = précision sur le jeu de TEST de la tâche j après apprentissage de la tâche i, dénominateur fixe par tâche, plus ACC et BWT. Sert au niveau 1 (convention établie) de I1(c), et non à l'effet sur le prototype plafonné.

## Sources de réflexion intégrées (mémoire)
- **Little By Little: Continual Learning via Incremental Mixture of Rank-1 Associative Memory Experts (ICML 2026)** — https://icml.cc/virtual/2026/poster/64295 [URL_OK]
- **Online Task-free Continual Learning with Dynamic Sparse Distributed Memory (DSDM, ECCV 2022)** — https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136850721.pdf [URL_OK]
- **Sparse Distributed Memory is a Continual Learner (Bricken et al., ICLR 2023)** — https://arxiv.org/abs/2303.11934 [CLAIM_SUPPORTE]
- **Factual recall in linear associative memories: sharp asymptotics and mechanistic insights (NeurIPS 2026)** — https://arxiv.org/html/2605.10795v1 [CLAIM_SUPPORTE]
- **DRIFT: A Benchmark for Task-Free Continual Graph Learning with Continuous Distribution Shifts** — https://arxiv.org/pdf/2605.12998v1 [URL_OK]
- **Online Continual Learning With Natural Distribution Shifts: An Empirical Study With Visual Data (ICCV 2021)** — https://openaccess.thecvf.com/content/ICCV2021/papers/Cai_Online_Continual_Learning_With_Natural_Distribution_Shifts_An_Empirical_Study_ICCV_2021_paper.pdf [URL_OK]
- **Learn the Time to Learn: Replay Scheduling in Continual Learning (arXiv:2209.08660)** — https://arxiv.org/abs/2209.08660 [CLAIM_SUPPORTE]
- **WritePolicyBench: Benchmarking Memory Write Policies under Byte Budgets** — https://arxiv.org/html/2602.02574v1 [URL_OK]
- **Integrating Curricula with Replays: Its Effects on Continual Learning (Zhang, arXiv:2307.05747)** — https://arxiv.org/abs/2307.05747 [CLAIM_SUPPORTE]
- **Continual Learning Exam: Benchmarking Long-Horizon Experiential Learning in LLM Agents** — https://arxiv.org/html/2610.33956v1 [CLAIM_SUPPORTE]
- **Continual Learning Exam: Benchmarking Long-Horizon RSI and Experiential Learning in LLM Agents (arXiv:2610.33956)** — https://arxiv.org/abs/2610.33956 [CLAIM_SUPPORTE]
- **Transfer Learning with Sparse Associative Memories (arXiv:1904.02420)** — https://arxiv.org/html/1904.02420v3 [CLAIM_SUPPORTE]
- **Humans and neural networks show similar patterns of transfer and interference during continual learning (Nature Human Behaviour, 2025)** — https://www.nature.com/articles/s41562-025-02318-y [CLAIM_SUPPORTE]
- **Rethinking Transfer in Continual Learning: A Replay-Based Realisation (arXiv:2607.15587)** — https://arxiv.org/pdf/2607.15587v1 [CLAIM_SUPPORTE]
- **A Theory of Transfer Learning with Applications to Active Learning (MLJ 2012)** — https://www.cs.cmu.edu/~jgc/ATheoryofTransferLearningwithApplicationstoActiveLearningMLJ2012.pdf [URL_OK]
- **A Theory for Knowledge Transfer in Continual Learning (Prado et al., PMLR v199, 2022)** — https://proceedings.mlr.press/v199/prado22a/prado22a.pdf [URL_OK]
- **Accuracy and capacity of Modern Hopfield networks with synaptic noise (arXiv:2503.00241)** — https://arxiv.org/html/2503.00241v1 [URL_OK]
- **Gradient Episodic Memory for Continual Learning (Lopez-Paz & Ranzato, NeurIPS 2017)** — https://arxiv.org/pdf/1706.08840 [CLAIM_SUPPORTE]
- **Gradient Episodic Memory for Continual Learning (Lopez-Paz & Ranzato, NeurIPS 2017)** — https://papers.neurips.cc/paper_files/paper/2017/file/f87522788a2be2d171666752f97ddebb-Paper.pdf [CLAIM_SUPPORTE]
- **Gradient Episodic Memory for Continual Learning (Lopez-Paz & Ranzato, NeurIPS 2017) — arXiv:1706.08840v6** — https://arxiv.org/pdf/1706.08840v6 [CLAIM_SUPPORTE]

## Journal des invitations
Aucune invitation pendant cette session.

## Journal des vérifications de ressources
- « Lopez-Paz & Ranzato, Gradient Episodic Memory for Continual Learning (NeurIPS 2017) — matrice R_{i,j} sur l'ensemble de test de chaque tâche » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 1)
- « Gradient Episodic Memory for Continual Learning (Lopez-Paz & Ranzato, NeurIPS 2017) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 1)
- « Gradient Episodic Memory for Continual Learning (Lopez-Paz & Ranzato, NeurIPS 2017) — arXiv:1706.08840v6 » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 3)

## Agents retirés
Aucun.

## Roster final
| Agent | Modèle | Fournisseurs (ordre de bascule) | Arrivée | Invité par |
|---|---|---|---|---|
| Documentaliste | `qwen-3` | together, deepseek | initial | — |
| Concepteur | `deepseek` | deepseek, together | initial | — |
| Critique | `deepseek` | together, deepseek | initial | — |

## Incidents
- [ÉCHEC D'INFRASTRUCTURE 1/2] [DÉVELOPPEMENT SANS CODE EXÉCUTABLE] aucun fichier .py produit — [QUOTA] soumissions 2/6 consommées (agent : Critique, tour 4)

## Coûts estimés de la session
| Fournisseur | Appels | Coût estimé (USD) |
|---|---|---|
| deepseek | 138 | 1.2931 |
| **Total appels modèles** | 138 | **1.2931** |
| Recherches web (Tavily) | 4 | 0.0320 |
| **Total session** | — | **1.3251** |
| Appels en échec | 0 | — |

> Estimations basées sur les prix de `config.yaml` (modifiables) ; les fournisseurs sans clé coûtent 0 ; `None` = prix non renseigné.


## Avancement du programme
Étape 3 — progression par compétences fonctionnelles (prototypes permanents ; AMBITION.md §9 : pas d'indicateur global artificiel) — phase « étape 3 — structure neuronale fonctionnelle ; p001 CLOS comme objet de mesure, suite sous p002, régime A/B ; 278 : v007 passe le pareto (rts +0.1667), non promue » (grille tenue par le labo).
- prototype memoire-test : référence v007 — versions : v013/evaluee, v014/executee_echec, v015/executee_echec, v016/evaluee — final : acquisition=1.0, generalisation=1.0, retention=0.7916666666666666, retention_tache_suivie=0.875, cout=84.0
Axes de la grille (mémoire — l'étape 3 avance par prototype, ci-dessus) :
- clos — Question 001 — Composition rejeu contingent × importance paramétrique ancrée (SI) (3/3 sous-étapes) : Verdict ENREGISTRÉ en 198, clos en 199, CONFIRMÉ en 211 (334 VALID : effet simple SI = +0.002013, IC [−0.010226 ; 0.012429], 12/16 ⇒ NON ÉTABLI) ; fil CLOS comme NON TRANCHABLE sur P=17.
    - clos — 191/196/197 — I_s morte, primaires vivantes, point de calcul localisé : 324 VALID : I_s identique ×4 cellules (MORTE), primaires variant avec les DEUX facteurs ; 197 localise la faute.
    - clos — 198/199 — interaction estimée puis fil clos sur verdict écrit d'avance : 198 : interaction positive 16/16 en rétention, signe mixte en acquisition ; 199 : CLOS ; pseudo-IC « de main » INVALIDE_METHODOLOGIQUEMENT.
    - clos — 211-A/B — effet simple du SI et validité du témoin si_permute : 211-A : RÉFUTÉ comme établi (ess +0.002013, 12/16) ⇒ NON TRANCHABLE. 211-B : OUI pour la lettre, NON pour l'esprit (colonne constante 0.0, témoin non apparié en dose).
- ouvert — Question 002 — Composition KV × rejeu (2/3 sous-étapes) : BORNÉE : 333 (209, VALID) : I_kr = +0.0104 (sd 0.0479), 10/16, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE, borne ≲ 0.05 ; quatre artefacts sans verdict ⇒ I2 interdit un cinquième banc. En 228, le recalcul PAR GRAINE de 330 RÉFUTE « aucune interaction » (I_old +1.1596, I_new −0.1960, 16/16) sans rien certifier : 330 reste INVALIDE.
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
- clos — Question 005 — p001 comme objet de mesure : l'agrégat de rétention est-il fidèle ? (3/3 sous-étapes) : CLOSE en 252 (NÉGATIF PROPRE, défaut VÉRIFIÉ) : retention_agregee_p001 = (pos1+pos2)/2 sur 120/120 lignes ⇒ l'agrégat IGNORE pos3 ; p001 ne publie ni structure de phase, ni matrice par graine, ni profondeur de l'agrégat ⇒ rattachement clos (249/251/252) ; suite sous p002.
    - clos — 249 — le banc 348 est-il informatif ? : OUI : 348 EXPERIMENT_VALID (18 enregistrements), courbe par graine NON CONSTANTE ; mais « la mémoire érode les tâches antérieures » RÉFUTÉ et le seuil d'I6 NON atteint (pouvoir insuffisant à 3 graines).
    - clos — 251 — le contraste rec 8 vs rec 0 est-il distinguable ? : OUI au sens du test exact (signe-flip, 40 graines) sans statut de preuve qualifiée ; LIVRABLE_REJECTED (claims_experimentales) ⇒ aucun chiffre de 350 opposable ; appariement par graine de RNG non causal (ρ = 0.10270).
    - clos — 252 — l'agrégat mesure-t-il ce qu'il annonce ? : NON : défaut de mesure vérifié sur 120/120 lignes ; unité d'échangeabilité (graine vs motif) SOURCÉE (4 [CLAIM_SUPPORTE]) mais NON TRANCHÉE.
- clos — Chantier — discipline d'instrument des métriques dérivées : Verdict ENREGISTRÉ en 201 (NÉGATIF PROPRE) ; APPLIQUÉE en 201, CONFIRMÉE en 211, ÉTENDUE en 218, 221, 228, 247, 252 et 278 : un EXPERIMENT_VALID atteste contrat↔code, ni l'activation du facteur, ni la lisibilité ; une MOYENNE ne remplace pas le PAR GRAINE ; un défaut de mesure se vérifie sur TOUTES les lignes.
- clos — Chantier — désignation de la suite et novelty-check sourcé : CLOS : satisfait en 233, reconduit en 238, 240, 242, 244, 246, 252 et 278 (P1 SOUTENUE ; 278 : 11 ressources [CLAIM_SUPPORTE] + 1 [URL_OK], 12 recherches) ; 278 : P1 finale NON_CONCLUANTE (novelty-check non CITÉ en deux sources, pertinence du banc partiellement justifiée) ⇒ désignation accomplie, limite consignée.
- clos — Chantier — faisabilité instrumentale : un instrument non exposé n'est pas un objet inexistant (2/2 sous-étapes) : Verdict ENREGISTRÉ en 247 (NÉGATIF PROPRE) : la clôture se fait sur le DÉFAUT D'ATTESTATION, périmètre nommé, sans conclure à l'inaccessibilité de eval/ ni à l'inexistence des baselines ; un chemin de répertoire n'est pas un point d'entrée.
    - clos — 247-1 — nommer le périmètre de la clôture : APPLIQUÉ : « absence d'instrument exposé » ≠ « eval/ inaccessible » ≠ « baselines inexistantes ».
    - clos — 247-2 — quatre contrôles consignés pour toute collecte future : ÉNONCÉS : moment de retention ; non-mélange des mécanismes ; plausibilité d'ordre de grandeur ; cohérence de grille — NON APPLIQUÉS faute de run.

## Coûts cumulés du laboratoire
**240.3081 USD** sur 302 session(s) (journal serie/couts-cumules.json, mis à jour après chaque session ; estimations aux prix de config.yaml).
## Mémoire (état cumulé après session)
- Ressources en mémoire : 52 (21 lues/appuyées)
- Sources de réflexion : 885
- Pistes notées : 65
- Agents recrutés (cumul) : 2
- Sessions passées : 320
- Mémoire longue (memoire_longue.md) : régénérée cette session (5400 caractères)