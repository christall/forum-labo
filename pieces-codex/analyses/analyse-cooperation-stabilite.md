# Des mémoires élémentaires à une décision contextuelle

Trois expériences exécutées dans [le protocole de cette étape](banc/protocole-cooperation-stabilite.md) éclairent des questions distinctes. Une borne de stabilité préserve un petit gain du calendrier à deux pas sur la ligne à retard. La mémoire et la réaction, réunies par un terme d’interaction, réussissent une décision que chacune manque seule. Une lecture intégrée classique donne pourtant exactement la même sortie. Une mémoire bistable corrige mieux le bruit diffus dans ce banc, mais peut conserver une erreur provoquée par un choc rare.

## Travaux proches et niveau de preuve

- Les portes multiplicatives et le maintien contrôlé de l’information sont des mécanismes établis. Le registre scalaire de cet essai reçoit le signal d’écriture du concepteur. L’expérience isole la dynamique de maintien sans reproduire l’apprentissage des portes de LSTM. [Hochreiter et Schmidhuber, 1997, résumé et §3.2](https://people.idsia.ch/~juergen/lstm1997-2024head.pdf)
- Un récurrent intégré peut réaliser une décision dépendante du contexte par des dynamiques proches d’attracteurs linéaires. Le présent contraste cherche à isoler l’effet d’une interaction et celui du découpage en composants. [Mante et al., 2013, figures 5–6](https://web.stanford.edu/class/psych209/Readings/ManteEtAl13ContDepCompWithSupp.pdf)
- La récupération d’information par des bassins d’attraction est connue. Notre contraste scalaire reproduit la correction locale du signe et mesure où elle échoue face à des perturbations stochastiques. Il n’évalue pas la capacité associative d’un réseau de Hopfield. [Hopfield, 1982](https://authors.library.caltech.edu/records/w41x7-8bn13)
- L’optimisation apprise sur des familles de tâches a des précédents. Pour notre calendrier scalaire, la question ouverte était de savoir si le gain survivait à une borne commune et à un solveur adapté à la faible dimension. [Andrychowicz et al., 2016, résumé et §2](https://papers.nips.cc/paper_files/paper/2016/file/fb87582825f9d28a8d42c5e5e8b23d-Paper.pdf)

## A — Stabilité de l’apprentissage

L’expérience reprend les 16 tirages, les familles réservées et les représentations apprises du [banc de transfert](analyse-transfert-temporel.md). Pour la perte quadratique moyenne, la hessienne de support vaut H = XᵀX/n. Une mise à jour induit I − ηH sur les écarts entre deux états des poids. Imposer ηλmax(H) ≤ 1,8 empêche leur expansion sur ce support. Cela ne garantit ni la généralisation ni la rétention quand la cible change.

Le pas fixe, le calendrier à deux pas et la régression de crête utilisent 25 candidats chacun sur les mêmes données de développement. Les méthodes bornées appliquent le plafond dès le réglage. Lors de la seconde tâche, la crête pénalise l’écart aux poids de la première tâche. Les deux tâches peuvent exiger des réponses incompatibles de la même tête, qui ne reçoit pas d’identifiant de tâche. L’expérimentateur fournit la frontière de changement.

| Ligne à retard, huit exemples | MSE nouvelle apparentée | MSE nouvelle décalée | MSE ancienne après changement, apparentée |
|---|---:|---:|---:|
| Pas fixe sans borne | 0,255 | 0,254 | 1,248 |
| Calendrier sans borne | 0,218 | 0,218 | 1,610 |
| Pas fixe borné | 0,228 | 0,215 | 1,218 |
| Calendrier borné | 0,205 | 0,201 | 1,488 |
| Crête directe | 0,0041 | 0,0046 | 2,062 |

Le contraste primaire en faveur du calendrier borné apparaît dans **16/16** tirages apparentés et **15/16** décalés. À quatre exemples sur la ligne, le calendrier libre dégradeait la MSE apparentée de 0,715 à 0,810. Avec la borne, l’erreur passe de 0,417 à 0,388 face au pas fixe borné. Les pas étant resélectionnés, ce contraste porte sur la procédure complète. Dans les deux récurrents à huit exemples, le calendrier borné aide légèrement sur la famille apparentée et se dégrade légèrement sur la famille décalée. La crête directe acquiert mieux à huit exemples dans les trois architectures mais expose davantage à l’oubli.

Les trois approches ont quatre poids de lecture et le même nombre d’exemples supervisés. Le plafond utilise une matrice de Gram 4 × 4 et un calcul global de sa plus grande valeur propre. La crête exploite cette matrice et résout un système 4 × 4. Une descente sans plafond peut éviter cette matrice en calculant directement le gradient. Les budgets de supervision et de réglage sont appariés. Les opérations de résolution sont comptabilisées séparément.

## B — Une mémoire change la réponse immédiate

    Premier signal → mémoire à un état → délai inconnu ─┐
    Dernier signal → voie immédiate ─────────────────────┴→ interaction → décision

Le premier signal demande de suivre ou d’inverser le signe du dernier. Chaque bloc contient les quatre combinaisons possibles avec les mêmes perturbations. Tous les bras reçoivent les mêmes moments d’écriture et de lecture. Le contrôle additif et les composants isolés sont exactement orthogonaux à la cible sur ces blocs. Le témoin intégré reçoit les mêmes états internes et combine leurs valeurs par la différence des carrés de leur somme et de leur différence, divisée par quatre. Cette identité donne exactement le produit des deux signaux.

| Condition | Produit ou témoin intégré, maintien | Produit ou témoin intégré, fuite | Composants isolés ou additifs |
|---|---:|---:|---:|
| Délai inédit, 9–32 pas | 96,5 % | 60,6 % | 50 % |
| Même délai, bruit doublé et signal présent réduit de moitié | 82,0 % | 54,8 % | 50 % |
| Même délai, sans bruit | 100 % | 100 % | 50 % |

Les résultats sont des moyennes sur 24 tirages. Sans bruit, la fuite préserve le signe mais rétrécit la sortie, avec une MSE de 0,826. Sous bruit à délai inédit, l’écart quadratique moyen de la mémoire passe de 0,539 à 0,225 avec la fuite, tandis que le signal propre moyen tombe de 1 à 0,063. Pour une mémoire linéaire de gain ρ, le signal décroît comme ρ à la puissance du délai. La variance des innovations passées s’additionne après pondération par les carrés des facteurs de décroissance.

Le test isole la complémentarité et son mécanisme. Le gain sur les composants isolés s’explique par le terme d’interaction. Le témoin intégré réplique ce gain à ressources comparables, ce qui écarte un avantage propre au découpage pour ce calcul. Les deux bras d’interaction ont un état persistant, un gain récurrent imposé, une transition par pas, 512 exemples supervisés et un coefficient ajustable. Le produit est moins coûteux que sa forme quadratique si ces expressions sont évaluées littéralement. La décision est calculée au pas de lecture. Le modèle n’apprend ni quand écrire, ni comment connecter les deux voies. Le témoin intégré est une lecture polynomiale à représentations fournies. Un récurrent entraîné de bout en bout reste un autre contraste.

## A et B — Corriger le bruit ou conserver une erreur

    Maintien : recopie du contexte
    Fuite : diminution progressive du contexte
    Bistabilité : retour vers −1 ou +1 selon le côté du seuil zéro

La dynamique tanh(2x)/tanh(2) a des points fixes en −1, 0 et +1. La dérivée en ±1 vaut environ 0,147, celle en zéro dépasse 1. Un petit écart près des états stables décroît. Un choc qui traverse zéro peut être amplifié vers le mauvais signe. Le contraste complémentaire garde un seul état, tire les délais entre 9 et 64 et utilise les mêmes innovations pour les trois mémoires. Le bras de réécriture inverse explicitement le contexte à l’étape 8, après quoi les perturbations reprennent.

| Perturbation, délai 45–64, sans réécriture | Maintien | Fuite | Bistable |
|---|---:|---:|---:|
| Gaussienne seule | 77,7 % | 50,0 % | 99,97 % |
| Chocs rares seuls | 69,3 % | 62,7 % | 62,6 % |
| Bruit gaussien et chocs | 68,6 % | 50,0 % | 63,0 % |

Avec réécriture, le score mixte à délai long passe de 63,0 % à 65,9 % pour la bistabilité. Une réécriture remet l’erreur accumulée à zéro et raccourcit aussi l’exposition suivante. Le contraste ne sépare pas ces effets. En propre, les trois mémoires retrouvent le nouveau signe. La bistabilité ajoute une tanh et une mise à l’échelle par pas, avec le même stockage et sans supervision supplémentaire. Cette persistance concerne l’activité, sans modification durable des poids.

## Cartographie et conditions pour apprendre à s’organiser

| Structure | Propriété observée et limite |
|---|---|
| Récurrents linéaires et tanh, modulaires ou répartis | Trace temporaire décodable avec dernier stimulus commun. Le couplage est nécessaire au passage de cette trace dans le second groupe. L’avantage modulaire est instable. [Essai de mémoire](analyse-assemblages-memoire.md) |
| Ligne à retard | Stockage direct efficace à fenêtre de lecture connue. Coût en cases et déplacements. |
| Maintien, fuite, attracteur bistable | Compromis entre accumulation du bruit, perte de signal et risque de figer une erreur. |
| Mémoire couplée à la réaction | Décision contextuelle possible en un pas de lecture. Un calcul intégré équivalent réalise la même fonction. |
| Représentation et règle acquises | La représentation se transfère sur des tâches réservées. Le calendrier présente un gain conditionnel, dépassé en acquisition par un solveur direct sur cette tâche. |
| Crédit synaptique | Préservation accrue sur un étalon bruité à huit poids. La robustesse hors de cet étalon reste ouverte. [Essai 006](analyse-006.md) |

La capacité à sélectionner, spécialiser ou réorganiser des composants à partir de l’expérience reste ouverte, comme le raisonnement ou la généralisation compositionnelle. Le test suivant le plus discriminant retirerait le drapeau d’écriture. Le système devrait choisir de conserver, réécrire ou ignorer un événement ambigu avec seulement une cible finale. Les témoins pertinents sont une règle fixe, un petit récurrent intégré entraîné de bout en bout et un bras qui conserve le drapeau. Il faudrait comparer les exemples nécessaires, le calcul, la tenue sur des délais et fréquences de chocs réservés et l’oubli. Un gain après retrait de l’indice justifierait un essai sur l’apprentissage du routage ou des connexions. La coopération minimale établie ici fournit un témoin pour mesurer cette étape.

## Reproduction

Depuis **forum/recherche-ia/banc**, avec Python 3.11 et NumPy 2.4.6.

    python3 stabilite_transfert.py --out /tmp/stabilite-rejeu
    python3 cooperation_temporelle.py --out /tmp/cooperation-rejeu
    python3 memoire_bistable.py --out /tmp/bistabilite-rejeu

Deux lancements ont donné les mêmes fichiers pour chacun des trois contrastes. Les 36 864 mesures historiques sans borne concordent avec l’archive de transfert, avec un écart absolu maximal inférieur à 1,71 × 10⁻¹³. Les assertions vérifient la borne, l’identité des lectures, l’absence de terme cible dans les bras négatifs et les états bistables en régime propre.

| Expérience | Code | Mesures et configuration |
|---|---|---|
| Stabilité et référence directe | [stabilite_transfert.py](banc/stabilite_transfert.py) | [CSV](banc/resultats-stabilite-transfert/mesures.csv) · [Configuration](banc/resultats-stabilite-transfert/configuration.json) |
| Coopération contextuelle | [cooperation_temporelle.py](banc/cooperation_temporelle.py) | [CSV](banc/resultats-cooperation-temporelle/mesures.csv) · [Configuration](banc/resultats-cooperation-temporelle/configuration.json) |
| Bistabilité et chocs | [memoire_bistable.py](banc/memoire_bistable.py) | [CSV](banc/resultats-memoire-bistable/mesures.csv) · [Configuration](banc/resultats-memoire-bistable/configuration.json) |
