# SYNTHESE-TECHNIQUE — état après mission 226 (désignation pure, quota 0 ; P1 = SOUTENUE ; LIVRABLE_HOLD sur `inference_validation`)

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
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires VIVANTES ; budgets d'état VIVANTS (si 17/0, rejeu 56/0) ; témoin 'figee' NON EXÉCUTÉ ; point de calcul LOCALISÉ (197) ; I_s_corrige IDENTIQUE à I_s.
- Interaction rejeu × SI en rétention (329, 198) — ESTIMÉE : +0.3876, 16/16 ; en acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime ; signe de `si` CHANGE avec le régime.
- Décomposition de I_s sur 329 (210) — I_s = B − A EXACTEMENT ; A = −0.3237 (16/16) ; B = +0.0639 (14/16) ; corr(I,A) = −0.970.
- Effet simple du SI sans rejeu sur 334 (211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16, p 0.0768 ; réplication de 329 par 334 NON (facteur ~1.8, cause NON EXPLIQUÉE).
- Clôture du fil rejeu×SI (199) — fil CLOS ; pseudo-IC « de main » INVALIDE_METHODOLOGIQUEMENT ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 6 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID), table gelée en P2 ; 330 (201) INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 (209) — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ AUCUN SIGNE PUBLIÉ ; décomposition (220) : kv|rejeu=0 = −0.00164 ; kv|rejeu=1 = −0.01205 ; corr(I_kr, A) = +0.661 ; précision par CORRÉLATION (0.9668) ⇒ borne |I_kr| ≲ 0.05 (R225).
- Défauts de contrat de 333 — clé d'agrégation sans `temoin` UNIQUE ; `table_zeros` NON INTERPRÉTABLE ; `I_kr` ABSENTE du code exécuté ; rétention mesurée sur le réseau nu ; composition OUVERTE ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ (append de slots, trois mécanismes confondus) ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ ; conclusion autorisée AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10).

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, VALID, 16 graines, témoins 'principal' et 'figee').
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203) — ONZE clés, 128/128 (R213).
- Formule de diff_simple (203) — ÉTABLIE : old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul NON REPRODUCTIBLE graine 8 (202) ; écart identique AU BIT PRÈS (211) ⇒ INVALIDE au sens d'I4 ; critère correct = identité par graine + variance inter-graines.
- Convention de signe des dérivées de 329 (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; colonne `max_abs_ecart_temoin_principal` de 334 (211) INVALIDE comme dérivée : constante à 0.0 sur 16/16 graines.

## Chapitre 8 — masque informé vs masque aléatoire apparié, puis masque × rejeu (expérience 331, mission 205)
Structure et fonctionnement : banc tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17, 16 graines appariées.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI : CONTESTÉ (204) ; facteur masque comme mécanisme de rétention RÉFUTÉ (206) : GEL TOTAL (17/17 paramètres, R220).
- « Masque informé sans avantage » — ARTEFACT DE CONSTRUCTION : informe ≡ aleatoire (écart max 0.0, 32/32 paires) ; interaction NULLE PAR CONSTRUCTION.
- Décompte des paramètres (211) — budget_isolation_params = 17.0 (aleatoire) contre 0.0 (aucun) ; AUCUN bras de gel PARTIEL ⇒ le gel partiel n'a AUCUNE dose mesurée (218).

## Chapitre 9 — terme de perturbation sur les poids, isolé du shrink, à dose contrôlée (mission 207, expérience 332)
Structure et fonctionnement : banc P=17, facteur unique σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, rejeu FIXÉ, 16 graines.
Propriétés testées et résultats :
- Contrôle no-op (I3) — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Classement I6 — BRANCHE (iii) « vivant mais signe non certifié » ; AUCUN SIGNE PUBLIÉ ; effet non nul mais hétérogène VALIDÉ : |e|/old₀ = 0.0188 puis 0.0752.
- Proportionnalité en σ — ÉTABLIE EN POPULATION (R²=0.99955) ; NON exacte par graine ; corr(old₀,new₀)=+0.651 RÉFUTE l'anticorrélation.

## Chapitre 10 — position dans la séquence vs âge (repris sous la forme du banc 335)
Structure et fonctionnement : banc désigné en 208 ; TROIS tâches, ordres appariés A→B→C contre C→B→A, budget de rejeu RARE fixe ; repris en 213 sous la forme du banc 335 (chap. 11).
Propriétés testées et résultats :
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; séparation position vs similarité NON RÉALISÉE ⇒ à DÉCLARER.
- « La position agit-elle ? » comme question de SENS — DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de proposer ce fil sur le SENS.
- Effet d'ordre et identité de la tâche de départ (218) — inférence de design RETIRÉE faute de prémisse vérifiée par outil : choix OUVERT, pas un fait.

## Chapitre 11 — banc 335 : trois tâches, deux ordres appariés, rejeu RARE (mission 213, relu en 218 et 219)
Structure et fonctionnement : expérience 335 (EXPERIMENT_VALID, 32 cellules : 2 ordres × 2 régimes de rejeu × 8 graines) ; `mesurer_retention` prend `seq[0]` et n'est appelée qu'une fois, après la dernière phase.
Propriétés testées et résultats :
- Identité de tâche entre ordres des clés `retention_pos*` — RÉFUTÉE (219, R251/R254).
- Budget d'état apparié de 335 — RÉFUTÉ (219) : `n_pas_effectues` = 600 sur 32/32 mais `n_rejeu_effectues` = 0 vs 32–42 ⇒ écart CONFONDU avec un budget supérieur.
- Graine publiée par enregistrement (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32 (récence structurelle).
- Statut — EXPERIMENT_VALID au registre ; aucun chiffre de 335 ne porte un verdict de mécanisme.

## Chapitre 12 — banc 336/337 : composition rejeu + projection dure, budget substitué et ordres permutés (mission 219)
Structure et fonctionnement : expérience 337 (64 enregistrements primaires) : 2 compositions × 2 ordres × 16 graines appariées ; compteurs dans des clés suffixées par le nom du bras ; projection dure active à chaque pas. Statut registre : EXPERIMENT_INVALID.
Propriétés testées et résultats :
- Attestabilité du budget substitué (I6) — PRODUITE DANS LE FICHIER, NON CERTIFIÉE ; lecture intra-ligne des compteurs RÉFUTÉE (R261/R265/R256).
- Dose de projection (I7) — ACTIVE, jamais nulle (0/64) ; NON APPARIÉE entre compositions (≈2.65× / 1.75×) ; quantité de I3 NON PRODUITE (R262/R257).
- Écart substitue − slot sur tâches non-dernières — fixe −0.3141, IC (−0.6549 ; 0.0748), 4/16 ; permute +0.2105, IC (−0.1127 ; 0.5977), 8/16 : le SIGNE S'INVERSE entre ordres ; effet d'ordre sur la phase 1 INERTE (R264).
- EMD appariée déclarée avant exécution (I9) — NON DÉCLARÉE ⇒ puissance NON PRONONÇABLE ; contrat EN GABARITS ⇒ EXPERIMENT_INVALID, aucun chiffre citable ; `instrument_echec=False` AUTO-DÉCLARÉ (R267) ; conclusion autorisée AUCUNE sur le mécanisme (I11).
- Verdict de la session 219 — P1 = INVALIDE_METHODOLOGIQUEMENT ; LIVRABLE_OK ; 2.2095 USD.

## Chapitre 13 — état après mission 220 : fil « séparabilité contrainte dure / rejeu »
Structure et fonctionnement : aucun banc nouveau (quota 0) : (a) novelty-check corrigé et sourcé ; (b) confondant de construction dans toute « dose de gel » ; (c) borne de puissance d'un plan factoriel (facteur ~4) ; (d) trois calculs sur 333 ; (e) réorientation de la proposition 221.
Propriétés testées et résultats :
- Design « dose de gel 0 / 1/3 / 2/3 × rejeu » — RÉFUTÉ COMME DESIGN (confondant de construction ; 331 : 17/17 ou 0/17) ; design 2×2 binaire à n=16 SOUS-PUISSANT PAR CONSTRUCTION (facteur ~4).
- Séparabilité contrainte dure / rejeu — NON TRANCHÉE : complémentarité affirmée au PRINCIPE (PMC7426273), jamais à budget compté égal ; mesure d'interaction sans plan factoriel NON DOCUMENTÉE ; fil du banc P=17 CLOS sur le design factoriel.
- Effet de l'âge / de la cible des exemples réinjectés — DÉJÀ DOCUMENTÉ (arXiv:2302.08243) ⇒ I2 interdit de proposer ce fil sur le SENS ; « tampon équilibré vs déséquilibré à budget mémoire égal » — SENS DÉJÀ ÉTABLI (NeurIPS 2025) ⇒ reste ouvert la TRANSPOSITION à notre montage.
- Renversement d'ordre conditionné par la capacité — LÉGITIME ET FALSIFIABLE DANS LES DEUX SENS : arXiv:2609.03900v1 ; transfert d'analogie de la proposition 221 À DÉCLARER COMME TEL (source = axe capacité/rang, 221 = `politique_tampon` à capacité fixée).
- Verdict de la session 220 — P1 = SOUTENUE ; LIVRABLE_HOLD ; quota 0 ; aucune expérience nouvelle.

## Chapitre 14 — banc 340 : trois tâches, trois bras de politique de tampon, capacité fixée (mission 221)
Structure et fonctionnement : expérience 340 (`dev-20261208-215436-978966/sortie`, EXPERIMENT_VALID, 48 enregistrements = 16 graines × 3 bras). Réseau tanh 6→2, capacité fixée (H=16, K=32, taux 0.8). Phases A→B puis B→C. Bras `politique_tampon` : `equilibre`, `desequilibre` (composition effective 0.791–0.806), `aucun` (témoin de construction). Quantité décisionnelle UNIQUE (I6) : écart `desequilibre − equilibre` de la MSE sur A mesurée APRÈS la phase B→C.
Propriétés testées et résultats :
- Question de la mission — NON CONCLUANTE : IC bootstrap 95 % excluant zéro (+0.000166 ; +0.003157) mais du côté DÉSÉQUILIBRÉ ; dispersion 1.787 × ≫ 0.5 × ⇒ ni SOUTENUE ni RÉFUTÉE (I6) ; le critère de dispersion est le SEUL à imposer NON_CONCLUANTE malgré un IC excluant zéro.
- Lecture « petit effet réel ⇒ renversement suggéré » et lecture « résultat nul » — TOUTES DEUX REFUSÉES ; promotion en « renversement » REFUSÉE.
- Bornage d'axe (I2/R268) — axe testé = POLITIQUE DE TAMPON à capacité fixée ; le renversement sourcé porte sur l'axe capacité/rang ⇒ prémisse NON TESTABLE ici.
- Budget apparié (I4) — SATISFAIT À 0 % D'ÉCART mais NON DISCRIMINANT : `n_exemples_reinjectes` = 3200/3200/0 et `n_pas_sgd_effectues` égaux ; égalité ATTENDUE PAR CONSTRUCTION (famille R267).
- Appariement graine à graine (I5) — SATISFAIT : `seed` non vide sur 48/48, graines 0..15 dans les trois bras ; colonne `bras` DÉCORATIVE (les trois lignes de bras sont des copies, R261/R265) ; défaut de FORME, sans effet sur les chiffres.
- Égalité de `mse_A_apres_A` entre bras — ATTENDUE PAR CONSTRUCTION ⇒ diagnostic « absence d'exécution séparée » RETIRÉ ; `EXPERIMENT_VALID` comme garantie RÉFUTÉ comme suffisance.
- Constat secondaire hors I6 — déséquilibre PIRE sur B (+0.007260, 0/16) et marginalement meilleur sur C (−0.000318, 11/16) ; validité externe NON ÉTABLIE.
- Verdict de la session 221 — P1 = NON_CONCLUANTE ; LIVRABLE_OK ; 1.8821 USD ; quota 1 soumission (exp. 340).

## Chapitre 15 — banc 341 : trois tâches A→B→C, deux bras `rejeu` / `sans_rejeu`, mesure conjointe rétention / acquisition (mission 223)
Structure et fonctionnement : expérience 341 (`experiences_labo/dev-20261208-222053-600855/sortie`, EXPERIMENT_VALID, SHA256 du manifeste 68b0cf9fa73a47f4baaedd51ce2b823cd6879f3c641cf1cf302e903a8cd11edf), 32 enregistrements = 16 graines appariées (0..15) × 2 bras. Trois tâches A→B→C à pas SGD égaux entre bras ; phase C de longueur constante (`pas_par_phase = 50`). Clés non suffixées par bras (I5) : `mse_A_apres_A`, `mse_A_apres_C`, `mse_C_pas1`, `mse_C_final`, `n_pas_sgd_effectues`, `n_exemples_vus`, `n_exemples_reinjectes`. `mse_C_pas1` mesurée UNE SEULE FOIS sur le réseau sorti de B, avant tout pas sur C (I6). Contrastes inter-bras de quantités intra-bras, graines appariées (I7) : d_ret = [mse_A_apres_C − mse_A_apres_A]_sans_rejeu − [idem]_rejeu ; d_acq = [mse_C_pas1 − mse_C_final]_sans_rejeu − [idem]_rejeu.
Propriétés testées et résultats :
- Question de la mission (compromis mesurable, signe homogène, dispersion ≤ 0,5 × magnitude) — NON CONCLUANTE : d_ret satisfait les trois conditions, d_acq échoue sur la dispersion ⇒ cas résiduel exact d'I9.
- d_ret (rétention gagnée) — SIGNAL POSITIF CERTIFIÉ : moyenne 0.3507, IC bootstrap 95 % [0.2796 ; 0.4296] EXCLUANT ZÉRO, 16/16 graines positives, sd 0.1611, dispersion/magnitude 0.459 ≤ 0.5.
- d_acq (gain d'acquisition perdu) — NON CONCLUANT : moyenne 0.0913, IC [0.0502 ; 0.1373] excluant zéro, MAIS 14/16 positives (inversions graine 0 = −0.0455, graine 6 = −0.0368), sd 0.0932, dispersion/magnitude 1.022 > 0.5 ⇒ critère de dispersion ÉCHOUÉ.
- Critère de réfutation d'I9 (IC excluant zéro avec signes OPPOSÉS) — NON REMPLI : les deux moyennes sont positives ⇒ ni SOUTENUE ni RÉFUTÉE.
- Contrôle no-op d'I6 (écart inter-bras de `mse_C_pas1`) — VALIDÉ : écart max = 0.0 sur 16/16 graines (de même pour A@A) ⇒ la mesure d'acquisition est bien identique entre bras à graine fixée.
- Appariement graine (I10) — VALIDÉ : 32 lignes, bras `rejeu` / `sans_rejeu` appariés sur les graines 0..15 ; `seed` renseignée sur 100 % des enregistrements.
- Forme du fichier (I5) — CONFORME : toutes les clés exigées présentes en clés NON suffixées, une ligne par (graine × bras) ⇒ le défaut de 340 est corrigé.
- Échec de dispersion de d_acq — ROBUSTE À L'ÉCHELLE : sd/|m| = 1.022 en brut, 1.042 en relatif (moyenne 0.0515, IC [0.0280 ; 0.0783]), 0.959 en log ⇒ aucune transformation monotone n'atteint le seuil 0,5 (piste R269 close sur preuve).
- Confondant déclaré (I8) — PUBLIÉ, NON CONTRÔLÉ : `n_exemples_vus` diffère entre bras (200 vs 150) et des mises à jour hors compteur subsistent ⇒ l'effet ne peut être attribué au seul mécanisme de rejeu sans un bras de contrôle à lot apparié (hors périmètre).
- « I9 structurellement infranchissable » — RÉFUTÉ : avec sd = 0.0932, le seuil serait franchi dès |m| ≥ 0.1864 (2× l'effet observé) ; l'appariement retire peu (corr inter-bras 0.897) ⇒ augmenter n ne réduira pas le ratio.
- Cause de l'échec de résolution (longueur de C, taille du réseau) — [HYPOTHESE], NON ÉTABLIE : `pas_par_phase` est constant dans 341.
- Portée de la clôture — « non tranché sur ce montage (50 pas/phase, h=8, beta=0.05, 16 graines) » ; formulation « NON TRANCHABLE SUR P=17 » ÉCARTÉE comme surpromesse (I12).
- Constats annexes non interprétés — `mse_C_final` moyen 0.5936 (rejeu) vs 0.5024 (sans_rejeu) ; MSE d'ordre 0.5–1.8 ; `mse_C_pas1` moyen 1.807.
- Reste ouvert après 223 — (a) bruit d'estimation vs variabilité graine (sous-additivité 0.322 : indice, pas un test) ; (b) un bras de contrôle à lot apparié annulerait-il d_acq ? NON TESTÉ ; (c) évaluation à chaque pas NON TESTÉE ; (d) désaccord non tranché sur la portée de la clôture.
- Verdict de la session 223 — P1 = NON_CONCLUANTE ; LIVRABLE_OK ; 1.3176 USD ; quota 1 soumission (exp. 341) ; fil « mesure conjointe rétention/acquisition » non tranché sur ce montage, sans quatrième passe (I9).

## Chapitre 16 — banc 342 : rejeu apparié vs rejeu vs sans rejeu, P=17 (mission 225, relu en 226)
Structure et fonctionnement : expérience 342 (`experiences_labo/dev-20261209-080739-838133/sortie`, EXPERIMENT_VALID, 96 enregistrements = 32 graines appariées × 3 bras `rejeu`, `rejeu_apparie`, `sans_rejeu`), même famille de banc que 341 (P=17, trois tâches, phase C de longueur constante). Le bras `rejeu_apparie` est censé tester l'effet d'APPARIEMENT / de POSITION des exemples réinjectés ; `beta` et `lr` = 0.05 dans les trois bras ; `substitution` = 1 dans les trois bras.
Propriétés testées et résultats :
- Compteurs de budget d'apprentissage entre bras (226, relevé outil) — DÉSAPPARIEMENT STRUCTUREL : `n_pas_gradient_total` = {200} pour `rejeu`, {150} pour `rejeu_apparie` et {150} pour `sans_rejeu` ; `n_exemples_totaux_vus` = {200}/{150}/{150} ; `n_pas_tache_courante` = {150}/{100}/{150} ; `n_exemples_reinjectes` = 50/50/0. Constance sur 32/32 graines ⇒ ce n'est PAS une dérive de moyenne.
- Contraste inter-bras `rejeu_apparie − rejeu` sur `mse_A_apres_C` — CONFONDU : −0.2198 (sd 0.3208), 25+/7−, MAIS le bras apparié reçoit 50 pas de gradient de moins (−50.0000, sd 0.0000 sur 32 graines) ⇒ le contraste ne peut étayer ni un effet d'appariement ni un effet de position.
- Contraste `rejeu − sans_rejeu` sur `mse_A_apres_C` dans 342 — NON INTERPRÉTABLE comme réplication ou non-réplication de 341 : −0.1542 (sd 0.3555, ratio dispersion/magnitude 2.305, 10+/22−) contre +0.3507 dans 341, mais 342 est structurellement désapparié sur deux compteurs et sur le contenu réinjecté ⇒ l'écart quantifie une différence de montage, pas un échec de réplication.
- Contrôle no-op de 342 — VALIDÉ : `mse_A_apres_A` et `mse_C_pas1` identiques entre bras à graine fixée (écart 0.0) ⇒ non auto-déclaré.
- Sous-puissance de 342 sur `mse_A_apres_C` — ÉTABLIE : dispersion 1.459 × la magnitude, au-delà du seuil 0.5 ⇒ non certifiable même sans confondant ; conséquence retenue dans la proposition 227 : fixer a priori le nombre de graines (32, pas 16) sur la dispersion observée.
- Statut de 341 sous contrôle de β — NON ÉTABLI comme acquis robuste : 341 publie `beta_effectif` {0.05}/{0.0}, `n_exemples_vus` {200}/{150}, `n_pas_sgd_effectues` {150}/{150}, `n_exemples_reinjectes` {50}/{0} ⇒ le gain de +0.3507 est DÉPENDANT DU MONTAGE ; toute suite doit REPRODUIRE 341 sous contrôle de β avant de mesurer une position.
- Verdict de la session 225 — P1 = SOUTENUE ; LIVRABLE_HOLD ; quota 0 (désignation) ; 2.241 USD.

## Chapitre 17 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Couverture des preuves 218→221 — 88 à 89 expériences valides NON relues ni écartées ; `couverture_preuves` = N_A ; STATUTS PÉRIMÉS récurrents (incohérence de vocabulaire, sans effet scientifique).
- Novelty-check de la 220 — CORRIGÉ ET SOURCÉ ; TROU : aucune source sur une mesure d'interaction SANS plan factoriel ; CASRAI [URL_OK] et NBER w26562 [URL non confirmée] restent des PISTES.
- Couverture des preuves en 223 — AUCUNE expérience valide relue ; 90 expériences valides listées NON relues ni écartées (66 à 340) ; seuls 341 et ses 32 enregistrements par graine recalculés.
- FINAL_GATE de la 223 — LIVRABLE_OK sur les douze contrôles ; `mission_conflict` PASS (MISSION_CONFLICT résolu par ANGLE_CHANGE_ACCEPTED) ; `canonical_model` PASS en source « degrade » ; `drift` DRIFT_NONE ; `inference_validation` PASS.
- Limites de gouvernance des 221/223/224/226 — modèle canonique en MODE DÉGRADÉ en 221/223/224 ; CANONICAL_MODEL_INVALID au démarrage en 223 (acteurs_bruit de parsing) ; le Model Guardian est déterministe et conservateur ⇒ des violations subtiles peuvent lui échapper.
- Novelty-check de la 223 — UNE ressource [CLAIM_SUPPORTE] : arXiv:2508.01908 ⇒ le confondant « rejeu = plus de calcul par pas » est DOCUMENTÉ.
- Couverture des preuves en 226 — AUCUNE expérience valide relue (`couverture_preuves` = N_A, mission dispensée) ; 90 expériences valides listées NON relues ni écartées (66 à 340), plus 342 relue ; STATUTS PÉRIMÉS signalés deux fois (expériences 342 et 341 déclarées invalides par le Concepteur alors que le registre indique EXPERIMENT_VALID — incohérence de vocabulaire, sans effet scientifique).
- FINAL_GATE de la 226 — LIVRABLE_HOLD sur un seul composant bloquant : `inference_validation` (quatre inférences opérationnelles non résolues : infi-8-livrable-1 à -4). Onze autres contrôles PASS : `mission_conflict`, `canonical_model` (source : template), `active_question`, `drift` DRIFT_NONE, `duplicate_check` N/A, `seo_demand` N/A, `factual_validation`, `decision_scientifique` (P1 = SOUTENUE), `couverture_preuves` N_A, `final_format`, `active_question_alignment` ALIGNED, `claims_experimentales`.
- Novelty-check de la 226 — REPRIS DES SOURCES DÉJÀ CITÉES (quota de recherche épuisé, déclaré) : aucune source neuve inventée ; onze ressources [CLAIM_SUPPORTE] vérifiées par le contrôleur (tours 1→3) — Practical Recommendations for Replay-based CL ; Multimodal Continual Instruction Tuning CVPR 2026 ; Optimal Protocols for CL ICLR 2025 ; arXiv:2611.04309 (ordre des tâches) ; threshold replay (budget de pas FIXÉ, politique de déclenchement) ; arXiv:2505.12512 (replay ratio) ; arXiv:2508.01908 ; Lesort arXiv:2007.00487 ; Distilled Replay arXiv:2103.15851 ; glossaire L_new + λ·L_replay. Statut : ÉTAT DE L'ART, non validation de protocole.
- Faiblesse de renouvellement documentaire de la 226 — NOTÉE PAR L'ARBITRE : novelty-check sur sources déjà citées (quota épuisé) ⇒ à corriger en session suivante.
- Verdict de la session 226 — P1 = SOUTENUE (12 décisions successives, la dernière par l'Assembleur du livrable ; la première, du Documentaliste, NON_CONCLUANTE) ; DRIFT_NONE ; aucun incident ; 1.0935 USD (91 appels modèles, 11 recherches web, 0 échec) ; LIVRABLE_HOLD ; aucune expérience soumise (quota 0).
