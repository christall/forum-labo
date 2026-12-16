# Mission 320 — PROPOSITION DU LABO (reprise opérateur, banc T0 corrigé après le blocage de la mission 317)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (320)

### Question exacte

> Construire banc-t0/ (décodeur Transformer PyTorch pur, ~0,3-1 M param., dérivé de la config GPT-2-small de nanoGPT mais réécrit, sans récupération réseau), publier la grille en nombres, la baseline aléatoire par point, la courbe par tâche et le signal de progrès en formule, puis déclarer chaque famille graduée ou non.

### Invariants

I1. JUSTIFICATION DÉJÀ TRANCHÉE, NE PAS REDÉBATTRE. La mission 316 a rendu P1 SOUTENUE (« banc T0 justifié ») et la mission 317 a confirmé ce verdict sans objection non résolue sur le fond. Cette mission n'est PAS une nouvelle désignation : elle EXÉCUTE. Ne pas rouvrir le débat sur l'opportunité de construire T0 ; ne pas relire lire_archives/lire_prototype/consulter_patrimoine au-delà d'une vérification rapide — ces lectures ont déjà eu lieu en 316/317.

I2. CORRECTIF DU BLOCAGE DE LA MISSION 317 (fait, ne pas re-objecter). Le Concepteur a objecté à raison en 317 : le bac à sable est coupé du réseau, donc « utiliser nanoGPT » au sens d'un git clone est impossible. Correctif appliqué ici, déjà proposé par le Concepteur lui-même : implémenter dans banc-t0/ un décodeur Transformer en PyTorch pur, hyperparamètres déclarés et publiés (d_model, n_layer, n_head, ctx, dropout), explicitement dérivé de la configuration GPT-2-small de nanoGPT (licence MIT, citée en commentaire comme référence de conception) mais réécrit de zéro dans le code soumis. Aucune tentative de récupération réseau (git clone, pip install depuis une URL, téléchargement de poids). Ce point est RÉSOLU — ne pas le redébattre.

I3. FORÇAGE D'EXÉCUTION (cause du blocage précédent : 8 tours entiers consommés en débat, zéro appel réel à soumettre_developpement). Au plus tard au tour 3, un appel RÉEL à soumettre_developpement doit avoir eu lieu. Si, au tour 5, aucune exécution réussie n'est enregistrée au registre, basculer en protocole MINIMAL : une seule tâche synthétique (copie de séquence), un seul point de grille par famille, et publier le rapport sur cette base réduite plutôt que de continuer à discuter. Un banc minimal réellement exécuté vaut mieux qu'un banc complet jamais tenté.

I4. CONFIGURATION ÉCRITE, PAS UN NOM. n_layer, n_head, n_embd, block_size, vocab et décompte de paramètres calculé par le script et publié dans metrics.json (jamais recopié à la main), dans [0,3 ; 1] M.

I5. ORDRE DE LA GRILLE DE DÉCISION (non permutable). (i) publier la grille en nombres par famille (au moins 3 points, au moins 50 exemples par point) ; (ii) mesurer la baseline aléatoire à chaque point, par tâche ; (iii) publier la précision par tâche à chaque point ; (iv) déclarer chaque famille GRADUÉE ou NON GRADUÉE sur la courbe mesurée.

I6. BUDGET EFFECTIF. Le rapport publie, par bras et par point, le nombre de tokens effectivement vus (pas planifié). Tout écart entre bras invalide la comparaison.

I7. SIGNAL ÉMERGENT EN FORMULE. Définir le signal « progrès d'apprentissage » en formule écrite (fenêtre de mesure, seuil) avant tout bras curriculum — mais aucun bras curriculum n'est lancé dans cette mission (hors périmètre ci-dessous) : la formule est publiée pour la suite, pas exécutée ici.

I8. ATTESTATION PAR PHASE. Hash du tenseur de données généré ; hash des poids initiaux ; max|Δ| des logits au premier pas entre deux exécutions à même graine ; max|Δ| de la courbe de loss pas-à-pas.

I9. RÉGIME ET FINALITÉ. Régime A (développement). Critère de clôture : banc-t0/ existe et a été EXÉCUTÉ (pas seulement écrit) ; le rapport publie grille/baseline/tokens effectifs/signal en formule et le verdict graduée/non graduée par famille. Aucun bras curriculum engagé avant la Porte 1 (Fable 5.2, superviseur).

### Hors périmètre

Rouvrir le débat sur la justification de T0 (déjà tranchée, 316) ; relancer un novelty-check complet (déjà fait, 316/317) ; lancer Q1 (bras aléatoire/prescrit/émergent) ; rouvrir memoire-test (CLOS, ne pas le remesurer) ; proposer de nouvelles hypothèses ; dépenses externes.

### Ce que vous avez à faire

1. Relire en une phrase le point de reprise (316/317 : T0 justifié, correctif nanoGPT en I2) — ne pas tout rerelire.
2. Écrire le protocole versionné (dimensions, pas, graines, métriques) et SOUMETTRE le code via soumettre_developpement au plus tard au tour 3 (I3).
3. Si échec d'exécution persistant au tour 5 : basculer en protocole minimal (I3) plutôt que redébattre.
4. Publier la grille, la baseline, les tokens effectifs, le signal en formule, le verdict graduée/non graduée (I4-I8).
5. Rédiger le rapport T0 avec la décision de clôture ou de passage à Q1 (jamais lancé ici).

### Contraintes

Quota de développement : tel qu'affiché par la session (ne pas dépasser). Hypothèses : aucune nouvelle sans proposer_hypothese préalable. Régime A. Aucun marqueur de résultat ne s'écrit sans fait du registre.
