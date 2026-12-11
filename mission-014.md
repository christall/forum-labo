# Mission 014 — Première qualification scientifique autonome complète : exécuter et conclure l'expérience 65/68

## MODÈLE CANONIQUE

### Question exacte

> Une mémoire externe clé-valeur, écrite après la phase 1, gelée, lue par noyau gaussien et fusionnée avec la sortie du réseau, réduit-elle l'oubli des connaissances anciennes (old_mse) après l'apprentissage de nouvelles connaissances interférentes, par rapport à des témoins appariés ? Et ce gain décroît-il quand le taux de recouvrement augmente ?

### Invariants

I1. Tout chiffre cité provient des fichiers de preuve produits par l'exécution (metrics.json, _labo_evidence.jsonl, sorties), jamais d'une estimation de mémoire ni d'un chiffre cité par un autre agent sans fichier.

I2. Un désaccord sur un fait vérifiable est tranché par une PREUVE (retour exact d'un outil, fichier produit, question factuelle), jamais par le nombre d'agents favorables à une explication. L'explication contredite par la preuve est écartée, pas amendée.

I3. Les deux phases d'apprentissage sont réellement exécutées : les poids changent en phase 1 ET en phase 2 (attesté par _labo).

I4. La table mémoire est une structure distincte des poids, construite sur les exemples anciens, gelée avant la phase 2, avec contenu, coût et règle de lecture documentés.

I5. Les cinq témoins appariés indispensables sont exécutés dans la même passe (mêmes graines, mêmes données, mêmes budgets).

I6. Le paramètre a influence réellement la génération ou le mécanisme (lu par argparse et utilisé dans le calcul, attesté).

I7. Aucune nouvelle hypothèse ce cycle : un seul objectif — exécuter correctement et interpréter l'expérience déjà choisie (65/68). Les corrections portent sur le protocole, jamais sur un nouveau sujet.

I8. Une exécution exit 0 n'est qu'un succès technique ; seules les expériences EXPERIMENT_VALID étayent une conclusion.

### Hors périmètre

Nouveaux agents permanents, votes entre agents, nouvelles hypothèses, exploration de nouveaux sujets, modification du thème recherche-ia, dépenses externes non autorisées.

## Ce cycle : conduire l'expérience 65/68 de bout en bout

Les hypothèses **65 et 68** (registre, cycle 12) sont les formulations de référence : réseau linéaire 4→2, deux tâches associatives successives (cues anciens, cues nouveaux), mémoire clé→valeur écrite après la phase 1 et gelée, lue par noyau gaussien de largeur σ_mem, fusionnée par λ, gain mesuré en old_mse contre témoins, décroissance attendue en recouvrement a. Leurs critères de réfutation sont explicites : gain identique pour table vraie et table permutée, ou plat en a → réfutée. La question est encore OUVERTE — les expériences 63/67 sont EXPERIMENT_INVALID.

### Procédure de désaccord factuel (obligatoire)

Quand deux agents (ou plus) sont en désaccord sur un fait vérifiable : (1) identifier le fait contesté ; (2) déterminer l'observation discriminante ; (3) examiner le retour de code/outil ou lancer le test minimal — pour l'interface : `verifier_fait_interface` ; pour les scripts banc/ : `decrire_experience` ; (4) enregistrer le résultat (citez le retour EXACT dans votre contribution) ; (5) écarter l'explication contredite ; (6) reprendre la mission. Ne pas prolonger le débat après la preuve, ne pas voter.

### Anti-dispersion

Interdit ce cycle : `proposer_hypothese`, exploration de nouveaux sujets, nouvelles architectures. Un seul objectif : exécuter correctement et interpréter l'expérience déjà choisie. Les corrections de protocole de 65/68 sont autorisées et tracées.

### L'expérience exigée

1. **Phase 1** : apprentissage RÉEL sur les observations anciennes — les poids doivent changer (attesté).
2. **Mémoire** : table clé→valeur distincte des poids, écrite après la phase 1, gelée ; documenter son contenu, son coût et sa règle de lecture.
3. **Phase 2** : apprentissage RÉEL sur les observations nouvelles interférentes, mémoire gelée.
4. **Phase 3 — évaluation** : rétention des anciennes, acquisition des nouvelles, coût mémoire, coût param, coût exécution. Toutes les métriques proviennent des véritables résultats du programme (fichiers), aucune n'est estimée.
5. **Paramètre a** : doit influencer réellement la génération ou le mécanisme (lu et utilisé dans le code).
6. **Cinq témoins appariés indispensables**, même passe, mêmes graines, mêmes données : (a) sans mémoire externe (λ=0) ; (b) vraie mémoire des anciens exemples (condition principale) ; (c) table à contenu permuté de même taille ; (d) mémoire non sélective (σ_mem=1e6 ou ∞) ; (e) mémoire construite sur les exemples nouveaux.
7. **Avant de lancer** : ne supposez pas qu'une prédiction est vraie parce qu'elle figure dans le protocole — si elle est fausse ou mal construite, documentez-le AVANT l'expérience.

### Liste de pré-validation (à vérifier AVANT toute soumission)

1. Deux phases d'apprentissage réelles sont codées ; 2. les poids changent en phase 1 (et en phase 2) ; 3. séparation anciennes/nouvelles tenue à part ; 4. la table est construite et son contenu documenté ; 5. la table est gelée avant la phase 2 ; 6. a est lu par argparse et utilisé ; 7. les cinq témoins sont exécutés dans la même passe ; 8. les métriques sont mesurées au bon moment ; 9. le script démarre sans argument (chaque --x a un default — le contrôle préalable refuse sinon) ; 10. les artefacts de preuve sont écrits (metrics.json, _labo_evidence.jsonl). Un test vert ne suffit pas : il doit vérifier une propriété pertinente pour l'hypothèse.

### Exploitation des résultats

Citez les chemins de fichiers et les valeurs lues dedans. Ne citez jamais un chiffre qui ne figure pas dans un fichier de preuve. Si une exécution échoue, lisez la raison exacte retournée par l'outil et corrigez la cause — ne la devinez pas.

### Reprise bornée en cas d'échec technique

Un bug qui empêche d'exécuter le protocole INITIAL peut être corrigé dans le cadre d'une reprise bornée : au plus **3 soumissions** au total, au plus **2 corrections techniques** (chacune documentée : cause, correction, trace). Modifier l'hypothèse ou les paramètres pour obtenir un résultat favorable est une nouvelle étape exploratoire — interdite ce cycle. Le budget est plafonné par la configuration.

### Défauts déjà commis sur cette question, à ne pas reproduire

Absence de seconde phase ; mélange prématuré des données ; poids jamais entraînés ; paramètre expérimental inutilisé ; témoin nommé mais non exécuté ; métrique mesurée avant l'intervention ; résultat annoncé sans fichier de preuve ; conclusion positive malgré l'absence de contraste ; faux diagnostic « il faut mettre le script dans banc/ » (le code soumis s'exécute UNE fois depuis son dossier de développement, jamais depuis banc/).

### Validité à deux niveaux

Une exécution qui se termine (exit 0) n'est qu'un succès technique. Pour qu'une conclusion s'appuie dessus, l'expérience doit être EXPERIMENT_VALID (vérification mécanique du contrat). Ne citez comme résultat que des expériences EXPERIMENT_VALID — sinon le gate rejettera le rapport.

### Décision finale

En fin de cycle, tranchez la question avec les données réellement produites : le contraste est-il réel ? Le critère de réfutation de 65/68 est-il atteint ? Décidez de poursuivre ou d'abandonner la piste, avec la raison. Un résultat négatif correctement établi est une réussite de cette qualification. Le gate final, le registre et les enseignements méthodologiques s'appliquent normalement — rien n'est assoupli pour ce cycle.
