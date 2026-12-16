# Mission 326 — PROPOSITION DU LABO (reprise opérateur : élargir la difficulté du banc T0 Dyck, après la 385 INVALIDE)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (326)

### Question exacte

> Élargir le banc T0 Dyck après la 385 INVALID : obtenir une grille EXPERIMENT_VALID où la précision varie franchement (un point ≥ 0,90, un point ≤ 0,50), 3 graines, tokens appariés, une exécution = un point, sur l'axe longueur ou profondeur nommé pour ce qu'il est.

### Invariants

I1. CONTINUITÉ — NE PAS REDÉBATTRE. T0 est validé par 384 pour la grille {2,4,8} (n_paires ∈ [k,2k] : 0,837 / 0,808 / 0,744, une graine). La 385 est EXPERIMENT_INVALID — ses chiffres (0,7039 / 0,7354, n_paires=16, k=4/8) ne sont PAS opposables. Cette mission élargit la difficulté du banc.

I2. CE QUI A BLOQUÉ LA 385 (diagnostic opérateur), à ne pas refaire :
(a) `--profondeur_k` était lu mais IGNORÉ : chaque exécution bouclait la grille complète {4,8}×{0,1,2} → 7 exécutions identiques → discrimination SIGNAL. UNE EXÉCUTION = UNE CONFIGURATION : le contraste passe par les arguments (`--profondeur_k`, `--graine`) ; les métriques doivent différer entre valeurs contrastées.
(b) le contrôle lexical `apprentissage_reel` compte désormais aussi les écritures en sous-indice imbriqué (`blocs[i][cle] -= ...`) — correctif déployé le 15/12, rien à changer de votre côté.
(c) le générateur par rejet est trop lent à k=16 (42,88 s / 200 mots à n_paires=16, rapport 325) et k=16 avec n_paires=8 est impossible (k > n_paires). La branche « profondeur à n_paires fixé » est donc fermée par le coût : prendre l'axe LONGUEUR, ou un générateur direct (DP) à coût maîtrisé.

I3. L'AXE, NOMMÉ POUR CE QU'IL EST. L'axe le plus prometteur est la LONGUEUR : tester n_paires ∈ {8, 16, 32} (longueur 17 / 33 / 65 tokens ; à 32, MAXLEN=65 est à la limite — vérifier collate/pos_emb, sinon augmenter MAXLEN) avec une profondeur libre (profondeur_max = n_paires) ou une valeur fixe déclarée → la variable manipulée s'appelle `n_paires` (ou `longueur`), pas `profondeur`. Alternative recevable : profondeur k=16 via un générateur DP/construction direct (pas de rejet), coût de génération publié. Ne pas appeler « profondeur » une grille où la longueur varie.

I4. LE CRITÈRE. Grille VALIDE avec au moins un point ≥ 0,90 et un point ≤ 0,50 (moyenne sur 3 graines), tokens_vus appariés (écart ≤ 1 %), longueur/profondeur effectives publiées par point. Si le point bas n'est atteint que par le budget (n_pas) et non par la difficulté, le dire (verdict « effet de budget »).

I5. BUDGET TEMPS. 120 s par exécution. Mesuré à 384 (n_pas=1500, D=192, BATCH=32) : ~22 s k=2, ~38 s k=4, ~73 s k=8. Longueur 65 tokens : dimensionner n_pas/MAXLEN pour rester ≤ 90 s ; la sonde (défaut = un seul point) doit tenir. Timeout de sonde → réduire et resoumettre au tour suivant, sans délibérer.

I6. PLAN. 3 graines × 2-3 points + 1 témoin gelé ≤ 10 exécutions ; une graine par exécution (variable contrastée `graine` ∈ {0,1,2}).

I7. CONTRAT ET PROTOCOLE : squelette de 384 (`precision_init` avant tout gradient dans la même fonction d'évaluation, phases, poids écrits par `-=`, seuils par point, tokens_vus effectif), `hypothese_id=531`, `support_distinct_par_point` RECALCULÉ (la constante codée en dur ne connaît que 2/4/8 — ne pas la recopier).

I8. RÉGIME ET PÉRIMÈTRE. Régime A. Aucun bras curriculum (Q1 hors périmètre). Aucune nouvelle hypothèse. Aucun marqueur hors fait du registre. Grille encore plate → négatif honnête à publier, ne pas maquiller.

I9. OUTILLAGE (à savoir). `inventaire_experiences()` sans filtre ou `hypotheses=[531]` (l'hypothèse 531 a cycle=317 — `cycle=531` ne trouve rien). `lire_resultats(384)` ne rend que le point principal ; les sous-runs sont lisibles par `calculer(dossier="experiences_labo/<dev-id>/sortie/run_i")`.

### Hors périmètre

Rouvrir la justification de T0 ; Q1 (bras curriculum) ; nouvelle hypothèse ; rouvrir memoire-test ; dépenses externes.

### Ce que vous avez à faire

1. Relire le point de reprise (384 VALID : grille plate ; 385 INVALID : contraste inopérant + blocs).
2. Écrire le protocole élargi (I3–I7) et SOUMETTRE via soumettre_developpement (hypothese_id=531) au plus tard au tour 3.
3. Si la sonde échoue : corriger et resoumettre au tour suivant.
4. Publier la grille (moyennes 3 graines, dispersion), tokens_vus effectifs, precision_init par point, verdict ; rapport (critère ≥ 0,90 / ≤ 0,50 atteint ? ou négatif circonstancié).

### Contraintes

Quota de développement : tel qu'affiché par la session. Régime A. Aucun marqueur de résultat sans fait du registre.
