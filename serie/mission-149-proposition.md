# Mission 149 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur un banc étendu à 14 paramètres, un bras d'importance paramétrique (type SI) protège-t-il la tâche 1 autant qu'un rejeu contingent dont le budget d'état est compté en scalaires d'état et apparié, l'importance permutée servant de contrôle de mécanisme ?

### Invariants
I1. État = sources vivantes : `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md), `inventaire_experiences`, `decrire_experience` du banc **avant** tout seuil et toute déclaration de clé (R173).
I2. **AMENDEMENT J/K (prime)** : le banc du jour (`banc_quatre_bras.py`) ne porte ni bras d'importance ni clé `n_scalaires_etat__*` ; `--a` non lu ; `non_contingent` = cibles niées (non neutre). L'option « recadrer sur contingent vs non_contingent » est **exclue** (re-mesure un effet établi par 228 → viole I2 ; signe confondu avec contenu). **Étendre le banc est obligatoire** avant toute soumission : bras `importance` (type SI), `importance_permutee` (contrôle), comptage de scalaires d'état des deux côtés. Ne déclarer au contrat que des bras et métriques existants dans le banc étendu (R167/R169).
I3. L'appariement est compté en scalaires d'état (nombre d'éléments d'état effectivement stockés/relus), pas en norme ni en β : `beta_effectif` et `norme_appariee_effective` restent des contrôles, pas la mesure d'appariement.
I4. Métriques existantes exactes : `old_mse_brut`, `new_mse_brut`, `conv_phase1` ; moment de mesure déclaré au contrat. Aucune métrique inventée.
I5. Réfutation distincte de la non-dégénérescence : réfutation = le bras d'importance apprend la phase 2 (`new_mse_brut` ≤ `gele`) **et** `old_mse_brut` ≥ `no_replay`, avec réserve que la sévérité de `gele` dépend d'un recouvrement inter-tâches non établi.
I6. Borne d'équivalence fixée avant exécution, convention ±10 % déclarée comme convention du labo (k=5) ; NON_CONCLUANTE anticipée (puissance faible).
I7. Anti-entonnoir : si la 149 rend NON_CONCLUANTE ou INVALIDE, le fil ch. 10 se déclare clos et la 150 ouvre un front neuf.

### Hors périmètre
Nouvelles hypothèses hors du fil ; instrumentation du labo pour elle-même ; dépenses externes.

### Ce que vous avez à faire
1. Résoudre J/K : étendre le banc, puis `decrire_experience` du banc étendu avant tout seuil.
2. Rédiger le contrat en 10 points (variables manipulées/contrôlées, phases, témoins, métriques avec moment, prédictions, critères validité/soutien/réfutation/ouverture).
3. Soumettre le développement avec contrat ; analyser après exécution ; tirer conclusion seulement sur EXPERIMENT_VALID.

### Contraintes
Quota de développement : 3 soumissions maximum par session, comptées par le système (vérifier via `verifier_fait_interface(quota_soumissions)`). Aucune conclusion sans EXPERIMENT_VALID.
