# SYNTHESE-TECHNIQUE — état après mission 235 (désignation ; quota 0, aucun banc ; P1 SOUTENUE ; LIVRABLE_HOLD sur `inference_validation` seul)

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat (VALIDÉ / RÉFUTÉ / NON CONCLUANT / NON TESTÉ / INVALIDE_METHODOLOGIQUEMENT).

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; 330 est INVALIDE_METHODOLOGIQUEMENT.

## Chapitre 2 — linéaires des pilotes B/C

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)
Structure et fonctionnement : réseaux linéaires des pilotes B et C, oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique séquentiel — VALIDÉ (pilotes B/C).
- Rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique SI seule — VALIDÉ (295) mais NON INTERPRÉTABLE.

## Chapitre 3 — LIF 64

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Couche LIF isolée — VALIDÉ (archives).
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs historiques recherche-ia et composition rejeu × SI (P=17)
Structure et fonctionnement : bancs historiques recherche-ia ; puis tanh 6→2→1 (P=17), MSE, SGD lr=0.05, phase A 200 pas, ancrage si si=1, phase B rejeu contingent + pénalité SI, phase neutre de mesure ; 2×2 × 16 graines.
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (272) ; fil audit contrat↔metrics.json CLOS (284/286/287/289 VALID ; 285/288 INVALID) ; fil granularité CLOS faute d'expérience valide.
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires et budgets d'état VIVANTS ; témoin 'figee' NON EXÉCUTÉ ; point de calcul LOCALISÉ (197) ; I_s = B − A EXACTEMENT.
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 5 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID), table gelée en P2 ; 330 (201) INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne ≲ 0.05 ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ ; conclusion autorisée AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ, identité additive = ARTEFACT DE MOYENNE ; rejeu→old = −1.6986, rejeu→new = +0.5413.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; `predict` seulement après `_labo.phase('mesure')` ⇒ contraste CUMULATIF (R277).
- Régime « petit » invoqué en 228 — NON VIERGE : c'est le banc certifié 335.
- Statuts 270, 271, 330, 333, 340, 342 (231) — STATUTS PÉRIMÉS : le registre porte EXPERIMENT_VALID pour les six ; 23 occurrences. En 234, trois de plus : 277 et 274 « invalides » selon le Concepteur, 277 selon la Critique (registre = EXPERIMENT_VALID).

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines, témoins 'principal' et 'figee', exécutée en 197) ; 331 — tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17, 16 graines ; 332 — σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, rejeu FIXÉ ; 335 — trois tâches, ordres appariés A→B→C contre C→B→A, rejeu RARE, 32 cellules (VALID), `mesurer_retention` prend `seq[0]` appelée une seule fois après la dernière phase.
Propriétés testées et résultats :
- Clés réellement publiées de 329 — ONZE clés, 128/128 ; diff_simple ÉTABLIE comme old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée (constante 0.0).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque comme mécanisme de rétention RÉFUTÉ (206) : GEL TOTAL 17/17 paramètres (R220) ; informe ≡ aleatoire (écart max 0.0, 32/32) ⇒ interaction NULLE PAR CONSTRUCTION ; gel partiel : AUCUNE dose mesurée.
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet non nul mais hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ ÉTABLIE EN POPULATION (R²=0.99955), NON exacte par graine.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; séparation position vs similarité NON RÉALISÉE ; question de SENS DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de la reproposer sur le SENS ; effet d'ordre et identité de la tâche de départ (218) : inférence RETIRÉE.
- Identité de tâche entre ordres des clés `retention_pos*` de 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32 ⇒ 335 n'est PAS un régime vierge. En 234 : sous `n_taches=3`, `retention_pos3` désigne la tâche COURANTE ⇒ elle ne peut valoir 0 « sous protection nulle » ; le témoin doit porter sur `pos1`/`pos2` (R277).

## Chapitre 7 — banc 337, 340, 341, 342, 343 : composition et mesure conjointe
Structure et fonctionnement : 337 (INVALID, 64 enregistrements, 2 compositions × 2 ordres × 16 graines) ; 340 (VALID, 48 enregistrements = 16 graines × 3 bras, tanh 6→2, H=16 K=32 taux 0.8, phases A→B puis B→C) ; 341 (VALID, 32 enregistrements = 16 graines × 2 bras) ; 342 (VALID, 96 enregistrements = 32 graines × 3 bras) ; 343 (224 enregistrements = 7 cellules × 32 graines, fenêtre lue 60/224).
Propriétés testées et résultats :
- 337, attestabilité du budget substitué — PRODUITE DANS LE FICHIER, NON CERTIFIÉE ; dose de projection ACTIVE mais NON APPARIÉE (≈2.65× / 1.75×) ; SIGNE INVERSE entre ordres ; contrat EN GABARITS ⇒ EXPERIMENT_INVALID.
- 340, question de la mission — NON CONCLUANTE : IC (+0.000166 ; +0.003157) excluant zéro mais du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé ⇒ prémisse NON TESTABLE.
- 340, budget apparié — SATISFAIT À 0 % mais NON DISCRIMINANT (`n_exemples_reinjectes` 3200/3200/0) ; colonne `bras` DÉCORATIVE ⇒ diagnostic « absence d'exécution séparée » RETIRÉ.
- 340, portée des IC (231) — corr 0.9997 ⇒ l'IC mesure la REPRODUCTIBILITÉ, pas la généralisation ; ordre éq < dés < aucun FAIT ÉTABLI mais NON ATTRIBUABLE.
- 341, question de la mission — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, dispersion 0.459), d_acq NON CERTIFIÉ (0.0913, 14/16, dispersion 1.022 > 0.5).
- 341, robustesse et confondant — échec de dispersion ROBUSTE À L'ÉCHELLE ; confondant `n_exemples_vus` 200 vs 150 PUBLIÉ, NON CONTRÔLÉ ; contrôle no-op VALIDÉ.
- 342, compteurs de budget — DÉSAPPARIEMENT STRUCTUREL, constant sur 32/32 graines ; contrastes CONFONDUS ; sous-puissance ÉTABLIE (1.459 ×) ⇒ fixer a priori 32 graines.
- 343, égalité du travail d'apprentissage — RÉFUTÉE (R276) ; localisation du mécanisme par écart inter-bras — RÉFUTÉE (R277) : écart CUMULATIF ; fil rejeu / β / position CLOS sur fait lu.
- Attribution des trois INVALID (337, 338, 339) (231) — RÉFUTÉE comme imputable au gate ou au nommage : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Couverture des preuves 218→233 — 88 à 94 expériences valides NON relues ni écartées selon la session ; `couverture_preuves` = N_A ; STATUTS PÉRIMÉS récurrents (23 en 231, 3 en 234).
- Fiabilité de l'inventaire expérimental (231) — RÉFUTÉE comme preuve de présence : il liste le PROTOCOLE DÉCLARÉ, non le fichier écrit (339) ; un outil qui échoue n'est pas une preuve d'absence. AMPLEUR NON MESURÉE.
- Fermeture du chantier 201 (231) — QUESTION OUVERTE : clôture sans contrôle sur l'écriture effective des métriques ? Preuve manquante.
- Gouvernance de la 234 — modèle canonique en MODE DÉGRADÉ (CANONICAL_MODEL_INVALID au démarrage) ⇒ garde peu puissant ; LIVRABLE_OK (treize contrôles PASS), DRIFT_NONE, 0.5333 USD.
- Couverture des preuves en 235 — AUCUNE expérience valide relue ; 94 valides NON relues ni écartées (66 à 344) ; AUCUNE écartée avec motif ; `couverture_preuves` = N_A. La seule expérience CITÉE est 344, via une relecture PAR GRAINE produite en session (Documentaliste, confirmée par la Critique) : fait de NON-IDENTIFIANCE de métriques, jamais un « résultat sous p001 ».
- Gouvernance de la 235 — FINAL_GATE LIVRABLE_HOLD sur `inference_validation` SEUL (infi-8-livrable-1, impact OPERATIONAL) ; onze autres contrôles PASS ; DRIFT_NONE ; MODEL_OK × 12 ; aucun incident ; 0.7552 USD (82 appels modèles, 8 recherches web, 0 échec) ; quota de développement 0.

## Chapitre 9 — bilan des missions 228 et 231
Structure et fonctionnement : deux missions à quota 0 sans banc — la 228 (désignation pure, treize décisions P1, 18 recherches web) et la 231 (méta-évaluation contradictoire de l'étape close).
Propriétés testées et résultats :
- Proposition 229 écrite et autonome (228) — NON PRODUITE ⇒ livrable principal NON LIVRÉ.
- Novelty-check de la 228 — PRODUIT (18 recherches web) ; [CLAIM_SUPPORTE] : arXiv:2505.12512, arXiv:2508.01908, MDPI 2026 equal-byte, ICLR 2025 Budgeted Online CL, CVPR 2026 Smart Replay, arXiv:2609.06986, ACL 2026 FOREVER, arXiv:2312.03309, PMC12890896, PMC305359, White II ; non probantes : CaRE ICML 2026 [URL_OK], SAGE 2023 [URL_NON_CONFIRMEE].
- « Le gain du rejeu survit-il à un appariement de budget ? » — TRANCHÉ DANS SA FORME GÉNÉRALE ; reste OUVERT : notre régime, la diversité d'exemples distincts, la localisation du coût.
- Design d'une 229 KV × rejeu — NON RECEVABLE en l'état (code intégral de 335 + dispersion CALCULÉE, R274 ; R268).
- Décision P1 de la 231 — NON RENDUE au format canonique ⇒ LIVRABLE_HOLD.
- Objectif de l'étape (N compositions TRANCHÉES) — NON ATTEINT : 0 composition tranchée sur 3 questions avec 94 EXPERIMENT_VALID ; clôture stratégique (opérateur, 09/12/2026) ; « suite naturelle d'un acquis mesuré » RÉFUTÉ (DÉCISION DE RÉALLOCATION).
- Contradiction inventaire/fichier sur 339 — RÉFUTÉE ; « les trois colonnes répliquent les lignes » — FAUSSE dans son mécanisme (formulation RETIRÉE, n gonflé ×3 subsiste).
- Verdicts — 228 : P1 = NON_CONCLUANTE, LIVRABLE_HOLD, 1.5460 USD ; 231 : P1 SANS DÉCISION, LIVRABLE_HOLD, 1.8352 USD.

## Chapitre 10 — mission 232 : feuille de route de l'étape 3 (quota 0, aucun banc)
Structure et fonctionnement : stratégie pure — quota 0, aucune hypothèse nouvelle ; support = prototype `memoire-test` et son protocole p001 ; seul artefact relu = expérience 344 (VALID, 64 enregistrements = 2 bras × 32 graines, `dev-20261209-095949-915430/sortie`).
Propriétés testées et résultats :
- Livrable (fonction + design + baselines + objectif chiffré + sources) — PRODUIT ; P1 = SOUTENUE (seize décisions).
- Protocole p001 — LU : quatre métriques avec direction et seuil_rel (acquisition max 0.02 ; retention max 0.02 ; generalisation max 0.02 ; cout min 0.1), seeds [0,1,2], hash_runner e4fb211cee5ebe04, promotion PARETO ; n_taches=3, motifs_par_tache=4, bruit_bits=2, pas_par_tache=3.
- Objectif sur axes antagonistes — VALIDÉ : les quatre métriques sont de directions opposées ; la promotion pareto empêche de payer un axe par un autre.
- « Puissance calculée avant exécution » — RÉFUTÉ comme critère : p001 n'a aucun contraste entre bras ; sur 344 la dispersion est calculée APRÈS coup (R273/R274).
- `retention` absolue ou type BWT — VALIDÉ : p001 la définit comme mesure ABSOLUE ; déclaration formelle exigée pour p002.
- « Le runner ne peut distinguer déjà appris / nouveau » — RÉFUTÉ : p001 sépare par graine de bruit de test et par découpage en tâches ; pour p002 il reste à ÉCRIRE ce découpage.
- Exigences au niveau INSTRUMENT — VALIDÉ : 344 fournit le contre-exemple exécuté (`n_pas_qui_modifient_W` = `n_pas_comptes` = 200 sur 64 enregistrements).
- Deux métriques distinctes (`retention_ecart`, `retention_ratio`) — VALIDÉ : écart +33.564 [27.306 ; 39.749] (rejeu) et +35.648 [28.780 ; 42.105] (sans rejeu) ; contraste apparié −2.084, 32/32 négatifs, IC [−2.221 ; −1.954] ; ratio ≈ 1.98–2.10 ⇒ les deux bras prédisent ~2× pire que zéro sur A.
- « Sans clause d'identification, la courbe mesurera un déplacement de seuils » — PRÉMISSE CORROBORÉE, PORTÉE CONTESTÉE (inférence OUVERTE au gate) : `mse_A_apres_A` et `mse_C_pas1` BIT-IDENTIQUES entre bras (0/32 non nulles), `retention_A_apres_3` diff −2.08371 ⇒ le contraste ne localise aucun mécanisme.
- Statut du gate de la 232 — LIVRABLE_HOLD sur `inference_validation` seul ; P1 = SOUTENUE ; 1.5390 USD.

## Chapitre 11 — mission 233 : désignation de la suite et proposition 234 (quota 0, aucun banc)
Structure et fonctionnement : désignation pure — quota 0, aucune hypothèse nouvelle, aucune soumission ; trois agents ; sources = synthèses vivantes, registre (94 EXPERIMENT_VALID), `lire_prototype` sur `memoire-test` (p001 ; registre append-only VIDE), expérience 344 relue ; 15 recherches web ; livrable = proposition 234.
Propriétés testées et résultats :
- Livrable principal — PRODUIT : proposition 234 complète et autonome ; DECISION P1 : SOUTENUE (onze décisions, dernière rendue par la Critique).
- FINAL_GATE de la 233 — LIVRABLE_OK : douze contrôles PASS, DRIFT_NONE, aucune inférence non résolue, aucun incident ; 0.9421 USD.
- « Le défaut de p001 est établi par la littérature ou au niveau du runner » — RÉFUTÉ : le défaut est établi AU NIVEAU DU PROTOCOLE (absence de champ de moment, absence de delta, `cout` = compteur).
- « p001 corrige un moment mal placé » — RÉFUTÉ (statut plus fort) : p001 ne contient NI phase déclarée NI champ de moment ⇒ la 234 CRÉE la déclaration absente.
- Novelty-check de la 233 — SOURCÉ : [URL_OK] Springer Cognitive Computation ; sfp paradigmxyz ; arXiv:2607.07847 ; Emergent Mind ; [CLAIM_SUPPORTE] BWT/FWT, stability gap (arXiv:2205.13452), RULE NeurIPS 2025, Snorkel CL Bench, paired bootstrap arXiv:2511.19794 ; écartées : Pengxiang Wang [URL_INVALIDE], Prototype Recalls [URL_NON_CONFIRMEE].
- Inférence inf-8-Critique-1 (232) — RETIRÉE par son auteur ⇒ plus d'objet à bloquer.
- Ce que la 233 NE fait pas — aucune expérience, aucun fait expérimental nouveau : sa valeur est la DÉSIGNATION et le novelty-check.

## Chapitre 12 — mission 234 : rédaction du protocole p002 de `memoire-test` (quota 0 consommé, aucun banc)
Structure et fonctionnement : session de rédaction et de décision, sans exécution — 0/6 soumissions, 0/2 corrections, aucune expérience au cycle 234 ; 24 décisions P1 toutes SOUTENUE ; sources = `lire_prototype("memoire-test")`, `verifier_fait_interface`, `inventaire_experiences` ; aucune recherche web.
Propriétés testées et résultats :
- Livrable de clôture (p002 gelé) — NON ATTEINT : MÉTA-FORMAT produit (huit sections, étiquettes, admission, traçabilité) mais AUCUNE MATIÈRE pour les six clauses I5 ; un gel en l'état serait un formulaire vide (R268).
- Diagnostic partagé sur p001 — CONFIRMÉ : statut « moment NON REPRÉSENTABLE dans p001 », plus fort que « moment non justifié ».
- Lecture de `eval/runner.py` (I4) — NON RÉALISÉE : `hash_runner` est un IDENTIFIANT, pas une lecture ⇒ aucune conclusion ne peut porter sur ce fichier.
- Mesure comparative `kv_table` vs `rejeu` sous p001 — NON RÉALISÉE, REPORTÉE (non impossible) ; ne peut PAS figurer comme acquis.
- Clause I5(b) (`retention_final` comme transfert) — RÉFUTÉE : sous `n_taches=3` elle exclut la dernière tâche ⇒ rétention déguisée.
- Clause I5(e) (témoin sur `retention_pos3`) — RÉFUTÉE : `pos3` est la tâche COURANTE ; le témoin doit porter sur `pos1`/`pos2` (R277).
- Clause I5(f) (dispersion R273 comme pré-enregistrement) — RÉFUTÉE COMME PRÉ-ENREGISTREMENT : sans pouvoir discriminant sur `seeds=[0,1,2]` ⇒ publiée A POSTERIORI comme diagnostic (R274).
- Neuvième méta-règle de rédaction — IRRECEVABLE (catégorie de provenance SATURÉE) ; retrait volontaire par ses deux auteurs ⇒ acquis, pas lacune.
- Désaccords Concepteur/Critique sur I5(b), (e), (f) — ARGUMENTÉS mais NON TRANCHÉS par un verdict.
- Verdict de session — P1 = SOUTENUE (24 décisions) ; FINAL_GATE LIVRABLE_OK (treize contrôles PASS), DRIFT_NONE, aucun incident ; 0.5333 USD.

## Chapitre 13 — mission 235 : désignation de la suite par novelty-check (quota 0, aucun banc)
Structure et fonctionnement : mission de décision, sans exécution — quota de développement 0, aucune hypothèse nouvelle, aucune soumission ; trois agents (Documentaliste qwen-3, Concepteur deepseek, Critique deepseek) ; 12 décisions P1, toutes SOUTENUE, la dernière rendue par la Critique ; 8 recherches web (toutes [URL_OK] seulement, aucune [SOURCE_LUE] ni [CLAIM_SUPPORTE]) ; sources factuelles = synthèses vivantes, inventaire (94 EXPERIMENT_VALID), `lire_prototype("memoire-test")` (protocole p001, seeds [0,1,2], hash_runner e4fb211cee5ebe04) et relecture PAR GRAINE de l'expérience 344 (`dev-20261209-095949-915430/sortie`, 64 enregistrements, 2 bras × 32 graines) ; livrable = proposition 236 pour la première version fonctionnelle du prototype.
Propriétés testées et résultats :
- Livrable principal (proposition 236) — PRODUIT, complet et autonome, encadré par les marqueurs exacts ; DECISION P1 : SOUTENUE.
- FINAL_GATE de la 235 — LIVRABLE_HOLD sur `inference_validation` SEUL (infi-8-livrable-1, impact OPERATIONAL) ; onze autres contrôles PASS ; `couverture_preuves` = N_A ; DRIFT_NONE ; MODEL_OK × 12 ; aucun incident ; 0.7552 USD (82 appels modèles, 8 recherches web, 0 échec).
- « Les bras de 344 ne diffèrent pas / le contraste ne localise rien » — RÉFUTÉ : `retention_A_apres_3` diffère par graine (graine 0 : 33.680822 vs 36.212129 ; graine 25 : 29.519892 vs 31.238046) ; les bras diffèrent mesurablement.
- « Deux métriques primaires de 344 sont bit-identiques entre bras » — VALIDÉ : `mse_A_apres_A` (graine 0 : 0.030841 sur les deux bras) et `mse_C_pas1` (41.377157 sur les deux bras) identiques graine par graine (0…25 lues) ⇒ ces deux métriques ne peuvent porter AUCUNE conclusion.
- « Le défaut est un défaut de MOMENT / de choix de métrique, pas de séparation des bras » — VALIDÉ : les métriques qui bougent (`retention_A_apres_3`, `mse_acquisition_courante_apres_3`) ne sont pas les primaires déclarées.
- Critère de validité d'une métrique = triplet (nom, moment, dépendance attendue au facteur) + contrôle de NON-ÉGALITÉ déclarant NON IDENTIFIANTE toute métrique décisive bit-identique entre bras — VALIDÉ et INTÉGRÉ à la proposition 236 (I3c et I5).
- « 344 est une mesure du protocole p001 » — RÉFUTÉ : p001 déclare `seeds [0,1,2]` (3 graines) alors que 344 publie des graines 0…31 ⇒ 344 est citable comme fait de NON-IDENTIFIANCE de métriques, jamais comme « résultat sous p001 ».
- Échec consigné : `calculer` sur 344 rend `lignes()` vide ⇒ recalcul sur valeurs recopiées de la fenêtre lue — NON RÉSOLU (impact OPERATIONAL), seule inférence ouverte du gate.
- Novelty-check de la 235 — 8 recherches web, TOUTES [URL_OK] (aucune lue) : GEM NeurIPS 2017 (protocole/moment ACC-BWT-FWT), Avalanche (module d'évaluation), arXiv:2503.00241 (Hopfield moderne sous bruit synaptique), Farquhar & Gal 2018 (évaluations robustes), SciSim (capacité ≈0.138·N), arXiv:1810.13166 (métriques normalisées [0,1]), Amit-Gutfreund-Sompolinsky 1985 (PRL 55, 1530). Conséquence : le SENS « mémoire associative récupère des motifs bruités jusqu'à un seuil de charge » est TRANCHÉ par la littérature ⇒ non reproposable comme question ; restent ouverts notre régime (16 bits, 3 tâches, 4 motifs/tâche, bruit 2 bits) et la comparaison aux baselines. Aucune source [CLAIM_SUPPORTE] : conforme à I2, aucune revendication factuelle au nom d'une source.
- Couverture des preuves et gouvernance de la 235 — AUCUNE expérience valide relue ni écartée ; 94 valides NON relues (66 à 344) ; aucune hypothèse nouvelle ; DRIFT_NONE ; aucun incident.
- Ce que la 235 NE fait pas — aucune expérience, aucune soumission, aucun fait expérimental nouveau : sa valeur est la DÉSIGNATION (proposition 236), le novelty-check et la formalisation du triplet (nom, moment, dépendance).
