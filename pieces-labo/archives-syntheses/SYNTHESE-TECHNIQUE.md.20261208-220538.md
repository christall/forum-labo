# SYNTHESE-TECHNIQUE — état après mission 220 (désignation pure, quota de développement 0 ; P1 = SOUTENUE au 24e tour ; LIVRABLE_HOLD)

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
- Décomposition de I_kr sur 333 (recalcul 220) — effet simple kv|rejeu=0 = −0.00164, IC (−0.0114 ; 0.0079) ; kv|rejeu=1 = −0.01205, IC (−0.0302 ; 0.0054) ; corr(I_kr, A) = +0.661. Les deux effets simples sont de même signe et d'amplitude comparable : le facteur kv module le même canal dans les deux régimes de rejeu.
- Valeurs primaires de 333 (recalcul 220) — old_mse_A_postB moyenne 1.0985, min 0.8875, max 1.3862 : dispersion inter-graines ~0.16, très supérieure aux effets estimés.
- Précision de I_kr — faible dispersion par CORRÉLATION (0.9668), pas par puissance ⇒ borne |I_kr| ≲ 0.05 (R225).
- Défauts de contrat de 333 — clé d'agrégation sans `temoin` UNIQUE ; `table_zeros` NON INTERPRÉTABLE ; `I_kr` ABSENTE du code exécuté ; rétention mesurée sur le réseau nu.
- Composition KV × rejeu après 213 — TOUJOURS OUVERTE ; cinquième banc KV × rejeu NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict tranché ⇒ I2).
- Puissance d'un plan 2×2 sur I_kr (recalcul 220) — INSUFFISANTE : un contraste de 0.05 exigerait n ≈ 4, de 0.03 n ≈ 10, mais la dispersion inter-graines des primaires (0.16 sur une moyenne de 1.10) et les deux effets simples compatibles avec zéro rendent le calcul NON DÉCISIF ; la borne ≲0.05 de R225 reste l'acquis.

## Chapitre 7 — banc 329 (dérivation de la double différence) : audit d'intégrité
Structure et fonctionnement : banc de contrôle exécuté en 197 (expérience 329, VALID, 16 graines, témoins 'principal' et 'figee') ; dérivées calculées DANS la boucle graine, APRÈS les 4 cellules.
Propriétés testées et résultats :
- Clés réellement publiées par 329 (203) — ONZE clés, 128/128 (R213).
- Formule de diff_simple (203) — ÉTABLIE : old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Dérivée d'interaction sous son nom propre (203) — ÉTABLIE ; écart max 1.194 sur figee ⇒ DEUX FORMULES sous un même nom.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul NON REPRODUCTIBLE sur la graine 8 (202).
- Critère de clôture « étendue inter-cellules non nulle » — RÉFUTÉ (198) ; critère correct = identité par graine + variance inter-graines.
- Convention de signe des dérivées de 329 (210) — ÉTABLIE : valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000).
- Règles R230/R232 — PARTIELLEMENT FAUSSES SUR LA LETTRE (210).
- Témoin `figee` de 329 quantifié (211) — écart identique AU BIT PRÈS (0.0) ⇒ témoin INVALIDE au sens d'I4.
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
- Décompte des paramètres (relecture 211) — CONFIRMÉ : budget_isolation_params = 17.0 (aleatoire) contre 0.0 (aucun) ; AUCUN bras de gel PARTIEL dans la grille ⇒ le gel partiel n'a AUCUNE dose mesurée au registre (218).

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
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; la littérature en fait un facteur de PREMIER ORDRE ; séparation position vs similarité NON RÉALISÉE ⇒ à DÉCLARER.
- « La position agit-elle ? » comme question de SENS — DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de proposer ce fil sur le SENS.
- Régime « tampon de rejeu rare » — JUSTIFIÉ par la littérature ; NON TESTÉ.
- Effet d'ordre et identité de la tâche de départ (218) — la littérature attribue 90–99 % de l'effet d'ordre à l'identité de la tâche de départ ; inférence de design RETIRÉE faute de prémisse vérifiée par outil : choix de design OUVERT, pas un fait.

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
- Couverture des preuves en 218/219 — AUCUNE expérience valide relue hors 335 ; 88 expériences valides NON relues ni écartées ; `couverture_preuves` = N_A ; STATUTS PÉRIMÉS signalés (incohérence de vocabulaire, sans effet scientifique).
- FINAL_GATE de la 218 — LIVRABLE_HOLD : SEUL bloquant `inference_validation`.
- FINAL_GATE de la 219 — LIVRABLE_OK ; `decision_scientifique` PASS (P1 = INVALIDE_METHODOLOGIQUEMENT) ; 2.2095 USD.
- Novelty-check de la 220 (I2) — CORRIGÉ ET SOURCÉ : deux claims du tour 1 (GEC/NeurIPS 2025 ; EMNLP 2026 Findings) étaient DÉFORMÉS et ont été infirmés par lecture des abstracts (tours 1–2) ; quatre sources [CLAIM_SUPPORTE] valides au total sur le fil (PMC305359 facteur ~4 ; PMC2678722 facteur ~4 ; PMC7426273 complémentarité rejeu/régularisation ; sesen.ai EWC vs rejeu).
- Novelty-check de la 220 — TROU IDENTIFIÉ : aucune source sur une mesure d'interaction SANS plan factoriel (contraste apparié sur cellules existantes) ; CASRAI (URL_OK, non lue) et NBER w26562 (HTTP 502, non confirmée) restent des PISTES, pas des preuves.
- Couverture des preuves en 220 — AUCUNE expérience valide relue ; 89 expériences valides NON relues ni écartées ; `couverture_preuves` = N_A (mission dispensée d'exigence de preuve expérimentale) ; TROIS STATUTS PÉRIMÉS signalés (219 déclarée invalide par Documentaliste ×2 et par Concepteur, alors que le registre indique EXPERIMENT_VALID).
- FINAL_GATE de la 220 — LIVRABLE_HOLD : SEUL bloquant `inference_validation` (infi-8-livrable-1, inférence implicite « un banc peut franchir I4 par construction, publier NON_TESTEE et clore la mission sans mesure ») ; l'arbitre a validé cette inférence en remarque de dérive.
- Verdict de la session 220 — P1 = SOUTENUE au 24e et dernier tour (Critique) ; LIVRABLE_HOLD ; quota de développement 0 ; 1.4520 USD (109 appels modèles + 29 recherches web).
- Contrôle de dérive de la 220 — DRIFT_NONE ; 24 verdicts MODEL_OK du garde ; aucun changement de modèle proposé ; aucun incident.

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
- Dose de projection (I7) — ACTIVE, jamais nulle (0/64 zéros).
- Dose de projection appariée entre compositions — NON : rapport ≈2.65× / 1.75× ⇒ dose confondue avec le volume et le mini-lot.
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
Structure et fonctionnement : aucun banc nouveau (quota 0). Le fil désigné en 218–219 (composition sur P=17) est déclaré NON RECEVABLE pour une cinquième passe. La mission 220 a produit : (a) un novelty-check corrigé et sourcé (quatre [CLAIM_SUPPORTE] valides, deux claims du tour 1 infirmés) ; (b) la démonstration mécanique d'un confondant de construction dans toute « dose de gel » (la fraction gelée n'est jamais mise à jour ⇒ rétention partiellement tautologique) ; (c) la borne de puissance d'un plan factoriel (facteur ~4 d'effectif) ; (d) trois calculs sur 333 (décomposition des effets simples, dispersion des primaires, ordre de grandeur de n) ; (e) une réorientation de la proposition 221 vers un front neuf à quantité décisionnelle unique.
Propriétés testées et résultats :
- Design « dose de gel 0 / 1/3 / 2/3 × rejeu » — RÉFUTÉ COMME DESIGN (confondant de construction ; aucun bras de gel partiel au registre, 331 : 17/17 ou 0/17).
- Design 2×2 binaire « contrainte × rejeu » à n=16 — SOUS-PUISSANT PAR CONSTRUCTION (facteur ~4 ; 333 en est l'illustration).
- Séparabilité contrainte dure / rejeu — NON TRANCHÉE : la littérature affirme la complémentarité au PRINCIPE (PMC7426273), jamais à budget d'état compté égal ; au laboratoire, aucune mesure.
- Mesure d'interaction sans plan factoriel — NON DOCUMENTÉE : aucune source lue ; CASRAI [URL_OK] et NBER w26562 [URL non confirmée] sont des pistes.
- Plan 2×2 à n atteignable — NE PEUT PAS produire un verdict sur la séparabilité (PMC305359 : facteur ~4 ; 333 : IC (−0.0126 ; 0.0327)) ⇒ la suite doit changer de QUANTITÉ DÉCISIONNELLE, pas seulement de puissance.
- Fil du banc P=17 (composition rejeu × contrainte dure) — DÉCLARÉ CLOS sur le design factoriel ; une cinquième passe est exclue par l'anti-entonnoir I2 (219 = 3e échec consécutif, 337 INVALID).
- Effet de l'âge / de la cible des exemples réinjectés — DÉJÀ DOCUMENTÉ EN LITTÉRATURE (arXiv:2302.08243, [CLAIM_SUPPORTE] : dans un tampon borné, les classes anciennes sont sous-représentées et le gradient est dominé par les classes récentes) ⇒ I2 interdit de proposer ce fil sur le SENS de l'effet.
- Comparaison « tampon équilibré vs déséquilibré à budget mémoire égal » — SENS DÉJÀ ÉTABLI (NeurIPS 2025, Class-wise Balancing Data Replay, [CLAIM_SUPPORTE] : équilibré > déséquilibré à budget égal) ⇒ ce qui reste ouvert n'est pas le sens mais la TRANSPOSITION à notre montage (tanh 6→2, trois tâches synthétiques, budget d'état compté).
- Prédiction de NON-TRANSPOSITION / renversement d'ordre — LÉGITIME ET FALSIFIABLE DANS LES DEUX SENS : arXiv:2609.03900v1 [CLAIM_SUPPORTE] établit que l'ordonnancement entre méthodes de rejeu s'inverse selon la capacité disponible et le point de mesure (rank-8 vs rank-72, Llama-3.2-1B / Qwen2.5-1.5B, 3 graines, surfaces texte/paraphrase) ⇒ une prédiction de renversement sur notre montage n'est pas une conjecture.
- Transfert d'analogie de la proposition 221 — À DÉCLARER COMME TEL : la source porte sur l'axe capacité/rang d'adaptateur, la 221 sur l'axe `politique_tampon` à capacité fixée ; aucune source lue ne documente un renversement sur l'axe politique de tampon.
- Proposition 221 (telle que stabilisée en fin de session) — ÉCRITE, COMPLÈTE ET NOVELTY-CHECKÉE (≥ 2 [CLAIM_SUPPORTE] cités) ; P1 = SOUTENUE au 24e tour ; le LIVRABLE reste en HOLD pour une inférence opérationnelle non résolue (infi-8-livrable-1), sans incidence sur le contenu de la proposition.
- Verdict de la session 220 — P1 = SOUTENUE (dernière décision, Critique) ; LIVRABLE_HOLD ; quota de développement 0 ; aucune expérience nouvelle.
