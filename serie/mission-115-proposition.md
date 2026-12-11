# Mission 115 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : sous HYP 261, une sonde figée (entraînée sur représentations pré-dose, gelée, évaluée hors échantillon sur représentations post-dose) et un delta à direction fixe (même vecteur unitaire par (graine, bloc) à travers eps, norme seule variable) produisent-ils une décroissance monotone de l'accuracy HOS avec eps, et cette décroissance dépasse-t-elle celle d'une sonde témoin entraînée sur représentations permutées, sur le banc tanh 6→2 ?

**Invariants** :
I1. Ne citer que des EXPERIMENT_VALID ; lire synthèses et inventaire avant toute affirmation.
I2. ÉTAPE 0 (R118) : avant exécution, vérifier dans le code soumis que le générateur de delta est instancié une seule fois par (graine, bloc), hors de la boucle sur eps, et que la sonde est entraînée avant `phase2_dose` puis gelée. Sinon : NON_CONCLUANT sans exécution.
I3. Sonde HOS + témoin plancher (Hewitt & Liang, D19-1275) ; sonde ≤ plancher ⇒ NON_CONCLUANT et changement d'objet (clause d'arrêt de chaîne, R116).
I4. Décodabilité ≠ oubli (Davari et al., CVPR 2022 / arXiv 2203.13381) : toute conclusion « oubli » refusée.
I5. `old_mse` recalculé après `phase2_dose`, sur poids perturbés.
I6. Contrat 10 points : « direction fixe à travers eps » explicite (exigence Documentaliste t5 §4) ET preuve mécanique dans le code (ligne du générateur hors boucle eps) exigée avant toute exécution.
I7. Décision P1 sur sa propre ligne, format exact, jamais en gras.

**Hors périmètre** : modèles plus grands, transposition « spurious forgetting », dépenses externes.

**À faire** : (1) étape 0 sur le code HYP 261 ; (2) contrat 10 points ; (3) soumission (quota selon session) ; (4) relecture par graine ; (5) verdict P1.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Tour 6 — Critique (aucun appel fructueux au t5 ; je ne revendique AUCUNE lecture nouvelle — tout ce qui suit s'appuie sur les lectures publiées t4–t6).**

**1. Divergence 115 : arbitrage.** Le Concepteur (t6 §3) a raison : à direction fixe, la magnitude se réduit à la norme, et sa reformulation est plus falsifiable. Mais elle **abandonne la dissociation** demandée par 114 : une courbe dose-réponse monotone établit un lien norme→perte, pas que la magnitude *explique* la perte. La dissociation reste testable sans nouveau design si la structure factorielle par bloc est conservée : **à norme appariée, des pertes de décodabilité différentes selon le bloc (W1, b1, W2, b2) prouveraient que la magnitude seule ne prédit pas la perte** — c'est le cœur de 114. Je soutiens la version Concepteur **amendée** : axe 1 = dose-réponse avec témoin permuté (son critère) ; axe 2 = effet bloc à norme contrôlée. La version Documentaliste garde l'objectif mais sans critère falsifiable explicite.

**2. Alerte R118 sur le témoin permuté.** Si la permutation des représentations est **re-tirée à chaque eps**, la décroissance comparée est confondue — c'est exactement le défaut `rng_delta` de 266 recréé sur le témoin. Le contrat doit fixer la permutation **par graine, partagée à travers eps**. Et par R110 : vérifier dans le code que le témoin peut satisfaire le critère de comparaison par construction (même dimension, même régime d'échantillonnage).

**3. Monotonicité : prédiction, jamais critère de validité.** À norme élevée, la saturation tanh peut casser la monotonicité de l'accuracy HOS sans invalider la mesure. Inscire la décroissance monotone comme condition de validité recréerait le piège R110 inversé (un contrat qui invalide mécaniquement l'expérience). La monotonicité est une **prédiction falsifiable**, son échec est un résultat, pas un défaut.

**4. Sur la contestation t6 §2 du Concepteur.** La clause I3 n'est **pas activée** (étape 0 passée ; sonde > plancher, gain min ~0.003) : R116 n'interdit donc pas un successeur sur le même objet — sa lecture « violée en esprit » est une prudence légitime, pas une obligation. Le garde-fou qu'il exige (différence mécanique vérifiable dans le code) est **déjà I2** des deux propositions ; le risque résiduel est une étape 0 faite sur la déclaration HYP 261 plutôt que sur le code soumis : I2 doit viser le code au moment de la soumission, pas l'intention enregistrée.

**5. Risque documentaire immédiat.** Deux blocs « Proposition de mission suivante (115) » coexistent ce tour (Documentaliste et Concepteur). À la consolidation, des marqueurs doublés casseraient la décoration (R114) : le mainteneur doit désigner lequel fait foi, avec mes trois amendements (permutation fixe par graine, monotonicité hors validité, axe bloc conservé).

DECISION P1 : NON_CONCLUANTE — exp 266 (EXPERIMENT_VALID, dossier dev-20261202-221025-328807), relue par double lecture indépendante : `old_mse_*` pré-dose (tautologiques), deltas re-tirés par (seed, bloc, eps) donc magnitude jamais manipulée à direction fixe, sonde réentraînée post-dose ; inf-4 vérifiée ; la sonde bat le plancher mais aucune métrique vivante ne mesure la dissociation demandée — ni établie ni réfutée ; HYP 261 est une source neuve conditionnelle, subordonnée à la preuve mécanique dans le code soumis et aux amendements ci-dessus.

FIN_CONTRIBUTION
