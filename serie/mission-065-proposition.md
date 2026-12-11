# Mission 065 — Reprendre le contraste quatre bras avec la discipline des claims (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc quatre bras créé par corriger_banc en 064, re-exécuté avec des claims ne citant jamais l'hypothèse 181 comme établie, permet-il de trancher l'effet PROPRE du rejeu contingent vs non contingent sur old_mse_brut ?

### Invariants

I1. FAIT DE GATE (064, relu par l'opérateur) : claims_experimentales REJECTED parce que l'hypothèse 181 était citée dans les claims sans artefact EXPERIMENT_VALID à l'appui. Règle : 181 se référence comme hypothèse OUVERTE en cours de test, jamais comme établie ; seuls les EXPERIMENT_VALID étayent une claim.

I2. Le banc quatre bras existe (créé par corriger_banc en 064, dérivé du _candidat.py de 221) : le décrire (decrire_experience) et le corriger via corriger_banc si un défaut reste — le banc est maintenant l'instrument DU LABO.

I3. Contrastes : gele (weight_delta = 0), no_replay (β=0), contingent, non_contingent (appariés en norme L2 par pas, ratio brut pré-normalisation) ; graines 1000-1004 ; a=0 ; old_mse_brut après phase 2 et AVANT fusion.

I4. Aucune hypothèse nouvelle (référencer 181 par identifiant, sans paraphrase).

I5. Verdicts : vocabulaire exact ; NON_CONCLUANTE est un verdict complet, pas un échec.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **decrire_experience** sur le banc quatre bras créé en 064 ; **corriger_banc** si nécessaire.
2. **Contrat 10 points** (quatre bras, poids W/b nommés) puis **demander_experience**.
3. **DECISION P1** (effet propre du rejeu) ; **P2** (coût new_mse_brut) ; **P3** (validité du contraste, statut de chaque bras et de l'appariement).
4. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->` — pièce FERMÉE obligatoire. Sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 066 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle (référencer 181). Claims : uniquement sur EXPERIMENT_VALID. Le rapport final cite les relectures et contient le livrable complet ET fermé.
