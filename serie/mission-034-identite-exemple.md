# Mission 034 — Identité des prédictions par exemple (repli opérateur — remplacée par la proposition du labo si elle est validée)

## MODÈLE CANONIQUE

### Question exacte

> Sur protection_kv_durci, à fusion fixée, quels exemples changent d'identité de prédiction entre les témoins vraie, permutee et table_zeros — et que cela dit-il de l'attribution ?

### Invariants

I1. Toute identité de prédiction provient des SÉRIES relues cette session (lire_resultats, series=predictions) — jamais d'un souvenir, jamais d'une MSE agrégée.

I2. Les comparaisons sont appariées par graine et par exemple (même graine, même pattern, témoins différents).

I3. L'identité se juge exemple par exemple : classe prédite qui bascule, ou sortie qui change au-delà du bruit — compter les exemples qui changent entre vraie vs table_zeros (effet du contenu, présence égale) et vraie vs permutee (effet du bon contenu).

I4. Exécutions SANS contrat (EXECUTED_UNVALIDATED assumé) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

### Hors périmètre

Nouvelles expériences de développement, revendications biologiques, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. **Exécuter** les témoins vraie, table_zeros et permutee — une exécution par témoin.
2. **Relire les séries** (`series=predictions`) pour chaque témoin, par graine.
3. **Comparer par exemple (I3)** et rendre la décision au format exact :

`DECISION P1 : <VERDICT> — <justification citant les exemples relus>`

- `SOUTENUE` : des exemples changent d'identité avec le contenu (vraie vs table_zeros), de façon établie ;
- `REFUTEE` : l'identité est invariante (seule l'amplitude change) ;
- `NON_CONCLUANTE` : séries absentes ou mesures insuffisantes.

4. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). Aucune survendue.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures (séries ET métriques), rend P1 et contient le livrable complet ET fermé.
