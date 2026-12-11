# Mission 060 — Exécuter le banc à trois bras via demander_experience (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc banc_trois_bras.py (déposé par l'opérateur selon la spécification de 053) exécuté sous vos contrats 10 points peut-il produire un contraste EXPERIMENT_VALID : le rejeu contingent réduit-il old_mse_brut face au non contingent de même norme L2 ?

### Invariants

I1. Le banc est fourni par l'opérateur (comme protection_kv_durci en son temps) : le labo garde la responsabilité SCIENTIFIQUE — décrire le script (decrire_experience), rédiger le contrat, choisir les témoins, juger les verdicts.

I2. Contraste : bras contingent vs non_contingent (--bras), gele en plancher documentaire ; norme appariée par pas (--norme_appariee) ; graines 1000-1004 (--graines 5, --graine_debut 1000) ; a=0 (hors fusion) ; métrique de rétention = old_mse_brut (après phase 2, AVANT fusion, attestée par _labo.phase).

I3. Hypothèse 181 référencée par identifiant ; aucune hypothèse nouvelle.

I4. Seul EXPERIMENT_VALID étaye un verdict ; vocabulaire exact ; valeur surprenante signalée comme suspecte, jamais citée comme acquise.

### Hors périmètre

soumettre_developpement (inutile ici), nouvelles hypothèses, dépenses externes.

## Ce que vous avez à faire

1. **decrire_experience** sur banc_trois_bras.py : vérifier le code contre la spécification 053 (trois bras, norme appariée, métriques pré-fusion, attestations dans l'ordre réel) — signaler tout écart constaté.
2. **Rédiger le contrat 10 points** et exécuter via **demander_experience** (les témoins portent sur --bras).
3. **Rendre trois décisions** au format exact : DECISION P1 (transfert dans les poids vs gradient générique) ; DECISION P2 (coût d'acquisition new_mse_brut) ; DECISION P3 (validité du contraste, statut de gele et de la norme appariée).
4. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 061 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0 (soumettre_developpement interdit cette mission). Hypothèses : aucune nouvelle (référencer 181). Le rapport final cite les relectures et contient le livrable complet ET fermé.
