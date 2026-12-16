# Mission 321 — PROPOSITION DU LABO (reprise opérateur, correction des deux défauts de la 320 : tâche saturée + baseline mal nommée)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (321)

### Question exacte

> Construire banc-t0/ (décodeur Transformer PyTorch pur, ~0,3-1 M param., dérivé de la config GPT-2-small de nanoGPT mais réécrit, sans récupération réseau), publier une grille non saturée, une vraie baseline aléatoire (jamais une borne de classe majoritaire), la courbe par tâche et le signal de progrès en formule, puis déclarer chaque famille graduée ou non.

### Invariants

I1. JUSTIFICATION DÉJÀ TRANCHÉE, NE PAS REDÉBATTRE. Les missions 316/317/320 ont confirmé le banc T0 justifié. Cette mission EXÉCUTE, elle ne redésigne rien. Ne pas relire lire_archives/lire_prototype/consulter_patrimoine au-delà d'une vérification rapide.

I2. CE QUI EST DÉJÀ RÉSOLU, NE PAS RE-OBJECTER. (a) nanoGPT : décodeur PyTorch pur dérivé de la config GPT-2-small, aucune récupération réseau — résolu en 320. (b) Un développement a déjà été exécuté avec succès techniquement en 320 (expérience 383, succes=1) : la chaîne soumettre_developpement → sandbox → registre fonctionne, ne pas la redouter.

I3. DEUX DÉFAUTS PRÉCIS DE LA MISSION 320 (expérience 383, EXPERIMENT_INVALID) À ÉVITER CETTE FOIS :
(a) TÂCHE SATURÉE. 320 a utilisé la copie de séquence sur L∈{4,8,16} : précision à 100 % sur TOUS les points, aucune courbe observable. Ne pas réutiliser cette tâche à ce budget de paramètres. Utiliser Dyck (parenthèses équilibrées, la profondeur de nesting ou la longueur comme paramètre de difficulté) ou l'arithmétique modulaire (ex. (a+b) mod p, p ou la plage d'opérandes comme paramètre de difficulté — tâche connue pour être difficile à petite échelle, cf. littérature du « grokking »). Choisir UNE de ces deux. GARDE-FOU MÉCANIQUE : si après exécution la précision sature à 100 % OU tombe au niveau du hasard sur TOUS les points de la grille choisie, la grille est mal calibrée — ÉLARGIR la plage de difficulté (valeurs plus extrêmes) et RELANCER l'exécution AVANT de conclure. Ne jamais publier une grille sans aucune variation comme résultat final sans avoir tenté cet élargissement au moins une fois.
(b) BASELINE MAL NOMMÉE. 320 a publié une borne de classe majoritaire sous le nom « baseline_aleatoire ». La vraie baseline aléatoire est la précision mesurée d'une politique SANS AUCUN APPRENTISSAGE : soit le modèle à l'initialisation (poids non entraînés, avant tout pas de gradient), soit un prédicteur qui tire selon la distribution empirique des classes du jeu de test — jamais une borne théorique de classe majoritaire déduite après coup. Nommer exactement ce qui est mesuré ; si le code ne peut produire que la borne de classe majoritaire, la publier sous SON propre nom, pas sous celui de baseline aléatoire.

I4. CONFIGURATION ÉCRITE, PAS UN NOM. n_layer, n_head, n_embd, block_size, vocab et décompte de paramètres calculé par le script et publié dans metrics.json, dans [0,3 ; 1] M.

I5. ORDRE DE LA GRILLE DE DÉCISION (non permutable). (i) publier la grille en nombres (au moins 3 points, au moins 50 exemples par point) ; (ii) mesurer la VRAIE baseline aléatoire (I3b) à chaque point ; (iii) publier la précision à chaque point ; (iv) déclarer la famille GRADUÉE ou NON GRADUÉE sur la courbe mesurée — NON GRADUÉE si saturation persistante même après élargissement (I3a), pas une excuse pour ne pas élargir d'abord.

I6. BUDGET EFFECTIF. Le rapport publie le nombre de tokens/exemples effectivement vus (pas planifié).

I7. ATTESTATION PAR PHASE. Hash du tenseur de données généré ; hash des poids initiaux ; max|Δ| des logits au premier pas entre deux exécutions à même graine.

I8. RÉGIME ET FINALITÉ. Régime A (développement). Critère de clôture : banc-t0/ existe, a été EXÉCUTÉ, la grille n'est pas trivialement saturée (ou l'élargissement a été tenté), la baseline est correctement nommée, le verdict graduée/non graduée est publié. Aucun bras curriculum avant la Porte 1 (Fable 5.2, superviseur).

I9. NUMÉROTATION — NE PAS SE LAISSER DISTRAIRE. Le registre contient déjà des expériences historiques numérotées 320, 321, etc. (compteur indépendant du numéro de MISSION, sans aucun rapport avec le banc T0). Si une telle expérience apparaît en consultant le registre, vérifier son hypothese_id et son contrat avant de la commenter — ne pas la confondre avec le travail de cette mission.

### Hors périmètre

Rouvrir le débat sur la justification de T0 ; relancer un novelty-check complet ; lancer Q1 (bras aléatoire/prescrit/émergent) ; rouvrir memoire-test (CLOS) ; proposer de nouvelles hypothèses ; dépenses externes.

### Ce que vous avez à faire

1. Relire en une phrase le point de reprise (T0 justifié ; 320 a exécuté mais échoué sur deux défauts précis, I3).
2. Choisir Dyck ou arithmétique modulaire (I3a) et écrire le protocole versionné.
3. SOUMETTRE le code via soumettre_developpement au plus tard au tour 3.
4. Vérifier la grille après exécution : si saturée, élargir et relancer AVANT de conclure (I3a).
5. Publier grille, vraie baseline aléatoire (I3b/I5ii), tokens effectifs, verdict graduée/non graduée.
6. Rédiger le rapport T0 avec la décision de clôture ou de passage à Q1 (jamais lancé ici).

### Contraintes

Quota de développement : tel qu'affiché par la session. Hypothèses : aucune nouvelle sans proposer_hypothese préalable. Régime A. Aucun marqueur de résultat ne s'écrit sans fait du registre.
