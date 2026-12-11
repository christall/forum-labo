# SYNTHESE-TECHNIQUE — état après mission 211 (banc 334)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; 330 (chap. 8) est INVALIDE_METHODOLOGIQUEMENT.

## Chapitre 2 — linéaires des pilotes B/C
Structure et fonctionnement : réseaux linéaires des pilotes B et C, oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique séquentiel — VALIDÉ (pilotes B/C).
- Rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique SI seule — VALIDÉ (295) mais NON INTERPRÉTABLE.

## Chapitre 3 — LIF 64
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Couche LIF isolée — VALIDÉ (archives).
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs historiques recherche-ia
Structure et fonctionnement : bancs historiques de la série recherche-ia (grilles factorielles, témoins).
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (décision 272).
- Fil audit contrat↔metrics.json — CLOS (284/286/287/289 VALID ; 285/288 INVALID).
- Fil granularité (139/146/147) — CLOS faute d'expérience valide.

## Chapitre 5 — composition rejeu contingent × importance paramétrique (SI), P=17
Structure et fonctionnement : réseau tanh 6→2→1 (P=17), MSE, SGD manuel lr=0.05, phase A = 200 pas, ancrage des poids si si=1, phase B = 200 pas sur B avec rejeu contingent si rejeu=1 et pénalité SI si si=1, puis phase neutre de mesure (old_mse_brut sur A, new_mse sur B). Grille 2×2 × 16 graines.
Propriétés testées et résultats :
- I_s dans 324 — MORTE (identique ×4 cellules à graine fixée, primaires vivantes) ; R210/R211.
- I_s recalculée en boucle cellule (327) — MORTE ; témoin 'figee' NON EXÉCUTÉ ; contrôle 328 INVALIDE_METHODOLOGIQUEMENT (témoin écrit en dur).
- Primaires de 324 — VIVANTES et discriminantes (seed 0 : 0.7687/0.2953/0.1723/0.2301) ; budgets d'état VIVANTS (si 17/0, rejeu 56/0).
- Point de calcul de I_s (197) — LOCALISÉ : accumulée HORS boucle cellule ; I_s_corrige IDENTIQUE à I_s.
- Interaction rejeu × SI en RÉTENTION (329, 198) — ESTIMÉE : I_s_cellule positive 16/16, moyenne +0.3876 ; en ACQUISITION HÉTÉROGÈNE (10+/6−) ⇒ CONDITIONNELLE au régime.
- VERDICT DE CLÔTURE du fil rejeu×SI (199) — NON MESURÉE au sens strict ; fil CLOS ; pseudo-IC « de main » INVALIDE_METHODOLOGIQUEMENT ; appariement NON DÉMONTRÉ (56 exemples contre 17 paramètres SI).
- Statut d'axe de la composition 1 — CLOS, inchangé en 200–211 ; I_s_cellule présente sous son nom propre (11 clés, 128/128, 203) ; P=17 (204) — déclarer une LISTE DE NOMS.
- Effets principaux de `si` sur 327 (206) — VIVANTS : si|new_mse +0.2317 (16/16) ; si|old_mse_brut −0.1298 ; rejeu|old_mse_brut −0.4615 (16/16).
- Stabilité du signe de l'effet de `si` — LE SIGNE CHANGE avec le régime (329 : +0.323704 à rejeu=0 ; −0.063862 à rejeu=1).
- Décomposition de I_s sur 329 (recalcul 210) — I_s = B − A EXACTEMENT (écart max 0.00e+00) ; A = effet simple du SI sans rejeu = −0.3237 (16/16 négatifs, IC (−0.4238 ; −0.2311)) ; B = +0.0639 (14/16) ; corr(I,A) = −0.970 ; |A|>|B| sur 15/16.
- Quantité NON prédite par la littérature (210) — l'EFFET SIMPLE du SI SANS rejeu ; dégradation par SI seul PRÉCISÉE : +0.324 en MSE absolue (0.451/0.775 = 58 % est une lecture RELATIVE valide).
- Effet simple du SI SANS rejeu sur 334 (211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 positifs, médiane +0.00047, 3/16 au-delà de |0.01|, p du signe exact 0.0768 ; corr(ess, old(0,0)) = −0.493 ; sans la graine 1 : +0.00220 (12/15).
- Réplication de 329 par 334 (211) — NON : old(0,0) = 1.4285 (334) contre 0.7748 (329), facteur ~1.8, cause NON EXPLIQUÉE.
- Effet simple du SI AVEC rejeu sur 334 (211) — NON SIGNIFICATIF : +0.00074, IC frôlant zéro.
- Contrôle de non-réécriture des dérivées de 334 (211) — SATISFAIT (I5) : max|publié − recalculé| = 0.000e+00 sur les quatre dérivées de I6 ; 16 valeurs distinctes sur 16 graines ⇒ pas une dérivée morte comme en 324/329.

## Chapitre 6 — composition KV × rejeu (325, 326, 330, puis 333)
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID, mission 193), table alimentée en P1 et gelée en P2 ; 330 (201) lève le gel mais est INVALIDE_METHODOLOGIQUEMENT (chap. 8) ; 333 (209, EXPERIMENT_VALID, dev-20261208-155439-343744/sortie) : 2×2 kv × rejeu, 16 graines appariées, phases A puis B, phase neutre de mesure, 80 lignes par graine.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; old_mse_fusion INVALIDE_METHODOLOGIQUEMENT (oracle de A).
- I_s_fusion (325) et I_s_brut (326) — MORTES (table KV gelée en P2) ; composition KV × rejeu sur 325/326 NON TRANCHÉE.
- Acquisition sous 330 — DÉGRADÉE par chaque facteur séparément (0.023389 → 0.4676 par kv ; → 0.270015 par rejeu) ⇒ aucun bénéfice net revendicable (I8).
- Interaction KV × rejeu sur 333 (209) — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16 positives, IC (−0.0126 ; 0.0327) ⇒ AUCUN SIGNE PUBLIÉ.
- Effets simples de 333 — rejeu|kv=0 −0.0832 ; rejeu|kv=1 −0.0728 ; kv|rejeu=0 +0.0016 ; kv|rejeu=1 +0.0120 ; leur différence EST I_kr.
- Contrôles (i) et (ii) de 333 — (i) arithmétique SATISFAIT ; (ii) 0.0 cellule / 0.2045 graine (R224) ; lecture binaire du (ii) comme critère de mort RÉFUTÉE.
- Précision de I_kr — faible dispersion par CORRÉLATION (0.9668), pas par puissance ; « banc sous-résolu » RÉFUTÉ (t≈4.17 pour 0.05) ⇒ borne |I_kr| ≲ 0.05 (R225).
- « Robustesse au choix de fonction de mesure » RETIRÉE ; « copie/mémoire figée », « γ=1 exactement » RÉFUTÉES ; « compromis » RETIRÉ (R226).
- Défauts de contrat de 333 — clé d'agrégation sans `temoin` UNIQUE ; `table_zeros` NON INTERPRÉTABLE ; `I_kr` ABSENTE du code exécuté ; rétention mesurée sur le réseau nu.
- Composition KV × rejeu après 211 — TOUJOURS OUVERTE ; 201-F NON TESTÉ ; cinquième banc KV × rejeu NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict tranché ⇒ I2).

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, VALID, dev-20261208-120419-455074/sortie, 128 enregistrements, 16 graines, témoins 'principal' et 'figee') ; dérivées calculées DANS la boucle graine, APRÈS les 4 cellules.
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203) — ONZE clés, 128/128 (R213).
- Formule de diff_simple (203) — ÉTABLIE : old[(0,0)] − old[(1,0)] ; constance intra-groupe CONFIRMÉE (ATTENDUE) ; diff_simple vs contraste croisé JAMAIS ÉGALE ⇒ « double différence cachée » RÉFUTÉ.
- Dérivée d'interaction sous son nom propre (203) — ÉTABLIE : I_s_cellule = (old(0,0)−old(1,0)) − (old(0,1)−old(1,1)) ; identité dérivée↔arithmétique 16/16 principal, ÉCART MAX 1.194 sur figee ⇒ DEUX FORMULES sous un même nom.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; vivacite_controle MAL CÂBLÉ ; recalcul NON REPRODUCTIBLE sur la graine 8 (202, cause NON LUE).
- Critère de clôture « étendue inter-cellules non nulle » — RÉFUTÉ (198) ; critère correct = identité par graine + variance inter-graines ; réexamen de 324/327 NON TESTÉ (200–211).
- Convention de signe des dérivées de 329 (210) — ÉTABLIE : `I_s_new_cellule` publié = OPPOSÉ EXACT du recalcul (corr −1.000) ⇒ CONVENTION DE SIGNE INVERSÉE, pas dérivée incohérente.
- Règles R230/R232 — PARTIELLEMENT FAUSSES SUR LA LETTRE (210) : la valeur publiée EST la double différence, au signe près (max|recalculé + publié| = 0.000e+00). Ce qui est mort dans 329, c'est LA CELLULE COMME UNITÉ DE CALCUL.
- Témoin `figee` de 329 quantifié (211) — écart identique AU BIT PRÈS (0.0, 4 cellules × 16 graines) ⇒ témoin INVALIDE au sens d'I4, jamais « inerte ».
- Colonne `max_abs_ecart_temoin_principal` de 334 (211) — INVALIDE comme dérivée : constante à 0.0 sur 16/16 graines de `principal` (zéros STRUCTURELS) alors que le recalcul donne médiane 7.024e-04 / max 8.240e-02 (rejeu=0) et médiane 1.995e-04 / max 9.742e-03 (rejeu=1) ; filtrée sur `permute`, 0/16 nul (R248).

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, dev-20261208-132629-342042, exécuté en 201 sous contrat 10 points ; lecture 60/80 lignes.
Propriétés testées et résultats :
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) ; EXPERIMENT_VALID au REGISTRE (incohérence de vocabulaire).
- Témoin déclaré et exécuté (I5) — NON SATISFAIT (registre `témoins : —`).
- Facteur kv — NON IDENTIFIÉ (append de slots ; trois mécanismes confondus) ; primaires VIVANTES ; dérivée d'interaction NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Conclusion autorisée — AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10).

## Chapitre 9 — masque informé vs masque aléatoire apparié, puis masque × rejeu (expérience 331, mission 205)
Structure et fonctionnement : fil désigné en 204, exécuté en 205 (expérience 331, VALID, dev-20261208-141940-211404/sortie, 96 enregistrements, 16 graines appariées) ; banc tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI : CONTESTÉ (204) ; cause de confusion = VIVIER DE TIRAGE.
- Facteur masque comme mécanisme de rétention — RÉFUTÉ (206) : GEL TOTAL (17/17 paramètres, R220) ; old_mse_brut = 0.312276 partout contre 0.000795 pour 'aucun'.
- « Masque informé sans avantage » — ARTEFACT DE CONSTRUCTION : informe ≡ aleatoire (écart max 0.0 sur 32/32 paires).
- Facteur rejeu sous masque — INERTE ; interaction NULLE PAR CONSTRUCTION ; statut d'isolation task-free NON TRANCHÉ ([URL_OK] seulement).

## Chapitre 10 — terme de perturbation sur les poids, isolé du shrink, à dose contrôlée (mission 207, expérience 332)
Structure et fonctionnement : banc P=17, exécuté en 207 (expérience 332, EXPERIMENT_VALID, dev-20261208-150759-014059/sortie) ; facteur unique σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS (`W + σ·ε`), ε apparié par (graine, pas), témoin σ=0, régime de rejeu FIXÉ (`rejeu=0.0`), 16 graines, 48 paires uniques.
Propriétés testées et résultats :
- Contrôle no-op (I3) — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Classement I6 — BRANCHE (iii) « vivant mais signe non certifié » ; AUCUN SIGNE PUBLIÉ (10/16 sur old, 11/16 sur new).
- Effet non nul mais hétérogène — VALIDÉ : |e|/old₀ = 0.0188 puis 0.0752 ; 0/16 > sd inter-graines du témoin (0.9121) ⇒ « aucun effet » ÉCARTÉ.
- Proportionnalité en σ — ÉTABLIE EN POPULATION : e(0.02)=3.9743·e(0.005), R²=0.99955 ; NON exacte par graine ; « la dose est une échelle » comme RÉSULTAT REFUSÉE.
- Non-monotonie d'arXiv:2609.20162 — NON TRANCHABLE ; régime rejeu > 0 NON EXERCÉ ; budget d'état ÉTAT (b) INEXISTANT.
- Corrélations entre canaux — corr(old₀,new₀)=+0.651 : RÉFUTE l'anticorrélation ; « e/σ² » et « e_new quasi insensible » RETIRÉS.
- Verdict de la session 207 — NON_CONCLUANTE (24 décisions), LIVRABLE_HOLD ; DRIFT_NONE ; 143 appels, 1.3409 USD.

## Chapitre 11 — banc « position dans la séquence vs âge » désigné en 208 (NON EXÉCUTÉ)
Structure et fonctionnement : banc NON EXÉCUTÉ — la 208 est une désignation pure (quota 0). Objet désigné : TROIS tâches, ordres appariés A→B→C contre C→B→A, deux moments de mesure, budget de rejeu RARE fixe, appariement par graine, contrôles de similarité et d'identité des tâches.
Propriétés testées et résultats :
- Exécution de ce banc en 209 — NON TESTÉE : la 209 a exécuté 333.
- Exécution de ce banc en 210 — NON TESTÉE : la 210 est une désignation (quota 0).
- Exécution de ce banc en 211 — NON TESTÉE : la 211 exécute 334 ; le régime « tampon de rejeu rare » est hors périmètre de la 211.
- « L'écart brut A−B > 0 attendu par construction » — INFÉRENCE RETIRÉE (208) ; « composition corrigeable en un banc 2×2 » — ORIENTATION, PAS un fait mesuré.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; la littérature en fait un facteur de PREMIER ORDRE (arXiv:2205.13323 ; arXiv:2502.03350) ; séparation position vs similarité NON RÉALISÉE ⇒ à DÉCLARER.
- « La position agit-elle ? » comme question de SENS — DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de proposer ce fil sur le SENS ; restent ouverts COÛT, CONDITION, GRANULARITÉ et RÉGIME DE REJEU RARE.
- Régime « tampon de rejeu rare » — JUSTIFIÉ par la littérature (TEAL ; MDPI Electronics 15(18):4143) ; NON TESTÉ ; Rouleau et al. (NeurIPS 2018) = délimitation, PAS une preuve.
- Verdict de la session 208 — P1 = SOUTENUE (12 décisions) ; LIVRABLE_OK ; DRIFT_NONE ; 0.6190 USD.

## Chapitre 12 — banc 333 : composition KV × rejeu sous contrat 10 points (mission 209)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, deux phases (A puis B) sur le même réseau P=17, phase neutre de mesure ; table KV fusionnée NON initialisée en oracle ; 80 lignes par graine. Expérience 333, EXPERIMENT_VALID, dev-20261208-155439-343744/sortie.
Propriétés testées et résultats :
- Hypothèse d'interaction KV × rejeu sur la rétention de A — TESTÉE ; primaires publiées (old_mse_A_postB, new_mse_B, 80 lignes).
- I_kr — +0.0104, sd 0.0479, 10/16 positives, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE, AUCUN SIGNE PUBLIÉ (I5, I8).
- Motif « puissance » — ÉCARTÉ comme cause unique (corr=0.9668) ; contrôles (i) SATISFAIT, (ii) 0.0 cellule / 0.2045 graine.
- Défauts de contrat (c) et (d) — `I_kr` absente du code exécuté ; rétention mesurée sur le réseau nu ; interprétation causale NON AUTORISÉE (I8).
- Relecture de 333 en 210–211 — AUCUNE NOUVELLE RELECTURE ; 333 reste EXPERIMENT_VALID et NON CONCLUANTE.
- Verdict de la session 209 — aucune décision P1 au format canonique ; LIVRABLE_HOLD ; 168 appels + 2 recherches = 1.4151 USD.

## Chapitre 13 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Expériences valides relues en 209 — AUCUNE ; 333 dans la couverture — STATUT AMBIGU, reste EXPERIMENT_VALID.
- Statut périmé signalé (208–211) — 325, 326, 329, 330, 333, puis 334 (211) déclarées « invalides » par des agents alors que le registre porte EXPERIMENT_VALID : incohérence de vocabulaire, sans effet scientifique.
- Novelty-check (I7) de la 209 — PARTIELLEMENT SATISFAIT ; limites du garde — Model Guardian déterministe et conservateur.
- Conclusion de la 209 — 333 est un résultat NÉGATIF PROPRE (borne ≲0.05) ; l'absence de décision P1 au format canonique maintient le gate en HOLD.
- Couverture des preuves en 211 — 1 expérience valide relue (334) ; 87 expériences valides NON relues ni écartées (66 à 333, liste au rapport de session).
- FINAL_GATE de la 211 — LIVRABLE_HOLD : `factual_validation` et `decision_scientifique` en HOLD (« aucune décision rendue pour P1 ») ; tous les autres contrôles PASS ; DRIFT_NONE ; 0 incident ; 0 invitation.

## Chapitre 14 — mission 210 : désignation de la suite (session de décision, quota 0)
Structure et fonctionnement : session de DÉSIGNATION pure — quota 0, aucune soumission, aucune expérience exécutée ; bilan sur les sources vivantes, novelty-check web (22 recherches Tavily), écriture de la proposition 211.
Propriétés testées et résultats :
- Expérience nouvelle en 210 — AUCUNE : quota 0 ; seuls des RECALCULS sur 329 (chap. 5 et 7).
- Novelty-check de la 210 — SOURCÉ : 22 recherches web ; ressources [CLAIM_SUPPORTE] (Zenke 2017 ; Rolnick et al. 2019 ; Li et al. ALT 2023 ; Benzing AISTATS 2022 ; Liu & Chang CVPR 2026 ; Heckel et al. AISTATS 2022 ; CEUR-WS Vol-4162 ; arXiv:2205.13323 ; arXiv:2502.03350) ; une ressource écartée (HTTP 403).
- Anti-entonnoir appliqué (210) — quatre artefacts KV×rejeu sans verdict tranché ⇒ front neuf privilégié ; pas de cinquième banc KV×rejeu.
- Fil « position vs âge » recadré (210) — le SENS est tranché ; seuls coût/condition/granularité et régime de rejeu RARE restent ouverts.
- Proposition 211 — ÉCRITE et encadrée par les marqueurs exacts ; EXÉCUTÉE en 211 (expérience 334).
- DECISION P1 de la 210 — NON_CONCLUANTE (Assembleur du livrable) : novelty-check NON DÉCLARÉ sourcé et phrase I5 ABSENTE ; les huit décisions antérieures étaient SOUTENUE.
- Inférences OUVERTES (210) — infi-8-livrable-1 et infi-8-livrable-2 (conclusions sans prémisses) ⇒ LIVRABLE_HOLD sur `inference_validation`.
- Inférences VALIDÉES (210) — quatre : (1) un cinquième banc KV×rejeu violerait I2 ; (2) « position vs âge » comme question de SENS est déjà tranché ; (3) la valeur informative d'un banc rejeu×SI est dans l'effet simple SI ; (4) la seule quantité non prédite par la littérature est l'effet simple du SI SANS rejeu.
- Contrôle de dérive (210) — DRIFT_NONE ; 15 MODEL_OK ; 0 incident ; coût 1.3147 USD.

## Chapitre 15 — banc 334 : effet simple du SI contre témoin d'importance permutée, P=17 (mission 211)
Structure et fonctionnement : banc 2×2 `rejeu` ∈ {0,1} × `si` ∈ {0,1} sur P=17 (tanh 6→2→1), phases A puis B de 200 pas, phase neutre de mesure, 16 graines appariées, SGD manuel lr=0.05, mini-batch de rejeu de 8 exemples tirés dans A ; SI déclaré en LISTE DE NOMS de paramètres ; modalité témoin `permute` construite en réalignant l'importance sur d'autres paramètres. Expérience 334, EXPERIMENT_VALID, dossier dev-20261208-164654-597990/sortie, SHA256 du manifeste 56e0389222b4b941360dcbcad424a5d5037399831eecbb1be249d7e1b4bb66f1. Moyennes de cellule publiées BRUTES (I3), modalité `temoin=='principal'` : old_mse_brut = 1.428493 / 1.426480 / 0.300148 / 0.299408 et new_mse = 0.241283 / 0.241360 / 0.499228 / 0.500809 pour (rejeu,si) = (0,0)/(0,1)/(1,0)/(1,1).
Propriétés testées et résultats :
- Publication des cellules avant dérivée (I3) — SATISFAITE : quatre moyennes brutes filtrées sur `temoin=='principal'` ; le filtrage est NÉCESSAIRE (sans filtre, l'attribution des cellules s'inverse).
- Témoin `si_permute` distinct en valeur (I4) — VALIDÉ PAR RECALCUL : écart témoin↔cellule principale non nul 16/16, min 5.27e-06, médiane 3.51e-04 (7.02e-04 à rejeu=0 ; 2.00e-04 à rejeu=1), max 8.24e-02 sur 32 comparaisons appariées ⇒ la faute de 329 (`figee` identique au bit près) n'est pas reproduite.
- Lecture d'I4 dans la colonne publiée — INVALIDE : `max_abs_ecart_temoin_principal` vaut 0.0 sur 16/16 graines (zéros STRUCTURELS de `principal`) ; le témoin doit être jugé par recalcul depuis les primaires (R248).
- Facteur `si` réellement appliqué (I7) — VALIDÉ : terme exactement 0 quand si=0 ; `norme_terme_importance` = 0.0 / 0.04402 / 0.0 / 0.03127 (principal) et 0.03096 / 0.03252 (permuté).
- Dose du témoin vs principal (I7) — NON APPARIÉE : norme du terme du témoin ~1.4× plus faible que le principal ; principal > permute sur 11/16 seulement ; ratio norme/ΣΩ dispersé de 22.2 à 507.5 sur 32 lignes, λ non publié (R245).
- Ω par paramètre (I7) — SOUS-RÉSOLU : omega_moyen_W2 = 3.64e-4 (min 8.07e-7, médiane 1.01e-4, max 2.78e-3, 16 valeurs distinctes sur 16 graines) ; Ω moyens W1 3.6e-5, b1 4.6e-6, b2 9.4e-5 ; la pénalité pèse ~2e-4 par pas contre des déplacements de 0.55 à 1.29 ⇒ aucun déplacement attribuable à SI n'est résolu à 0.4 % de ‖ΔW1‖.
- Constance de Ω entre bras à graine fixée (I7) — Ω CONSTANT par graine entre bras (écart 0.0) : Ω calculé hors du bras, hétérogène d'un facteur ~283 — ce n'est PAS une métrique morte (16 valeurs distinctes, R247).
- Effet simple contre témoin permuté (I6/I8) — NON SIGNIFICATIF : +0.001662, IC [−0.000345 ; 0.004434], 10/16 ; à rejeu=1 : +0.000438, IC [−0.000266 ; 0.001583], 8/16 ; recalculés à 0.000e+00 d'écart.
- Indiscernabilité effet simple vs témoin (I8) — ess − esp = +0.000351, IC [−0.013531 ; 0.011598], 11/16 ; ratio médian |ess|/|ess−esp| = 0.838, 0/16 au-delà de 5× ; corr(ess, esp) = −0.311.
- Corrélation effet contre témoin / dose du témoin (R244) — corr(esp, dose permutée) = 0.883 ; corr(ess, dose principale) = 0.158.
- Témoin construit par répétition cyclique (I4, esprit) — CONSTATÉ par lecture du code exécuté : `omega_align = np.resize(np.asarray(omega_A[src]), forme)` sur blocs de formes hétérogènes (2,6)/(2,)/(1,2)/(1,) — répétition cyclique, pas permutation littérale de valeurs (numpy.resize, [CLAIM_SUPPORTE]).
- Branche I8 atteinte — `criteres_ouverte` : la condition d'entrée (≥13/16 même signe ET IC excluant zéro) ÉCHOUE aux deux rejeu ⇒ le fil « SI comme mécanisme de rétention sur P=17 » est CLOS comme NON TRANCHABLE sur P=17 ; aucune quatrième passe.
- « SI n'a pas d'effet sur P=17 » — INTERDIT (confusion activité-mesurée / mécanisme-effectif, I7/I10) : 334 est un résultat négatif propre sur l'INSTRUMENT, non sur SI.
- « Non significatif donc nul » — INTERDIT (puissance manquante) : demi-largeur IC 5.6× l'effet, LOO 1 inversion, 12/16 et 11/16.
- « Effet isolé à dose constante » — INTERDIT : ratio norme/ΣΩ 22.2 → 507.5, λ non publié, Ω hétérogène d'un facteur ~283.
- Verdict de la session 211 — inférences principales VALIDÉES (334 ne tranche pas la question ; résultat négatif propre sur l'instrument ; ne dit rien sur SI) ; une inférence reste OUVERTE (inf-7-Concepteur-1) ; AUCUNE décision P1 rendue au format canonique ⇒ FINAL_STATUS = LIVRABLE_HOLD (composants bloquants : factual_validation, decision_scientifique) ; DRIFT_NONE ; 0 incident ; 0 invitation ; coût 212 appels (1.7945 USD) + 2 recherches (0.0160 USD) = 1.8105 USD.
