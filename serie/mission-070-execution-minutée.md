# Mission 070 — EXÉCUTER : la session se termine par l'appel demander_experience (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le contraste no_replay vs contingent sur banc_quatre_bras.py (corrigé selon l'audit de 069 : --a défaut 0.5, budget égalisé, β par bras) exécuté par demander_experience produit-il un EXPERIMENT_VALID, et que montre old_mse_brut ?

### Invariants

I1. MINUTAGE DE SESSION (opérateur, suite au constat des 065-069 : les sessions s'épuisent en analyse sans jamais exécuter) : tours 1-3 = audit et corrections (corriger_banc : --a défaut 0.5, budget de pas égalisé, β par bras) ; tours 4-5 = contrat 10 points ; tours 6-7 = APPEL demander_experience ; tours 8-12 = analyse du résultat et décisions. L'appel d'exécution est l'objectif de la session, pas une option.

I2. Témoins : no_replay (β=0) vs contingent vs non_contingent, gele en plancher ; poids_concernes: [W, b] ; graines 1000-1004 ; old_mse_brut après phase 2 et AVANT fusion.

I3. Aucune hypothèse nouvelle (181 = hypothèse ouverte, jamais établie dans une claim).

I4. Format des décisions EXACT : « DECISION P1 : <VERDICT> — <justification> » sur sa propre ligne, jamais en gras ; pièce FERMÉE ; proposition suivante avec le mot quota.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **Corriger** (corriger_banc) : --a défaut 0.5, budget de pas égalisé entre bras, β réellement variable par bras — uniquement ces écarts, déjà identifiés en 069.
2. **Contrat 10 points** puis **APPELER demander_experience** (témoins sur --bras) — sans relecture supplémentaire entre le contrat et l'appel.
3. **DECISION P1** (effet propre du rejeu) ; **P2** (coût new_mse_brut) ; **P3** (validité du contraste, statut de chaque bras et de l'appariement) — format exact de I4.
4. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 071 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. Claims : uniquement sur EXPERIMENT_VALID. Le rapport final contient le livrable complet ET fermé.
