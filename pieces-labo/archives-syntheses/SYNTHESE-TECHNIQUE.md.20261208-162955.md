# SYNTHESE-TECHNIQUE — état après mission 208 (session LIVRABLE_OK)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (expériences antérieures, registre).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; le banc 330 (chap. 8) est INVALIDE_METHODOLOGIQUEMENT.

## Chapitre 2 — linéaires des pilotes B/C
Structure et fonctionnement : réseaux linéaires des pilotes B et C, protocoles d'oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique sous entraînement séquentiel — VALIDÉ (pilotes B/C, archives).
- Protection par rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique type SI seule — VALIDÉ (295) mais NON INTERPRÉTABLE.

## Chapitre 3 — LIF 64
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Propriétés de la couche LIF isolée — consignées dans les archives.
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs historiques recherche-ia
Structure et fonctionnement : bancs historiques de la série recherche-ia (grilles factorielles, témoins).
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (clôture restreinte à W1, W2 non testé, décision 272).
- Fil audit contrat↔metrics.json — CLOS (284/286/287/289 VALID, 285/288 INVALID).

## Chapitre 5 — composition rejeu contingent × importance paramétrique (SI), P=17
Structure et fonctionnement : réseau tanh 6→2→1 (P=17 : W1(6,2), b1(2), W2(2,1), b2(1)), MSE, SGD manuel lr=0.05, phase A = 200 pas sur A, ancrage des poids si si=1, phase B = 200 pas sur B avec rejeu contingent (mini-batch de 8 tiré dans A) si rejeu=1 et pénalité SI (Omega = somme des grad² + xi, lmb=0.5) si si=1, puis phase neutre de mesure (old_mse_brut sur A, new_mse sur B). Grille 2×2 (rejeu × si) × 16 graines.
Propriétés testées et résultats :
- Métrique d'interaction I_s dans 324 — MORTE : identique sur les 4 cellules à graine fixée alors que les primaires varient (60/64 lignes) ; INVALIDE comme mesure d'interaction (R210/R211).
- I_s recalculée DANS la boucle cellule (327) — MORTE à nouveau : constantes ×4 cellules à graine fixée, primaires vivantes (seed 0 : 0.769/0.295/0.172/0.230).
- Témoin de régression 'figee' dans 327 — NON EXÉCUTÉ (0 témoin à l'inventaire).
- Contrôle de vivacité à deux niveaux (328, VALID) — INVALIDE_METHODOLOGIQUEMENT pour l'objectif visé : témoin 'figee' écrit en dur comme identité nulle ⇒ ne reproduit pas la faute de 324.
- Métriques PRIMAIRES de 324 — VIVANTES et discriminantes (seed 0 : 0.7687/0.2953/0.1723/0.2301 ; seed 8 : 1.1593/0.4126/0.0664/0.2142) — 196, confirmé 197.
- Mécanisme SI sur les primaires — ACTIF, signe contextuel : améliore old_mse_brut à rejeu=0 (0.7687 → 0.2953), le dégrade à rejeu=1 (0.1723 → 0.2301).
- Budgets d'état de 324 — VIVANTS : budget_etat_si = 17/0, budget_etat_rejeu = 56/0 (196).
- Point de calcul de I_s dans 324 — LOCALISÉ (197) : liste_I_s accumulées HORS boucle cellule (réserve : fenêtre 8000–11768).
- I_s_corrige dans 324 — IDENTIQUE à I_s sur les 60 lignes lues ; decal_term ≡ 0 ⇒ I5 non satisfait.
- Interaction rejeu × SI en RÉTENTION (329, 198) — ESTIMÉE, signe stable : I_s_cellule positive 16/16 (0.043655 → 0.802720), moyenne +0.3876.
- Interaction rejeu × SI en ACQUISITION (329, 198) — HÉTÉROGÈNE : I_s_new_cellule change de SIGNE (10+/6−), moyenne +0.0498.
- Conclusion d'axe autorisée (198) — « interaction CONDITIONNELLE au régime d'acquisition », jamais « interaction positive » (O4).
- Incertitude de I_s — NON CALCULÉE : une valeur par graine ⇒ incertitude INTER-GRAINES seulement ; aucun bootstrap exécuté en 198–208.
- Effet net de SI en composition — INDÉTERMINÉ puis REFUSÉ (199) : rétention favorable 16/16, acquisition de signe mixte, contrôle d'acquisition ABSENT par conception.
- VERDICT DE CLÔTURE du fil composition rejeu×SI (199) — NON MESURÉE au sens strict ; fil DÉCLARÉ CLOS, réouverture conditionnée à six exigences.
- Pseudo-IC « de main » (199) — INVALIDE_METHODOLOGIQUEMENT.
- Statistique inter-graines de I_s_cellule (199) — 16/16 positives, min 0.043655, max 0.802720, moyenne 0.4066 ; IQR et médiane NON CERTIFIÉS.
- Appariement déclaré du banc 329 (199) — NON DÉMONTRÉ (56 exemples de rejeu contre 17 paramètres SI).
- Statut d'axe de la composition 1 — CLOS, inchangé en 200–208.
- Statut de I_s_cellule après l'audit 203 — PRÉSENTE sous son nom propre (11 clés, 128/128), constante intra-groupe mais variable inter-graines (32 valeurs, −0.7916 à 0.8027) ⇒ granularité par graine ; « dérivées mortes » RETIRÉ par son autrice.
- Montage P=17 comme contrainte de conception (204) — une fraction d'isolation scalaire peut désigner le MÊME sous-ensemble ⇒ facteur inerte par construction (R214(b), reproduit par 325). Déclarer une LISTE DE NOMS.
- Non-inertie d'un facteur d'isolation sur P=17 — NON TESTÉE.
- Effets principaux de `si` sur 327 (recalculs 206) — VIVANTS ET SIGNÉS : si|new_mse = +0.2317 (16/16 +) ; si|old_mse_brut = −0.1298 (15/16 −) ; rejeu|old_mse_brut = −0.4615 (16/16 −) ; rejeu|new_mse = +0.0649 (15/16 +). RECALCULS, pas des champs publiés.
- Stabilité du signe de l'effet de `si` selon le régime — NON SOUTENABLE au-delà de 327 : sur 329, effet de si = +0.323704 à rejeu=0 (16/16 +) et −0.063862 à rejeu=1 (2/16 +) ⇒ LE SIGNE CHANGE avec le régime. Un effet principal mesuré sur un seul régime est CONDITIONNEL et ne se généralise pas.

## Chapitre 6 — composition KV × rejeu (325, 326, puis 330)
Structure et fonctionnement : banc KV × rejeu (325 et 326, VALID, mission 193) ; table KV alimentée en phase 1, gelée en phase 2. La mission 201 a produit un troisième banc (330) destiné à lever le gel de P2 ; statut INVALIDE_METHODOLOGIQUEMENT (chap. 8).
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ : MSE identiques entre kv=0 et kv=1.
- old_mse_fusion de 325 — INVALIDE_METHODOLOGIQUEMENT : injection d'oracle de A ((1−λ)·y_net + λ·yA, keys=uA, values=yA posés AVANT la phase 1).
- I_s_fusion (325) et I_s_brut (326) — MORTES : constantes entre cellules, cause = table KV gelée en phase 2.
- Trois affirmations de 194 réfutées par le code — RÉFUTÉES.
- Composition KV × rejeu sur 325/326 — NON TRANCHÉE.
- Acquisition sous 330 (201, 60/80 lignes) — DÉGRADÉE PAR CHAQUE FACTEUR SÉPARÉMENT : new_mse 16/16 dégradée par kv seul (0.023389 → 0.4676) et 16/16 par rejeu seul (0.023389 → 0.270015).
- Conséquence O4 sur 330 — AUCUN BÉNÉFICE NET REVENDICABLE (I8).
- Composition KV × rejeu après 208 — TOUJOURS OUVERTE (I10) ; preuve manquante : banc séparant les trois mécanismes confondus de 330 (sous-axe 201-F, NON TESTÉ).

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité de la mission 203
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, VALID, dossier experiences_labo/dev-20261208-120419-455074/sortie, 128 enregistrements = 32 couples (temoin, seed) × 4 cellules, 16 graines, témoins 'principal' et 'figee'). Code exécuté _candidat.py (8798 car.) : dérivées calculées DANS la boucle graine, APRÈS les 4 cellules, à partir de leurs primaires. La mission 203 a tranché la question de la FORMULE par lecture du code et recalcul sur l'artefact complet.
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203) — ONZE clés, pas trois (I_s_cellule, I_s_new_cellule, diff_simple, diff_simple_si, new_mse, old_mse_brut, rejeu, seed, si, temoin, vivacite_controle), chacune 128/128 ⇒ l'invariant « exactement trois colonnes » RÉFUTÉ (artefact d'affichage, R213).
- Formule de diff_simple (203, code) — ÉTABLIE : old[(0,0)] − old[(1,0)], simple différence, si figé à 0, aucun terme croisé ; diff_simple_si = old[(0,0)] − old[(0,1)].
- Constance intra-groupe de diff_simple (203) — CONFIRMÉE : 0/32 violation, écart max 0.0 ; constance ×4 = répétition ATTENDUE d'une grandeur qui ne dépend que de deux cellules sur quatre.
- diff_simple vs contraste croisé (203) — JAMAIS ÉGALE (0/32, écart max 0.8641) ⇒ « la double différence est cachée sous diff_simple » RÉFUTÉ.
- Dérivée d'interaction publiée sous son nom propre (203) — ÉTABLIE : I_s_cellule = (old(0,0)−old(1,0)) − (old(0,1)−old(1,1)) ; I_s_new_cellule idem sur `new`.
- Identité dérivée↔arithmétique de I_s_cellule (203) — SATISFAITE 16/16 graines principal ; ÉCART MAX 1.194 sur les 16 graines figee ⇒ DEUX FORMULES DISJOINTES sous un même nom.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT (reproduit par construction la faute de 324) ; ne branche pas I_s_new_cellule.
- vivacite_controle de 329 (203) — MAL CÂBLÉ : teste l'écart des primaires, pas des dérivées ; vaut 1 sur 128/128. Non invalidant.
- Moment d'émission des dérivées (203) — CONFORME à R217.
- Recalcul depuis les primaires par graine (202, 60/64 lignes) — NON REPRODUCTIBLE sur la graine 8 : recalcul 0.746729 contre 0.802720 publié ; seeds 0 et 12 recalcul = publié. Cause de l'écart NON LUE.
- Diagnostic « défaut dans la formule » — RÉFUTÉ et retiré (198) ; « défaut de placement ou d'absence de variance des primaires » — RÉFUTÉ.
- Critère de clôture « étendue inter-cellules non nulle » — RÉFUTÉ (198) ; critère correct = identité dérivée↔arithmétique par graine + variance inter-graines.
- Pré-enregistrement puis ré-exécution du même banc comme « prédiction falsifiable » — RÉFUTÉ (198).
- « L'IC bootstrap est structurellement hors d'atteinte » (199) — REFORMULÉ : décision de cadrage, pas impossibilité technique.
- new_mse(si=1) > new_mse(si=0) comme preuve d'interaction (199) — ÉCARTÉ : effet marginal de SI.
- Réexamen de 324 et 327 sous la grille « dérivée par graine répétée » — NON TESTÉ (proposé 197, non revérifié 200–208).
- Bilan de l'audit (202–203) — PRÉALABLE À TOUTE COMPOSITION : une composition dont les dérivées ne coïncident pas avec leur recalcul n'est pas citable.
- Conclusion autorisée sur la dérivée de 329 (203) — au plus « 329 publie diff_simple, qui n'est pas une interaction ; la dérivée d'interaction existe sous son nom propre ». JAMAIS « l'effet rejeu×si est nul » ni « 329 est invalide ».
- Fenêtre de code non lue en 203 — 8000–8798 car. : conclusion définitive sur les formules, CONDITIONNELLE sur l'ORDRE des derniers appels d'émission.

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, dossier experiences_labo/dev-20261208-132629-342042, exécuté en 201 sous contrat 10 points. Lecture : 60/80 lignes.
Propriétés testées et résultats :
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT.
- Témoin déclaré au contrat et exécuté (I5) — NON SATISFAIT : registre `témoins : —` ; écrire le témoin dans `lignes` n'est pas l'exécuter.
- Identité arithmétique par graine comme critère d'acceptation (I6) — NON ÉTABLIE comme certifiant la mesure.
- Facteur kv — NON IDENTIFIÉ : append de slots, ni gel ni gradient ; trois mécanismes confondus.
- Métriques primaires de 330 — VIVANTES et discriminantes (chap. 6).
- Métrique dérivée d'interaction de 330 — NON PUBLIÉE : `_labo.serie('derivations')` jamais appelé.
- Moment de mesure de old_mse_brut — CONFORME : après P2.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- « Le report de la soumission est une impossibilité » — RÉFUTÉ : 5 soumissions restaient disponibles.
- Conclusion autorisée sur la composition KV×rejeu — AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10).
- Conditions d'acceptabilité d'une 202 (posées 201, NON TESTÉES) — alternatives, pas résultats.
- Statut de 330 dans la couverture des preuves (208) — le rapport de la 208 signale à nouveau la déclaration « invalide » d'agents alors que le registre porte EXPERIMENT_VALID : INCOHÉRENCE DE VOCABULAIRE RÉCURRENTE (11 occurrences signalées en 208). Elle ne change PAS le statut scientifique : 330 reste INVALIDE_METHODOLOGIQUEMENT comme instrument, et EXPERIMENT_VALID au registre.

## Chapitre 9 — masque informé vs masque aléatoire apparié, puis masque × rejeu (expérience 331, mission 205)
Structure et fonctionnement : fil désigné en 204, exécuté en 205 (expérience 331, VALID, dossier experiences_labo/dev-20261208-141940-211404/sortie, 96 enregistrements, 16 graines appariées). Objet : sur P=17, comparer un masque d'isolation informé à un masque ALÉATOIRE de densité égale, à vivier identique, avec bras témoin non masqué ; banc tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1}. Bilan par recalcul en 206.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » comme fait établi — NON ÉTABLI : CONTESTÉ (204) ; arXiv:2609.32771 (informé 71.05 % vs aléatoire apparié 47.13 %) contre arXiv:2610.12744 (masque guidé par gradient ≤ aléatoire à densité appariée). Deux [CLAIM_SUPPORTE] opposés.
- Cause de confusion (204) — VIVIER DE TIRAGE (gradient de lora_A nul ⇒ tirage confiné à lora_B) ; transposition P=17 : vivier identique, fraction en liste de noms.
- Troisième point du désaccord (204) — arXiv:2512.08048 : masquage aléatoire simple ≥ baselines fortes en continu test-time ; régime différent, contexte seulement.
- Facteur masque de 331 comme mécanisme de rétention — RÉFUTÉ (206) : masque sur 17/17 paramètres, gradients zéro-és partout ⇒ GEL TOTAL (R220) ; old_mse_brut = 0.312276 dans les quatre combinaisons contre 0.000795 pour 'aucun'.
- Lecture « masque informé sans avantage » comme résultat scientifique — ARTEFACT DE CONSTRUCTION : informe ≡ aleatoire à écart max 0.0 sur 32/32 paires ; new_mse = 0.385107 contre 0.000839 (aucun, rejeu=0) et 0.251028 (aucun, rejeu=1).
- Facteur rejeu sous masque dans 331 — INERTE ; interaction masque × rejeu NULLE PAR CONSTRUCTION.
- Non-inertie du facteur d'isolation — RÉFUTÉE en pratique sur 331 ; l'exigence de conception (204) reste la règle.
- Statut d'isolation en régime task-free — NON TRANCHÉ PAR LECTURE (source 10.1007/s11063-025-11792-4 en [URL_OK] seulement).

## Chapitre 10 — terme de perturbation sur les poids, isolé du shrink, à dose contrôlée (mission 207, expérience 332)
Structure et fonctionnement : banc P=17 (tanh 6→2→1, phases A/B du chap. 5), exécuté en 207 sous contrat 10 points (expérience 332, EXPERIMENT_VALID, dossier experiences_labo/dev-20261208-150759-014059/sortie, hypothèse 390). Facteur unique : σ ∈ {0 ; 0.005 ; 0.02} en perturbation des POIDS (`W + σ·ε`), ε apparié par (graine, pas) entre bras, loi de ε indépendante de σ. Un seul témoin σ=0. Régime de rejeu FIXÉ et publié : `rejeu=0.0`, `one_shot_post_phase2`. 16 graines. Métriques `ecart_au_temoin_old` et `ecart_au_temoin_new`, une valeur par (graine, σ) — 48 paires uniques. Lecture : 48 lignes par_graine.
Propriétés testées et résultats :
- Contrôle d'implémentation no-op (I3) — VALIDÉ : e(σ=0) = 0 exactement sur 16/16 graines. Ce contrôle valide le CODE, il n'est PAS un résultat expérimental.
- Classement I6 — BRANCHE (iii) « vivant mais signe non certifié » : vivacité acquise (écart non nul à σ>0), seuil 15/16 non atteint. AUCUN SIGNE PUBLIÉ.
- Signe sur `ecart_au_temoin_old` — NON CERTIFIÉ : 10/16 positifs à CHAQUE dose ; IC contenant zéro ; signe-flip p≈0.52, Wilcoxon p≈0.72, t inter-doses 0.747.
- Signe sur `ecart_au_temoin_new` — NON CERTIFIÉ : 11/16 positifs.
- Effet non nul mais hétérogène — VALIDÉ : |e|/old₀ = 0.0188 (σ=0.005) et 0.0752 (σ=0.02) ; 2/16 puis 10/16 graines dépassent 5 % de leur propre old₀ ; 0/16 dépassent la sd inter-graines du témoin (0.9121, gonflée par une queue lourde : min 0.0067, max 3.6608) ⇒ « aucun effet » ÉCARTÉ.
- Proportionnalité en σ de l'écart au témoin (recalcul indépendant 207) — ÉTABLIE EN POPULATION : e(0.02) = 3.9743·e(0.005), R² = 0.99955, sd résidus 0.001335 vs sd(e_0.02) 0.06302 ; avec constante pente 3.9641, ordonnée 0.000964 ; 16/16 signes concordants. NON une exactitude par graine : max|résidu|/|e_σ=0.02| = 0.87 sur la graine 1005.
- Ordonnée lue comme « ≈ 0,1 % de l'effet moyen » — CORRIGÉE : 0.000964 vaut ~35 % de l'effet à σ=0.005 (0.002740).
- « La dose est une échelle » versée comme RÉSULTAT — REFUSÉE : prédiction triviale de l'opérateur `W + σ·ε` à ε apparié ⇒ contrôle d'implémentation (I3) ; inférence de la Critique restée OUVERTE (inf-8-Critique-1).
- Écart à la proportionnalité — MESURÉ, NON INTERPRÉTÉ : ~8 % de l'effet moyen en population, jusqu'à 87 % sur une graine ; ni courbure, ni saturation, ni optimum établis avec deux doses.
- Non-monotonie d'arXiv:2609.20162 — NON TRANCHABLE : deux doses PROPORTIONNELLES ne peuvent produire d'optimum détectable ; preuve manquante = plan de doses non proportionnelles.
- Régime rejeu > 0 — NON EXERCÉ : résultat CONDITIONNEL à `rejeu=0.0` (I8).
- Budget d'état (I9) — ÉTAT (b) INEXISTANT : aucun coût d'état mesuré ; l'état (a) « nul par construction » (bruit i.i.d. sans générateur persistant) est le cas applicable, à déclarer comme tel.
- Corrélations entre canaux — corr(old₀,new₀) = +0.651, r² ≈ 0.06 : RÉFUTE l'anticorrélation mécanique et la lecture « deux composantes de signe opposé ».
- Émission des dérivées et drapeaux (I10) — 48 paires (graine, σ) uniques, aucune duplication ; émission dans la boucle cellule et variation des drapeaux NON attestées ni infirmées (hors fenêtre de code).
- « e/σ² » comme métrique — RETIRÉ (dénominateur ~3.7e−6).
- « e_new quasi insensible à la dose » — RETIRÉ : différence d'échelle entre canaux, pas une insensibilité.
- Verdict de la session 207 — NON_CONCLUANTE (24 décisions), LIVRABLE_HOLD sur `inference_validation` (inf-8-Critique-1) ; DRIFT_NONE ; 143 appels modèles, 1.3409 USD ; 1 recherche web, 0 ressource proposée.

## Chapitre 11 — banc 209 désigné : position dans la séquence vs âge, à budget de rejeu rare (mission 208, désignation)
Structure et fonctionnement : banc NON EXÉCUTÉ — la mission 208 est une désignation pure (quota de développement 0, aucune hypothèse nouvelle, aucune soumission). Objet désigné pour la 209 : séquence de TROIS tâches, ordres appariés A→B→C contre C→B→A sur les mêmes tâches, deux moments de mesure (après B et après C), budget de rejeu RARE déclaré et FIXE, appariement par graine, contrôles déclarés : similarité inter-tâches (A↔B vs B↔C) et identité des tâches. L'écart à âge apparié est déclaré CHOIX DE CONCEPTION, pas fait.
Propriétés testées et résultats :
- Exécution du banc 209 — NON TESTÉE (désignation seule ; aucune expérience au registre cette session).
- « L'écart brut A−B > 0 est attendu par construction » — INFÉRENCE RETIRÉE en séance (Concepteur, tour 3, §2) : la prémisse « le rejeu ne restaure pas intégralement » est précisément ce que la 209 doit mesurer, et l'énoncé ne dit rien du signe à âge apparié. Retrait LOGIQUE, aucune preuve empirique invoquée.
- « La composition reste ouverte et corrigeable en un banc 2×2 » — INFÉRENCE IMPLICITE non soumise formellement (remarque de l'arbitre) : adossée aux synthèses (chap. 6, échecs 325/326/330), elle reste une ORIENTATION de mission, PAS un fait mesuré — à ne pas publier comme résultat.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ par le laboratoire ; la littérature établit que l'ordre des tâches est un facteur de PREMIER ORDRE (arXiv:2205.13323 ; arXiv:2502.03350), ce qui interdit de traiter la position comme un facteur secondaire.
- Séparation position vs similarité inter-tâches — NON RÉALISÉE par la littérature lue : arXiv:2205.13323 ne sépare pas position et identité de tâche ; NeurIPS 2024 (task similarity) impose la similarité comme variable contrôlée ⇒ la 209 doit la DÉCLARER.
- Régime « tampon de rejeu rare » — JUSTIFIÉ par la littérature (TEAL arXiv:2407.00673 ; MDPI Electronics 15(18):4143 : accuracy croissante avec la taille du tampon) comme le régime où la contrainte opère ; NON TESTÉ au laboratoire.
- Contre-point « décroissance avec la position » (Rouleau et al., NeurIPS 2018) — délimite le régime où le résultat vaudrait ; sert de contre-point explicite, PAS de preuve au laboratoire.
- Verdict de la session 208 — P1 = SOUTENUE (12 décisions, dernière rendue par la Critique) ; LIVRABLE_OK ; DRIFT_NONE ; 0 incident, 0 invitation ; 48 appels modèles (0.5150 USD) + 13 recherches web (0.1040 USD) = 0.6190 USD.

## Chapitre 12 — couverture des preuves, statuts, gouvernance et instrument de désignation
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum, état de l'instrument de novelty-check, gouvernance des sessions.
Propriétés testées et résultats :
- Expériences valides relues en 208 — AUCUNE (désignation pure ; la source factuelle est le rapport de session).
- Expériences valides non relues ni écartées (208) — 86 expériences (66 à 332, liste du rapport) ; aucune n'a été écartée avec motif.
- Statut périmé signalé (208) — expérience 330 déclarée invalide par des agents alors que le registre la porte EXPERIMENT_VALID (11 occurrences, récurrent depuis 198). INCOHÉRENCE DE VOCABULAIRE, sans effet sur le statut scientifique (chap. 8).
- Novelty-check sourcé (I2) — SATISFAIT en 208 : 13 recherches web (0.1040 USD), sources [CLAIM_SUPPORTE] du jour (arXiv:2205.13323, arXiv:2502.03350, arXiv:1909.08383, arXiv:2407.00673, Rouleau NeurIPS 2018, MDPI Electronics 15(18):4143, NeurIPS 2024 task similarity) ; 1 ressource [URL_INVALIDE] (MDPI AI 5(4):53, HTTP 404) écartée. Deux sources minimum par candidat retenu, citées dans la proposition 209.
- Gouvernance de la 208 — P1 finale = SOUTENUE (12 décisions, Critique en dernier), FINAL_STATUS LIVRABLE_OK, DRIFT_NONE (1 MISSION_DRIFT signalé par le garde, sans conséquence sur le verdict), 0 incident, 0 invitation. 48 appels modèles (0.5150 USD) + 13 recherches (0.1040 USD) = 0.6190 USD.
- Traçabilité I1 de la 208 — `proposer_hypothese` indisponible cette session (quota 0/0) : l'enregistrement de l'hypothèse 209 est REPORTÉ à la mission 209 — point de traçabilité à surveiller (remarque de l'arbitre).
- Marqueurs de la pièce 208 — DEBUT/FIN PROPOSITION et bloc canonique 209 présents dans le livrable fermé (vérification demandée par l'arbitre ; FINAL_GATE final_format PASS).
- Couverture des preuves en 208 — le gate `couverture_preuves` est N_A : la mission dispense explicitement de toute exigence de preuve expérimentale.
- Limites du garde (206–208) — le Model Guardian est déterministe et conservateur ; des violations subtiles peuvent lui échapper (l'arbitre finaliseur les couvre en partie).
- Conclusion de la 208 — SOUTENUE : la proposition 209 est écrite, complète, sourcée (≥ 2 sources par candidat) et sa pertinence justifiée ; AUCUN fait expérimental nouveau n'est établi par cette session.
