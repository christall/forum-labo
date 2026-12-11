# SYNTHESE-TECHNIQUE — état après mission 210 (désignation, LIVRABLE_HOLD)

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
Structure et fonctionnement : réseau tanh 6→2→1 (P=17), MSE, SGD manuel lr=0.05, phase A = 200 pas, ancrage des poids si si=1, phase B = 200 pas sur B avec rejeu contingent si rejeu=1 et pénalité SI si si=1, puis phase neutre de mesure (old_mse_brut sur A, new_mse sur B). Grille 2×2 × 16 graines.
Propriétés testées et résultats :
- I_s dans 324 — MORTE (identique ×4 cellules à graine fixée, primaires vivantes) ; R210/R211.
- I_s recalculée en boucle cellule (327) — MORTE à nouveau (seed 0 : 0.769/0.295/0.172/0.230).
- Témoin 'figee' dans 327 — NON EXÉCUTÉ.
- Contrôle de vivacité à deux niveaux (328, VALID) — INVALIDE_METHODOLOGIQUEMENT (témoin écrit en dur).
- Primaires de 324 — VIVANTES et discriminantes (seed 0 : 0.7687/0.2953/0.1723/0.2301).
- Budgets d'état de 324 — VIVANTS : si 17/0, rejeu 56/0.
- Point de calcul de I_s dans 324 — LOCALISÉ (197) : accumulée HORS boucle cellule.
- I_s_corrige dans 324 — IDENTIQUE à I_s, decal_term ≡ 0.
- Interaction rejeu × SI en RÉTENTION (329, 198) — ESTIMÉE : I_s_cellule positive 16/16, moyenne +0.3876.
- Interaction rejeu × SI en ACQUISITION (329, 198) — HÉTÉROGÈNE (10+/6−) ⇒ interaction CONDITIONNELLE au régime d'acquisition.
- VERDICT DE CLÔTURE du fil rejeu×SI (199) — NON MESURÉE au sens strict ; fil CLOS, réouverture conditionnée à six exigences.
- Pseudo-IC « de main » (199) — INVALIDE_METHODOLOGIQUEMENT.
- Appariement déclaré de 329 (199) — NON DÉMONTRÉ (56 exemples contre 17 paramètres SI).
- Statut d'axe de la composition 1 — CLOS, inchangé en 200–210.
- I_s_cellule après l'audit 203 — PRÉSENTE sous son nom propre (11 clés, 128/128).
- Montage P=17 comme contrainte de conception (204) — déclarer une LISTE DE NOMS, pas une fraction scalaire.
- Effets principaux de `si` sur 327 (206) — VIVANTS : si|new_mse +0.2317 (16/16) ; si|old_mse_brut −0.1298 ; rejeu|old_mse_brut −0.4615 (16/16).
- Stabilité du signe de l'effet de `si` — LE SIGNE CHANGE avec le régime (329 : +0.323704 à rejeu=0 ; −0.063862 à rejeu=1).
- Décomposition de I_s sur 329 (recalcul 210) — I_s = B − A EXACTEMENT (écart max 0.00e+00) ; A = effet simple du SI sans rejeu = −0.3237 (16/16 négatifs, sd 0.2063, IC bootstrap (−0.4238 ; −0.2311)) ; B = effet simple du SI avec rejeu = +0.0639 (14/16 positifs) ; corr(I,A) = −0.970 ; |A|>|B| sur 15/16 graines.
- Quantité NON prédite par la littérature dans ce fil (210) — l'EFFET SIMPLE du SI SANS rejeu (A = −0.3237, IC excluant zéro). Ni la double différence ni la taille du tampon.
- Formulation de la dégradation de rétention par SI seul — PRÉCISÉE (210) : +0.324 en MSE absolue ; 0.451/0.775 = 58 % est une lecture RELATIVE valide.

## Chapitre 6 — composition KV × rejeu (325, 326, 330, puis 333)
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID, mission 193), table alimentée en P1 et gelée en P2 ; 330 (201) lève le gel mais est INVALIDE_METHODOLOGIQUEMENT (chap. 8) ; 333 (209, EXPERIMENT_VALID, dossier dev-20261208-155439-343744/sortie) : 2×2 kv × rejeu, 16 graines appariées, phases A puis B, phase neutre de mesure, sortie réseau seule (gamma=0), 80 lignes par graine.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1).
- old_mse_fusion de 325 — INVALIDE_METHODOLOGIQUEMENT (oracle de A posé avant la phase 1).
- I_s_fusion (325) et I_s_brut (326) — MORTES (table KV gelée en P2).
- Composition KV × rejeu sur 325/326 — NON TRANCHÉE.
- Acquisition sous 330 — DÉGRADÉE par chaque facteur séparément (0.023389 → 0.4676 par kv ; → 0.270015 par rejeu) ⇒ aucun bénéfice net revendicable (I8).
- Interaction KV × rejeu sur 333 (209) — NON CONCLUANTE : moyenne +0.0104, sd 0.0479, 10/16 positives, IC bootstrap (−0.0126 ; 0.0327) contenant zéro ⇒ AUCUN SIGNE PUBLIÉ.
- Effets simples de 333 — rejeu|kv=0 −0.0832 ; rejeu|kv=1 −0.0728 ; kv|rejeu=0 +0.0016 ; kv|rejeu=1 +0.0120 ; leur différence EST I_kr.
- Contrôle (i) arithmétique sur 333 — SATISFAIT.
- Contrôle (ii) sur 333 — 0.0 au niveau CELLULE (réécriture) ; 0.2045 au niveau GRAINE (R224).
- Lecture binaire du (ii) comme critère de mort — RÉFUTÉE : non nul ≠ interaction autonome.
- Précision de I_kr sur 333 — faible dispersion par CORRÉLATION (corr(es0,es1)=0.9668), pas par puissance.
- « Banc sous-résolu pour une interaction » — RÉFUTÉ : à n=16, une interaction de 0.05 donnerait t≈4.17 ; seule survit la borne |I_kr| ≲ 0.05 (R225).
- « Robustesse au choix de fonction de mesure » — RETIRÉE.
- « Copie figée » / « mémoire figée » / « γ=1 exactement » — RÉFUTÉES et RETIRÉES.
- « Compromis » entre effets simples de signe opposé — RETIRÉ (R226).
- Défauts de contrat de 333 — (a) clé d'agrégation sans `temoin` UNIQUE ; (b) `table_zeros` NON INTERPRÉTABLE ; (c) `I_kr` ABSENTE du code exécuté ; (d) rétention mesurée sur le réseau nu (hypothèse déclarée, non testée).
- Composition KV × rejeu après 210 — TOUJOURS OUVERTE ; sous-axe 201-F NON TESTÉ.
- Coût d'un cinquième banc KV × rejeu (bilan 210) — NON RECEVABLE : quatre artefacts (325, 326, 330, 333) tous EXPERIMENT_VALID, ZÉRO verdict tranché ⇒ I2 (anti-entonnoir) impose un front neuf.

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité de la mission 203
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, VALID, dossier dev-20261208-120419-455074/sortie, 128 enregistrements, 16 graines, témoins 'principal' et 'figee'). Code exécuté _candidat.py : dérivées calculées DANS la boucle graine, APRÈS les 4 cellules.
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203) — ONZE clés, 128/128 chacune (R213).
- Formule de diff_simple (203) — ÉTABLIE : old[(0,0)] − old[(1,0)].
- Constance intra-groupe de diff_simple (203) — CONFIRMÉE (répétition ATTENDUE).
- diff_simple vs contraste croisé (203) — JAMAIS ÉGALE ⇒ « double différence cachée sous diff_simple » RÉFUTÉ.
- Dérivée d'interaction sous son nom propre (203) — ÉTABLIE : I_s_cellule = (old(0,0)−old(1,0)) − (old(0,1)−old(1,1)).
- Identité dérivée↔arithmétique (203) — SATISFAITE 16/16 graines principal ; ÉCART MAX 1.194 sur les graines figee ⇒ DEUX FORMULES sous un même nom.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT.
- vivacite_controle de 329 (203) — MAL CÂBLÉ ; non invalidant.
- Recalcul depuis les primaires (202) — NON REPRODUCTIBLE sur la graine 8 (0.746729 vs 0.802720 publié) ; cause NON LUE.
- Critère de clôture « étendue inter-cellules non nulle » — RÉFUTÉ (198) ; critère correct = identité dérivée↔arithmétique par graine + variance inter-graines.
- Réexamen de 324 et 327 sous la grille « dérivée par graine répétée » — NON TESTÉ (200–210).
- Convention de signe des dérivées de 329 (210) — ÉTABLIE : `I_s_new_cellule` publié = OPPOSÉ EXACT du recalcul (corr = −1.000, |valeurs| égales, écart max 0.448) ; même statut que `I_s_cellule` (corr −1.0) ⇒ CONVENTION DE SIGNE INVERSÉE, pas dérivée incohérente.
- Formulations des règles R230 et R232 — PARTIELLEMENT FAUSSES SUR LA LETTRE (210) : la valeur publiée EST bien la double différence, au signe près (max|I_recalculé + publié| = 0.000e+00 ; max|I_recalculé − publié| = 1.6054). Ce qui est mort dans 329, c'est LA CELLULE COMME UNITÉ DE CALCUL, pas la dérivée.

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, dossier dev-20261208-132629-342042, exécuté en 201 sous contrat 10 points. Lecture : 60/80 lignes.
Propriétés testées et résultats :
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) ; EXPERIMENT_VALID au REGISTRE (incohérence de vocabulaire).
- Témoin déclaré et exécuté (I5) — NON SATISFAIT (registre `témoins : —`).
- Facteur kv — NON IDENTIFIÉ (append de slots ; trois mécanismes confondus).
- Primaires de 330 — VIVANTES et discriminantes.
- Dérivée d'interaction de 330 — NON PUBLIÉE (`_labo.serie('derivations')` jamais appelé).
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Conclusion autorisée sur la composition KV×rejeu — AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10).
- Conditions d'acceptabilité d'une 202 (posées 201) — NON TESTÉES, alternatives.

## Chapitre 9 — masque informé vs masque aléatoire apparié, puis masque × rejeu (expérience 331, mission 205)
Structure et fonctionnement : fil désigné en 204, exécuté en 205 (expérience 331, VALID, dossier dev-20261208-141940-211404/sortie, 96 enregistrements, 16 graines appariées) ; banc tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17. Bilan par recalcul en 206.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI : CONTESTÉ (204), deux [CLAIM_SUPPORTE] opposés.
- Cause de confusion (204) — VIVIER DE TIRAGE.
- Facteur masque de 331 comme mécanisme de rétention — RÉFUTÉ (206) : GEL TOTAL (17/17 paramètres, R220) ; old_mse_brut = 0.312276 partout contre 0.000795 pour 'aucun'.
- « Masque informé sans avantage » comme résultat — ARTEFACT DE CONSTRUCTION : informe ≡ aleatoire (écart max 0.0 sur 32/32 paires).
- Facteur rejeu sous masque dans 331 — INERTE ; interaction NULLE PAR CONSTRUCTION.
- Non-inertie du facteur d'isolation — RÉFUTÉE en pratique sur 331.
- Statut d'isolation en régime task-free — NON TRANCHÉ PAR LECTURE ([URL_OK] seulement).

## Chapitre 10 — terme de perturbation sur les poids, isolé du shrink, à dose contrôlée (mission 207, expérience 332)
Structure et fonctionnement : banc P=17, exécuté en 207 sous contrat 10 points (expérience 332, EXPERIMENT_VALID, dossier dev-20261208-150759-014059/sortie). Facteur unique σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS (`W + σ·ε`), ε apparié par (graine, pas), un seul témoin σ=0, régime de rejeu FIXÉ (`rejeu=0.0`), 16 graines, 48 paires uniques.
Propriétés testées et résultats :
- Contrôle no-op (I3) — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Classement I6 — BRANCHE (iii) « vivant mais signe non certifié » ; AUCUN SIGNE PUBLIÉ.
- Signe sur `ecart_au_temoin_old` — NON CERTIFIÉ : 10/16 positifs à chaque dose.
- Signe sur `ecart_au_temoin_new` — NON CERTIFIÉ : 11/16 positifs.
- Effet non nul mais hétérogène — VALIDÉ : |e|/old₀ = 0.0188 puis 0.0752 ; 0/16 > sd inter-graines du témoin (0.9121) ⇒ « aucun effet » ÉCARTÉ.
- Proportionnalité en σ — ÉTABLIE EN POPULATION : e(0.02)=3.9743·e(0.005), R²=0.99955 ; NON exacte par graine.
- « La dose est une échelle » comme RÉSULTAT — REFUSÉE (prédiction triviale de l'opérateur).
- Écart à la proportionnalité — MESURÉ, NON INTERPRÉTÉ (deux doses).
- Non-monotonie d'arXiv:2609.20162 — NON TRANCHABLE (doses proportionnelles).
- Régime rejeu > 0 — NON EXERCÉ (résultat CONDITIONNEL, I8).
- Budget d'état (I9) — ÉTAT (b) INEXISTANT.
- Corrélations entre canaux — corr(old₀,new₀)=+0.651 : RÉFUTE l'anticorrélation.
- « e/σ² » comme métrique — RETIRÉ ; « e_new quasi insensible » — RETIRÉ.
- Verdict de la session 207 — NON_CONCLUANTE (24 décisions), LIVRABLE_HOLD ; DRIFT_NONE ; 143 appels, 1.3409 USD ; 1 recherche web.

## Chapitre 11 — banc « position dans la séquence vs âge » désigné en 208 (NON EXÉCUTÉ)
Structure et fonctionnement : banc NON EXÉCUTÉ — la 208 est une désignation pure (quota 0, aucune hypothèse nouvelle, aucune soumission). Objet désigné : TROIS tâches, ordres appariés A→B→C contre C→B→A, deux moments de mesure, budget de rejeu RARE fixe, appariement par graine, contrôles de similarité et d'identité des tâches.
Propriétés testées et résultats :
- Exécution de ce banc en 209 — NON TESTÉE : la 209 a exécuté 333.
- Exécution de ce banc en 210 — NON TESTÉE : la 210 est une désignation (quota 0, aucune soumission).
- « L'écart brut A−B > 0 attendu par construction » — INFÉRENCE RETIRÉE en séance (208).
- « La composition reste ouverte et corrigeable en un banc 2×2 » — INFÉRENCE IMPLICITE non soumise : ORIENTATION, PAS un fait mesuré.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; la littérature en fait un facteur de PREMIER ORDRE (arXiv:2205.13323 ; arXiv:2502.03350).
- Séparation position vs similarité — NON RÉALISÉE par la littérature lue ⇒ à DÉCLARER.
- « La position agit-elle ? » comme question de SENS — DÉJÀ TRANCHÉE (210) : la théorie (arXiv:2502.03350) lie l'effet d'ordre à la similarité, l'empirique (Rolnick et al. 2019) trouve un effet faible du tampon ⇒ I2 interdit de proposer ce fil sur le SENS. Restent ouverts : le COÛT, la CONDITION, la GRANULARITÉ de cette médiation, et le RÉGIME DE REJEU RARE (jamais exercé : 332 rejeu=0, 333 rejeu plein).
- Régime « tampon de rejeu rare » — JUSTIFIÉ par la littérature (TEAL ; MDPI Electronics 15(18):4143) ; NON TESTÉ au laboratoire.
- Contre-point Rouleau et al. (NeurIPS 2018) — délimite le régime ; PAS une preuve.
- Verdict de la session 208 — P1 = SOUTENUE (12 décisions) ; LIVRABLE_OK ; DRIFT_NONE ; 0.6190 USD.

## Chapitre 12 — banc 333 : composition KV × rejeu sous contrat 10 points (mission 209)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, deux phases (A puis B) sur le même réseau P=17, phase neutre de mesure ; table KV fusionnée NON initialisée en oracle ; 80 lignes par graine. Expérience 333, EXPERIMENT_VALID, dossier dev-20261208-155439-343744/sortie.
Propriétés testées et résultats :
- Hypothèse d'interaction KV × rejeu sur la rétention de A — TESTÉE par le banc 333.
- Métriques primaires par graine — PUBLIÉES : old_mse_A_postB et new_mse_B (80 lignes).
- I_kr — moyenne +0.0104, sd 0.0479, 10/16 positives, IC bootstrap (−0.0126 ; 0.0327).
- Verdict sur la question de la mission — NON CONCLUANTE : AUCUN SIGNE PUBLIÉ (I5, I8).
- Motif « puissance » comme cause — ÉCARTÉ comme cause unique (corr=0.9668).
- Contrôles (i) et (ii) — (i) SATISFAIT ; (ii) 0.0 cellule / 0.2045 graine.
- Défauts de contrat (c) et (d) — `I_kr` absente du code exécuté ; rétention mesurée sur le réseau nu.
- Interprétation causale de I_kr — NON AUTORISÉE (I8).
- Relecture de 333 en 210 — AUCUNE NOUVELLE RELECTURE de l'artefact ; 333 reste EXPERIMENT_VALID et NON CONCLUANTE.
- Verdict de la session 209 — aucune décision P1 au format canonique ; LIVRABLE_HOLD ; 168 appels (1.3991 USD) + 2 recherches web (0.0160 USD) = 1.4151 USD.

## Chapitre 13 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Expériences valides relues en 209 — AUCUNE.
- Expérience 333 dans la couverture (209) — STATUT DE COUVERTURE AMBIGU ; reste EXPERIMENT_VALID au registre.
- Statut périmé signalé (208–210) — 325, 326, 329, 330, 333 déclarées « invalides » par des agents alors que le registre porte EXPERIMENT_VALID : incohérence de vocabulaire, sans effet scientifique.
- Novelty-check (I7) de la 209 — PARTIELLEMENT SATISFAIT.
- Limites du garde — Model Guardian déterministe et conservateur ; des violations subtiles peuvent lui échapper.
- Conclusion de la 209 — 333 est un résultat NÉGATIF PROPRE (borne ≲0.05) ; l'absence de décision P1 au format canonique maintient le gate en HOLD.

## Chapitre 14 — mission 210 : désignation de la suite (session de décision, quota 0)
Structure et fonctionnement : session de DÉSIGNATION pure — quota de développement 0, aucune hypothèse nouvelle, aucune soumission, aucune expérience exécutée. Travail : bilan sur les sources vivantes (chap. 1–13 et SYNTHESE-BANALISEE), novelty-check web (22 recherches Tavily) et `proposer_ressource`, écriture de la proposition 211.
Propriétés testées et résultats :
- Expérience nouvelle en 210 — AUCUNE : quota 0 ; les seuls faits chiffrés introduits sont des RECALCULS sur l'artefact 329 déjà EXPERIMENT_VALID (chap. 5 et 7).
- Novelty-check de la 210 — SOURCÉ dans le rapport : 22 recherches web ; ressources en [CLAIM_SUPPORTE] (Zenke 2017 ; Rolnick et al. 2019 ; Li et al. ALT 2023 ; Benzing AISTATS 2022 ; Liu & Chang CVPR 2026 ; Heckel et al. AISTATS 2022 ; CEUR-WS Vol-4162 ; arXiv:2205.13323 ; arXiv:2502.03350) ; une ressource en [URL_NON_CONFIRMEE] (Academia, HTTP 403) écartée comme preuve.
- Anti-entonnoir appliqué (210) — QUATRE artefacts KV×rejeu (325, 326, 330, 333) sans verdict tranché ⇒ front neuf privilégié ; le fil KV×rejeu n'est pas reproposé en cinquième banc.
- Fil « position vs âge » recadré (210) — le SENS est tranché par la littérature ; seuls le coût/condition/granularité et le régime de rejeu RARE restent ouverts.
- Proposition 211 — ÉCRITE et encadrée par les marqueurs exacts ; NON EXÉCUTÉE en 210.
- DECISION P1 de la 210 — NON_CONCLUANTE (dernière décision, rendue par l'Assembleur du livrable) : deux manques bloquants reconnus par la pièce elle-même — novelty-check NON SOURCÉ au sens du rapport et phrase I5 ABSENTE ; les huit décisions antérieures (Documentaliste, Critique, Concepteur) étaient SOUTENUE.
- Inférences restées OUVERTES (210) — infi-8-livrable-1 (« fausseté sur la lettre, pas sur le fond » de R230/R232, sans prémisses) et infi-8-livrable-2 (« la proposition ne peut donc pas être déclarée SOUTENUE sur ce critère », sans prémisses) ⇒ FINAL_STATUS = LIVRABLE_HOLD sur `inference_validation`.
- Inférences VALIDÉES (210) — quatre : (1) un cinquième banc KV×rejeu violerait I2 (compte mécanique confirmé par l'inventaire) ; (2) « position vs âge » comme question de SENS est déjà tranché ⇒ I2 interdit de le proposer tel quel ; (3) la valeur informative d'un banc rejeu×SI est dans l'effet simple SI, non dans la double différence ; (4) la seule quantité non prédite par la littérature est l'effet simple du SI SANS rejeu.
- Contrôle de dérive (210) — DRIFT_NONE ; 15 verdicts MODEL_OK ; 0 incident ; 0 invitation.
- Coût de la 210 — 104 appels modèles (1.1387 USD) + 22 recherches web (0.1760 USD) = 1.3147 USD.
- Statut du chantier « désignation de la suite et novelty-check sourcé » en 210 — le novelty-check EST sourcé dans le rapport (22 recherches, ressources [CLAIM_SUPPORTE]) mais la pièce ne l'a pas déclaré tel quel et n'a pas écrit la phrase I5 ⇒ P1 NON_CONCLUANTE ; le sous-axe « novelty-check sourcé obtenu par recherche web » n'est PAS enregistré comme clos.
