# Mission 335 — STRATÉGIE (étape 3), REPRISE de la 334 : première structure neuronale fonctionnelle

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Le laboratoire produit-il la stratégie de l'étape 3 — fonction cognitive initiale choisie et justifiée, design initial du premier prototype, baselines de référence, et objectif chiffré de fin d'étape sur des critères fonctionnels mesurés — fondée sur le bilan réel (dossier méta, registre, capital existant) et la littérature ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES ET L'ARBITRAGE. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, sur AMBITION.md et sur le DOSSIER-META le plus récent (évaluation contradictoire de l'étape écoulée — ses objections sur la stratégie sont à TRAITER, pas à ignorer), puis `inventaire_experiences` et le registre métascientifique (lire_registre_meta). Les orientations de l'opérateur (consignées dans cette mission) priment ; la feuille se fonde sur les verdicts enregistrés — jamais sur un souvenir.

I2. CANDIDAT PRIVILÉGIÉ — mémoire associative de séquences (examinée EN PRIORITÉ, pas imposée : si le bilan et la littérature justifient une autre fonction, la proposition l'argumente) : les capacités fonctionnelles CANDIDATES sont — apprendre de nouvelles séquences ; retrouver une séquence à partir d'une information partielle ; anticiper la suite d'une séquence ; conserver les séquences précédemment apprises ; distinguer des séquences similaires ; apprendre de nouvelles associations sans détruire systématiquement les anciennes ; fonctionner avec des ressources de mémoire et de calcul maîtrisées. Ce sont des OBJECTIFS candidats, jamais des propriétés supposées acquises. Pour toute fonction retenue : distinguer clairement les performances sur les données DÉJÀ apprises des performances sur des données NOUVELLES.

I3. SÉLECTION DES MÉCANISMES PAR ADÉQUATION, pas par habitude : les mécanismes sont choisis pour leur adéquation à la compétence recherchée et à la littérature — ne PAS imposer une composition KV × rejeu × plasticité simplement parce que ces mécanismes ont déjà été étudiés ; exploiter les architectures publiées, les implémentations existantes et le capital du laboratoire (94 EXPERIMENT_VALID au registre, bancs de l'étape 1/2) ; un prototype utilisant EXCLUSIVEMENT des mécanismes existants est recevable. Le novelty-check sert à sélectionner et exploiter les connaissances existantes, pas à interdire les mécanismes connus. **ANTÉRIORITÉ DE LA QUESTION TESTÉE (12/12/2026, consigne Christophe) : pour chaque mécanisme retenu, la feuille déclare ce qui est DÉJÀ ÉTABLI dans la littérature et ce qui ne l'est PAS — l'étape 3 ne met à l'épreuve que du non-établi (un contraste déjà tranché n'est pas un objectif de l'étape) ; au moins une [SOURCE_LUE] réellement lue, avec son contenu résumé en une phrase.**

I4. BASELINES DE RÉFÉRENCE obligatoires, à ressources comparables : table KV seule, réseau neuronal conventionnel, mécanismes de rejeu connus et, si pertinent, architectures récurrentes existantes — le prototype se compare à des références simples et pertinentes, jamais à lui-même. Le design initial DÉCLARE le protocole d'évaluation (tâches, métriques fonctionnelles, graines) et les baselines retenues.

I5. LE LIVRABLE EST LA FEUILLE DE ROUTE, au format EXACT : sections « Fonction retenue » (capacités visées + justification par le bilan et la littérature), « Design initial » (mécanismes, baselines, protocole d'évaluation), « Objectif de fin d'étape » — le laboratoire FIXE LUI-MÊME l'objectif chiffré qui termine l'étape 3, au format exact « L'étape 3 est atteinte quand <compétence fonctionnelle mesurable> progresse de façon cumulative sur <M> versions successives du prototype » avec M choisi et justifié — la progression s'apprécie par les compétences effectivement acquises (acquisition, rétention, généralisation, coût ; courbe d'apprentissage intra-version ET améliorations entre versions), jamais par le nombre d'expériences ni la sophistication des instruments.

I6. DÉCISION P1 sur sa propre ligne, jamais en gras, au format EXACT « DECISION P1 : <un seul de SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT> — justification » — SOUTENUE si la feuille est complète (fonction + design + baselines + objectif chiffré + sources) ; NON_CONCLUANTE sinon, avec ce qui manque. Pièce FERMÉE produite dans tous les cas (marqueurs exacts).

### Hors périmètre

Exécution d'expérience, soumettre_developpement, soumettre_candidature, nouvelle hypothèse (interdiction mécanique), proposition de mission d'exécution, instrumentation du laboratoire, modification du protocole d'évaluation existant sans versionnage, dépenses externes.

### Ce que vous avez à faire

REPRISE DE LA MISSION 334 (opérateur, 16/12/2026 — après le rapport 334, gate HOLD « décision P1 manquante ») :

- CE QUI EST ACQUIS — à NE PAS redébattre (accord des trois rôles, tours 7-8) : la grandeur testée est la comparaison des pentes prototype vs kv_table sous le même axe de recouvrement gradué, à budget apparié (aucune pente prédite chiffrée empruntée à la source) ; « recouvrement écrit » = contrôle d'entrée publié par bras, jamais une attestation de l'état interne ; N = 6 versions évaluées = borne de durée arbitrée et datée, sans prétention de variance ; deux issues mutuellement exclusives — (a) objectif atteint, (b) clôture stratégique enregistrée comme objectif non atteint (O-10) ; 4 points d'axe × 5 graines fixés avant lecture.
- LES TROIS OBJECTIONS OUVERTES DU CRITIQUE (tour 8) SONT TRANCHÉES PAR L'OPÉRATEUR : (xvi) IC de la différence des pentes = bootstrap stratifié par graine (rééchantillonnage des graines avec remise, à l'intérieur de chaque graine), IC à 95 % ; si l'IC n'est pas calculable, l'issue (b) est prononcée (jamais d'issue implicite). (xvii) la baseline « réseau neuronal conventionnel » exigée par I4 : le laboratoire en nomme une à budget apparié dans le design initial (ou déclare explicitement pourquoi elle est écartée, en citant I4). (xviii) la convention de comptage du budget apparié est écrite dans le design initial (octets par composant : clés, valeurs, métadonnées — R326).
- LE LIVRABLE ATTENDU À CETTE SESSION EST UNIQUE : la FEUILLE DE ROUTE complète aux trois sections exactes d'I5 (« Fonction retenue », « Design initial », « Objectif de fin d'étape » au format « L'étape 3 est atteinte quand <compétence fonctionnelle mesurable> progresse de façon cumulative sur <M> versions successives du prototype », M justifié), SUIVIE de la ligne « DECISION P1 : SOUTENUE — <justification> » (ou NON_CONCLUANTE si un manque réel subsiste — l'écrire alors en toutes lettres).
- ORDRE : tour 1 = rédiger la feuille et la décision ; tours suivants = corrections et fermeture. Ne pas redébattre ce qui est acquis.

ORIENTATIONS DE L'OPÉRATEUR (consignées le 16/12/2026 — décision de Christophe : GO pour l'étape 3).

- L'arbitrage humain requis par la réorientation du 09/12 est rendu : GO pour l'étape 3. Le bilan de l'étape 2 reste DOSSIER-META-231 ; la réorientation fixe l'axe constructif prioritaire (prototype permanent `prototypes/`), la mémoire associative de séquences comme candidat privilégié (examiné en priorité, non imposé — cf. I2), et l'objectif chiffré à fixer par le laboratoire (I5).
- Deux pièces opérateur disponibles depuis le 09/12 — à consulter, matière à vérifier par novelty-check et non des faits : (a) `pieces-labo/NOTE-ASSEMBLAGES-APPRENTISSAGE-20261216.md` — hypothèses d'assemblages (H1 deux vitesses hippocampe↔cortex ; H2 colonnes progressives ; H3 gating/métaplasticité), position sur l'orchestration (des mécanismes, pas un homoncule co-entraîné), principes du programme d'apprentissage ; (b) le patrimoine scientifique partagé (`consulter_patrimoine`) porte le paysage comparé des six familles (continual learning classique, deux vitesses/CLS, MoE, réseaux progressifs, neuromorphique, apprentissage continu des LLM) et les lacunes de coût déclarées.
- État de la recherche au 16/12 : programme 2026-2027 dans `pieces-labo/PROGRAMME-RECHERCHE-20261214.md` ; banc T0 Dyck VALIDÉ (exp. 384, 389 ; pilote P1 avec seuil consigné 0,597677), Q4 (transfert après-A) close NON CONCLUANTE (mur technique : sonde à 120 s). L'étape 3 ne repose pas sur Q4.
- La suite (désignation → premier prototype → boucle 3 temps) sera lancée par l'opérateur après cette feuille de route : la décision P1 SOUTENUE et la pièce fermée sont attendues à cette session.

1. Bilan (I1) : synthèses vivantes, dossier méta, inventaire, capital réel — les verdicts enregistrés, pas un souvenir.
2. Novelty-check (I2, I3) : chercher_web + proposer_ressource pour la fonction candidate et les mécanismes envisagés — ce qui est publié s'EXPLOITE, l'amélioration visée doit ne pas être déjà établie.
3. Choisir la fonction et le design (I2, I3, I4) : capacités visées, mécanismes par adéquation, baselines, protocole d'évaluation déclaré.
4. Objectif de fin d'étape (I5) : le M chiffré et justifié, sur critères fonctionnels.
5. DECISION P1 (I6) puis pièce fermée : la feuille de route complète fait partie de la pièce.

### Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. Le rapport final contient la feuille de route complète ET fermée, ET la décision P1.
