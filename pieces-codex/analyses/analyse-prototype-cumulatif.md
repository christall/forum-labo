# Premier prototype d’apprentissage cumulatif

**Oui, dans ce simulateur et pour le coût en interactions.** Un agent apprend les effets de commandes inconnues, les conserve et s’en sert pour résoudre un nouvel objectif composé. Dans 24 mondes compatibles, il valide le premier objectif conjoint en **9,96 tours** en moyenne, contre **23,92** pour la même architecture réinitialisée, échecs comptés au plafond prévu. Il utilise davantage de calcul de planification. Quand les commandes sont remappées, l’avantage en interactions perd sa régularité. L’enseignant simulé, utilisé séparément, n’améliore pas le coût de l’agent cumulatif.

Cette étape s’appuie sur trois diagnostics précédents. Il faut distinguer la disponibilité d’une compétence de son utilisation, vérifier qu’un gain correspond à une action différente, et garder un test où les anciens acquis deviennent peu fiables. [Positionnement scientifique](audit-positionnement-scientifique.md) · [Sondes de compétences](analyse-sondes-competences.md) · [Politiques continues](analyse-politiques-continues.md)

## Architecture et déroulement

    Simulateur : état visible, capteur local, objectif
                           │
                           ▼
    Observation ─→ mémoire des effets constatés → recherche de chemin
           ▲                   ▲                         │
           │                   │                         ▼
         effet réel ───────────┘               commande choisie
           │
           └── validation demandée → un tour d’attente → verdict externe

    Aide facultative : requête typée → enseignant → exemple contrefactuel
                                     coût 4       → même voie de mémoire

Le panneau comporte deux cadrans à cinq positions et un verrou binaire. Six commandes sans signification lisible déplacent les cadrans ou agissent sur le verrou. La permutation des commandes et les directions possibles à chaque position sont cachées. Tous les agents voient les positions courantes, le capteur local d’armement et les mêmes coordonnées cibles. Ils n’observent pas la fonction de transition ni l’armement aux positions non visitées. Le verrou ne répond qu’aux coordonnées d’armement. Un mouvement a un effet observable, mais le succès de la tâche n’est délivré qu’un tour après la demande de validation. Cela donne un contrôle interactif à dynamique cachée et jugement différé, avec état courant lisible.

| Partie | Fournie par conception | Acquise pendant les interactions |
|---|---|---|
| Observation | Trois coordonnées, capteur d’armement, but, protocole de validation | Quelles positions déjà visitées arment le verrou |
| Modèle | Mémoire organisée par coordonnée et commande, avec conditionnement du verrou sur le capteur | Effet de chaque commande à un état local, y compris les effets nuls |
| Planification | Recherche en largeur, égalité avec le but, préférence fixe pour les essais qui réduisent l’incertitude et approchent le but | Les chemins changent parce que les transitions deviennent connues. L’agent n’apprend pas la règle de planification elle-même |
| Réutilisation | Conserver ou effacer le modèle aux frontières expérimentales, comme intervention de comparaison | Réemployer les transitions A/B dans un nouveau chemin, puis enregistrer les effets du verrou lorsqu’ils sont découverts |
| Assistance | Calendrier facultatif et exemple fourni par une interface typée | La même mémoire peut enregistrer l’exemple reçu, puis planifier à partir de lui |

Le modèle ne reçoit aucun identifiant de phase, aucune suite de commandes correcte et aucune règle de génération. Les objectifs structurent le curriculum, ce qui est une information assumée. La factorisation donne un biais utile : le modèle peut réutiliser un effet local horizontal avec une coordonnée verticale qu’il n’avait jamais associée à cet effet. Le témoin joint mémorise l’état entier et emploie le même planificateur. Les deux modèles apprennent par observation directe des transitions, et non par maximisation du seul signal terminal. Ils n’utilisent ni rétropropagation ni modèle de langage.

## Acquisition et conservation

Sur chacun des 24 panneaux réservés, la phase A entraîne huit objectifs sur un cadran, puis B entraîne huit objectifs sur l’autre. On teste des couples départ–but exclus de la formation. Les sondes figent la mémoire persistante mais autorisent de nouvelles commandes et une mémoire temporaire d’essais pendant l’épisode. Les moyennes incorporent l’échec comme 37 tours, pour un horizon réel de 36.

| Modèle factorisé sondé, sans aide et sans apprentissage persistant | A, réussite / tours plafonnés | B, réussite / tours plafonnés |
|---|---:|---:|
| Vierge | 140/144 · 13,89 | 132/144 · 15,70 |
| Après A | 143/144 · 4,60 | 144/144 · 4,88 |
| Après B | 144/144 · 4,15 | 144/144 · 4,28 |

Un agent vierge peut souvent réussir en essayant des commandes. **L’acquisition se lit donc surtout dans le coût** et dans les transitions stockées. Pendant la phase A, l’exploration apprend déjà des effets utiles au second cadran. B complète cet acquis, avec un effet plus modeste. La moyenne des transitions non triviales du second cadran correctement stockées passe de **6,75 à 7,83 sur dix** après B. Son coût diminue sur 15 panneaux, reste égal sur 7, augmente sur 2, et A ne se dégrade sur aucun panneau. Ce curriculum ne crée donc pas deux compétences isolées. Il montre un enrichissement progressif d’un répertoire de transitions.

## Apprentissage cumulatif sur le premier objectif conjoint

Pour C, les deux cadrans doivent atteindre ensemble les coordonnées d’armement, puis le verrou doit s’ouvrir. Le sens des commandes du verrou est tiré à nouveau au hasard, indépendamment du tirage de préparation. Dans le test compatible, les mouvements de cadran restent stables. Dans le test remappé, les commandes sont permutées sans annonce. Les cinq départs C de chaque panneau sont distincts. Les branches avec et sans mémoire de préparation reçoivent le même objectif, le même départ, les mêmes observations légales et les mêmes budgets d’interactions et d’aide pendant C.

| Premier C compatible | Réussites sur 24 | Tours plafonnés | Prévisions de transition |
|---|---:|---:|---:|
| Factorisé, mémoire A/B | **24** | **9,96** | 1 069 |
| Factorisé, seuls effets de cadran conservés | 24 | 10,67 | 1 229 |
| Factorisé, remis à zéro | 22 | 23,92 | 642 |
| Tabulaire joint, mémoire A/B | 20 | 19,58 | 1 637 |
| Tabulaire joint, remis à zéro | 9 | 30,96 | 577 |
| Commandes aléatoires avec validation à l’objectif | 2 | 36,42 | 0 |

Le contraste primaire satisfait le critère prévu. Le transfert économise **13,96 tours en moyenne** dans les 24 paires, de 2 à 31 selon le panneau. Conserver seulement les effets de cadran retrouve l’essentiel du gain. Le modèle tabulaire joint bénéficie aussi de sa mémoire. La combinaison locale apporte un gain supplémentaire dans cette géométrie, où beaucoup d’effets se recombinent effectivement.

C laisse encore une marge d’apprentissage. Un diagnostic secondaire exécute un chemin complet construit depuis le modèle gelé, sans nouvel essai si le modèle ne sait pas produire un chemin. Après B, **quatre** modèles proposent un chemin complet et **un seul** est correct dans C. La sonde figée avec ses essais autorisés réussit dans **21/24** mondes en 13,50 tours plafonnés. Le cumulatif qui peut mettre à jour son modèle pendant C réussit dans **24/24** mondes en 9,96 tours. Cela sépare réemploi immédiat, exploration pendant l’épisode et mise à jour persistante. Le gain entre les deux architectures factorisées ne démontre pas qu’un nouveau module ou une stratégie de gestion des ressources a été appris.

À la cinquième tâche C, tous les modèles apprenants réussissent les 24 panneaux compatibles. Le factorisé réinitialisé a donc largement rattrapé le cumulatif, avec 7,38 contre 7,04 tours. Dans le test remappé, la mémoire n’aide que sur **10** panneaux, est neutre sur **4** et nuit sur **10**. Elle donne même moins de réussites au premier C (19 contre 20), malgré une moyenne plafonnée légèrement favorable (26,04 contre 28,29). Réutiliser une carte incohérente a un coût qui peut masquer le bénéfice d’un bon modèle.

## Aide, calcul et coût total

La comparaison assistée met le fournisseur simulé derrière un protocole Python. Il renvoie la transition d’une commande choisie par l’agent et facture quatre unités. Il ne sélectionne aucune commande et son retour ne modifie pas le panneau. Deux créneaux sont fixés au premier C. L’agent ne décide pas encore quand demander. L’aide et les actions physiques sont enregistrées séparément.

| Premier C compatible | Réussites sur 24 | Appels moyens | Tours plafonnés | Coût total observé, tours réels + aide |
|---|---:|---:|---:|---:|
| Cumulatif sans aide | 24 | 0 | 9,96 | 9,96 |
| Cumulatif avec aide | 24 | 1,92 | 10,58 | 18,25 |
| Réinitialisé sans aide | 22 | 0 | 23,92 | 23,83 |
| Réinitialisé avec aide | 23 | 2,00 | 25,83 | 33,79 |

Le plafond est identique dans les deux bras assistés. Le nombre réel diffère parce que certains épisodes finissent avant le second créneau. Cette stratégie de demande ne réduit ni les tours moyens ni le coût global. Une prévision peut simplement anticiper un essai qui aurait fourni le même exemple utile. Les journaux rendent l’intervention et son coût inspectables. Le test principal reste entièrement sans aide.

La factorisation partage un **biais structurel**, pas un budget de calcul strictement identique. Chaque prévision factorisée accède à trois entrées de table, contre une dans le modèle joint. La recherche se déroule sur au plus 50 états et six actions par état développé. Après B, la mémoire factorisée a en moyenne 59,3 entrées de transition, plus les observations d’armement. Sa représentation JSON compacte occupe environ 1,37 kB, contre 1,44 kB pour le modèle joint. Ces tailles excluent les objets Python et les journaux d’audit. Le résultat en interactions ne se convertit pas en gain de calcul : 1 069 contre 642 prévisions au premier C pour le contraste primaire. Il ne constitue pas non plus une économie globale depuis zéro. A et B ont coûté 86,8 tours de préparation par panneau en moyenne, et l’économie plafonnée cumulée sur les cinq C est de 16,3 tours. La réutilisation devient intéressante quand A/B étaient elles-mêmes des tâches utiles ou quand le répertoire sert assez souvent ensuite.

## Limites et contrôle de l’illusion de progrès

- L’environnement est petit, déterministe, discret et construit avec des effets locaux compatibles avec le modèle factorisé. Les graines de test partagent ce générateur. Aucun avantage général sur les environnements à bruit d’observation ou à effets non factorisables n’est établi.
- Le contrôle remis à zéro attribue le gain à la mémoire A/B dans cette architecture. L’ablation des effets de verrou et du capteur attribue l’essentiel du gain aux effets de cadran. Le remappage teste le prix d’une incompatibilité. Les transitions et récompenses sont vérifiées contre le simulateur, avec une reconstruction séparée dans le script d’audit.
- Les buts et les épisodes sont définis de l’extérieur. L’agent apprend un modèle du panneau. Le curriculum, le besoin d’un nouveau module, la décision d’aider, la modification de la topologie et la règle d’apprentissage restent hors de ce résultat.

## Feuille de route

1. **Détecter la compatibilité avant de transférer.** Tester si quelques actions de diagnostic évitent de charger une carte périmée. Apparier leur coût avec le redémarrage et mesurer les faux rejets d’une carte encore utile.
2. **Apprendre quand demander un exemple.** Faire varier le prix, le taux d’erreurs et le délai des réponses. Comparer une règle fixe, une stratégie apprise à coût égal et un témoin informé. Mesurer le bénéfice après retrait de l’enseignant, ainsi que l’effet de ses erreurs.
3. **Ajouter un adaptateur de source externe.** Le contrat injecté accepte aujourd’hui une demande typée et renvoie un exemple vérifiable. Une suite peut accepter un indice, une référence de documentation ou une procédure proposée sous un schéma validé. Un adaptateur LLM ou Internet aurait son propre budget et journal, et ses propositions seraient confirmées par un test local avant d’entrer dans la mémoire. Cette étape réclame une autorisation de connexion et de dépense distincte.
4. **Introduire une observation multimodale.** Conserver le panneau comme étalon, remplacer les positions affichées par des images ou des relevés bruités, et mesurer séparément perception, estimation d’état, transfert et décision. Des sources physiques viendraient après validation du simulateur et de leurs coûts.

## Jouer, rejouer et inspecter

Python 3.11 ou ultérieur, bibliothèque standard seulement. Depuis **forum/recherche-ia/prototype_cumulatif**.

    python3 jouer.py
    python3 jouer.py --seed 24000 --etape C --agent --memoire resultats/memoires.json

Le premier lance une partie au clavier. Le second restaure les acquis A/B du panneau choisi et laisse l’agent apprendre pendant C. Les commandes sont `a` à `f`, `valider`, puis `attendre` pour obtenir le verdict. La cible affiche `None` pour une coordonnée libre.

    python3 experimenter.py --out /tmp/rejeu-cumulatif
    python3 audit.py --source /tmp/rejeu-cumulatif --out /tmp/rejeu-cumulatif/audit-connaissances.csv
    diff -rq resultats /tmp/rejeu-cumulatif

L’audit reconstruit les **3 216 trajectoires**, vérifie les récompenses retardées et les coûts d’aide, contrôle les empreintes et recalcule la couverture des transitions. Des exécutions identiques produisent les mêmes fichiers. Les 24 graines représentent les répétitions expérimentales.

- [Protocole et critères](/workspace/forum/recherche-ia/prototype_cumulatif/protocole.md) · [Simulateur et interface d’aide](/workspace/forum/recherche-ia/prototype_cumulatif/panneau.py) · [Agent](/workspace/forum/recherche-ia/prototype_cumulatif/agent.py)
- [Mesures](/workspace/forum/recherche-ia/prototype_cumulatif/resultats/mesures.csv) · [Trajectoires](/workspace/forum/recherche-ia/prototype_cumulatif/resultats/trajectoires.jsonl.gz) · [Mémoires restaurables](/workspace/forum/recherche-ia/prototype_cumulatif/resultats/memoires.json) · [Configuration](/workspace/forum/recherche-ia/prototype_cumulatif/resultats/configuration.json) · [Audit des connaissances](/workspace/forum/recherche-ia/prototype_cumulatif/resultats/audit-connaissances.csv)
