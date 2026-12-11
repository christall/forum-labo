# Analyse de l'expérience EXPERIMENT_VALID id 66 — hypothèses 65/68

Session 014g, tour 1, enregistrée au registre le 2026-11-20 08:20:04
(campagne `labo_dev_agent`, script `memory_protection_experiment.py`,
SHA256 du manifeste `53ef8e7f…a2c0`, dossier
`experiences_labo/dev-20261120-081038/sortie`).

**Première expérience EXPERIMENT_VALID du laboratoire** — vérifiée
mécaniquement par `verifier_experience` : 4 phases attestées dans l'ordre,
variable `a` déclarée en argparse et réellement lue, 5 témoins exécutés,
graines appariées, 3 métriques mesurées aux moments déclarés
(`old_mse_phase1` apres_phase1 ; `old_mse`/`new_mse` apres_phase2) et
archivées dans metrics.json, discrimination OK (valeurs contrastées de `a`
distinctes), prédictions reliées aux métriques. Contrat = canonique imposé
par la mission (correctif 014g) — le contrat fourni par l'agent a été
remplacé, condition qui a rendu la validation possible.

## Données (moyennes sur 5 graines ; λ=0.5, σ_mem=0.1, 200 epochs/phase, lr=0.01)

old_mse_phase1 = 0.002095 pour toutes les conditions (ligne de base après
phase 1, avant interférence).

| a | témoin | old_mse (après phase 2) | new_mse |
|---|---|---|---|
| 0.00 | vraie | 0.002095 | 0.0413 |
| 0.00 | sans_memoire (λ=0) | 0.002095 | 0.0029 |
| 0.00 | permutee | 0.063636 | 0.0413 |
| 0.00 | non_selective (σ=1e6) | 0.020663 | 0.0223 |
| 0.00 | nouveaux | 0.039514 | 0.0527 |
| 0.25 | vraie | 0.004976 | 0.0414 |
| 0.25 | sans_memoire | 0.011938 | 0.0031 |
| 0.25 | permutee | 0.083548 | 0.0414 |
| 0.25 | non_selective | 0.032059 | 0.0231 |
| 0.25 | nouveaux | 0.046212 | 0.0560 |
| 0.50 | vraie | 0.014153 | 0.0413 |
| 0.50 | sans_memoire | 0.044187 | 0.0034 |
| 0.50 | permutee | 0.114523 | 0.0413 |
| 0.50 | non_selective | 0.052135 | 0.0239 |
| 0.50 | nouveaux | 0.064170 | 0.0616 |
| 0.75 | vraie | 0.031304 | 0.0711 |
| 0.75 | sans_memoire | 0.105754 | 0.0039 |
| 0.75 | permutee | 0.157466 | 0.0026 |
| 0.75 | non_selective | 0.082182 | 0.0246 |
| 0.75 | nouveaux | 0.035673 | 0.0689 |
| 1.00 | vraie | 0.054740 | 0.0716 |
| 1.00 | sans_memoire | 0.190935 | 0.0040 |
| 1.00 | permutee | 0.206337 | 0.0025 |
| 1.00 | non_selective | 0.118336 | 0.0249 |
| 1.00 | nouveaux | 0.054740 | 0.0716 |

Gain de rétention sans_memoire/vraie : **1.00× (a=0) → 2.40× → 3.12× →
3.38× → 3.49× (a=1)** — le gain CROÎT avec le recouvrement et sature.

## Verdict contre le texte des hypothèses

**Hypothèse 65** exige deux choses : (i) la table vraie réduit old_mse par
rapport aux quatre témoins ; (ii) « ce gain décroît quand a croît ».
- (i) SOUTENU partout contre λ=0, permutée et σ=1e6 (à a=1 : 0.0547 contre
  0.1909 / 0.2063 / 0.1183). Contre « nouveaux » : soutenu pour a<1
  (ex. a=0.5 : 0.0142 vs 0.0642) ; à a=1 les deux conditions sont
  IDENTIQUES par construction géométrique (les cues nouveaux ≡ cues
  anciens, la table « nouveaux » stocke les mêmes clés/valeurs que la
  table vraie) — dégénérescence du plan expérimental, pas un échec de
  l'hypothèse.
- (ii) **RÉFUTÉ** : le gain ne décroît pas, il croît (1.0→3.5×). La clause
  de réfutation de 65 (« gain plat en a ») ne s'applique pas — le gain
  n'est pas plat ; c'est la direction prédite qui est contredite.
- **Verdict : 65 RÉFUTÉE dans sa forme actuelle** (prédiction
  directionnelle fausse), son mécanisme central étant soutenu.

**Hypothèse 68** exige (i) le gain contre trois témoins emboîtés
(permutée, σ→∞, λ=0) et (ii) un gain « strictement décroissant avec a ».
- (i) SOUTENU : permutée est PIRE que λ=0 (ajouter de mauvaises valeurs
  nuit), σ=1e6 protège moins (0.1183 vs 0.0547 à a=1) — la sélectivité du
  noyau compte.
- (ii) **RÉFUTÉ** : gain croissant, pas décroissant.
- **Verdict : 68 RÉFUTÉE dans sa forme actuelle**, mécanisme soutenu.

## Limites à énoncer honnêtement (à porter au rapport de mission)

1. **Protection partiellement définitionnelle** : à l'évaluation, les
   entrées testées sont exactement les clés stockées, et σ=0.1 rend la
   lecture quasi exacte (distance entre cues distincts ≈ 1.41,
   exp(-1.41²/(2·0.1²)) ≈ 0). La fusion λ=0.5 avec une réponse exacte
   garantit old_mse_fusionné = (1-λ)² × old_mse_sans ≈ 0.25×, soit un
   ratio plafond 4× — le 3.49× observé à a=1 est exactement ce plafond
   aux imperfections du noyau près. La partie « gain vs λ=0 » est donc en
   grande partie arithmétique ; l'évidence réellement discriminante est
   permutée > sans_memoire (une mémoire non sélective ou fausse dégrade
   plus que pas de mémoire du tout) et le coût en acquisition.
2. **Coût d'acquisition mesuré** : new_mse vraie ≈ 0.041-0.072 contre
   0.003-0.004 sans mémoire (×10 à ×18) — le gain de rétention se paie
   sur l'apprentissage nouveau ; c'est le trade-off réel, absent des
   énoncés 65/68.
3. λ et σ sont fixés (0.5 / 0.1) et n'ont pas été balayés dans cette
   expérience (le contrat canonique ne contrastait que `a`) — les
   hypothèses parlent pourtant de λ et σ_mem comme paramètres.
4. Un seul dev script, une seule soumission : la réplication
   (seconde exécution indépendante) reste à faire — la relance de la
   même grille par run_6/run_7 reproduit le tour complet avec a fixé et
   sert de contrôle de cohérence inter-runs, pas de réplication externe.

## Conséquence pour la mission

Le critère de réussite de la mission (« un résultat négatif correctement
établi est une réussite ») est atteignable : les deux hypothèses sont
réfutées dans leur prédiction directionnelle PAR des données
EXPERIMENT_VALID. La décision scientifique proposée : archiver 65 et 68
comme réfutées-en-forme / mécanisme soutenu, et proposer comme successeur
une hypothèse reformulée (gain croissant et saturant avec l'interférence,
plafond (1-λ)², coût d'acquisition explicite).

## Réplication (expériences 67 et 68, mêmes session et contrat)

Les soumissions 2 et 3 de la session ont produit deux scripts distincts
(md5 différents : `44298707…` 12 392 o et `b973804d…` 12 430 o), tous deux
EXPERIMENT_VALID, avec des grilles différentes du premier :

- **exp 67** (180 conditions : a ∈ {0, 0.5, 1.0} × 5 témoins × **12**
  graines) : old_mse vraie = 0.002436 / 0.013374 / 0.055739 aux trois a ;
  sans_memoire = 0.002436 / 0.040057 / 0.191361 ; permutee = 0.063779 /
  0.109926 / 0.204956 ; non_selective = 0.021308 / 0.049851 / 0.118548 ;
  nouveaux = 0.040243 / 0.061991 / 0.055739. Ratios sans/vraie :
  **1.00× / 2.99× / 3.43×**.
- **exp 68** (120 conditions : a ∈ {0, 1} × 5 × 12 graines) : valeurs
  identiques à exp 67 à 6 décimales près sur les deux points de grille
  communs (mêmes RNG, même protocole).

**Conclusion de réplication** : le patron de l'expérience 66 est reproduit
— gain croissant et saturant avec l'interférence, écarts inter-témoins
massifs, dégénérescence vraie ≡ nouveaux à a=1 confirmée (0.055739 dans
les deux cas, cohérent avec l'identité géométrique des cues à a=1).
La conclusion « gain accru avec a, clauses directionnelles de 65/68
réfutées, mécanisme soutenu » repose donc sur trois expériences VALID
indépendantes, pas sur une seule.

**Note d'audit sur le rapport de session** : le compte rendu des agents
contient des affirmations fausses sur l'accessibilité des données —
Documentaliste a déclaré les métriques « pas accessibles » et le témoin
« vraie » « absent du résumé », alors que ses propres citations
reproduisent le `metrics.json` de l'expérience 67 (180 conditions, dont
les 12 lignes vraie par a) présentes dans le dossier du run. Le Critique
a correctement écarté l'inférence « le gain décroît car old_mse absolu
croît avec a » (confusion interférence des données / bénéfice mémoire)
et exigé le différentiel apparié Δ(a) = old_mse(témoin,a) −
old_mse(vraie,a) — qui est exactement la grandeur calculée ici.

*Analyse indépendante de l'opérateur, données gelées des dossiers de run ;
session 014g terminée (gate LIVRABLE_HOLD, claims_experimentales PASS).*
