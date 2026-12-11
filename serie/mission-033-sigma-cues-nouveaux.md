# Mission 033 — Effet de σ sur les cues nouveaux (repli opérateur — remplacée par la proposition du labo si elle est validée)

## MODÈLE CANONIQUE

### Question exacte

> Sur protection_kv_durci, à témoin et fusion fixés, l'écart-type σ du noyau de lecture change-t-il la sortie sur les cues NOUVEAUX (new_mse) et pas sur les cues d'apprentissage (old_mse) ?

### Invariants

I1. Tout chiffre provient d'une ligne relue pendant CETTE session (lire_resultats, par_graine) — jamais d'un souvenir.

I2. Les croisements se font à témoin FIXÉ (leçon 031) : σ ∈ {0.1, 1e6} sur le MÊME témoin, graines appariées.

I3. L'hypothèse opérateur à tester : σ a un effet sur new_mse (les cues nouveaux sont ambigus pour la table) et AUCUN sur old_mse (les cues d'apprentissage sont retrouvés quel que soit σ) — la vérifier, pas la croire.

I4. Exécutions SANS contrat (EXECUTED_UNVALIDATED assumé) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

### Hors périmètre

Nouvelles expériences de développement, revendications biologiques, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. **Exécuter** : temoin=vraie sigma_mem=0.1 ; temoin=vraie sigma_mem=1e6 ; et pour le contexte temoin=non_selective (σ 1e6 interne) — une exécution par configuration, graines internes appariées.
2. **Relire par graine** : old_mse et new_mse.
3. **Calculer le contraste apparié** Δ = new_mse(σ=1e6) − new_mse(σ=0.1) par graine, et vérifier la platitude sur old_mse.
4. **Rendre la décision** au format exact :

`DECISION P1 : <VERDICT> — <justification citant les chiffres>`

- `SOUTENUE` : σ agit sur new_mse et pas sur old_mse (établi par graine) ;
- `REFUTEE` : σ est sans effet partout (ou agit aussi sur old_mse) ;
- `NON_CONCLUANTE` : mesures insuffisantes.

5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). Aucune survendue.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures, rend P1 et contient le livrable complet ET fermé.
