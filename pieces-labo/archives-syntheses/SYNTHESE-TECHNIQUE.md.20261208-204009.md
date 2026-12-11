# SYNTHESE-TECHNIQUE — état après mission 213 (banc 335)

## Chapitre 1 — 

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)
tanh 6→2 avec mémoire KV fusionnée
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; 330 (chap. 8) est INVALIDE_METHODOLOGIQUEMENT.

## Chapitre 2 — 

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)
linéaires des pilotes B/C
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

## Chapitre 4 — 

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)
bancs historiques recherche-ia
Structure et fonctionnement : bancs historiques de la série recherche-ia (grilles factorielles, témoins).
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (décision 272).
- Fil audit contrat↔metrics.json — CLOS (284/286/287/289 VALID ; 285/288 INVALID).
- Fil granularité (139/146/147) — CLOS faute d'expérience valide.

## Chapitre 5 — composition rejeu contingent × importance paramétrique (SI), P=17
Structure et fonctionnement : réseau tanh 6→2→1 (P=17), MSE, SGD manuel lr=0.05, phase A = 200 pas, ancrage des poids si si=1, phase B = 200 pas sur B avec rejeu contingent si rejeu=1 et pénalité SI si si=1, puis phase neutre de mesure (old_mse_brut sur A, new_mse sur B). Grille 2×2 × 16 graines.
Propriétés testées et résultats :
- I_s dans 324 — MORTE (identique ×4 cellules à graine fixée, primaires vivantes).
- I_s recalculée en boucle cellule (327) — MORTE ; témoin 'figee' NON EXÉCUTÉ ; contrôle 328 INVALIDE_METHODOLOGIQUEMENT.
- Primaires de 324 — VIVANTES et discriminantes ; budgets d'état VIVANTS (si 17/0, rejeu 56/0).
- Point de calcul de I_s (197) — LOCALISÉ : accumulée HORS boucle cellule ; I_s_corrige IDENTIQUE à I_s.
- Interaction rejeu × SI en RÉTENTION (329, 198) — ESTIMÉE : I_s_cellule positive 16/16, moyenne +0.3876 ; en ACQUISITION HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- VERDICT DE CLÔTURE du fil rejeu×SI (199) — NON MESURÉE au sens strict ; fil CLOS ; pseudo-IC « de main » INVALIDE_METHODOLOGIQUEMENT.
- Effets principaux de `si` sur 327 (206) — VIVANTS : si|new_mse +0.2317 (16/16) ; rejeu|old_mse_brut −0.4615 (16/16).
- Stabilité du signe de l'effet de `si` — LE SIGNE CHANGE avec le régime (329 : +0.323704 à rejeu=0 ; −0.063862 à rejeu=1).
- Décomposition de I_s sur 329 (recalcul 210) — I_s = B − A EXACTEMENT (écart max 0.00e+00) ; A = effet simple du SI sans rejeu = −0.3237 (16/16 négatifs, IC (−0.4238 ; −0.2311)) ; B = +0.0639 (14/16) ; corr(I,A) = −0.970.
- Effet simple du SI SANS rejeu sur 334 (211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 positifs, p du signe exact 0.0768 ; corr(ess, old(0,0)) = −0.493.
- Réplication de 329 par 334 (211) — NON : old(0,0) = 1.4285 (334) contre 0.7748 (329), facteur ~1.8, cause NON EXPLIQUÉE.
- Effet simple du SI AVEC rejeu sur 334 (211) — NON SIGNIFICATIF : +0.00074, IC frôlant zéro.
- Contrôle de non-réécriture des dérivées de 334 (211) — SATISFAIT (I5) : max|publié − recalculé| = 0.000e+00 ; 16 valeurs distinctes sur 16 graines.

## Chapitre 6 — composition KV × rejeu (325, 326, 330, puis 333)
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID, mission 193), table alimentée en P1 et gelée en P2 ; 330 (201) lève le gel mais est INVALIDE_METHODOLOGIQUEMENT ; 333 (209, EXPERIMENT_VALID, dev-20261208-155439-343744/sortie) : 2×2 kv × rejeu, 16 graines appariées, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; old_mse_fusion INVALIDE_METHODOLOGIQUEMENT (oracle de A).
- I_s_fusion (325) et I_s_brut (326) — MORTES (table KV gelée en P2) ; composition KV × rejeu sur 325/326 NON TRANCHÉE.
- Acquisition sous 330 — DÉGRADÉE par chaque facteur séparément ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 (209) — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16 positives, IC (−0.0126 ; 0.0327) ⇒ AUCUN SIGNE PUBLIÉ.
- Effets simples de 333 — rejeu|kv=0 −0.0832 ; rejeu|kv=1 −0.0728 ; kv|rejeu=0 +0.0016 ; kv|rejeu=1 +0.0120 ; leur différence EST I_kr.
- Contrôles (i) et (ii) de 333 — (i) arithmétique SATISFAIT ; (ii) 0.0 cellule / 0.2045 graine (R224).
- Précision de I_kr — faible dispersion par CORRÉLATION (0.9668), pas par puissance ⇒ borne |I_kr| ≲ 0.05 (R225).
- Défauts de contrat de 333 — clé d'agrégation sans `temoin` UNIQUE ; `table_zeros` NON INTERPRÉTABLE ; `I_kr` ABSENTE du code exécuté ; rétention mesurée sur le réseau nu.
- Composition KV × rejeu après 213 — TOUJOURS OUVERTE ; 201-F NON TESTÉ ; cinquième banc KV × rejeu NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict tranché ⇒ I2).

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, VALID, dev-20261208-120419-455074/sortie, 16 graines, témoins 'principal' et 'figee') ; dérivées calculées DANS la boucle graine, APRÈS les 4 cellules.
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203) — ONZE clés, 128/128 (R213).
- Formule de diff_simple (203) — ÉTABLIE : old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Dérivée d'interaction sous son nom propre (203) — ÉTABLIE : I_s_cellule = (old(0,0)−old(1,0)) − (old(0,1)−old(1,1)) ; identité 16/16 principal, ÉCART MAX 1.194 sur figee ⇒ DEUX FORMULES sous un même nom.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; vivacite_controle MAL CÂBLÉ ; recalcul NON REPRODUCTIBLE sur la graine 8 (202).
- Critère de clôture « étendue inter-cellules non nulle » — RÉFUTÉ (198) ; critère correct = identité par graine + variance inter-graines.
- Convention de signe des dérivées de 329 (210) — ÉTABLIE : valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000).
- Règles R230/R232 — PARTIELLEMENT FAUSSES SUR LA LETTRE (210) : la valeur publiée EST la double différence, au signe près. Ce qui est mort dans 329, c'est LA CELLULE COMME UNITÉ DE CALCUL.
- Témoin `figee` de 329 quantifié (211) — écart identique AU BIT PRÈS (0.0) ⇒ témoin INVALIDE au sens d'I4, jamais « inerte ».
- Colonne `max_abs_ecart_temoin_principal` de 334 (211) — INVALIDE comme dérivée : constante à 0.0 sur 16/16 graines de `principal` (zéros STRUCTURELS) ; recalcul : médiane 7.024e-04 / max 8.240e-02 (rejeu=0) ; filtrée sur `permute`, 0/16 nul (R248).

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, dev-20261208-132629-342042, exécuté en 201 sous contrat 10 points.
Propriétés testées et résultats :
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) ; EXPERIMENT_VALID au REGISTRE (incohérence de vocabulaire).
- Témoin déclaré et exécuté (I5) — NON SATISFAIT (registre `témoins : —`).
- Facteur kv — NON IDENTIFIÉ (append de slots ; trois mécanismes confondus) ; primaires VIVANTES ; dérivée d'interaction NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Conclusion autorisée — AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10).

## Chapitre 9 — masque informé vs masque aléatoire apparié, puis masque × rejeu (expérience 331, mission 205)
Structure et fonctionnement : fil désigné en 204, exécuté en 205 (expérience 331, VALID, dev-20261208-141940-211404/sortie, 16 graines appariées) ; banc tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI : CONTESTÉ (204).
- Facteur masque comme mécanisme de rétention — RÉFUTÉ (206) : GEL TOTAL (17/17 paramètres, R220).
- « Masque informé sans avantage » — ARTEFACT DE CONSTRUCTION : informe ≡ aleatoire (écart max 0.0 sur 32/32 paires).
- Facteur rejeu sous masque — INERTE ; interaction NULLE PAR CONSTRUCTION ; statut d'isolation task-free NON TRANCHÉ ([URL_OK] seulement).

## Chapitre 10 — terme de perturbation sur les poids, isolé du shrink, à dose contrôlée (mission 207, expérience 332)
Structure et fonctionnement : banc P=17, exécuté en 207 (expérience 332, EXPERIMENT_VALID, dev-20261208-150759-014059/sortie) ; facteur unique σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, régime de rejeu FIXÉ (`rejeu=0.0`), 16 graines.
Propriétés testées et résultats :
- Contrôle no-op (I3) — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Classement I6 — BRANCHE (iii) « vivant mais signe non certifié » ; AUCUN SIGNE PUBLIÉ.
- Effet non nul mais hétérogène — VALIDÉ : |e|/old₀ = 0.0188 puis 0.0752 ; 0/16 > sd inter-graines du témoin (0.9121).
- Proportionnalité en σ — ÉTABLIE EN POPULATION (R²=0.99955) ; NON exacte par graine.
- Non-monotonie d'arXiv:2609.20162 — NON TRANCHABLE ; régime rejeu > 0 NON EXERCÉ.
- Corrélations entre canaux — corr(old₀,new₀)=+0.651 : RÉFUTE l'anticorrélation.
- Verdict de la session 207 — NON_CONCLUANTE (24 décisions), LIVRABLE_HOLD ; DRIFT_NONE ; 1.3409 USD.

## Chapitre 11 — banc « position dans la séquence vs âge » désigné en 208 (repris en 213 sous la forme du banc 335)
Structure et fonctionnement : banc désigné en 208 (désignation pure, quota 0) : TROIS tâches, ordres appariés A→B→C contre C→B→A, budget de rejeu RARE fixe, appariement par graine, contrôles de similarité et d'identité des tâches. Non exécuté en 209, 210, 211 ; repris en 213 sous la forme du banc 335 (chap. 16) avec `--rejeu` {rare, nul} et `--ordre` {fixe, permute}.
Propriétés testées et résultats :
- Exécution de ce banc en 209 — NON TESTÉE : la 209 a exécuté 333.
- Exécution de ce banc en 210 — NON TESTÉE : désignation (quota 0).
- Exécution de ce banc en 211 — NON TESTÉE : la 211 exécute 334.
- Exécution de ce banc en 213 — NON CONFORME à I3 : aucune des trois exécutions prévues (principale, `--rejeu nul`, `--ordre permute`) n'a été consommée ; aucune expérience nouvelle au registre ; la source factuelle est l'expérience 335. La définition des trois positions proposée au tour 2 (sous-ensembles d'exemples d'une même tâche) ne mesure pas la même variable `pos` que la 208 (trois TÂCHES) — inférence VALIDÉE du tour 2, portée documentaire, PAS une mesure.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; la littérature en fait un facteur de PREMIER ORDRE (arXiv:2205.13323 ; arXiv:2502.03350) ; séparation position vs similarité NON RÉALISÉE ⇒ à DÉCLARER.
- « La position agit-elle ? » comme question de SENS — DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de proposer ce fil sur le SENS ; restent ouverts COÛT, CONDITION, GRANULARITÉ et RÉGIME DE REJEU RARE.
- Régime « tampon de rejeu rare » — JUSTIFIÉ par la littérature (TEAL ; MDPI Electronics 15(18):4143) ; NON TESTÉ ; Rolnick et al. (NeurIPS 2019) = délimitation, PAS une preuve ; en 213 l'axe n'est PAS revendiqué (I1bis) et n'est PAS mesuré.
- Verdict de la session 208 — P1 = SOUTENUE (12 décisions) ; LIVRABLE_OK ; DRIFT_NONE ; 0.6190 USD.

## Chapitre 12 — banc 333 : composition KV × rejeu sous contrat 10 points (mission 209)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, deux phases (A puis B) sur le même réseau P=17, phase neutre de mesure ; table KV NON initialisée en oracle ; 80 lignes par graine. Expérience 333, EXPERIMENT_VALID, dev-20261208-155439-343744/sortie.
Propriétés testées et résultats :
- Hypothèse d'interaction KV × rejeu sur la rétention de A — TESTÉE ; primaires publiées.
- I_kr — +0.0104, sd 0.0479, 10/16 positives, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE, AUCUN SIGNE PUBLIÉ (I5, I8).
- Motif « puissance » — ÉCARTÉ comme cause unique (corr=0.9668) ; contrôles (i) SATISFAIT, (ii) 0.0 cellule / 0.2045 graine.
- Défauts de contrat (c) et (d) — `I_kr` absente du code exécuté ; rétention mesurée sur le réseau nu.
- Relecture de 333 en 210–213 — AUCUNE NOUVELLE RELECTURE.
- Verdict de la session 209 — aucune décision P1 au format canonique ; LIVRABLE_HOLD ; 1.4151 USD.

## Chapitre 13 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Expériences valides relues en 209 — AUCUNE ; 333 dans la couverture — STATUT AMBIGU, reste EXPERIMENT_VALID.
- Statut périmé signalé (208–213) — 325, 326, 329, 330, 333, 334, 335 déclarées « invalides » par des agents alors que le registre porte EXPERIMENT_VALID : incohérence de vocabulaire, sans effet scientifique ; en 213 la décision P1 est NON_CONCLUANTE, pas INVALIDE_METHODOLOGIQUEMENT.
- Novelty-check (I7) de la 209 — PARTIELLEMENT SATISFAIT ; limites du garde — Model Guardian déterministe et conservateur.
- Conclusion de la 209 — 333 est un résultat NÉGATIF PROPRE (borne ≲0.05) ; l'absence de décision P1 au format canonique maintient le gate en HOLD.
- Couverture des preuves en 213 — 1 expérience valide relue (335) ; 88 expériences valides NON relues ni écartées (66 à 334, liste au rapport de session) ; `couverture_preuves` = N_A (mission dispensée d'exigence de preuve expérimentale).
- FINAL_GATE de la 211 — LIVRABLE_HOLD : `factual_validation` et `decision_scientifique` en HOLD ; tous les autres contrôles PASS ; DRIFT_NONE ; 0 incident ; 0 invitation.
- FINAL_GATE de la 213 — LIVRABLE_OK : toutes les clauses PASS (dont `decision_scientifique` : P1 = NON_CONCLUANTE, décision recevable) ; `canonical_model` = PASS en mode DÉGRADÉ (3 acteurs bruités retirés : « Aucune », « DE », « PAS ») ; DRIFT_NONE ; 0 incident ; 0 invitation ; 134 appels (1.1638 USD) + 2 recherches (0.0160 USD) = 1.1798 USD.

## Chapitre 14 — mission 210 : désignation de la suite (session de décision, quota 0)
Structure et fonctionnement : session de DÉSIGNATION pure — quota 0, aucune soumission, aucune expérience exécutée ; bilan sur les sources vivantes, novelty-check web (22 recherches), écriture de la proposition 211.
Propriétés testées et résultats :
- Expérience nouvelle en 210 — AUCUNE : quota 0 ; seuls des RECALCULS sur 329.
- Novelty-check de la 210 — SOURCÉ : 22 recherches web ; ressources [CLAIM_SUPPORTE] (Zenke 2017 ; Rolnick et al. 2019 ; Li et al. ALT 2023 ; Benzing AISTATS 2022 ; Liu & Chang CVPR 2026 ; Heckel et al. AISTATS 2022 ; arXiv:2205.13323 ; arXiv:2502.03350) ; une ressource écartée (HTTP 403).
- Anti-entonnoir appliqué (210) — quatre artefacts KV×rejeu sans verdict tranché ⇒ front neuf privilégié.
- Fil « position vs âge » recadré (210) — le SENS est tranché ; seuls coût/condition/granularité et régime de rejeu RARE restent ouverts.
- Proposition 211 — ÉCRITE et EXÉCUTÉE en 211 (expérience 334).
- DECISION P1 de la 210 — NON_CONCLUANTE (novelty-check non déclaré sourcé, phrase I5 absente).
- Inférences VALIDÉES (210) — quatre, dont : un cinquième banc KV×rejeu violerait I2 ; la seule quantité non prédite par la littérature est l'effet simple du SI SANS rejeu.
- Contrôle de dérive (210) — DRIFT_NONE ; 15 MODEL_OK ; coût 1.3147 USD.

## Chapitre 15 — banc 334 : effet simple du SI contre témoin d'importance permutée, P=17 (mission 211)
Structure et fonctionnement : banc 2×2 `rejeu` × `si` sur P=17 (tanh 6→2→1), phases A puis B de 200 pas, phase neutre de mesure, 16 graines appariées, SGD manuel lr=0.05 ; SI déclaré en LISTE DE NOMS ; témoin `permute` construit en réalignant l'importance sur d'autres paramètres. Expérience 334, EXPERIMENT_VALID, dev-20261208-164654-597990/sortie. Cellules `principal` : old_mse_brut = 1.428493 / 1.426480 / 0.300148 / 0.299408 et new_mse = 0.241283 / 0.241360 / 0.499228 / 0.500809 pour (rejeu,si) = (0,0)/(0,1)/(1,0)/(1,1).
Propriétés testées et résultats :
- Publication des cellules avant dérivée (I3) — SATISFAITE ; le filtrage sur `temoin=='principal'` est NÉCESSAIRE (sans filtre, l'attribution s'inverse).
- Témoin `si_permute` distinct en valeur (I4) — VALIDÉ PAR RECALCUL : écart non nul 16/16, médiane 3.51e-04, max 8.24e-02 ⇒ la faute de 329 n'est pas reproduite.
- Lecture d'I4 dans la colonne publiée — INVALIDE : `max_abs_ecart_temoin_principal` = 0.0 sur 16/16 graines (zéros STRUCTURELS) ; le témoin se juge par recalcul (R248).
- Facteur `si` réellement appliqué (I7) — VALIDÉ : terme exactement 0 quand si=0.
- Dose du témoin vs principal (I7) — NON APPARIÉE : norme du terme témoin ~1.4× plus faible ; ratio norme/ΣΩ de 22.2 à 507.5, λ non publié (R245).
- Ω par paramètre (I7) — SOUS-RÉSOLU : omega_moyen_W2 = 3.64e-4, 16 valeurs distinctes sur 16 graines ; la pénalité pèse ~2e-4 par pas contre des déplacements de 0.55 à 1.29.
- Constance de Ω entre bras à graine fixée (I7) — Ω CONSTANT par graine entre bras : Ω calculé hors du bras, hétérogène d'un facteur ~283 — PAS une métrique morte (R247).
- Effet simple contre témoin permuté (I6/I8) — NON SIGNIFICATIF : +0.001662, IC [−0.000345 ; 0.004434], 10/16 ; à rejeu=1 : +0.000438, 8/16.
- Indiscernabilité effet simple vs témoin (I8) — ess − esp = +0.000351, IC [−0.013531 ; 0.011598], 11/16 ; corr(ess, esp) = −0.311.
- Corrélation effet contre témoin / dose du témoin (R244) — corr(esp, dose permutée) = 0.883 ; corr(ess, dose principale) = 0.158.
- Témoin construit par répétition cyclique (I4, esprit) — CONSTATÉ par lecture du code exécuté (`np.resize` sur blocs de formes hétérogènes).
- Branche I8 atteinte — `criteres_ouverte` : la condition (≥13/16 même signe ET IC excluant zéro) ÉCHOUE aux deux rejeu ⇒ fil « SI comme mécanisme de rétention sur P=17 » CLOS comme NON TRANCHABLE sur P=17.
- « SI n'a pas d'effet sur P=17 » — INTERDIT (confusion activité-mesurée / mécanisme-effectif) : résultat négatif propre sur l'INSTRUMENT.
- « Non significatif donc nul » — INTERDIT (puissance manquante) ; « effet isolé à dose constante » — INTERDIT (dose non appariée, λ non publié).
- Verdict de la session 211 — une inférence reste OUVERTE (inf-7-Concepteur-1) ; AUCUNE décision P1 au format canonique ⇒ LIVRABLE_HOLD ; DRIFT_NONE ; 212 appels + 2 recherches = 1.8105 USD.

## Chapitre 16 — banc 335 : rétention par position à trois phases et effet conjoint position × phases postérieures (mission 213)
Structure et fonctionnement : banc à trois positions traitées comme RÔLES (pos1/pos2/pos3), ordres appariés [A,B,C] (fixe) contre [C,B,A] (permuté) sur les 32 cellules, deux régimes de rejeu (`--rejeu` rare/nul) et deux ordres (`--ordre` fixe/permute) prévus par I3 ; mesure de rétention fixée après la dernière phase pour toutes les positions ; budget d'état apparié (I7) ; clé dérivée `effet_conjoint_pos_et_phases_post_X` = retention(X, pos1) − retention(X, pos3). Expérience 335, EXPERIMENT_VALID, dossier dev-20261208-174743-549068/sortie, 32 cellules, 8 graines par cellule. Session en mode DÉGRADÉ (modèle canonique sans structure, 3 acteurs bruités retirés, CANONICAL_MODEL_INVALID au démarrage) : garde moins puissant, pas d'invariants formels.
Propriétés testées et résultats :
- Conformité d'exécution à I3 — NON SATISFAITE : aucune des trois exécutions prévues (principale ; `--rejeu nul` ; `--ordre permute`) n'a été consommée ; les résultats cités proviennent de 335, expérience déjà au registre.
- Définition de la variable `pos` — DIVERGENTE entre la 208 (trois TÂCHES, A→B→C contre C→B→A) et la proposition du tour 2 (sous-ensembles d'exemples d'une même tâche) : les deux définitions ne mesurent pas la même variable (inférence VALIDÉE du tour 2, preuve DOCUMENTAIRE, aucune mesure).
- Positions comme rôles et non phases successives (I4) — RESPECTÉ : [A,B,C] en fixe, [C,B,A] en permuté ; B est au milieu dans les DEUX ordres, avec 2 phases postérieures de part et d'autre (réfutation de la lecture « B change de place », établie par artefact et doublée par le code).
- Identité structurelle de `retention_pos3` — ÉTABLIE : oubli de la dernière tâche = 0 EXACTEMENT (min = max = 0.000e+00 sur 32/32), aucune phase postérieure ⇒ `retention_pos3` est une MSE de récence par construction et `effet_conjoint` ≡ oubli de la 1re tâche + constante. Formulation « coïncidence à 0,002 près » RETIRÉE.
- Confusion récence / position à moment de mesure unique (R251) — CONFIRMÉE : mesurer la rétention en fin de séquence rend la clé « rétention par position » mécaniquement confondue avec la récence (sortie : `cellules[].trajectoire` de 335).
- Effet conjoint position × phases postérieures — NON SÉPARÉ du simple ordre d'apprentissage dans 335 : la confusion « nombre de mises à jour subies par les représentations partagées » subsiste (I6) ; verdict CONDITIONNEL et déclaré tel.
- Contribution de l'identité de tâche à l'écart d'ordre sur B — PARTIELLE, NON DOMINANTE : 0.059 sur 0.248 (oubli pos1 : 0.777 vs 0.718, −0.059, IC [−0.100 ; −0.019] ; oubli de B : −0.248, IC [−0.295 ; −0.196], n=8), soit environ le quart. Formulation « dominé par l'identité de tâche » RETIRÉE.
- « L'écart d'ordre en `nul` est le contrôle PUR de l'identité de tâche » — RÉFUTÉ : l'écart mélange l'identité des tâches voisines ET la difficulté relative de A et C, publiée et non appariable (`difficulte_tache_A/B/C`, recouvrement partiel). Le contraste apparié sur les phases reste valide ; seule la qualification « pur » tombe.
- « L'effet rejeu→oubli est un effet réel / un résultat de contrat » — POSITION ABANDONNÉE : recalcul sur `trajectoire`, clé hors contrat ⇒ calcul CITABLE, PAS résultat.
- Statut de I7 (« le banc viole I7 » vs « I7 est mal écrit ») — NON TRANCHÉ : le rejeu contingent PEUT être apparié à budget d'état constant (substitution de pas, exigée par la mission 166), ce que 335 ne fait pas (rejeu ajouté DANS le pas, dose Bernoulli corrélée à la graine) ; « I7 est mal écrit » n'a PAS de preuve que « le banc viole I7 » soit impossible.
- Clé `n_pas=200` vs `n_pas_effectues=600` — NON RÉSOLUE, seulement un REPLI déclaré par lecture de code : la clé scalaire mal nommée reste publiée à côté du budget effectif ; « mal nommée » ≠ « résolue ».
- Origine du résidu de −0,248 sur `retention_pos2` (permuté − fixe) — OUVERTE : non attribuée à une source unique.
- Recommandation de banc suivante (4e tâche de remplissage D après C) — INSUFFISANTE EN L'ÉTAT : elle rend la séparation identifiable sans séparer difficulté et ordre ; recevable seulement complétée par l'appariement (ou la publication mesurée d'avance) de la difficulté des tâches voisines de la cible.
- Verdict de la session 213 — P1 = NON_CONCLUANTE (24 décisions, dernière rendue par la Critique) ; FINAL_STATUS = LIVRABLE_OK ; DRIFT_NONE ; 0 incident ; 0 invitation ; 134 appels (1.1638 USD) + 2 recherches (0.0160 USD) = 1.1798 USD ; limites déclarées : modèle canonique en mode dégradé, garde conservateur.
