# Transfert d’une représentation et transfert d’une règle d’apprentissage

Sur des tâches inédites, une représentation entraînée à retrouver le stimulus ancien aide le nouvel apprentissage. Une règle qui change le pas entre deux mises à jour apporte un gain plus étroit. Elle aide surtout la ligne à retard avec 8 ou 16 exemples, dégrade sa performance moyenne avec 4 exemples et ne montre pas d’avantage stable dans les deux réseaux récurrents. Le résultat sépare utilement deux questions. Qu’est-ce que le réseau rend accessible, et à quelle vitesse peut-on apprendre à l’utiliser ?

## Ce qui a été comparé

On reprend les petits réseaux de l’essai de [mémoire transitoire](analyse-assemblages-memoire.md) et on remplace la classification de deux sites par des tâches de régression. Chaque épisode présente un stimulus ancien à quatre composantes, puis un dernier stimulus commun et une perturbation. La cible dépend du stimulus ancien. Une tâche inédite correspond à une nouvelle combinaison des quatre composantes. Les directions des cibles sont tirées soit dans une famille proche du développement, soit dans une famille décalée vers les deux autres coordonnées. Les 64 tâches de chaque famille et leurs exemples sont indépendants du développement. Les bras d’un même tirage reçoivent les mêmes données. Il y a 16 tirages appariés. Les 64 tâches emboîtées dans chaque tirage donnent une moyenne par réseau lors des comparaisons appariées.

| Architecture | Ce qu’elle fait | État, connexions et calcul de l’encodeur |
|---|---|---|
| Récurrent modulaire | Deux groupes de huit unités. Chaque unité reçoit six entrées internes et deux externes. | 16 états, 128 poids fixes. 12 mises à jour, soit 1 536 termes pondérés en calcul creux ou 3 072 avec l’implémentation dense. |
| Récurrent réparti | Réattribue par unité les huit mêmes valeurs à des sources réparties. | Même coût et même borne de norme que le précédent. Le degré sortant peut différer. |
| Ligne à retard | Quatre registres de quatre cases transportent le stimulus vers la zone lisible. Le décalage et la fenêtre de lecture sont fixés par le concepteur. | 16 états, 12 copies entre cases par décalage, trois décalages, aucun poids ajustable dans l’encodeur. Cette ligne indexée par événement dispose d’un stockage direct adapté à ce délai connu. |

Les récurrents utilisent tanh. Leur norme spectrale est bornée par 0,8, soit une borne de contraction sans entrée de 0,95 par mise à jour. La ligne transporte l’information sans l’atténuer dans les cases actives et l’évacue après la fenêtre prévue. Le coût temporel des deux types d’encodeurs est donc décrit avec leurs opérations propres. Le protocole égalise l’état et les budgets supervisés, tandis que le stockage direct de la ligne constitue un avantage structurel déclaré.

## Séparation des deux transferts

- **Représentation.** Une projection de huit à quatre dimensions est apprise sur 1 024 exemples auxiliaires qui fournissent les quatre composantes originales. Une projection aléatoire orthonormale sert de témoin de même dimension. Les deux utilisent le centrage et l’échelle calculés sur les observations auxiliaires. La supervision des composantes originales est un coût propre à la représentation apprise. La projection utilise 32 coefficients stockés et 32 produits par exemple, en plus du centrage et de l’échelle.
- **Règle.** Deux mises à jour de descente entraînent quatre coefficients de lecture à partir de zéro. Le calendrier peut utiliser deux pas différents. Le témoin utilise deux fois le même pas. Chacun a 25 candidats, le même ensemble de 64 tâches de développement, huit exemples d’adaptation et 32 exemples de validation par tâche. Le calendrier a un degré de liberté supplémentaire, avec une grille plus grossière par axe. Les deux règles sont choisies dans la représentation apprise, puis gelées et croisées avec les deux projections. On mesure ainsi aussi la portabilité hors de leur représentation de réglage. À chaque mise à jour de tâche, le produit direct et le gradient utilisent chacun quatre produits par exemple, hors agrégation et mise à jour. Aucune mémoire des anciens exemples n’est fournie à la règle.
- **Mesures.** Sur les tâches réservées, on compare des budgets de 4, 8 et 16 exemples à nombre constant de mises à jour et on compte le premier passage sous une MSE de 0,5. Ensuite, on conserve les poids et adapte la même lecture à une deuxième cible indépendante sur les mêmes entrées. L’ancienne MSE et la nouvelle MSE après ce changement mesurent le conflit entre cibles. Les deux cibles peuvent être incompatibles pour une lecture unique sans contexte. Ce test de rétention décrit le coût de cette contrainte, avec des mesures avant et après adaptation.

## Résultats

MSE moyenne d’acquisition après deux mises à jour sur les tâches apparentées, avec huit exemples. Plus bas est meilleur.

| Architecture | Projection aléatoire, pas fixe | Projection apprise, pas fixe | Projection apprise, calendrier |
|---|---:|---:|---:|
| Récurrent modulaire | 0,765 | 0,703 | 0,704 |
| Récurrent réparti | 0,658 | 0,519 | 0,532 |
| Ligne à retard | 0,607 | 0,255 | 0,218 |

À huit exemples, l’avantage de la représentation apprise au pas fixe apparaît aussi sur les tâches décalées dans les trois architectures. À budget égal, la ligne rend ici le stimulus beaucoup plus accessible. Le récurrent réparti devance le modulaire sur la famille apparentée, mais leurs erreurs sont proches sur la famille décalée (0,689 et 0,692 sous pas fixe). Cela ne permet pas de classer ces topologies hors de cette tâche.

Sur la ligne à retard, le calendrier améliore la MSE moyenne de **15 tirages sur 16 à huit exemples** et de **16 sur 16 à seize exemples**, dans chacune des familles. Avec quatre exemples, il dégrade la moyenne dans les deux familles. Sur la famille apparentée et à huit exemples, la proportion passant sous le seuil en une ou deux mises à jour passe de 87,7 % à 92,5 % parmi tous les épisodes, sans compter comme franchissements ceux déjà sous le seuil au départ. L’ancienne MSE après le changement de cible monte de 1,248 à 1,610. L’adaptation initiale plus rapide s’accompagne ici d’un coût de rétention.

À huit exemples avec représentation apprise et tâches apparentées, le produit du plus grand pas et de la plus grande valeur propre de la hessienne empirique atteint ou dépasse 2 sur **508/1 024** épisodes avec le calendrier de la ligne à retard, contre **33/1 024** avec le pas fixe. Pour une descente sur perte quadratique, dépasser 2 rend la mise à jour expansive dans au moins une direction du support. Cette mesure signale un risque, sans conclure qu’une trajectoire à deux pas diverge. Le calendrier peut donner une meilleure MSE de test malgré ce risque. À quatre exemples, le signal de risque est plus fréquent et l’avantage disparaît. Un test causal devrait comparer les deux règles apprises sous la même borne de courbure.

## Portée et suites

Le banc précédent établissait la présence d’une **trace transitoire** dans un autre groupe d’unités. Le nouveau banc apprend un **état de lecture** pour une tâche et vérifie sa généralisation sur de nouveaux exemples. Le choix du calendrier sur plusieurs tâches de développement puis son évaluation figée sur des tâches réservées constitue un test de **transfert d’une règle d’adaptation**. Le gain observé concerne une règle scalaire à deux pas, dans des conditions définies. La stabilité au fil de tâches successives, l’apprentissage progressif de la règle elle-même et le raisonnement restent ouverts.

Les deux extensions scientifiques les plus directes sont de refaire le contraste avec une règle bornée par la courbure et un témoin de régression directe, puis d’introduire des délais et des événements imprévisibles qui mettent à l’épreuve le stockage dédié et les récurrents. Une tâche de composition sur des séquences inédites permettrait d’évaluer une généralisation structurée séparément de la récupération d’un stimulus. L’essai actuel ne mesure ni un temps de réaction en boucle fermée ni une capacité de raisonnement.

## Reproduction

Depuis `forum/recherche-ia/banc`, avec Python 3.11 et NumPy 2.4.6.

```bash
python3 transfert_temporel.py --out /tmp/rejeu-transfert-temporel
```

Deux exécutions en dossiers distincts produisent des fichiers identiques. Les 73 728 lignes incluent les erreurs initiales, les erreurs conjointes après le changement de tâche, les pas choisis, le franchissement de seuil et le diagnostic de courbure. Le script et sa dépendance locale sont identifiés par empreinte dans la configuration.

- [Script de l’essai](banc/transfert_temporel.py)
- [Mesures par tâche, réseau et bras](banc/resultats-transfert-temporel/mesures.csv)
- [Configuration et empreintes](banc/resultats-transfert-temporel/configuration.json)
