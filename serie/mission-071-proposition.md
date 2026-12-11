# Mission 071 — Passer à l'action : corriger puis exécuter (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> La 070 s'est arrêtée sans exécution (6 hypothèses refusées par la mission, 29 lectures d'inventaire, zéro appel d'action). Le point de reprise est injecté : corriger banc_quatre_bras.py puis exécuter le contraste produit-il enfin un EXPERIMENT_VALID sur old_mse_brut ?

### Invariants

I1. Le point de reprise (injecté mécaniquement) résume l'état : NE RIEN RELIRE de l'inventaire ni des interfaces déjà vérifiés — la 070 l'a fait 29 fois. Reprendre directement à l'action.

I2. Actions dans l'ordre : (1) corriger_banc (--a défaut 0.5, budget de pas égalisé, β par bras) ; (2) contrat 10 points (poids W/b, graines 1000-1004) ; (3) demander_experience (témoins sur --bras). Pas d'étape intermédiaire.

I3. Aucune hypothèse nouvelle — 181 est l'hypothèse ouverte désignée ; un refus de proposer_hypothese n'est JAMAIS un motif pour ne pas exécuter.

I4. Format des décisions EXACT : « DECISION P1 : <VERDICT> — <justification> » sur sa propre ligne, jamais en gras ; pièce FERMÉE ; proposition suivante avec le mot quota.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, relectures d'inventaire, dépenses externes.

## Ce que vous avez à faire

1. **corriger_banc** : les trois écarts de I2(1), rien d'autre.
2. **Contrat 10 points** puis **demander_experience** — l'appel est l'objectif.
3. **DECISION P1** (effet propre du rejeu) ; **P2** (coût new_mse_brut) ; **P3** (validité du contraste, statut de chaque bras et de l'appariement) — format exact de I4.
4. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 072 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. Claims : uniquement sur EXPERIMENT_VALID. Le rapport final contient le livrable complet ET fermé.
