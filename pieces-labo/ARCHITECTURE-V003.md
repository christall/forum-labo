# Architecture de v003 — cascade de persistance simplifiée (document d'opérateur, 11/12/2026)

Réponse aux quatre objectifs de la revue externe (bilan mission 257).

## 1. Ce qu'est v003, exactement

| | v002 (référence) | v003 (candidate, opérateur) |
|---|---|---|
| Stockage | table de paires clé→cible, ordre d'insertion | idem |
| Critère d'éviction (capacité dépassée) | **récence** : la paire la moins récemment ÉCRITE (tête LRU) | **fréquence** : la paire au compteur de ré-écritures MINIMAL (tie-break : la plus anciennement insérée) |
| Ré-écriture d'une clé | la rafraîchit (recency) | incrémente son compteur |
| État sérialisé | clés, valeurs, n_evictions | clés, valeurs, **compteurs**, **insertion**, n_evictions |
| Capacité | env MEMOIRE_TEST_CAPACITE (défaut 12) | idem (même variable d'étude) |
| Source de l'idée | littérature LRU (années 1960) | cascade de persistance, Fusi/Drew/Abbott 2005 ; Benna & Fusi 2016 — « ce qui se répète se consolide » |

La différence est UNIQUEMENT le critère d'éviction : récence vs fréquence.
C'est le compromis stabilité/plasticité dans sa forme la plus simple.

## 2. La formule des deltas (réponse à la « fausse contradiction »)

Les deltas du registre sont des variations RELATIVES : (v003 − v002) / |v002|.
La revue a raison : 75 % → 100 % = **+25 points** (absolu) = **+33,33 %** (relatif).
Les deux chiffres sont corrects, la formule est celle-ci — aucune contradiction.

## 3. Courbes comparées sous p002 (mesures bwrap réelles)

![Courbes d'apprentissage comparées sous p002](schema-courbes-p002-v002-v003.svg)

Le compromis est net et symétrique :
- v002 (LRU) : acquisition parfaite partout (1.0), mais la tâche répétée
  s'effondre à l'étape 5 (**0.0** — évincée malgré ses ré-écritures) ;
- v003 (fréquence) : la tâche répétée survit **toujours** (1.0), mais les
  tâches 4-5 (jamais rejouées) sont sacrifiées (acquisition 0.0).

Aucune des deux ne domine l'autre : la règle pareto refuse la promotion de
v003 (correct). La question constructive ouverte : **un critère hybride
(fréquence + récence, ou compteurs à décroissance) peut-il garder la tâche
répétée SANS sacrifier l'acquisition courante ?** C'est l'objectif de la
prochaine version candidate (v004) — par le laboratoire.

## 4. Poursuite d'apprentissage après restauration (démonstration)

Le runner supporte `--reprise` (chargement d'un état appris puis continuation)
et `--sauver-etat`. Démonstration réalisée (cf. rapport d'opérateur) : l'état
de v003 après 5 tâches est chargé, une 6e tâche est apprise, et la compétence
sur les tâches antérieures est mesurée après reprise — la reprise conserve
l'état (clés, valeurs, compteurs) et l'apprentissage continue.
