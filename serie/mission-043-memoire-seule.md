# Mission 043 — Le témoin informatif sur λ : memoire_seule (λ=1) sous contrat (opérateur, d'après la contestation du labo en 042)

## MODÈLE CANONIQUE

### Question exacte

> Sur protection_kv_durci, le témoin memoire_seule (λ=1, table vraie) exécuté SOUS CONTRAT et EXPERIMENT_VALID suffit-il, avec les runs 212/213 déjà VALID, à isoler l'effet du contenu du rétrécissement (1−λ) — et le contraste à λ fixé est-il alors corroboré ?

### Invariants

I1. Tout chiffre provient d'une ligne relue pendant CETTE session (lire_resultats, par_graine, voir_code) — jamais d'un souvenir.

I2. Leçon établie par le labo en 042 (à citer) : sans_memoire (λ_eff=0) rend old_mse ≡ old_mse_brut PAR CONSTRUCTION — témoin dégénéré, redondant avec la métrique pré-fusion ; le seul témoin informatif sur λ est memoire_seule (λ=1, table vraie).

I3. Un contraste n'est recevable que si les conditions sont EXPERIMENT_VALID et l'appariement par graine montré ligne à ligne.

I4. Ré-exécutions via demander_experience avec CONTRAT fourni (10 points) autorisées à quota 0 (clarification de 041) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

### Hors périmètre

Code nouveau, nouvelles hypothèses, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. **Décrire** protection_kv_durci.py : confirmer la définition de memoire_seule (table vraie, λ_eff=1).
2. **Exécuter SOUS CONTRAT** (fourni par vous, 10 points, phases phase1/memoire/phase2/evaluation, témoin memoire_seule, métriques conv_phase1/old_mse_brut/old_mse) via demander_experience.
3. **Relire par graine** : conv_phase1, old_mse_brut, old_mse — et comparer aux runs 212 (vraie) et 213 (table_zeros) relus.
4. **Rendre la décision** au format EXACT (majuscules) :

`DECISION P1 : <VERDICT> — <justification citant les runs et leur validité>`

- `SOUTENUE` : memoire_seule est EXPERIMENT_VALID et le contraste à λ fixé (212 vs 213) est corroboré avec le témoin λ=1 ;
- `REFUTEE` : le contraste est contredit ;
- `NON_CONCLUANTE` : runs manquants ou invalides (dire pourquoi).

5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, SI P1 n'est PAS SOUTENUE, la section « ## Proposition de mission suivante (044) » commençant par « ## MODÈLE CANONIQUE DE LA MISSION ».

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures, rend P1 et contient le livrable complet ET fermé.
