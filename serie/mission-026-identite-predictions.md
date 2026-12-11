# Mission 026 — Identité des prédictions sous fusion (interstice de 017-SC, désormais mesurable)

## MODÈLE CANONIQUE

### Question exacte

> Sur le banc protection_kv_durci, à fusion fixée, l'identité des prédictions par exemple (quel pattern est prédit, avec quelle sortie) dépend-elle du contenu de la table mémoire (vraie vs permutee) ?

### Invariants

I1. Tout chiffre et toute identité de prédiction proviennent d'une relecture de CETTE session — métriques par `lire_resultats` (par_graine) et séries par `lire_resultats` avec l'option `series` — jamais d'un souvenir.

I2. Les comparaisons sont appariées par graine (graines fixées en interne par le banc) ; les exemples se comparent un à un (même graine, même pattern, même témoin).

I3. Les séries archivées (_labo_series.jsonl) sont la SEULE source de l'identité des prédictions : une MSE agrégée ne suffit jamais — c'est exactement pourquoi la session 017-SC avait laissé ce point INDÉTERMINÉ (aucun vecteur archivé dans 66-69). Les vecteurs existent désormais ; les utiliser, pas les contourner.

I4. Comparer par exemple : pour chaque graine et chaque pattern, la sortie prédite sous témoin vraie vs permutee vs sans_memoire — identifier les exemples dont l'identité CHANGE (classe prédite qui bascule, ou sortie qui change au-delà du bruit), et ceux qui restent identiques.

I5. Exécutions SANS contrat (EXECUTED_UNVALIDATED assumé) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

### Hors périmètre

Nouvelles expériences de développement, revendications biologiques, réécriture du registre, dépenses externes.

## Contexte factuel (établi, à citer sans le re-vérifier)

017-SC (rapport archivé) : verdict REFUTÉE sur l'effet MSE (Δnew_mse positif partout) et INDÉTERMINÉE sur l'identité des prédictions, faute de vecteurs archivés. Depuis, le banc protection_kv_durci archive les prédictions par exemple (_labo.serie) — ce qui manquait existe.

## Ce que vous avez à faire

1. **Décrire le banc** (`decrire_experience` sur protection_kv_durci.py).
2. **Exécuter les témoins** vraie, permutee et sans_memoire — une exécution par témoin — via `demander_experience`.
3. **Relire** : métriques par graine (par_graine) ET séries (`series=predictions`) pour chaque témoin.
4. **Comparer l'identité par exemple (I4)** : combien d'exemples changent d'identité entre vraie et permutee ? entre vraie et sans_memoire ? Lesquels (graine, pattern) ? Citer les valeurs relues.
5. **Rendre la décision** au format exact :

`DECISION P1 : <VERDICT> — <justification citant les exemples relus>`

- `SOUTENUE` : des exemples changent d'identité avec le contenu de la table (vraie vs permutee), de façon établie ;
- `REFUTEE` : l'identité des prédictions est invariante au contenu (seule l'amplitude change) ;
- `NON_CONCLUANTE` : séries absentes, dispersion qui ne tranche pas, ou mesure manquante.

6. **Livrable de banalisation OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` / `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). Aucune survendue.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les lignes relues (métriques ET séries) et contient le livrable complet.
