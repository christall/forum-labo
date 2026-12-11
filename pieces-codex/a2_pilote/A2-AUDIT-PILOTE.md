# A2 — Audit du pilote et reproduction

**Verdict.** La scission observée en F3 et les refus sont reproductibles. Le transfert reçoit uniquement un graphe entier et des incidences fixes vers les ports. La preuve manquante concerne sa valeur scientifique : l’unique division produit le même graphe que son témoin aléatoire et les lésions ne localisent aucune paire spécialisée. [Décision](A2-DECISION.md) · [Rapport chiffré](A2-RESULTATS-PILOTE.md)

## Périmètre et chronologie

Les deux CLAUDE.md et les six documents de recherche demandés existent aux emplacements indiqués. La séparation du thème, la vérification des chiffres dans les archives et la préservation du moteur partagé s’appliquent. Les sources de P02 établissent que certains bras n’ont pas le même nombre de liens ; P04 fournit un précédent de destruction à degrés conservés ; P10 dispose d’une lecture apprise sur un récurrent fixe ; N02 possède un témoin intégré algébriquement équivalent ; S07 mesure une sélection de motifs logiques à lecteur réinitialisé. Ces résultats ont servi à choisir les contrôles, sans fournir d’exemples au réseau A2. Les sources primaires consultées sont le [banc initial](../banc/banc.py), les [matrices géométriques](../banc/resultats-geometrie-001/matrices.csv), le [réservoir](../banc/assemblages_memoire.py), les [voies mémoire/réaction](../banc/cooperation_temporelle.py) et le [contrôle à préférence symbolique](../architectures_evolutives/prior.py).

1. Le protocole de préparation a été réduit à une scission par lignée, deux familles de développement et huit lignées par famille. Le document technique énonce le sous-budget et les règles d’arrêt.
2. Les 18 tests, dont des tests d’échec, ont été exécutés, puis le cas de démarrage sur circuit contrôlé. Les résultats en sont archivés séparément.
3. Le manifeste fixe les neuf pièces qui déterminent le modèle, les mondes, la décision et le déroulement. Le pilote vérifie ces empreintes au démarrage. La configuration et les seuils de scission sont identiques dans les 16 lignées.
4. Les données d’apprentissage, mesures et propositions sont archivées par lignée avec les graines et noms de phase. Le tirage du parent appartient au coordinateur ; ses sources et destinations sont les seules cellules utilisables par la décision locale. Toutes les occasions sont conservées, même sans partage évaluable.
5. L’admission à 16 lignées par famille était conditionnelle. En développement, les deux familles ont zéro succès conjoint. Le lot d’admission et les familles confirmatoires demeurent fermés. Les familles de D2 n’ont pas été ouvertes. Les analyses descriptives et les vérifications ajoutées après les mesures n’ont pas modifié le code gelé.

[Gel préalable](gel.json) · [Règle d’ouverture](A2-PILOTE-TECHNIQUE.md) · [Sorties unitaires](tests-unitaires.log) · [Démarrage](demarrage.json)

## Contrôles réalisés et limites

| Attribution à vérifier | Contrôle effectivement exécuté | Résultat et portée |
|---|---|---|
| Les poids et l’état produisent les sorties | Tests de dynamique, apprentissage effectif, différences finies du gradient avec cibles auxiliaires détachées et troncature. Rejeu de la formation depuis les observations archivées. | Tous les contrôles unitaires passent ; les poids finaux de chaque source A2 et neutralisée sont retrouvés bit à bit. |
| Le conflit et les adresses sont appris sur les traces de construction | Le lecteur indépendant réajuste la crête par moindres carrés augmentés, reconstruit le séparateur depuis les résidus de construction et les affectations depuis le gain par destination. Il recalcule les erreurs du parent, du partage et du partage inversé sur le futur archivé. | Les décisions se retrouvent dans les journaux A2 et neutralisés. Les dates admissibles sont fournies et le choix du parent est aléatoire. Le réseau apprend la séparation et l’affectation des sorties dans la classe fournie. |
| Le futur est indépendant de l’ajustement, les cibles restent les mêmes | Deux épisodes aux graines distinctes, chacun redémarrant du même état neuronal nul. Poids du parent gelés pour les deux séries. Le rejeu inverse les requêtes de lecture et reconstitue les traces et cibles internes avant tout changement du graphe. | 502 fenêtres, 134 820 valeurs cibles de voisins reproduites exactement sur A2 et le neutralisé réunis. Remplacer les cibles de validation ou réemployer l’identifiant de construction fait échouer l’audit. |
| La topologie a réellement changé, dans l’enveloppe prévue | Reconstitution du jeu d’arêtes avant/après, des degrés du graphe détruit, de la taille finale fixe et du nombre de sorties du témoin aléatoire. | En F3-03, un destinataire change de cellule émettrice et six liaisons d’entrée sont copiées. Tous les bras respectent leurs plafonds d’unités, d’arêtes et de coût logique. |
| Le descendant ignore les connaissances de son parent | Le lecteur indépendant reconstitue tous les poids initiaux et les huit premières prédictions des 384 apprentissages à partir du graphe renommé, de la graine neuve et des entrées publiques. Test unitaire supplémentaire : altérer les poids et l’état source après export. | Les empreintes des poids reconstruits correspondent aux 384 états initiaux. Un champ supplémentaire dans le graphe est refusé. Les biais, les poids d’entrée et de lecture et les paramètres de message suivent la même règle d’initialisation dans chaque bras. Aucun séparateur ni constante de routage hérités. |
| Les identifiants cellulaires ne constituent pas un canal fonctionnel caché | Permuter ensemble poids, arcs, auxiliaires et états ; comparer les prédictions sur quatre épisodes dédiés par lignée. | Écart absolu maximal 4,45 × 10⁻¹⁶ (borne arrondie vers le haut). Les bras cibles de même taille utilisent la même permutation aléatoire. Le nombre d’unités et les degrés sont des informations autorisées. |
| Les métriques proviennent de prédictions réellement émises | Recalcul indépendant des variances par requête, des 64 émissions préquentielles, des cinq sondes fraîches et du premier franchissement ou de sa censure. Les sorties sont émises avant l’actualisation de fin de bloc. | 16 lignées × six graphes × quatre initialisations. Pour un même graphe et une même graine, les prédictions des bras identiques concordent. Ni les variantes ni les copies ne sont traitées comme des réplications scientifiques indépendantes. |
| Une lésion indique un rôle distinct | Recalcul des quatre coûts de lésion d’une paire sur le lot de localisation, puis des quatre sur le lot futur, à partir du réseau source rejoué et des données brutes. | Huit coûts élémentaires retrouvés. L’effet de chaque lésion touche les deux fonctions, et aucun couple témoin apparié n’est disponible. L’essai ne fournit pas la double dissociation demandée. |
| Un fichier altéré ne suffit pas à produire un résultat | Cinq corruptions injectées sur des copies en mémoire : prédiction, champ caché du graphe, réutilisation de validation, fausse variance et cibles locales modifiées. | Cinq contrôles refusent les données altérées. Les archives originales ont été conservées. |
| Un rejeu déterministe retrouve les mêmes résultats | Relance complète de la première lignée F1 et de la lignée divisée F3. Comparaison de tous les tableaux et de toutes les sorties scientifiques, hors chronométrages machine. | **301** tableaux identiques pour F1-00 et **281** pour F3-03 ; mêmes prédictions, refus, scission et lésions. Ces deux rejeux ne changent pas l’effectif de seize mondes. |

Le lecteur principal a été écrit indépendamment du calcul de synthèse et n’importe ni le réseau ni le générateur. Le second vérificateur utilise le noyau récurrent gelé, avec une boucle de rejeu distincte. Ces contrôles testent des erreurs différentes. Ils ne constituent pas une réplication par une équipe extérieure. [Lecteur indépendant](audit.py) · [Audit et injections](audit-developpement.json) · [Rejeu intégral des traces](verifier_traces.py) · [Résultat du rejeu](audit-traces.json)

**Écarts dont dépend l’interprétation.** Le pilote simule les messages de voisinage en offrant au calcul local une vue limitée de la trajectoire du réseau central, enregistrée par l’évaluateur. Il ne mesure pas des communications sur un matériel distribué. Les deux têtes de sortie et la dynamique linéaire des mondes sont fournies. Le test externe frais change les cibles en gardant la physique source. La pénalité réserve une place et des liaisons ; le coût logique et les octets numériques persistants ne comptent pas la mémoire totale de Python. La scission du circuit utilise le séparateur comme petite déviation initiale de la fille. Le prédicteur conditionnel validé localement et le récurrent installé sont ainsi deux calculs distincts. Leur écart motive la mesure externe avant/après. Enfin, les sondes réutilisent les mêmes épisodes à plusieurs budgets sur des copies sans retour d’information à l’apprenant.

## Reproduction locale

Depuis le dossier contenant ce rapport. NumPy 2.4.6 est déjà disponible sur cette machine dans le chemin ci-dessous. Dans un environnement local où NumPy et Matplotlib sont déjà installés, le chemin de dépendances peut être omis. Les commandes écrivent dans des répertoires neufs. Aucun service extérieur n’intervient.

~~~bash
export PYTHONPATH=/tmp/recherche-ia-banc-deps
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c EMPREINTES.sha256
python3 -B -m unittest discover -v
python3 -B demarrage.py
python3 -B experience.py developpement runs/rejeu-personnel
python3 -B audit.py runs/rejeu-personnel
python3 -B verifier_traces.py runs/developpement --repeats runs/rejeu-personnel/F1-00.json.gz runs/rejeu-personnel/F3-03.json.gz
python3 -B synthese.py runs/rejeu-personnel --sortie mesures-rejeu
~~~

Chaque paire de fichiers `.json.gz` et `.npz` contient respectivement les décisions/mesures et les entrées, requêtes, cibles émises et blocs de traces correspondants. Le script de synthèse régénère les valeurs par famille, les coûts et la figure à partir de ces journaux. Les empreintes permettent d’identifier les fichiers de cette livraison. Les temps restent des mesures locales dépendant de la machine. [Inventaire d’empreintes](EMPREINTES.sha256) · [Mesures par lignée](runs/developpement/) · [Synthèse automatique](synthese.py)
