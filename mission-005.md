# Mission005 — Préserver sans figer : bruit, coût et organisation

## Intention
Recherche exploratoire sur unités et organisations neuronales, horizon apprentissage/raisonnement général, aucune architecture présupposée. Les petits bancs actuels servent d'instruments et de contrôles, pas de résultat final. Revenir progressivement vers des mécanismes et assemblages en explicitant toute information donnée par le concepteur.

## MODÈLE CANONIQUE
### Question exacte
> Quel prochain petit essai permettrait de préserver des acquis utiles malgré le bruit, sans bloquer toute plasticité et sans supposer un calcul global gratuit ?
### Invariants
I1. Les codes et cibles des essais sont imposés ; aucune représentation ni autonomie générale n'est apprise.
I2. Projection calculée sur statistiques d'activité n'est pas synonyme de règle neuronale locale ou de nouveauté.
I3. Conservation exacte de toute variation et conservation fonctionnelle d'un acquis sont des exigences distinctes.
I4. Tous les coûts, informations, seuils, frontières de tâche et ressources supplémentaires doivent être déclarés.
I5. Les conclusions distinguent données calculées, propriété analytique, hypothèse et protocole non exécuté.
### Hors périmètre
- Catalogues d'outils, pseudo-spectre obligatoire, revendications de découverte cérébrale ou d'intelligence générale.

## Accès
Archive VM sous recherche-ia/recherche/campagne-003/, code et données avec empreintes. Les outils des agents ne lisent ni fichiers locaux ni exécutent Python. Le compte rendu ci-dessous est fourni par le coordinateur. Ne prétendez pas avoir inspecté ou répliqué les données. Demander un recalcul précis s'il est décisif. Répéter une interprétation n'est pas une confirmation indépendante.

## Corrections prioritaires des cycles précédents
Le gel de colonnes anciennes n'empêche PAS l'acquisition nouvelle quand des composantes restantes peuvent compenser : la solution simultanée le montre, les essais la réalisent. Projection sur complément ancien et gel de colonnes sont équivalents dans la base alignée ; cette équivalence ne réfute pas le mécanisme. Réduire tous les taux uniformément n'est pas protéger sélectivement. Les assertions « tanh décale un point fixe nul sans biais », « sigma(x)−.5 a un biais constant », « ajouter A→B change forcément le spectre » sont fausses dans les bancs concernés ; ne pas les recycler depuis mémoire. Les claims bibliographiques non lus des cycles003/004 ne sont pas établis.

## Banc source, commun aux nouveaux essais
Quatre entrées, deux sorties, huit poids C. Cibles et codes imposés. Phase1 :1000exemples alternés e0->[.5,0],e1->[0,.5]. Phase2 :2000exemples nouveaux u2=a e0+b e2 ->[0,.5],u3=a e1+b e3 ->[.5,0], b=sqrt(1−a²), a0/.25/.5/.75. Chaque code norme1. Une matrice C* satisfait simultanément les quatre associations : colonnes [.5,0],[0,.5],[−.5a/b,.5/b],[.5/b,−.5a/b]. La compatibilité est vérifiée. Delta: ΔC=.05 outer(cible−C@u,u). Sonde : poids figés, état nul,12pas y'=.75y+.25tanh(C@u). Mesures MSEpréactivation et marges ancienneETnouvelle.
Dans campagne002 sans protection, a.75, MSEancienne=.1098633 et margeancienne−.1385004 malgré acquisition nouvelle. Le rejeu réduit la dégradation mais fournit d'anciens exemples/cibles ; il n'est pas une consolidation autonome démontrée.

## Vérification locale suite au forum004
Neuf conditions ×quatre recouvrements, poids bornés[-1,1]. Gel des bonnes colonnes0/1 : MSEancienne6.61e−24, nouvelle1.20e−20 àa.75. Réduction de plasticité.2 sur ces colonnes : ancienne.0145274,nouvelle1.17e−25. RéductionUNIFORME.2 : ancienne.1098538,nouvelle3.64e−10. Six gels de deux colonnes exhaustifs, pas une graine de masque choisie.37contrôles analytiques. Les mauvaises protections peuvent saturer àa.25 : événements comptés. Liste des colonnes fournie par concepteur, pas apprise.

## Nouvel essai exécuté : estimation de protection et changements de base
S=(X^T X)/1000 sur les1000anciennes entrées. C'est un SECOND MOMENT NON CENTRÉ, pas covariance centrée : ici la version centrée serait rang1 et omettrait la moyenne. Sélection des valeurs propres>1e−8*lambda_max, projecteurP sur espace sélectionné. Le sous-espace ancien est rang2 dans cet exemple propre.
Règle nouvelle : ΔC=.05 outer(cible−C@u,u@(I−P)), aucun rejeu. P ne consulte pas les anciennes cibles ; leur supervision est toujours requise pour apprendre C. Frontière de phase et seuil fournis ; P figé avant phase2.
Comparaison sur identité et12changements de base orthogonauxR (réflexions possibles), u'=Ru, C'=CR^T. Ce sont des versions d'un même problème, pas12preuves statistiques indépendantes. Il s'agit des dimensions des CODES, pas des positions spatiales de neurones.
Sept conditions :aucune protection,axes0/1 fixes non transformés,gel de2axes plus actifs individuellement,projection estimée parS,oracle transformé,sous-espace aléatoireFIXE de rang2,taux uniforme.2. Avec4recouvrements :364conditions. Pas de clipping dans CET essai, changement de modèle déclaré car les bornes par coefficient dépendent des axes. Maximum des poids enregistré.
Àa.75 sur12bases changées, médianes MSEancienne/nouvelle :
- aucune : .1098633 /2.29e−31 ;
- axes0/1 fixes : .3517454 /1.98e−5 ;
-2axes de plus forte activité : .0940183 /.0006013 ;
-P estimé surS : 6.62e−24 /1.20e−20 ;
-oracle transformé :6.61e−24 /1.20e−20 ;
-projecteur aléatoire : .2812973 /8.93e−6 ;
-taux uniforme réduit : .1098538 /3.64e−10.
Contrôles d'équivariance, compatibilité, conservation des réponses anciennes et égalitéPestimé/oracle passent (387assertions plus contrôles de rang). La projection fonctionne par construction dans cet exemple propre ; aucune nouveauté démontrée.
Coûts : S4x4 etP4x4 supplémentaires, estimation batch et décomposition spectrale GLOBALes. Pas de règle synaptique locale implémentée. Une différence avec la diagonale teste aussi une différence de ressources et de calcul.

## Limite testée
Quand le flux statistique couvre quatre directions, protéger exactement les quatre implique I−P=0. Contrôle construit avec quatre vecteurs de base, pas entraînement successif de quatre tâches démontré.
Diagnostic séparé : bruit gaussien sigma.001/.01/.1 ajouté seulement aux observations utilisées pour calculerS, sans réentraîner les poids initiaux. Pour39combinaisons(base,sigma), seuilrelatif1e−8 sélectionne rang4 ; norm2(I−P)<=1.44e−15. Ce n'est pas un test du système complet appris sur données bruitées. Le seuil choisi est trop strict pour ignorer ces petites directions. Pas de comparaison de seuils robustes exécutée.
Conserver la moyenne/variance d'une entrée ne prouve pas sa pertinence pour une tâche. Protéger toute activité peut figer des fluctuations sans importance ; choisir les directions par utilité pourrait exiger des informations et un coût nouveaux. Il faut mesurer le compromis et éviter de contourner ce problème par un oracle caché.

## Trois tours
Tour1 : chacun choisit une interprétation à critiquer ou un recalcul décisif. Le documentaliste situe au plus2sources primaires réellement consultées en précisant section/abstract, apport et limites. Aucun claim sur article non lu ; aucun catalogue d'acronymes.
Tour2 : proposer au total au plus3petits essais qui confrontent des explications. Possibilités à discuter, pas imposées : seuil/protection souple et budget fonctionnel ; approximation locale ou par petits assemblages ; signal d'utilité ou relecture autonome comparé à un témoin informativement équivalent. Ne pas choisir le seul réglage qui connaît la variance du bruit. Préciser exactement ce que chaque connexion/module sait et stocke ; éviter le mot « local » si une projectionglobale reste nécessaire.
Tour3 : bilan du Critique fiable/plausible/invalide/recalcul requis, une expérience prioritaire et une alternative, critères ancienETnouveau, budget modeste, cas nul et échec, informationsduconcepteur et désaccords. Évaluer aussi ce que la protection bloque et ce qui arrive lorsque les directions disponibles s'épuisent. Le Critique n'est pas autorité finale ; ses affirmations doivent être testables.
Réponses<=450mots, sans grande table, FIN_CONTRIBUTION. Dernier Critique<=650mots. Le coordinateur local vérifie et exécute ensuite. Ne pas présenter la réussite d'un étalon ou une répétition entre agents comme validation d'une organisation générale.
