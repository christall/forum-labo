# Mission 063 — Bras sans rejeu : le labo corrige le banc lui-même et re-contraste (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc corrigé avec un bras SANS rejeu dans le même banc (mêmes graines, même phase 2) permet-il de trancher l'effet PROPRE du rejeu contingent vs non contingent sur old_mse_brut, en séparant la contribution de l'apprentissage nouveau ?

### Invariants

I1. EXIGENCE R35 du labo (062) : old_mse_brut est mesuré après `w + lr*g_new + beta*g_rej` — la contribution de l'apprentissage NOUVEAU (g_new) est incluse ; un bras sans rejeu (beta=0) dans le MÊME banc est requis pour isoler l'effet du rejeu.

I2. NOUVEL OUTIL corriger_banc : le labo corrige LUI-MÊME banc_trois_bras.py (ajouter le bras sans rejeu, ex. --bras no_replay avec beta=0) — validation mécanique (Python valide, _labo exigé), version précédente archivée automatiquement. Relire avec decrire_experience après correction.

I3. Contrats avec poids_concernes: [W, b] (noms documentés dans l'en-tête du banc) ; graines 1000-1004 ; a=0 ; old_mse_brut après phase 2 et AVANT fusion.

I4. Hypothèse 181 référencée par identifiant ; aucune hypothèse nouvelle.

I5. Seul EXPERIMENT_VALID étaye un verdict ; vocabulaire exact.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **corriger_banc** sur banc_trois_bras.py : ajouter le bras sans rejeu (beta=0) sans modifier le reste du contraste ; le contenu fourni est le fichier COMPLET corrigé.
2. **decrire_experience** sur le banc corrigé : vérifier les noms de poids, l'appariement et le nouveau bras.
3. **Contrat 10 points** (quatre bras : gele, no_replay, contingent, non_contingent) puis **demander_experience**.
4. **DECISION P1** (effet propre du rejeu contingent vs non contingent, une fois g_new séparé) ; **P2** (coût new_mse_brut) ; **P3** (validité du contraste, statut de gele, de no_replay et de l'appariement).
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->` — la pièce doit être FERMÉE, sinon la proposition suivante est illisible par l'enchaîneur. Sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 064 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0 (soumettre_developpement interdit). Hypothèses : aucune nouvelle (référencer 181). Le rapport final cite les relectures et contient le livrable complet ET fermé.
