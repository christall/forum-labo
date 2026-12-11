# Mission 061 — Ré-exécuter le banc corrigé (appariement réparé) via demander_experience (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc banc_trois_bras.py corrigé (appariement réparé : contingent garde son terme naturel, non_contingent aligné sur sa norme, ratio brut pré-normalisation attesté) produit-il un contraste EXPERIMENT_VALID : le rejeu contingent réduit-il old_mse_brut face au non contingent ?

### Invariants

I1. Correctif opérateur suite à l'audit du labo en 060 : l'appariement de norme n'écrase plus le contenu — le bras contingent garde son terme de rejeu NATUREL, le bras non_contingent est aligné sur sa norme par pas, et grad_norm_ratio est le ratio BRUT pré-normalisation. Le labo vérifie ce correctif dans le code (decrire_experience) et signale tout écart restant.

I2. Contraste : contingent vs non_contingent (--bras), gele en plancher documentaire ; graines 1000-1004 ; a=0 ; old_mse_brut après phase 2 et AVANT fusion, attestée par _labo.phase.

I3. Hypothèse 181 référencée par identifiant ; aucune hypothèse nouvelle.

I4. Seul EXPERIMENT_VALID étaye un verdict ; vocabulaire exact ; si le terme contingent naturel est nul partout (réseau déjà ajusté à A), le déclarer « plafond de mesure » selon la grille à trois issues de 053, jamais un soutien.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, dépenses externes.

## Ce que vous avez à faire

1. **decrire_experience** sur banc_trois_bras.py : vérifier le correctif d'appariement.
2. **Contrat 10 points** puis **demander_experience** (témoins sur --bras).
3. **DECISION P1** (transfert dans les poids vs gradient générique) ; **P2** (coût new_mse_brut) ; **P3** (validité du contraste, statut de gele et de l'appariement).
4. **Livrable OBLIGATOIRE** (marqueurs `<!-- DEBUT PIECE -->`/`<!-- FIN PIECE -->`, sections, non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 062 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0 (soumettre_developpement interdit). Hypothèses : aucune nouvelle (référencer 181). Le rapport final cite les relectures et contient le livrable complet ET fermé.
