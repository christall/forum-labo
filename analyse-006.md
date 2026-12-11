# Mission 006 — Essai synaptique et audit indépendant

## Ce que les essais établissent

À recouvrement 0,75, le crédit de descente et le déplacement net donnent des protections identiques quand la première phase est propre. Sous un bruit gaussien d’écart type 0,1 appliqué pendant l’apprentissage initial, le crédit réduit l’erreur ancienne davantage que le déplacement sur les douze flux testés, au budget de 2 000 mises à jour et au premier franchissement d’un seuil commun d’acquisition. Le placement des facteurs compte aussi face au témoin permuté. Cette observation concerne un banc supervisé à huit poids, dans une seule base et à un seul niveau de bruit. L’hypothèse générale sur l’importance synaptique, et la comparaison directe à un score d’activité, restent ouvertes.

## Protocole exécuté

- Même banc que la mission 005. Poids initialement nuls, codes et cibles imposés, 1 000 exemples anciens alternés puis 2 000 nouveaux alternés, pas 0,05, sans écrêtage ni rejeu. Les quatre associations propres sont compatibles. Le cas propre sans recouvrement est un contrôle négatif de l’interférence. Dans le cas bruité, seul le flux de **formation** de phase 1 est perturbé, dans les quatre coordonnées, avec la cible d’origine. Phase 2 et sondes propres. Les douze graines sont des flux de bruit distincts et chaque bras d’une graine part des mêmes poids.
- Avec la perte par exemple `L = ½ ‖Cx − t‖²`, le gradient est `g = (Cx − t)xᵀ` et `ΔC = −0,05 g`. Le crédit par connexion cumule `−gᵢⱼ ΔCᵢⱼ = 0,05 gᵢⱼ²`. Le produit signé est contrôlé à chaque pas, ainsi que la variation de perte via le terme quadratique exact. Sur le flux propre, la somme signée vaut −0,1282051282 par poids actif, zéro ailleurs. Tronquer la partie positive avec cette convention annule le score. Ce crédit de premier ordre mesure l’énergie du gradient le long de cette trajectoire de descente. Il ne mesure pas directement l’effet causal d’une ablation.
- À la frontière fournie entre les phases, on divise chaque score par son maximum sur les huit poids (vecteur nul si maximum nul). Le score de comparaison est le déplacement **net** absolu depuis l’initialisation. La règle heuristique applique ensuite le facteur fixe `1 − λ sᵢⱼ` au gradient, avec `λ égal à 0,5, 0,9 ou 1` et un témoin sans protection. Il s’agit d’une modulation de plasticité. La normalisation par déplacement carré et la pénalité de rappel aux poids de référence de Synaptic Intelligence ne sont pas implémentées.
- Les permutations fixent le même multiensemble de facteurs pour chaque force et chaque flux. Les 28 placements distincts des deux scores non nuls sont exhaustifs dans le cas propre et incluent l’identité. Sous bruit, 32 permutations uniformes avec remise par flux donnent un repère descriptif. Les permutations d’un flux ne sont pas des réplications du bruit. Le déplacement partage la fonction de normalisation, mais peut avoir une distribution différente. Une différence entre crédit et déplacement peut donc venir de la forme des scores autant que de leur placement.
- Chaque sonde mesure les MSE de préactivation ancienne et nouvelle au même instant, plus les marges moyennes cible moins concurrent après 12 pas de la sonde du banc. Les relevés sont aux pas 0, 20, 100, 500 et 2 000. On enregistre aussi le premier pas où la MSE nouvelle vaut au plus `10⁻⁴` et la MSE ancienne à ce pas. Ce seuil choisi pour ce banc donne une comparaison à précision cible commune, avec des durées qui peuvent différer et de petits écarts de franchissement.
- Le mécanisme reçoit l’erreur supervisée de chaque sortie, son entrée et le signal de changement de phase. Il accumule huit scalaires de crédit, puis conserve huit facteurs. La normalisation nécessite une réduction globale. Le témoin déplacement utilise le point de départ nul connu, et une initialisation quelconque demanderait huit références supplémentaires. Aucun mécanisme de détection de frontière ou de production des erreurs n’est appris.

## Résultats

Médianes à 2 000 pas pour le recouvrement 0,75 avec bruit en phase 1. Pour les permutations, les médianes du tableau portent sur les 384 placements simulés et les comparaisons appariées ci-dessous utilisent la médiane propre à chaque flux.

| Force | Attribution | MSE ancienne | MSE nouvelle | Marge ancienne | Seuil atteint |
|---:|---|---:|---:|---:|---:|
| 0 | Aucune | 0,11245 | 3,25e−31 | −0,146 | 12/12 |
| 0,5 | Crédit | 0,08219 | 6,84e−31 | −0,048 | 12/12 |
| 0,5 | Déplacement | 0,09269 | 6,02e−31 | −0,073 | 12/12 |
| 0,5 | Permutée | 0,11299 | 5,14e−31 | −0,140 | 384/384 |
| 0,9 | Crédit | 0,05450 | 1,40e−23 | 0,087 | 12/12 |
| 0,9 | Déplacement | 0,07418 | 1,44e−23 | 0,041 | 12/12 |
| 0,9 | Permutée | 0,12303 | 2,90e−21 | −0,121 | 384/384 |
| 1 | Crédit | 0,04926 | 4,59e−21 | 0,136 | 12/12 |
| 1 | Déplacement | 0,07157 | 4,77e−21 | 0,084 | 12/12 |
| 1 | Permutée | 0,13056 | 1,72e−18 | −0,099 | 332/384 |

La MSE ancienne médiane avant la phase 2 est de 0,0001544 sous bruit. La perte d’acquis reste donc substantielle. À force 0,9, le premier passage du seuil arrive aux pas médians 260 pour le crédit et 259,5 pour le déplacement. La MSE ancienne médiane à ce passage vaut 0,05388 et 0,07380 respectivement. À chacune des trois forces, le crédit obtient une MSE ancienne plus faible que le déplacement et que la médiane permutée dans chacun des douze flux, aux deux points de comparaison. Pour la comparaison au seuil, les médianes conditionnent sur les placements ayant atteint ce seuil. À force 1, les 52 échecs sont donc rapportés séparément. Une MSE nouvelle médiane minuscule peut masquer ces échecs. Les différences entre valeurs proches de la précision numérique ne sont pas des effets d’acquisition interprétables.

En phase 1 propre, deux poids seulement bougent et leurs trajectoires sont identiques. La réduction d’erreur face aux placements permutés teste l’utilité du placement des facteurs, mais le crédit ne peut pas se distinguer du déplacement. À force 1, le crédit et le déplacement donnent tous deux une MSE ancienne de 0,07031 et une marge ancienne positive. Les poids initialement nuls des sorties concurrentes sur les entrées anciennes restent plastiques. Geler les deux poids actifs ne suffit donc pas à figer les anciennes réponses. Sans recouvrement, les réponses anciennes restent inchangées et certaines permutations peuvent néanmoins bloquer l’acquisition en gelant ses coordonnées utiles.

Le bruit rend les gradients et déplacements dissociables. Cela donne un contraste utile, mais le bruit est stationnaire, le recouvrement est fixé, le code de chaque tâche est imposé et les sondes reprennent quatre codes propres. La meilleure modulation de ce banc peut s’expliquer par sa géométrie et ses trajectoires de gradient. Pour distinguer la qualité du classement de la forme des scores, on peut attribuer les mêmes valeurs par rang de crédit et par rang de déplacement, dans plusieurs géométries de tâches indépendantes. Une amélioration de préservation à acquisition comparable aurait alors une interprétation plus précise.

## Audit du laboratoire autonome

Sources examinées localement. Le rejeu HTML couvre la session 002. Le journal d’exploitation dans `forum/CLAUDE.md` documente une session 001 interrompue avant le verdict et sans rapport final. L’arrêt exact reste indéterminé. La sortie exploitable de 002 comprend un refus avant exécution et un extrait d’un banc historique. Le rejeu numérique ci-dessous a été effectué sur la copie locale, sans accès aux fichiers bruts ni validation du manifeste de la VM.

| Point contrôlé | Conclusion de l’audit |
|---|---|
| Sens des MSE | Le Critique a lu « avant/après », puis a retiré sa conclusion d’amélioration. Le code établit que les deux sondes sont effectuées **après la phase 2**, sur des tâches différentes. À recouvrement 0,75 dans les bases changées, `axes_fournis` détériore même les deux MSE médianes face à `baseline`. Comparer ancienne et nouvelle au sein d’un bras ne donne aucun effet du traitement. |
| Nombre et nature des conditions | Le verdict final a maintenu l’affirmation de deux conditions et laissé ouverte l’interprétation « axes = importance ». `axes_fournis` gèle les colonnes fixes 0 et 1 dans la base courante. Le code a **sept** conditions, dont un témoin diagonal construit par activité et un projecteur aléatoire fixe de rang 2, omis de l’extrait affiché. Ces témoins ne sont pas des modulations synaptiques à facteurs identiques. Le banc ne calcule aucun crédit par connexion ni score de déplacement. Le code de restitution du forum limite la sortie présentée à un extrait. |
| Portée du rejeu | 364 lignes = 13 bases × 4 recouvrements × 7 conditions. Les 387 contrôles sont des assertions numériques, dont équivariance, compatibilité et conservation. Le résumé ne porte que sur 12 bases changées à recouvrement 0,75. Ce sont des recodages du même problème, sans indépendance statistique. Les MSE des deux bras cités dans le rejeu sont retrouvées localement à l’arrondi près, la MSE nouvelle de référence étant du niveau du bruit numérique. Le bruit de ce banc historique ne touche que le canal statistique du diagnostic. |
| Audit de signe refusé | Le rejet établit une incompatibilité d’interface. Le verdict a repris à tort l’explication « post-traitement dépendant d’un run antérieur ». Le script repart de zéro et entraîne ses poids sur 1 000 exemples. Il ne lit aucune donnée d’un run antérieur. Il fixe sa destination et exige qu’elle n’existe pas. Le signe se déduit aussi de la règle écrite, même lorsqu’un outil refuse de lancer le script. |
| Acquisition comparable | Une précision de classification à 85 % est inadéquate pour une sonde de deux codes fixes. Un premier passage à un seuil de MSE n’égalise pas les budgets ni les quantités d’information acquise. Il faut publier les deux erreurs à budget fixe, puis rapporter le temps et l’erreur ancienne au seuil commun, échecs inclus. |
| Provenance | L’empreinte citée atteste au mieux l’intégrité des artefacts auxquels elle se rapporte. Le rejeu numérique confirme les ordres de grandeur et la structure expérimentale, sans identifier bit à bit l’exécution distante. Un compteur de contrôles ou un statut de passage ne valide ni l’attribution des bras ni l’inférence scientifique. |

Le laboratoire a correctement retiré sa conclusion d’amélioration et reconnu que son exécution ne répondait pas à la question de mission. L’apport de cet audit est de trancher les définitions et les conditions en lisant et rejouant le code, et de corriger les affirmations restées dans le verdict.

## Suite du programme et rôle de l’audit

Le banc associatif reste un étalon de mesure de l’interférence. Deux pistes expérimentales sont maintenues à côté de lui.

- **Petits assemblages neuronaux.** Reprendre les sondes de régime et de séquence du banc existant. Comparer deux petits assemblages récurrents faiblement couplés à une organisation de même taille et à budget de connexions apparié. Un court stimulus dans le premier, suivi d’un délai sans entrée, doit permettre une réponse mesurable au second stimulus. Mesurer ensemble discrimination de l’ordre sur séquences tenues à part, persistance, activité spontanée et robustesse à une perturbation. Comparer à la suppression du couplage et à une attribution permutée de ses connexions. Tenir les entrées et la lecture constantes. Ce protocole reste à exécuter.
- **Apprendre à apprendre.** Sur ces assemblages, apprendre une règle de modulation à partir d’une famille de tâches séquentielles. Figer ensuite la règle et comparer son adaptation sur des tâches nouvelles, avec nouveaux ordres et nouvelles associations, à une règle fixe choisie sur les mêmes données de développement. Apparier supervision, nombre d’exemples et budget de mises à jour. Mesurer les exemples jusqu’au seuil, l’erreur à budget fixe et la rétention après adaptation, avec une famille de transfert tenue hors sélection. Apprendre deux associations de suite ou recevoir un identifiant de tâche n’établit pas un gain de transfert. Ce protocole reste à exécuter.

Le laboratoire peut choisir et exécuter ses prochains protocoles. L’auditeur intervient sur les revendications qui changeraient le programme ou le statut d’une hypothèse. Pour chacune, il vérifie la définition des métriques et des bras sur le code, refait un contrôle indépendant, puis consigne les écarts et la portée de la preuve. Le présent essai fournit un point de comparaison externe. Aucun statut du registre ni réglage du forum n’a été modifié.

## Reproduction

Depuis `forum/recherche-ia/banc`, avec Python 3.11 et NumPy 2.4.6, dans l’environnement Python de son choix.

```bash
python3 -m pip install numpy==2.4.6
python3 importance_synaptique.py --out /tmp/importance-006-rejeu
python3 protection_apprise.py --out /tmp/protection-006-rejeu
```

Les dossiers de destination doivent être neufs. Le premier script écrit les mesures conjointes, les scores, les attributions et la configuration avec empreintes des sources. Un second lancement local a reproduit ces trois fichiers à l’identique. Le second script reproduit le banc historique, dont le résumé complet du rejeu local est conservé avec les données de l’essai.

- [Code de l’essai](banc/importance_synaptique.py)
- [Mesures conjointes et temps au seuil](banc/resultats-importance-006/mesures.csv)
- [Scores, convention de signe et attributions](banc/resultats-importance-006/scores.json)
- [Configuration et empreintes](banc/resultats-importance-006/configuration.json)
- [Résumé complet du rejeu local](banc/resultats-importance-006/rejeu-labo-local.json)
