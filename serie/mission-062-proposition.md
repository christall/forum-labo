# Mission 062 — Re-contraster avec les poids nommés (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc banc_trois_bras.py, exécuté avec un contrat dont les poids_concernes sont nommés « W » et « b » (les noms exacts documentés dans l'en-tête du banc), produit-il un contraste EXPERIMENT_VALID : le rejeu contingent réduit-il old_mse_brut face au non contingent ?

### Invariants

I1. FAIT D'INTERFACE (relu par l'opérateur) : les INVALID de la 061 venaient du contrat — « poids '_' (déclaré appris en phase 'phase1') n'est jamais modifié » ; le vérificateur compte les écritures du code par NOM de poids. Le banc documente désormais ses noms exacts : W (2×6) et b (2), modifiés en phase 1 et phase 2 ; le bras gele ne les modifie pas. Le contrat doit déclarer poids_concernes: [W, b] pour les phases d'apprentissage.

I2. Contrastes inchangés : contingent vs non_contingent (--bras), gele en plancher ; graines 1000-1004 ; a=0 ; old_mse_brut après phase 2 et AVANT fusion.

I3. Hypothèse 181 référencée par identifiant ; aucune hypothèse nouvelle.

I4. Seul EXPERIMENT_VALID étaye un verdict ; vocabulaire exact ; si le terme contingent naturel est nul partout, déclarer « plafond de mesure » selon la grille de 053, jamais un soutien.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, dépenses externes.

## Ce que vous avez à faire

1. **decrire_experience** sur banc_trois_bras.py : vérifier les noms de poids documentés et le correctif d'appariement.
2. **Contrat 10 points** avec poids_concernes: [W, b] pour les phases 1 et 2 (phase 2 : bras contingent/non_contingent uniquement — le contraste gele se vérifie par weight_delta = 0) puis **demander_experience**.
3. **DECISION P1** (transfert dans les poids vs gradient générique) ; **P2** (coût new_mse_brut) ; **P3** (validité du contraste, statut de gele et de l'appariement).
4. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->` (la pièce doit être FERMÉE : une pièce sans marqueur de fin rend la proposition suivante illisible), sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 063 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0 (soumettre_developpement interdit). Hypothèses : aucune nouvelle (référencer 181). Le rapport final cite les relectures et contient le livrable complet ET fermé.
