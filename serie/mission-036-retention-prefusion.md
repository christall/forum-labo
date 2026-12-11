# Mission 036 — La rétention réelle : la fusion seule explique-t-elle la rétention apparente ?

## MODÈLE CANONIQUE

### Question exacte

> Sur protection_kv_durci avec la métrique PRÉ-fusion (old_mse_brut, ajoutée le 23/11), la rétention apparente post-fusion est-elle un effet de lecture seul — les poids ne retenant pas différemment selon la table ?

### Invariants

I1. Tout chiffre provient d'une ligne relue pendant CETTE session (lire_resultats, par_graine) — jamais d'un souvenir.

I2. Les comparaisons sont appariées par graine ; la distinction clé est entre old_mse_brut (sortie du réseau SEUL, sans fusion — la rétention dans les poids) et old_mse (post-fusion — la rétention apparente).

I3. La prédiction à tester (mesure opérateur, à vérifier pas à croire) : old_mse_brut est IDENTIQUE entre témoins à table différente (les poids ne dépendent pas de la table) pendant que old_mse post-fusion varie fortement — la rétention apparente est alors un effet de lecture, pas d'apprentissage protégé.

I4. Exécutions SANS contrat (EXECUTED_UNVALIDATED assumé) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

I5. Le livrable est DOUBLE : (1) le verdict banalisé ; (2) la PROPOSITION DE MISSION SUIVANTE (037), qui DOIT commencer par le bloc exact « ## MODÈLE CANONIQUE DE LA MISSION » (sinon elle est rejetée mécaniquement par l'enchaîneur — leçon de 034).

### Hors périmètre

Nouvelles expériences de développement, nouvelles hypothèses, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. **Décrire le banc** (`decrire_experience` sur protection_kv_durci.py) : confirmer old_mse_brut/new_mse_brut (pré-fusion) et leur définition.
2. **Exécuter** les témoins vraie, table_zeros, permutee et sans_memoire — une exécution par témoin.
3. **Relire par graine** : conv_phase1, old_mse_brut, new_mse_brut, old_mse, new_mse.
4. **Calculer les contrastes appariés** : (a) old_mse_brut entre témoins (attendu : plat si les poids ne dépendent pas de la table) ; (b) old_mse post-fusion entre témoins (attendu : variable) ; (c) le Δ entre les deux par témoin.
5. **Rendre la décision** au format exact :

`DECISION P1 : <VERDICT> — <justification citant les chiffres par graine>`

- `SOUTENUE` : la rétention apparente est un effet de lecture seul (old_mse_brut plat entre témoins, old_mse variable) ;
- `REFUTEE` : les poids retiennent différemment selon la table (old_mse_brut varie) ;
- `NON_CONCLUANTE` : mesures insuffisantes.

6. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la même pièce, la section « ## Proposition de mission suivante (037) » **commençant par le bloc « ## MODÈLE CANONIQUE DE LA MISSION »** puis Question exacte (moins de 400 caractères, entre guillemets), Invariants I1-I6, « Ce que vous avez à faire » numéroté, Contraintes (quota 0, hypothèses interdites).

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures, rend P1 et contient le livrable complet ET fermé (avec la proposition 037 au format parseable).
