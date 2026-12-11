# Consolider des règles sans interagir avec le monde

La synthèse de règles à partir d’expériences déjà acquises améliore la généralisation et réduit le coût des tâches composées dans ce banc. Exécuter exactement cette synthèse à la fin de l’éveil produit les mêmes résultats. Les régressions entre cycles sont fréquentes. Un second essai sur de nouveaux mondes montre qu’une promotion conditionnée par des observations réelles distinctes des données d’induction réduit ces régressions en régime stable, avec un risque de retard lors d’un changement.

## Continuité avec les travaux précédents

Le [prototype cumulatif](analyse-prototype-cumulatif.md) réutilisait des transitions mémorisées grâce à la planification. L’[induction](analyse-induction-transitions.md) généralisait avec une grammaire fournie et un échantillonnage imposé. L’[expérimentation active](analyse-experimentation-active.md) payait le déplacement et distinguait désaccord entre hypothèses et utilité pour les décisions. Ici, le contraste principal impose à tous les bras exactement les mêmes traces, pour mesurer l’effet de leur réorganisation. Le panneau du nouveau banc est plus simple que la grille du dernier prototype. Le test secondaire de sondage fixe le coût d’une mise en place et laisse les coûts de navigation à une expérience ultérieure.

## Antériorités et question testée

- La théorie des systèmes d’apprentissage complémentaires motive la séparation entre trace épisodique et extraction de régularités. Le rejeu comme mécanisme de rétention en apprentissage continu a notamment été testé par CLEAR. [McClelland, McNaughton et O’Reilly, 1995](https://stanford.edu/~jlmcc/papers/McCMcNaughtonOReilly95.pdf), [Rolnick et al., 2019](https://proceedings.neurips.cc/paper/2019/hash/fa7cdfad1a5aaf8370ebeda47a1ff1c3-Abstract.html)
- Dyna et Dreamer exploitent un modèle de monde pour préparer ou apprendre des actions. Le rejeu génératif utilise un modèle pour produire des données en vue de préserver des tâches antérieures. Notre bras biaisé teste la conséquence d’utiliser des prédictions prises comme preuves au moment de détecter une rupture. [Sutton, 1990](https://papers.nips.cc/paper_files/paper/1990/hash/d9fc5b73a8d78fad3d6dffe419384e70-Abstract.html), [Hafner et al., 2020](https://arxiv.org/abs/1912.01603), [Shin et al., 2017](https://proceedings.neurips.cc/paper/2017/hash/0efbe98067c6c73dba1250d2beaa81f9-Abstract.html)
- Les modèles symboliques de transition et l’induction de programmes ont des précédents directs. DreamCoder apprend en plus une bibliothèque d’abstractions, alors que notre banc choisit dans un langage fourni. Voyager illustre l’accumulation de programmes exécutables dans un environnement ouvert. La contribution de ce banc est un contraste contrôlé sur la généralisation, l’activation des versions et le risque de prendre une simulation pour une preuve. [Pasula, Zettlemoyer et Kaelbling, 2007](https://arxiv.org/abs/1110.2211), [Ellis et al., 2021](https://doi.org/10.1145/3453483.3454080), [Wang et al., 2023](https://arxiv.org/abs/2305.16291)

## Banc et hypothèse

Le protocole a été fixé avant les essais réservés. La prédiction principale était que la synthèse améliorerait la MSE moyenne sur les états inédits dans au moins 18 des 24 mondes stables aux cycles 4 et 5, face au rejeu apparié et à la grammaire restreinte, avec baisse du coût composé et préservation de la performance de A face aux témoins. Le témoin de fin d’éveil départage l’effet du calcul de celui de sa mise hors ligne.

```text
Éveil       panneau → action réelle → journal épisodique scellé
Sommeil     journal → règles candidates → contradictions et score
                                        → version réversible → choix de raccourcis
                                        → désaccord → proposition pour l’éveil
            ancienne version → prédictions simulées → archive distincte
Évaluation états et buts réservés → généralisation, rétention, actions
```

Le panneau présente trois bits observables. Il permet de prendre deux raccourcis A et B, B apparaissant au troisième cycle. Une voie sûre prend deux actions. Un raccourci coûte une action si réussi et trois avec rattrapage en cas d’échec. Un objectif composé enchaîne deux choix. Le moteur de décision et le langage sont programmés. Les règles retenues pour chaque raccourci, leurs fenêtres de validité et les prédictions sur des états inédits sont inférées. Les compétences désignent ici la capacité mesurée à choisir puis à combiner des raccourcis. L’agent ne découvre ni l’encodage, ni l’opérateur de parité, ni une procédure de planification.

Chaque monde fournit 48 actions d’acquisition par cycle, 240 au total. Il y a huit familles, 24 graines appariées et cinq cycles. Le journal contient la conséquence rapportée, avec état, commande et identifiant. Une version référence les observations utilisées, les hypothèses concurrentes, leurs désaccords et son parent. L’induction compare l’ensemble de l’historique à une fenêtre récente avec un sous-ensemble réel réservé à la validation interne. Les probabilités sont des scores issus du vote des hypothèses retenues. Leur calibration générale reste à mesurer. Les historiques restent lisibles et les versions antérieures peuvent être restaurées. Les sorties simulées ont leur provenance et leur archive. Seule l’ablation biaisée les compte délibérément dans la sélection.

## Résultats sur les états et buts réservés

Moyennes sur 24 mondes stables. La MSE agrège les deux raccourcis et cible leur efficacité nominale. Le coût est celui des actions effectivement nécessaires sur les buts composés.

| Méthode | MSE cycle 4 | MSE cycle 5 | Actions cycle 4 | Actions cycle 5 | Unités hors acquisition, cycle 5 |
|---|---:|---:|---:|---:|---:|
| Dernière observation, sans sommeil | 0,250 | 0,250 | 4,000 | 4,000 | 0 |
| Rejeu de fréquences | 0,250 | 0,250 | 4,000 | 4,000 | 240 |
| Rejeu à travail apparié | 0,250 | 0,250 | 4,000 | 4,000 | 10 298 |
| Consolidation structurée, grammaire restreinte | 0,445 | 0,447 | 4,468 | 4,358 | 9 690 |
| Synthèse avec parité | 0,140 | 0,176 | 3,490 | 3,602 | 10 298 |
| Même synthèse en fin d’éveil | 0,140 | 0,176 | 3,490 | 3,602 | 10 298 |

La synthèse bat le rejeu apparié sur 23 puis 20 mondes et la grammaire restreinte sur 24 puis 24. Elle conserve une meilleure MSE moyenne sur A que le rejeu, mais A régresse de 0,073 au cycle 2 à 0,114 au cycle 5. Avec le seuil de maîtrise préfixé à 0,10, seuls 9 mondes sur 24 maîtrisent A aux deux derniers cycles et 2 sur 24 maîtrisent B. Au dernier cycle, la MSE de B vaut 0,186 avant de voir les nouvelles observations, 0,148 après un diagnostic sur une copie du préfixe augmenté de huit observations au total et 0,239 après la promotion sur le bloc complet. Ce diagnostic ne démontre pas une accélération durable de l’apprentissage.

Le rejeu échantillonne des souvenirs pour construire des fréquences par état complet. Les états réservés étant absents de l’acquisition, son MSE de 0,25 correspond ici à l’abstention probabiliste. La grammaire restreinte fournit une ablation plus exigeante et montre aussi le coût d’une généralisation erronée. La famille stable privilégie la présence d’une règle dans la grammaire enrichie. Le test hors grammaire ci-dessous mesure directement cette dépendance.

Les 960 paires de versions de synthèse prédisent exactement la même chose et consomment les mêmes unités avec les deux calendriers. Une unité désigne ici une lecture bootstrap ou une évaluation de candidat, selon le bras. L’appariement porte sur ce compteur, avec des coûts par unité qui peuvent différer. Le pilote complet a pris environ 22 secondes avec un thread. Les journaux comprimés occupent environ 1,2 Mio pour les observations, 2,5 Mio pour les versions et 312 Kio pour les simulations. Cela mesure le stockage des artefacts d’audit, distinct de la mémoire en fonctionnement. Le calcul et les observations d’acquisition s’ajoutent au coût des buts. Aucun amortissement global sur des déploiements futurs n’est établi.

### Exemple concret sur la graine 50500

À la première consolidation, la meilleure règle archivée pour A est « x0 vaut 0 ». Sur le panneau inédit 001, cinq hypothèses sélectionnées prédisent la réussite. Après le deuxième bloc d’éveil, constitué de nouvelles observations réelles, la consolidation sélectionne « x0 et x1 ont la même valeur » à partir du journal disponible au moment de dormir. Elle donne 0,9 sur 001 et 111, et 0,1 sur 100. Ces trois décisions concordent avec la règle nominale de ce monde. L’agent peut alors prendre le raccourci sur les deux premiers panneaux et éviter le rattrapage sur le troisième. Aux cycles suivants, une hypothèse concurrente portant sur x2 peut de nouveau l’emporter. Le gain opérationnel n’implique donc pas qu’une règle correcte reste active après chaque réanalyse.

## Contradictions et fausse consolidation

- **Bruit de résultat et erreur de capteur.** Par construction les historiques rapportés sont identiques, graine par graine. L’audit le vérifie. Le succès physique et les coûts peuvent pourtant différer. Une mesure réellement différente, par exemple répéter la lecture sur la même conséquence physique avec un capteur indépendant, est nécessaire pour départager ces causes.
- **Inversion temporaire et durable.** Les traces sont identiques jusqu’à la fin de leur premier cycle inversé. Sur ce bloc, la MSE de A est de 0,139 avec synthèse et de 0,508 lorsque la version précédente sert à produire de fausses preuves. Le taux d’erreur confiante passe de 0 à 0,556. Au retour temporaire, la MSE est de 0,102 contre 0,255. En changement durable au dernier cycle, la synthèse atteint 0,114 sur la loi courante et 0,585 sur l’ancienne. L’ancienne version reste restaurable manuellement. La reconnaissance causale d’un régime ancien exige une autre expérience.
- **Grammaire insuffisante.** Avec une parité à trois bits, la MSE de A au dernier cycle est de 0,799 et le taux d’erreur confiante de 0,972. Seulement 12 mondes sur 24 présentent une erreur de validation de la règle active, et 10 donnent lieu à une proposition de sonde. Un support d’acquisition incomplet peut masquer même une erreur massive de représentation.
- **Ambiguïté.** Au dernier cycle, une sonde est proposée dans les 24 mondes ambigus pour A. Aucune graine ne franchit le seuil de maîtrise et le taux d’erreur confiante est nul. Suspendre une décision laisse une incertitude mesurable.

## Deux vérifications sur de nouvelles graines

Le [second protocole](consolidation_hors_ligne/protocole-promotion.md) réserve des observations de chaque bloc exclusivement à la promotion. Les deux bras testent le même candidat et l’ancienne version sur cette preuve fraîche. Le garde exige au moins trois observations et une baisse de MSE d’au moins 0,025 pour activer le candidat.

| Mondes stables | Activation directe | Promotion protégée |
|---|---:|---:|
| A maîtrisé aux cycles 4 et 5 | 5/24 | 16/24 |
| B maîtrisé aux cycles 4 et 5 | 1/24 | 5/24 |
| MSE finale A | 0,157 | 0,077 |
| MSE finale B | 0,205 | 0,181 |
| Actions par but composé au cycle 5 | 3,576 | 3,379 |

Lors de l’inversion temporaire les deux méthodes obtiennent une MSE de A de 0,223 sur le premier cycle inversé. Au retour elles obtiennent toutes deux 0,143 sur A, mais la promotion protégée coûte 3,718 actions par but composé contre 3,671 pour l’adoption directe. Une règle de promotion prudente a un bénéfice de stabilité mesuré, avec un compromis en dynamique. Les observations réservées à la promotion diminuent aussi la quantité disponible pour induire les règles dans les deux bras.

Sur 24 autres mondes ambigus, la sonde proposée pendant le sommeil puis exécutée à l’éveil réduit la MSE de 0,280 à 0,238 sur des états encore inédits. Une action aléatoire appariée débouche sur 0,283. La sonde proposée bat l’aléatoire sur 20 mondes sur 24, tout en éliminant moins d’hypothèses en moyenne (5,00 contre 5,54). Le témoin paie la même mise en place et une action réelle. Cette évaluation mesure la prédiction après une unique expérience dans un monde déterministe. Son effet sur les décisions de navigation et la tolérance aux observations bruitées sont ouverts.

## Audit et reproduction

Python 3.11, NumPy 2.4.6. Depuis `forum/recherche-ia/consolidation_hors_ligne`, avec NumPy disponible dans l’environnement Python, exécuter les commandes suivantes. Les répertoires cibles sont créés pour la reproduction.

```bash
export OPENBLAS_NUM_THREADS=1
reproduction=$(mktemp -d)
python3 experience.py --out "$reproduction/principal"
python3 audit.py --source "$reproduction/principal" --out "$reproduction/principal/audit.json"
python3 promotion.py --out "$reproduction/promotion"
python3 audit_promotion.py --source "$reproduction/promotion" --out "$reproduction/promotion/audit.json"
diff -rq resultats "$reproduction/principal"
diff -rq resultats-promotion "$reproduction/promotion"
```

Les audits vérifient les empreintes de configuration, les 6 720 versions, les coûts et les métriques après consolidation, les origines de 46 080 observations et 46 080 simulations, les chaînes de versions, 240 cycles de promotion et les 48 sondes réelles. Les relances identiques contrôlent le déterminisme. Les graines multiples renseignent la variabilité dans le générateur. Une reproduction sur un autre simulateur reste nécessaire.

- [Protocole principal](consolidation_hors_ligne/protocole.md) · [Exécution](consolidation_hors_ligne/experience.py) · [Consolidateur](consolidation_hors_ligne/consolider.py) · [Simulateur](consolidation_hors_ligne/monde.py) · [Données et audit](consolidation_hors_ligne/resultats/)
- [Contraste de promotion et sondage](consolidation_hors_ligne/promotion.py) · [Audit](consolidation_hors_ligne/audit_promotion.py) · [Données et audit](consolidation_hors_ligne/resultats-promotion/)

## Prochaine question

La priorité est de vérifier si l’agent sait réactiver une ancienne version après un retour de régime, tout en sachant quand les versions archivées sont collectivement insuffisantes. Un premier contraste reprendrait la navigation du banc actif et apparierait une sonde guidée par le gain de décision à une sonde de désaccord, avec les mêmes mouvements et retours retardés. La promotion comparerait version actuelle, versions anciennes et nouveau candidat sur des preuves fraîches, avec un témoin stationnaire bruité et un régime hors grammaire. La prédiction est qu’une sonde ciblée accélère les retours identifiables, sans augmenter les promotions erronées sous bruit. Les cas durablement indiscernables doivent rester ambigus. Cette version peut aussi recevoir une règle candidate d’une ressource externe à travers le même contrôle de preuve, en enregistrant son origine et son coût.
