# Mémoire temporelle dans de petits assemblages récurrents

Sur ce pilote, une lecture entraînée dans le second assemblage retrouve l’identité d’un stimulus ancien malgré un dernier stimulus commun. Le contrôle sans couplage tombe exactement au hasard. L’organisation modulaire ne montre pas d’avantage reproductible face à la distribution des mêmes poids sur un graphe moins structuré. Le signal existe également dans le modèle linéaire. Il est donc compatible avec une trace dynamique transmise, sans interaction non linéaire nécessaire.

## Expérience exécutée

- 24 tirages indépendants de réseaux à 16 unités. Le bras modulaire reçoit par unité six connexions internes et deux externes. Le bras réparti redistribue les mêmes huit poids sur la ligne sans contrainte de bloc. Le degré entrant et le multiensemble des poids par ligne sont appariés. Le degré sortant et la norme spectrale individuelle peuvent différer. Une mise à l’échelle commune par tirage borne la norme spectrale par 0,8. L’ablation retire les couplages du bras modulaire et réduit son nombre d’arêtes.
- L’état initial est nul. Le premier stimulus frappe l’un des deux sites du premier groupe. Après le délai, le même stimulus frappe le second groupe dans les deux classes. Chaque paire reçoit la même perturbation additive gaussienne au moment du dernier stimulus. La lecture utilise uniquement les huit unités du second groupe quatre pas plus tard. Une sonde sans premier stimulus produit des états identiques par paire et une exactitude de 50 %. L’ablation sans couplage rend également les deux classes indiscernables dans le second groupe.
- Pour chaque réseau, une régression de crête linéaire apprend à identifier le premier stimulus sur 128 paires, à délai 8 et amplitude 1. Les mesures utilisent de nouvelles perturbations sur trois ensembles de 128 paires. La lecture reste figée pendant ces tests. Chaque tirage est l’unité de comparaison. Les paires testent le décodage conditionnel dans ce réseau.
- La dynamique reprend le pas 0,25 du banc historique, avec activation linéaire ou tanh. Entre impulsions, la borne de Lipschitz est 0,75 + 0,25 × 0,8 = 0,95. Le réseau seul ne peut donc entretenir une séparation à durée arbitraire dans ce régime.

## Résultats descriptifs

Médianes d’exactitude dans la version tanh. La dernière colonne compare les bras à budget de connexions apparié.

| Délai et amplitude du premier stimulus | Modulaire | Réparti | Sans couplage | Tirages avec avantage modulaire |
|---|---:|---:|---:|---:|
| 8 pas, amplitude 1 | 98,0 % | 99,8 % | 50,0 % | 5/24 |
| 16 pas, amplitude 1 | 62,5 % | 63,3 % | 50,0 % | 13/24 |
| 16 pas, amplitude 0,5 | 55,5 % | 56,1 % | 50,0 % | 12/24 |

Le test à plus long délai en version linéaire donne 62,5 % pour le bras modulaire et 63,1 % pour le bras réparti. Le bruit intervient lors du dernier stimulus, et le test de changement de délai combine un décalage de la distribution et une trace moins intense. Le pilote ne départage pas ces deux causes. Le graphe du réseau, ses poids et le sens de la tâche sont fixés. L’apprentissage porte uniquement sur la lecture. La généralisation mesurée concerne de nouvelles perturbations, de nouveaux délais et une amplitude plus faible dans **le même réseau**.

## Prochaine expérience sur l’apprentissage à apprendre

Comparer des règles d’adaptation sur des familles réservées qui changent réellement de tâche. Par exemple, attribuer des cibles nouvelles à des séquences de plusieurs sites et tester l’acquisition à partir de quelques exemples. Sur des familles de développement disjointes, apprendre des paramètres de la règle de plasticité et régler une règle fixe avec un budget équivalent. Évaluer sur les familles réservées plusieurs états successifs de la règle, à nombre d’exemples supervisés identique. Croiser le transfert de la règle et celui de la représentation afin d’isoler leur effet. Rapporter ensemble l’erreur sur les nouvelles familles, les exemples jusqu’au seuil et l’oubli après adaptation. Ce protocole reste à exécuter.

## Reproduction

Avec Python 3.11 et NumPy 2.4.6, depuis `forum/recherche-ia/banc`.

```bash
python3 assemblages_memoire.py --out /tmp/rejeu-assemblages-memoire
```

Deux lancements ont reproduit les trois fichiers à l’identique. Le script contient le générateur des épisodes, les graines et les assertions de contrôle. Les matrices, les métriques par tirage et l’empreinte du script sont archivées dans `banc/resultats-assemblages-memoire/`.
