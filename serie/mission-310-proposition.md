# Mission 310 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur une table associative bornée à clés binaires, à budget d'octets compté, la rétention sous requête corrompue est-elle gouvernée par la distance de pile (clés distinctes interposées) ou par la distance de Hamming à la clé stockée la plus proche — et le design les distingue-t-il ?

### Invariants
I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `consulter_patrimoine`, `lire_archives` (SYNTHESE-TECHNIQUE.md, SYNTHESE-BANALISEE.md), `inventaire_experiences`, `lire_prototype(memoire-test)` — v007 est la référence ; ne rien ré-établir depuis zéro.
I2. ANTÉRIORITÉ DÉJÀ ÉTABLIE, À NE PAS RE-DÉMONTRER. Le sens de l'effet « clé corrompue et charge dégradent la récupération » est établi (Finocchi–Grandoni–Italiano 2009 ; Danihelka et al. ICML 2016). La forme « rétention vs distance de pile à capacité fixe » est établie pour LRU (arXiv:1804.01972). La mission NE DOIT PAS re-mesurer ce sens : elle porte sur la **discrimination** entre distance de pile et distance de Hamming, à budget d'octets compté. Un bras « clé exacte » n'est qu'un TÉMOIN DE CÂBLAGE.
I3. ÉTUDE PRÉALABLE OBLIGATOIRE AVANT TOUTE HYPOTHÈSE. (1) Lire au moins une [SOURCE_LUE] et en résumer le contenu en une phrase ; (2) `chercher_web` + `proposer_ressource` sur la question testée — « discrimination distance de pile vs distance de Hamming sous requête corrompue à budget d'octets » — avec verdict écrit (déjà établi / partiellement / ouvert) ; (3) n'exécuter que sur l'aspect NON établi ; si tout est établi, documenter et s'arrêter sans expérience.
I4. DISCRIMINATION PAR CONSTRUCTION (2×2). Le banc croise la distance de pile d ∈ {1, 3, 6, 12, 24} et le nombre de bits retournés b ∈ {0, 2, 4} à capacité fixe C = 12, avec au moins un contraste où **b varie à d fixé** et un où **d varie à b fixé**. Sans ce croisement, les deux variables restent confondues et la mission ne discrimine rien.
I5. TÉMOIN DE CÂBLAGE. Le bras clé exacte (b = 0) doit donner, pour d < C, une rétention proche de 1 et chuter pour d ≥ C (prédiction LRU connue). Si le témoin ne se comporte pas ainsi, le BANC est invalide — pas le résultat.
I6. DÉNOMINATEUR EFFECTIF PLEIN ET PUBLIÉ (R306). Chaque condition adresse ses requêtes à des clés réellement écrites ; n_indices_retention et n_cles_presentes sont publiés et égaux par construction. Un zéro dû à un dénominateur nul est une CONVENTION, jamais une érosion. Décomposer « clés évincées » en jamais écrites / écrites puis évincées / écrites et présentes (R318), sans agréger M ≤ C et M > C (R317).
I7. BUDGET D'OCTETS COMPTÉ ET PUBLIÉ. Chaque condition publie les octets occupés par la table (clés + valeurs + métadonnées) ; une tolérance de b bits qui coûte des bits de clé doit apparaître dans le compteur. Comparer à budget d'octets apparié, jamais à nombre d'items variable.
I8. GRAINE IDENTIFIABLE. Chaque ligne de metrics.json porte une graine explicite et non nulle ; un artefact sans graine interdit toute inférence graine par graine (R267).
I9. ALTERNATIVES FALSIFIANTES ET CRITÈRE DE CLÔTURE, ÉCRITS AVANT EXÉCUTION. (a) Si à b fixé la rétention chute en d et reste plate en b (ou l'inverse), la variable est **identifiée** : rendre le verdict et CLORE le fil. (b) Si rétention = 1{d < C} sur tous les bras, c'est une TAUTOLOGIE DE POLITIQUE LRU : documenter et clore sans expérience supplémentaire. (c) Si les deux variables chutent sans séparation, le design n'a pas discriminé ⇒ EXÉCUTION INVALIDE_METHODOLOGIQUEMENT, le fil est clos, on ne recommence pas une troisième fois. (d) Si la rétention reste 1 pour d < C indépendamment de b, la table est insensible à la corruption sous d < C : fait positif sur le substrat, à publier comme tel.
I10. FORMAT DES RÉSULTATS. Toute affirmation de résultat s'écrit uniquement sous forme marquée (hypothèse confirmée/réfutée, expérience valide/invalide, version évaluée) ; le gate vérifie le fait au registre et rejette un marqueur sans preuve. Une déclaration d'un autre agent se rapporte en clair, sans marqueur.

### Hors périmètre
Créer un second prototype ; modifier v007 ou p002 ; toucher au runner ; re-mesurer le sens de l'effet corruption/charge (déjà établi) ; re-mesurer « budget d'octets vs items » (301/302) ou « lecture exacte vs PPV » (303/304) ; toute dépense externe.

### Ce que vous avez à faire
1. Bilan : lire les synthèses vivantes, l'inventaire et le prototype ; reprendre l'état, ne pas le ré-établir.
2. Étude préalable (I3) : une [SOURCE_LUE] résumée, novelty-check écrit sur la discrimination pile/Hamming, verdict d'antériorité.
3. Construire un banc où la DISTANCE DE PILE et la DISTANCE DE HAMMING sont croisées (I4) : à C = 12, écrire d clés distinctes interposées, requêter une clé cible réellement écrite avec b bits retournés.
4. Vérifier le témoin de câblage (I5) avant toute interprétation.
5. Publier par graine, seed explicite (I8) : rétention par (d, b), n_cles_presentes, n_indices_retention, octets occupés (I7), décomposition I6.
6. Rendre le verdict au format marqué (I10) et appliquer le critère de clôture I9 si l'une de ses branches se réalise.

### Contraintes
Quota de développement : 3 soumissions au plus, corrections techniques plafonnées à 2. Aucune nouvelle hypothèse hors du registre : rattacher le banc à l'hypothèse existante du fil (cycle courant). v007 et p002 ne se modifient pas ; le banc est hors runner. Toute métrique déclarée doit être réellement écrite dans metrics.json (défaut constaté sur six bancs, 291). Ne pas écrire la forme exacte d'une décision d'arrêt de session dans la proposition. Cette mission sert la finalité parce qu'elle transforme un instrument aveugle en une mesure discriminante de la restitution d'une mémoire bornée sous information partielle, et fournit le terme de comparaison manquant pour composer table et composant apprenant.
