# Mission 032 — Re-qualification des bancs corrigés (après l'audit 031)

## MODÈLE CANONIQUE

### Question exacte

> Les trois bancs corrigés après l'audit 031 sont-ils sains : chaque paramètre exposé a un effet démontrable là où il doit en avoir, sans alias ni doublon ?

### Invariants

I1. Tout chiffre provient d'une ligne relue pendant CETTE session (lire_resultats, par_graine, voir_code si nécessaire) — jamais d'un souvenir.

I2. Les comparaisons sont appariées par graine ; les croisements se font à témoin FIXÉ (leçon 031 : un paramètre croisé en même temps que le témoin ne prouve rien).

I3. Les cinq correctifs de l'audit 031 à vérifier, un par un : (a) --sigma_mem de protection_kv_durci est croisable à témoin vraie fixé — l'effet attendu est sur new_mse (cues nouveaux), PAS sur old_mse (cues d'apprentissage, où la mesure opérateur montre σ sans effet) ; (b) conv_phase1 est un CONTRÔLE DE CONVERGENCE (identique entre témoins par construction — ce n'est PAS une mesure de rétention) ; (c) neuro_assemblee n'a plus le témoin alias sans_memoire ; (d) neuro_meta expose old_mse/new_mse sans colonne doublon ; (e) --graine_debut rend la graine paramétrable sur les trois bancs.

I4. Exécutions SANS contrat (EXECUTED_UNVALIDATED assumé) ; quota de développement à ZÉRO ; aucune nouvelle hypothèse.

I5. Le livrable est DOUBLE : (1) la re-qualification banalisée ; (2) la PROPOSITION DE MISSION SUIVANTE (033) au format complet, dans la même pièce sous la section exacte « ## Proposition de mission suivante (033) ».

### Hors périmètre

Nouvelles expériences de développement, nouvelles hypothèses, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. **Décrire les trois bancs** (`decrire_experience` sur neuro_assemblee.py, neuro_meta.py, protection_kv_durci.py) : confirmer les correctifs (c), (d), (e) et la présence de --sigma_mem.
2. **Exécuter** (une exécution par configuration) :
   - neuro_assemblee : temoin=memoire_externe, modulation_fixe, modulation_apprise, sans_eligibilite (4 exécutions) ;
   - neuro_meta : les 3 bras (3 exécutions) ;
   - protection_kv_durci : temoin=vraie avec sigma_mem=0.1, puis temoin=vraie avec sigma_mem=1e6 (2 exécutions) — et une exécution avec graine_debut=3000 pour vérifier (e).
3. **Relire par graine** chaque exécution (lire_resultats, par_graine).
4. **Vérifier les cinq correctifs (I3)** et rendre la décision au format exact :

`DECISION P1 : <VERDICT> — <justification correctif par correctif, chiffres cités>`

- `SOUTENUE` : les cinq correctifs sont opérants (σ varie new_mse et pas old_mse à témoin fixé ; pas d'alias ; pas de doublon ; graine paramétrable) ;
- `REFUTEE` : au moins un correctif est inopérant, preuve à l'appui ;
- `NON_CONCLUANTE` : mesures insuffisantes.

5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, les DEUX présents ; sections : Titre ; Ce qu'on a testé ; Ce qu'on a établi (le verdict de re-qualification) ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la même pièce, la section exacte :

## Proposition de mission suivante (033)

Rédigée au format complet de cette mission : Question exacte (moins de 400 caractères) ; Invariants I1-I6 ; « Ce que vous avez à faire » numéroté ; Contraintes. La question doit être CELLE QUE LES PREUVES DE CETTE SESSION DÉSIGNENT (candidat attendu : l'effet de σ sur les cues nouveaux, mais suivez les preuves) — bornée aux bancs existants, sans nouvelle expérience de développement, quota 0, hypothèses interdites.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures, rend P1 et contient le livrable complet ET fermé (avec la proposition 033).
