# SYNTHESE-TECHNIQUE — état après mission 231 (méta-évaluation contradictoire de l'étape ; quota 0 ; P1 SANS DÉCISION ; LIVRABLE_HOLD)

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

## Chapitre 4 — bancs historiques recherche-ia
Structure et fonctionnement : bancs historiques de la série recherche-ia (grilles factorielles, témoins).
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (décision 272).
- Fil audit contrat↔metrics.json — CLOS (284/286/287/289 VALID ; 285/288 INVALID).
- Fil granularité (139/146/147) — CLOS faute d'expérience valide.

## Chapitre 5 — composition rejeu × importance paramétrique (SI), P=17
Structure et fonctionnement : tanh 6→2→1 (P=17), MSE, SGD lr=0.05, phase A 200 pas, ancrage si si=1, phase B rejeu contingent + pénalité SI, phase neutre de mesure ; 2×2 × 16 graines.
Propriétés testées et résultats :
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires et budgets d'état VIVANTS ; témoin 'figee' NON EXÉCUTÉ ; point de calcul LOCALISÉ (197).
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Décomposition de I_s (210) — I_s = B − A EXACTEMENT ; A = −0.3237 ; B = +0.0639 ; corr(I,A) = −0.970.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16, p 0.0768 ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 6 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID), table gelée en P2 ; 330 (201) INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 (209) — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ AUCUN SIGNE PUBLIÉ ; décomposition (220) : kv|rejeu=0 = −0.00164 ; kv|rejeu=1 = −0.01205 ; corr(I_kr, A) = +0.661 ⇒ borne |I_kr| ≲ 0.05.
- Défauts de contrat de 333 — clé d'agrégation sans `temoin` UNIQUE ; `table_zeros` NON INTERPRÉTABLE ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ ; conclusion autorisée AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes de cellule : I_old = +1.1596 (sd 0.7768, 16/16), I_new = −0.1960 (16/16) ⇒ l'identité « prédiction additive = observé » est un ARTEFACT DE MOYENNE ⇒ « aucune interaction » RÉFUTÉ.
- Effets simples de 330 par graine (228) — rejeu→old = −1.6986, rejeu→new = +0.5413 ⇒ le rejeu paie son gain de rétention en acquisition.
- Code exécuté de 330 (228) — `if kv == 1 and K is not None` (⇒ kv=2 ≡ kv=0) ; `predict` seulement après `_labo.phase('mesure')` ⇒ contraste CUMULATIF (R277).
- Régime « petit » invoqué en 228 — NON VIERGE : c'est le banc certifié 335.
- Statuts des artefacts 270, 271, 330, 333, 340, 342 (231) — les déclarations « invalide » d'agents sont des STATUTS PÉRIMÉS : le registre porte EXPERIMENT_VALID pour les six ; 23 occurrences relevées.

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité
Structure et fonctionnement : expérience 329 (VALID, 16 graines, témoins 'principal' et 'figee'), exécutée en 197.
Propriétés testées et résultats :
- Clés réellement publiées — ONZE clés, 128/128.
- Formule de diff_simple — ÉTABLIE : old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée (constante 0.0).

## Chapitre 8 — masque informé vs masque aléatoire apparié, puis masque × rejeu (exp. 331, mission 205)
Structure et fonctionnement : banc tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17, 16 graines appariées.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque comme mécanisme de rétention RÉFUTÉ (206) : GEL TOTAL 17/17 paramètres (R220).
- « Masque informé sans avantage » — ARTEFACT DE CONSTRUCTION : informe ≡ aleatoire (écart max 0.0, 32/32) ⇒ interaction NULLE PAR CONSTRUCTION.
- Gel partiel — AUCUNE dose mesurée.

## Chapitre 9 — perturbation des poids à dose contrôlée (exp. 332, mission 207)
Structure et fonctionnement : banc P=17, facteur unique σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, rejeu FIXÉ, 16 graines.
Propriétés testées et résultats :
- Contrôle no-op (I3) — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Classement I6 — BRANCHE (iii) « vivant mais signe non certifié » ; AUCUN SIGNE PUBLIÉ ; effet hétérogène (|e|/old₀ = 0.0188 puis 0.0752).
- Proportionnalité en σ — ÉTABLIE EN POPULATION (R²=0.99955), NON exacte par graine.

## Chapitre 10 — position dans la séquence vs âge (repris sous la forme du banc 335)
Structure et fonctionnement : banc désigné en 208 ; TROIS tâches, ordres appariés A→B→C contre C→B→A, rejeu RARE fixe ; repris en 213 sous la forme du banc 335 (chap. 11).
Propriétés testées et résultats :
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; séparation position vs similarité NON RÉALISÉE.
- « La position agit-elle ? » comme question de SENS — DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de proposer ce fil sur le SENS.
- Effet d'ordre et identité de la tâche de départ (218) — inférence de design RETIRÉE.

## Chapitre 11 — banc 335 : trois tâches, deux ordres appariés, rejeu RARE (missions 213, relu 218, 219, 228)
Structure et fonctionnement : expérience 335 (EXPERIMENT_VALID, 32 cellules : 2 ordres × 2 régimes de rejeu × 8 graines) ; `mesurer_retention` prend `seq[0]`, appelée une seule fois après la dernière phase.
Propriétés testées et résultats :
- Identité de tâche entre ordres des clés `retention_pos*` — RÉFUTÉE (219).
- Budget d'état apparié — RÉFUTÉ (219) : `n_pas_effectues` = 600 sur 32/32 mais `n_rejeu_effectues` = 0 vs 32–42.
- Graine publiée (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32.
- Statut — VALID au registre ; aucun chiffre ne porte un verdict de mécanisme ; 335 n'est PAS un régime vierge.

## Chapitre 12 — banc 336/337 : rejeu + projection dure, budget substitué, ordres permutés (mission 219)
Structure et fonctionnement : expérience 337 (64 enregistrements) : 2 compositions × 2 ordres × 16 graines appariées ; compteurs en clés suffixées par bras ; projection dure active à chaque pas. Statut registre : EXPERIMENT_INVALID.
Propriétés testées et résultats :
- Attestabilité du budget substitué — PRODUITE DANS LE FICHIER, NON CERTIFIÉE ; lecture intra-ligne des compteurs RÉFUTÉE.
- Dose de projection — ACTIVE, jamais nulle (0/64) ; NON APPARIÉE entre compositions (≈2.65× / 1.75×).
- Écart substitue − slot — −0.3141 (4/16) ; permute +0.2105 (8/16) : le SIGNE S'INVERSE entre ordres.
- EMD appariée déclarée avant exécution — NON DÉCLARÉE ⇒ puissance NON PRONONÇABLE ; contrat EN GABARITS ⇒ EXPERIMENT_INVALID.

## Chapitre 13 — état après mission 220 : fil « séparabilité contrainte dure / rejeu »
Structure et fonctionnement : aucun banc nouveau (quota 0) : novelty-check corrigé et sourcé ; confondant de construction dans toute « dose de gel » ; borne de puissance d'un plan factoriel ; trois calculs sur 333.
Propriétés testées et résultats :
- Design « dose de gel 0 / 1/3 / 2/3 × rejeu » — RÉFUTÉ COMME DESIGN (331 : 17/17 ou 0/17) ; 2×2 binaire à n=16 SOUS-PUISSANT PAR CONSTRUCTION.
- Séparabilité contrainte dure / rejeu — NON TRANCHÉE : jamais mesurée à budget compté égal ; mesure d'interaction sans plan factoriel NON DOCUMENTÉE.
- Effet de l'âge / cible des exemples réinjectés — DÉJÀ DOCUMENTÉ (arXiv:2302.08243) ; « tampon équilibré vs déséquilibré à budget mémoire égal » — SENS DÉJÀ ÉTABLI (NeurIPS 2025) ⇒ reste ouverte la TRANSPOSITION.
- Renversement d'ordre conditionné par la capacité — FALSIFIABLE DANS LES DEUX SENS (arXiv:2609.03900v1) ; transfert d'analogie À DÉCLARER COMME TEL.

## Chapitre 14 — banc 340 : trois tâches, trois bras de politique de tampon, capacité fixée (mission 221)
Structure et fonctionnement : expérience 340 (`dev-20261208-215436-978966/sortie`, EXPERIMENT_VALID, 48 enregistrements = 16 graines × 3 bras) ; tanh 6→2, capacité fixée (H=16, K=32, taux 0.8) ; phases A→B puis B→C ; bras `equilibre`, `desequilibre`, `aucun` ; quantité décisionnelle UNIQUE = écart `desequilibre − equilibre` de la MSE sur A après B→C.
Propriétés testées et résultats :
- Question de la mission — NON CONCLUANTE : IC bootstrap 95 % (+0.000166 ; +0.003157) excluant zéro mais du côté DÉSÉQUILIBRÉ ; dispersion 1.787 × ⇒ ni SOUTENUE ni RÉFUTÉE.
- Lectures « petit effet réel ⇒ renversement » et « résultat nul » — TOUTES DEUX REFUSÉES.
- Bornage d'axe (I2/R268) — axe testé = POLITIQUE DE TAMPON à capacité fixée ; le renversement sourcé porte sur l'axe capacité/rang ⇒ prémisse NON TESTABLE ici.
- Budget apparié (I4) — SATISFAIT À 0 % mais NON DISCRIMINANT (`n_exemples_reinjectes` 3200/3200/0) : égalité ATTENDUE PAR CONSTRUCTION.
- Appariement graine (I5) — SATISFAIT (`seed` 48/48, graines 0..15) ; colonne `bras` DÉCORATIVE.
- `mse_A_apres_A` égale entre bras — ATTENDUE PAR CONSTRUCTION ⇒ diagnostic « absence d'exécution séparée » RETIRÉ ; `EXPERIMENT_VALID` comme garantie RÉFUTÉ comme suffisance.
- Constat secondaire hors I6 — déséquilibre PIRE sur B (+0.007260, 0/16), marginalement meilleur sur C (−0.000318, 11/16).
- Portée des IC bootstrap de 340 (231) — FAIT conservé (IC étroits, corr 0.9997) ; LECTURE « l'IC étroit garantit robustesse/généralisation » ÉCARTÉE : sur séries couplées à 0.9997 l'IC mesure la reproductibilité du montage, pas une propriété structurelle.
- Nom du critère d'I6 de 221 (231) — NON TRANCHÉ SUR PIÈCES : critère SUPPOSÉ `sd_diff/|effet|` (contrat non lu) ; le VERDICT 221 n'est pas contesté, seule son étiquette l'est.
- Ordre éq < dés < aucun, positif 16/16 sur `mse_A_apres_B` — FAIT ÉTABLI, NON ATTRIBUABLE à un mécanisme (231) : `composition_effective` vaut 0.5 / ≈0.80 / 0.0, trois régimes d'entraînement différents, travail de gradient non contrôlé.
- Attribution des trois INVALID (337, 338, 339) (231) — RÉFUTÉE comme imputable au gate ou au nommage : cause = DÉFAUT D'ÉCRITURE des métriques de MSE par le banc, en amont du nommage ; 340 VALID atteste que la correction a porté sur l'écriture.

## Chapitre 15 — banc 341 : trois tâches A→B→C, deux bras `rejeu` / `sans_rejeu`, mesure conjointe (mission 223)
Structure et fonctionnement : expérience 341 (`dev-20261208-222053-600855/sortie`, EXPERIMENT_VALID), 32 enregistrements = 16 graines × 2 bras ; trois tâches à pas SGD égaux, phase C de longueur constante (`pas_par_phase = 50`) ; clés NON suffixées.
Propriétés testées et résultats :
- Question de la mission — NON CONCLUANTE : d_ret satisfait les trois conditions, d_acq échoue sur la dispersion ⇒ cas résiduel exact d'I9.
- d_ret (rétention gagnée) — SIGNAL POSITIF CERTIFIÉ : 0.3507, IC [0.2796 ; 0.4296], 16/16, sd 0.1611, dispersion 0.459.
- d_acq (acquisition perdue) — NON CONCLUANT : 0.0913, IC [0.0502 ; 0.1373], 14/16, sd 0.0932, dispersion 1.022 > 0.5 ⇒ critère ÉCHOUÉ.
- Critère de réfutation d'I9 (IC excluant zéro, signes OPPOSÉS) — NON REMPLI : les deux moyennes positives.
- Contrôle no-op (I6) — VALIDÉ : `mse_C_pas1` et `mse_A_apres_A` identiques entre bras (écart max 0.0, 16/16).
- Appariement graine (I10) — VALIDÉ : 32 lignes, graines 0..15, `seed` sur 100 %.
- Échec de dispersion — ROBUSTE À L'ÉCHELLE : 1.022 brut, 1.042 relatif, 0.959 log (R269 close sur preuve).
- Confondant déclaré (I8) — PUBLIÉ, NON CONTRÔLÉ : `n_exemples_vus` 200 vs 150.
- « I9 structurellement infranchissable » — RÉFUTÉ : seuil franchi dès |m| ≥ 0.1864 ; appariement peu informatif (corr 0.897).
- Portée de la clôture — « non tranché sur ce montage (50 pas/phase, h=8, beta=0.05, 16 graines) » ; « NON TRANCHABLE SUR P=17 » ÉCARTÉE comme surpromesse.
- Reste ouvert — (a) bruit d'estimation vs variabilité graine ; (b) bras à lot apparié : NON TESTÉ ; (c) évaluation à chaque pas : NON TESTÉE.

## Chapitre 16 — banc 342 : rejeu apparié vs rejeu vs sans rejeu, P=17 (mission 225, relu en 226)
Structure et fonctionnement : expérience 342 (`dev-20261209-080739-838133/sortie`, EXPERIMENT_VALID, 96 enregistrements = 32 graines × 3 bras), même famille que 341 ; `beta` et `lr` = 0.05, `substitution` = 1 partout.
Propriétés testées et résultats :
- Compteurs de budget entre bras — DÉSAPPARIEMENT STRUCTUREL : `n_pas_gradient_total` 200/150/150 ; `n_exemples_totaux_vus` 200/150/150 ; `n_pas_tache_courante` 150/100/150 ; `n_exemples_reinjectes` 50/50/0 ; constant sur 32/32 graines.
- Contraste `rejeu_apparie − rejeu` sur `mse_A_apres_C` — CONFONDU : −0.2198 (sd 0.3208), 25+/7−, avec 50 pas de gradient de moins (−50.0000, sd 0.0000) ⇒ n'étaye ni un effet d'appariement ni un effet de position.
- Contraste `rejeu − sans_rejeu` — NON INTERPRÉTABLE comme réplication de 341 : −0.1542 (sd 0.3555, dispersion 2.305, 10+/22−) contre +0.3507.
- Contrôle no-op — VALIDÉ : `mse_A_apres_A` et `mse_C_pas1` identiques entre bras (écart 0.0).
- Sous-puissance — ÉTABLIE : dispersion 1.459 × la magnitude ⇒ fixer a priori 32 graines (proposition 227).
- Statut de 341 sous contrôle de β — NON ÉTABLI comme acquis robuste : `beta_effectif` {0.05}/{0.0} ⇒ le +0.3507 est DÉPENDANT DU MONTAGE.

## Chapitre 17 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Couverture des preuves 218→221 — 88 à 89 expériences valides NON relues ni écartées ; `couverture_preuves` = N_A ; STATUTS PÉRIMÉS récurrents.
- Novelty-check de la 220 — CORRIGÉ ET SOURCÉ ; TROU : aucune source sur une mesure d'interaction SANS plan factoriel.
- Couverture des preuves en 223 — AUCUNE expérience valide relue ; 90 expériences valides NON relues ni écartées (66 à 340).
- Limites de gouvernance des 221/223/224/226/228 — modèle canonique en MODE DÉGRADÉ en 221/223/224 ; CANONICAL_MODEL_INVALID au démarrage en 223 ; le Model Guardian est déterministe et conservateur.
- Novelty-check de la 223 — UNE ressource [CLAIM_SUPPORTE] : arXiv:2508.01908 ⇒ « rejeu = plus de calcul par pas » DOCUMENTÉ.
- Couverture des preuves en 226 — AUCUNE expérience valide relue ; 90 expériences valides NON relues ni écartées (66 à 340), plus 342 relue.
- FINAL_GATE de la 226 — LIVRABLE_HOLD sur `inference_validation` seul ; onze autres contrôles PASS ; P1 = SOUTENUE.
- Faiblesse de renouvellement documentaire de la 226 — NOTÉE PAR L'ARBITRE ; CORRIGÉE EN 228 (18 recherches web, sources neuves).
- Couverture des preuves en 228 — AUCUNE expérience valide relue (`couverture_preuves` = N_A) ; 330, 333, 335, 343 relues ; 88 expériences valides NON relues ni écartées (66 à 342) ; STATUT PÉRIMÉ sur 342.
- FINAL_GATE de la 228 — LIVRABLE_HOLD sur `inference_validation` seul ; `drift` DRIFT_NONE ; P1 = NON_CONCLUANTE.
- Couverture des preuves en 231 — AUCUNE expérience valide relue (`couverture_preuves` = N_A, mission dispensée) ; 94 expériences valides NON relues ni écartées (66 à 344) ; STATUTS PÉRIMÉS relevés 23 fois (270, 271, 330, 333, 340, 342).
- Fiabilité de l'inventaire expérimental (231) — RÉFUTÉE comme preuve de présence : `inventaire_experiences` liste le PROTOCOLE DÉCLARÉ, non le fichier écrit (339 publié avec des MSE absentes du fichier ; O-C27) ; symétriquement, un outil qui échoue n'est pas une preuve d'absence. AMPLEUR NON TRANCHÉE : nombre d'objections bâties sur l'inventaire sans vérification du fichier — NON MESURÉ.
- Fermeture du chantier 201 (231) — QUESTION OUVERTE : le chantier « discipline d'instrument » a-t-il été déclaré clos SANS contrôle sur l'écriture effective des métriques ? Preuve manquante.
- FINAL_GATE de la 231 — LIVRABLE_HOLD sur DEUX composants : `factual_validation` et `decision_scientifique` — AUCUNE décision P1 rendue au format canonique ; onze autres contrôles PASS ; `drift` DRIFT_NONE ; aucun incident.

## Chapitre 18 — banc 343 : rejeu, β, position (mission 227, relu en 228)
Structure et fonctionnement : expérience 343 (`experiences_labo/dev-20261209-090555-571803/sortie`, 224 enregistrements = 7 cellules × 32 graines, fenêtre lue 60/224) ; facteur `beta_rejeu` ∈ {0.0, 0.05} et position des exemples réinjectés.
Propriétés testées et résultats :
- Égalité du travail d'apprentissage entre bras — RÉFUTÉE (R276) : `n_pas_gradient_total` = 200.000000 partout, mais `beta_effectif` = 0.050000 sur les lignes `beta_rejeu=0.0` ⇒ le bras β=0 compte des pas à gradient annulé.
- Localisation du mécanisme par écart inter-bras — RÉFUTÉE (R277) : même ordre de phases dans tous les bras ⇒ écart CUMULATIF.
- Statut du fil rejeu / β / position — CLOS sur fait lu ; dispersions 1.058 / 1.381 / 2.306 RAPPORTÉES et NON RECERTIFIÉES.
- Verdict de la session 227 — P1 = NON_CONCLUANTE ; LIVRABLE_OK ; 1.4965 USD.

## Chapitre 19 — bilan de la mission 228 : désignation sans livrable
Structure et fonctionnement : mission de désignation pure (quota 0), treize décisions P1 successives, la dernière NON_CONCLUANTE ; aucun banc soumis ; 18 recherches web ; LIVRABLE_HOLD.
Propriétés testées et résultats :
- Proposition 229 écrite et autonome — NON PRODUITE ⇒ livrable principal NON LIVRÉ ; lacune de tour signalée par l'arbitre, pas une dérive.
- Novelty-check sourcé — PRODUIT (18 recherches web) ; [CLAIM_SUPPORTE] : arXiv:2505.12512, arXiv:2508.01908, MDPI 2026 equal-byte, ICLR 2025 Budgeted Online CL, CVPR 2026 Smart Replay, arXiv:2609.06986 ComposeCL, ACL 2026 FOREVER, arXiv:2312.03309, PMC12890896, PMC305359, White II ; non probantes : CaRE ICML 2026 [URL_OK], SAGE 2023 [URL_NON_CONFIRMEE].
- « Le gain du rejeu survit-il à un appariement de budget ? » — TRANCHÉ DANS SA FORME GÉNÉRALE ; reste OUVERT : notre régime P=17 / 3 phases / 8 exemples par tâche, la diversité d'exemples distincts, la localisation du coût.
- Design d'une 229 KV × rejeu — NON RECEVABLE en l'état : il faudrait le code intégral de 335 et une dispersion attendue CALCULÉE dans ce régime (R274) ; une réserve écrite dans le rapport ne protège rien (R268).
- Verdict de la session 228 — P1 = NON_CONCLUANTE ; LIVRABLE_HOLD (`inference_validation`) ; DRIFT_NONE ; 1.5460 USD ; quota 0.

## Chapitre 20 — mission 231 : méta-évaluation contradictoire de l'étape (quota 0, aucun banc)
Structure et fonctionnement : mission de méta-évaluation en trois phases (Évaluateur → Architecte → Évaluateur) portant sur l'étape close par décision stratégique ; aucun banc soumis, aucune hypothèse nouvelle, aucune modification de grille ni de code ; source factuelle = rapport de session et artefacts déjà archivés.
Propriétés testées et résultats :
- Décision P1 au format canonique — NON RENDUE : le gate exige « DECISION P<n> : … » et n'en trouve aucune ⇒ `factual_validation` et `decision_scientifique` en HOLD, LIVRABLE_HOLD ; aucune conclusion sur l'objectif de l'étape ne peut être inscrite comme acquise.
- Objectif de l'étape (N compositions TRANCHÉES) — NON ATTEINT : 0 composition tranchée sur 3 questions ; clôture_strategique (décision opérateur du 09/12/2026), 94 EXPERIMENT_VALID au registre ; une étape close n'est pas une hypothèse tranchée.
- « La réorientation vers l'étape 3 est la suite naturelle d'un acquis mesuré » — RÉFUTÉ : la réorientation est une DÉCISION DE RÉALLOCATION fondée sur un échec de rendement, pas sur un acquis transférable.
- Contradiction invoquée entre inventaire et fichier sur 339 (O-D33) — RÉFUTÉE : `lire_resultats(339)` ne contient aucune MSE ; l'inventaire liste le protocole DÉCLARÉ, pas le fichier écrit ⇒ la contradiction n'existe pas comme fait.
- « Faux négatif du gate sur 339 » (O-C24, lecture ii) — RETIRÉE : le fichier ne porte pas les métriques, le gate n'a rien manqué.
- « Les trois colonnes répliquent les lignes » / « trois colonnes d'un même run » — FAUSSE dans son mécanisme : graine 0 → 0.204557 / 0.207573 / 0.218986, triplet identique recopié sur trois lignes ; formulation RETIRÉE (le fait du n gonflé ×3 subsiste).
- `aucun − equilibre` sur `mse_A_apres_B`, positif 16/16 (min graine 12 : +0.00373 ; max graine 9 : +0.02548) — FAIT EXACT ; PORTÉE CONTESTÉE : trois régimes d'entraînement différents (`composition_effective` 0.5 / ≈0.80 / 0.0), travail de gradient non contrôlé ⇒ « aucun est pire » peut être un effet de régime, pas de politique de tampon (O-D27 requalifiée en constat de montage, non comptée comme objection de fond).
- Portée des IC de 340 (O-C29) — fait conservé, lecture « généralisation » écartée (cf. chap. 14).
- Désaccords CONSERVÉS au dossier (I4) — objections maintenues non tranchées : O-D2 ; O-D5/O-C3.
- Registre métascientifique (I5) — chaque objection du dossier devient une entrée avec statut (OUVERTE, REFUTEE, CONFIRMEE, CORRECTION_PROPOSEE, CORRIGEE_VERIFIEE, ARBITREE, REAPPARUE) ; toute résolution porte une preuve vérifiable.
- Limite déclarée — le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper (l'arbitre finaliseur les couvre en partie).
- Coûts de la session 231 — 182 appels modèles (deepseek), 1 recherche web, 0 échec ; 1.8352 USD ; quota de développement 0.
