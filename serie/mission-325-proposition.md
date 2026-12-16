# Mission 325 — PROPOSITION DU LABO (reprise opérateur : élargir la difficulté du banc T0 Dyck après 384)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (325)

### Question exacte

> Élargir le banc T0 Dyck : obtenir une grille EXPERIMENT_VALID où la précision varie franchement avec la difficulté (au moins un point ≥ 0,90 et un point ≤ 0,50), à 3 graines par point et tokens appariés — en corrigeant la confondance profondeur↔longueur de l'expérience 384.

### Invariants

I1. CONTINUITÉ — NE PAS REDÉBATTRE. L'expérience 384 (EXPERIMENT_VALID, hyp 531) = T0 Dyck initiale : k=2/4/8 → 0,837 / 0,808 / 0,744 (graine 0, n_pas=1500, D=192, MAXLEN=65, BATCH=32). Cette mission ÉTEND le banc : ni T0 ni le protocole acquis (Dyck, precision_init, témoin gele, phases, poids écrits par `-=`, `hypothese_id=531`) ne sont à rediscuter.

I2. LE BUT : une échelle de difficulté QUI VARIE POUR DE BON. La pente de 384 est trop faible (0,837 → 0,744 de k=2 à k=8) pour mesurer un effet de curriculum. Critère de réussite : au moins un point de la grille avec precision_finale ≥ 0,90 et un point avec precision_finale ≤ 0,50 (moyennes sur 3 graines). ÉLARGIR en augmentant la difficulté (profondeur k = 16, 32… et/ou longueur n_paires) : pour k>8, MAXLEN=65 et n_paires ∈ [k, 2k] ne tiennent plus — augmenter MAXLEN (ex. 128) ou borner n_paires, en le déclarant.

I3. CONFONDANCE À CORRIGER. En 384, n_paires ∈ [k, 2k] confond profondeur et longueur. Pour la nouvelle grille : soit FIXER la longueur par point (n_paires constant) et faire varier la profondeur sous contrainte `profondeur_max == k`, soit NOMMER la variable manipulée `longueur` (et laisser la profondeur libre ≤ L). Publier longueur_par_point et profondeur_effective_moyenne (déjà au 384) ; ne pas appeler « profondeur » une grille où la longueur varie avec elle.

I4. TOKENS APPARIÉS. 384 avait 335 330 / 623 310 / 1 201 650 tokens_vus selon k. Corriger : même tokens_vus effectif par point (écart ≤ 1 %) — ajuster n_pas (ou batch) par point et le publier, dire comment le budget est égalisé. C'est la condition d'interprétabilité de Q1 (exigence du superviseur).

I5. BUDGET DE TEMPS. Le bac à sable coupe à 120 s par exécution. Mesuré à 384 à n_pas=1500, BATCH=32, D=192 : ~22 s (k=2), ~38 s (k=4), ~73 s (k=8). Dimensionner n_pas / taille pour que la sonde (défaut = un seul point) et chaque exécution tiennent ≤ 90 s. Si la sonde dit timeout, réduire et resoumettre au tour suivant.

I6. 3 GRAINES PAR POINT pour la nouvelle grille : graine ∈ {0,1,2}, publiées (moyenne et dispersion par point) — 384 n'avait qu'une graine. Garder au moins un point avec témoin gelé.

I7. CONTRAT ET PROTOCOLE : même squelette que 384 (precision_init avant tout gradient dans la même fonction d'évaluation, phases, poids déclarés réellement écrits par `-=`, seuils par point saturee / hasard / variee, `hypothese_id=531` dans soumettre_developpement). Plafond 10 exécutions par soumission : si le plan (points × graines) dépasse, PRIORISER le couple (un point haut ≥ 0,90, un point bas ≤ 0,50) à 3 graines sur une grille complète.

I8. OUTILLAGE (à savoir, pas des bugs). `inventaire_experiences(cycle=N)` attend un numéro de CYCLE, pas un id d'hypothèse — l'hypothèse 531 a cycle=317 : appeler `inventaire_experiences()` sans filtre ou avec `hypotheses=[531]`. `lire_resultats(384)` ne rend que le point principal ; les sous-runs sont dans `.../sortie/run_1`..`run_6`, lisibles par `calculer(dossier=\"experiences_labo/<dev-id>/sortie/run_i\")`.

I9. RÉGIME ET PÉRIMÈTRE. Régime A. Aucun bras curriculum (Q1, hors périmètre). Aucune nouvelle hypothèse. Aucun marqueur de résultat hors fait du registre. Si la grille élargie reste plate malgré l'élargissement → résultat honnête à publier (le banc n'est pas gradué à cette échelle), ne pas maquiller.

### Hors périmètre

Rouvrir la justification de T0 ; Q1 (bras curriculum) ; nouvelle hypothèse ; rouvrir memoire-test ; dépenses externes.

### Ce que vous avez à faire

1. Relire le point de reprise (384 : grille plate 0,837→0,744 ; 3 faiblesses : confondance, tokens non appariés, 1 graine).
2. Écrire le protocole élargi (I2–I6) et SOUMETTRE via soumettre_developpement (hypothese_id=531) au plus tard au tour 3 — sinon au tour suivant en cas d'échec de sonde (I5).
3. Publier la grille (moyennes sur 3 graines, dispersion), tokens_vus effectifs par point, precision_init par point, verdict.
4. Rapport : critère de réussite (≥ 0,90 atteint ? ≤ 0,50 atteint ?), ou négatif circonstancié.

### Contraintes

Quota de développement : tel qu'affiché par la session. Régime A. Aucun marqueur de résultat sans fait du registre.
