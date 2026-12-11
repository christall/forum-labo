# SYNTHESE-TECHNIQUE — état après mission 233 (désignation de la suite ; quota 0, aucun banc ; P1 SOUTENUE ; LIVRABLE_OK)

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
- Statuts des artefacts 270, 271, 330, 333, 340, 342 (231) — les « invalide » d'agents sont des STATUTS PÉRIMÉS : le registre porte EXPERIMENT_VALID pour les six ; 23 occurrences relevées.

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines, témoins 'principal' et 'figee', exécutée en 197) ; 331 — tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17, 16 graines ; 332 — σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, rejeu FIXÉ ; 335 — trois tâches, ordres appariés A→B→C contre C→B→A, rejeu RARE, 32 cellules (VALID), `mesurer_retention` prend `seq[0]` appelée une seule fois après la dernière phase.
Propriétés testées et résultats :
- Clés réellement publiées de 329 — ONZE clés, 128/128 ; diff_simple ÉTABLIE comme old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée (constante 0.0).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque comme mécanisme de rétention RÉFUTÉ (206) : GEL TOTAL 17/17 paramètres (R220) ; informe ≡ aleatoire (écart max 0.0, 32/32) ⇒ interaction NULLE PAR CONSTRUCTION ; gel partiel : AUCUNE dose mesurée.
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet non nul mais hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ ÉTABLIE EN POPULATION (R²=0.99955), NON exacte par graine.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; séparation position vs similarité NON RÉALISÉE ; « la position agit-elle ? » comme question de SENS DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de la reproposer sur le SENS ; effet d'ordre et identité de la tâche de départ (218) : inférence RETIRÉE.
- Identité de tâche entre ordres des clés `retention_pos*` de 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32 ⇒ 335 n'est PAS un régime vierge.

## Chapitre 7 — banc 337, 340, 341, 342, 343 : bancs de composition et de mesure conjointe
Structure et fonctionnement : 337 (INVALID, 64 enregistrements, 2 compositions × 2 ordres × 16 graines, projection dure active) ; 340 (VALID, 48 enregistrements = 16 graines × 3 bras, tanh 6→2, H=16 K=32 taux 0.8, phases A→B puis B→C, bras equilibre/desequilibre/aucun) ; 341 (VALID, 32 enregistrements = 16 graines × 2 bras, `pas_par_phase` 50) ; 342 (VALID, 96 enregistrements = 32 graines × 3 bras, `beta` et `lr` 0.05) ; 343 (224 enregistrements = 7 cellules × 32 graines, fenêtre lue 60/224, `beta_rejeu` ∈ {0.0, 0.05} et position des exemples réinjectés).
Propriétés testées et résultats :
- 337, attestabilité du budget substitué — PRODUITE DANS LE FICHIER, NON CERTIFIÉE ; dose de projection ACTIVE (0/64) mais NON APPARIÉE (≈2.65× / 1.75×) ; écart substitue−slot −0.3141 (4/16) contre permute +0.2105 (8/16) : SIGNE INVERSE entre ordres ; contrat EN GABARITS ⇒ EXPERIMENT_INVALID.
- 340, question de la mission — NON CONCLUANTE : IC bootstrap (+0.000166 ; +0.003157) excluant zéro mais du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; deux lectures REFUSÉES ; axe testé (politique de tampon) ≠ axe sourcé (capacité/rang) ⇒ prémisse NON TESTABLE.
- 340, budget apparié — SATISFAIT À 0 % mais NON DISCRIMINANT (`n_exemples_reinjectes` 3200/3200/0) ; colonne `bras` DÉCORATIVE ; `mse_A_apres_A` égale entre bras ATTENDUE PAR CONSTRUCTION ⇒ diagnostic « absence d'exécution séparée » RETIRÉ.
- 340, portée des IC (231) — corr 0.9997 ⇒ l'IC mesure la REPRODUCTIBILITÉ du montage, pas la généralisation ; ordre éq < dés < aucun (16/16 sur `mse_A_apres_B`, min graine 12 +0.00373, max graine 9 +0.02548) FAIT ÉTABLI mais NON ATTRIBUABLE (composition_effective 0.5 / ≈0.80 / 0.0).
- 341, question de la mission — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, IC [0.2796 ; 0.4296], 16/16, dispersion 0.459), d_acq NON CERTIFIÉ (0.0913, IC [0.0502 ; 0.1373], 14/16, dispersion 1.022 > 0.5).
- 341, robustesse et confondant — échec de dispersion ROBUSTE À L'ÉCHELLE (1.022 / 1.042 / 0.959) ; confondant `n_exemples_vus` 200 vs 150 PUBLIÉ, NON CONTRÔLÉ ; contrôle no-op VALIDÉ (écart 0.0, 16/16) ; appariement graine VALIDÉ.
- 342, compteurs de budget — DÉSAPPARIEMENT STRUCTUREL : `n_pas_gradient_total` 200/150/150 ; `n_exemples_totaux_vus` 200/150/150 ; `n_pas_tache_courante` 150/100/150 ; `n_exemples_reinjectes` 50/50/0 ; constant sur 32/32 graines.
- 342, contrastes — `rejeu_apparie − rejeu` CONFONDU (−0.2198, sd 0.3208, 25+/7−, 50 pas de gradient de moins) ; `rejeu − sans_rejeu` NON INTERPRÉTABLE comme réplication de 341 (−0.1542, dispersion 2.305, 10+/22− contre +0.3507) ; sous-puissance ÉTABLIE (1.459 ×) ⇒ fixer a priori 32 graines.
- 343, égalité du travail d'apprentissage — RÉFUTÉE (R276) : `n_pas_gradient_total` = 200 partout mais `beta_effectif` = 0.050000 sur les lignes `beta_rejeu=0.0` ⇒ le bras β=0 compte des pas à gradient annulé.
- 343, localisation du mécanisme par écart inter-bras — RÉFUTÉE (R277) : même ordre de phases ⇒ écart CUMULATIF ; fil rejeu / β / position CLOS sur fait lu ; dispersions 1.058 / 1.381 / 2.306 RAPPORTÉES et NON RECERTIFIÉES ; P1 = NON_CONCLUANTE, LIVRABLE_OK, 1.4965 USD.
- Attribution des trois INVALID (337, 338, 339) (231) — RÉFUTÉE comme imputable au gate ou au nommage : cause = DÉFAUT D'ÉCRITURE des métriques de MSE par le banc ; 340 VALID atteste que la correction a porté sur l'écriture.

## Chapitre 8 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Couverture des preuves 218→221 — 88 à 89 expériences valides NON relues ni écartées ; `couverture_preuves` = N_A ; STATUTS PÉRIMÉS récurrents ; novelty-check de la 220 CORRIGÉ ET SOURCÉ, TROU : aucune source sur une mesure d'interaction SANS plan factoriel.
- Couverture des preuves en 223 et 226 — AUCUNE expérience valide relue ; 90 expériences valides NON relues ni écartées (66 à 340) ; en 226, idem plus 342 relue.
- Limites de gouvernance des 221/223/224/226/228 — modèle canonique en MODE DÉGRADÉ en 221/223/224 ; CANONICAL_MODEL_INVALID au démarrage en 223 ; le Model Guardian est déterministe et conservateur.
- Novelty-check de la 223 — UNE ressource [CLAIM_SUPPORTE] : arXiv:2508.01908 ⇒ « rejeu = plus de calcul par pas » DOCUMENTÉ.
- FINAL_GATE de la 226 — LIVRABLE_HOLD sur `inference_validation` seul ; onze autres contrôles PASS ; P1 = SOUTENUE ; faiblesse documentaire NOTÉE PAR L'ARBITRE, CORRIGÉE EN 228.
- Couverture des preuves en 228 et 231 — 228 : AUCUNE expérience valide relue, 330/333/335/343 relues, 88 valides NON relues ni écartées (66 à 342), STATUT PÉRIMÉ sur 342, LIVRABLE_HOLD (`inference_validation`), P1 = NON-CONCLUANTE ; 231 : AUCUNE relue, 94 valides NON relues ni écartées (66 à 344), 23 STATUTS PÉRIMÉS (270, 271, 330, 333, 340, 342).
- Couverture des preuves en 232 et 233 — 232 : 66 valides non relues ni écartées (66 à 342), 344 relue ; 233 : AUCUNE relue, 94 valides NON relues ni écartées (66 à 344) ; `couverture_preuves` = N_A aux deux.
- Fiabilité de l'inventaire expérimental (231) — RÉFUTÉE comme preuve de présence : `inventaire_experiences` liste le PROTOCOLE DÉCLARÉ, non le fichier écrit (339) ; symétriquement, un outil qui échoue n'est pas une preuve d'absence. AMPLEUR NON MESURÉE.
- Fermeture du chantier 201 (231) — QUESTION OUVERTE : clôture sans contrôle sur l'écriture effective des métriques ? Preuve manquante.

## Chapitre 9 — bilan des missions 228 et 231 (désignation sans livrable ; méta-évaluation de l'étape)
Structure et fonctionnement : deux missions à quota 0 sans banc — la 228 (désignation pure, treize décisions P1, 18 recherches web) et la 231 (méta-évaluation contradictoire de l'étape close, trois phases, aucun code modifié).
Propriétés testées et résultats :
- Proposition 229 écrite et autonome (228) — NON PRODUITE ⇒ livrable principal NON LIVRÉ ; lacune de tour signalée par l'arbitre, pas une dérive.
- Novelty-check de la 228 — PRODUIT (18 recherches web) ; [CLAIM_SUPPORTE] : arXiv:2505.12512, arXiv:2508.01908, MDPI 2026 equal-byte, ICLR 2025 Budgeted Online CL, CVPR 2026 Smart Replay, arXiv:2609.06986 ComposeCL, ACL 2026 FOREVER, arXiv:2312.03309, PMC12890896, PMC305359, White II ; non probantes : CaRE ICML 2026 [URL_OK], SAGE 2023 [URL_NON_CONFIRMEE].
- « Le gain du rejeu survit-il à un appariement de budget ? » — TRANCHÉ DANS SA FORME GÉNÉRALE ; reste OUVERT : notre régime P=17 / 3 phases / 8 exemples par tâche, la diversité d'exemples distincts, la localisation du coût.
- Design d'une 229 KV × rejeu — NON RECEVABLE en l'état : il faudrait le code intégral de 335 et une dispersion attendue CALCULÉE dans ce régime (R274) ; une réserve écrite dans le rapport ne protège rien (R268).
- Décision P1 de la 231 — NON RENDUE au format canonique ⇒ `factual_validation` et `decision_scientifique` en HOLD, LIVRABLE_HOLD.
- Objectif de l'étape (N compositions TRANCHÉES) — NON ATTEINT : 0 composition tranchée sur 3 questions ; clôture stratégique (décision opérateur du 09/12/2026), 94 EXPERIMENT_VALID au registre ; « la réorientation vers l'étape 3 est la suite naturelle d'un acquis mesuré » RÉFUTÉ (DÉCISION DE RÉALLOCATION sur échec de rendement).
- Contradiction invoquée entre inventaire et fichier sur 339 (O-D33) — RÉFUTÉE : `lire_resultats(339)` ne contient aucune MSE ; « faux négatif du gate sur 339 » (O-C24, lecture ii) RETIRÉE.
- « Les trois colonnes répliquent les lignes » — FAUSSE dans son mécanisme : graine 0 → 0.204557 / 0.207573 / 0.218986, triplet identique recopié sur trois lignes ; formulation RETIRÉE (le n gonflé ×3 subsiste).
- Désaccords CONSERVÉS au dossier (I4) — O-D2 ; O-D5/O-C3. Registre métascientifique (I5) : chaque objection porte un statut et une preuve vérifiable.
- Verdicts — 228 : P1 = NON_CONCLUANTE, LIVRABLE_HOLD (`inference_validation`), DRIFT_NONE, 1.5460 USD ; 231 : P1 SANS DÉCISION, LIVRABLE_HOLD (`factual_validation` + `decision_scientifique`), DRIFT_NONE, 1.8352 USD ; quota 0 aux deux.

## Chapitre 10 — mission 232 : feuille de route de l'étape 3 (quota 0, aucun banc)
Structure et fonctionnement : stratégie pure — quota 0, aucune hypothèse nouvelle ; support = prototype `memoire-test` et son protocole p001 (`lire_prototype`) ; seul artefact relu = expérience 344 (VALID, 64 enregistrements = 2 bras × 32 graines, `dev-20261209-095949-915430/sortie`).
Propriétés testées et résultats :
- Livrable (fonction + design + baselines + objectif chiffré + sources) — PRODUIT ; P1 = SOUTENUE (seize décisions).
- Protocole p001 — LU : quatre métriques avec direction et seuil_rel (acquisition max 0.02 ; retention max 0.02 ; generalisation max 0.02 ; cout min 0.1), seeds [0,1,2], hash_runner e4fb211cee5ebe04, promotion PARETO ; n_taches=3, motifs_par_tache=4, bruit_bits=2, pas_par_tache=3.
- Objectif sur axes antagonistes — VALIDÉ : les quatre métriques de p001 sont de directions opposées ; la promotion pareto empêche de payer un axe par un autre.
- « Puissance calculée avant exécution » — RÉFUTÉ comme critère : p001 n'a aucun contraste entre bras ; sur 344 la dispersion est calculée APRÈS coup (sd1²+sd2²−2·corr·sd1·sd2), conformément à R273/R274.
- `retention` absolue ou type BWT — VALIDÉ : p001 la définit comme mesure ABSOLUE ; déclaration formelle exigée pour p002.
- « Le runner ne peut distinguer déjà appris / nouveau » — RÉFUTÉ : p001 sépare par graine de bruit de test distincte et par découpage en tâches ; pour p002 il reste à ÉCRIRE ce découpage.
- Exigences au niveau INSTRUMENT — VALIDÉ : 344 fournit le contre-exemple exécuté (`n_pas_qui_modifient_W` = `n_pas_comptes` = 200 sur 64 enregistrements) ; R268 : seul le texte du contrat protège.
- Deux métriques distinctes (`retention_ecart`, `retention_ratio`) — VALIDÉ : 344 ne publie aucune référence nulle ; écart +33.564 [27.306 ; 39.749] (rejeu, 32/32) et +35.648 [28.780 ; 42.105] (sans rejeu, 32/32) ; contraste apparié −2.084, 32/32 négatifs, IC [−2.221 ; −1.954] ; ratio ≈ 1.98–2.10 ⇒ les deux bras prédisent ~2× pire que zéro sur A.
- « Sans clause d'identification, la courbe mesurera un déplacement de seuils » — PRÉMISSE CORROBORÉE, PORTÉE CONTESTÉE (inférence OUVERTE au gate) : sur 344, `mse_A_apres_A` et `mse_C_pas1` BIT-IDENTIQUES entre bras (0/32 non nulles), `retention_A_apres_3` diff −2.08371, `mse_acquisition_courante_apres_3` diff +0.20937 ⇒ le contraste ne localise aucun mécanisme.
- Statut du gate de la 232 — LIVRABLE_HOLD sur `inference_validation` seul ; onze autres contrôles PASS ; DRIFT_NONE ; P1 = SOUTENUE ; quota 0 ; 1.5390 USD (153 appels modèles, 9 recherches web).

## Chapitre 11 — mission 233 : désignation de la suite et proposition 234 (quota 0, aucun banc)
Structure et fonctionnement : désignation pure — quota 0, aucune hypothèse nouvelle, aucune soumission ; trois agents (Documentaliste, Concepteur, Critique) ; sources = synthèses vivantes, registre (94 EXPERIMENT_VALID), `lire_prototype` sur `memoire-test` (p001 ; registre append-only VIDE ; « référence courante : aucune »), expérience 344 relue ; 15 recherches web ; livrable = proposition 234 pour la PREMIÈRE VERSION fonctionnelle du prototype.
Propriétés testées et résultats :
- Livrable principal — PRODUIT : proposition 234 complète et autonome (question exacte ≤ 400 caractères, invariants I1–I6, hors périmètre, « Ce que vous avez à faire », contraintes de quota en toutes lettres, marqueurs DEBUT/FIN PROPOSITION exactement une fois chacun, sections en titres de niveau 3) ; DECISION P1 : SOUTENUE (onze décisions successives, toutes SOUTENUE, dernière rendue par la Critique).
- FINAL_GATE de la 233 — LIVRABLE_OK : douze contrôles PASS, `couverture_preuves` = N_A, DRIFT_NONE, aucune inférence non résolue, aucun incident ; 0.9421 USD (92 appels modèles, 15 recherches web, 0 échec).
- « Le défaut de p001 est établi par la littérature ou au niveau du runner » — RÉFUTÉ : le défaut est établi AU NIVEAU DU PROTOCOLE, par fait lisible dans `lire_prototype` — absence de champ de moment, absence de delta, `cout` = compteur ; ni la littérature ni le runner ne le portent.
- « p001 corrige un moment mal placé » — RÉFUTÉ (statut plus fort) : p001 ne contient NI phase déclarée NI champ de moment ⇒ la 234 CRÉE la déclaration absente ; le moment d'évaluation n'est pas représentable dans p001.
- Novelty-check de la 233 — SOURCÉ : [URL_OK] Springer Cognitive Computation (banc hebbien : mémoriser des motifs binaires et les retrouver depuis une version bruitée est un banc PUBLIÉ ⇒ l'apport doit être situé, non revendiqué comme capacité neuve) ; [URL_OK] sfp paradigmxyz (métrique de leaderboard = moyenne HARMONIQUE retention × plasticity, précédent documenté contre la combinaison linéaire) ; [URL_OK] arXiv:2607.07847 (protocole agnostique au mécanisme : sépare amélioration par code et par apprentissage propre) ; [URL_OK] Emergent Mind CL ; [CLAIM_SUPPORTE] BWT/FWT, stability gap (arXiv:2205.13452), RULE NeurIPS 2025, Snorkel CL Bench, paired bootstrap arXiv:2511.19794. Écartées : Pengxiang Wang [URL_INVALIDE 404] ; Prototype Recalls OpenReview [URL_NON_CONFIRMEE 403], citable comme mécanisme existant seulement.
- Inférence inf-8-Critique-1 (232) — RETIRÉE par son auteur (Documentaliste) : elle opposait « défaut mesuré » à une résolution de périmètre « clause de contrat » ; la pièce 234 tranche autrement (I3 : défaut établi au niveau du PROTOCOLE) ⇒ plus d'objet à bloquer. Historique : vérifiée (Concepteur) puis retirée (Documentaliste).
- Réserves non bloquantes conservées — mode NON TESTÉ vs absent, à clarifier comme rédaction de p002, sans signaler_impasse ; statut de provenance de l'antécédent 335 et caractère HYPOTHÈSE de eval/runner.py DÉCLARÉS (cohérent I1/I6) ; duplicate_angle_status ANGLE_UNCERTAIN par défaut, sans effet (pièce non SEO).
- Couverture des preuves et gouvernance de la 233 — AUCUNE expérience valide relue ; 94 valides NON relues ni écartées (66 à 344) ; aucun incident ; 92 appels modèles, 0 échec ; DRIFT_NONE ; MODEL_OK × 24 ; LIVRABLE_OK.
- Ce que la 233 NE fait pas — aucune expérience, aucune hypothèse nouvelle, aucun fait expérimental nouveau : la valeur de la session est la DÉSIGNATION (proposition 234) et le novelty-check, pas un résultat mesuré.
