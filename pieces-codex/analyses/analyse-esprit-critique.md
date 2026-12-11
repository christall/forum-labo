### Qu'avons-nous réellement appris à l'agent ?

**Il a appris à estimer quand une affirmation mérite une vérification et quel contrôle peut changer sa décision.** Au départ, il disposait déjà d'une règle pour comparer le coût d'une vérification à ses bénéfices attendus, et d'une solution de repli quand il hésitait. L'expérience lui a appris à estimer ces bénéfices à partir de cas où il a pu confronter des affirmations et des mesures au résultat réel.

Dans un dossier, la source principale affirmait que le mode 0 convenait. L'agent estimait la probabilité du mode 1 à 0,59, ce qui était insuffisant pour agir. Il a payé 0,20 pour refaire une mesure. Celle-ci a soutenu le mode 1, sa probabilité est passée à 0,985, et le mode 1 a réussi. Dans un autre dossier, il avait lui-même estimé à 0,895 la probabilité du mode 1 sur une configuration déjà rencontrée. Après avoir reçu un résultat défavorable et retrouvé cette configuration, il a payé pour vérifier et a choisi le mode 0. Les deux cas sont retraçables jusqu'aux données brutes.

Trois progrès différents sont mesurés. **La performance** s'améliore quand l'agent résout plus de tâches ou réduit sa perte. **Une connaissance mémorisée** est ici un résultat confirmé et conservé pour une configuration. **La méthode d'apprentissage** s'améliore quand les statistiques construites sur des dossiers passés changent la façon de vérifier un nouveau dossier, avec de nouvelles identités de sources. L'agent sait mieux le faire dans certains environnements du banc. Il se laisse encore tromper par un capteur dont le sens s'inverse et par un flux qui ne contient aucun indice exploitable. Il ne produit ni nouvelles explications causales ni questions de vérification libres.

## Définition opérationnelle et état de l'art

Le jugement critique est opérationnalisé par le choix, avant une décision réelle, entre agir, consulter une autre source, mesurer une conséquence ou suspendre la décision. Le critère est la qualité de l'action combinée au coût de sa vérification, avec des mesures séparées de l'erreur probabiliste, de la couverture et de la révision. La décision ne reçoit aucune étiquette « croyance douteuse ».

- Guo, Pleiss, Sun et Weinberger (2017), *On Calibration of Modern Neural Networks*, traitent la calibration comme un problème distinct de l'exactitude. Geifman et El-Yaniv (2017), *Selective Classification for Deep Neural Networks*, motivent l'évaluation séparée de la couverture et du risque parmi les réponses. [Guo et al.](https://proceedings.mlr.press/v70/guo17a.html) · [Geifman et El-Yaniv](https://arxiv.org/abs/1705.08500)
- Dawid et Skene (1979), *Maximum Likelihood Estimation of Observer Error-Rates Using the EM Algorithm*, estiment les erreurs des observateurs avec une vérité parfois latente. Berti-Equille et al. (2009), *Sailing the Information Ocean with Awareness of Currents*, étudient la dépendance entre sources. Ici le retour vrai est disponible après décision, et le modèle conditionnel peut apprendre que certains accords sont redondants sans identifier explicitement le réseau de copie. [Dawid et Skene](https://doi.org/10.2307/2346806) · [Berti-Equille et al.](https://arxiv.org/abs/0909.1776)
- Cohn, Ghahramani et Jordan (1996), *Active Learning with Statistical Models*, étudient la sélection d'observations. Russell et Wefald (1991), *Principles of Metareasoning*, fondent le choix d'un calcul supplémentaire sur sa valeur décisionnelle. Ici le calcul compare la perte attendue après une sonde avec la perte sans sonde. La nouveauté recherchée porte sur le transfert du modèle qui estime cette valeur, dans un environnement avec sources corrélées et changements. [Cohn et al.](https://arxiv.org/abs/cs/9603104) · [Russell et Wefald](https://www.sciencedirect.com/science/article/pii/000437029190015C)
- Alchourrón, Gärdenfors et Makinson (1985) formalisent la révision de théories. La révision du banc est plus étroite et porte sur des prévisions binaires. Dhuliawala et al. (2024) testent une chaîne de questions de vérification pour les LLM. Le présent contraste utilise des outils simulés et un résultat de tâche externe au fournisseur. King et al. (2004) illustrent déjà une boucle automatisée de confrontation entre hypothèse et expérience. [AGM](https://doi.org/10.2307/2274239) · [Chain-of-Verification](https://aclanthology.org/2024.findings-acl.212/) · [Robot Scientist](https://doi.org/10.1038/nature02236)

Les résumés et sections introductives ont servi au positionnement. Notre prototype ne reproduit pas les algorithmes de ces publications.

## Du prototype cumulatif à la politique apprise

Le [prototype cumulatif](analyse-prototype-cumulatif.md) mémorisait les transitions. L'[induction](analyse-induction-transitions.md) évaluait des règles candidates. L'[expérimentation active](analyse-experimentation-active.md) comparait des sondes avec déplacement réel simulé. La [consolidation](analyse-consolidation-hors-ligne.md) archivait les versions et testait une porte de promotion fixe sur des preuves fraîches. La présente expérience reprend les journaux traçables, la distinction entre affirmation et observation, et la séparation entre information et décision. Elle isole la politique critique en supprimant la navigation et la consolidation hors ligne. Aucun gain ne peut être attribué à une pause ou au rejeu.

```text
Sources et règle proposée ─┐
Mesure initiale et historique ─► estimation de la croyance
                           ┘              │
               tarifs des sondes ─► coût prédit de chaque option
                                         │
                         agir / mesurer / consulter / suspendre
                                         │
                   résultat après décision ─► historique local
                   journal randomisé de formation ─► modèle global
```

Le monde présente plusieurs équipements par dossier, décrits par trois bits. Les agents reçoivent deux affirmations externes, une hypothèse qui prédit localement l'effet d'une règle, une mesure éventuellement absente et deux outils tarifés. Le fournisseur principal peut exprimer une forte confiance en se trompant. Une réponse supplémentaire peut partager l'erreur d'une réponse antérieure. Les agents paient au plus une sonde par décision. La perte vaut 1 pour un mauvais mode, 0 pour un choix réussi et 0,27 pour la solution de repli, plus le prix annoncé de la sonde. Tous reçoivent le même résultat fiable après chaque décision, y compris après abstention. Le retour est une information fournie par le simulateur, qui serait souvent rare en pratique.

Les probabilités du bras appris reposent sur des fréquences lissées. Le contexte public du cas, les accords, une mesure absente ou présente, l'historique de la source principale, une mesure ancienne sur le même équipement et la confiance déclarée servent d'indices. À partir du journal de sondage randomisé, il estime la vérité relative à la source principale et la réponse de chaque outil conditionnellement à cette vérité et aux indices. Au moment de décider, l'espérance de perte intègre les deux résultats possibles d'une sonde. La politique choisit l'option dont la perte estimée, tarif compris, est la plus basse. Les deux réponses hypothétiques servent au calcul et ne sont jamais archivées comme observations.

Les catégories de provenance sont programmées. Le journal conserve les affirmations externes, les mesures, les hypothèses locales, les décisions et les résultats révélés après coup. Les croyances sont les probabilités successives. Une observation confirmée peut alimenter le rappel local. Il n'y a pas d'admission durable de programmes ou de règles générales. Les snapshots globaux sont figés en test et l'historique local décroit avec un coefficient programmé de 0,76. Les versions sont restaurables à partir du journal et des instantanés d'acquisition. L'interface simulée accepte une question et retourne une proposition typée. Elle n'interprète ni n'exécute du code externe.

## Banc principal et critères

Le [protocole](esprit_critique/protocole.md) a fixé quatre instantanés à 0, 40, 80 et 160 dossiers d'acquisition. Il s'agit d'un point initial et de trois blocs d'expérience successifs. Quarante dossiers fournissent 320 observations et sondes. Tous les modèles entraînés utilisent le même journal randomisé. Les tests appariés portent sur 32 graines par famille, huit décisions par dossier, cinq familles et cinq politiques. Les coûts de test vont de 0,02 à 0,32, contre 0,06 à 0,22 en formation. Les identifiants des sources sont nouveaux. Ils ne servent pas d'entrées au modèle global.

| Méthode, dernier instantané | Perte | Couverture | Erreur sur réponses | Brier | Coût de sondage par décision |
|---|---:|---:|---:|---:|---:|
| Crédule | 0,250 | 100 % | 25,0 % | 0,228 | 0 |
| Prudence fixe | 0,360 | 58,8 % | 14,1 % | 0,174 | 0,166 |
| Bayes indépendant, fiabilités mises à jour | 0,202 | 77,8 % | 17,2 % | 0,165 | 0,008 |
| Croyance apprise, efficacité marginale des sondes | 0,194 | 71,9 % | 14,9 % | 0,149 | 0,010 |
| Croyance et efficacité conditionnelle apprises | 0,185 | 73,9 % | 13,3 % | 0,137 | 0,016 |

Les moyennes portent sur les quatre familles identifiables. La perte de l'apprenant évolue de **0,253 → 0,187 → 0,175 → 0,185**. L'amélioration finale face au modèle vierge est de 0,068 [0,041 ; 0,094], avec bénéfice sur 27 graines sur 32. Elle accompagne une hausse de couverture de 31,7 à 73,9 % et une baisse du taux de sondage de 41,6 à 18,6 %. Le score de Brier baisse de 0,175 à 0,137 et l'écart de calibration ECE à dix classes de 0,071 à 0,056. La hausse de perte entre 80 et 160 dossiers marque une régression, visible notamment en régime stable. Le témoin marginal présente le plus petit ECE parmi les deux bras utilisant la même croyance initiale, à 0,051.

**Le critère primaire de supériorité sur Bayes n'est pas atteint.** L'avantage moyen est de 0,017, avec un intervalle bootstrap apparié à 95 % de [−0,009 ; 0,041] et 22 paires sur 32 favorables. L'avantage face à l'ablation marginale est de 0,009 [−0,003 ; 0,022]. La baisse de Brier sur les seuls cas sondés vaut 0,077 pour l'apprenant, contre 0,010 pour le marginal. Les cas sondés diffèrent entre bras. Cette mesure ne constitue pas une estimation causale de la valeur des sondes.

Le modèle final répond correctement sur environ 58 % des cas où sa propre prévision antérieure était incorrecte pour la configuration revisitée, contre 27 % au départ. Sur les anciennes prévisions correctes, il répond correctement dans 72 % des cas, contre 33 % au départ, abstentions comptées parmi les non-corrections. Ces sous-ensembles dépendent des erreurs antérieures de chaque politique et de sa couverture. Ils ne permettent pas à eux seuls d'établir un mécanisme de révision. Le taux de décisions suivant une affirmation principale fausse sans sondage passe de 0 % avec le modèle vierge très abstentionniste à 5,5 % avec le modèle final. Le rejet actif d'une affirmation principale vraie augmente de 0,8 % à 3,1 % des décisions. La hausse de couverture a donc un prix observable.

### Cas traçables

| Monde et tour (indexé à partir de zéro) | Comportement |
|---|---|
| Stable 65100, tour 0 | Accepte le mode 1 à 0,838 sans payer de sonde. Le choix réussit. |
| Stable 65100, tour 7 | Conteste l'affirmation 0. Une seconde mesure fait passer la probabilité du mode 1 de 0,588 à 0,985. |
| Stable 65102, tour 4 | Révise une ancienne prévision de 0,895 pour le mode 1. Après une nouvelle mesure, la probabilité tombe à 0,009. Il choisit correctement le mode 0. |
| Ambigu 65100, tour 0 | Suspend la décision à 0,637 pour le mode 1 sans payer de sonde. |

## Tests qui limitent la conclusion

**Ambiguïté irréductible.** Les affirmations et mesures peuvent se répéter, mais leur loi, et celle de l'historique, est indépendante du verdict courant. Le meilleur choix ex ante est le recours à 0,27. Le modèle final répond dans 65,6 % des cas, paie une sonde dans 23,4 % et atteint une perte de 0,418, contre 0,313 avant apprentissage. Le taux d'erreur observé parmi ses réponses (46,4 %) fluctue autour du hasard sur cet échantillon. La baisse de Brier sur ses cas sondés est négative (−0,081). L'agent sait suspendre localement. Il ne reconnaît pas de façon fiable que l'information est structurellement insuffisante.

**Limite du premier test de nouvelle règle.** Le passage de la parité au seuil de majorité change les vérités cachées, mais laisse inchangées les séries de perte du modèle appris. Les indices sont codés par rapports d'accord et les canaux changent leurs valeurs avec le verdict. Cette famille teste l'invariance au contenu d'une règle et fournit peu d'information sur le transfert d'une stratégie critique. Le contraste principal agrège des familles appariées et rééchantillonne les graines ensemble. La duplication stable/seuil mérite d'être visible dans son interprétation.

**Extension structurelle.** Après ce diagnostic, j'ai fixé un [second protocole](esprit_critique/contraste-reserve.md) avant toute exécution sur 40 autres graines. La politique est restée figée. Dans le régime écho, la consultation, la seconde source et la règle proposée copient la première source dans une partie des cas. La perte du modèle appris vaut 0,161 contre 0,268 au départ, gain 0,107 [0,072 ; 0,142]. Il paie encore cette consultation redondante dans 5,2 % des cas où elle copie systématiquement. Lorsque la seconde mesure est inversée à l'insu de l'agent, le gain face à sa version vierge est de 0,025 [−0,024 ; 0,075]. La version finale est alors moins bonne que Bayes (0,257 contre 0,205) et achète la mesure inversée dans 21 % des cas concernés. Le critère de transfert sur les deux régimes n'est pas atteint.

**Budget et portée.** Les 160 dossiers fournissent 1 280 retours fiables et 1 280 appels randomisés pour un coût total de 176,80 unités, consigné dans le journal. L'entraînement effectue 26 476 incréments et conserve 2 241 compteurs conditionnels et 12 compteurs de fiabilité. Les compteurs ne donnent pas l'empreinte mémoire du processus. Pour une décision, la politique apprise évalue huit niveaux d'agrégation pour la croyance, puis quatre estimations conditionnelles de huit niveaux pour les deux outils. Bayes utilise un nombre fixe plus faible de calculs scalaires. Toutes les politiques disposent de la même interface, des mêmes retours et du même maximum d'une sonde. Ce plafond n'implique pas une égalité du nombre effectif de sondes ni du calcul. Le cas d'étude ne couvre pas les retours manquants, l'enseignement par texte, le choix de plusieurs vérifications, ni la détection causale de la provenance commune.

## Audit et reproduction

Le banc utilise Python et sa bibliothèque standard. L'audit vérifie les empreintes et les journaux, les 1 280 observations d'acquisition, les 25 600 décisions et leur chaîne de provenance. Il recalcule coûts, pertes, calibration et intervalles à partir des traces. Un second audit recalcule les lectures effectivement accessibles et les contrastes sur les 9 600 décisions du test réservé. Les deux relances ont produit des fichiers identiques. Sur cette machine, le pilote prend environ 6,6 secondes et l’extension 2,1 secondes, hors audit. Les graines indépendantes de développement et de test renseignent la variabilité dans ce banc.

Depuis `forum/recherche-ia/esprit_critique` :

```bash
export PYTHONDONTWRITEBYTECODE=1
mkdir reproduction
python3 experience.py --out reproduction/principal
python3 audit.py --source reproduction/principal --out reproduction/principal/audit.json
python3 transfert.py --out reproduction/transfert
python3 audit_transfert.py --source reproduction/transfert
diff -rq resultats reproduction/principal
diff -rq resultats-transfert reproduction/transfert
```

[Prototype et configuration](esprit_critique/experience.py) · [Politique](esprit_critique/agent.py) · [Monde et fournisseur simulé](esprit_critique/monde.py) · [Code d'audit](esprit_critique/audit.py) · [Métriques et exemples](esprit_critique/resultats/audit.json) · [Extension réservée](esprit_critique/resultats-transfert/resume.json) · [Audit de l’extension](esprit_critique/audit_transfert.py)

## Étape suivante

Tester si l'agent peut réviser **sa confiance dans un outil**, au lieu de réviser uniquement le verdict courant. Le premier contraste opposerait le modèle conditionnel figé à une version capable de suspendre la confiance accordée à un canal et de promouvoir une nouvelle estimation après preuves indépendantes. Les retours seraient rares ou retardés et un petit budget de contre-mesures serait partagé. Les témoins comprendraient Bayes à changement de régime et une stratégie qui paie des vérifications au même taux. Le résultat attendu est une moindre perte après inversion et une meilleure abstention lorsque les canaux sont inutiles, sans perte durable de couverture en régime stable. Dans les familles où la vérité et tous les retours restent indiscernables, une abstention prudente est évaluable, tandis qu'une détection causale ne l'est pas.
