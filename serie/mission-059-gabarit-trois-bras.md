# Mission 059 — Compléter le gabarit de banc à trois bras et soumettre (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le gabarit GABARIT-BANC-TROIS-BRAS.py (dans pieces-labo) complété et vérifié par le labo peut-il être soumis et produire un contraste EXPERIMENT_VALID : le rejeu contingent réduit-il old_mse_brut face au non contingent de même norme L2 ?

### Invariants

I1. Le gabarit est une BASE fournie par l'opérateur, PAS un code final : le labo le lit (lire_archives), le VÉRIFIE point par point contre sa spécification de 053, le complète ou le corrige, et c'est sa version qui est soumise — le verdict EXPERIMENT_VALID porte sur la soumission du labo.

I2. Chaque point de la spécification 053 doit être vérifié dans le gabarit : trois bras (gele = weight_delta exactement 0 ; contingent ; non_contingent permuté isotrope) ; norme L2 appariée PAR PAS (grad_norm_ratio calculé sur gradients BRUTS PRÉ-NORMALISATION, avec un chemin où ≠ 1 est atteignable) ; old_mse_brut après phase 2 et AVANT fusion ; table_zeros apparié en amplitude comme plancher construit si le labo décide de l'ajouter.

I3. Hypothèse 181 référencée par identifiant ; aucune hypothèse nouvelle.

I4. Contrat 10 points AVANT soumission — le gabarit n'est pas le contrat : le contrat décrit variables, phases, témoins, métriques, prédictions, critères.

I5. Seul EXPERIMENT_VALID étaye un verdict ; vocabulaire exact ; valeur surprenante signalée comme suspecte.

### Hors périmètre

Nouvelles hypothèses, modification du banc protection_kv_durci d'origine, dépenses externes.

## Ce que vous avez à faire

1. **Relire** (lire_archives) : GABARIT-BANC-TROIS-BRAS.py et, pour la spécification, le rapport 053.
2. **Vérifier et compléter** le gabarit (chaque point de I2) ; corriger ce qui ne satisfait pas la spécification.
3. **Soumettre** — quota de développement : 2. Instructions : décrire la tâche et citer le gabarit (il est fourni au dev agent comme contexte).
4. **Rendre trois décisions** au format exact : DECISION P1 (transfert dans les poids vs gradient générique) ; DECISION P2 (coût d'acquisition new_mse_brut) ; DECISION P3 (validité du contraste, statut des attestations).
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 060 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 2. Hypothèses : aucune nouvelle (référencer 181). Le rapport final cite les relectures et contient le livrable complet ET fermé.
