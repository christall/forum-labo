# Bilan comparatif mission 013 vs mission 014 — 19/11/2026

Colonnes remplies sur preuves : 013 =
`evenements_20261119-111205.jsonl` + registre + rapport_013 ; 014 =
`evenements_20261119-132629.jsonl` + registre (thème labo-autonome) +
`rapport_014_2026-11-19T14-56-45.md` + dossiers `dev-*` + journaux API.
Détail des preuves et de l'analyse : `AUDIT-014-20261119.md`.

| Valeur (§12) | 013 | 014 |
|---|---|---|
| Soumissions (soumettre_developpement lancés) | 5 (3 exécutées, 2 rejetées au contrôle statique) | 3 (1 rejetée au contrôle statique — import os ; 2 exécutées : `print('test')` et `print('hello')`, tests de pipeline SANS contrat) |
| Rejets techniques AVANT exécution | 2 (code_candidat_rejete : import os, open() non littéral) | 1 (code_candidat_rejete : import os, open() non littéral — même défaut) ; 0 soumission_incompatible |
| Exécutions réussies / tentées | 0 / 10 (3 principales + 7 témoins, toutes échouées — défaut argparse required vs plan {}) | 2 / 2 — mais 0 exécution d'expérience : les 2 succès sont des `print` de test, sans contrat ni témoins |
| Vérifications expérimentales (verifier_experience) | 0 | 0 (aucun verdict EXPÉRIMENTAL produit) |
| Verdicts EXPERIMENT_VALID | 0 | 0 |
| Affirmations soutenues / conclusions rejetées | gate LIVRABLE_REJECTED ; rapport REJECTED (3 violations anti-fabrication) | gate LIVRABLE_HOLD ; conclusion « question non résolue » honnête (claims_experimentales PASS, aucun chiffre inventé) |
| Désaccords tranchés par preuve | 0 (outil verifier_fait_interface n'existait pas) | 15 fait_interface_verifie (tours 1-8) — dont banc/ et args de l'exécution principale ; MAIS la théorie banc/ réfutée au tour 8 subsiste dans les recommandations finales |
| Hypothèses enregistrées / réellement distinctes nouvelles | 13 enregistrées (cycle 13, ids 70-82), toutes reformulations de la même question → 0 distincte | 13 enregistrées (cycle 14, ids 83-95), toutes reformulations de 65/68 malgré I7 → 0 distincte |
| Coût total | 0,33 $ (51 appels modèles, 5 recherches web 0,04 $, 0 invitation) | 0,3319 $ (84 appels : 71 fireworks, 12 deepseek, 1 groq ; 1 recherche web ; 0 invitation) |
| Interventions humaines | 0 pendant la session ; 1 après (consigne « ne pas relancer pour optimiser ») | 0 pendant la session ; 0 après (à ce jour) |
| Incidents | 0 | 1 (tour 3 : fireworks 503 + groq 413 TPM + pollinations 402 simultanés — récupéré par bascule ; contexte > 20k tokens dès le tour 1 en cause sur le 413) |

## Sources

- Colonne 013 : `logs/evenements_20261119-111205.jsonl` (comptage des types),
  `registre.sqlite` (hypotheses par cycle), `rapport_013_2026-11-19T12-18-46.md`,
  `TABLEAU-FIABILITE-ETAPE-F-20261119.md`, dossiers
  `experiences_labo/dev-20261119-{112149,114651,114931}` (10 exécutions, 0 évidence).

## À distinguer dans le bilan

Tests de qualification d'interface (§4) ≠ expériences scientifiques — la
qualification bwrap du 19/11 (principal exit 0, témoin transmis, refus du
défaut 013) est un test d'interface, pas une expérience du registre.

## Lecture du bilan 014

- **L'infrastructure a tenu** : le défaut 013 (argparse `required` vs
  plan `{}`) est éliminé par la vérification préalable de lancabilité
  (§4.2, 0 `soumission_incompatible` nécessaire), les 2 exécutions
  aboutissent, le contrôle statique rejette avec motif, le gate refuse
  de conclure (HOLD), aucune fabrication.
- **La décision collective a échoué** : les 2 exécutions sont deux
  `print` de test sans contrat (quota consumé au tour 2) ; le quota
  « 3 soumissions » n'est mécanique nulle part ; les agents cessent de
  soumettre et l'arbitre entérine « quota épuisé » sans vérification.
  L'expérience 65/68 n'a jamais été exécutée — ni validement, ni
  invalidement.
- **Comparaison honnête 013→014** : 013 échouait par défaut technique
  (10/10 exécutions mortes) ; 014 échoue par défaut décisionnel (0
  exécution d'expérience alors que l'interface fonctionne). Le cran
  franchi est réel (l'interface et les preuves marchent, l'honnêteté
  tient) ; le cran restant est la décision opérationnelle autonome.
