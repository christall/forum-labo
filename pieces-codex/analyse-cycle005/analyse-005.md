# Forum005 — examen local, 17novembre2026

Session terminée à09:34:31UTC ;32appels dont12échecs,7recherches,coût estimé .0639+.0560=.1199USD. Neuf contributions, pas toutes courtes. HOLD faute de verdict factuel final, pas évaluation scientifique.

## Piste conservée

Estimer une importance par connexion à partir de sa contribution aux réductions d'erreur pendant l'apprentissage, et tester une protection moins coûteuse qu'une matrice de relations entre entrées. Intérêt de témoins permutant l'attribution des facteurs, de la comparaison au déplacement cumulé et d'une évaluation ancienneETnouvelle sous bruit. Aucune expérience de ce type n'a encore été exécutée par le forum.

## Vérification de la source primaire

Lecture locale du texte, section3 équations3–5 : Zenke,Poole,Ganguli2017, Continual Learning Through Synaptic Intelligence, https://proceedings.mlr.press/v70/zenke17a/zenke17a.pdf . La méthode définit un crédit avec le signe opposé au produit gradient de perte × mise à jour, normalise avec déplacement net au carré plus amortissement, et pénalise les changements par rapport aux poids de référence. La modulation multiplicative 1−lambda*importance/max présentée par le forum n'est pas cette méthode : ce serait une variante à nommer et décrire séparément. Lecture ciblée, pas revue exhaustive du domaine ni réplication de l'article.

## Audit de signe réellement exécuté

banc/audit_importance.py et banc/audit-forum005/resultat.json. L=.5||Cx−cible||², gradient=dL/dC,delta=−.05gradient,1000exemples alternés de l'ancien banc. Somme gradient*delta :−.1282051282 sur chacun des deux poids actifs,0ailleurs. Tronquer la partie positive donne0partout et supprimerait toute protection. Si les agents entendent par g une direction de descente, le signe peut être différent : la convention est ambiguë, elle doit être explicitée avant essai. Il serait incorrect de conclure à l'échec de SI en exécutant littéralement ce mélange de définitions.

## Autres problèmes du protocole

- eta passe de.05à.25 sans justification : ce n'est plus le banc inchangé. Le pas affecte la trajectoire et donc la mesure d'importance.
- Un facteur uniforme aléatoire n'a pas automatiquement même moyenne, variance ou distribution que les facteurs appris. Un facteur renouvelé à chaque pas n'est pas équivalent à un facteur fixe permuté.
- Un max global reste un signal global, même sans matrice ; les coûts doivent être déclarés. Le compter ne l'interdit pas. Un témoin calibré a posteriori peut être diagnostique, mais pas présenté comme un mécanisme autonome ou un hyperparamètre choisi sans information supplémentaire.
- La correction du Concepteur vers deux seuils est lue à tort comme un seul seuil par le Critique. Le seuil1e−8 était déjà fixé dans l'essai précédent ; l'appeler post-hoc sans distinction est inexact. Le rang4 sous bruit du canal statistique est un résultat limité du diagnostic, ni expérience complète bruitée ni résultat sans valeur.
- Les bases orthogonales représentent le même problème : un Wilcoxon ne crée pas des réplications indépendantes. Pas de seuils arbitraires11/13, corrélation>.2 ou facteur10 comme critères universels d'utilité.
- Les définitions de marge par poids sont incomplètes ; une sortie n'a pas de décomposition causale unique par poids. Des ablations peuvent être informatives sans constituer une preuve universelle d'importance.
- Retirer la protection pour tester une troisième tâche n'évalue pas ce qu'elle bloque tant qu'elle est active. Avec un pas non nul, un apprentissage fonctionnel n'est pas garanti pour autant.
- Modifier toutes les coordonnées des entrées indépendamment ne conserve pas nécessairement le spectre de leur statistique. Un témoin à spectre conservé exige une transformation appropriée, par exemple conjugaison orthogonale.
- Les invariants sont parfois cités avec un sens qui n'est pas celui écrit dans la mission. Le verdict automatique n'en corrige pas le contenu scientifique.

## Décision

Ne pas exécuter le grand plan « SI-correct » du rapport tel quel. Deux voies expérimentales légitimes à distinguer : réplication ciblée d'une règle publiée après spécification fidèle ; ou nouvelle modulation heuristique locale explicitement nommée comme telle, avec contrôles. Commencer à eta.05, phase1propre, une petite question, puis ajouter le bruit dans l'apprentissage réel et pas seulement dans une statistique externe.

## Prochaine question proposée

Une information par connexion apporte-t-elle une meilleure préservation qu'une simple modulation par activité ou déplacement, à acquisition nouvelle comparable ? Tester un nombre limité de variantes et conserver le compromis complet. En parallèle, garder ouverte l'organisation en petits modules : ne pas laisser les étalons linéaires et les raffinements statistiques absorber indéfiniment la recherche initiale sur les assemblages.

Rapport et audit archivés sur la VM, aucun nouveau forum ni essai de protection par importance lancé lors de cet examen.
