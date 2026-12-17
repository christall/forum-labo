# Mission 330 — Q4 transfert A→B : paire P1 — pilote, seuil consigné, bras après-A via cle_etat (opérateur, Porte v3.2 APPROUVÉE le 16/12)

## MODÈLE CANONIQUE DE LA MISSION

### Acteurs

- **Documentaliste** : relit le registre (hypothèse 533, expériences 384/387), les rapports 327-329 et le dossier Porte (pieces-labo/portes/) ; vérifie chaque chiffre cité avant qu'il ne serve de prémisse.
- **Concepteur** : écrit le contrat d'expérience en 10 points et soumet via soumettre_developpement (hypothese_id=533) ; transmet le code du pilote via le champ contexte aux soumissions suivantes.
- **Critique** : vérifie chaque bras contre I2-I6 (seuils, moments, appariement, SHA-256, état vierge, canal unique) avant et après exécution.

### Question exacte

> Q4 — après apprentissage sur A (Dyck n_paires=8), le même modèle apprend-il B (Dyck n_paires=16) plus vite que depuis l'init aléatoire, à budget égal (tokens→seuil) ? Acquérir la paire P1 : pilote, seuil consigné, bras depuis-zéro et après-A appariés sur 3 graines.

### Invariants

I1. CONTINUITÉ — NE PAS REDÉBATTRE. Q4 est décidée ; la Porte 1 a approuvé le protocole v3.1 puis l'amendement v3.2 le 16/12 (fichiers pieces-labo/portes/porte1-q4-v3-APPROUVE.txt et porte1-q4-v4-verdict.txt). L'expérience 387 est écartée (INVALIDE_METHODOLOGIQUEMENT, 3 défauts : régression logistique sur la balance fournie en entrée ; seed/graine non appariés ; seuil comparé entre moments différents). Cette mission EXÉCUTE, elle ne redébat pas.

I2. CONTRAT P1 (protocole approuvé, inchangé) : modèle = Transformer du banc T0 (exp. 384 : attention, D=192, MAXLEN=65, ~0,4 M param.) ; A = Dyck n_paires=8 (budget A = 1500 pas) ; B = Dyck n_paires=16, B_MAX = 400 pas, jeu de test FIXE de 400 exemples, loss évaluée toutes les 20 pas ; loss cible = positions cibles valides SEULEMENT (masque, comme exp. 384) ; bras appariés par graine {0,1,2} — depuis-zéro et après-A ; PILOTE = bras depuis-zéro graine 0, exécuté EN PREMIER, seuil P1 = sa loss au pas 200, CONSIGNÉ DANS UNE CONTRIBUTION avant toute autre soumission ; mesure à zéro pas (loss_0) dans la MÊME grandeur que le seuil, publiée avec chaque courbe ; censure (seuil non atteint en 400 pas) → paire NON INFORMATIVE ; poids appris par assignation/augmentation sur des noms déclarés dans poids_concernes (jamais optimizer.step() seul) ; hypothese_id=533 ; graine écrite sous le nom `seed` ; temps-à-seuil = premier pas évalué (multiple de 20) avec loss ≤ seuil.

I3. BRAS APRÈS-A — MÉCANISME cle_etat (amendement v3.2, seule façon légitime d'attester le redémarrage) : le bras après-A d'une graine g est produit par DEUX soumissions SÉPARÉES donnant la MÊME cle_etat (« q4-a-g<g> ») et hypothese_id=533. Soumission 1 : VÉRIFIE d'abord que etat/ est vide (sinon elle s'arrête et le signale), entraîne A (1500 pas), puis écrit etat/checkpoint.npz (poids du modèle SEULEMENT — state_dict, jamais l'état d'optimiseur) et etat/sha256-checkpoint.txt (SHA-256 du checkpoint, calculé par le script) — chemins purement littéraux « etat/… ». Soumission 2 (PROCESSUS OS NEUF, garanti par le harnais) : lit UNIQUEMENT etat/checkpoint.npz et etat/sha256-checkpoint.txt, RECALCULE le SHA-256 et publie les DEUX empreintes côte à côte dans metrics.json (sha256_consigne, sha256_recalcule, sha256_identique) ; si sha256_identique est faux, la soumission s'arrête et le bras est INVALIDE ; sinon elle entraîne B (400 pas) et publie la courbe. Un bras dont une des deux soumissions échoue ou dont les empreintes diffèrent est INVALIDE — jamais compté comme NÉGATIF PROPRE ni comme censure ; on relance alors la paire entière sous une NOUVELLE cle_etat (une relance par graine au plus, au-delà la graine compte NON CONCLUANT). Interdits : subprocess, rechargement en mémoire dans le même script, chemin non littéral, tout autre fichier de etat/ influençant B.

I4. NOMS DE MÉTRIQUES FIXÉS (pour lire_resultats et la comparaison des bras) : bras depuis-zéro et phase B : {"graine", "pas", "loss_cible", "loss_0", "tokens_vus", "tokens_au_seuil"} ; phase A : {"graine", "phase", "pas_total", "sha256_checkpoint"} ; phase B après-A : les mêmes que depuis-zéro plus {"sha256_consigne", "sha256_recalcule", "sha256_identique"}. Écrire metrics.json en UNE SEULE opération (jamais d'append).

I5. APPEL RÉEL — AUCUNE ANNONCE SANS APPEL. Le PILOTE est soumis au TOUR 1 (soumettre_developpement, hypothese_id=533). Seul un appel effectif compte (le compteur de quota tranche). Si la sonde échoue ou si le contrôle statique refuse : corriger et resoumettre AU TOUR SUIVANT, sans délibération longue.

I6. ORDRE ET PRIORITÉS (quota de session : 6 soumissions) : (1) pilote depuis-zéro graine 0 + seuil P1 consigné ; (2) après-A graine 0 complet (2 soumissions cle_etat « q4-a-g0 ») ; (3) depuis-zéro graines 1-2 (UNE soumission, plan {seed:1} puis {seed:2}) ; (4) après-A graines 1-2 si le quota reste (cle_etat « q4-a-g1 », « q4-a-g2 »). Tout ce qui n'a pas été acquis ici est reporté à la mission 331 avec le même protocole, sans le redébattre. Le bras après-A′ et la paire P2 (COPIE) sont des missions SUIVANTES (331+) : ils utiliseront le MÊME mécanisme cle_etat (condition de symétrie de la Porte, consignée ici avant tout calcul).

I7. PLAN DE BUDGET CONSIGNÉ (condition 5 de la Porte, vérifiée AVANT le pilote) : Q4 restante ≈ 14,9 $ sur 20 (dépensés : ~5,1 $ sur 327-329). P1 complète = au plus 6 soumissions ici + ~2 en 331 ; P2 et A′ dans le même ordre — le total reste sous le plafond. Toute réduction de périmètre se décide AVANT une session, jamais en cours de route.

I8. VERDICT ET DÉCISION. La décision P1 porte sur la PAIRE P1 seule (transfert après-A vs depuis-zéro) : SOUTENUE = transfert établi (ratio<1 sur les 3 graines ET diff. moyenne appariée > 2 écarts-types, avec le fait consigné que la comparaison au bras A′ et la paire P2 restent dues — le verdict Q4 GLOBAL sera rendu en fin de série, pas ici) ; REFUTEE = NÉGATIF PROPRE (2 paires informatives, critère échoué) ; NON_CONCLUANTE = NON CONCLUANT (paire non informative, bras invalide, censure, données incomplètes) ; NON_TESTEE = rien acquis. Dernière contribution : « DECISION P1 : <verdict> — justification », avec le verdict Q4 local explicite et les valeurs par graine publiées.

I9. RÉGIME ET PÉRIMÈTRE. Régime A (développement). Aucune nouvelle hypothèse. Aucun marqueur de résultat sans fait du registre. Q1-Q3, P2/COPIE, bras A′, recalibrage du banc T0 et réouverture de memoire-test : hors périmètre (missions suivantes).

### Hors périmètre

Q1/Q2/Q3 ; la paire P2 (Dyck → COPIE) ; le bras après-A′ ; recalibrer le banc T0 ; rouvrir memoire-test ; proposer une nouvelle hypothèse ; toute dépense hors quota.

### Ce que vous avez à faire

1. Relire en une phrase le point de reprise (327-329 : zéro expérience Q4 exploitable ; la 387 écartée ; le blocage « redémarrage processus » est levé par cle_etat).
2. SOUMETTRE le pilote depuis-zéro graine 0 au tour 1 (I5) et consigner le seuil P1 (loss au pas 200) dans la contribution suivante (I2).
3. Produire le bras après-A graine 0 via les deux soumissions cle_etat (I3) en respectant l'ordre I6.
4. Étendre aux graines 1-2 tant que le quota le permet (I6).
5. Rendre « DECISION P1 : … » avec le verdict Q4 local explicite et les valeurs par graine (I8) ; si des bras manquent, NON_CONCLUANTE et préparer la suite en 331.

### Contraintes

Quota de soumissions : tel qu'affiché par la session (6). Contrat 10 points obligatoire à chaque soumission. Format marqué des affirmations (##H/##E#…) uniquement pour des faits du registre. Régime A.
