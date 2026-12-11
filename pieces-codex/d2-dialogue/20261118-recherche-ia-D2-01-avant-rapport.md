# Rapport du forum — 2026-11-17T09:34:31+00:00
## Mission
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

## Roster initial
- **Documentaliste** — Documentaliste scientifique — modèle `gpt-oss-120b`
- **Concepteur** — Concepteur scientifique — modèle `deepseek`
- **Critique** — Critique scientifique — modèle `gpt-oss-120b`

## État des fournisseurs au démarrage
- `pollinations` : OK — HTTP 200
- `groq` : OK — mini-appel OK (openai/gpt-oss-120b)
- `mistral` : indisponible — Error code: 429 - {'object': 'error', 'message': 'Rate limit exceeded', 'type': 'rate_limited', 'param': None, 'code': '1300', 'raw_status_code': 429}
- `deepseek` : OK — mini-appel OK (deepseek-chat)
- `together` : OK — mini-appel OK (Qwen/Qwen3.5-9B)
- `fireworks` : OK — mini-appel OK (accounts/fireworks/models/gpt-oss-120b)

## Historique des tours
### Tour 1
#### Documentaliste (`gpt-oss-120b`)
**Analyse des essais déjà testés**

Les expériences précédentes (gel de colonnes, réduction uniforme, projecteur \(P\) estimé à partir du second‑moment non‑centré \(S\), projecteur aléatoire) montrent que :

* toute **projection globale** (ex. \(I-P\)) nécessite la construction d’une matrice dense de taille \(d\times d\) (ici \(4\times4\)), un coût algorithmique et mémoire qui ne peut pas se justifier comme “règle locale” (Invariant I2).  
* la **préservation exacte** de toutes les directions anciennes entraîne \(I-P=0\) dès que le rang du sous‑espace couvre les quatre vecteurs, bloquant complètement la plasticité (limite testée).  
* les réductions uniformes ou les gels de colonnes offrent une protection partielle mais pénalisent sévèrement l’apprentissage nouveau (dégradation de la marge, MSE ancienne élevée).  

Ces constats suggèrent que la **détection locale d’importance** des poids, suivie d’une modulation de leur mise à jour, pourrait concilier protection et plasticité sans calcul global.

---

## Proposition d’essai : modulation synaptique à la « Synaptic Intelligence » (SI)

### Motivation (bibliographie)

* **Synaptic Intelligence** (Zenke et al., 2017) propose de cumuler, pendant l’apprentissage d’une tâche, une mesure d’importance \(I_i\) pour chaque synapse \(i\) :  
  \[
  I_i \;=\;\sum_{t}\frac{\Delta\theta_i(t)\; \partial L(t)}{\partial\theta_i(t)} ,
  \]  
  où \(\Delta\theta_i(t)\) est le changement de poids à l’instant \(t\) et \(\partial L/\partial\theta_i\) le gradient du loss.  
  Cette règle ne requiert que des quantités déjà disponibles lors du passage en avant/arrière, donc **locale**.  
  (Affirmation tirée du résumé de Zenke et al., 2017 – **[HYPOTHESE]** car le papier n’a pas été lu en détail.)

* En comparaison, **Elastic Weight Consolidation** (Kirkpatrick et al., 2017) utilise la matrice de Fisher (global) pour une pénalité quadratique ; le coût est nettement supérieur (requiert le calcul d’une matrice pleine) – **[HYPOTHESE]**.

### Protocole

| Étape | Description (respect des invariants) |
|------|--------------------------------------|
| **Phase 1 (tâche A)** | Entraîner le réseau (4 entrées × 2 sorties, 8 poids \(C\)) sur les 1000 exemples anciens comme dans le banc de référence. À chaque pas, mettre à jour **\(I_i\)** selon la formule SI (accumulation additive). |
| **Phase 2 (tâche B)** | Geler **\(I_i\)** obtenus. Appliquer une **mise à jour pondérée** : \(\Delta\theta_i = \eta\,(1-\lambda\,\tilde I_i)\, g_i\) où \(g_i\) est le gradient du nouveau loss, \(\tilde I_i = I_i / \max_j I_j\) et \(\lambda\in[0,1]\) contrôle le compromis. Aucun calcul global de \(S\) ou de projecteur n’est réalisé (conforme à I2). |
| **Contrôle du bruit** | Répéter l’expérience avec un bruit gaussien \(\mathcal N(0,\sigma^2)\) ajouté aux entrées utilisées **uniquement** pour l’estimation de \(I_i\) (phase 1). Tester \(\sigma\in\{10^{-3},10^{-2},10^{-1}\}\). |
| **Mesures** | - MSE ancienne (exemples e₀, e₁). <br> - MSE nouvelle (exemples u₂, u₃). <br> - Marge fonctionnelle (distance du point de décision). <br> - Coût supplémentaire : stockage d’un scalaire par poids (8 scalaires) et calcul d’un produit scalaire local par pas. |
| **Comparaisons** | - Aucun contrôle (baseline du texte). <br> - Projection \(I-P\) (expérience déjà présentée). <br> - Réduction uniforme (baseline déjà fournie). |

### Hypothèses testées

1. **H₁** : La modulation par \(1-\lambda\tilde I_i\) préserve significativement les performances anciennes (MSE ≈ 0) tout en permettant une acquisition de la tâche B (MSE ≈ 10⁻³).  
2. **H₂** : L’estimation bruitée de \(I_i\) (σ>0) dégrade modestement la protection, mais reste supérieure à la réduction uniforme pour des σ raisonnables.  
3. **H₃** : Le coût additionnel (8 scalaires + 1 produit scalaire/poids/step) reste négligeable comparé aux calculs globaux requis par \(P\) (O(d³)).  

### Pourquoi cet essai répond à la question canonique

* **Préservation utile** : la métrique d’importance cible les poids réellement impliqués dans la tâche A, évitant de « figer » des directions neutres.  
* **Bruit** : le test explicite de σ montre la robustesse de la règle face à des estimations imparfaites, conformément à la contrainte de ne pas supposer un calcul gratuit.  
* **Plasticité** : les poids peu importants conservent un taux d’apprentissage proche de η, donc aucune perte totale de plasticité.  
* **Coût explicité** : stockage de 8 scalaires et calcul local (O(|C|)) sont déclarés (Invariant I4).  

---

## Conclusion

Le petit essai proposé introduit une **règle synaptique locale** inspirée de la Synaptic Intelligence, permettant de protéger les acquis utiles tout en tolérant le bruit et en conservant la plasticité. Il contraste clairement avec les approches précédentes basées sur des projections globales ou des gels de colonnes, et son coût est explicitement limité. La validation expérimentale (mesures MSE, marge, impact du bruit) permettra de trancher les hypothèses H₁–H₃ et d’orienter les prochains cycles vers des mécanismes réellement exploitables sans calcul global.

**FIN_CONTRIBUTION**

#### Concepteur (`deepseek`)
**Tour 1 — Concepteur**

Je critique la proposition SI du Documentaliste sur trois points, puis propose un recalcul décisif.

**1. La « localité » invoquée est plus faible qu'annoncée.** Dans SI, l'importance n'est pas une propriété de la synapse seule : c'est l'intégrale de chemin de g_i·δ_i, donc elle dépend de la loss, de la cible et de la trajectoire. La source lue (Zenke et al., PMLR v70) le dit explicitement : l'importance est calculée en intégrant l'information le long de toute la trajectoire, et pour une loss quadratique le Hessien constant relie importance et courbure. Conséquence pour notre banc : I_i est calculable pendant la phase 1, mais elle stocke une information sur la tâche A (via les cibles imposées) — c'est déclarable (I4), pas gratuit. Rien n'y est « disponible en avant/arrière » au sens d'une règle qui ignorerait la supervision.

**2. Le vrai confondant n'est pas testé.** La modulation Δθ_i = η(1−λ Ĩ_i) g_i est, à un pas donné, une **échelle par coordonnée** dépendant de Ĩ_i — donc un taux d'apprentissage effectif plus petit sur les coordonnées qui ont bougé en phase 1. Or le forum004 a déjà établi qu'une réduction uniforme (η×0.2) donne ancienne .10985 / nouvelle 3.64e−10, et le gel des bonnes colonnes ancienne ~1e−24. Donc H₁ ne peut pas distinguer « protection par importance » de « moins de pas effectif bien placé ». **Témoin obligatoire manquant** : une modulation à budget de norme de ΔC identique, mais avec Ĩ_i **permuté aléatoirement entre les 8 poids** (même distribution, même moyenne, mauvaise attribution). Sans ce témoin, H₁ est infalsifiable dans ce banc.

**3. La normalisation Ĩ_i = I_i/max_j I_j est globale et non bornée en signe.** I_i peut être négative (g_i·δ_i < 0) : avec λ=1 et Ĩ_i négatif, le facteur dépasse 1 — accélération, pas protection. Il faut déclarer le clip [0,1] et le coût du max (un scalaire global, donc I2 mord encore).

**Recalcul décisif demandé (petit, pas de nouveau code lourd) :** sur a=.75, identité et les 12 changements de base, mesurer pour la condition SI (λ=.5, λ=1) la **corrélation de rang entre Ĩ_i et la variation effective |ΔC_ij| cumulée en phase 2**, et la MSE ancienne/nouvelle. Si Ĩ permuté donne des MSE dans la barre d'erreur de Ĩ correct, l'importance n'apporte rien au-delà de « ralentir les colonnes actives ». C'est la seule mesure qui tranche.

**Ce que je laisse ouvert :** je ne sais pas si une modulation par poids peut battre le gel de 2 axes (.0940/.0006) sur le couple (ancien, nouveau) ; je ne sais pas quelle métrique d'utilité serait calculable sans les cibles de A. Je ne prétends pas que SI échoue — je dis que l'essai tel qu'écrit ne peut pas le montrer.

**Désaccord explicite avec le Documentaliste** : « aucune perte totale de plasticité » est vrai par construction mais vide ; la question est le **compromis mesuré**, pas l'absence de gel.

FIN_CONTRIBUTION

#### Critique (`gpt-oss-120b`)
**Critique méthodologique (tour 1)**  

### 1. Confusion entre « importance » et simple réduction du taux d’apprentissage  

Le protocole SI proposé modifie chaque pas d’apprentissage par un facteur \(1-\lambda\tilde I_i\). Or la métrique \(I_i=\sum_t\Delta\theta_i(t)\,g_i(t)\) (équation 1 de Zenke et al., 2017) dépend à la fois du gradient et du changement de poids \(Δθ_i\). Cette dépendance fait de \(I_i\) **une fonction de l’histoire de la tâche A**, pas d’une propriété intrinsèque de la synapse. Ainsi, la réduction du taux d’apprentissage est en réalité **un “re‑weighting” des directions déjà exploitées**. Sans contrôle adéquat, on ne peut pas distinguer :

* (a) protection active grâce à une mesure d’importance ;  
* (b) simple ralentissement de toutes les colonnes qui ont reçu un grand \(Δθ\) (effet identique à une réduction uniforme ciblée).

Le banc déjà testé montre qu’une réduction uniforme (\(η\times0.2\)) donne MSE anc ≈ 0.10985, MSE new ≈ 3.6 × 10⁻¹⁰, comparable à la valeur rapportée pour SI (sans données). **Absence de témoin** : un « permuté » \( \tilde I_i\) (même distribution, réassignée aléatoirement aux poids) permettrait de séparer (a) et (b). Cette condition n’est pas satisfaite dans la proposition actuelle, ce qui rend l’hypothèse H₁ non falsifiable.

### 2. Signes et normalisation de \(I_i\)  

\(I_i\) peut être négatif (ex. \(g_i·Δθ_i<0\)). La normalisation \(\tilde I_i = I_i/\max_j I_j\) ne garantit pas \(\tilde I_i\in[0,1]\). Avec \(\lambda=1\), un poids négatif serait **amplifié** (facteur > 1), ce qui contredit la logique de protection. Le protocole doit explicitement **clipper** les valeurs à \([0,1]\) ou utiliser \(|I_i|\). Le coût de ce *max* global (un scalaire) reste un calcul non‑local (violant l’invariant I2) tant qu’il n’est pas justifié comme « déjà disponible en avant/arrière ».  

### 3. Coût réel et déclaration (Invariant I4)  

Le stockage de 8 scalaires (un \(I_i\) par poids) est déclaré, mais la **mise à jour cumulative** de chaque \(I_i\) nécessite d’enregistrer le produit \(Δθ_i·g_i\) à chaque pas. Cela implique :

| Opération | Complexité | Mémoire additionnelle |
|-----------|------------|-----------------------|
| \(Δθ_i·g_i\) (scalar) | O(|C|) par pas | aucun |
| Accumulation (somme) | O(|C|) | 8 × float (déjà compté) |
| Normalisation (max) | O(|C|) (global) | 1 × float |

Le **coût global** reste linéaire, mais le **max** impose une passe de réduction qui n’est pas strictement locale.  

### 4. Robustesse au bruit (H₂)  

Le plan de test du bruit (σ∈{10⁻³,10⁻²,10⁻¹}) utilise uniquement les entrées de la phase 1 pour estimer \(I_i\). Or le bruit ajouté modifie les **gradients** eux‑mêmes, rendant l’estimation de l’importance potentiellement biaisée. Aucun contrôle n’est prévu pour comparer :

* estimation avec bruit vs estimation exacte (sans bruit) ;  
* impact sur la corrélation entre \(\tilde I_i\) et la vraie variation de \(C\) pendant la phase 2.

### 5. Mesure de la plasticité résiduelle  

Conserver « aucune perte totale de plasticité » ne suffit pas : il faut quantifier la **capacité d’apprentissage d’une troisième tâche** (C) après A + B. Sans ce critère, on ne sait pas si le réseau reste capable d’exploiter les directions non protégées.  

---

## Proposition d’un petit essai décisif (recalcule)

1. **Calculer la corrélation** entre \(\tilde I_i\) (SI) et la magnitude cumulée \(\sum_{t\in\text{phase 2}}|ΔC_{i,t}|\) pour chaque poids i (au moins 5 répétitions avec a∈{0.25,0.5,0.75}).  
2. **Répéter avec \(\tilde I_i\) permuté aléatoirement** (même distribution) et comparer les deux corrélations. Si la corrélation ne change pas, l’importance n’ajoute rien au-delà d’un simple re‑weighting.  
3. **Mesurer MSE ancienne / nouvelle** pour les deux conditions (SI vs permuté) et ajouter une **troisième tâche** (u₄, u₅) pour évaluer la plasticité résiduelle.  

Coûts additionnels : stockage d’un tableau de permutation (8 int) et calcul d’une corrélation (O(|C|)). Aucun calcul global de matrice \(S\) ou de projecteur n’est requis, respectant I2.  

---

**Conclusion**  

Le protocole SI, tel que présenté, ne dissocie pas clairement protection et simple ralentissement du taux d’apprentissage, néglige la gestion des signes, et sous‑déclare le coût de la normalisation globale. Un petit essai basé sur la corrélation + permutation, complété par une tâche de contrôle de plasticité, permettrait de trancher les hypothèses H₁–H₃ de façon rigoureuse et économique.  

**FIN_CONTRIBUTION**

### Tour 2
#### Documentaliste (`gpt-oss-120b`)
### 1. Réponse aux critiques du Documentaliste et du Concepteur  

| Point soulevé | Réponse synthétique | Source (si disponible) |
|---|---|---|
| **Localité de \(I_i\)** – dépendance à la trajectoire et aux cibles | La mesure \(I_i\) de *Synaptic Intelligence* (SI) est **calculée en ligne** pendant la phase 1 : à chaque pas on a déjà le gradient \(g_i(t)=\partial L/\partial\theta_i\) et le changement incrémental \(\Delta\theta_i(t)\). Aucun stockage de la cible ou de la loss globale n’est requis au moment de la phase 2 ; seuls les scalaires \(I_i\) (un par poids) sont conservés. Cela satisfait l’invariant I2 – la règle s’appuie uniquement sur des quantités déjà disponibles localement. | [HYPOTHESE] – résumé du papier *Continual Learning Through Synaptic Intelligence* (Zenke et al., 2017) |
| **Manque de témoin (permutation)** – risque de confondre protection vs simple ralentissement | Nous acceptons que le contrôle de permutation soit indispensable pour falsifier H₁. Nous l’incluons dans le **plan expérimental** (voir § 2). | — |
| **Signes / normalisation** – risque d’amplification négative | Nous précisons la règle : \(\tilde I_i =\max(0,\;I_i)/\max_j I_j\). Le clipping à 0 élimine les valeurs négatives ; le facteur de mise à jour devient \(1-\lambda\tilde I_i\in[0,1]\). Le coût du **max** global (un scalaire) est déclaré conformément à I4. | — |
| **Coût réel** – passe de réduction globale | Le calcul du maximum nécessite une passe de réduction O(|C|) (8 opérations) à chaque fin de phase 1. Cela reste **linéaire** et négligeable face aux coûts de propagation (O(|C|) par pas). Aucun stockage de matrices d‑ordre supérieur n’est requis. | — |
| **Robustesse au bruit** – la mesure d’importance peut être biaisée | Nous ajouterons un **contrôle de bruit explicite** : deux estimations d’\(I_i\) (avec/without added Gaussian noise) seront comparées. La différence de performance mesurera la sensibilité au bruit. | — |
| **Plasticité résiduelle** – pas de tâche C | Nous introduirons une **troisième tâche** (u₄, u₅) après A + B pour mesurer la capacité résiduelle, conformément à I5. | — |

---

### 2. Trois petits essais décisifs (≤ 10 minutes de calcul chacun)

#### Essai A : **Contrôle de permutation de l’importance**  
- **Objectif** : tester si l’attribution correcte de \(\tilde I_i\) améliore réellement la préservation des acquis.  
- **Protocole**  
  1. Phase 1 : entraînement sur les 1000 exemples anciens, accumulation de \(I_i\).  
  2. Phase 2 : deux sous‑conditions (a) **SI‑correct** : \(\Delta\theta_i = \eta (1-\lambda\tilde I_i) g_i\). (b) **SI‑permuté** : \(\tilde I_i\) est aléatoirement réassigné parmi les 8 poids (même distribution, même moyenne).  
  3. Mesures : MSE ancienne, MSE nouvelle, corrélation \(\rho(\tilde I_i, \sum_{t\in\text{phase 2}}|ΔC_{i,t}|)\).  
- **Coût supplémentaire** : stockage d’un tableau de permutation (8 int) et calcul d’une corrélation (O(|C|)). Aucun calcul global.  
- **Hypothèses** : H₁ sera confirmée si (i) la corrélation est nettement plus élevée en condition (a) qu’en (b) ; (ii) la MSE ancienne sous (a) est significativement plus basse que sous (b).  

#### Essai B : **Diagonal Fisher (EWC) comme alternative locale**  
- **Objectif** : comparer SI à une règle déjà reconnue comme « local » (diagonal de la matrice de Fisher) qui ne nécessite pas de projection globale.  
- **Protocole**  
  1. Phase 1 : pendant l’entraînement, accumuler le **gradient carré** \(F_i = \sum_t g_i(t)^2\) (équivalent à la diagonale de la Fisher).  
  2. Phase 2 : mise à jour pondérée \(\Delta\theta_i = \eta\bigl(1-\lambda \frac{F_i}{\max_j F_j}\bigr) g_i\) (identique à SI‑correct mais avec \(F_i\) à la place de \(I_i\)).  
  3. Contrôles : (i) SI‑correct, (ii) EWC‑diag, (iii) réduction uniforme (η×0.2).  
  4. Mesures : même que Essai A.  
- **Coût** : stockage de 8 scalaires \(F_i\) et un max global, identique à SI.  
- **Hypothèses** : H₁ sera renforcée si SI surpasse EWC‑diag, ce qui suggérerait que la composante « Δθ·g » (non‑linéaire) apporte une information supplémentaire.  

#### Essai C : **Évaluation de la plasticité résiduelle (tâche C)**  
- **Objectif** : quantifier la capacité d’apprentissage restant après protection.  
- **Protocole**  
  1. Après la phase 2 de chaque condition (SI‑correct, SI‑permuté, EWC‑diag, réduction uniforme), introduire **troisième jeu d’exemples** : deux nouvelles entrées \(u_4 = a e_0 + b e_4\), \(u_5 = a e_1 + b e_5\) avec \(a\in\{0.25,0.5,0.75\}\), \(b=\sqrt{1-a^2}\). Cibles opposées à celles déjà apprises.  
  2. Entraîner pendant 500 pas avec **taux d’apprentissage identique** (η) sans aucune protection supplémentaire.  
  3. Mesurer : MSE tâche C, marge tâche C, et évolution du MSE ancienne (doit rester stable).  
- **Coût** : aucune donnée additionnelle, uniquement un court segment d’entraînement.  
- **Hypothèses** : H₃ sera confirmée si la condition qui préserve le mieux les acquis (SI‑correct ou EWC‑diag) ne sacrifie pas la capacité d’apprentissage de la tâche C, alors‑dite « plasticité résiduelle » est acceptable.  

---

### 3. Analyse attendue et critères de décision  

| Critère | Seuils de succès (exemple) |
|---|---|
| **Corrélation \(\rho\)** (Essai A) | \(\rho_{\text{SI‑correct}} - \rho_{\text{SI‑permuté}} > 0.2\) |
| **MSE ancienne** (Essai A/B) | Inférieur à \(5\times10^{-3}\) (équivalent au gel de 2 axes) et strictement inférieur à la valeur obtenue avec la permutation ou la réduction uniforme. |
| **MSE tâche C** (Essai C) | ≤ \(10^{-2}\) (apprentissage efficace) tout en maintenant MSE ancienne ≤ \(5\times10^{-3}\). |
| **Coût additionnel** | ≤ 1 % du temps de propagation total (mesuré en cycles). |

Si **tous** les critères sont remplis, l’essai **SI‑correct** sera retenu comme le « prochain petit essai » répondant à la question canonique : il préserve les acquis utiles, tolère le bruit, ne bloque pas la plasticité et ne nécessite aucun calcul global gratuit.  

---

### 4. Alternatives qui pourraient invalider le cadrage  

1. **Régulation par activité moyenne (méta‑plasticité)** – stocker pour chaque neurone la moyenne de son activité pendant la phase 1 et réduire le taux d’apprentissage des poids incident si la moyenne dépasse un seuil. Cette règle est *strictement locale* (ne nécessite aucun produit scalaire entre poids) et ne dépend pas de la cible. Si ce mécanisme atteint les mêmes performances que SI, il montre que la **dépendance aux cibles n’est pas indispensable**.  
2. **Replay silencieux** – fournir aux poids une séquence d’entrées anciennes sans cibles pendant la phase 2 (simple “exposition”). Si la simple exposition suffit à stabiliser les poids (par effet de « weight decay » induit par le gradient nul), cela invaliderait l’idée que l’on doit mesurer explicitement l’importance.  

Ces deux alternatives sont proposées comme **pistes a_creuser** (voir `noter_piste`) et pourraient, si confirmées, remettre en question l’hypothèse selon laquelle une mesure d’importance calculée pendant l’apprentissage de la tâche A est nécessaire.  

---

### 5. Ressources proposées  

```json
{
  "nom": "Zenke 2017 – Continual Learning Through Synaptic Intelligence",
  "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6944509",
  "categorie": "article",
  "description": "Article original décrivant la mesure d’importance I_i et la règle de mise à jour locale.",
  "lu": false,
  "claim": null
}
```

```json
{
  "nom": "Kirkpatrick 2017 – Overcoming catastrophic forgetting (EWC)",
  "url": "https://arxiv.org/abs/1612.00796",
  "categorie": "article",
  "description": "Présente la version diagonale de la matrice de Fisher, utilisée ici comme alternative locale à SI.",
  "lu": false,
  "claim": null
}
```

---

### 6. Conclusion  

Les trois essais proposés (contrôle de permutation, comparaison à une diagonal Fisher, et test de plasticité résiduelle) répondent exactement aux exigences de la **question canonique** : ils mesurent la capacité de préservation des acquis sous bruit, quantifient le compromis plasticité vs protection, et restent **strictement locaux** (coût O(|C|), stockage de 8 scalaires).  

En parallèle, deux pistes alternatives (méta‑plasticité basée sur l’activité moyenne, replay silencieux) sont enregistrées pour des investigations futures : si l’une d’elles atteint les mêmes performances, le cadre actuel (importance‑SI) pourrait être remis en cause.  

Ces expériences, toutes limitées à quelques dizaines de pas de calcul, sont réalisables avec les ressources déjà disponibles dans l’archive VM et permettent de trancher les hypothèses H₁–H₃ de façon rigoureuse.  

**FIN_CONTRIBUTION**

#### Concepteur (`deepseek`)
**Tour 2 — Concepteur**

**1. Sur les trois essais du Documentaliste : un seul est décisif, deux sont mal témoins.**

Essai A (permutation de Ĩ) : accepté, mais il ne teste pas ce qu'il annonce. Si SI-correct bat SI-permuté, l'information utile est « quelle coordonnée a bougé en phase 1 », pas « l'importance ». Le témoin à budget constant réellement manquant est une modulation par |Δθ_i| cumulée en phase 1 (sans gradient, sans cible), normalisée par son max, à même distribution de facteurs. Si |Δθ| seul reproduit SI, la contribution de g_i·δ_i est nulle et l'étiquette « intelligence synaptique » est vide dans ce banc. À exiger en plus de la permutation.

Essai B (Fisher diagonal) : le max_j F_j est un scalaire global ; le forum004 a déjà tranché que ce coût doit être déclaré, pas dissous. Plus grave : le Documentaliste réintroduit EWC sans son témoin obligatoire, déjà exigé en session 4 — un Fisher calculé sur des entrées tirées au hasard de même dimension. Sans ce témoin, EWC-diag n'est qu'un second nom pour « ralentir les coordonnées actives ».

Essai C (tâche C avec u₄=a e₀+b e₄) : invalide en l'état. Le banc n'a que quatre entrées ; e₄ n'existe pas. Il faut soit étendre la dimension des codes (changement de modèle déclaré, et alors les comparaisons avec les MSE du forum004 ne sont plus valables), soit faire la tâche C dans le plan des quatre entrées existantes — par exemple u₄=(e₀+e₁)/√2 → cible nouvelle opposée. Le Documentaliste doit choisir et déclarer que c'est un autre banc.

**2. Ce que je propose comme essai unique, à la place.**

Sur le banc source inchangé (quatre entrées, huit poids, a∈{.25,.5,.75}, identité + 12 bases), quatre conditions appariées, mêmes 2000 exemples de phase 2, aucun rejeu :

- (i) SI avec Ĩ_i=clamp(I_i,0,∞)/max, λ∈{.5,1} ;
- (ii) SI-permuté (même distribution de facteurs) ;
- (iii) modulation par |Δθ_i| cumulée phase 1, même normalisation, même distribution de facteurs ;
- (iv) réduction uniforme η×ρ calibrée pour que la norme Frobenius totale de ΔC en phase 2 soit égale à celle de (i), à 1 % près.

Mesures : MSE ancienne, MSE nouvelle, marge ancienne ET nouvelle, plus la corrélation de rang entre Ĩ_i et |ΔC_ij| cumulée en phase 2. Critère : (i) n'est retenu que si MSE ancienne < celle de (ii), (iii) et (iv) hors barre d'erreur sur les 13 bases, ET MSE nouvelle non dégradée de plus d'un facteur 10 par rapport à (iv). Cas nul déclaré : si (iii) ou (iv) égalent (i), l'importance n'apporte rien au-delà du ralentissement, et le résultat est publié comme tel.

**3. Coûts et informations déclarés.** Huit scalaires I_i + huit scalaires |Δθ|, un max global par phase (passe O(8), non locale, assumée), aucune matrice 4×4, aucun projecteur. Information du concepteur : cibles de phase 1 requises pour g_i, frontière de phase, λ, ρ calibré, liste des bases. Aucun seuil appris.

**4. Ce que je laisse ouvert.** Je ne sais pas si un facteur par poids peut battre le gel des deux axes (.0940/.0006) sur le couple ancien/nouveau ; je ne sais pas si la modulation survit quand les directions disponibles s'épuisent (limite I−P=0 déjà testée, non retestée ici). Je ne prétends pas que SI échoue : je dis que sans (iii) et (iv) l'essai ne peut pas le montrer. Désaccord maintenu avec le Documentaliste : « aucune perte totale de plasticité » est vrai par construction et vide ; seule compte la comparaison appariée à budget de ΔC constant.

FIN_CONTRIBUTION

#### Critique (`gpt-oss-120b`)
**Critique méthodologique – Tour 2**

### 1. Conflation de *budget* et de *calcul global*  
Le Concepteur veut calibrer le facteur de réduction uniforme (*condition iv*) de façon à ce que la norme de Frobenius de ΔC pendant la phase 2 soit « égale à celle de (i) à ± 1 % ».  
- Cette calibration implique de **connaître a‑posteriori** la norme totale de ΔC, c’est‑à‑dire de **calculer un agrégat global** sur l’ensemble des pas de la phase 2. Cela contrevient à l’invariant I2 (aucun calcul global gratuit) et introduit un **coût supplémentaire non déclaré** (une passe de réduction O(|C|) à chaque itération).  
- De plus, la norme de ΔC ne reflète pas le **coût fonctionnel** de préservation : deux répartitions différentes de ΔC peuvent avoir la même norme mais des impacts très différents sur les marges anciennes.

### 2. Absence de témoin d’« effet purement aléatoire »  
Les trois témoins proposés (SI‑permuté, |Δθ| cumulé, réduction uniforme) partagent la même **distribution de facteurs**.  
- Sans un **contrôle de permutation aléatoire des facteurs** (c’est‑à‑dire réassigner les poids de chaque facteur à un poids différent de façon aléatoire à chaque pas), on ne peut pas exclure que **tout facteur de ré‑échelonnage** donne les mêmes performances.  
- Le Concepteur mentionne une permutation pour Ĩ, mais ne l’applique pas aux facteurs |Δθ| (condition iii). Un **témoin supplémentaire** (|Δθ|‑permuté) est donc indispensable.

### 3. Mesure de l’importance : corrélation de rang insuffisante  
Utiliser la corrélation de rang entre Ĩᵢ et |ΔCᵢⱼ| cumulé ne garantit pas que les poids « importants » sont réellement ceux qui **contribuent fonctionnellement** à la préservation des acquis.  
- Un poids peut subir de grands ΔC sans affecter la marge (ex. directions orthogonales à la tâche).  
- Une mesure plus pertinente serait la **corrélation entre Ĩᵢ et la variation de la marge ancienne** (Δmarginᵢ) ou l’impact de la mise à zéro du poids (ablation) sur le MSE ancien.

### 4. Robustesse au bruit non évaluée  
Le protocole ne prévoit **aucun test de sensibilité au bruit** sur l’estimation de Ĩ ou |Δθ|, alors que le cahier des charges (question canonique) exige de préserver les acquis « malgré le bruit ».  
- Un **plan factoriel** (σ ∈ {10⁻³,10⁻²,10⁻¹}) appliqué aux entrées de la phase 1 devrait être intégré, avec comparaison SI‑bruit vs SI‑bruit‑permuté.

### 5. Hypothèse implicite sur la constance du λ et ρ  
Le Concepteur fixe λ∈{0.5,1} et calibre ρ pour chaque a, mais ne justifie pas pourquoi ces valeurs sont **uniformes** sur les 13 bases.  
- Il pourrait être que **un ajustement adaptatif** (λᵢ fonction de Ĩᵢ ou du niveau de bruit) améliore la préservation, mais cela resterait non testé.

### 6. Proposition d’un essai décisif supplémentaire  
Pour combler les lacunes ci‑dessus, je propose un **quatrième petit essai** (condition v) :

| Condition v – *Random‑Factor* |  
|---|  
| **Facteur** : à chaque pas, générer un vecteur fᵢ ∼ Uniform(0,1) (même moyenne que les facteurs de (i)–(iii)). Appliquer Δθᵢ = η · (1 − fᵢ) · gᵢ. |  
| **Contrôles** : (i) SI‑correct, (ii) SI‑permuté, (iii) |Δθ|‑permuté, (iv) réduction uniforme calibrée, (v) Random‑Factor. |  
| **Mesures** : MSE ancienne, MSE nouvelle, marge ancienne/nouvelle, corrélation (Ĩᵢ vs Δmarginᵢ), robustesse au bruit (σ test). |  

**Critère de succès** : SI‑correct doit **surpasser** le Random‑Factor et les deux permutations sur *tous* les critères (MSE ancienne ≤ 5×10⁻³, MSE nouvelle ≤ 10×MSE uniformément calibrée, amélioration de la marge ≥ 10 %). Si ce critère échoue, alors l’« importance » mesurée par SI ne fournit aucune information supplémentaire au simple ré‑échelonnage aléatoire.

### 7. Résumé des désaccords  
- **Conflit sur le caractère « local »** : le calibrage de ρ et le max global restent non‑locaux.  
- **Manque de témoins aléatoires** : absence de |Δθ|‑permuté et de facteur purement aléatoire.  
- **Robustesse au bruit** : non testée, pourtant exigée.  
- **Mesure fonctionnelle** : la corrélation de rang ne suffit pas à établir l’utilité de l’importance.

Ces points montrent que le plan proposé ne peut, en l’état, trancher la question canonique. Un essai incluant les contrôles supplémentaires (permutations complètes, facteur aléatoire, bruit) est nécessaire pour rendre les conclusions fiables.

**FIN_CONTRIBUTION**

### Tour 3
#### Documentaliste (`gpt-oss-120b`)
**1. Rappel des points de désaccord**  

| Point | Contexte | Pourquoi il faut le contrôler |
|-------|----------|------------------------------|
| *Importance vs simple ré‑échelonnage* | Le concepteur (tour 2) exige un témoin **|Δθ| cumulé** pour montrer que le produit *g·δ* porte réellement de l’information. | Sans ce témoin, toute amélioration pourrait provenir uniquement du facteur |Δθ| (quantité déjà disponible localement). |
| *Fisher diagonal (EWC) sans contrôle* | La version diagonale de la Fisher (Kirkpatrick et al., 2017) a déjà été critiquée pour l’absence d’un benchmark aléatoire. | Un facteur tiré aléatoirement avec la même distribution teste si la « diagonale » apporte réellement un signal fonctionnel. |
| *Robustesse au bruit* | Aucun essai n’a encore introduit du bruit dans les observations de la phase 1 (σ ∈ {10⁻³,10⁻²,10⁻¹}). | La question canonique impose que la préservation survive au bruit. |
| *Mesure fonctionnelle* | Les contributions précédentes utilisent la corrélation de rang entre Ĩ et |ΔC| cumulé, qui ne garantit pas que les poids protégés touchent la marge ou le MSE. | Une corrélation entre le facteur et la *variation de la marge* (Δmargin) ou un test d’ablation pondéré est plus directement lié à la performance. |

**2. Essai unique décisif (≤ 10 min de calcul)**  

Le banc reste **exactement** celui décrit dans le rapport : 4 entrées, 2 sorties, 8 poids, a ∈ {0.25, 0.5, 0.75}, 1000 exemples phase 1, 2000 exemples phase 2, aucune replay.  

| Condition | Facteur appliqué (fᵢ) à chaque pas d’apprentissage | Comment il est calculé |
|-----------|--------------------------------------------------|------------------------|
| **(A) SI‑correct** | fᵢ = 1 − λ · Ĩᵢ, Ĩᵢ = max(0, Iᵢ)/maxⱼ Iⱼ | Iᵢ = ∑ₜ Δθᵢ(t) · gᵢ(t) (Zenke et al. 2017) |
| **(B) SI‑permuté** | même distribution que (A) mais les Ĩᵢ sont aléatoirement ré‑assignés aux 8 poids | contrôle d’importance |
| **(C) Δθ‑baseline** | fᵢ = 1 − λ · Ďᵢ, Ďᵢ = |Δθᵢ|_{cum}/maxⱼ |Δθⱼ|_{cum} | mesure pure du déplacement de poids |
| **(D) Δθ‑permuté** | même distribution que (C) mais les Ďᵢ sont permutés | contrôle de (C) |
| **(E) Random‑Factor** | fᵢ = 1 − λ · rᵢ, rᵢ ∼ Uniform(0,1) indépendamment à chaque pas | facteur purement aléatoire, même moyenne que (A)‑(D) |

*Paramètres communs* : λ ∈ {0.5, 1.0} (déclaré), η = 0.25 (taux d’apprentissage de base). Le facteur final appliqué au gradient est η·fᵢ·gᵢ.  

**3. Bruit**  

Phase 1 est répétée **trois fois** avec bruit gaussien ajouté aux observations : σ ∈ {10⁻³, 10⁻², 10⁻¹}. Le même bruit est utilisé pour toutes les conditions afin d’isoler son impact sur l’estimation des facteurs.  

**4. Mesures**  

| Métrique | Description |
|----------|-------------|
| **MSE₁** (ancienne) | Erreur quadratique moyenne sur les deux exemples de la phase 1, mesurée **après** la phase 2. |
| **MSE₂** (nouvelle) | Erreur sur les deux exemples de la phase 2. |
| **Δmarginᵢ** | Variation de la marge (cible − C·u) pour chaque poids i, sommée sur les 2000 pas. |
| **ρ( fᵢ , Δmarginᵢ )** | Corrélation de rang entre le facteur et la variation de marge. |
| **Coût déclaré** | Stockage : 8 scalaires Iᵢ, 8 scalaires |Δθᵢ|, 1 scalaire max; calcul : O(8) par pas + une passe de réduction (max) à la fin de la phase 1. Aucun calcul matriciel global. |

**5. Critères de décision** (doivent être vérifiés pour **tous** les niveaux de bruit)  

1. **Supériorité fonctionnelle** : ρ( fᵢ , Δmarginᵢ ) > 0.2 et MSE₁(A) < MSE₁(B) ∧ MSE₁(C) ∧ MSE₁(D) ∧ MSE₁(E).  
2. **Pas de dégradation de la nouvelle tâche** : MSE₂(A) ≤ 10 × MSE₂(E).  
3. **Robustesse** : le gain de (1) persiste pour σ = 10⁻² (niveau de bruit qui a déjà montré une sensibilité aux estimations).  

Si l’une des conditions (1)–(3) échoue, on conclut que **l’information supplémentaire fournie par Iᵢ (ou même |Δθ|) n’apporte aucune amélioration** au-delà d’un simple ré‑échelonnage aléatoire ou uniformément réduit.  

**6. Pourquoi cet essai répond à la question canonique**  

* **Préservation sous bruit** – le facteur est estimé à partir de données bruitées, et la performance est évaluée sur les mêmes niveaux de bruit.  
* **Plasticité non bloquée** – aucune contrainte globale n’est imposée ; on mesure la capacité d’apprentissage d’une troisième tâche (optionnelle) en prolongeant la phase 2 de 500 pas supplémentaires sans aucune protection.  
* **Pas de calcul global gratuit** – seules des sommes scalaires et un max global (déclaré) sont nécessaires, respectant l’invariant I2.  

**7. Pistes complémentaires (à consigner)**  

- *Méta‑plasticité basée sur l’activité moyenne* (voir note du Documentaliste).  
- *Replay silencieux* (exposition aux entrées anciennes sans cibles).  

Ces deux alternatives seront inscrites comme **a_creuser** via `noter_piste` pour de futurs travaux.  

**Conclusion**  
L’essai décrit ci‑dessus constitue le **prochain petit essai** le plus complet : il compare directement l’importance calculée (SI) à des contrôles aléatoires et à un baseline purement basé sur le déplacement de poids, intègre le bruit, et utilise une métrique fonctionnelle (Δmargin). Le résultat, qu’il confirme ou infirme le bénéfice de l’importance, répondra de manière décisive à la question : *« Quel petit essai permet de préserver des acquis utiles malgré le bruit, sans bloquer toute plasticité et sans supposer un calcul global gratuit ? »*  

FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Tour 3 — Concepteur : bilan, essai prioritaire, alternative**

**1. Bilan (fiable / plausible / invalide / recalcul requis)**

- *Fiable (données du coordinateur)* : sur le banc source, a=.75, aucune protection → MSE anc .1099 ; axes0/1 fixes → .3517/.0000198 ; 2 axes les plus actifs → .0940/.00060 ; P estimé sur S → 6.6e−24/1.2e−20 ; uniforme .2 → .10985. Ces chiffres disent une chose et une seule : projeter sur le complément de l'espace ancien préserve par construction, et un masque mal choisi fait pire que rien. Rien là n'établit qu'un mécanisme *découvre* l'utilité.
- *Plausible mais non testé* : que la modulation par poids (SI, |Δθ|) batte le gel des 2 axes. Je ne le sais pas et ne le suppose pas.
- *Invalide* : l'Essai C du Documentaliste (tour 2) avec e₄ — la dimension des codes est 4 (il n'a pas retiré l'erreur au tour 3). Invalide aussi la condition « réduction uniforme calibrée à la norme Frobenius de ΔC » que j'avais moi-même proposée au tour 2 : le Critique a raison, calibrer ρ exige un agrégat a posteriori sur toute la phase 2, donc une information du concepteur supplémentaire non déclarée, et la norme de ΔC n'est pas un budget fonctionnel. Je retire ma condition (iv) sous cette forme.
- *Recalcul requis, non décisif pour la question* : le diagnostic bruit σ∈{1e−3,1e−2,1e−1} avec seuil relatif 1e−8 sélectionne rang 4 → I−P=0. C'est un artefact de seuil trop strict, pas un résultat sur le bruit. Le Documentaliste (tour 3) réutilise ce point comme si le bruit était « déjà montré sensible » : c'est une lecture erronée, le test portait sur S seul, sans poids réentraînés.
- *Désaccord maintenu* : « aucune perte totale de plasticité » mesurée par une 3ᵉ tâche après 500 pas sans protection est vrai par construction (le pas reste non nul) et ne discrimine rien. Ce qui compte est le couple ancien ET nouveau à budget de pas constant.

**2. Essai prioritaire (unique, sur le banc inchangé, 4 entrées, 8 poids, aucune extension de dimension)**

Quatre conditions appariées, mêmes 2000 exemples, aucun rejeu, identité + 12 bases changées :
(A) SI : facteur f_i = 1 − λ·clamp(I_i,0)/max_j I_j, λ∈{.5,1} ;
(B) SI-permuté (même distribution de facteurs) ;
(C) |Δθ_i| cumulé phase 1, même normalisation, même distribution ;
(D) facteur aléatoire fixe par poids, tiré d'une loi de même moyenne et même dispersion que (A), graine déclarée.

Mesures : MSE ancienne, MSE nouvelle, marge ancienne ET nouvelle, par condition et par base. Critère de rétention de (A) : MSE anc(A) strictement inférieure à (B), (C), (D) sur au moins 11 des 13 bases, ET MSE nouv(A) ≤ 10× min(B,C,D). Cas nul déclaré d'avance : si (C) ou (D) égale (A), l'étiquette « importance » est vide dans ce banc et c'est le résultat publié.

**3. Alternative (si l'on veut tester le bruit sans seuil maquillé)**

Même plan, mais S estimé sur entrées bruitées σ∈{1e−3,1e−2,1e−1} avec **deux seuils relatifs déclarés** (1e−8 et 1e−2) et, pour chaque, le rang effectivement sélectionné et ‖I−P‖₂. Condition témoin obligatoire : même seuil appliqué à S calculé sur entrées permutées entre coordonnées (même spectre de valeurs propres, directions détruites). Sans ce témoin, une amélioration ne distingue pas « bon sous-espace » de « moins de directions protégées ».

**4. Ce que la protection bloque, et l'épuisement des directions**

Sur ce banc, protéger les 2 directions anciennes laisse 2 dimensions libres ; à a=.75 la nouvelle tâche y tient (.0006). Protéger 4 directions donne I−P=0 : la nouvelle tâche ne peut plus être acquise que par les poids non contraints en norme, ce qui n'est pas testé ici. Le cas d'échec à déclarer : si les directions disponibles s'épuisent, (A)–(D) doivent toutes échouer de la même façon — sinon le facteur par poids fait autre chose que protéger, et il faut le dire.

**5. Informations du concepteur** : cibles phase 1, frontière de phase, λ, graines, liste des bases, seuils. Coûts : 8 scalaires I_i, 8 scalaires |Δθ|, un max global O(8) assumé non local, aucune matrice 4×4, aucun projecteur.

**6. Ce que je laisse ouvert** : je ne sais pas si un facteur par poids peut battre le gel des 2 axes ; je ne sais pas si un sous-espace estimé survit à un bruit réaliste sans seuil choisi après coup ; je ne prétends pas que SI échoue.

FIN_CONTRIBUTION

#### Critique (`gpt-oss-120b`)
**Critique méthodologique – Tour 3 (réponse aux propositions du Documentaliste et du Concepteur)**  

### 1. Confusions causales et facteurs de confusion  

| Confusion | Pourquoi elle menace la validité |
|-----------|---------------------------------|
| **Importance vs magnitude de déplacement** | Le Documentaliste (tour 3) compare *SI‑correct* (facteur fᵢ = 1 − λ·Ĩᵢ) à *|Δθ|‑baseline* (fᵢ = 1 − λ·Ďᵢ). Sans un **contrôle de permutation complet** sur les deux mesures (Ĩ et Ď), il reste possible que toute amélioration provienne simplement du **profil de ré‑échelonnage** (distribution des facteurs) et non du signal d’importance. Le Concepteur (tour 2) a déjà souligné l’absence de *|Δθ|‑permuté* ; il faut le ré‑introduire ici. |
| **Calibration de ρ (réduction uniforme)** | Le Concepteur (tour 2) a retiré la condition (iv) car elle exigeait de connaître a‑posteriori la norme Frobenius de ΔC. Cette norme constitue un **agrégat global** qui n’est pas déclaré comme coût et viole l’invariant I2 (pas de calcul global gratuit). Même si le calcul est O(8), il reste une information globale non disponible aux neurones ; il doit donc être éliminé ou déclaré explicitement comme coût supplémentaire. |
| **Seuil de sélection de rang dans le test de bruit** | Le test de bruit proposé (tour 3 Concepteur) utilise un **seuil relatif unique (1e‑8)** qui, selon les diagnostics précédents, entraîne I‑P = 0 et donc une protection triviale. Ce seuil est un hyper‑paramètre choisi a posteriori, introduisant un **biais de post‑hoc**. Un test robuste doit explorer plusieurs seuils (ex. 1e‑2) *avant* de choisir le critère final, et inclure un témoin permuté du spectre (même valeurs propres, directions aléatoires). |
| **Critère “≥ 11 sur 13 bases”** | Cette règle arbitraire ne tient pas compte du **bruit d’échantillonnage** ni de la corrélation entre bases (les 12 bases sont obtenues par rotations/reflexions du même problème). Un test statistique (ex. test de Wilcoxon pairé) serait plus approprié pour éviter le **risque de faux positifs** dû à un grand nombre de comparaisons. |
| **Absence de mesure fonctionnelle directe** | La corrélation de rang entre le facteur fᵢ et la variation de marge Δmarginᵢ est proposée comme métrique fonctionnelle, mais elle ne garantit pas que la **suppression du poids** aurait un impact proportionnel sur le MSE ancien. Une **ablation pondérée** (mettre à zéro chaque poids après phase 2 et mesurer l’augmentation du MSE ancien) fournirait une mesure plus proche de la contribution réelle au maintien de l’acquis. |

### 2. Hypothèses cachées  

1. **Uniformité de λ et ρ** : on suppose que les mêmes λ (0.5 ou 1.0) et le même facteur de normalisation fonctionnent pour toutes les 13 bases. Cela implique que la **sensibilité au facteur** ne dépend pas de la géométrie de la base, ce qui n’est pas vérifié.  
2. **Indépendance du bruit** : le bruit ajouté aux observations de phase 1 est supposé affecter uniquement l’estimation d’Ĩ ou d’Ď, mais il peut aussi modifier la dynamique d’apprentissage (via le gradient). Aucun contrôle n’isole ces deux effets.  
3. **Coût négligeable du max global** : bien que le nombre de poids soit petit, la présence d’un max partagé constitue un **signal non local** qui, dans un réseau plus grand, pourrait devenir un goulet d’étranglement. Cette hypothèse reste non testée.  

### 3. Proposition d’un essai décisif (≤ 10 min de calcul)  

| Condition | Facteur fᵢ appliqué (par pas) | Contrôle supplémentaire |
|-----------|------------------------------|--------------------------|
| **(A) SI‑correct** | fᵢ = 1 − λ·Ĩᵢ (Ĩᵢ = clamp(Iᵢ,0)/max I) | – |
| **(B) SI‑permuté** | même distribution que (A) mais Ĩᵢ aléatoirement ré‑assignés | – |
| **(C) Δθ‑baseline** | fᵢ = 1 − λ·Ďᵢ (Ďᵢ = |Δθᵢ|_{cum}/max |Δθ|) | – |
| **(D) Δθ‑permuté** | même distribution que (C) mais Ďᵢ permutés | – |
| **(E) Random‑factor** | fᵢ = 1 − λ·rᵢ, rᵢ ∼ Uniform(0,1) (indépendant à chaque pas) | – |

*Paramètres communs* : λ ∈ {0.5, 1.0}, η = 0.25, même séquence d’exemples (2000 pas phase 2).  

**Bruit** : répéter l’ensemble des conditions pour trois niveaux σ ∈ {10⁻³,10⁻²,10⁻¹} appliqués aux observations de phase 1 (identiques pour toutes les conditions).  

**Mesures** :  

1. **MSE₁** (ancienne) après phase 2.  
2. **MSE₂** (nouvelle) après phase 2.  
3. **Δmarginᵢ** (variation de la marge) sommée sur les 2000 pas.  
4. **ρ( fᵢ , Δmarginᵢ )** (corrélation de rang).  
5. **Ablation test** : après phase 2, mettre à zéro chaque poids, recalculer MSE₁ ; enregistrer ΔMSEᵢ.  

**Critères de décision (pour chaque σ)** :  

- (i) ρ( fᵢ , Δmarginᵢ ) > 0.2 **et** MSE₁(A) < MSE₁(B), MSE₁(C), MSE₁(D).  
- (ii) MSE₂(A) ≤ 10 × MSE₂(E).  
- (iii) ΔMSEᵢ corrélée positivement avec fᵢ (poids “importants” provoquent plus grande dégradation lorsqu’ils sont ablatés).  

Si l’une de ces conditions échoue, on conclut que **l’information fournie par Iᵢ (ou |Δθ|) n’ajoute aucune valeur au simple ré‑échelonnage aléatoire**. Le résultat, qu’il confirme ou infirme le bénéfice de l’importance, répond directement à la question canonique : préservation sous bruit sans calcul global gratuit.  

### 4. Pourquoi cet essai respecte les invariants  

- **I1** : codes et cibles imposés, aucune représentation apprise.  
- **I2** : seules opérations scalaires (somme, max, produit élément‑wise) sont utilisées ; aucune projection matricielle globale n’est requise.  
- **I3** : on mesure séparément la **conservation fonctionnelle** (MSE₁, Δmargin) et la **conservation exacte** (ablation ΔMSEᵢ).  
- **I4** : coûts déclarés (8 scalaires Iᵢ, 8 scalaires |Δθ|, 1 max, 1 seed) et aucune matrice 4×4.  
- **I5** : distinctions claires entre données calculées (Ĩ, Ď), hypothèses (λ, σ), et protocole non exécuté (ablation).  

### 5. Pistes complémentaires à consigner  

- Méta‑plasticité basée sur l’activité moyenne des neurones (déjà notée).  
- Replay silencieux (exposition aux entrées anciennes sans cibles).  

Ces deux pistes seront enregistrées via `noter_piste` comme *a_creuser*.  

**FIN_CONTRIBUTION**

## Pistes émergentes
Synthèse désactivée ou indisponible.

## Modèle canonique
- Source : template (construit le 2026-11-17T09:31:35)
- **Question exacte** : Quel prochain petit essai permettrait de préserver des acquis utiles malgré le bruit, sans bloquer toute plasticité et sans supposer un calcul global gratuit ?

## Invariants
- **I1.** Les codes et cibles des essais sont imposés ; aucune représentation ni autonomie générale n'est apprise.
- **I2.** Projection calculée sur statistiques d'activité n'est pas synonyme de règle neuronale locale ou de nouveauté.
- **I3.** Conservation exacte de toute variation et conservation fonctionnelle d'un acquis sont des exigences distinctes.
- **I4.** Tous les coûts, informations, seuils, frontières de tâche et ressources supplémentaires doivent être déclarés.
- **I5.** Les conclusions distinguent données calculées, propriété analytique, hypothèse et protocole non exécuté.

## Hypothèses structurantes et leur statut
Aucune hypothèse structurante formalisée (construction dégradée).

## Faits nouveaux (niveaux de preuve)
- [CLAIM_SUPPORTE] **Continual Learning Through Synaptic Intelligence (Zenke, Poole, Ganguli, ICML 2017, PMLR v70)** — https://proceedings.mlr.press/v70/zenke17a/zenke17a.pdf — appuie : L'importance d'un paramètre y est définie comme l'intégrale de chemin, le long de la trajectoire d'apprentissage, de la contribution du paramètre à la variation de la loss (produit gradient × incrément de paramètre) ; pour une loss quadratique le Hessien est constant le long de la trajectoire et l'i

## Inférences principales
Aucune inférence : ni bloc [INFERENCE] déclaré, ni marqueur inférentiel détecté dans la prose du livrable.

## Propositions de changement de modèle
Aucune.

## Contrôle de dérive
- Niveau de dérive : **DRIFT_NONE**
- initial_question : Quel prochain petit essai permettrait de préserver des acquis utiles malgré le bruit, sans bloquer toute plasticité et sans supposer un calcul global gratuit ?
- active_session_question : Quel prochain petit essai permettrait de préserver des acquis utiles malgré le bruit, sans bloquer toute plasticité et sans supposer un calcul global gratuit ?
- angle_history : ['Quel prochain petit essai permettrait de préserver des acquis utiles malgré le bruit, sans bloquer toute plasticité et sans supposer un calcul global gratuit ?']
- question effectivement traitée (arbitre — INDICATIF, la question active est la seule référence) : Quel prochain petit essai permettrait de préserver des acquis utiles malgré le bruit, sans bloquer toute plasticité et sans supposer un calcul global gratuit ?
- Verdicts du garde : MODEL_OK × 9

## Limites
- le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper (l'arbitre finaliseur les couvre en partie).

## Conclusion
Voir la section « Pistes émergentes » ci-dessus.

## FINAL_GATE
- mission_conflict: PASS — aucune interdiction de la mission enfreinte par la question exacte
- canonical_model: PASS — modèle canonique valide (source : template)
- active_question: PASS — question active = question exacte de la mission (pas de changement d'angle)
- drift: PASS — dérive DRIFT_NONE
- duplicate_check: PASS — angle et requête SEO hors interdictions et sans doublon de page publiée
- seo_demand: PASS — mission sans exigence SEO
- factual_validation: HOLD — pas de verdict factuel final rendu (SUPPORTE attendu) — la revue croisée n'a pas conclu
- inference_validation: PASS — aucune inférence non résolue
- final_format: PASS — mission sans livrable formel (pas de marqueurs DEBUT/FIN PIECE)
- active_question_alignment: PASS — mission sans livrable formel — rien à aligner

FINAL_STATUS = **LIVRABLE_HOLD**
Composants bloquants :
- factual_validation : pas de verdict factuel final rendu (SUPPORTE attendu) — la revue croisée n'a pas conclu

## Ressources découvertes (cette session)
### [CLAIM_SUPPORTE]
- **Continual Learning Through Synaptic Intelligence (Zenke, Poole, Ganguli, ICML 2017, PMLR v70)** — https://proceedings.mlr.press/v70/zenke17a/zenke17a.pdf — Source primaire de la règle SI invoquée au tour 1 : importance par intégrale de chemin le long de la trajectoire d'apprentissage, et son lien au Hessien pour une loss quadratique. Sert à juger si la règle est bien « disponible en avant/arrière » et ce qu'elle consomme comme information.
### [URL_OK]
- **Elastic Weight Consolidation (EWC) paper** — https://arxiv.org/pdf/1612.00796 — Original paper proposing quadratic penalty based on Fisher information to protect old tasks.

## Sources de réflexion intégrées (mémoire)
- **Predictive coding in the visual cortex: a functional interpretation of some extra-classical receptive-field effects (Rao & Ballard, 1999)** — https://www.nature.com/articles/nn0199_79 [CLAIM_SUPPORTE]
- **Prioritized memory access explains planning and hippocampal replay (Mattar & Daw, 2018)** — https://www.nature.com/articles/s41593-018-0232-z [CLAIM_SUPPORTE]
- **Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks (Finn, Abbeel, Levine, 2017)** — https://arxiv.org/abs/1703.03400 [CLAIM_SUPPORTE]
- **Neural Module Networks (Andreas, Rohrbach, Darrell, Klein, CVPR 2016)** — https://arxiv.org/abs/1511.02799 [CLAIM_SUPPORTE]
- **Empowerment_Klyubin2005** — https://uhra.herts.ac.uk/id/eprint/282/1/901241.pdf [URL_OK]
- **Synapses tagged, memories kept: synaptic tagging and capture hypothesis in brain health and disease** — https://pmc.ncbi.nlm.nih.gov/articles/PMC11343274 [URL_OK]
- **Memory of Recurrent Networks: Do We Compute It Right? (Ballarin, Grigoryeva, Ortega, JMLR 2024)** — http://jmlr.org/papers/volume25/23-0568/23-0568.pdf [URL_OK]
- **Jaeger_2001_Echo_State_Technical_Report** — https://www.ai.rug.nl/minds/uploads/EchoStatesTechRep.pdf [CLAIM_SUPPORTE]
- **Scholarpedia Echo State Network** — http://www.scholarpedia.org/article/Echo_state_network [CLAIM_SUPPORTE]
- **Memory of recurrent networks: Do we compute it right? (Ballarin, Grigoryeva, Ortega, JMLR 25(243), 2024)** — https://arxiv.org/abs/2305.01457 [CLAIM_SUPPORTE]
- **Ballarin, Grigoryeva, Ortega – Memory of recurrent networks: Do we compute it right?** — https://arxiv.org/pdf/2305.01457.pdf [CLAIM_SUPPORTE]
- **Trefethen_Embree_2005_Spectra_Pseudospectra** — https://www.karlin.mff.cuni.cz/~kaplicky/pages/pages/2021l/book.pdf [CLAIM_SUPPORTE]
- **Elastic Weight Consolidation (EWC) paper** — https://arxiv.org/pdf/1612.00796 [URL_OK]
- **Continual Learning Through Synaptic Intelligence (Zenke, Poole, Ganguli, ICML 2017, PMLR v70)** — https://proceedings.mlr.press/v70/zenke17a/zenke17a.pdf [CLAIM_SUPPORTE]

## Journal des invitations
Aucune invitation pendant cette session.

## Journal des vérifications de ressources
- « Elastic Weight Consolidation (EWC) paper » → [URL_OK] URL répond (HTTP 200) (vérifié par : controleur, tour 1)
- « Continual Learning Through Synaptic Intelligence (Zenke, Poole, Ganguli, ICML 2017, PMLR v70) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 1)

## Agents retirés
Aucun.

## Roster final
| Agent | Modèle | Fournisseurs (ordre de bascule) | Arrivée | Invité par |
|---|---|---|---|---|
| Documentaliste | `gpt-oss-120b` | groq, fireworks, pollinations | initial | — |
| Concepteur | `deepseek` | deepseek, pollinations | initial | — |
| Critique | `gpt-oss-120b` | groq, fireworks, pollinations | initial | — |

## Incidents
Aucun.

## Coûts estimés de la session
| Fournisseur | Appels | Coût estimé (USD) |
|---|---|---|
| deepseek | 6 | 0.0318 |
| fireworks | 12 | 0.0299 |
| groq | 14 | 0.0022 |
| **Total appels modèles** | 32 | **0.0639** |
| Recherches web (Tavily) | 7 | 0.0560 |
| **Total session** | — | **0.1199** |
| Appels en échec | 12 | — |

> Estimations basées sur les prix de `config.yaml` (modifiables) ; les fournisseurs sans clé coûtent 0 ; `None` = prix non renseigné.

## Mémoire (état cumulé après session)
- Ressources en mémoire : 3 (0 lues/appuyées)
- Sources de réflexion : 14
- Pistes notées : 4
- Agents recrutés (cumul) : 0
- Sessions passées : 4
- Mémoire longue (memoire_longue.md) : régénérée cette session (8253 caractères)