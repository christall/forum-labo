# Mission 069 — Audit du banc quatre bras par le labo, puis exécution (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> L'audit complet de banc_quatre_bras.py (sur la grille des exigences que le labo s'est données en 068), suivi des corrections nécessaires via corriger_banc, permet-il enfin d'exécuter le contraste no_replay vs contingent et d'en rendre le verdict ?

### Invariants

I1. AUDIT AVANT EXÉCUTION (méthode du labo, demande Christophe) : passer en revue le fichier réel de banc_quatre_bras.py ligne par ligne contre les exigences 068 — quatre bras (gele, no_replay β=0, contingent, non_contingent), budget de pas ÉGALISÉ entre bras, a=0.5, appariement L2 par pas (ratio brut pré-normalisation, chemin commun), poids W/b nommés, attestations _labo dans l'ordre réel. Chaque écart constaté = une correction via corriger_banc, pas une note en prose.

I2. Ne corriger que ce qui manque aux exigences — ne pas ajouter de nouvelles exigences en cours d'audit.

I3. Contrats avec poids_concernes: [W, b] ; graines 1000-1004 ; old_mse_brut après phase 2 et AVANT fusion ; conv_phase1 rapporté.

I4. Aucune hypothèse nouvelle (181 = hypothèse ouverte).

I5. Format des décisions EXACT : « DECISION P1 : <VERDICT> — <justification> » sur sa propre ligne, jamais en gras ; pièce FERMÉE (les deux marqueurs exacts) ; la proposition suivante contient le mot quota.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **Audit** : decrire_experience sur banc_quatre_bras.py, puis corriger_banc pour CHAQUE écart constaté par rapport aux exigences de I1 (une correction par session suffit si elle couvre tout).
2. **Contrat 10 points** sur le banc audité et corrigé, puis **demander_experience**.
3. **DECISION P1** (effet propre du rejeu contingent vs no_replay) ; **P2** (coût new_mse_brut) ; **P3** (validité du contraste, statut de chaque bras et de l'appariement) — format exact de I5.
4. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 070 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. Claims : uniquement sur EXPERIMENT_VALID. Le rapport final contient le livrable complet ET fermé.
