# Préserver une compétence et savoir quand la réutiliser

Une banque a conservé deux politiques d’écriture incompatibles et accéléré leur réutilisation. Le principal coût au retour vient du temps nécessaire pour choisir le bon emplacement. Sur un troisième régime, la préservation ne suffit plus. La banque se trompe davantage qu’une politique continuellement adaptée. À données et calcul appariés, retarder le rejeu ne donne aucun avantage général. Dans un banc distinct, une représentation partagée transfère mieux entre repères quand un indice d’orientation fiable est disponible.

    Observations → politique A ou B → mémoire scalaire → décision
                     ↑                                  │
    Indice imparfait + scores issus des retours retardés ┘

    Rejeu alterné : actif, ancien, actif, ancien, actif, ancien, actif, ancien
    Rejeu différé : actif, actif, actif, actif, ancien, ancien, ancien, ancien

## Positionnement

- Préserver des paramètres selon leur importance est établi. La pénalité de ce banc est pondérée par le crédit de descente accumulé pendant la préparation, sans normalisation par le déplacement net et sans nouveaux ancrages. C’est un témoin inspiré de ces méthodes, distinct de Synaptic Intelligence ou d’EWC. [Zenke et al., 2017](https://proceedings.mlr.press/v70/zenke17a.html) · [Kirkpatrick et al., 2017](https://doi.org/10.1073/PNAS.1611835114)
- Le rejeu d’expériences anciennes pour préserver des acquis est connu. Notre contraste change l’ordre des mises à jour à contenu identique, et ne teste ni la sélection des exemples ni l’hypothèse biologique du sommeil. [Rolnick et al., 2019](https://proceedings.neurips.cc/paper/2019/hash/fa7cdfad1a5aaf8370ebeda47a1ff1c3-Abstract.html) · [McClelland et al., 1995](https://web.stanford.edu/~jlmcc/papers/McCMcNaughtonOReilly95.pdf)
- Les experts en compétition et l’usage de symétries pour partager des paramètres sont des précédents. Les expériences séparent ici la qualité des politiques conservées de la qualité de leur choix après un changement, puis évaluent une compensation d’angle sur des transformations réservées. [Jacobs et al., 1991, §1](https://www.cs.toronto.edu/~hinton/absps/jjnh91.pdf) · [Cohen et Welling, 2016, §4](https://proceedings.mlr.press/v48/cohenc16.html)

## B — Un flux qui revient vers d’anciennes compétences

Le [protocole fixé avant calcul](banc/protocole-politiques-continues.md) reprend le [banc de pertinence](analyse-pertinence-adaptation.md). Le même signal indique des écritures opposées dans les régimes A et B. Sans l’indice auxiliaire ni le retour, leurs observations ont exactement la même distribution. Le flux A–B–A–B–C–A–B enchaîne sept blocs non annoncés. C est inédit lors de son apparition. Il rend les écritures rares et les indices plus faibles. Chaque bloc présente 80 lots de 48 séquences de 32 événements. Chaque lot peut fournir un indice scalaire bruité et chaque séquence une cible terminale. Le retour d’un lot est utilisé après la prédiction du lot suivant. Les huit graines sont appariées entre méthodes.

Toutes les méthodes partent d’une politique préparée sur 24 lots d’A, à partir de la solution bayésienne nominale. On teste l’acquisition de B et la préservation d’A, avec un démarrage informé qui ne s’étend pas à B. La méthode protégée ajoute une pénalité à l’écart au point de départ. Le crédit vaut la somme de −gradient × mise à jour pendant la préparation et est normalisé par son maximum. La politique conditionnée transforme l’indice par une tanh et module ses deux coefficients avec deux coefficients supplémentaires. Elle a autant de coefficients prédictifs que la banque pleine.

La banque **réserve et gèle A par conception**. Elle ouvre un second emplacement après un excès d’erreur lissée. Cette allocation survient dans les huit graines, entre les lots 81 et 84 du flux compté depuis zéro. Le second emplacement démarre à zéro et reçoit douze retours avant que l’affectation des apprentissages devienne compétitive. Les deux emplacements sont alors évalués sur les retours. Le meilleur sur le lot dont la cible est arrivée détermine l’affectation de sa mise à jour, sous réserve du gel du premier. La prédiction en temps réel, elle, s’appuie sur les scores lissés précédents et, dans la variante avec indice, sur la proximité de l’indice courant aux centres des emplacements. Le premier centre nominal −0,65 est fourni dans cette variante et les centres suivants sont mis à jour avec les affectations. Le seuil, le plafond de deux emplacements, le gel et la règle de sélection sont fournis. Les coefficients de B, les scores et l’affectation des observations ne le sont pas.

### Retour et sélection

MSE sur les cinq premiers lots des blocs de retour, puis sur les vingt derniers lots du bloc inédit C. Les scores sont des moyennes sur les huit graines.

| Méthode | Retour A2 | Retour B2 | Retour A3 | Retour B3 | C en fin de bloc |
|---|---:|---:|---:|---:|---:|
| Adaptation naïve | 1,496 | 1,105 | 0,786 | 1,104 | **0,913** |
| Protection de l’ancrage | 1,070 | 1,098 | 0,679 | 1,101 | 0,952 |
| Rejeu alterné | 0,854 | 1,096 | 0,675 | 1,104 | 0,959 |
| Rejeu différé | 0,859 | 1,100 | 0,675 | 1,107 | 0,961 |
| Politique conditionnée par l’indice | 1,487 | 1,092 | 0,792 | 1,091 | 0,918 |
| Banque sans indice | 1,083 | 0,764 | **0,638** | 0,735 | 1,082 |
| Banque avec indice | 1,066 | **0,673** | **0,638** | **0,672** | 1,082 |

Le contraste primaire est positif. La banque avec indice bat le naïf sur les **huit tirages à chaque retour**. Elle ne se réadapte pas instantanément. Sur A2 et B2, elle sélectionne le bon emplacement dans seulement 47,5 % et 52,5 % des cinq premiers lots, respectivement. Après coup, le meilleur emplacement disponible sur les mêmes lots donne une MSE de **0,621 sur A2** et **0,251 sur B2**, contre **1,066 et 0,673** pour le choix effectivement réalisé. Ces minima utilisent la cible du lot et ne sont qu’un diagnostic optimiste. L’indice imparfait réduit le coût moyen du retour à B, mais n’améliore pas toutes les graines. Sans indice, ce sont les retours retardés qui permettent la sélection. La politique conditionnée constitue un témoin à quatre coefficients, mais ne dispose pas du coût persistant de routage ni de l’ancrage gelé de la banque. Sa contre-performance n’écarte pas des systèmes intégrés disposant d’un état de contexte plus riche.

### Rétention, acquisition et capacité

Sondes indépendantes prises à la fin du premier bloc B. Pour la banque, on rapporte le meilleur emplacement pour chacune des lois, avec le bénéfice de connaître la loi au moment du diagnostic.

| Méthode | Ancienne loi A | Nouvelle loi B |
|---|---:|---:|
| Adaptation naïve | 1,490 | 0,264 |
| Protection de l’ancrage | 1,171 | 0,414 |
| Rejeu alterné | 0,907 | 0,522 |
| Rejeu différé | 0,901 | 0,531 |
| Banque avec indice, meilleur emplacement | **0,614** | 0,264 |

La pénalité et le rejeu réduisent l’oubli mais freinent l’acquisition de B dans une seule politique. La banque conserve A par gel, tout en assimilant B dans l’espace disponible. Après C, les sondes de banque sont encore à 0,614 pour A et 0,268 pour B, mais sa sonde C reste à 1,060. Le naïf descend à 0,903 sur cette même sonde C et se dégrade sur A et B. Le filtre informé de C atteint 0,896 sur les sondes. La faiblesse de la banque en C subsiste donc même avec le meilleur emplacement donné. Elle ne se réduit pas à une erreur de routage. Le plafond et le gel protègent des compétences précises mais laissent peu de latitude pour une troisième. L’expérience mesure une allocation de capacité fixée à l’avance, sans création d’un nouveau type de mémoire.

### Ressources

Un état scalaire par séquence au moment de la décision. Deux coefficients pour les politiques uniques, quatre pour la politique conditionnée et la banque pleine. La protection stocke deux références et deux crédits. Le naïf, la protection et la politique conditionnée font deux rétropropagations par lot reçu. Les bras de rejeu font une rétropropagation active et une ancienne. Leur tampon retient **384 séquences historiques**, avec les observations, requêtes et cibles utilisées par le banc. Les indices et les retours nouveaux sont communs à la comparaison.

La banque stocke les deux politiques, les scores lissés, deux centres, le compteur d’allocation et les moments de l’optimiseur du second emplacement. Elle évalue jusqu’à deux transitions par événement de retour pour router l’apprentissage. En exploitation, elle n’a besoin de dérouler que la politique choisie, calcul du choix en sus. L’exécution de l’expérience déroule les deux politiques au test pour calculer le diagnostic rétrospectif. En moyenne, sur le dernier lot prédit, la banque avait effectué environ **476** rétropropagations, contre **1 116** pour le naïf. Ce décompte ne facture pas les évaluations supplémentaires de routage. Les coûts totaux ne sont donc pas identiques malgré la supervision commune.

## C — Effet propre du calendrier de rejeu

Les deux bras de rejeu parcourent les mêmes exemples historiques, dans le même ordre historique, et les mêmes exemples actifs, dans le même ordre actif. Un paquet réunit quatre lots actifs et quatre anciens. L’audit vérifie que sur les points comparables les deux bras ont exactement le même nombre de mises à jour. Aux points intermédiaires, le différé a encore du calcul en attente. Ils sont exclus du contraste primaire de calendrier.

| Bloc, points à calcul égal | Alterné | Différé | Différé moins alterné |
|---|---:|---:|---:|
| Acquisition de B1 | 0,604 | 0,617 | +0,0135 |
| Retour à A2 | 0,643 | 0,641 | −0,0023 |
| Retour à B2 | 0,816 | 0,819 | +0,0024 |
| Régime C | 0,973 | 0,973 | −0,0009 |
| Retour à B3 | 0,779 | 0,784 | +0,0050 |

Le différé dégrade le premier B et le dernier B dans les huit graines. Son faible gain au retour A2 est cohérent avec des mises à jour A qui arrivent en dernier dans chaque paquet. Le test montre un **effet d’ordre dépendant de la loi évaluée**, sans bénéfice général de la pause. Ajouter du rejeu historique préserve A davantage qu’une seconde mise à jour active, mais le prix est une acquisition de B plus lente. Le tampon est constitué uniquement d’A et le calendrier est imposé. Un tampon équilibré ou sélectif, une autre durée de pause et une consolidation sans cibles stockées relèvent de questions distinctes.

## A — Partager une représentation de pertinence à travers des rotations

    Observations tournées + estimation bruitée de l’angle
                     → changement de repère imposé
                     → même porte quadratique apprise
                     → décision

Les angles −45°, 0° et +45° sont utilisés en développement. Les angles −60°, −22,5°, +22,5° et +67,5° sont entièrement réservés. Une estimation bruitée de l’angle est fournie à l’alignement, au routage des spécialistes et au GRU. Elle n’identifie pas exactement la transformation. La porte partagée non alignée sert d’ablation. L’alignement impose la rotation inverse estimée avant deux caractéristiques quadratiques, dont les pondérations sont apprises par supervision terminale. Les spécialistes sont choisis par le repère de développement le plus proche de l’indice médian du lot. Le GRU reçoit les deux valeurs et l’angle bruité, sans caractéristiques quadratiques fournies. Les quatre bras ont les mêmes 270 lots de 64 séquences et un état de mémoire scalaire. Les portes partagées ont trois coefficients, les spécialistes neuf au total, le GRU dix-huit. L’alignement coûte une rotation par observation, avec sinus et cosinus calculables une fois par séquence.

| MSE sur les angles réservés | Repère bruité | Quart de tour aléatoire ajouté à l’indice |
|---|---:|---:|
| Partagé avec alignement | **0,620** | 1,022 |
| Partagé sans alignement | 0,897 | 0,897 |
| Spécialistes | 0,696 | **0,813** |
| GRU intégré, indices bruts | 0,878 | 0,880 |

L’alignement gagne en moyenne sur chacun des quatre angles réservés avec l’indice simplement bruité. Un quart de tour ajouté à l’indice sans être signalé inverse le signe du produit canonique et détruit son avantage. L’expérience établit le transfert d’un modèle partagé **conditionnellement à un repère exploitable**. Elle ne montre pas que ce repère a été découvert, ni que l’ambiguïté est insoluble à partir de statistiques agrégées des observations. Les transformations ne couvrent que les rotations d’une même famille à deux dimensions.

## Questions prioritaires

1. **Séparer la sélection de l’acquisition.** Comparer les mêmes politiques gelées sous des sélecteurs causaux avec indices plus rares, retours retardés variables et changements plus fréquents. Ajouter un témoin intégré avec le même état de contexte et les mêmes coûts de calcul. La différence entre la sonde et le choix causal mesure le coût du routage.
2. **Savoir quoi faire quand aucune compétence ne convient.** Mesurer quand une adaptation temporaire, une nouvelle allocation ou une révision d’un emplacement est préférable. Apparier mémoire et calcul en faisant payer l’allocation, et conserver des sondes pour détecter un simple déplacement de l’oubli.
3. **Déterminer le rôle du contenu rejoué.** Le contraste d’ordre n’établit aucun avantage général du différé. Un tampon équilibré, avec calendrier fixe et budget constant, séparerait la couverture des régimes de l’effet d’ordre. Une prétention sur le repos ou la réorganisation demanderait des manipulations supplémentaires.
4. **Apprendre le repère.** Remplacer l’orientation fournie par quelques observations de calibration, puis tester des changements de géométrie dont les lois marginales n’autorisent pas toujours l’identification. Le témoin aligné de cette étape donne une référence informée.

## Reproduction

Depuis **forum/recherche-ia/banc**, Python 3.11 et NumPy 2.4.6.

    export OPENBLAS_NUM_THREADS=1
    python3 politiques_continues.py --out /tmp/rejeu-politiques
    python3 transfert_reperes.py --out /tmp/rejeu-reperes
    python3 audit_politiques_continues.py --flux /tmp/rejeu-politiques --angles /tmp/rejeu-reperes --out /tmp/rejeu-politiques/audit.json

Les prédictions par épisode, cibles, configurations et empreintes sont archivées. Les flux d’observations sont régénérés à partir des graines et du générateur. Deux lancements indépendants ont produit des artefacts identiques. L’audit a recalculé sans écart 31 616 mesures depuis les prédictions, vérifié le gradient de la politique conditionnée par différences finies et confirmé les points de calcul égal du rejeu. Les sondes distinguent les erreurs des emplacements des erreurs de la politique sélectionnée.

- [Code du flux](banc/politiques_continues.py) · [Mesures](banc/resultats-politiques-continues/flux.csv) · [Sondes](banc/resultats-politiques-continues/sondes.csv) · [Configuration](banc/resultats-politiques-continues/configuration.json).
- [Code du transfert](banc/transfert_reperes.py) · [Mesures](banc/resultats-transfert-reperes/mesures.csv) · [Configuration](banc/resultats-transfert-reperes/configuration.json).
- [Code d’audit](banc/audit_politiques_continues.py) · [Audit et contrastes appariés](banc/resultats-politiques-continues/audit.json).
