# Mission 028 — Attribution vs accès : le témoin table_zeros tranche le facteur de confusion

## MODÈLE CANONIQUE

### Question exacte

> Sur le banc protection_kv_durci, à fusion fixée, l'avantage du témoin vraie sur table_zeros (même présence de table, contenu nul) est-il établi — et que distingue-t-il : attribution (la lecture exploite le bon contenu) ou accès (la simple présence suffit) ?

### Invariants

I1. Tout chiffre et toute identité de prédiction proviennent d'une relecture de CETTE session — métriques par lire_resultats (par_graine) et séries par l'option series — jamais d'un souvenir.

I2. Les comparaisons sont appariées par graine (graines fixées en interne) ; les exemples se comparent un à un.

I3. Le témoin table_zeros (ajouté le 23/11) porte la MÊME table de clés que vraie avec des valeurs NULLES, même fusion : la comparaison vraie vs table_zeros isole l'effet du CONTENU à présence égale — c'est le contraste décisif que 023 réclamait (le Critique : « le facteur présence n'est pas contrôlé »).

I4. Deux effets distincts à établir séparément : (P1) l'effet du CONTENU (vraie vs table_zeros, présence égale) ; (P2) l'effet de la PRÉSENCE seule (table_zeros vs sans_memoire) — une présence qui n'aide pas sans contenu est le signe d'un mécanisme d'attribution, pas d'un simple tampon.

I5. Exécutions SANS contrat (EXECUTED_UNVALIDATED assumé) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

### Hors périmètre

Nouvelles expériences de développement, revendications biologiques, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. **Décrire le banc** (`decrire_experience` sur protection_kv_durci.py) : confirmer le témoin table_zeros et sa définition exacte.
2. **Exécuter** les témoins vraie, table_zeros, sans_memoire et permutee (contexte) — une exécution par témoin.
3. **Relire** par graine (métriques) ET les séries (`series=predictions`) pour chaque témoin.
4. **Calculer les contrastes appariés** : (P1) vraie vs table_zeros sur old_mse et new_mse, par graine, avec le sens ; (P2) table_zeros vs sans_memoire ; et l'identité par exemple (I3) : les prédictions de vraie et table_zeros diffèrent-elles, où, de combien ?
5. **Rendre les décisions** au format exact :

`DECISION P1 : <VERDICT> — <justification citant les chiffres relus>`
`DECISION P2 : <VERDICT> — <justification citant les chiffres relus>`

- P1 : « le contenu de la table améliore la sortie à présence égale (vraie meilleure que table_zeros, établi par graine) » — SOUTENUE / REFUTEE / NON_CONCLUANTE ;
- P2 : « la présence seule (table_zeros vs sans_memoire) apporte un avantage établi » — SOUTENUE / REFUTEE / NON_CONCLUANTE.

6. **Livrable de banalisation OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` / `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). Aucune survendue.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les lignes relues (métriques ET séries), rend P1 et P2 et contient le livrable complet.
