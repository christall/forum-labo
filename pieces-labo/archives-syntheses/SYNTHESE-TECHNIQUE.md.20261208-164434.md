# SYNTHESE-TECHNIQUE — état après mission 209 (session LIVRABLE_HOLD)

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
Structure et fonctionnement : réseau tanh 6→2→1 (P=17), MSE, SGD manuel lr=0.05, phase A = 200 pas, ancrage des poids si si=1, phase B = 200 pas sur B avec rejeu contingent (mini-batch de 8 tiré dans A) si rejeu=1 et pénalité SI si si=1, puis phase neutre de mesure (old_mse_brut sur A, new_mse sur B). Grille 2×2 × 16 graines.
Propriétés testées et résultats :
- I_s dans 324 — MORTE (identique ×4 cellules à graine fixée, primaires vivantes, 60/64 lignes) ; R210/R211.
- I_s recalculée en boucle cellule (327) — MORTE à nouveau (seed 0 : 0.769/0.295/0.172/0.230).
- Témoin 'figee' dans 327 — NON EXÉCUTÉ (0 témoin à l'inventaire).
- Contrôle de vivacité à deux niveaux (328, VALID) — INVALIDE_METHODOLOGIQUEMENT pour l'objectif visé (témoin écrit en dur).
- Primaires de 324 — VIVANTES et discriminantes (seed 0 : 0.7687/0.2953/0.1723/0.2301 ; seed 8 : 1.1593/0.4126/0.0664/0.2142).
- Mécanisme SI sur les primaires — ACTIF, signe contextuel (0.7687 → 0.2953 à rejeu=0 ; 0.1723 → 0.2301 à rejeu=1).
- Budgets d'état de 324 — VIVANTS : si 17/0, rejeu 56/0.
- Point de calcul de I_s dans 324 — LOCALISÉ (197) : accumulée HORS boucle cellule (fenêtre 8000–11768).
- I_s_corrige dans 324 — IDENTIQUE à I_s, decal_term ≡ 0 ⇒ I5 non satisfait.
- Interaction rejeu × SI en RÉTENTION (329, 198) — ESTIMÉE : I_s_cellule positive 16/16 (0.043655 → 0.802720), moyenne +0.3876.
- Interaction rejeu × SI en ACQUISITION (329, 198) — HÉTÉROGÈNE : signe mixte (10+/6−), moyenne +0.0498 ⇒ « interaction CONDITIONNELLE au régime d'acquisition ».
- Incertitude de I_s — NON CALCULÉE : incertitude inter-graines seulement, aucun bootstrap sur ce fil en 198–209.
- Effet net de SI en composition — INDÉTERMINÉ puis REFUSÉ (199).
- VERDICT DE CLÔTURE du fil rejeu×SI (199) — NON MESURÉE au sens strict ; fil CLOS, réouverture conditionnée à six exigences.
- Pseudo-IC « de main » (199) — INVALIDE_METHODOLOGIQUEMENT.
- Statistique inter-graines de I_s_cellule (199) — 16/16 positives, min 0.043655, max 0.802720, moyenne 0.4066 ; IQR/médiane NON CERTIFIÉS.
- Appariement déclaré de 329 (199) — NON DÉMONTRÉ (56 exemples contre 17 paramètres SI).
- Statut d'axe de la composition 1 — CLOS, inchangé en 200–209.
- I_s_cellule après l'audit 203 — PRÉSENTE sous son nom propre (11 clés, 128/128), constante intra-groupe, variable inter-graines (32 valeurs, −0.7916 à 0.8027).
- Montage P=17 comme contrainte de conception (204) — une fraction scalaire peut désigner le MÊME sous-ensemble ⇒ facteur inerte par construction ; déclarer une LISTE DE NOMS.
- Non-inertie d'un facteur d'isolation sur P=17 — NON TESTÉE.
- Effets principaux de `si` sur 327 (206) — VIVANTS : si|new_mse +0.2317 (16/16) ; si|old_mse_brut −0.1298 (15/16) ; rejeu|old_mse_brut −0.4615 (16/16) ; rejeu|new_mse +0.0649 (15/16) — RECALCULS.
- Stabilité du signe de l'effet de `si` — NON SOUTENABLE au-delà de 327 : sur 329, +0.323704 à rejeu=0 (16/16 +) et −0.063862 à rejeu=1 (2/16 +) ⇒ LE SIGNE CHANGE avec le régime.

## Chapitre 6 — composition KV × rejeu (325, 326, 330, puis 333)
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID, mission 193), table alimentée en P1 et gelée en P2 ; 330 (201) lève le gel mais est INVALIDE_METHODOLOGIQUEMENT (chap. 8) ; 333 (209, EXPERIMENT_VALID, dossier experiences_labo/dev-20261208-155439-343744/sortie, SHA256 84ea601acc1af0fe581340f9f03e81149b9ade7bb8aef5d33cf8fb07dad71f7a) : 2×2 kv × rejeu, 16 graines appariées, phases A puis B, phase neutre de mesure, sortie réseau seule (gamma=0), 80 lignes par graine, code exécuté lu.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1).
- old_mse_fusion de 325 — INVALIDE_METHODOLOGIQUEMENT (oracle de A posé avant la phase 1).
- I_s_fusion (325) et I_s_brut (326) — MORTES (table KV gelée en P2).
- Trois affirmations de 194 — RÉFUTÉES par le code.
- Composition KV × rejeu sur 325/326 — NON TRANCHÉE.
- Acquisition sous 330 — DÉGRADÉE par chaque facteur séparément (0.023389 → 0.4676 par kv ; → 0.270015 par rejeu) ⇒ aucun bénéfice net revendicable (I8).
- Interaction KV × rejeu sur 333 (209) — NON CONCLUANTE : moyenne +0.0104, sd 0.0479, 10/16 positives, IC bootstrap (−0.0126 ; 0.0327) contenant zéro ⇒ I5 non atteint, AUCUN SIGNE PUBLIÉ.
- Effets simples de 333 — rejeu|kv=0 −0.0832 (11/16 −) ; rejeu|kv=1 −0.0728 (12/16) ; kv|rejeu=0 +0.0016 ; kv|rejeu=1 +0.0120 ; leur différence EST I_kr.
- Contrôle (i) arithmétique sur 333 — SATISFAIT (recalcul depuis les primaires reproduit I_kr par graine).
- Contrôle (ii) sur 333 — DEUX NIVEAUX : 0.0 exactement au niveau CELLULE (I_kr y est une réécriture de l'effet rejeu à kv=1) ; 0.2045 au niveau GRAINE. (ii) nul ⇒ réécriture (mort) ; non nul ⇒ vie, sans préjuger du causal (R224).
- Lecture binaire du (ii) comme critère de mort — RÉFUTÉE : non nul ≠ interaction autonome (333) ; nul = réécriture (333) ; dans 329 (+0.388) et 330 (+1.16) le (ii) est non nul sans réécriture.
- Précision de I_kr sur 333 — faible dispersion par CORRÉLATION, pas par puissance : corr(es0,es1)=0.9668 (attendu 0.239) ; corr(c00,c10)=0.9872 (trajectoire P1 partagée) contre corr(c00,c01)=0.0884.
- « Banc sous-résolu pour une interaction » — RÉFUTÉ : à n=16, sd=0.048, une interaction de 0.05 donnerait t≈4.17 ; seule survit la borne |I_kr| ≲ 0.05 non distinguable de zéro (R225).
- « Robustesse au choix de fonction de mesure » — RETIRÉE (ratios sd 0.5034 / 0.6003, covariance +0.7968).
- « Copie figée » / « mémoire figée » / « γ=1 exactement » — RÉFUTÉES et RETIRÉES (r=0.1653 entre old_mse_fusionne(1,0) et (1,1) ; déplacement −0.03932 sous rejeu).
- « Compromis » entre effets simples de signe opposé — RETIRÉ : les deux MSE portent s (R226).
- Défauts de contrat de 333 — (a) clé d'agrégation sans `temoin` UNIQUE (cinq clés × 16) ; (b) `table_zeros` NON INTERPRÉTABLE (V_cur=0 ⇒ facteur (1−V_cur²)=1 dans grad_W via K) ; (c) `I_kr` ABSENTE du code exécuté ; (d) rétention mesurée sur le réseau nu y_A_net (hypothèse déclarée, non testée) ; (f) sans objet.
- `old_mse_fusionne` comme second critère — ÉCARTÉ (hors I5).
- Composition KV × rejeu après 209 — TOUJOURS OUVERTE ; sous-axe 201-F (banc séparant les trois mécanismes de 330) NON TESTÉ.

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité de la mission 203
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, VALID, dossier experiences_labo/dev-20261208-120419-455074/sortie, 128 enregistrements = 32 couples (temoin, seed) × 4 cellules, 16 graines, témoins 'principal' et 'figee'). Code exécuté _candidat.py (8798 car.) : dérivées calculées DANS la boucle graine, APRÈS les 4 cellules.
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203) — ONZE clés, 128/128 chacune ⇒ « exactement trois colonnes » RÉFUTÉ (R213).
- Formule de diff_simple (203) — ÉTABLIE : old[(0,0)] − old[(1,0)], simple différence, si figé à 0 ; diff_simple_si = old[(0,0)] − old[(0,1)].
- Constance intra-groupe de diff_simple (203) — CONFIRMÉE : 0/32 violation, écart max 0.0 (répétition ATTENDUE).
- diff_simple vs contraste croisé (203) — JAMAIS ÉGALE (0/32, écart max 0.8641) ⇒ « double différence cachée sous diff_simple » RÉFUTÉ.
- Dérivée d'interaction sous son nom propre (203) — ÉTABLIE : I_s_cellule = (old(0,0)−old(1,0)) − (old(0,1)−old(1,1)) ; idem I_s_new_cellule.
- Identité dérivée↔arithmétique (203) — SATISFAITE 16/16 graines principal ; ÉCART MAX 1.194 sur les 16 graines figee ⇒ DEUX FORMULES DISJOINTES sous un même nom.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT.
- vivacite_controle de 329 (203) — MAL CÂBLÉ (teste l'écart des primaires, pas des dérivées ; vaut 1 sur 128/128) ; non invalidant.
- Moment d'émission des dérivées (203) — CONFORME à R217.
- Recalcul depuis les primaires (202, 60/64 lignes) — NON REPRODUCTIBLE sur la graine 8 (0.746729 recalculé vs 0.802720 publié) ; cause NON LUE.
- « Défaut dans la formule » — RÉFUTÉ et retiré (198) ; « défaut de placement / absence de variance des primaires » — RÉFUTÉ.
- Critère de clôture « étendue inter-cellules non nulle » — RÉFUTÉ (198) ; critère correct = identité dérivée↔arithmétique par graine + variance inter-graines.
- Pré-enregistrement puis ré-exécution comme « prédiction falsifiable » — RÉFUTÉ (198).
- « L'IC bootstrap est structurellement hors d'atteinte » (199) — REFORMULÉ : décision de cadrage.
- new_mse(si=1) > new_mse(si=0) comme preuve d'interaction (199) — ÉCARTÉ (effet marginal).
- Réexamen de 324 et 327 sous la grille « dérivée par graine répétée » — NON TESTÉ (200–209).
- Bilan de l'audit (202–203) — PRÉALABLE À TOUTE COMPOSITION : une dérivée qui ne coïncide pas avec son recalcul n'est pas citable.
- Conclusion autorisée sur la dérivée de 329 (203) — au plus « 329 publie diff_simple, qui n'est pas une interaction ; la dérivée existe sous son nom propre ».
- Fenêtre de code non lue en 203 — 8000–8798 car. : conclusion CONDITIONNELLE sur l'ORDRE des derniers appels d'émission.

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, dossier experiences_labo/dev-20261208-132629-342042, exécuté en 201 sous contrat 10 points. Lecture : 60/80 lignes.
Propriétés testées et résultats :
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT.
- Témoin déclaré et exécuté (I5) — NON SATISFAIT (registre `témoins : —`).
- Identité arithmétique par graine comme critère d'acceptation (I6) — NON ÉTABLIE comme certifiant la mesure.
- Facteur kv — NON IDENTIFIÉ (append de slots, ni gel ni gradient ; trois mécanismes confondus).
- Primaires de 330 — VIVANTES et discriminantes (chap. 6).
- Dérivée d'interaction de 330 — NON PUBLIÉE (`_labo.serie('derivations')` jamais appelé).
- Moment de mesure de old_mse_brut — CONFORME (après P2).
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- « Le report de la soumission est une impossibilité » — RÉFUTÉ (5 soumissions disponibles).
- Conclusion autorisée sur la composition KV×rejeu — AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10).
- Conditions d'acceptabilité d'une 202 (posées 201) — NON TESTÉES, alternatives.
- Statut de 330 dans la couverture (208, reconduit 209) — INCOHÉRENCE DE VOCABULAIRE RÉCURRENTE (« invalide » chez les agents vs EXPERIMENT_VALID au registre), sans effet scientifique.

## Chapitre 9 — masque informé vs masque aléatoire apparié, puis masque × rejeu (expérience 331, mission 205)
Structure et fonctionnement : fil désigné en 204, exécuté en 205 (expérience 331, VALID, dossier experiences_labo/dev-20261208-141940-211404/sortie, 96 enregistrements, 16 graines appariées) ; banc tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17. Bilan par recalcul en 206.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI : CONTESTÉ (204), deux [CLAIM_SUPPORTE] opposés (arXiv:2609.32771 vs arXiv:2610.12744).
- Cause de confusion (204) — VIVIER DE TIRAGE ; transposition P=17 : vivier identique, fraction en liste de noms.
- Troisième point du désaccord (204) — arXiv:2512.08048, régime différent, contexte seulement.
- Facteur masque de 331 comme mécanisme de rétention — RÉFUTÉ (206) : GEL TOTAL (17/17 paramètres, R220) ; old_mse_brut = 0.312276 partout contre 0.000795 pour 'aucun'.
- « Masque informé sans avantage » comme résultat — ARTEFACT DE CONSTRUCTION : informe ≡ aleatoire (écart max 0.0 sur 32/32 paires) ; new_mse 0.385107 vs 0.000839 / 0.251028.
- Facteur rejeu sous masque dans 331 — INERTE ; interaction NULLE PAR CONSTRUCTION.
- Non-inertie du facteur d'isolation — RÉFUTÉE en pratique sur 331.
- Statut d'isolation en régime task-free — NON TRANCHÉ PAR LECTURE ([URL_OK] seulement).

## Chapitre 10 — terme de perturbation sur les poids, isolé du shrink, à dose contrôlée (mission 207, expérience 332)
Structure et fonctionnement : banc P=17, exécuté en 207 sous contrat 10 points (expérience 332, EXPERIMENT_VALID, dossier experiences_labo/dev-20261208-150759-014059/sortie, hypothèse 390). Facteur unique σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS (`W + σ·ε`), ε apparié par (graine, pas), un seul témoin σ=0, régime de rejeu FIXÉ (`rejeu=0.0`, `one_shot_post_phase2`), 16 graines, 48 paires uniques.
Propriétés testées et résultats :
- Contrôle no-op (I3) — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Classement I6 — BRANCHE (iii) « vivant mais signe non certifié » ; AUCUN SIGNE PUBLIÉ.
- Signe sur `ecart_au_temoin_old` — NON CERTIFIÉ : 10/16 positifs à chaque dose, IC contenant zéro (p≈0.52 / 0.72 / 0.747).
- Signe sur `ecart_au_temoin_new` — NON CERTIFIÉ : 11/16 positifs.
- Effet non nul mais hétérogène — VALIDÉ : |e|/old₀ = 0.0188 puis 0.0752 ; 2/16 puis 10/16 graines > 5 % ; 0/16 > sd inter-graines du témoin (0.9121) ⇒ « aucun effet » ÉCARTÉ.
- Proportionnalité en σ — ÉTABLIE EN POPULATION : e(0.02)=3.9743·e(0.005), R²=0.99955 ; pente 3.9641, ordonnée 0.000964 ; 16/16 signes concordants. NON exacte par graine (résidu jusqu'à 87 % sur la graine 1005).
- « Ordonnée ≈ 0,1 % de l'effet moyen » — CORRIGÉE (~35 % de l'effet à σ=0.005).
- « La dose est une échelle » comme RÉSULTAT — REFUSÉE (prédiction triviale de l'opérateur ⇒ contrôle d'implémentation).
- Écart à la proportionnalité — MESURÉ, NON INTERPRÉTÉ (ni courbure, ni saturation, ni optimum avec deux doses).
- Non-monotonie d'arXiv:2609.20162 — NON TRANCHABLE (doses proportionnelles).
- Régime rejeu > 0 — NON EXERCÉ (résultat CONDITIONNEL, I8).
- Budget d'état (I9) — ÉTAT (b) INEXISTANT ; état (a) « nul par construction » à déclarer.
- Corrélations entre canaux — corr(old₀,new₀)=+0.651 : RÉFUTE l'anticorrélation et la lecture « composantes de signe opposé ».
- Émission des dérivées (I10) — 48 paires uniques ; attestation en boucle cellule NON disponible (hors fenêtre de code).
- « e/σ² » comme métrique — RETIRÉ ; « e_new quasi insensible » — RETIRÉ (différence d'échelle).
- Verdict de la session 207 — NON_CONCLUANTE (24 décisions), LIVRABLE_HOLD sur `inference_validation` ; DRIFT_NONE ; 143 appels, 1.3409 USD ; 1 recherche web.

## Chapitre 11 — banc « position dans la séquence vs âge » désigné en 208 (NON EXÉCUTÉ)
Structure et fonctionnement : banc NON EXÉCUTÉ — la 208 est une désignation pure (quota 0, aucune hypothèse nouvelle, aucune soumission). Objet désigné : TROIS tâches, ordres appariés A→B→C contre C→B→A, deux moments de mesure, budget de rejeu RARE fixe, appariement par graine, contrôles de similarité et d'identité des tâches.
Propriétés testées et résultats :
- Exécution de ce banc en 209 — NON TESTÉE : la 209 a exécuté 333 (chap. 6 et 12), conforme à sa question active ; le banc position-vs-âge reste à l'état de désignation.
- « L'écart brut A−B > 0 attendu par construction » — INFÉRENCE RETIRÉE en séance (208), retrait LOGIQUE.
- « La composition reste ouverte et corrigeable en un banc 2×2 » — INFÉRENCE IMPLICITE non soumise : ORIENTATION, PAS un fait mesuré.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; la littérature en fait un facteur de PREMIER ORDRE (arXiv:2205.13323 ; arXiv:2502.03350).
- Séparation position vs similarité — NON RÉALISÉE par la littérature lue ⇒ à DÉCLARER.
- Régime « tampon de rejeu rare » — JUSTIFIÉ par la littérature (TEAL ; MDPI Electronics 15(18):4143) ; NON TESTÉ au laboratoire.
- Contre-point Rouleau et al. (NeurIPS 2018) — délimite le régime ; PAS une preuve.
- Verdict de la session 208 — P1 = SOUTENUE (12 décisions) ; LIVRABLE_OK ; DRIFT_NONE ; 0 incident ; 0.6190 USD.

## Chapitre 12 — banc 333 : composition KV × rejeu sous contrat 10 points (mission 209)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, deux phases (A puis B) sur le même réseau P=17, phase neutre de mesure ; table KV fusionnée NON initialisée en oracle, budget d'état déclaré des deux côtés ; 80 lignes par graine. Expérience 333, EXPERIMENT_VALID, dossier experiences_labo/dev-20261208-155439-343744/sortie, SHA256 84ea601acc1af0fe581340f9f03e81149b9ade7bb8aef5d33cf8fb07dad71f7a ; code exécuté `_candidat.py` lu (boucle P2 recalculant V_cur = forward(K,W,b), gradient remontant à W,b via dL_dV).
Propriétés testées et résultats :
- Hypothèse d'interaction KV × rejeu sur la rétention de A — TESTÉE par le banc 333 (métriques primaires seules, par graine).
- Métriques primaires par graine — PUBLIÉES : old_mse_A_postB et new_mse_B, une valeur par cellule et par graine (80 lignes).
- I_kr (double différence) — CALCULÉE DANS la boucle graine (R217) : moyenne +0.0104, sd 0.0479, 10/16 positives, IC bootstrap (−0.0126 ; 0.0327).
- Verdict sur la question de la mission — NON CONCLUANTE : ni ≥13/16 de même signe, ni ≤11/16 ; IC contenant zéro ; AUCUN SIGNE PUBLIÉ (I5, I8).
- Motif « puissance » comme cause — ÉCARTÉ comme cause unique : dispersion faible PAR CORRÉLATION des effets simples (corr=0.9668), non par sous-résolution.
- Contrôle (i) arithmétique — SATISFAIT (recalcul = publié, par graine).
- Contrôle (ii) — non nul au niveau graine (0.2045), nul au niveau cellule (0.0) ⇒ pas une pure réécriture au niveau graine, réécriture au niveau cellule ; sémantique précisée (chap. 6).
- Défauts de contrat (c) et (d) — `I_kr` absente du code exécuté (calcul externe) ; rétention mesurée sur le réseau nu (hypothèse déclarée, non testée).
- Interprétation causale de I_kr — NON AUTORISÉE (I8) ; résultat conditionnel au régime et au budget publiés.
- Verdict de la session 209 — aucune décision P1 au format canonique n'a été rendue ; FINAL_STATUS = LIVRABLE_HOLD pour ce motif (factual_validation, decision_scientifique) ; DRIFT_NONE ; 36 verdicts MODEL_OK ; 0 incident, 0 invitation ; 168 appels modèles (1.3991 USD) + 2 recherches web (0.0160 USD) = 1.4151 USD.

## Chapitre 13 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Expériences valides relues en 209 — AUCUNE (la source factuelle de la session est le rapport).
- Expérience 333 dans la couverture — citée à la fois en « non relues » et en « écartées avec motif » ; motif d'écartement non fourni ⇒ STATUT DE COUVERTURE AMBIGU, non interprétable ; elle reste EXPERIMENT_VALID au registre.
- Expériences valides non relues ni écartées (209) — 87 expériences listées (66 à 332).
- Statut périmé signalé (208–209) — 330 déclarée invalide par des agents alors que le registre porte EXPERIMENT_VALID : incohérence de vocabulaire, sans effet scientifique.
- Novelty-check (I7) de la 209 — PARTIELLEMENT SATISFAIT : sources citées (arXiv:2502.03350 comme motif d'exclusion du fil « position » ; Rouleau et al. NeurIPS 2018 comme claim opposé) ; une ressource du jour en [URL_OK] seulement (fast weight memory, OpenReview TuK6agbdt27, page lue, PDF non lu) ; le régime exercé par le banc 333 n'est PAS tranché (I7 non exercé).
- Format et claims — FINAL_FORMAT PASS (mission sans livrable formel) ; claims_experimentales PASS.
- Limites du garde — le Model Guardian est déterministe et conservateur ; des violations subtiles peuvent lui échapper.
- Conclusion de la 209 — aucun fait expérimental tranché sur la question : 333 est un résultat NÉGATIF PROPRE (NON CONCLUANTE, borne ≲0.05) ; l'absence de décision P1 au format canonique maintient le gate en HOLD.
