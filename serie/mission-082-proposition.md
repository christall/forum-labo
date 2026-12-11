# Mission 082 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (82)

### MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur un micro-banc à exécution unique, la granularité des conditions de consolidation (par graine vs par cellule agrégée) modifie-t-elle la dissociation acquisition/rétention mesurée par `old_mse_brut` et `new_mse`, à coût opérationnel contrôlé ?

**Invariants** :
- I1. Lire d'abord les synthèses vivantes et l'inventaire ; ne pas ré-établir l'état depuis zéro.
- I2. Contrat expérimental en 10 points AVANT `soumettre_developpement`, passé dans l'argument `contrat`.
- I3. Témoin gelé (`gele`, lr_eff=0.0) obligatoire, plus un contrôle interne d'invariance du témoin (`gele_invariant_ok`) exigé dans le code.
- I4. Métriques d'appariement écrites en PREMIERS champs de metrics.json, dict à UN seul niveau, clés simples sans `|`, valeurs = listes indexées par graine, toutes de même longueur (assertion avant écriture).
- I5. `old_mse_brut` mesuré APRÈS la phase de rejeu (modèle du code de 237).
- I6. Garde-fou a posteriori : relire `lire_resultats` du run et vérifier que les champs attendus sont RENDUS ; une fenêtre tronquée ne prouve jamais une absence.
- I7. Ne jamais utiliser le filtre `metriques` pour atteindre un champ profond.
- I8. Aucune conclusion d'une exécution sans verdict EXPERIMENT_VALID.

**Hors périmètre** : graphes aléatoires uniformes, architectures nouvelles, dépenses externes, hypothèses sur le sens de l'effet de consolidation.

**Ce que vous avez à faire** :
0. **Calibrer** le canal AVANT d'écrire le code : `lire_resultats(237/238, voir_code=true)` pour la structure réellement écrite, et un rendu pour voir ce qui est RENDU. Cette étape calibre la forme ; elle ne vérifie pas a priori le rendu du nouveau banc.
1. Écrire le contrat 10 points (variables manipulées : granularité ∈ {par_graine, par_cellule} ; témoin `gele`).
2. Soumettre via `soumettre_developpement` (argparse, chaque `--<nom>` avec `default`, boucle interne sur la grille, import `_labo`, attestations de phases).
3. Relire le run (I6) et enregistrer le verdict.

**Contraintes** : quota de développement en toutes lettres selon l'affichage de `verifier_fait_interface(quota_soumissions)` — ne pas dépasser ; aucune hypothèse nouvelle si la mission l'interdit ; correction technique plafonnée à 2 avec cause/correction/trace.
