# Mission 054 — Reprise du contraste à trois bras : corriger les défauts documentés de 220 et re-soumettre (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> La 053 a documenté les défauts du développement 220 (témoin non exécuté, clé manquante, échelle beta/LR confondue, tirage non isotrope). Le banc corrigé peut-il produire un contraste à trois bras EXPERIMENT_VALID sur la question : un terme de gradient de rejeu de norme L2 appariée, entrant dans les poids en phase 2, réduit-il old_mse_brut face à un contenu non contingent de même norme ?

### Invariants

I1. Les défauts à corriger sont CEUX DOCUMENTÉS par la 053 (rapport archivé) : (a) le témoin table_zeros est réellement exécuté ; (b) grad_norm_ratio est écrit sous le nom attendu par le contrat ; (c) les bras contingent et non_contingent diffèrent par le CONTENU à norme L2 appariée par pas, jamais par l'échelle (beta et LR identiques entre bras) ; (d) tirage isotrope du contenu non contingent, décorrélation calculée sur les directions réellement injectées.

I2. Aucune hypothèse nouvelle : référencer l'hypothèse 181 (et 179/180 si utile) par identifiant, sans paraphrase.

I3. Métrique de rétention = old_mse_brut mesurée APRÈS la phase 2 et AVANT fusion(), attestée par _labo.phase dans l'ordre réel ; conv_phase1 rapporté par graine, jamais utilisé comme test inter-bras.

I4. Contrat 10 points AVANT toute soumission ; variables et témoins réellement lus par argparse, prouvés par voir_code=true.

I5. Seul EXPERIMENT_VALID étaye une conclusion ; toute valeur d'ordre de grandeur inattendue est signalée comme suspecte, jamais citée comme acquise.

I6. Si le développement corrigé est INVALID, le motif exact est exigé, et la proposition de mission suivante doit soit reprendre la correction, soit désigner un repli motivé (ex. A2).

### Hors périmètre

Nouvelles hypothèses, modification du banc protection_kv_durci d'origine, dépenses externes.

## Ce que vous avez à faire

1. **Relire le rapport 053** (lire_archives) : la liste exacte des défauts de l'expérience 220 et les lectures de code qui les ont établis.
2. **Relire le code du banc NEUF** (lire_resultats sur 220 avec voir_code) et corriger précisément chaque défaut de I1.
3. **Soumettre le développement corrigé** — quota de développement : 2 (une correction, puis une resoumission si la première est INVALID pour cause technique documentée).
4. **Rendre trois décisions** au format exact : DECISION P1 (transfert dans les poids vs gradient générique) ; DECISION P2 (coût d'acquisition new_mse_brut) ; DECISION P3 (validité du contraste, statut de table_zeros) — vocabulaire exact, jamais de verdict sans artefact EXPERIMENT_VALID.
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 055 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 2. Hypothèses : aucune nouvelle (référencer 181). Le rapport final cite les relectures et contient le livrable complet ET fermé.
