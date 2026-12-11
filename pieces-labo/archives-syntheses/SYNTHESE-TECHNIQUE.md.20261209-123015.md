# SYNTHESE-TECHNIQUE — état après mission 232 (stratégie étape 3 ; quota 0, aucun banc ; P1 SOUTENUE ; LIVRABLE_HOLD)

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
- Fil dose/collapse — RÉFUTÉ comme voie (décision 272) ; fil audit contrat↔metrics.json CLOS (284/286/287/289 VALID ; 285/288 INVALID) ; fil granularité CLOS faute d'expérience valide.
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires et budgets d'état VIVANTS ; témoin 'figee' NON EXÉCUTÉ ; point de calcul LOCALISÉ (197) ; I_s = B − A EXACTEMENT.
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 5 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID), table gelée en P2 ; 330 (201) INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne |I_kr| ≲ 0.05 ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ ; conclusion autorisée AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes de cellule : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ, identité additive = ARTEFACT DE MOYENNE ; effets simples rejeu→old = −1.6986, rejeu→new = +0.5413.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; `predict` seulement après `_labo.phase('mesure')` ⇒ contraste CUMULATIF (R277).
- Régime « petit » invoqué en 228 — NON VIERGE : c'est le banc certifié 335.
- Statuts des artefacts 270, 271, 330, 333, 340, 342 (231) — les « invalide » d'agents sont des STATUTS PÉRIMÉS : le registre porte EXPERIMENT_VALID pour les six ; 23 occurrences relevées.

## Chapitre 6 — banc 329 (double différence), 331 (masque), 332 (perturbation des poids), 335 (position) : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines, témoins 'principal' et 'figee', exécutée en 197) ; 331 — tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17, 16 graines ; 332 — σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, rejeu FIXÉ ; 335 — trois tâches, ordres appariés A→B→C contre C→B→A, rejeu RARE, 32 cellules (EXPERIMENT_VALID), `mesurer_retention` prend `seq[0]` appelée une seule fois après la dernière phase.
Propriétés testées et résultats :
- Clés réellement publiées de 329 — ONZE clés, 128/128 ; diff_simple ÉTABLIE comme old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée (constante 0.0).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque comme mécanisme de rétention RÉFUTÉ (206) : GEL TOTAL 17/17 paramètres (R220) ; informe ≡ aleatoire (écart max 0.0, 32/32) ⇒ interaction NULLE PAR CONSTRUCTION ; gel partiel : AUCUNE dose mesurée.
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet non nul mais hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ ÉTABLIE EN POPULATION (R²=0.99955), NON exacte par graine.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; séparation position vs similarité NON RÉALISÉE ; « la position agit-elle ? » comme question de SENS DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de la reproposer sur le SENS ; effet d'ordre et identité de la tâche de départ (218) : inférence RETIRÉE.
- Identité de tâche entre ordres des clés `retention_pos*` de 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32 ⇒ 335 n'est PAS un régime vierge.

## Chapitre 7 — banc 337 : rejeu + projection dure, budget substitué, ordres permutés (mission 219)
Structure et fonctionnement : expérience 337 (64 enregistrements) : 2 compositions × 2 ordres × 16 graines appariées ; compteurs en clés suffixées par bras ; projection dure active à chaque pas. Statut registre : EXPERIMENT_INVALID.
Propriétés testées et résultats :
- Attestabilité du budget substitué — PRODUITE DANS LE FICHIER, NON CERTIFIÉE ; lecture intra-ligne des compteurs RÉFUTÉE.
- Dose de projection — ACTIVE, jamais nulle (0/64) ; NON APPARIÉE entre compositions (≈2.65× / 1.75×).
- Écart substitue − slot — −0.3141 (4/16) ; permute +0.2105 (8/16) : le SIGNE S'INVERSE entre ordres.
- EMD appariée déclarée avant exécution — NON DÉCLARÉE ⇒ puissance NON PRONONÇABLE ; contrat EN GABARITS ⇒ EXPERIMENT_INVALID.

## Chapitre 8 — état après mission 220 : fil « séparabilité contrainte dure / rejeu »
Structure et fonctionnement : aucun banc nouveau (quota 0) : novelty-check corrigé et sourcé ; confondant de construction dans toute « dose de gel » ; borne de puissance d'un plan factoriel ; trois calculs sur 333.
Propriétés testées et résultats :
- Design « dose de gel 0 / 1/3 / 2/3 × rejeu » — RÉFUTÉ COMME DESIGN (331 : 17/17 ou 0/17) ; 2×2 binaire à n=16 SOUS-PUISSANT PAR CONSTRUCTION.
- Séparabilité contrainte dure / rejeu — NON TRANCHÉE : jamais mesurée à budget compté égal ; mesure d'interaction sans plan factoriel NON DOCUMENTÉE.
- Effet de l'âge / cible des exemples réinjectés — DÉJÀ DOCUMENTÉ (arXiv:2302.08243) ; « tampon équilibré vs déséquilibré à budget mémoire égal » — SENS DÉJÀ ÉTABLI (NeurIPS 2025) ⇒ reste ouverte la TRANSPOSITION.
- Renversement d'ordre conditionné par la capacité — FALSIFIABLE DANS LES DEUX SENS (arXiv:2609.03900v1) ; transfert d'analogie À DÉCLARER COMME TEL.

## Chapitre 9 — banc 340 : trois tâches, trois bras de politique de tampon, capacité fixée (mission 221)
Structure et fonctionnement : expérience 340 (`dev-20261208-215436-978966/sortie`, EXPERIMENT_VALID, 48 enregistrements = 16 graines × 3 bras) ; tanh 6→2, capacité fixée (H=16, K=32, taux 0.8) ; phases A→B puis B→C ; bras `equilibre`, `desequilibre`, `aucun` ; quantité décisionnelle UNIQUE = écart `desequilibre − equilibre` de la MSE sur A après B→C.
Propriétés testées et résultats :
- Question de la mission — NON CONCLUANTE : IC bootstrap 95 % (+0.000166 ; +0.003157) excluant zéro mais du côté DÉSÉQUILIBRÉ ; dispersion 1.787 × ⇒ ni SOUTENUE ni RÉFUTÉE ; lectures « petit effet réel » et « résultat nul » TOUTES DEUX REFUSÉES.
- Bornage d'axe (I2/R268) — axe testé = POLITIQUE DE TAMPON à capacité fixée ; le renversement sourcé porte sur l'axe capacité/rang ⇒ prémisse NON TESTABLE ici.
- Budget apparié (I4) — SATISFAIT À 0 % mais NON DISCRIMINANT (`n_exemples_reinjectes` 3200/3200/0) : égalité ATTENDUE PAR CONSTRUCTION ; appariement graine (I5) SATISFAIT ; colonne `bras` DÉCORATIVE.
- `mse_A_apres_A` égale entre bras — ATTENDUE PAR CONSTRUCTION ⇒ diagnostic « absence d'exécution séparée » RETIRÉ ; `EXPERIMENT_VALID` comme garantie RÉFUTÉ comme suffisance.
- Constat secondaire hors I6 — déséquilibre PIRE sur B (+0.007260, 0/16), marginalement meilleur sur C (−0.000318, 11/16).
- Portée des IC bootstrap de 340 (231) — FAIT conservé (corr 0.9997) ; LECTURE « l'IC étroit garantit robustesse/généralisation » ÉCARTÉE ; nom du critère d'I6 de 221 NON TRANCHÉ SUR PIÈCES — le VERDICT n'est pas contesté, seule son étiquette l'est.
- Ordre éq < dés < aucun, positif 16/16 sur `mse_A_apres_B` — FAIT ÉTABLI, NON ATTRIBUABLE à un mécanisme (231) : `composition_effective` 0.5 / ≈0.80 / 0.0, trois régimes d'entraînement différents, travail de gradient non contrôlé.
- Attribution des trois INVALID (337, 338, 339) (231) — RÉFUTÉE comme imputable au gate ou au nommage : cause = DÉFAUT D'ÉCRITURE des métriques de MSE par le banc ; 340 VALID atteste que la correction a porté sur l'écriture.

## Chapitre 10 — bancs 341, 342, 343 : mesure conjointe, appariement de budget, β et position
Structure et fonctionnement : 341 (`dev-20261208-222053-600855/sortie`, VALID, 32 enregistrements = 16 graines × 2 bras, trois tâches à pas SGD égaux, `pas_par_phase = 50`) ; 342 (`dev-20261209-080739-838133/sortie`, VALID, 96 enregistrements = 32 graines × 3 bras, même famille, `beta` et `lr` = 0.05) ; 343 (`dev-20261209-090555-571803/sortie`, 224 enregistrements = 7 cellules × 32 graines, fenêtre lue 60/224, `beta_rejeu` ∈ {0.0, 0.05} et position des exemples réinjectés).
Propriétés testées et résultats :
- 341, question de la mission — NON CONCLUANTE : d_ret satisfait les trois conditions, d_acq échoue sur la dispersion.
- 341, d_ret — SIGNAL POSITIF CERTIFIÉ : 0.3507, IC [0.2796 ; 0.4296], 16/16, sd 0.1611, dispersion 0.459.
- 341, d_acq — NON CONCLUANT : 0.0913, IC [0.0502 ; 0.1373], 14/16, sd 0.0932, dispersion 1.022 > 0.5 ⇒ critère ÉCHOUÉ ; critère de réfutation d'I9 NON REMPLI (deux moyennes positives).
- 341, contrôle no-op — VALIDÉ : `mse_C_pas1` et `mse_A_apres_A` identiques entre bras (écart max 0.0, 16/16) ; appariement graine (I10) VALIDÉ (32 lignes, `seed` 100 %).
- 341, échec de dispersion — ROBUSTE À L'ÉCHELLE : 1.022 brut, 1.042 relatif, 0.959 log (R269) ; confondant déclaré (I8) PUBLIÉ, NON CONTRÔLÉ (`n_exemples_vus` 200 vs 150) ; « I9 structurellement infranchissable » RÉFUTÉ (seuil franchi dès |m| ≥ 0.1864) ; portée « non tranché sur ce montage », « NON TRANCHABLE SUR P=17 » ÉCARTÉE comme surpromesse.
- 341, reste ouvert — (a) bruit d'estimation vs variabilité graine ; (b) bras à lot apparié : NON TESTÉ ; (c) évaluation à chaque pas : NON TESTÉE.
- 342, compteurs de budget — DÉSAPPARIEMENT STRUCTUREL : `n_pas_gradient_total` 200/150/150 ; `n_exemples_totaux_vus` 200/150/150 ; `n_pas_tache_courante` 150/100/150 ; `n_exemples_reinjectes` 50/50/0 ; constant sur 32/32 graines.
- 342, contraste `rejeu_apparie − rejeu` — CONFONDU : −0.2198 (sd 0.3208), 25+/7−, avec 50 pas de gradient de moins (−50.0000, sd 0.0000) ⇒ n'étaye ni un effet d'appariement ni un effet de position.
- 342, contraste `rejeu − sans_rejeu` — NON INTERPRÉTABLE comme réplication de 341 : −0.1542 (sd 0.3555, dispersion 2.305, 10+/22−) contre +0.3507 ; contrôle no-op VALIDÉ (écart 0.0).
- 342, sous-puissance — ÉTABLIE : dispersion 1.459 × la magnitude ⇒ fixer a priori 32 graines (proposition 227) ; 341 sous contrôle de β NON ÉTABLI comme acquis robuste (`beta_effectif` {0.05}/{0.0}).
- 343, égalité du travail d'apprentissage — RÉFUTÉE (R276) : `n_pas_gradient_total` = 200.000000 partout, mais `beta_effectif` = 0.050000 sur les lignes `beta_rejeu=0.0` ⇒ le bras β=0 compte des pas à gradient annulé.
- 343, localisation du mécanisme par écart inter-bras — RÉFUTÉE (R277) : même ordre de phases dans tous les bras ⇒ écart CUMULATIF ; fil rejeu / β / position CLOS sur fait lu ; dispersions 1.058 / 1.381 / 2.306 RAPPORTÉES et NON RECERTIFIÉES ; P1 = NON_CONCLUANTE, LIVRABLE_OK, 1.4965 USD.

## Chapitre 11 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Couverture des preuves 218→221 — 88 à 89 expériences valides NON relues ni écartées ; `couverture_preuves` = N_A ; STATUTS PÉRIMÉS récurrents ; novelty-check de la 220 CORRIGÉ ET SOURCÉ, TROU : aucune source sur une mesure d'interaction SANS plan factoriel.
- Couverture des preuves en 223 et 226 — AUCUNE expérience valide relue ; 90 expériences valides NON relues ni écartées (66 à 340) ; en 226, idem plus 342 relue.
- Limites de gouvernance des 221/223/224/226/228 — modèle canonique en MODE DÉGRADÉ en 221/223/224 ; CANONICAL_MODEL_INVALID au démarrage en 223 ; le Model Guardian est déterministe et conservateur.
- Novelty-check de la 223 — UNE ressource [CLAIM_SUPPORTE] : arXiv:2508.01908 ⇒ « rejeu = plus de calcul par pas » DOCUMENTÉ.
- FINAL_GATE de la 226 — LIVRABLE_HOLD sur `inference_validation` seul ; onze autres contrôles PASS ; P1 = SOUTENUE ; faiblesse documentaire NOTÉE PAR L'ARBITRE, CORRIGÉE EN 228.
- Couverture des preuves en 228 — AUCUNE expérience valide relue ; 330, 333, 335, 343 relues ; 88 expériences valides NON relues ni écartées (66 à 342) ; STATUT PÉRIMÉ sur 342 ; LIVRABLE_HOLD (`inference_validation`), DRIFT_NONE, P1 = NON-CONCLUANTE.
- Couverture des preuves en 231 — AUCUNE expérience valide relue ; 94 expériences valides NON relues ni écartées (66 à 344) ; STATUTS PÉRIMÉS relevés 23 fois (270, 271, 330, 333, 340, 342).
- Fiabilité de l'inventaire expérimental (231) — RÉFUTÉE comme preuve de présence : `inventaire_experiences` liste le PROTOCOLE DÉCLARÉ, non le fichier écrit (339) ; symétriquement, un outil qui échoue n'est pas une preuve d'absence. AMPLEUR NON MESURÉE.
- Fermeture du chantier 201 (231) — QUESTION OUVERTE : clôture sans contrôle sur l'écriture effective des métriques ? Preuve manquante.

## Chapitre 12 — bilan des missions 228 et 231 (désignation sans livrable ; méta-évaluation de l'étape)
Structure et fonctionnement : deux missions à quota 0 sans banc — la 228 (désignation pure, treize décisions P1, 18 recherches web) et la 231 (méta-évaluation contradictoire de l'étape close, trois phases, aucun code modifié).
Propriétés testées et résultats :
- Proposition 229 écrite et autonome (228) — NON PRODUITE ⇒ livrable principal NON LIVRÉ ; lacune de tour signalée par l'arbitre, pas une dérive.
- Novelty-check de la 228 — PRODUIT (18 recherches web) ; [CLAIM_SUPPORTE] : arXiv:2505.12512, arXiv:2508.01908, MDPI 2026 equal-byte, ICLR 2025 Budgeted Online CL, CVPR 2026 Smart Replay, arXiv:2609.06986 ComposeCL, ACL 2026 FOREVER, arXiv:2312.03309, PMC12890896, PMC305359, White II ; non probantes : CaRE ICML 2026 [URL_OK], SAGE 2023 [URL_NON_CONFIRMEE].
- « Le gain du rejeu survit-il à un appariement de budget ? » — TRANCHÉ DANS SA FORME GÉNÉRALE ; reste OUVERT : notre régime P=17 / 3 phases / 8 exemples par tâche, la diversité d'exemples distincts, la localisation du coût.
- Design d'une 229 KV × rejeu — NON RECEVABLE en l'état : il faudrait le code intégral de 335 et une dispersion attendue CALCULÉE dans ce régime (R274) ; une réserve écrite dans le rapport ne protège rien (R268).
- Décision P1 de la 231 — NON RENDUE au format canonique ⇒ `factual_validation` et `decision_scientifique` en HOLD, LIVRABLE_HOLD.
- Objectif de l'étape (N compositions TRANCHÉES) — NON ATTEINT : 0 composition tranchée sur 3 questions ; clôture_strategique (décision opérateur du 09/12/2026), 94 EXPERIMENT_VALID au registre ; « la réorientation vers l'étape 3 est la suite naturelle d'un acquis mesuré » RÉFUTÉ (DÉCISION DE RÉALLOCATION sur échec de rendement).
- Contradiction invoquée entre inventaire et fichier sur 339 (O-D33) — RÉFUTÉE : `lire_resultats(339)` ne contient aucune MSE ; « faux négatif du gate sur 339 » (O-C24, lecture ii) RETIRÉE.
- « Les trois colonnes répliquent les lignes » — FAUSSE dans son mécanisme : graine 0 → 0.204557 / 0.207573 / 0.218986, triplet identique recopié sur trois lignes ; formulation RETIRÉE (le n gonflé ×3 subsiste).
- `aucun − equilibre` sur `mse_A_apres_B`, positif 16/16 (min graine 12 : +0.00373 ; max graine 9 : +0.02548) — FAIT EXACT ; PORTÉE CONTESTÉE : trois régimes d'entraînement différents ⇒ effet de régime possible.
- Désaccords CONSERVÉS au dossier (I4) — O-D2 ; O-D5/O-C3. Registre métascientifique (I5) : chaque objection porte un statut et une preuve vérifiable.
- Verdicts — 228 : P1 = NON_CONCLUANTE, LIVRABLE_HOLD (`inference_validation`), DRIFT_NONE, 1.5460 USD ; 231 : P1 SANS DÉCISION, LIVRABLE_HOLD (`factual_validation` + `decision_scientifique`), DRIFT_NONE, 1.8352 USD ; quota 0 aux deux.

## Chapitre 13 — mission 232 : feuille de route de l'étape 3 (quota 0, aucun banc)
Structure et fonctionnement : stratégie pure — quota de développement 0, aucune hypothèse nouvelle, aucune soumission ; trois agents (Concepteur, Critique, Documentaliste) ; sources = dossier méta 231, registre (94 EXPERIMENT_VALID), synthèses vivantes ; support de la feuille = prototype permanent `memoire-test` et son protocole versionné p001 (`lire_prototype`) ; seul artefact expérimental relu = expérience 344 (EXPERIMENT_VALID, 64 enregistrements = 2 bras `rejeu_apparie` / `sans_rejeu` × 32 graines appariées, `dev-20261209-095949-915430/sortie`).
Propriétés testées et résultats :
- Livrable (fonction retenue + design initial + baselines + objectif chiffré + sources) — PRODUIT ; DECISION P1 : SOUTENUE (seize décisions successives, toutes SOUTENUE, la dernière rendue par la Critique).
- Protocole p001 de `memoire-test` — LU : quatre métriques avec direction et seuil_rel (acquisition max 0.02 ; retention max 0.02 ; generalisation max 0.02 ; cout min 0.1), seeds [0,1,2], hash_runner e4fb211cee5ebe04, promotion PARETO ; n_taches=3, motifs_par_tache=4, bruit_bits=2, pas_par_tache=3.
- « L'objectif doit être formulé sur au moins deux axes antagonistes simultanément » — VALIDÉ : les quatre métriques de p001 couvrent des axes distincts et de directions opposées ⇒ l'objectif se formule sans invention.
- « La feuille doit inclure un protocole dont la puissance est calculée avant exécution » — RÉFUTÉ : p001 est l'objet qualifié, sa promotion est une règle mécanique (seuils + pareto) et il ne contient aucune dispersion à pré-enregistrer (aucun contraste entre bras) ; sur 344 la dispersion attendue est calculée APRÈS coup par `calculer_contraste` (sd1²+sd2²−2·corr·sd1·sd2), conformément à R273/R274.
- « `retention` doit être déclarée comme mesure absolue ou de type BWT » — VALIDÉ : p001 définit retention comme « précision moyenne sur les tâches antérieures (motifs bruités) », mesure ABSOLUE ; usage historique du labo absolu (335/341) mais non écrit dans un protocole versionné ⇒ déclaration formelle exigée.
- « Le runner ne peut distinguer déjà appris / nouveau faute de marqueur de phase » — RÉFUTÉ : p001 sépare par une graine de bruit de test distincte (generalisation) et par le découpage en tâches déclaré dans le protocole ; PROTOTYPE.md : « le runner est la SEULE source de vérité de l'évaluation ». Reste exigible pour p002 : ÉCRIRE le découpage (ordre des tâches, graine de test distincte, preuve d'absence de fuite).
- « La feuille doit porter ses exigences au niveau INSTRUMENT (métriques d'artefact nommées dans le contrat p002) » — VALIDÉ : le contrat ne vérifie que la présence des phases et des métriques, pas l'identité du facteur (dossier méta 231 rubrique (e)) ; 344 fournit le contre-exemple exécuté (`n_pas_qui_modifient_W` = `n_pas_comptes` = 200 sur 64 enregistrements) ; R268 : seul le texte du contrat protège.
- « Deux métriques distinctes sont nécessaires : `retention_ecart` (MSE après C − MSE après A) et `retention_ratio` à la référence nulle » — VALIDÉ : sur 344 aucune métrique de référence nulle n'est publiée ; écart par graine +33.564 [27.306 ; 39.749] (rejeu, 32/32) et +35.648 [28.780 ; 42.105] (sans rejeu, 32/32) ; contraste apparié des écarts −2.084, 32/32 négatifs, IC [−2.221 ; −1.954] ; ratio à la référence nulle ≈ 1.98–2.10 ⇒ les deux bras prédisent ~2× pire que zéro sur A.
- « Sans clause d'identification, les versions successives mesureront un déplacement de seuils sur un facteur non identifié » — PRÉMISSE CORROBORÉE, PORTÉE CONTESTÉE (inférence laissée OUVERTE au gate) : sur 344, `mse_A_apres_A` et `mse_C_pas1` BIT-IDENTIQUES entre bras (différence 0.00000, 0/32 non nulles) tandis que `retention_A_apres_3` diffère de −2.08371 et `mse_acquisition_courante_apres_3` de +0.20937 ⇒ le contraste ne localise aucun mécanisme de rétention.
- Statut du gate de la 232 — LIVRABLE_HOLD sur `inference_validation` seul (inf-8-Critique-1 non résolue) ; onze autres contrôles PASS ; `drift` DRIFT_NONE ; P1 = SOUTENUE ; quota de développement 0 ; aucun incident ; 1.5390 USD (153 appels modèles, 9 recherches web).
