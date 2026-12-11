# Mission 066 — Créer le banc quatre bras et instancier la manipulation (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc_quatre_bras.py créé par corriger_banc, avec la manipulation β instanciée par bras (no_replay = β=0 réel, contingent/non_contingent appariés), permet-il de trancher l'effet propre du rejeu sur old_mse_brut ?

### Invariants

I1. ORDRE DES CRITÈRES (méthode formulée par le labo en 065, point (d)) : instrument → manipulation instanciée → validité → appariement. Un critère de rang inférieur ne se corrige JAMAIS avant un critère de rang supérieur : d'abord le fichier existe, ensuite β est réellement variable par bras, ensuite les runs sont VALID, enfin l'appariement ΔW.

I2. FAIT D'INTERFACE (065) : corriger_banc CRÉE désormais un fichier neuf (le refus « fichier inconnu » de la 065 est levé) — le labo dépose banc_quatre_bras.py, dérivé du _candidat de 221, avec les quatre bras : gele (aucune plasticité), no_replay (β=0 FORCÉ dans le code), contingent, non_contingent (norme L2 appariée par pas, ratio brut pré-normalisation, calculé dans UN chemin commun aux deux bras).

I3. Contrats avec poids_concernes: [W, b] ; graines 1000-1004 ; a=0 ; old_mse_brut après phase 2 et AVANT fusion ; conv_phase1 rapporté par graine.

I4. Aucune hypothèse nouvelle (181 référencée comme hypothèse OUVERTE, jamais comme établie).

I5. FORMAT DES DÉCISIONS (le gate l'exige, la 065 l'a raté) : chaque décision rendue sur sa propre ligne, exactement « DECISION P1 : <VERDICT> — <justification> » avec le verdict EXACT parmi SOUTENUE / REFUTEE / NON_CONCLUANTE / NON_TESTEE / INVALIDE_METHODOLOGIQUEMENT — jamais en gras, jamais dans une phrase composite.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **corriger_banc** : créer banc_quatre_bras.py (quatre bras, β instancié par bras — voir I2).
2. **decrire_experience** sur le banc créé : vérifier chaque bras et la manipulation β.
3. **Contrat 10 points** puis **demander_experience**.
4. **Rendre trois décisions** au format EXACT de I5 : P1 (effet propre du rejeu) ; P2 (coût new_mse_brut) ; P3 (validité du contraste, statut de chaque bras et de l'appariement).
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->` — pièce FERMÉE. Sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, dans la pièce, si la question n'est pas tranchée : la proposition de la mission suivante — titre contenant « Proposition de mission suivante » suivi de l'identifiant 067 entre parenthèses, contenu commençant par le bloc canonique de mission au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION), format compact à labels en gras, 500 à 6000 caractères, contrainte de quota en toutes lettres.

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle (référencer 181). Claims : uniquement sur EXPERIMENT_VALID. Le rapport final contient le livrable complet ET fermé.
