# Mission 002 — Choisir une première expérience sur les assemblages neuronaux

## Intention et historique
Horizon : IA capable de raisonner et d'apprendre dans tous les domaines. Recherche fondamentale progressive, sans résultat immédiat attendu. Repartir des unités et interactions, éclairés par les réseaux existants, sans prétendre effacer les connaissances antérieures. L'intuition est d'étudier de petits circuits, leurs assemblages puis assemblages d'assemblages, éventuellement dans des espaces à N DIMENSIONS (et non N niveaux). Ni l'utilité de la hiérarchie ni celle des dimensions supplémentaires ne sont acquises.
Les quatre notions organisation / règle d'apprentissage / mémoire / choix d'expérience sont une grille de lecture, pas quatre composants obligatoires. Aucune architecture n'est choisie.

Cycle 001 : questions utiles mais réponses tronquées, outils surreprésentés et mécanismes non spécifiés. Ne pas reprendre le plan 45 runs ni ses seuils arbitraires. Aucune expérience n'a été exécutée et aucune architecture validée. Les souvenirs de ce cycle sont un historique contestable, pas une base factuelle acquise.

CORRECTIONS PRIORITAIRES SUR LA MÉMOIRE : Mattar & Daw 2018 définissent gain × need, où need est l'occupation future attendue actualisée, PAS l'incertitude. Le papier ne fournit pas directement un mécanisme efficace de recherche des souvenirs : https://www.princeton.edu/~ndaw/md18.pdf . pymdp est une bibliothèque de POMDP discrets, pas une implémentation acquise du réseau neuronal hiérarchique imaginé ; article https://arxiv.org/abs/2201.03904 . MAML ne démontre pas à lui seul un apprentissage continu/local sans oubli. Les étiquettes CLAIM_SUPPORTE de la mémoire ne sont pas une validation indépendante.

## MODÈLE CANONIQUE
### Question exacte
> Quelle première expérience limitée permettrait de comprendre l'effet de l'assemblage de petits circuits neuronaux sur une propriété observable, sans présupposer leur capacité d'apprentissage ?
### Invariants
I1. L'intelligence générale est un horizon ; une réponse dynamique, une mémoire d'état et un apprentissage sont des notions distinctes.
I2. Aucune supériorité de l'assemblage, de la hiérarchie ou d'une dimension supplémentaire n'est supposée.
I3. Tout résultat annoncé distingue observation réellement produite, résultat de la littérature et prédiction non testée.
I4. Les choix de neurone, géométrie, connexions, plasticité et stimuli restent discutables ; les choix de ce cycle ne valent pas choix définitif d'architecture.
I5. Une expérience ne démontre que ce que son dispositif et ses contrôles permettent ; le consensus entre agents ne constitue pas une preuve.
### Hors périmètre
- Construire une architecture complète, lancer des entraînements ou publier.
- Catalogues de logiciels et services d'orchestration.

## Travail demandé
Proposer au plus TROIS petites questions candidates, puis retenir provisoirement une expérience et une alternative justifiée. Candidate suggérée, à contester : quand on connecte deux circuits, leur réponse permet-elle de distinguer deux historiques de stimuli plus longtemps ou différemment qu'avant connexion ? Ce n'est ni une définition universelle de mémoire ni une expérience imposée.
Pour chaque proposition : unité et règle d'évolution explicites (équation ou pseudo-code), état observé, connexions, entrée, durée, remise à zéro, différence manipulée et mesure. Rendre explicite toute lecture entraînée : l'apprentissage du décodeur ne signifie pas apprentissage interne du réseau. Contrôler le nombre d'unités, connexions, gain et budget ; indiquer si l'égalisation est impossible. Distinguer réponse prolongée, sensibilité aux conditions initiales, information sur le passé et changement durable du mécanisme. Une énergie ou activité prolongée seule ne démontre pas une mémoire exploitable.
Définir un résultat nul informatif, un contrôle positif et un contrôle négatif. Tester le protocole lui-même : fuite d'information, précision numérique, effet du décodeur, stabilité et choix des stimuli. Ne pas présenter cinq graines ou p<0,05 comme garanties.
DIMENSIONS : distinguer dimension géométrique de placement, dimension d'état et niveau d'assemblage. Si la géométrie n'affecte aucune interaction, déplacer les coordonnées est un contrôle d'invariance, pas une nouvelle architecture. Déterminer si varier la dimension est pertinent maintenant ou doit rester ouvert. Ne pas multiplier tous les facteurs.

## Appuis documentaires et recherche
Consulter au plus deux sources primaires centrales par agent sur l'ensemble de sa contribution, et donner titre/auteurs/date/URL, section effectivement lue, proposition appuyée et limite. Un abstract n'est pas une lecture intégrale. Signaler une source inaccessible. Aucune revendication de nouveauté après une simple recherche rapide.
Pistes à examiner, sans les choisir comme architectures obligatoires : connectome-based reservoir computing, Suárez et al., Nature Communications 2024, https://doi.org/10.1038/s41467-024-44900-4 (texte non lu ici, référence candidate) ; Ballarin, Grigoryeva, Ortega, Memory of recurrent networks: Do we compute it right?, JMLR 2024, https://arxiv.org/abs/2305.01457 (abstract vérifié localement : biais numériques des mesures de mémoire des ESN linéaires). Ces pistes situent le problème ; le reservoir computing ne doit pas devenir un choix imposé.

## Déroulement et format
Trois tours : 1 questions et antécédents ; 2 mécanismes et objections ; 3 protocole provisoire et désaccords. Chaque réponse : maximum 450 mots, aucune grande table, au plus une question principale par agent. Terminer chaque réponse par FIN_CONTRIBUTION. Garder du temps pour répondre : pas de boucle de recherche d'outils sans contribution. Toute critique doit porter aussi sur les propositions du Critique, qui peut se tromper.
Le Critique, dernier au tour 3, produit un bilan autonome de 600 mots maximum : question retenue / alternative / spécification expérimentale minimale / contrôles et mesures / sources et limites / désaccords / décision suivante. Il peut conclure que le protocole n'est pas encore prêt. Aucun résultat empirique inventé, aucune fausse unanimité.
