# SYNTHESE-TECHNIQUE — état après mission 219 (exécution 337, P1 = INVALIDE_METHODOLOGIQUEMENT)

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
- Fil « SI comme mécanisme de rétention sur P=17 » — CLOS comme NON TRANCHABLE sur P=17 (branche `criteres_ouverte`) ; aucune quatrième passe.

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
- Règles R230/R232 — PARTIELLEMENT FAUSSES SUR LA LETTRE (210) : la valeur publiée EST la double différence, au signe près ; ce qui est mort dans 329, c'est LA CELLULE COMME UNITÉ DE CALCUL.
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
- Décompte des paramètres (relecture 211) — CONFIRMÉ : budget_isolation_params = 17.0 (aleatoire) contre 0.0 (aucun) ; budget_total_params = 34 vs 17, 16 graines ; AUCUN bras de gel PARTIEL dans la grille ⇒ le gel partiel n'a AUCUNE dose mesurée au registre (218).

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
Structure et fonctionnement : banc désigné en 208 (désignation pure, quota 0) : TROIS tâches, ordres appariés A→B→C contre C→B→A, budget de rejeu RARE fixe, appariement par graine, contrôles de similarité et d'identité des tâches. Non exécuté en 209, 210, 211 ; repris en 213 sous la forme du banc 335 (chap. 16).
Propriétés testées et résultats :
- Exécution de ce banc en 209 — NON TESTÉE : la 209 a exécuté 333.
- Exécution de ce banc en 210 — NON TESTÉE : désignation (quota 0).
- Exécution de ce banc en 211 — NON TESTÉE : la 211 exécute 334.
- Exécution de ce banc en 213 — NON CONFORME à I3 : aucune des trois exécutions prévues n'a été consommée ; la source factuelle est l'expérience 335. La définition des trois positions proposée au tour 2 (sous-ensembles d'exemples d'une même tâche) ne mesure pas la même variable `pos` que la 208 (trois TÂCHES) — inférence VALIDÉE du tour 2, portée documentaire, PAS une mesure.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ au laboratoire ; la littérature en fait un facteur de PREMIER ORDRE (arXiv:2205.13323 ; arXiv:2502.03350) ; séparation position vs similarité NON RÉALISÉE ⇒ à DÉCLARER.
- « La position agit-elle ? » comme question de SENS — DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de proposer ce fil sur le SENS ; restent ouverts COÛT, CONDITION, GRANULARITÉ et RÉGIME DE REJEU RARE.
- Régime « tampon de rejeu rare » — JUSTIFIÉ par la littérature (TEAL ; MDPI Electronics 15(18):4143) ; NON TESTÉ ; en 213 l'axe n'est PAS revendiqué (I1bis) et n'est PAS mesuré.
- Effet d'ordre et identité de la tâche de départ (218) — la littérature attribue 90–99 % de l'effet d'ordre à l'identité de la tâche de départ (arXiv:2611.04309, [CLAIM_SUPPORTE]) ⇒ un design « ordre pur, mêmes lois » est un test à RÉSULTAT ANTICIPÉ ; seule une variante à lois de tâches DIFFÉRENTES teste quelque chose, à condition de PUBLIER la difficulté des voisines par graine et de restreindre la conclusion. Inférence de design RETIRÉE en 218 faute de prémisse vérifiée par outil : le choix « lois identiques vs lois différentes » reste un choix de design OUVERT, pas un fait.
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
- Statut périmé signalé (208–213) — 325, 326, 329, 330, 333, 334, 335 déclarées « invalides » par des agents alors que le registre porte EXPERIMENT_VALID : incohérence de vocabulaire, sans effet scientifique.
- Novelty-check (I7) de la 209 — PARTIELLEMENT SATISFAIT ; limites du garde — Model Guardian déterministe et conservateur.
- Conclusion de la 209 — 333 est un résultat NÉGATIF PROPRE (borne ≲0.05) ; l'absence de décision P1 au format canonique maintient le gate en HOLD.
- Couverture des preuves en 213 — 1 expérience valide relue (335) ; 88 expériences valides NON relues ni écartées ; `couverture_preuves` = N_A.
- FINAL_GATE de la 211 — LIVRABLE_HOLD : `factual_validation` et `decision_scientifique` en HOLD ; DRIFT_NONE ; 0 incident ; 0 invitation.
- FINAL_GATE de la 213 — LIVRABLE_OK : toutes les clauses PASS ; `canonical_model` = PASS en mode DÉGRADÉ ; DRIFT_NONE ; 0 incident ; 0 invitation ; 1.1798 USD.
- Couverture des preuves en 218 — AUCUNE expérience valide relue (session de désignation, quota 0) ; 88 expériences valides NON relues ni écartées (66 à 334) ; `couverture_preuves` = N_A ; cinq STATUTS PÉRIMÉS signalés (334, 335, 334, 249, 66 déclarées « invalides » par des agents alors que le registre porte EXPERIMENT_VALID) — même incohérence de vocabulaire que 208–213, sans effet scientifique.
- FINAL_GATE de la 218 — LIVRABLE_HOLD : SEUL bloquant `inference_validation` (deux inférences opérationnelles non résolues : infi-8-livrable-1, infi-8-livrable-2) ; `decision_scientifique` et `factual_validation` PASS (P1 = NON_CONCLUANTE rendue par l'Assembleur du livrable, décision recevable) ; `final_format` PASS ; `active_question_alignment` ALIGNED ; DRIFT_NONE ; 0 incident ; 0 invitation ; 96 appels (1.0063 USD) + 14 recherches (0.1120 USD) = 1.1183 USD.
- Couverture des preuves en 219 — 1 expérience valide relue (335) ; 88 expériences valides NON relues ni écartées (66 à 334) ; `couverture_preuves` = N_A ; trois STATUTS PÉRIMÉS signalés (79 et 262 ×2 déclarées « invalides » par des agents alors que le registre porte EXPERIMENT_VALID).
- FINAL_GATE de la 219 — LIVRABLE_OK : toutes les clauses PASS ; `canonical_model` = PASS en mode DÉGRADÉ (CANONICAL_MODEL_INVALID au démarrage, 8 acteurs bruités retirés) ; `mission_conflict` résolu par ANGLE_CHANGE_ACCEPTED (nouvelle question active) ; `decision_scientifique` PASS (P1 = INVALIDE_METHODOLOGIQUEMENT, décision recevable) ; DRIFT_NONE ; 0 incident ; 0 invitation ; 229 appels (2.1775 USD) + 4 recherches (0.0320 USD) = 2.2095 USD.

## Chapitre 14 — banc 335 : trois tâches, deux ordres appariés, rejeu RARE (mission 213, relu en 218 et 219)
Structure et fonctionnement : expérience 335 (EXPERIMENT_VALID, dev-20261208-174743-549068/sortie), 32 cellules (2 ordres × 2 régimes de rejeu × 8 graines), trois tâches A, B, C ; ORDRE_POSITIONS = {"fixe": ["A","B","C"], "permute": ["C","B","A"]} ; `mesurer_retention` prend `seq[0]` et n'est appelée qu'une fois, après la dernière phase ; rejeu en slot DANS le pas (`n_pas__rare == n_pas__nul` par construction).
Propriétés testées et résultats :
- Identité de tâche entre ordres des clés `retention_pos*` — RÉFUTÉE (219, R251/R254) : `retention_pos1` = A en fixe et C en permuté ⇒ les deux « 8/8 » portent sur des tâches DIFFÉRENTES.
- Budget d'état apparié de 335 — RÉFUTÉ (219) : `n_pas_effectues` = 600 sur 32/32 mais `n_rejeu_effectues` = 0 (nul) vs 32–42 (rare) ⇒ ~38 pas SGD de plus en rare ; l'écart rare−nul est CONFONDU avec un budget supérieur.
- Graine publiée par enregistrement (I8) — NON SATISFAIT : `seed` vide sur 32/32.
- `retention_pos3` — 0 exactement sur 32/32 (récence structurelle, chap. 11) ; pos1/pos2 = 0.46–1.23.
- Relecture en 219 — deux lectures par graine (32/32 lignes) + lecture du code exécuté `_candidat.py` ; aucune des quantités de I3 n'est reconstructible depuis 335.
- Statut — EXPERIMENT_VALID au registre ; aucun chiffre de 335 ne porte un verdict de mécanisme.

## Chapitre 15 — banc 336/337 : composition rejeu + projection dure, budget substitué et ordres permutés (mission 219)
Structure et fonctionnement : banc écrit et exécuté en 219 (expérience 337, dev-20261208-204517-255924/sortie, 64 enregistrements primaires) : 2 compositions (rejeu seul en slot / rejeu substitué) × 2 ordres (fixe, permute) × 16 graines appariées 0..15 ; réseau P=17, phase de mesure par tâche entraînée nommée `apres_<tache>` ; compteurs publiés dans des clés suffixées par le nom du bras (`n_pas_<compteur>_<bras>`) ; projection dure active à chaque pas avec dose publiée (`proj_actives_<bras>`, `proj_norme_empechee`). Statut registre : EXPERIMENT_INVALID.
Propriétés testées et résultats :
- Attestabilité du budget substitué par compteurs (I6) — PRODUITE DANS LE FICHIER, NON CERTIFIÉE : `n_pas_sgd_effectues_slot` = `n_pas_sgd_effectues_substitue` = 1800 (valeur unique par bras, 16/16 graines appariées de chaque ordre) ; `n_pas_rejeu` 0 vs 600 ; `n_pas_tache_courante` 1800 vs 1200.
- Lecture intra-ligne des compteurs — RÉFUTÉE (R261/R265/R256) : chaque ligne ne porte que les clés de SON bras (5 noms × 2 instanciations = 10 clés, jamais co-présentes) ; un filtre par bras rend des `None` qui ne sont pas des valeurs calculées.
- Réconciliation des noms (I5) — 9/9 clés `retention_*`/`mse_*` portent un couple (tâche, moment) ; aucune ne porte un nom de rang.
- Phases attestées `apres_<tache>` (I4) — ÉMISES avant mesure dans le code exécuté ; attestabilité possible.
- Dose de projection (I7) — ACTIVE, jamais nulle : `proj_actives` 1115–1161 (fixe slot), 361–444 (fixe substitue), 1150–1166 (permute slot), 431–469 (permute substitue) ; 0/64 zéros ⇒ pas d'échec d'instrument par projection inactive.
- Dose de projection appariée entre compositions — NON : rapport ≈2.65× / 1.75× entre slot et substitue ⇒ dose confondue avec le volume et le mini-lot.
- Quantité de I3 (même tâche par nom, moment apparié) — NON PRODUITE : la moyenne « tâches non-dernières » compare C@A,C@B contre B@A,B@C (zéro tâche commune en slot) ⇒ non appariée (R262/R257).
- Écart substitue − slot sur tâches non-dernières — fixe −0.3141, IC (−0.6549 ; 0.0748), 4/16 ; permute +0.2105, IC (−0.1127 ; 0.5977), 8/16 : le SIGNE S'INVERSE entre ordres, aucun IC n'exclut zéro.
- Écart sur le terme commun A seul — fixe −0.603, IC (−1.2217 ; 0.131), 4/16 ; permute +0.2271, IC (−0.4984 ; 1.0125), 7/16 ; reproduit indépendamment à ±0.001 (sd_d 1.4462/1.400 et 1.6223/1.571).
- Effet d'ordre sur la phase 1 — INERTE (R264) : A@A bit-identique entre ordres ; le facteur ordre n'agit que sur les phases postérieures.
- EMD appariée déclarée avant exécution (I9) — NON DÉCLARÉE ⇒ I10 non applicable et statut de puissance NON PRONONÇABLE ; estimation a posteriori ≈0.77 (n=16) / ≈0.55 (n=32), INVALIDE au sens de I9.
- Contrat de l'expérience — EN GABARITS (noms de tâches non substitués) ⇒ EXPERIMENT_INVALID au registre, aucun chiffre citable comme fait scientifique.
- `instrument_echec=False` — AUTO-DÉCLARÉ par le banc (R267) ; non recalculé par un tiers ⇒ ni confirmé ni infirmé.
- Conclusion autorisée — AUCUNE sur le mécanisme (I11) ; échec = résultat négatif propre sur l'INSTRUMENT.
- Verdict de la session 219 — P1 = INVALIDE_METHODOLOGIQUEMENT (dernière décision : Critique ; 23 décisions) ; LIVRABLE_OK ; DRIFT_NONE ; 2.2095 USD.
