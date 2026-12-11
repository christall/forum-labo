# Mission 007-B — Assemblages récurrents et transfert d’une règle d’apprentissage

## MODÈLE CANONIQUE

### Question exacte

> Une organisation en petits assemblages récurrents peut-elle fournir un signal temporel exploitable et mieux transférer une règle d’adaptation à des tâches séquentielles inédites ?

### Invariants

I1. Contrôler la mémoire du dernier stimulus et distinguer réponse transitoire, apprentissage de tâche et apprentissage d’une règle.
I2. Comparer à nombre d’unités, budget de connexions, lecture, données et possibilités de réglage comparables. Déclarer les écarts résiduels.
I3. La famille de transfert est tenue hors entraînement et sélection. Publier les résultats avec une règle figée et mesurer séparément toute adaptation de la règle après transfert.
I4. Évaluer l’acquisition, la rétention et le coût à chaque étape. Une différence d’état interne seule ne démontre aucun gain de tâche.
I5. Rendre visibles les informations fournies par le concepteur, dont les indices de tâche, cibles, entrées et signaux de plasticité.

### Hors périmètre

Conclusion de méta-apprentissage sur la seule base d’une succession de tâches, revendication de nouveauté mécanistique à partir d’un meilleur hyperparamètre.

## Travail confié au laboratoire

1. Repartir de `banc/sequences.py`, `banc/analyser_sonde.py` et `banc/bilan-sequences-001.md`. Sur séquences appariées qui se terminent par le même stimulus, comparer deux petits assemblages faiblement couplés à un récurrent de même taille et de même budget de connexions. Ajouter suppression du couplage et permutation de ses destinations, avec degré ou nombre d’arêtes contrôlé. Contrôler les régimes dynamiques, les entrées, l’état initial et la lecture. Rejouer le cas linéaire où le contraste de non-additivité est nul. Sur tâche explicite de discrimination temporelle, mesurer erreur tenue à part, effet du délai, persistance, activité spontanée et sensibilité à une perturbation. Documenter les raccourcis disponibles pour la lecture.
2. Définir une règle de plasticité avec états, signaux et paramètres explicites. Apprendre ses paramètres sur des épisodes de développement, avec une référence à règle fixe réglée sur les mêmes épisodes. Comparer aussi état de représentation transféré versus réinitialisé, règle apprise versus fixe, pour isoler la source d’un gain. Évaluer les mêmes budgets d’adaptation sur une famille réservée avec ordres et associations inédits, en contrôlant les indices de tâche.
3. Évaluer des versions successives de la règle sur des épisodes de contrôle indépendants afin de tester un gain progressif. Réserver le test final à la comparaison fixée à l’avance. Une règle évaluée figée teste le transfert. Une adaptation continue de la règle exige une expérience distincte, à supervision et calcul équivalents, avec mesure d’oubli des familles précédentes.
4. Le premier livrable est le pilote d’organisation, même si le contraste est nul. Préparer le plan de transfert en parallèle et justifier le choix du signal à apprendre. Livrer les trajectoires ou mesures par épisode, les contrôles et ablations, l’empreinte du code et les résultats négatifs.
