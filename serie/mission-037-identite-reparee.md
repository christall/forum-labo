# Mission 037 — Identité des prédictions sur la mesure réparée (repli opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Sur protection_kv_durci, avec les métriques pré-fusion réparées, quels exemples changent d'identité de prédiction entre vraie, table_zeros et permutee — et l'identité pré-fusion diffère-t-elle de l'identité post-fusion ?

### Invariants

I1. Toute identité de prédiction provient des SÉRIES relues cette session (lire_resultats, series=predictions) — jamais d'un souvenir, jamais d'une MSE agrégée.

I2. Les comparaisons sont appariées par graine et par exemple ; l'identité se juge exemple par exemple (classe qui bascule ou sortie qui change au-delà du bruit).

I3. Distinguer l'identité PRÉ-fusion (réseau seul, la métrique réparée de 035 P2) de l'identité POST-fusion (sortie lue) : la fusion change-t-elle l'identité, ou seulement l'amplitude ?

I4. Exécutions SANS contrat (EXECUTED_UNVALIDATED assumé) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

I5. Le livrable est DOUBLE : (1) le verdict banalisé ; (2) la PROPOSITION DE MISSION SUIVANTE (038) commençant par le bloc exact « ## MODÈLE CANONIQUE DE LA MISSION ».

### Hors périmètre

Nouvelles expériences de développement, nouvelles hypothèses, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. **Exécuter** les témoins vraie, table_zeros et permutee — une exécution par témoin.
2. **Relire** les métriques par graine (old_mse_brut, old_mse) ET les séries (`series=predictions`).
3. **Comparer par exemple** : combien d'exemples changent d'identité entre témoins ? entre pré et post fusion ? Citer les exemples relus.
4. **Rendre la décision** au format exact :

`DECISION P1 : <VERDICT> — <justification citant les exemples>`

- `SOUTENUE` : l'identité change avec le contenu (vraie vs table_zeros), de façon établie ;
- `REFUTEE` : l'identité est invariante (seule l'amplitude change) ;
- `NON_CONCLUANTE` : séries absentes ou mesures insuffisantes.

5. **Livrable OBLIGATOIRE** — marqueurs exacts, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS la section « ## Proposition de mission suivante (038) » **commençant par « ## MODÈLE CANONIQUE DE LA MISSION »**.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures (séries ET métriques), rend P1 et contient le livrable complet ET fermé.
