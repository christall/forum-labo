# SYNTHESE-TECHNIQUE — état après mission 221 (exécution du banc 340 : trois tâches, trois bras de politique de tampon ; P1 = NON_CONCLUANTE au 23e tour ; LIVRABLE_OK)

## Chapitre 1 — 

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)
tanh 6→2 avec mémoire KV fusionnée
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; 330 est INVALIDE_METHODOLOGIQUEMENT.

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
- Décomposition de I_s sur 329 (recalcul 210) — I_s = B − A EXACTEMENT (écart max 0.00e+00) ; A = −0.3237 (16/16 négatifs, IC (−0.4238 ; −0.2311)) ; B = +0.0639 (14/16) ; corr(I,A) = −0.970.
- Effet simple du SI SANS rejeu sur 334 (211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 positifs, p du signe exact 0.0768.
- Réplication de 329 par 334 (211) — NON : old(0,0) = 1.4285 (334) contre 0.7748 (329), facteur ~1.8, cause NON EXPLIQUÉE.
- Effet simple du SI AVEC rejeu sur 334 (211) — NON SIGNIFICATIF : +0.00074, IC frôlant zéro.
- Contrôle de non-réécriture des dérivées de 334 (211) — SATISFAIT (I5) : max|publié − recalculé| = 0.000e+00.
- Fil « SI comme mécanisme de rétention sur P=17 » — CLOS comme NON TRANCHABLE sur P=17 (branche `criteres_ouverte`) ; aucune quatrième passe.

## Chapitre 6 — composition KV × rejeu (325, 326, 330, puis 333)
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID, mission 193), table alimentée en P1 et gelée en P2 ; 330 (201) lève le gel mais est INVALIDE_METHODOLOGIQUEMENT ; 333 (209, EXPERIMENT_VALID) : 2×2 kv × rejeu, 16 graines appariées, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1).
- I_s_fusion (325) et I_s_brut (326) — MORTES ; composition KV × rejeu sur 325/326 NON TRANCHÉE.
- Acquisition sous 330 — DÉGRADÉE par chaque facteur séparément ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 (209) — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16 positives, IC (−0.0126 ; 0.0327) ⇒ AUCUN SIGNE PUBLIÉ.
- Décomposition de I_kr sur 333 (recalcul 220) — effet simple kv|rejeu=0 = −0.00164, IC (−0.0114 ; 0.0079) ; kv|rejeu=1 = −0.01205, IC (−0.0302 ; 0.0054) ; corr(I_kr, A) = +0.661 ⇒ le facteur kv module le même canal dans les deux régimes.
- Valeurs primaires de 333 (recalcul 220) — old_mse_A_postB moyenne 1.0985, min 0.8875, max 1.3862 : dispersion inter-graines ~0.16, très supérieure aux effets estimés.
- Précision de I_kr — faible dispersion par CORRÉLATION (0.9668), pas par puissance ⇒ borne |I_kr| ≲ 0.05 (R225).
- Défauts de contrat de 333 — clé d'agrégation sans `temoin` UNIQUE ; `table_zeros` NON INTERPRÉTABLE ; `I_kr` ABSENTE du code exécuté ; rétention mesurée sur le réseau nu.
- Composition KV × rejeu après 213 — TOUJOURS OUVERTE ; cinquième banc KV × rejeu NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict tranché ⇒ I2).
- Puissance d'un plan 2×2 sur I_kr (recalcul 220) — INSUFFISANTE et NON DÉCISIVE : la borne ≲0.05 de R225 reste l'acquis.

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, VALID, 16 graines, témoins 'principal' et 'figee') ; dérivées calculées DANS la boucle graine, APRÈS les 4 cellules.
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203) — ONZE clés, 128/128 (R213).
- Formule de diff_simple (203) — ÉTABLIE : old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Dérivée d'interaction sous son nom propre (203) — ÉTABLIE ; écart max 1.194 sur figee ⇒ DEUX FORMULES sous un même nom.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul NON REPRODUCTIBLE sur la graine 8 (202) ; écart identique AU BIT PRÈS (211) ⇒ INVALIDE au sens d'I4.
- Critère de clôture « étendue inter-cellules non nulle » — RÉFUTÉ (198) ; critère correct = identité par graine + variance inter-graines.
- Convention de signe des dérivées de 329 (210) — ÉTABLIE : valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; R230/R232 PARTIELLEMENT FAUSSES SUR LA LETTRE.
- Colonne `max_abs_ecart_temoin_principal` de 334 (211) — INVALIDE comme dérivée : constante à 0.0 sur 16/16 graines de `principal`.

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, exécuté en 201 sous contrat 10 points.
Propriétés testées et résultats :
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) ; EXPERIMENT_VALID au REGISTRE (incohérence de vocabulaire).
- Témoin déclaré et exécuté (I5) — NON SATISFAIT.
- Facteur kv — NON IDENTIFIÉ (append de slots ; trois mécanismes confondus) ; primaires VIVANTES ; dérivée d'interaction NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Conclusion autorisée — AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT (I10).

## Chapitre 9 — masque informé vs masque aléatoire apparié, puis masque × rejeu (expérience 331, mission 205)
Structure et fonctionnement : banc tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17, 16 graines appariées.
Propriétés testées et résultats :
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI : CONTESTÉ (204).
- Facteur masque comme mécanisme de rétention — RÉFUTÉ (206) : GEL TOTAL (17/17 paramètres, R220).
- « Masque informé sans avantage » — ARTEFACT DE CONSTRUCTION : informe ≡ aleatoire (écart max 0.0 sur 32/32 paires).
- Facteur rejeu sous masque — INERTE ; interaction NULLE PAR CONSTRUCTION.
- Décompte des paramètres (relecture 211) — budget_isolation_params = 17.0 (aleatoire) contre 0.0 (aucun) ; AUCUN bras de gel PARTIEL dans la grille ⇒ le gel partiel n'a AUCUNE dose mesurée au registre (218).

## Chapitre 10 — terme de perturbation sur les poids, isolé du shrink, à dose contrôlée (mission 207, expérience 332)
Structure et fonctionnement : banc P=17, facteur unique σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, régime de rejeu FIXÉ (`rejeu=0.0`), 16 graines.
Propriétés testées et résultats :
- Contrôle no-op (I3) — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Classement I6 — BRANCHE (iii) « vivant mais signe non certifié » ; AUCUN SIGNE PUBLIÉ.
- Effet non nul mais hétérogène — VALIDÉ : |e|/old₀ = 0.0188 puis 0.0752.
- Proportionnalité en σ — ÉTABLIE EN POPULATION (R²=0.99955) ; NON exacte par graine.
- Corrélations entre canaux — corr(old₀,new₀)=+0.651 : RÉFUTE l'anticorrélation.

## Chapitre 11 — position dans la séquence vs âge (repris sous la forme du banc 335)
Structure et fonctionnement : banc désigné en 208 ; TROIS tâches, ordres appariés A→B→C contre C→B→A, budget de rejeu RARE fixe ; repris en 213 sous la forme du banc 335 (chap. 14).
Propriétés testées et résultats :
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; séparation position vs similarité NON RÉALISÉE ⇒ à DÉCLARER.
- « La position agit-elle ? » comme question de SENS — DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de proposer ce fil sur le SENS.
- Régime « tampon de rejeu rare » — JUSTIFIÉ par la littérature ; NON TESTÉ.
- Effet d'ordre et identité de la tâche de départ (218) — inférence de design RETIRÉE faute de prémisse vérifiée par outil : choix de design OUVERT, pas un fait.

## Chapitre 12 — banc 333 : composition KV × rejeu sous contrat 10 points (mission 209)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, deux phases (A puis B) sur le même réseau P=17, phase neutre de mesure ; 80 lignes par graine.
Propriétés testées et résultats :
- Hypothèse d'interaction KV × rejeu sur la rétention de A — TESTÉE ; primaires publiées.
- I_kr — +0.0104, sd 0.0479, 10/16 positives, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE, AUCUN SIGNE PUBLIÉ (I5, I8).
- Motif « puissance » — ÉCARTÉ comme cause unique (corr=0.9668) ; contrôles (i) SATISFAIT, (ii) 0.0 cellule / 0.2045 graine.
- Défauts de contrat (c) et (d) — `I_kr` absente du code exécuté ; rétention mesurée sur le réseau nu.

## Chapitre 13 — couverture des preuves, statuts et gouvernance
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum ; état de l'instrument de novelty-check ; gouvernance des sessions.
Propriétés testées et résultats :
- Couverture des preuves en 218/219 — AUCUNE expérience valide relue hors 335 ; 88 expériences valides NON relues ni écartées ; `couverture_preuves` = N_A ; STATUTS PÉRIMÉS signalés.
- FINAL_GATE de la 218 — LIVRABLE_HOLD : SEUL bloquant `inference_validation`.
- FINAL_GATE de la 219 — LIVRABLE_OK ; `decision_scientifique` PASS (P1 = INVALIDE_METHODOLOGIQUEMENT) ; 2.2095 USD.
- Novelty-check de la 220 (I2) — CORRIGÉ ET SOURCÉ : deux claims du tour 1 (GEC/NeurIPS 2025 ; EMNLP 2026 Findings) étaient DÉFORMÉS et infirmés par lecture des abstracts ; quatre sources [CLAIM_SUPPORTE] valides au total sur le fil.
- Novelty-check de la 220 — TROU IDENTIFIÉ : aucune source sur une mesure d'interaction SANS plan factoriel ; CASRAI [URL_OK] et NBER w26562 [URL non confirmée] restent des PISTES.
- Couverture des preuves en 220 — AUCUNE expérience valide relue ; 89 expériences valides NON relues ni écartées ; TROIS STATUTS PÉRIMÉS.
- FINAL_GATE de la 220 — LIVRABLE_HOLD : SEUL bloquant `inference_validation` (infi-8-livrable-1) ; l'arbitre a validé cette inférence en remarque de dérive.
- Verdict de la session 220 — P1 = SOUTENUE au 24e et dernier tour (Critique) ; quota de développement 0 ; 1.4520 USD ; DRIFT_NONE ; aucun incident.
- Couverture des preuves en 221 — SEULE l'expérience 340 relue ; 88 expériences valides NON relues ni écartées (66 à 335) ; `couverture_preuves` = N_A (mission dispensée d'exigence de preuve expérimentale) ; SIX STATUTS PÉRIMÉS signalés (261 ×2, 335, 260, 70, 340 déclarées invalides par des agents alors que le registre indique EXPERIMENT_VALID) — incohérence de vocabulaire, sans effet scientifique.
- FINAL_GATE de la 221 — LIVRABLE_OK sur les douze contrôles ; `canonical_model` PASS en source « degrade » (acteurs_bruit retirés : AVANT, IC, Les, MSE, PAS, âge) ; `claims_experimentales` PASS ; 1.8821 USD (186 appels modèles, 0 recherche web).
- Verdict de la session 221 — P1 = NON_CONCLUANTE (rendue par la Critique ; 23 décisions successives : 4 NON_TESTEE, 3 INVALIDE_METHODOLOGIQUEMENT, 8 NON_TESTEE, 8 NON_CONCLUANTE) ; DRIFT_NONE ; aucun incident ; aucune ressource proposée.
- Limites de gouvernance de la 221 — modèle canonique construit en MODE DÉGRADÉ (mission sans structure) : garde moins puissant, pas d'invariants formels ; CANONICAL_MODEL_INVALID au démarrage (acteurs_bruit de parsing) ; le Model Guardian est déterministe et conservateur ⇒ des violations subtiles peuvent lui échapper.

## Chapitre 14 — banc 335 : trois tâches, deux ordres appariés, rejeu RARE (mission 213, relu en 218 et 219)
Structure et fonctionnement : expérience 335 (EXPERIMENT_VALID, 32 cellules : 2 ordres × 2 régimes de rejeu × 8 graines), trois tâches A, B, C ; ORDRE_POSITIONS = {"fixe": ["A","B","C"], "permute": ["C","B","A"]} ; `mesurer_retention` prend `seq[0]` et n'est appelée qu'une fois, après la dernière phase.
Propriétés testées et résultats :
- Identité de tâche entre ordres des clés `retention_pos*` — RÉFUTÉE (219, R251/R254).
- Budget d'état apparié de 335 — RÉFUTÉ (219) : `n_pas_effectues` = 600 sur 32/32 mais `n_rejeu_effectues` = 0 vs 32–42 ⇒ écart CONFONDU avec un budget supérieur.
- Graine publiée par enregistrement (I8) — NON SATISFAIT : `seed` vide sur 32/32.
- `retention_pos3` — 0 exactement sur 32/32 (récence structurelle) ; pos1/pos2 = 0.46–1.23.
- Statut — EXPERIMENT_VALID au registre ; aucun chiffre de 335 ne porte un verdict de mécanisme.

## Chapitre 15 — banc 336/337 : composition rejeu + projection dure, budget substitué et ordres permutés (mission 219)
Structure et fonctionnement : banc écrit et exécuté en 219 (expérience 337, 64 enregistrements primaires) : 2 compositions × 2 ordres (fixe, permute) × 16 graines appariées ; compteurs publiés dans des clés suffixées par le nom du bras ; projection dure active à chaque pas avec dose publiée. Statut registre : EXPERIMENT_INVALID.
Propriétés testées et résultats :
- Attestabilité du budget substitué par compteurs (I6) — PRODUITE DANS LE FICHIER, NON CERTIFIÉE.
- Lecture intra-ligne des compteurs — RÉFUTÉE (R261/R265/R256) : chaque ligne ne porte que les clés de SON bras.
- Dose de projection (I7) — ACTIVE, jamais nulle (0/64 zéros) ; NON APPARIÉE entre compositions (≈2.65× / 1.75×).
- Quantité de I3 (même tâche par nom, moment apparié) — NON PRODUITE (R262/R257).
- Écart substitue − slot sur tâches non-dernières — fixe −0.3141, IC (−0.6549 ; 0.0748), 4/16 ; permute +0.2105, IC (−0.1127 ; 0.5977), 8/16 : le SIGNE S'INVERSE entre ordres.
- Écart sur le terme commun A seul — fixe −0.603 ; permute +0.2271 ; reproduit à ±0.001.
- Effet d'ordre sur la phase 1 — INERTE (R264).
- EMD appariée déclarée avant exécution (I9) — NON DÉCLARÉE ⇒ statut de puissance NON PRONONÇABLE.
- Contrat de l'expérience — EN GABARITS ⇒ EXPERIMENT_INVALID ; aucun chiffre citable comme fait scientifique.
- `instrument_echec=False` — AUTO-DÉCLARÉ par le banc (R267).
- Conclusion autorisée — AUCUNE sur le mécanisme (I11) ; échec = résultat négatif propre sur l'INSTRUMENT.
- Verdict de la session 219 — P1 = INVALIDE_METHODOLOGIQUEMENT ; LIVRABLE_OK ; 2.2095 USD.

## Chapitre 16 — état après mission 220 : fil « séparabilité contrainte dure / rejeu »
Structure et fonctionnement : aucun banc nouveau (quota 0). La mission 220 a produit : (a) un novelty-check corrigé et sourcé ; (b) la démonstration mécanique d'un confondant de construction dans toute « dose de gel » ; (c) la borne de puissance d'un plan factoriel (facteur ~4 d'effectif) ; (d) trois calculs sur 333 ; (e) une réorientation de la proposition 221 vers un front neuf à quantité décisionnelle unique.
Propriétés testées et résultats :
- Design « dose de gel 0 / 1/3 / 2/3 × rejeu » — RÉFUTÉ COMME DESIGN (confondant de construction ; aucun bras de gel partiel au registre, 331 : 17/17 ou 0/17).
- Design 2×2 binaire « contrainte × rejeu » à n=16 — SOUS-PUISSANT PAR CONSTRUCTION (facteur ~4).
- Séparabilité contrainte dure / rejeu — NON TRANCHÉE : complémentarité affirmée au PRINCIPE (PMC7426273), jamais à budget d'état compté égal ; aucune mesure au laboratoire.
- Mesure d'interaction sans plan factoriel — NON DOCUMENTÉE : aucune source lue.
- Fil du banc P=17 (composition rejeu × contrainte dure) — DÉCLARÉ CLOS sur le design factoriel ; cinquième passe exclue par I2.
- Effet de l'âge / de la cible des exemples réinjectés — DÉJÀ DOCUMENTÉ (arXiv:2302.08243, [CLAIM_SUPPORTE]) ⇒ I2 interdit de proposer ce fil sur le SENS.
- Comparaison « tampon équilibré vs déséquilibré à budget mémoire égal » — SENS DÉJÀ ÉTABLI (NeurIPS 2025, Class-wise Balancing Data Replay, [CLAIM_SUPPORTE]) ⇒ ce qui reste ouvert n'est pas le sens mais la TRANSPOSITION à notre montage.
- Prédiction de NON-TRANSPOSITION / renversement d'ordre — LÉGITIME ET FALSIFIABLE DANS LES DEUX SENS : arXiv:2609.03900v1 [CLAIM_SUPPORTE] (rank-8 vs rank-72, Llama-3.2-1B / Qwen2.5-1.5B, 3 graines, texte/paraphrase).
- Transfert d'analogie de la proposition 221 — À DÉCLARER COMME TEL : la source porte sur l'axe capacité/rang d'adaptateur, la 221 sur l'axe `politique_tampon` à capacité fixée.
- Proposition 221 — ÉCRITE, COMPLÈTE ET NOVELTY-CHECKÉE ; P1 = SOUTENUE au 24e tour ; LIVRABLE en HOLD pour une inférence opérationnelle non résolue.
- Verdict de la session 220 — P1 = SOUTENUE ; LIVRABLE_HOLD ; quota de développement 0 ; aucune expérience nouvelle.

## Chapitre 17 — banc 340 : trois tâches, trois bras de politique de tampon (équilibre / déséquilibre / aucun), capacité fixée (mission 221)
Structure et fonctionnement : expérience 340 (`dev-20261208-215436-978966/sortie`, EXPERIMENT_VALID au registre, 48 enregistrements = 16 graines × 3 bras, `seed` publiée 0..15). Réseau tanh 6→2, capacité CONTRÔLÉE et fixée pour toute la mission (H=16, K=32, taux 0.8). Deux phases : A→B puis B→C sur trois tâches synthétiques A, B, C. Bras `politique_tampon` : `equilibre` (autant d'exemples par classe dans chaque réinjection), `desequilibre` (proportion du tampon bornée ; composition effective 0.791–0.806 selon graine, 0.8059375 pour la graine 0), `aucun` (0 exemple, témoin de construction). La phase A précède toute réinjection (code exécuté : `_labo.phase("A")` → 200 pas sur A → `mse_A_apres_A_<bras>` → `remplir_tampon`). Quantité décisionnelle UNIQUE déclarée avant exécution (I6) : écart `desequilibre − equilibre` de la MSE sur A mesurée APRÈS la phase B→C, réseau complet.
Propriétés testées et résultats :
- Question de la mission (« le classement publié équilibré > déséquilibré se reproduit-il, ou s'inverse-t-il ? ») — NON CONCLUANTE : l'IC bootstrap 95 % de l'écart exclut zéro (+0.000166 ; +0.003157) mais du côté DÉSÉQUILIBRÉ ; le critère de dispersion échoue (1.787 × la magnitude de l'écart ≫ 0.5 ×) ⇒ ni SOUTENUE ni RÉFUTÉE (I6).
- Écart `desequilibre − equilibre` sur la rétention de A après B→C — IC [+0.000166 ; +0.003157] EXCLUANT ZÉRO, 12/16 graines dans le même sens, 4/16 de signe opposé ⇒ SIGNAL DIRECTIONNEL NON CERTIFIÉ.
- Critère de dispersion d'I6 — NON SATISFAIT (1.787 × > 0.5 ×) : c'est ce seul critère qui impose NON_CONCLUANTE, malgré un IC excluant zéro.
- Lecture « petit effet réel ⇒ renversement suggéré » — REFUSÉE (4/16 graines de signe opposé, dispersion 1.79×).
- Lecture « résultat nul » — REFUSÉE (12/16 dans le même sens, IC excluant zéro).
- Promotion du signal en « renversement » — REFUSÉE : I6 non satisfait et I2 interdit l'identification (l'axe testé n'est pas l'axe sourcé).
- Bornage d'axe (I2/R268) — l'axe testé est la POLITIQUE DE TAMPON à capacité fixée ; le renversement sourcé (arXiv:2609.03900) porte sur l'axe capacité/rang d'adaptateur, sur LLM texte/paraphrase ; AUCUNE source lue ne documente un renversement sur l'axe tampon ⇒ la prémisse « comme le prédit un renversement conditionné par la capacité » est NON TESTABLE dans ce montage (I3 fige la capacité) ; un résultat nul n'est pas un échec de réplication mais un résultat sur un axe NEUF.
- Budget apparié (I4) — SATISFAIT À 0 % D'ÉCART mais NON DISCRIMINANT : `n_exemples_reinjectes` = 3200/3200/0 et `n_pas_sgd_effectues` égaux entre `equilibre` et `desequilibre` ; l'égalité est ATTENDUE PAR CONSTRUCTION (famille R267) ; seul `n_exemples_reinjectes_aucun = 0` est informatif.
- Mécanisme exact des compteurs égaux (`k_rejeu × n_pas`) — NON CERTIFIÉ : ni la fenêtre de code lue ni les données ne le tranchent ; version mécaniste ABANDONNÉE, seule l'impossibilité à discriminer est retenue.
- Appariement graine à graine (I5) — SATISFAIT : `seed` non vide sur 48/48, graines 0..15 appariées dans les trois bras.
- Colonne `bras` — DÉCORATIVE : les trois lignes de bras sont des copies (3 colonnes suffixées = les 3 runs) ⇒ tout filtrage par `bras` mélangerait les trois runs (R261/R265) ; défaut de FORME établi et vérifié 16/16, sans effet sur les chiffres.
- Égalité de `mse_A_apres_A` entre bras — ATTENDUE PAR CONSTRUCTION (la phase A précède toute réinjection ; 0.079207 ×3 sur graine 0, 16/16 graines) ⇒ le diagnostic « absence d'exécution séparée » est RETIRÉ.
- Exécution SÉPARÉE des trois bras — VALIDÉE : `mse_A_apres_B`, `mse_A_apres_C`, `n_exemples_reinjectes` et `composition_effective` DIFFÈRENT entre bras à graine fixée (graine 0 : A_B 0.204557/0.207573/0.218986 ; A_C 0.300823/0.304171/0.317652 ; n_reinjectes 3200/3200/0 ; composition 0.5/0.806/0.0).
- `EXPERIMENT_VALID` comme garantie — RÉFUTÉ comme suffisance : il atteste contrat↔code, ni l'activation du facteur, ni la lisibilité par l'axe d'enregistrement (`bras` décoratif), ni la discrimination des compteurs — trois propriétés, trois contrôles distincts.
- Constat secondaire hors I6 (non décisionnel) — déséquilibre PIRE sur B (+0.007260, 0/16) et marginalement meilleur sur C (−0.000318, 11/16).
- Validité externe du signal directionnel — NON ÉTABLIE : aucune ré-exécution à graines nouvelles (hors quota, R268) ; les quatre calculs convergents ne sont PAS quatre validations indépendantes (même `metrics.json`).
- Imputation de défauts aux outils (`calculer`, troncature de `lire_resultats`) — TROIS OCCURRENCES consignées et REFUSÉES : les défauts sont dans les arguments ou lectures des agents, pas dans les outils.
- Verdict de la session 221 — P1 = NON_CONCLUANTE ; LIVRABLE_OK ; 1.8821 USD ; quota de développement 1 soumission (exp. 340), aucune correction technique.
