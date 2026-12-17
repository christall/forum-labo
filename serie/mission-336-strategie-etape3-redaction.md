# Mission 336 — STRATÉGIE (étape 3), RÉDACTION de la feuille (334=HOLD sans décision, 335=SOUTENUE sans feuille écrite) : première structure neuronale fonctionnelle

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

RÉDACTION DE LA FEUILLE — REPRISE APRÈS 334 ET 335 (constat opérateur, 16/12/2026) :

- CONSTAT SUR LE RAPPORT 335 : la décision P1 SOUTENUE a été rendue, mais la FEUILLE DE ROUTE n'a JAMAIS été écrite — le rapport ne contient AUCUNE des trois sections exigées par I5 (« Fonction retenue », « Design initial », « Objectif de fin d'étape »), et aucun fichier n'a été créé. Le labo a conclu « la feuille est complète » sans la produire. C'est le seul livrable qui manque.
- LIVRABLE UNIQUE DE CETTE SESSION : le TEXTE de la feuille de route, intégralement présent dans la contribution finale, aux TROIS TITRES EXACTS : `## Fonction retenue`, `## Design initial`, `## Objectif de fin d'étape`, et la ligne « DECISION P1 : SOUTENUE — <justification> ».
- MATIÈRE DÉJÀ DÉCIDÉE (rapports 334-335) — à intégrer, à ne pas redébattre : fonction retenue = mémoire associative de séquences (rappel partiel sous recouvrement + rétention multi-versions sur données nouvelles) ; grandeur testée = comparaison des pentes prototype vs `kv_table` sous recouvrement gradué à 4 points × 5 graines, IC à 95 % par bootstrap stratifié par graine (issu de (xvi)) ; budget apparié en octets avec convention de comptage par composant (clés, valeurs, métadonnées — (xviii)) ; baseline neuronale conventionnelle nommée à budget apparié (ou écartement motivé — (xvii)) ; N = 6 versions évaluées (borne de durée arbitrée datée) ; deux issues mutuellement exclusives (a) objectif atteint, (b) clôture stratégique enregistrée comme objectif non atteint (O-10) ; la métrique primaire nommée hors `retention_tache_suivie` ; les conditions des tours 1-8 du rapport 335.
- ORDRE : tour 1 = le Concepteur rédige TOUT le texte de la feuille (les trois sections complètes, chiffrées, autonomes) ; tours 2-3 = les deux autres rôles relisent et ne proposent que des corrections ciblées (pas de nouvelle condition, pas de nouvelle discussion) ; tour 4 = la ligne DECISION P1 et la recopie INTÉGRALE de la feuille dans la pièce finale (pas de renvoi « voir plus haut »).
- INTERDIT : toute conclusion qui affirme « la feuille est prête/complète » sans que les trois sections apparaissent littéralement dans le texte d'une contribution de cette session — l'opérateur a cherché, il n'y en avait aucune.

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
