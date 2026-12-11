# Analyse locale — cycle 002

Session 20261116-recherche-ia-002, terminée le 16/11/2026 à 16:00:50 UTC. Rapport conservé : rapport-002.md.

## Bilan
Trois tours, neuf contributions avec FIN_CONTRIBUTION ; pas de troncature manifeste. Modèle canonique avec cinq invariants. Coût estimé 0,0983 USD modèles + 0,1040 USD recherches = 0,2023 USD. 47 appels modèles dont 14 en échec, 13 recherches, zéro incident déclaré. FINAL_GATE HOLD faute de verdict factuel final ; ce contrôle procédural ne juge pas la validité mathématique.
Le forum a proposé une expérience sur les réponses temporelles de deux petits réseaux récurrents après une impulsion. Aucune simulation neuronale n'a été exécutée dans ce cycle. Le contrôle algébrique local décrit ci-dessous n'est pas un résultat sur des réseaux aléatoires.

## Ce qui progresse
- Réponses complètes, rôles plus adaptés et hypothèses concrètes.
- Distinction entre dynamique à poids fixes et apprentissage.
- Identification du risque de confondre effet de connexion, filtrage et propriété émergente.
- Géométrie explicitement laissée ouverte : des coordonnées qui ne changent pas les interactions ne constituent pas une manipulation causale.
Ces points sont des progrès de formulation, pas des propriétés nouvelles découvertes.

## Raisons de ne pas exécuter le protocole tel quel
1. Dynamique mal contrôlée. L'équation écrite est x(t+1)=(1-alpha)x(t)+tanh(Wx(t)+b), alpha=0,1. Pour b=0, sa jacobienne en zéro est J=0,9I+W. Le rayon spectral de W inférieur à 1 ne garantit donc pas un état de repos stable. Contre-exemple scalaire calculé : W=0,6 donne J=1,5. Ce contre-exemple réfute la garantie implicite, sans prouver l'instabilité de chaque matrice aléatoire du rapport. Une forme alternative avec alpha devant tanh aurait d'autres propriétés ; la choisir serait une décision de modèle à expliciter, pas une correction silencieuse. Biais b non fixé dans le bilan final et remise à zéro par attente non garantis.
2. Budgets contradictoires. À matrices internes inchangées, ajouter C non nul augmente connexions et norme totale. Il faut réallouer explicitement des connexions ou reconnaître la ressource ajoutée. Norme de Frobenius et rayon spectral ne s'égalisent pas généralement par un seul facteur d'échelle. Le contrôle sans couplage possède une matrice croisée nulle ; lui attribuer un C_rand non nul brouille les conditions.
3. Entrées différentes. Le témoin découplé reçoit une impulsion dans A et B, le réseau couplé dans A seul. L'effet observé mêlerait connexion et stimulation.
4. Contrôle aléatoire incorrectement interprété. Un canal C_t x_A(t), même avec C_t retiré à chaque pas, dépend toujours de l'état de A. Il change simultanément temporalité, variabilité et dynamique du système ; il n'assure pas absence d'information temporelle. Il peut être une condition descriptive supplémentaire, pas un contrôle négatif garanti.
5. Contrôle positif non validé. Un réseau unique 2N ou une boucle de retour ne doit pas nécessairement produire un pic différent ou un temps de relaxation plus long. Un vrai contrôle de l'instrument doit avoir un comportement connu analytiquement ou construit explicitement.
6. Mesures et décisions insuffisantes. FFT de la valeur absolue change le signal (harmoniques et composante continue) ; fenêtre 200–800 non justifiée et potentiellement après extinction. Ajustement exponentiel inadapté à une réponse non décroissante. « Différence <5% de variance » compare sans définition claire des objets et parfois des unités différents. Une absence de différence détectée ne démontre pas l'équivalence.
7. Conclusion trop forte. Ni une différence spectrale ni son absence n'établissent ou n'excluent toute dynamique nouvelle, mémoire ou propriété d'assemblage. L'alternative finale réutilise une mesure déjà incluse, donc ne constitue pas réellement une autre expérience.
8. Le bilan du Critique ignore partiellement les objections, reprend des tables et réintroduit des seuils non justifiés. Son affirmation de satisfaction stricte des invariants n'est pas une validation indépendante.

## Décision locale
Protocole NON PRÊT. Ne pas lancer les 15 graines proposées ni retenir une architecture. Préparer une vérification minimale de l'instrument : une équation explicite à point de repos connu et deux conditions à entrées identiques, dont le comportement attendu peut être calculé. Ensuite seulement comparer des assemblages. Distinguer au départ effet d'ajout d'une connexion et effet de réorganisation à budget égal ; ce sont deux questions différentes.
La mémoire est ici une propriété candidate parmi d'autres, pas un préalable théorique au raisonnement. La géométrie N-dimensionnelle reste au registre des questions ouvertes.

## Prochaine étape proposée
Audit local et minuscule banc de vérification analytique, sans prétention de nouveauté, avant de solliciter à nouveau le forum. D'abord établir que nous mesurons bien la réponse d'un système connu ; ensuite soumettre un protocole corrigé au forum pour contradiction. Pas de nouveau lancement effectué pendant cette analyse.
