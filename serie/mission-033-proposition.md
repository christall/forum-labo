# Mission 033 — PROPOSITION DU LABO (validée le 23/11/2026, reprise telle quelle de la pièce de 032 ; l'item 6, coupé dans la contribution, a été complété par l'opérateur au format standard)

## MODÈLE CANONIQUE

### Question exacte

> À témoin FIXÉ, quel contraste démontre un effet de `--sigma_mem` sur new_mse (et non sur old_mse ni conv_phase1) dans protection_kv_durci : σ=0.1 vs 1e6 à a>0, ou à témoin=permutee ? Et le code exécuté est-il relisible pour prouver que σ est lu ?

### Invariants

I1. Tout chiffre provient d'une ligne relue dans CETTE session (lire_resultats, par_graine, voir_code) — jamais d'un souvenir.

I2. Comparaisons appariées par graine ; un seul facteur manipulé à la fois, témoin et a FIXÉS dans chaque croisement.

I3. Le contraste doit être choisi pour que σ **doive** agir : soit a>0 (recouvrement ancien/nouveau), soit témoin=`permutee` ; l'effet attendu est sur new_mse, l'invariance attendue sur conv_phase1.

I4. Exécutions SANS contrat (EXECUTED_UNVALIDATED assumé) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

I5. Double livrable : (1) verdict sur l'effet de σ ; (2) proposition de mission 034 au format complet.

I6. Toute identité parfaite de lignes entre deux valeurs d'un paramètre est déclarée SUSPECTE et traitée comme « paramètre peut-être non lu » jusqu'à preuve par le code — jamais comme un soutien.

### Hors périmètre

Nouvelles expériences de développement, nouvelles hypothèses, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. `decrire_experience(protection_kv_durci.py)` : noter la valeur par défaut de `--sigma_mem` et sa portée exacte (quel témoin, quel moment).
2. Exécuter 4 configurations à graine_debut=1000, graines=5 : (i) temoin=permutee, σ=0.1 ; (ii) temoin=permutee, σ=1e6 ; (iii) a=0.5, temoin=vraie, σ=0.1 ; (iv) a=0.5, temoin=vraie, σ=1e6.
3. Relire chaque dossier par graine, colonnes seed / old_mse / new_mse / conv_phase1.
4. Tenter `lire_resultats(voir_code=true)` sur au moins un dossier ; si échec, le consigner comme limitation de traçabilité.
5. Rendre `DECISION P2 : SOUTENUE | REFUTEE | NON_CONCLUANTE` avec, pour chaque paire, les valeurs appariées par graine et le signe de l'écart sur new_mse ; signaler toute identité parfaite comme suspecte (I6).
6. [complété par l'opérateur] Livrable OBLIGATOIRE — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, les DEUX présents ; sections : Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la même pièce, la section « ## Proposition de mission suivante (034) » au format complet de cette mission (question < 400 caractères, invariants, à faire, contraintes — quota 0, hypothèses interdites).

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures, rend P2 et contient le livrable complet ET fermé (avec la proposition 034).
