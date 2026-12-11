# Mission 056 — Soumettre le développement corrigé à trois bras (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le développement corrigé (trois bras gele/contingent/non_contingent, table_zeros apparié en amplitude, grad_norm_ratio écrit sous le nom du contrat) peut-il être soumis et produire un contraste EXPERIMENT_VALID sur la question : le rejeu contingent réduit-il old_mse_brut face au non contingent de même norme L2 ?

### Invariants

I1. FAIT D'INTERFACE relu par l'opérateur : les quatre refus de la 055 étaient des appels à instructions VIDES (événements soumission_refusee_vide) — l'interface n'a jamais refusé d'instructions non vides ; et depuis le 24/11, un contrat fourni complète automatiquement les instructions vides. Ne pas re-diagnostiquer l'interface : le diagnostic utile est celui du CODE du banc.

I2. Correction de table_zeros décidée en 055 : apparié en amplitude (plancher construit, déclaré tel) — le défaut d'amplitude est corrigé dans le code.

I3. Les défauts documentés de 220/221 restent corrigés : témoin réellement exécuté, grad_norm_ratio écrit sous le nom attendu par le contrat, échelle (beta/LR) identique entre bras (le contenu seul diffère), tirage isotrope, décorrélation sur les directions réellement injectées.

I4. Hypothèse 181 référencée par identifiant, sans paraphrase ; aucune hypothèse nouvelle.

I5. Contrat 10 points AVANT soumission ; métrique de rétention = old_mse_brut après la phase 2 et avant fusion(), attestée par _labo.phase dans l'ordre réel ; conv_phase1 rapporté par graine, jamais test inter-bras.

I6. Seul EXPERIMENT_VALID étaye un verdict ; vocabulaire exact ; toute valeur d'ordre de grandeur surprenante signalée comme suspecte, jamais citée comme acquise.

### Hors périmètre

Nouvelles hypothèses, modification du banc protection_kv_durci d'origine, dépenses externes.

## Ce que vous avez à faire

1. **Relire le rapport 055** (lire_archives) : la correction de table_zeros qui y est décidée, et le code actuel du banc NEUF (lire_resultats sur 221 avec voir_code).
2. **Corriger le code** du banc NEUF : appliquer I2 et vérifier chaque point de I3.
3. **Soumettre le développement** — quota de développement : 2 (les instructions peuvent être brèves : le contrat en 10 points est la pièce maîtresse, il est transmis au dev agent).
4. **Rendre trois décisions** au format exact : DECISION P1 (transfert dans les poids vs gradient générique) ; DECISION P2 (coût d'acquisition new_mse_brut) ; DECISION P3 (validité du contraste, statut de table_zeros).
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 057 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 2. Hypothèses : aucune nouvelle (référencer 181). Le rapport final cite les relectures et contient le livrable complet ET fermé.
