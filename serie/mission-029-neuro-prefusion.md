# Mission 029 — Reprise neuro sur métrique non confondue : l'assemblage dépasse-t-il ses composants ?

## MODÈLE CANONIQUE

### Question exacte

> Sur le banc neuro_assemblee, avec la métrique PRÉ-fusion old_mse_brut (rétention réelle, non confondue), l'assemblage éligibilité + modulation + mémoire externe dépasse-t-il ses composants séparés ?

### Invariants

I1. Tout chiffre provient d'une ligne relue pendant CETTE session (lire_resultats, par_graine) — jamais d'un souvenir.

I2. Les comparaisons sont appariées par graine (graines fixées en interne : 1000+g) ; les contrastes se calculent sur les MÊMES graines.

I3. La métrique décisive est old_mse_brut (PRÉ-fusion — ajoutée le 23/11 après que 024bis a établi que old_mse post-fusion est confondu par construction). new_mse_brut mesure l'acquisition. old_mse/new_mse n'en sont que des alias — ne PAS conclure sur eux seuls.

I4. Les contrastes minimaux : (a) memoire_externe vs sans_memoire sur old_mse_brut (la rétention réelle : la mémoire externe protège-t-elle la tâche A dans les poids ?) ; (b) modulation_apprise vs modulation_fixe ; (c) sans_eligibilite vs modulation_fixe. L'assemblage ne « dépasse ses composants » que si aucun composant seul ne l'atteint sur une métrique non confondue.

I5. Exécutions SANS contrat (EXECUTED_UNVALIDATED assumé) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

### Hors périmètre

Nouvelles expériences de développement, revendications biologiques, réécriture du registre, dépenses externes.

## Contexte factuel (établi, à citer sans le re-vérifier)

024bis (rapport archivé) : NON CONCLUANT parce que la seule métrique disponible (old_mse post-fusion) ne séparait pas « retenir » de « relire une table ». La métrique pré-fusion old_mse_brut a été ajoutée au banc depuis : c'est elle qui peut trancher la question restée ouverte.

## Ce que vous avez à faire

1. **Décrire le banc** (`decrire_experience` sur neuro_assemblee.py) : confirmer old_mse_brut et sa définition pré-fusion.
2. **Exécuter** les 5 témoins — une exécution par témoin — via `demander_experience`.
3. **Relire** par graine : old_mse_brut, new_mse_brut, old_mse_phase1.
4. **Calculer les contrastes appariés (I4)**, chacun sur old_mse_brut ET new_mse_brut, par graine, avec le sens.
5. **Rendre la décision** au format exact :

`DECISION P1 : <VERDICT> — <justification par contraste, chiffres cités>`

- `SOUTENUE` : l'assemblage bat chacun de ses composants sur une métrique non confondue, de façon reproductible ;
- `REFUTEE` : un composant seul atteint ou dépasse l'assemblage sur la métrique non confondue ;
- `NON_CONCLUANTE` : contrastes instables ou mesure manquante.

6. **Livrable de banalisation OBLIGATOIRE** — marqueurs exacts, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). Aucune survendue, aucune prétention biologique.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les lignes relues, rend les trois contrastes et contient le livrable complet.
