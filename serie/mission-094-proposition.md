# Mission 094 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (094)

### MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Le profil d'érosion fonctionnelle par bloc (W1, b1, W2, b2) du réseau tanh 6→2, à dose appariée et ordre A→B fixé, est-il non uniforme, stable entre graines, et distinct du profil de plasticité brute — la rétention étant mesurée APRÈS la phase 2 sur les cibles de la tâche A ?

**Invariants** :
- **I1.** ÉTAT = sources vivantes. Lire SYNTHESE-TECHNIQUE.md et SYNTHESE-BANALISEE.md, `inventaire_experiences`, `lire_resultats(247)`. Ne pas ré-établir l'état de zéro.
- **I2.** La métrique de rétention (`old_mse_apres_phase2`) est évaluée **après** la phase 2, sur les couples (X_old, Y_old) de la tâche A. Une mesure prise avant la phase 2 ne mesure pas l'érosion : c'est le défaut de 244 et 247 (vérifié : `old_mse`=0.020788 identique sur 8 conditions).
- **I3.** Les deltas sont ancrés sur `snap_fin_phase1` (copie à la fin de la phase 1), pas sur `init`. Le code atteste la phase (`_labo.phase('phase1')`, `_labo.phase('phase2')`) et le moment de chaque métrique.
- **I4.** Le classement inter-blocs est rendu **brut ET normalisé** (par nombre d'éléments : W1 h×6, W2 2×h, b1 h, b2 2). Sans les deux, « W2 bouge plus que b1 » ne teste rien (R90/090, ratio ≈2.15 vs √3).
- **I5.** Une borne d'équivalence inter-graines est calculée sur les graines HORS du bras testé, **confrontée** dans le code, et son verdict (`borne_violee`) écrit dans `rows` — R96 : recalculée + confrontée + falsifiable + lisible. Une borne non confrontée est un défaut bloquant.
- **I6.** Chaque variable manipulée et chaque témoin est un argument argparse dont la valeur est réellement lue par le code ; le contraste est prouvé par run.

**Hors périmètre** : géométrie/architecture nouvelle, mémoire KV (fil clos chapitre 1), coût (aucune métrique honnête n'existe), littérature déjà tranchée (SENS de l'oubli, non-uniformité inter-couches).

**Ce que vous avez à faire** :
1. Bilan I1 (synthèses + `lire_resultats(247)`).
2. Écrire un banc **extension de 247** : quatre blocs instrumentés, une tâche A puis une tâche B, deltas ancrés fin de phase 1, `old_mse_apres_phase2` par bloc et par graine.
3. Contrat 10 points AVANT `soumettre_developpement`, avec phases dans l'ordre réel, témoins `gele` (dose 0 sur les 4 blocs) et `sans_phase2` (deltas nuls), borne d'équivalence écrite dans `rows`.
4. Relire par graine (`lire_resultats(..., par_graine=true)`), pas seulement les moyennes.
5. Verdicts : EXPERIMENT_VALID obligatoire avant toute conclusion.

**Contraintes** : quota de développement **3 soumissions** maximum (le nombre réel est affiché par le système et consultable via `verifier_fait_interface(quota_soumissions)`). Plafond d'exécutions 10 par contrat (somme sur valeurs distinctes, doublons retirés). Aucune hypothèse nouvelle sans novelty-check. Les marqueurs de découpe de la pièce finale ne se doublent jamais (R92).
