# Mission 331 — Q4 transfert A→B : correction du pilote (388 INVALID, diagnostic opérateur) puis paire P1 (opérateur, suite directe de la 330)

## MODÈLE CANONIQUE DE LA MISSION

### Acteurs

- **Documentaliste** : lit le registre et les artefacts (lire_resultats) ; vérifie chaque chiffre cité avant qu'il ne serve de prémisse.
- **Concepteur** : corrige et soumet via soumettre_developpement (hypothese_id=533, correction technique documentée) ; transmet le code du pilote via le champ contexte.
- **Critique** : vérifie chaque bras contre I2-I4 (motif d'écriture, clé seed, SHA-256, appariement) avant et après exécution.

### Question exacte

> Q4 — corriger le pilote P1 (388 INVALID : écritures d'attributs invisibles au contrôle lexical, clé graine au lieu de seed), le re-exécuter VALID, consigner le seuil P1, puis produire le bras après-A graine 0 via cle_etat.

### Invariants

I1. CONTINUITÉ — NE PAS REDÉBATTRE. La 330 a soumis le pilote (388) au tour 2 ; il est INVALID pour une cause mécanique UNIQUE, diagnostiquée par l'opérateur en I2. Le protocole P1 (contrat approuvé par la Porte 1, amendements v3.1 et v3.2, fichier pieces-labo/portes/) est INCHANGÉ : modèle Transformer T0 (D=192, MAXLEN=65), A = Dyck n_paires=8 (1500 pas), B = Dyck n_paires=16 (400 pas, jeu de test FIXE 400, évaluation toutes les 20 pas, loss cible = positions cibles valides seulement), bras appariés par graine {0,1,2}, seuil P1 = loss du pilote au pas 200 consigné AVANT les autres bras, censure → paire NON INFORMATIVE. Cette mission EXÉCUTE.

I2. DIAGNOSTIC OPÉRATEUR DE 388 — À APPLIQUER, PAS À REDISCUTER. Le contrat 388 déclarait poids_concernes = noms de MODULES (tok_emb, pos_emb, blocs, tete) mais le code écrivait des ATTRIBUTS (tok_emb.weight -= LR * tok_emb.weight.grad) : le contrôle lexical compte les écritures sur les NOMS déclarés, pas sur leurs attributs → BLOQUE apprentissage_reel sur les 4 noms × 2 phases. La descente tournait réellement (loss_cible 2,124 → 0,911 à 20 pas) : le défaut est la FORME d'écriture, pas l'apprentissage — toute relecture qui conclurait « aucune progression » est FAUSSE. RECETTE EXACTE (celle qui a fait EXPERIMENT_VALID sur 384, 12 noms) : des tenseurs NUS NOMMÉS — tok_emb = torch.nn.Parameter(torch.randn(V, D) * 0.02), pos_emb = …, Wq/Wk/Wv/Wo/W1/W2/b1/b2/W_out/b_out = … — chaque nom mis à jour par `nom -= lr * nom.grad` sous torch.no_grad(), et ces MÊMES noms déclarés dans poids_concernes. JAMAIS optimizer.step() seul, JAMAIS p.weight -= … (écriture d'attribut). Correctifs secondaires : clé metrics.json = "seed" (jamais "graine") ; AUCUN dict supplémentaire dans la liste metrics.json (chaque ligne porte "pas") ; la courbe complète (pas 0, 20, …, 400) avec loss_0 répétée par ligne (c'est voulu — mesure à zéro pas dans la même grandeur que le seuil) ; pas de ligne de synthèse hors liste.

I3. ORDRE D'EXÉCUTION (quota 6 soumissions, corrections techniques 2) : (1) SOUMMETTRE le pilote corrigé au plus tard au tour 2 — champ correction documenté : cause = « 388 INVALID : écritures d'attributs invisibles au contrôle lexical + clé graine au lieu de seed », correction = « recette I2 (tenseurs nus nommés, nom -= lr * nom.grad) », trace = « EXPERIMENT_VALID au registre » — et transmettre le code de 388 via le champ contexte (lire_resultats(388, voir_code=true)) pour que le dev-agent corrige la forme d'écriture sans réécrire l'architecture ; (2) consigner le seuil P1 = loss du pilote au pas 200 dans la contribution SUIVANTE, AVANT toute autre soumission ; (3) après-A graine 0 : deux soumissions SÉPARÉES avec la même cle_etat « q4-a-g0 » et hypothese_id=533 — soumission 1 : vérifier que etat/ est vide, entraîner A (1500 pas), écrire etat/checkpoint.npz (state_dict des poids SEULEMENT) et etat/sha256-checkpoint.txt (SHA-256 du checkpoint, chemins littéraux) ; soumission 2 (processus neuf) : lire UNIQUEMENT ces deux fichiers, recalculer le SHA-256, publier sha256_consigne/sha256_recalcule/sha256_identique côte à côte, s'arrêter si non identique (bras INVALIDE — jamais compté NÉGATIF PROPRE ni censure), sinon entraîner B (400 pas) et publier la courbe ; (4) depuis-zéro graines 1-2 (UNE soumission, plan {seed:1} puis {seed:2}) ; (5) après-A graines 1-2 si le quota reste (cle_etat « q4-a-g1 », « q4-a-g2 »). Tout ce qui dépasse le quota part en 332 sans redébat ; bras A′ et paire P2 (COPIE) = missions suivantes avec le MÊME mécanisme (symétrie consignée).

I4. PARALYSIE INTERDITE. Après le tour 2, toute contribution SANS soumission doit être une consignation de seuil, une vérification de résultat ou le verdict final — l'analyse de 388 est CLOSE (I2 fournit le diagnostic, ne pas la rouvrir). Si une soumission est refusée ou INVALID : corriger et resoumettre AU TOUR SUIVANT. Un quota inutilisé en fin de session est une violation de cette mission.

I5. VERDICT. La décision P1 porte sur la paire P1 seule : SOUTENUE = transfert établi (ratio<1 sur 3 graines, diff. moyenne appariée > 2 écarts-types, comparaison A′ et paire P2 consignées comme restant dues — le verdict Q4 GLOBAL est rendu en fin de série) ; REFUTEE = NÉGATIF PROPRE ; NON_CONCLUANTE = NON CONCLUANT (paire non informative, bras invalide, censure, données incomplètes) ; NON_TESTEE = rien acquis. Dernière contribution : « DECISION P1 : <verdict> — justification » avec le verdict Q4 local explicite et les valeurs par graine publiées.

I6. RÉGIME ET PÉRIMÈTRE. Régime A. Aucune nouvelle hypothèse (hypothese_id=533). Aucun marqueur de résultat sans fait du registre. Q1-Q3, P2/COPIE, bras A′, recalibrage du banc T0 : hors périmètre. Budget Q4 restant ≈ 14 $ sur 20.

### Hors périmètre

Q1/Q2/Q3 ; la paire P2 (Dyck → COPIE) ; le bras après-A′ ; recalibrer le banc T0 ; rouvrir memoire-test ; proposer une nouvelle hypothèse ; toute dépense hors quota.

### Ce que vous avez à faire

1. Relire en une phrase le point de reprise : 388 INVALID pour une cause mécanique unique (I2), quota 330 intact à 5/6 jamais utilisé, aucune décision rendue.
2. SOUMETTRE le pilote corrigé (recette I2, correction technique documentée) au plus tard au tour 2 (I3).
3. Consigner le seuil P1 (loss au pas 200 du pilote VALID) dans la contribution suivante.
4. Produire le bras après-A graine 0 via les deux soumissions cle_etat « q4-a-g0 » (I3), puis étendre aux graines 1-2 tant que le quota le permet.
5. Rendre « DECISION P1 : … » avec les valeurs par graine ; si des bras manquent, NON_CONCLUANTE et préparer la suite en 332.

### Contraintes

Quota de soumissions : tel qu'affiché (6, corrections 2). Contrat 10 points obligatoire à chaque soumission. Format marqué des affirmations (##H/##E#…) uniquement pour des faits du registre. Régime A.
