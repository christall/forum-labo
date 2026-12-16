# Mission 322 — PROPOSITION DU LABO (reprise opérateur, après le timeout de sonde de la 321 : protocole Dyck dimensionné pour 120 s)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (322)

### Question exacte

> Construire et exécuter banc-t0/ sur Dyck (décodeur Transformer PyTorch pur, ~0,3-1 M param., dérivé de la config GPT-2-small, sans réseau), dans la limite de 120 s par exécution du bac à sable : grille de profondeur non saturée, baseline precision_init, tokens effectifs, verdict graduée ou non graduée.

### Invariants

I1. CONTINUITÉ DE 321 — NE PAS REDÉBATTRE. La justification du banc T0 est tranchée (316/317/320/321). Cette mission EXÉCUTE ; ne pas relire lire_archives/lire_prototype/consulter_patrimoine au-delà d'une vérification rapide, ne pas re-proposer de nouvelle hypothèse ni relancer un novelty-check complet.

I2. CAUSE RÉELLE DE L'ÉCHEC DE LA 321 (diagnostic opérateur, à ne pas reproduire). La sonde d'interface (exécution de contrôle AVANT le plan) a été tuée par TIMEOUT À 120 s — la limite du bac à sable, PAR EXÉCUTION. Le script de 321 entraînait ses 3 points de grille dans UNE seule exécution : ~39 s de boucle d'optimisation par point (k=2 et k=4 terminés ; k=8 interrompu en pleine phase_eval, ~127 s au total). Ce n'était PAS un défaut du protocole ni du code ; la sonde affiche désormais le motif exact (« timeout dépassé (120s) »). BUDGET PAR EXÉCUTION = 120 s (CPU et horloge). DIMENSIONNER POUR FINIR ≤ 90 s : soit réduire n_pas par point (ordre de 150-200 plutôt que 300-400), soit déclarer profondeur ∈ {2,4,8} comme variable CONTRASTÉE (3 exécutions séparées, plan 1+3 ≤ 10, chacune a son propre budget de 120 s) plutôt qu'une boucle interne. Si la sonde signale un timeout, réduire et resoumettre (la sonde échouée ne consomme aucune exécution du plan).

I3. INDICE OPÉRATEUR NON CITABLE (évidence de la sonde 321, pas au registre). k=2 : precision_init ≈ 0,196 → precision_finale 0,732 ; k=4 : 0,202 → 0,643 ; k=8 non évalué (timeout). Ce n'est PAS un résultat : aucun marqueur de résultat n'est posable dessus. La mission doit reproduire cette mesure par une exécution ENREGISTRÉE (expérience au registre) — c'est elle seule qui fera foi.

I4. PROTOCOLE DE 321 (corrigé) — reste la base. Dyck à profondeur bornée k ∈ {2,4,8} ; générateur contraignant profondeur_max == k (échantillonnage par rejet BORNÉ par un nombre max de tirages, taux d'acceptation publié, repli construction par blocs si besoin) ; publier longueur_par_point et profondeur_effective_moyenne par point ; precision_init mesurée AVANT tout pas de gradient, dans la même fonction d'évaluation que precision_finale, par point, sous le nom precision_init (jamais « baseline_aleatoire ») ; la borne de classe majoritaire ne se publie que sous son nom propre ; n_pas écrit en dur et publié ; tokens_vus EFFECTIF ; hash_donnees, hash_poids_init, max|Δ| des logits au premier pas ; phases déclarant les poids dans la phase où le gradient les modifie (pas en phase_init — motif de l'INVALID de 383) ; seuils par point : saturee si min(precision_finale) > 0,95 ; hasard si POUR CHAQUE point precision_finale(point) − precision_init(point) < 0,05 ; sinon variee.

I5. ORDRE ET APPEL RÉEL. Soumettre via soumettre_developpement au plus tard au tour 3. Seul compte un APPEL RÉEL : une soumission annoncée dans le texte sans appel effectif n'existe pas (le compteur de quota ne bouge que sur un appel — la 321 en a annoncé quatre sans effet). Après exécution : lire le résultat du registre (lire_resultats), publier la grille et le verdict graduée/non graduée, puis le rapport T0.

I6. GARDE-FOU DE CALIBRATION. Si après exécution la précision sature (>0,95 partout) ou reste au niveau de precision_init partout, tenter l'élargissement en nombres ({2,4,8} → {4,8,16} ou plus de pas si le temps le permet) AVANT de conclure « NON GRADUÉE » ; une grille sans aucune variation n'est publiée comme résultat final que si l'élargissement a été tenté.

I7. RÉGIME ET FINALITÉ. Régime A (développement). Critère de clôture : banc-t0/ exécuté et enregistré au registre, grille non saturée ou élargissement tenté, baseline correctement nommée, verdict graduée/non graduée publié. Aucun bras curriculum avant la Porte 1 (Fable 5.2, superviseur).

I8. NUMÉROTATION — NE PAS SE LAISSER DISTRAIRE. Le registre porte des expériences historiques numérotées 320, 321, 322, etc. (compteur indépendant du numéro de MISSION, sans rapport avec le banc T0). Vérifier hypothese_id et contrat avant de commenter une expérience homonyme.

### Hors périmètre

Rouvrir la justification de T0 ; novelty-check complet ; lancer Q1 (bras aléatoire/prescrit/émergent) ; rouvrir memoire-test (CLOS) ; proposer de nouvelles hypothèses ; dépenses externes.

### Ce que vous avez à faire

1. Relire en une phrase le point de reprise (T0 justifié ; 321 a échoué sur un timeout de sonde à 120 s, pas sur le protocole).
2. Écrire le protocole Dyck dimensionné pour ≤ 90 s par exécution (I2/I4) et SOUMETTRE via soumettre_developpement au plus tard au tour 3 (I5).
3. Si la sonde signale un timeout : réduire et resoumettre.
4. Publier grille, precision_init par point, tokens effectifs, verdict graduée/non graduée (I6).
5. Rédiger le rapport T0 avec la décision de clôture ou de passage à Q1 (jamais lancé ici).

### Contraintes

Quota de développement : tel qu'affiché par la session. Hypothèses : aucune nouvelle sans proposer_hypothese préalable. Régime A. Aucun marqueur de résultat ne s'écrit sans fait du registre.
