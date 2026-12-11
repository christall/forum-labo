# Mission 067 — Le banc quatre bras existe : le décrire, vérifier β et exécuter (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc_quatre_bras.py créé en 066 (09:54 — postérieur à vos décisions, d'où leur décalage) contient-il la manipulation β instanciée par bras, et son contraste produit-il un EXPERIMENT_VALID sur l'effet propre du rejeu ?

### Invariants

I1. FAIT D'ÉTAT (opérateur) : banc_quatre_bras.py EXISTE dans banc/ (créé par corriger_banc en 066, 7733 octets) — les décisions de la 066 (« absent de l'inventaire ») s'appuyaient sur un inventaire antérieur à cette création. Commencer par décrire le fichier RÉEL, pas par l'inventaire.

I2. Vérifier dans le code que β est réellement variable par bras : no_replay force β=0 ; contingent/non_contingent partagent le même chemin d'appariement (norme L2 par pas, ratio brut pré-normalisation) ; gele sans plasticité.

I3. Contrats avec poids_concernes: [W, b] ; graines 1000-1004 ; a=0 ; old_mse_brut après phase 2 et AVANT fusion.

I4. Aucune hypothèse nouvelle (181 = hypothèse ouverte).

I5. Format des décisions EXACT : « DECISION P1 : <VERDICT> — <justification> » sur sa propre ligne, verdict parmi SOUTENUE / REFUTEE / NON_CONCLUANTE / NON_TESTEE / INVALIDE_METHODOLOGIQUEMENT — jamais en gras.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **decrire_experience** sur banc_quatre_bras.py (le fichier réel, créé en 066).
2. **corriger_banc** uniquement si un défaut de β ou d'appariement reste.
3. **Contrat 10 points** puis **demander_experience** (témoins sur --bras).
4. **Rendre trois décisions** au format exact de I5 : P1 (effet propre du rejeu) ; P2 (coût new_mse_brut) ; P3 (validité du contraste, statut de chaque bras et de l'appariement).
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->` — pièce FERMÉE. Sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 068 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. Claims : uniquement sur EXPERIMENT_VALID. Le rapport final contient le livrable complet ET fermé.
