# Prototype « mémoire associative de séquences » — prototype de DÉMONSTRATION du mécanisme

**Statut : prototype de qualification du mécanisme A/B (09/12/2026).** Il
sert à tester le cycle de vie des versions AVANT que la mission de stratégie
de l'étape 3 ne choisisse le premier vrai prototype. La fonction, les
données et les baselines ici présentes sont minimales et remplaçables.

## Fonction visée

Mémoire associative sur motifs binaires : mémoriser des motifs au fil de
tâches successives, les retrouver à partir d'une version BRUITÉE (information
partielle), conserver les motifs antérieurs, distinguer des motifs
similaires — à budget d'exemples et de mémoire maîtrisé.

## Interface canonique (contrat entre code.py et eval/runner.py)

- `creer(dim_entree, dim_sortie) -> proto` : état initial.
- `apprendre(proto, exemples, rng)` : une passe d'apprentissage (exemples =
  liste de tableaux (entree, cible)).
- `repondre(proto, entree) -> sortie` : réponse du prototype.
- `etat_vers(proto) -> dict {str: ndarray}` : état appris sérialisable.
- `etat_depuis(etat) -> proto` : reconstruction (reprise d'un état appris).

Le runner est la SEULE source de vérité de l'évaluation (protocole versionné).
Les agents ne modifient que code.py via `soumettre_candidature`.

## Cycle de vie des versions

candidate → executee / executee_echec (conservé avec motif) → evaluee
(comparaison mécanique vs référence) → qualifiee → reference (promotion par
règle pareto du protocole ou décision d'opérateur). `versions.json` est
append-only ; chaque version est conservée dans `historique/<v>/` avec son
code et ses résultats ; les états appris sont dans `etat/<v>/`.

## Baselines de référence

- `eval/baselines/mlp/` : perceptron 2 couches SGD sans protection (oubli
  catastrophique attendu).
- `eval/baselines/rejeu/` : table de paires + rejeu des tâches antérieures.
- `eval/baselines/kv_table/` : table de paires seule (≈ la référence v0).

## Limites connues (honnêteté du bootstrap)

- Données synthétiques minuscules (16 bits, 3 tâches) : aucune prétention
  d'échelle ; le protocole d'évaluation lui-même est l'objet qualifié ici.
- La précision par plus proche voisin est triviale sur des motifs bien
  séparés : les versions candidates devront rendre les tâches plus dures ou
  montrer une compétence que les baselines n'ont pas.


## v003 — cascade de persistance simplifiée (opérateur, 10/12/2026)

Version candidate écrite par l'opérateur (intervention directe après la revue
externe) : éviction par FRÉQUENCE DE RÉ-ÉCRITURE au lieu de récence (cf. Fusi,
Drew & Abbott 2005 ; Benna & Fusi 2016). Protocole p002 (versionné) : capacité
12, 5 tâches, rejeu planifié de la tâche 1 aux étapes 2-3 — mesure la
compétence « conserver ce qui se répète ».

Mesures bwrap réelles : v002 (LRU) retention_tache_suivie 0.75, acquisition
1.0 ; v003 retention_tache_suivie **1.0**, acquisition 0.6. Compromis
stabilité/plasticité CARACTÉRISÉ : v003 conserve la tâche répétée mais
sacrifie l'acquisition courante — la règle pareto ne passe pas (correct).
Question ouverte pour les missions : améliorer ce compromis (éviction hybride
fréquence+récence, compteurs à décroissance, capacité par tâche).
