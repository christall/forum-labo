# SYNTHESE-TECHNIQUE — état après mission 223 (banc 341 : trois tâches A→B→C, deux bras rejeu/sans_rejeu ; P1 = NON_CONCLUANTE ; LIVRABLE_OK)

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
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Couche LIF isolée — VALIDÉ (archives).
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs historiques recherche-ia

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)
Structure et fonctionnement : bancs historiques de la série recherche-ia (grilles factorielles, témoins).
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (décision 272).
- Fil audit contrat↔metrics.json — CLOS (284/286/287/289 VALID ; 285/288 INVALID).
- Fil granularité (139/146/147) — CLOS faute d'expérience valide.

## Chapitre 5 — composition rejeu contingent × importance paramétrique (SI), P=17
Structure et fonctionnement : réseau tanh 6→2→1 (P=17), MSE, SGD manuel lr=0.05, phase A = 200 pas, ancrage des poids si si=1, phase B avec rejeu contingent et pénalité SI, puis phase neutre de mesure ; grille 2×2 × 16 graines.
Propriétés testées et résultats :
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires VIVANTES ; budgets d'état VIVANTS (si 17/0, rejeu 56/0). I_s recalculée en 327 — MORTE ; témoin 'figee' NON EXÉCUTÉ ; 328 INVALIDE_METHODOLOGIQUEMENT ; point de calcul LOCALISÉ (197) ; I_s_corrige IDENTIQUE à I_s.
- Interaction rejeu × SI en rétention (329, 198) — ESTIMÉE : +0.3876, 16/16 ; en acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime. Effets principaux (206) : si|new_mse +0.2317 (16/16) ; rejeu|old_mse_brut −0.4615 (16/16). Signe de `si` : CHANGE avec le régime (+0.323704 / −0.063862).
- Décomposition de I_s sur 329 (210) — I_s = B − A EXACTEMENT ; A = −0.3237 (16/16, IC (−0.4238 ; −0.2311)) ; B = +0.0639 (14/16) ; corr(I,A) = −0.970.
- Effet simple du SI sans rejeu sur 334 (211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16, p 0.0768 ; avec rejeu +0.00074 NON SIGNIFICATIF. Réplication de 329 par 334 — NON (facteur ~1.8 sur old(0,0), cause NON EXPLIQUÉE). Non-réécriture des dérivées de 334 — SATISFAIT.
- Clôture du fil rejeu×SI (199) — NON MESURÉE au sens strict ; fil CLOS ; pseudo-IC « de main » INVALIDE_METHODOLOGIQUEMENT ; fil SI CLOS comme NON TRANCHABLE sur P=17 ; aucune quatrième passe.

## Chapitre 6 — composition KV × rejeu (325, 326, 330, puis 333)
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID), table gelée en P2 ; 330 (201) INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; I_s_fusion et I_s_brut MORTES ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 (209) — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ AUCUN SIGNE PUBLIÉ. Décomposition (220) : kv|rejeu=0 = −0.00164, IC (−0.0114 ; 0.0079) ; kv|rejeu=1 = −0.01205, IC (−0.0302 ; 0.0054) ; corr(I_kr, A) = +0.661. Précision par CORRÉLATION (0.9668) ⇒ borne |I_kr| ≲ 0.05 (R225).
- Défauts de contrat de 333 — clé d'agrégation sans `temoin` UNIQUE ; `table_zeros` NON INTERPRÉTABLE ; `I_kr` ABSENTE du code exécuté ; rétention mesurée sur le réseau nu. Composition KV × rejeu après 213 — OUVERTE ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, VALID, 16 graines, témoins 'principal' et 'figee').
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203) — ONZE clés, 128/128 (R213).
- Formule de diff_simple (203) — ÉTABLIE : old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ ; dérivée d'interaction publiée sous son nom propre (DEUX FORMULES sous un même nom).
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul NON REPRODUCTIBLE graine 8 (202) ; écart identique AU BIT PRÈS (211) ⇒ INVALIDE au sens d'I4. Critère « étendue inter-cellules non nulle » RÉFUTÉ (198) ; critère correct = identité par graine + variance inter-graines.
- Convention de signe des dérivées de 329 (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000). Colonne `max_abs_ecart_temoin_principal` de 334 (211) — INVALIDE comme dérivée : constante à 0.0 sur 16/16 graines.

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, exécuté en 201 sous contrat 10 points.
Propriétés testées et résultats :
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) ; EXPERIMENT_VALID au REGISTRE (incohérence de vocabulaire).
- Témoin déclaré et exécuté (I5) — NON SATISFAIT. Facteur kv — NON IDENTIFIÉ (append de slots ; trois mécanismes confondus) ; primaires VIVANTES ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ. Conclusion autorisée — AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10).

## Chapitre 9 — masque informé vs masque aléatoire apparié, puis masque × rejeu (expérience 331, mission 205)
Structure et fonctionnement : banc tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17, 16 graines appariées.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI : CONTESTÉ (204). Facteur masque comme mécanisme de rétention — RÉFUTÉ (206) : GEL TOTAL (17/17 paramètres, R220).
- « Masque informé sans avantage » — ARTEFACT DE CONSTRUCTION : informe ≡ aleatoire (écart max 0.0, 32/32 paires). Facteur rejeu sous masque — INERTE ; interaction NULLE PAR CONSTRUCTION.
- Décompte des paramètres (211) — budget_isolation_params = 17.0 (aleatoire) contre 0.0 (aucun) ; AUCUN bras de gel PARTIEL ⇒ le gel partiel n'a AUCUNE dose mesurée (218).

## Chapitre 10 — terme de perturbation sur les poids, isolé du shrink, à dose contrôlée (mission 207, expérience 332)
Structure et fonctionnement : banc P=17, facteur unique σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, rejeu FIXÉ, 16 graines.
Propriétés testées et résultats :
- Contrôle no-op (I3) — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Classement I6 — BRANCHE (iii) « vivant mais signe non certifié » ; AUCUN SIGNE PUBLIÉ. Effet non nul mais hétérogène — VALIDÉ : |e|/old₀ = 0.0188 puis 0.0752.
- Proportionnalité en σ — ÉTABLIE EN POPULATION (R²=0.99955) ; NON exacte par graine. corr(old₀,new₀)=+0.651 : RÉFUTE l'anticorrélation.

## Chapitre 11 — position dans la séquence vs âge (repris sous la forme du banc 335)
Structure et fonctionnement : banc désigné en 208 ; TROIS tâches, ordres appariés A→B→C contre C→B→A, budget de rejeu RARE fixe ; repris en 213 sous la forme du banc 335 (chap. 14).
Propriétés testées et résultats :
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; séparation position vs similarité NON RÉALISÉE ⇒ à DÉCLARER.
- « La position agit-elle ? » comme question de SENS — DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de proposer ce fil sur le SENS. Régime « tampon de rejeu rare » — JUSTIFIÉ par la littérature ; NON TESTÉ.
- Effet d'ordre et identité de la tâche de départ (218) — inférence de design RETIRÉE faute de prémisse vérifiée par outil : choix OUVERT, pas un fait.

## Chapitre 12 — banc 333 : composition KV × rejeu sous contrat 10 points (mission 209)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, deux phases (A puis B) sur le même réseau P=17, phase neutre de mesure ; 80 lignes par graine.
Propriétés testées et résultats :
- Hypothèse d'interaction KV × rejeu sur la rétention de A — TESTÉE ; primaires publiées.
- I_kr — +0.0104, sd 0.0479, 10/16 positives, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE, AUCUN SIGNE PUBLIÉ (I5, I8).
- Motif « puissance » — ÉCARTÉ comme cause unique (corr=0.9668) ; contrôles (i) SATISFAIT, (ii) 0.0 cellule / 0.2045 graine. Défauts (c) et (d) — `I_kr` absente du code exécuté ; rétention mesurée sur le réseau nu.

## Chapitre 13 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Couverture des preuves 218/219/220/221 — 88 à 89 expériences valides NON relues ni écartées ; `couverture_preuves` = N_A ; STATUTS PÉRIMÉS récurrents (incohérence de vocabulaire, sans effet scientifique). FINAL_GATE 218 = LIVRABLE_HOLD (`inference_validation`) ; 219, 220, 221 = LIVRABLE_OK/LIVRABLE_HOLD ; verdicts P1 : 219 INVALIDE_METHODOLOGIQUEMENT, 220 SOUTENUE, 221 NON_CONCLUANTE.
- Novelty-check de la 220 — CORRIGÉ ET SOURCÉ (deux claims du tour 1 DÉFORMÉS, infirmés par lecture des abstracts) ; TROU : aucune source sur une mesure d'interaction SANS plan factoriel ; CASRAI [URL_OK] et NBER w26562 [URL non confirmée] restent des PISTES.
- Couverture des preuves en 223 — AUCUNE expérience valide relue par le laboratoire (`couverture_preuves` = N_A, mission dispensée) ; 90 expériences valides listées NON relues ni écartées (66 à 340) ; seuls 341 et ses 32 enregistrements par graine recalculés.
- FINAL_GATE de la 223 — LIVRABLE_OK sur les douze contrôles ; `mission_conflict` PASS (MISSION_CONFLICT au démarrage — « plasticité » dans la question canonique — résolu par ANGLE_CHANGE_ACCEPTED) ; `canonical_model` PASS en source « degrade » (acteurs_bruit retirés : AVANT, DE, DU, ET, IC, LA, MSE, NE, NON) ; `drift` DRIFT_NONE ; `inference_validation` PASS ; `claims_experimentales` PASS.
- Verdict de la session 223 — P1 = NON_CONCLUANTE (24 décisions successives) ; DRIFT_NONE ; aucun incident ; 1.3176 USD (149 appels modèles, 3 recherches web) ; UNE soumission de développement (exp. 341), aucune correction technique.
- Limites de gouvernance des 221/223 — modèle canonique en MODE DÉGRADÉ : garde moins puissant, pas d'invariants formels ; CANONICAL_MODEL_INVALID au démarrage (acteurs_bruit de parsing) ; le Model Guardian est déterministe et conservateur ⇒ des violations subtiles peuvent lui échapper.
- Novelty-check de la 223 — UNE ressource [CLAIM_SUPPORTE] : arXiv:2508.01908, qui documente que le bénéfice du rejeu croît avec le calcul alloué (« More Compute, More Benefits ») ⇒ le confondant « rejeu = plus de calcul par pas » est DOCUMENTÉ dans la littérature.

## Chapitre 14 — banc 335 : trois tâches, deux ordres appariés, rejeu RARE (mission 213, relu en 218 et 219)
Structure et fonctionnement : expérience 335 (EXPERIMENT_VALID, 32 cellules : 2 ordres × 2 régimes de rejeu × 8 graines) ; ORDRE_POSITIONS = fixe [A,B,C] / permute [C,B,A] ; `mesurer_retention` prend `seq[0]` et n'est appelée qu'une fois, après la dernière phase.
Propriétés testées et résultats :
- Identité de tâche entre ordres des clés `retention_pos*` — RÉFUTÉE (219, R251/R254).
- Budget d'état apparié de 335 — RÉFUTÉ (219) : `n_pas_effectues` = 600 sur 32/32 mais `n_rejeu_effectues` = 0 vs 32–42 ⇒ écart CONFONDU avec un budget supérieur.
- Graine publiée par enregistrement (I8) — NON SATISFAIT : `seed` vide sur 32/32. `retention_pos3` — 0 exactement sur 32/32 (récence structurelle) ; pos1/pos2 = 0.46–1.23.
- Statut — EXPERIMENT_VALID au registre ; aucun chiffre de 335 ne porte un verdict de mécanisme.

## Chapitre 15 — banc 336/337 : composition rejeu + projection dure, budget substitué et ordres permutés (mission 219)
Structure et fonctionnement : expérience 337 (64 enregistrements primaires) : 2 compositions × 2 ordres × 16 graines appariées ; compteurs dans des clés suffixées par le nom du bras ; projection dure active à chaque pas. Statut registre : EXPERIMENT_INVALID.
Propriétés testées et résultats :
- Attestabilité du budget substitué (I6) — PRODUITE DANS LE FICHIER, NON CERTIFIÉE. Lecture intra-ligne des compteurs — RÉFUTÉE (R261/R265/R256) : chaque ligne ne porte que les clés de SON bras.
- Dose de projection (I7) — ACTIVE, jamais nulle (0/64) ; NON APPARIÉE entre compositions (≈2.65× / 1.75×). Quantité de I3 — NON PRODUITE (R262/R257).
- Écart substitue − slot sur tâches non-dernières — fixe −0.3141, IC (−0.6549 ; 0.0748), 4/16 ; permute +0.2105, IC (−0.1127 ; 0.5977), 8/16 : le SIGNE S'INVERSE entre ordres. Sur le terme commun A seul — fixe −0.603 ; permute +0.2271. Effet d'ordre sur la phase 1 — INERTE (R264).
- EMD appariée déclarée avant exécution (I9) — NON DÉCLARÉE ⇒ puissance NON PRONONÇABLE. Contrat EN GABARITS ⇒ EXPERIMENT_INVALID ; aucun chiffre citable. `instrument_echec=False` — AUTO-DÉCLARÉ (R267). Conclusion autorisée — AUCUNE sur le mécanisme (I11).
- Verdict de la session 219 — P1 = INVALIDE_METHODOLOGIQUEMENT ; LIVRABLE_OK ; 2.2095 USD.

## Chapitre 16 — état après mission 220 : fil « séparabilité contrainte dure / rejeu »
Structure et fonctionnement : aucun banc nouveau (quota 0) : (a) novelty-check corrigé et sourcé ; (b) confondant de construction dans toute « dose de gel » ; (c) borne de puissance d'un plan factoriel (facteur ~4) ; (d) trois calculs sur 333 ; (e) réorientation de la proposition 221.
Propriétés testées et résultats :
- Design « dose de gel 0 / 1/3 / 2/3 × rejeu » — RÉFUTÉ COMME DESIGN (confondant de construction ; 331 : 17/17 ou 0/17). Design 2×2 binaire à n=16 — SOUS-PUISSANT PAR CONSTRUCTION (facteur ~4).
- Séparabilité contrainte dure / rejeu — NON TRANCHÉE : complémentarité affirmée au PRINCIPE (PMC7426273), jamais à budget compté égal. Mesure d'interaction sans plan factoriel — NON DOCUMENTÉE. Fil du banc P=17 (rejeu × contrainte dure) — CLOS sur le design factoriel ; cinquième passe exclue par I2.
- Effet de l'âge / de la cible des exemples réinjectés — DÉJÀ DOCUMENTÉ (arXiv:2302.08243) ⇒ I2 interdit de proposer ce fil sur le SENS. « Tampon équilibré vs déséquilibré à budget mémoire égal » — SENS DÉJÀ ÉTABLI (NeurIPS 2025) ⇒ reste ouvert la TRANSPOSITION à notre montage.
- Renversement d'ordre conditionné par la capacité — LÉGITIME ET FALSIFIABLE DANS LES DEUX SENS : arXiv:2609.03900v1 (rank-8 vs rank-72, Llama-3.2-1B / Qwen2.5-1.5B, 3 graines). Transfert d'analogie de la proposition 221 — À DÉCLARER COMME TEL : la source porte sur l'axe capacité/rang d'adaptateur, la 221 sur `politique_tampon` à capacité fixée.
- Verdict de la session 220 — P1 = SOUTENUE ; LIVRABLE_HOLD ; quota 0 ; aucune expérience nouvelle.

## Chapitre 17 — banc 340 : trois tâches, trois bras de politique de tampon, capacité fixée (mission 221)
Structure et fonctionnement : expérience 340 (`dev-20261208-215436-978966/sortie`, EXPERIMENT_VALID, 48 enregistrements = 16 graines × 3 bras). Réseau tanh 6→2, capacité fixée (H=16, K=32, taux 0.8). Phases A→B puis B→C. Bras `politique_tampon` : `equilibre`, `desequilibre` (composition effective 0.791–0.806), `aucun` (témoin de construction). Quantité décisionnelle UNIQUE (I6) : écart `desequilibre − equilibre` de la MSE sur A mesurée APRÈS la phase B→C.
Propriétés testées et résultats :
- Question de la mission — NON CONCLUANTE : IC bootstrap 95 % excluant zéro (+0.000166 ; +0.003157) mais du côté DÉSÉQUILIBRÉ ; dispersion 1.787 × ≫ 0.5 × ⇒ ni SOUTENUE ni RÉFUTÉE (I6). Le critère de dispersion est le SEUL à imposer NON_CONCLUANTE malgré un IC excluant zéro.
- Lecture « petit effet réel ⇒ renversement suggéré » et lecture « résultat nul » — TOUTES DEUX REFUSÉES ; promotion en « renversement » REFUSÉE.
- Bornage d'axe (I2/R268) — axe testé = POLITIQUE DE TAMPON à capacité fixée ; le renversement sourcé porte sur l'axe capacité/rang ⇒ prémisse NON TESTABLE ici ; un résultat nul serait un résultat sur un axe NEUF.
- Budget apparié (I4) — SATISFAIT À 0 % D'ÉCART mais NON DISCRIMINANT : `n_exemples_reinjectes` = 3200/3200/0 et `n_pas_sgd_effectues` égaux ; égalité ATTENDUE PAR CONSTRUCTION (famille R267). Mécanisme exact (`k_rejeu × n_pas`) NON CERTIFIÉ.
- Appariement graine à graine (I5) — SATISFAIT : `seed` non vide sur 48/48, graines 0..15 dans les trois bras. Colonne `bras` — DÉCORATIVE : les trois lignes de bras sont des copies ⇒ tout filtrage par `bras` mélangerait les trois runs (R261/R265) ; défaut de FORME, sans effet sur les chiffres.
- Égalité de `mse_A_apres_A` entre bras — ATTENDUE PAR CONSTRUCTION ⇒ diagnostic « absence d'exécution séparée » RETIRÉ ; les trois bras sont bien exécutés séparément. `EXPERIMENT_VALID` comme garantie — RÉFUTÉ comme suffisance : il atteste contrat↔code, ni l'activation du facteur, ni la lisibilité par l'axe d'enregistrement, ni la discrimination des compteurs.
- Constat secondaire hors I6 — déséquilibre PIRE sur B (+0.007260, 0/16) et marginalement meilleur sur C (−0.000318, 11/16). Validité externe NON ÉTABLIE ; les quatre calculs convergents ne sont PAS quatre validations indépendantes.
- Verdict de la session 221 — P1 = NON_CONCLUANTE ; LIVRABLE_OK ; 1.8821 USD ; quota 1 soumission (exp. 340).

## Chapitre 18 — banc 341 : trois tâches A→B→C, deux bras `rejeu` / `sans_rejeu`, mesure conjointe rétention / acquisition (mission 223)
Structure et fonctionnement : expérience 341 (`experiences_labo/dev-20261208-222053-600855/sortie`, EXPERIMENT_VALID, SHA256 du manifeste 68b0cf9fa73a47f4baaedd51ce2b823cd6879f3c641cf1cf302e903a8cd11edf), 32 enregistrements = 16 graines appariées (0..15) × 2 bras. Trois tâches A→B→C à pas SGD égaux entre bras ; phase C de longueur constante (`pas_par_phase = 50` sur les 32 lignes). Clés non suffixées par bras (I5) : `mse_A_apres_A`, `mse_A_apres_C`, `mse_C_pas1`, `mse_C_final`, `n_pas_sgd_effectues`, `n_exemples_vus`, `n_exemples_reinjectes`. `mse_C_pas1` mesurée UNE SEULE FOIS sur le réseau sorti de B, avant tout pas sur C (I6). Contrastes inter-bras de quantités intra-bras, graines appariées (I7) : d_ret = [mse_A_apres_C − mse_A_apres_A]_sans_rejeu − [idem]_rejeu ; d_acq = [mse_C_pas1 − mse_C_final]_sans_rejeu − [idem]_rejeu.
Propriétés testées et résultats :
- Question de la mission (compromis mesurable, signe homogène, dispersion ≤ 0,5 × magnitude) — NON CONCLUANTE : d_ret satisfait les trois conditions, d_acq échoue sur la dispersion ⇒ cas résiduel exact d'I9.
- d_ret (rétention gagnée) — SIGNAL POSITIF CERTIFIÉ : moyenne 0.3507, IC bootstrap 95 % [0.2796 ; 0.4296] EXCLUANT ZÉRO, 16/16 graines positives, sd 0.1611, dispersion/magnitude 0.459 ≤ 0.5.
- d_acq (gain d'acquisition perdu) — NON CONCLUANT : moyenne 0.0913, IC [0.0502 ; 0.1373] excluant zéro, MAIS 14/16 positives (2 inversions : graine 0 = −0.0455, graine 6 = −0.0368), sd 0.0932, dispersion/magnitude 1.022 > 0.5 ⇒ critère de dispersion ÉCHOUÉ.
- Critère de réfutation d'I9 (IC excluant zéro avec signes OPPOSÉS) — NON REMPLI : les deux moyennes sont positives ⇒ ni SOUTENUE ni RÉFUTÉE.
- Contrôle no-op d'I6 (écart inter-bras de `mse_C_pas1`) — VALIDÉ : écart max = 0.0 sur 16/16 graines (de même pour A@A) ⇒ la mesure d'acquisition est bien identique entre bras à graine fixée.
- Appariement graine (I10) — VALIDÉ : 32 lignes, bras `rejeu` / `sans_rejeu` appariés sur les graines 0..15 ; `seed` renseignée sur 100 % des enregistrements.
- Forme du fichier (I5) — CONFORME : toutes les clés exigées présentes en clés NON suffixées, une ligne par (graine × bras) ⇒ le défaut de 340 (mesures uniquement en colonnes suffixées) est corrigé.
- Échec de dispersion de d_acq — ROBUSTE À L'ÉCHELLE : sd/|m| = 1.022 en brut, 1.042 en relatif (moyenne 0.0515, IC [0.0280 ; 0.0783]), 0.959 en log ⇒ aucune transformation monotone n'atteint le seuil 0,5 (piste R269 close sur preuve, pas sur réserve).
- Confondant déclaré (I8) — PUBLIÉ, NON CONTRÔLÉ : `n_exemples_vus` diffère entre bras (200 vs 150) et des mises à jour hors compteur subsistent ⇒ l'effet ne peut être attribué au seul mécanisme de rejeu sans un bras de contrôle à lot apparié (hors périmètre).
- « I9 structurellement infranchissable » — RÉFUTÉ : avec sd = 0.0932, le seuil serait franchi dès |m| ≥ 0.1864 (2× l'effet observé). Ce qui reste vrai : l'appariement retire peu (corr inter-bras 0.897) ⇒ augmenter n ne réduira pas le ratio.
- Cause de l'échec de résolution (longueur de C, taille du réseau) — [HYPOTHESE], NON ÉTABLIE : `pas_par_phase` est constant dans 341 ⇒ aucune relation longueur-de-C / |d_acq| n'est testable depuis l'artefact.
- Portée de la clôture — « non tranché sur ce montage (50 pas/phase, h=8, beta=0.05, 16 graines) » ; la formulation « NON TRANCHABLE SUR P=17 » est ÉCARTÉE comme surpromesse (I12) : 341 ne démontre pas une propriété du substrat.
- Constats annexes non interprétés — `mse_C_final` moyen 0.5936 (rejeu) vs 0.5024 (sans_rejeu) ; MSE d'ordre 0.5–1.8 ; `mse_C_pas1` moyen 1.807.
- Reste ouvert après 223 — (a) bruit d'estimation vs variabilité graine (sous-additivité 0.322 : indice, pas un test) ; (b) un bras de contrôle à lot apparié annulerait-il d_acq ? NON TESTÉ ; (c) évaluation à chaque pas NON TESTÉE ; (d) désaccord non tranché sur la portée de la clôture.
- Verdict de la session 223 — P1 = NON_CONCLUANTE ; LIVRABLE_OK ; 1.3176 USD ; quota 1 soumission (exp. 341) ; aucune correction technique ; fil « mesure conjointe rétention/acquisition » : non tranché sur ce montage, sans quatrième passe (I9).
