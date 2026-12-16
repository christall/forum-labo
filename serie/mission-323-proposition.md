# Mission 323 — PROPOSITION DU LABO (reprise opérateur, après la boucle infinie du générateur de la 322 : mots Dyck distincts en nombre fini)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (323)

### Question exacte

> Construire et exécuter banc-t0/ sur Dyck (décodeur Transformer PyTorch pur, ~0,3-1 M param., dérivé de la config GPT-2-small, sans réseau), dans la limite de 120 s par exécution : grille de profondeur non saturée, baseline precision_init, tokens effectifs, verdict graduée ou non graduée.

### Invariants

I1. CONTINUITÉ — NE PAS REDÉBATTRE. La justification du banc T0 est tranchée (316-322). Cette mission EXÉCUTE. La 322 a échoué sur une BOUCLE INFINIE du générateur (I2), pas sur le temps de calcul ni sur le protocole : ne pas relancer de calibration de temps, ne pas rediscuter modèle ou budget.

I2. LA CAUSE EXACTE DE L'ÉCHEC DE LA 322 (diagnostic opérateur) : `generer_jeu(k=2, N_TRAIN=256)` exige 256 mots Dyck DISTINCTS de profondeur exactement 2 avec n_paires ∈ [k, 2k] = [2,4]. Il n'existe que 11 mots distincts de ce type (dénombrement exact : k=2 → 11 ; k=4 → 657 ; k=8 → 3 767 393). Le `while len(seqs) < n:` boucle donc à l'infini → sonde tuée à 120 s. CORRIGER le générateur : soit AUTORISER LES DOUBLONS (ne pas exiger l'unicité), soit ÉLARGIR n_paires (block_size 64 permet ~30 paires) jusqu'à disposer d'assez de mots distincts, soit RÉDUIRE N. Compter le nombre de mots distincts disponibles AVANT de fixer N. Seul k=2 bloque ; k=4 et k=8 ont assez de mots.

I3. PAS DE CALIBRATION DE TEMPS. La cause n'est pas le coût de calcul : la sonde 322 s'est arrêtée sur `hash_poids_init`, avant la génération de données (aucune ligne `taux_acceptation`). Ne pas chercher à réduire le modèle pour cela. Le budget par exécution reste 120 s ; dimensionner simplement pour ≤ 90 s par exécution (n_pas ~150-200, block_size 64 convient, profondeur ∈ {2,4,8} en variable contrastée = 3 exécutions séparées).

I4. PROTOCOLE DE 322 — reste la base. Dyck à profondeur bornée k ∈ {2,4,8} ; générateur contraignant profondeur_max == k ; publier longueur_par_point et profondeur_effective_moyenne par point ; precision_init mesurée AVANT tout pas de gradient, dans la même fonction d'évaluation que precision_finale, par point, sous le nom precision_init (jamais « baseline_aleatoire ») ; borne de classe majoritaire publiée sous son nom propre seulement ; n_pas écrit en dur et publié ; tokens_vus EFFECTIF ; hash_donnees, hash_poids_init, max|Δ| des logits au premier pas ; phases déclarant les poids dans la phase où le gradient les modifie (pas en phase_init) ; seuils par point : saturee si min(precision_finale) > 0,95 ; hasard si POUR CHAQUE point precision_finale(point) − precision_init(point) < 0,05 ; sinon variee.

I5. APPEL RÉEL ET RÉACTIF. Seul compte un APPEL EFFECTIF à soumettre_developpement (le compteur de quota tranche). En 322 : 1 appel au tour 2, puis 6 tours sans aucun appel malgré les corrections prêtes — ne pas refaire ça. Si la sonde échoue : corriger et resoumettre AU TOUR SUIVANT (il restait 5/6 soumissions et 1 correction), sans délibérer plusieurs tours. Soumettre au plus tard au tour 3.

I6. GARDE-FOU DE CALIBRATION. Si après exécution la précision sature (>0,95 partout) ou reste au niveau de precision_init partout, tenter l'élargissement en nombres ({2,4,8} → {4,8,16} ou plus de pas) AVANT de conclure « NON GRADUÉE ».

I7. RÉGIME ET FINALITÉ. Régime A (développement). Critère de clôture : banc-t0/ exécuté et enregistré au registre, grille non saturée ou élargissement tenté, baseline correctement nommée, verdict graduée/non graduée publié. Aucun bras curriculum avant la Porte 1 (Fable 5.2, superviseur).

I8. NUMÉROTATION — NE PAS SE LAISSER DISTRAIRE. Le registre porte des expériences historiques numérotées 320, 321, 322, 323 etc. (compteur indépendant du numéro de MISSION). Vérifier hypothese_id et contrat avant de commenter une expérience homonyme.

### Hors périmètre

Rouvrir la justification de T0 ; novelty-check complet ; lancer Q1 (bras aléatoire/prescrit/émergent) ; rouvrir memoire-test (CLOS) ; proposer de nouvelles hypothèses ; dépenses externes.

### Ce que vous avez à faire

1. Relire en une phrase le point de reprise (T0 justifié ; 322 = boucle infinie du générateur sur k=2, 11 mots distincts pour N=256).
2. Corriger le générateur (I2) et SOUMETTRE via soumettre_developpement au plus tard au tour 3 (I5).
3. Si la sonde échoue : corriger et resoumettre au tour suivant (I5).
4. Publier grille, precision_init par point, tokens effectifs, verdict graduée/non graduée (I6).
5. Rédiger le rapport T0 avec la décision de clôture ou de passage à Q1 (jamais lancé ici).

### Contraintes

Quota de développement : tel qu'affiché par la session. Hypothèses : aucune nouvelle sans proposer_hypothese préalable. Régime A. Aucun marqueur de résultat ne s'écrit sans fait du registre.
