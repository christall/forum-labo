# Mission 008 — Cycle réellement autonome (sans protocole pré-écrit)

## MODÈLE CANONIQUE

### Question exacte

> Quels mécanismes de plasticité et d’organisation améliorent la rétention et l’adaptation à des tâches inédites, à ressources comparables ?

### Invariants

I1. Déclarer l’origine des codes, cibles, frontières de tâche, signaux d’erreur, états et connaissances transmis.
I2. Mesurer ensemble rétention, acquisition et coût. Apparier les budgets ou publier leur écart.
I3. Distinguer graines indépendantes, transformations d’un même problème et témoins emboîtés. Fixer les comparaisons et les données tenues à part avant le calcul.
I4. Rendre toute revendication importante vérifiable par le code, le protocole, les données et une reproduction indépendante.
I5. Maintenir une question expérimentale active ou en préparation. Un gain dans un banc associatif ne vaut pas preuve de transfert.

### Hors périmètre

Revendications biologiques ou générales sans preuve directe, optimisation répétée sur les tâches de test, validation par consensus des agents, modification de l’architecture du forum.

## Contexte — extrait de PROGRAMME.md (pour mémoire, pas une consigne détaillée)

Horizon scientifique du laboratoire : identifier des mécanismes d'apprentissage dont on peut expliquer l'effet, mesurer le coût et vérifier le transfert.

Deux axes déjà ouverts par les cycles précédents (vous n'êtes PAS limités à eux — voir plus bas) :

- A — Crédit synaptique : l'attribution des facteurs à la contribution de chaque connexion, et si cette information reste utile hors du banc initial.
- B — Organisations neuronales et méta-apprentissage : si une organisation récurrente ou en assemblages produit un signal exploitable, et si une règle d'adaptation apprise transfère mieux qu'un apprentissage depuis zéro à budget comparable.

Autonomie progressive (PROGRAMME.md) : le laboratoire choisit l'implémentation et les contrôles numériques, écrit la spécification puis exécute un cas minimal. Il produit le code et les sorties, y compris les échecs. Avant chaque exécution d'un banc existant, il consulte sa description et sa signature réelles.

## Ce cycle est différent des cycles 006 et 007

Les cycles précédents ont chacun commencé avec un protocole déjà écrit — par l'opérateur (006) ou par un agent externe (007-A/007-B). **Ce cycle n'a aucun protocole pré-écrit.** C'est aux agents de ce forum, et à eux seuls, de :

1. **Choisir une direction.** Dans l'axe A, dans l'axe B, ou une direction nouvelle sur l'organisation neuronale, l'apprentissage, la mémoire, le raisonnement ou la coopération — tant qu'elle reste dans le périmètre de la question exacte et des invariants ci-dessus. Vous n'êtes pas limités à la protection synaptique ni aux deux axes listés : ils sont des points de départ possibles, pas une liste fermée.
2. **Formuler vous-mêmes une hypothèse testable et falsifiable**, puis l'enregistrer avec l'outil `proposer_hypothese` **avant** tout appel à `demander_experience` ou `soumettre_developpement`. Aucune hypothèse n'est pré-écrite pour vous cette fois — c'est précisément ce que ce cycle doit démontrer.
3. **Consulter `decrire_experience` avant d'utiliser un script existant de `banc/`** (paramètres réels, métriques réelles — jamais une supposition). Si aucun script existant ne convient, utiliser `soumettre_developpement` pour faire écrire un protocole minimal et vérifiable.
4. **Exécuter, rapporter les métriques réellement définies par le script, et conclure honnêtement** — un contraste nul, une hypothèse réfutée ou un échec d'interface sont des résultats valides, pas des échecs de mission.

Ce cycle teste la capacité du laboratoire à choisir une direction scientifique, pas seulement à l'exécuter. Le gate final (model_canonique) et toutes les protections existantes continuent de s'appliquer normalement — rien n'est assoupli pour ce cycle.
