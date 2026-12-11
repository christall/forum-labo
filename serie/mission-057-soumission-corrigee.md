# Mission 057 — Soumettre le développement corrigé à trois bras, archives complètes (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le développement corrigé (trois bras gele/contingent/non_contingent, table_zeros apparié en amplitude, grad_norm_ratio sous le nom du contrat) peut-il être soumis et produire un contraste EXPERIMENT_VALID : le rejeu contingent réduit-il old_mse_brut face au non contingent de même norme L2 ?

### Invariants

I1. FAIT D'ARCHIVAGE : les rapports 053, 054, 055 et 056 sont désormais DANS pieces-labo (lire_archives) — la relecture demandée en 056 est maintenant possible ; relire 055 pour la correction de table_zeros qui y est décidée.

I2. FAIT D'INTERFACE (relu par l'opérateur) : les refus « instructions vides » des 054/055 venaient d'appels à instructions VIDES ; depuis le 24/11 un contrat fourni complète automatiquement les instructions. Ne pas re-diagnostiquer l'interface.

I3. Corrections du code exigées : témoin réellement exécuté ; grad_norm_ratio écrit sous le nom attendu ; échelle (beta/LR) identique entre bras ; tirage isotrope ; décorrélation sur les directions réellement injectées ; table_zeros apparié en amplitude (plancher construit déclaré).

I4. Hypothèse 181 référencée par identifiant ; aucune hypothèse nouvelle.

I5. Contrat 10 points AVANT soumission ; old_mse_brut après la phase 2 et avant fusion(), attesté par _labo.phase dans l'ordre réel ; conv_phase1 rapporté, jamais test inter-bras.

I6. Seul EXPERIMENT_VALID étaye un verdict ; vocabulaire exact ; valeur surprenante signalée comme suspecte.

### Hors périmètre

Nouvelles hypothèses, modification du banc protection_kv_durci d'origine, dépenses externes.

## Ce que vous avez à faire

1. **Relire** (lire_archives) : le rapport 055 (correction de table_zeros) et, si utile, le code actuel du banc (lire_resultats sur 221, voir_code).
2. **Soumettre le développement corrigé** — quota de développement : 2 (instructions brèves possibles : le contrat en 10 points est la pièce maîtresse).
3. **Rendre trois décisions** au format exact : DECISION P1 (transfert dans les poids vs gradient générique) ; DECISION P2 (coût d'acquisition new_mse_brut) ; DECISION P3 (validité du contraste, statut de table_zeros).
4. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->` (l'absence de marqueur de FIN a fait échouer la 052), sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 058 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 2. Hypothèses : aucune nouvelle (référencer 181). Le rapport final cite les relectures et contient le livrable complet ET fermé.
