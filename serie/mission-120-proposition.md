# Mission 120 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (120)
## MODÈLE CANONIQUE DE LA MISSION
**Question exacte** : Sur un MLP 6→2 tanh, après une dose sur W1 validée à l'étape 0 comme dégradant `logloss_sonde` au-dessus du bruit par graine, cette chute est-elle récupérable par recalibration de la sonde seule (information intacte) ou irréversible (information détruite) ?
**Invariants** :
**I1 — ÉTAT = SOURCES VIVANTES.** `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, `inventaire_experiences` ; ne pas ré-établir l'état depuis zéro.
**I2 — ÉTAPE 0 DE VIABILITÉ.** Produire d'abord une dose W1 dont la dégradation de `logloss_sonde` dépasse le bruit par graine, marge calculée sur les lignes observées de 272 (dossier `experiences_labo/dev-20261203-010850-845103`, style R122 — pas de marge fixe arbitraire). Échec ⇒ clause d'arrêt R116 : mission close NON_CONCLUANTE, pas d'affinage.
**I3 — TROIS BRAS.** (a) recalibration de sonde sur représentations dosées ; (b) sonde gelée ; (c) recalibration sur représentations NON dosées (témoin de procédure : prouver que la procédure atteint le niveau pré-dose — sans lui « irréversible » confond information détruite et recalibration faible).
**I4 — ANTI-ARTEFACT 269.** Preuve mécanique dans le code exécuté que `w_probe` est réellement réécrit dans le bras (a) et (c) ; sinon verdict INVALIDE_METHODOLOGIQUEMENT.
**I5 — AXE INTERDIT.** Ne jamais utiliser `abscisse`/fraction comme axe (R120, colonne triviale par construction) ; les métriques doivent varier avec la dose manipulée pour être testantes.
**I6 — MÉTRIQUES DATÉES.** `logloss_sonde` mesurée (1) pré-dose, (2) post-dose sonde gelée, (3) post-recalibration ; chaque métrique doit être calculée APRÈS l'étape qu'elle prétend mesurer.
**Hors périmètre** : nouveaux fils, exécution hors banc 6→2, dépenses externes.
**Ce que vous avez à faire** : (1) lire les synthèses et l'inventaire ; (2) exécuter l'étape 0 de viabilité (I2) ; si échec, clore NON_CONCLUANTE ; (3) sinon exécuter les trois bras (I3) sur ≥5 graines ; (4) vérifier I4/I6 dans le code exécuté ; (5) relire par graine via `lire_resultats` ; (6) rendre un verdict : récupérable / irréversible / NON_CONCLUANTE, avec la clause d'arrêt.
**Contraintes** : quota de développement 3 soumissions max cette session ; aucune nouvelle hypothèse hors du cadre ; le rapport final contient le livrable fermé ET la décision P1.
