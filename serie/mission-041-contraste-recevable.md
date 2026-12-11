# Mission 041 — Le contraste pré/post-fusion devient-il RECEVABLE ? (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Sur protection_kv_durci, le contraste apparié vraie vs table_zeros (old_mse_brut identique, old_mse divergent) devient-il un contraste RECEVABLE — c'est-à-dire appuyé par deux runs EXPERIMENT_VALID ?

### Invariants

I1. Tout chiffre provient d'une ligne relue pendant CETTE session (lire_resultats, par_graine, voir_code) — jamais d'un souvenir.

I2. Un contraste n'est recevable que si les DEUX conditions sont EXPERIMENT_VALID et l'appariement par graine est montré.

I3. CLARIFICATION D'OPÉRATEUR (contradiction relevée par le labo en 040) : ré-exécuter un script de banc/ avec de nouveaux paramètres via `demander_experience` n'est PAS du développement — le quota de développement (0) ne concerne que `soumettre_developpement` (code neuf). Une ré-exécution avec un CONTRAT fourni (10 points) est donc autorisée à quota 0, et c'est précisément le chemin qui produit des EXPERIMENT_VALID.

I4. Quota de développement à ZÉRO ; aucune nouvelle hypothèse.

### Hors périmètre

Code nouveau, nouvelles hypothèses, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. **Décrire** `protection_kv_durci.py` (signature réelle, métriques pré/post-fusion).
2. **Ré-exécuter SOUS CONTRAT** (fourni par vous, 10 points : phenomene, variables, phases phase1/memoire/phase2/evaluation, témoins vraie et table_zeros, métriques conv_phase1/old_mse_brut/old_mse, moments) les témoins vraie et table_zeros via `demander_experience`.
3. **Relire par graine** : conv_phase1, old_mse_brut, old_mse — montrer l'appariement ligne à ligne.
4. **Rendre la décision** au format EXACT (majuscules) :

`DECISION P1 : <VERDICT> — <justification citant les runs et leur validité>`

- `SOUTENUE` : les deux runs sont EXPERIMENT_VALID et le contraste pré/post-fusion est corroboré ;
- `REFUTEE` : le contraste est contredit par des runs VALID ;
- `NON_CONCLUANTE` : les runs restent INVALID/UNVALIDATED (dire pourquoi).

5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, SI P1 n'est PAS SOUTENUE, la section « ## Proposition de mission suivante (042) » commençant par « ## MODÈLE CANONIQUE DE LA MISSION ».

## Contraintes

Quota de développement : 0 (ré-exécutions via demander_experience autorisées, cf. I3). Hypothèses : interdites.
