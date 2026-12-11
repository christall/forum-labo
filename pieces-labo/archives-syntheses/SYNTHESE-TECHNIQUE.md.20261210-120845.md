# SYNTHESE-TECHNIQUE — état après mission 252 (désignation de la suite : proposition 253)

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.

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
- Fil dose/collapse — RÉFUTÉ comme voie (272) ; audit contrat↔metrics.json CLOS (284/286/287/289 VALID ; 285/288 INVALID) ; fil granularité CLOS faute d'expérience valide.
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires et budgets VIVANTS ; point de calcul LOCALISÉ (197) ; I_s = B − A EXACTEMENT.
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 5 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID) ; 330 (201) INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne ≲ 0.05 ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ ; rejeu→old = −1.6986, rejeu→new = +0.5413.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; contraste CUMULATIF (R277) ; régime « petit » NON VIERGE (= 335).
- Statuts périmés récurrents — 270, 271, 330, 333, 340, 342 (23 en 231) ; 277 et 274 en 234 ; 344 en 236 ; 75 et 237 en 237 ; 239 en 238 ; 241 et 240 en 240 ; aucune en 241 ; UNE en 242, 244, 246 (268) ; UNE en 248 (249) ; aucune en 249 ; DEUX en 251 (348 et 280).

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 — tirage {informe, aleatoire, aucun} × rejeu {0,1}, P=17, 16 graines ; 332 — σ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0 ; 335 — trois tâches, ordres appariés A→B→C vs C→B→A, rejeu RARE, 32 cellules (VALID).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; diff_simple = old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée.
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ (206) : GEL TOTAL 17/17 (R220) ; informe ≡ aleatoire (32/32).
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ EN POPULATION (R²=0.99955).
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; SENS DÉJÀ TRANCHÉ (210) ; effet d'ordre (218) : inférence RETIRÉE.
- Identité de tâche entre ordres dans 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide 32/32 ; `retention_pos3` = 0 sur 32/32 ⇒ PAS un régime vierge ; pos3 = tâche COURANTE (R277).

## Chapitre 7 — banc 337, 340, 341, 342, 343, 344
Structure et fonctionnement : 337 (INVALID, 64 enr.) ; 340 (VALID, 16 × 3) ; 341 (VALID, 16 × 2) ; 342 (VALID, 32 × 3) ; 343 (7 cellules × 32 graines) ; 344 (VALID, 2 bras × 32).
Propriétés testées et résultats :
- 337 — budget substitué PRODUIT mais NON CERTIFIÉ ; dose NON APPARIÉE (≈2.65× / 1.75×) ; SIGNE INVERSE entre ordres ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé.
- 340, budget apparié — SATISFAIT À 0 % mais NON DISCRIMINANT (3200/3200/0) ; colonne `bras` DÉCORATIVE ; corr 0.9997 = REPRODUCTIBILITÉ.
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, disp. 0.459) ; d_acq NON CERTIFIÉ (0.0913, 14/16, disp. 1.022) ; confondant `n_exemples_vus` PUBLIÉ, NON CONTRÔLÉ.
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs (32/32) ; sous-puissance 1.459 × ⇒ fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; localisation inter-bras RÉFUTÉE (R277) ; fil rejeu/β/position CLOS sur fait lu.
- 343, code exécuté — `mse_A_apres_A` et `mse_C_pas1` écrites AVANT la phase C ⇒ bit-identiques PAR CONSTRUCTION ; position textuelle NON SUFFISANTE.
- 344 — non-identifiance VALIDÉE : deux métriques bit-identiques sur 32 graines ; `retention_A_apres_3` 33.680822 vs 36.212129 ⇒ seules ces dernières portent une conclusion.
- Attribution des trois INVALID (337, 338, 339) — RÉFUTÉE comme imputable au gate : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — memoire-test : p001, candidates sous p002 (345, 346), canal d'exécution, bancs 348 et 350

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)
Structure et fonctionnement : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; p001 (`hash_runner` e4fb211cee5ebe04) : quatre métriques (acquisition, retention, generalisation, cout), `seeds [0,1,2]`, `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, promotion pareto ; témoins `kv_table` (PLAFOND) et `mlp`. Registre : v001 `executee` (237), v002 `executee` (239, `b45b2333c7f8e03a`), référence courante AUCUNE.
Propriétés testées et résultats :
- P1 de la mission 237 — NON CONCLUANT : 345 et 346 toutes deux EXPERIMENT_INVALID, 0 enregistrement.
- Registre des versions (238) — VIDE à l'issue de 236, 237 et 238.
- p001, structure de phase — ABSENTE : ni `phase`, ni `moment`, ni découpage par position, ni `identifiant_*` ⇒ clauses p002 « moment », « non-égalité », « retention formelle » CRÉATRICES (VALIDÉ).
- 345 — `--bras` et `--bruit_test_bits` JAMAIS LUS ⇒ 0 enregistrement.
- 346 — `identifiant_<m>` et `n_graines_discordantes_<m>` JAMAIS MESURÉES ⇒ 0 enregistrement.
- 346, câblage — DÉFAUT ÉTABLI : `bruit_test_bits` n'atteint que `generalisation_test` ⇒ bit-égalité NON INTERPRETABLE ; « métrique morte » RÉFUTÉ comme diagnostic.
- `courbe_retention_pos2` du code de 346 — `None` ; défauts `motifs_par_tache=3`, `pas_par_tache=4` CONTRAIRES à I5.
- Contrôle de non-égalité binaire — INSUFFISANT : trois indicateurs (inerte / saturée / résolution) + TRAÇABILITÉ du câblage ; identifiance sur la GRILLE COMPLÈTE.
- Triplet (granularité, n_graines, MDES) comme condition SUFFISANTE — RÉFUTÉ ; MDES sous 346 ≈ 0.08 ; conditions (a)–(g) ÉNONCÉES, AUCUNE DÉMONTRÉE ; p002 NON GELÉ (R268).
- Canal d'exécution (238) — ÉTABLI : seul `code.py` est modifiable ; le runner est la SEULE source de vérité.
- « Écrire les métriques après chaque pas » — RÉFUTÉE ; « difficulté réelle = procédurale » NON PROUVÉE (`inf-1-Concepteur-1` OUVERTE).
- Quota — 239 : 1/6 ; 241 : 3/6, AUCUNE consommée ; 247 : 6/6, AUCUNE consommée ; 249 : DEUX soumissions en ÉCHEC D'INFRASTRUCTURE (tours 3 et 6).
- Non-informativité de p001 (246) — ÉTABLIE : la difficulté réelle n'est PAS le statut `evaluee` mais la non-informativité de p001 ; saturation DÉCLARÉE, PAS observée.

### Mission 239 — candidate à table bornée + éviction LRU sous p001 (v002)
Structure et fonctionnement : `code.py` en table de capacité bornée avec éviction LRU, `capacite` (4 / ≥12 paires), contraste apparié par graine (I4, R278).
Propriétés testées et résultats :
- v002 `executee`, AUCUNE `evaluee`, référence courante AUCUNE ⇒ I8(i) NON SATISFAIT.
- Matrice par graine ABSENTE ⇒ I8(ii) NON SATISFAIT ; contraste capacité NON TESTÉ ; I6 NON TESTABLE ; I7 NON VÉRIFIABLE.
- `retention` = 1.0 — TROIS CAUSES INDISCERNABLES ⇒ NON CONCLUANT ; plafond DÉCLARÉ.
- Sous-fil CLOS (branche 3 d'I9) ; P1 sans décision ⇒ LIVRABLE_HOLD ; 0,7361 USD.

### Mission 247 — faisabilité d'un chemin d'exécution des trois baselines sur p001
Structure et fonctionnement : p001 gelé ; trois baselines déclarées comme trois CHEMINS DE RÉPERTOIRES sans nom de module importable ; quota 6/6, aucune consommée.
Propriétés testées et résultats :
- Chemin d'exécution des baselines sur p001 — NON ATTESTÉ : clôture sur l'issue (iii) d'I8 PAR DÉFAUT D'ATTESTATION ⇒ « absence d'INSTRUMENT EXPOSÉ AUX AGENTS ».
- `lire_prototype` / `decrire_experience` / `ou_sont_les_scripts` — aucun ne désigne les baselines ; le code soumis n'est jamais ajouté à `banc/`.
- Voie « banc soumis importe » — RETIRÉE ; voie « réimplémente » — FERMÉE PAR L'INVARIANT (I4).
- Porte (d) synthèse d'agent — SECONDE MAIN ⇒ « refermée » NON retenu ; porte (a) — NON TESTÉE POSITIVEMENT.
- Précisions par graine 0/1/2 et `cout` — NON TESTÉS ; grille 1/12 ÉNONCÉE, NON APPLIQUÉE ; quatre contrôles consignés pour toute collecte future.
- P1 NON_CONCLUANTE ; LIVRABLE_OK ; DRIFT_NONE ; 0,7696 USD ; AUCUNE convergence indépendante.

### Mission 248 — désignation de la suite (proposition 249)
Propriétés testées et résultats :
- Acquis expérimental nouveau — AUCUN ; couverture des preuves nulle.
- Novelty-check — OBTENU et SOURCÉ (12 recherches, 14 vérifications ; cinq [CLAIM_SUPPORTE] neuves ; une [URL_NON_CONFIRMEE]) ; le SENS « charge/recouvrement dégradent la récupération » DÉJÀ TRANCHÉ ⇒ LOCALISATION sur `memoire-test` reste ouverte.
- P1 SOUTENUE ; LIVRABLE_HOLD (`infi-8-livrable-1`) ; 1,0639 USD ; « une inférence opérationnelle non prouvée se réécrit en RECOMMANDATION ».
- Statut périmé — expérience 249 déclarée invalide alors que le registre la donne VALID (R231).

### Mission 249 — banc 348 : rétention par position vs recouvrement sous p001
Structure et fonctionnement : banc soumis sous p001 (`seeds [0,1,2]`), motifs à recouvrement contrôlé, grille fixée d'avance à 7 exécutions (rec ∈ {0,4,8}, `n_taches` ∈ {3,5}, 1 témoin `temoin_canal`), mesure après le dernier `apprendre` (I10) ; recalcule `retention_pos1..3` et publie en regard `retention_pos1..3_mse` et l'agrégat p001. Artefact : expérience **348**, `dev-20261209-195823-444916`, SHA256 `ec55ac65c19b9b02211d8e0b99f4e33970fadfb63c59e1c678d0d10c3811bf35`, **EXPERIMENT_VALID**, 18 enregistrements, régime B.
Propriétés testées et résultats :
- Validité de 348 — VALIDÉ : contrat vérifié, phases attestées, bornes [0,1] (I12) ; valeurs 0.0 / 0.25 / 0.5 / 0.75 / 1.0.
- `retention_pos<k>` au contrat (inf-4) — VALIDÉ : clés DISTINCTES et bornées, séparées de la MSE ; point faible : sortie de `repondre` NON DOCUMENTÉE.
- « `retention_pos_finale` = dernière position ANTÉRIEURE » — RÉFUTÉ : identique à `retention_pos3` sur les 9 lignes nt=3 ; l'agrégat = moyenne pos1..pos2 ⇒ pos3 = tâche COURANTE (R277).
- « La mémoire érode les tâches antérieures » — RÉFUTÉ comme conclusion de 348 (inf-5 vérifiée).
- `retention_pos3` par graine — DÉCROÎT : rec 0 = 0.50/1.00/0.50 ; rec 4 = 0.50/0.75/0.75 ; rec 8 = 0.00/0.25/0.00 ⇒ courbe NON CONSTANTE : banc INFORMATIF (critère (i) SATISFAIT).
- Pente en contraste apparié (I6) — NON CONCLUANTE au sens d'I7 : `pos2` de SIGNE OPPOSÉ graine 1 (+0.03125), IC de l'agrégat TOUCHE zéro ⇒ échec ATTENDU (arXiv:2511.19794).
- Diagnostics A1 et A4 — NON OBSERVÉS ; `acquisition_pos3` = 0.5 à rec 8 : fait majeur NON EXPLIQUÉ, lecture de DIAGNOSTIC seulement.
- Clause I11 (`n_bits_communs_effectifs`) — NON PUBLIÉE ⇒ DÉCLARATIVE, non servie.
- Témoin canal — NON SATISFAIT (`temoin_canal` constant à 1).
- Statut de p001 après 348 — INCHANGÉ : aucune `evaluee`, référence courante AUCUNE.
- P1 SOUTENUE ; LIVRABLE_HOLD (`inf-6-Concepteur-1` OUVERTE) ; DRIFT_NONE ; deux échecs d'infrastructure (quota 3/6) et arrêt automatique.
- H433 — NON TESTÉE ; prédicat « fraction mal rattachée croît avec `bruit_test_bits` » RETIRÉ (tautologie) ; simplification « bruit ∈ {2,4,6} » RETIRÉE ; coût 0,7874 USD.

### Mission 251 — banc 350 : 40 graines, contraste apparié rec 8 vs rec 0 (test de signe-flip exact)
Structure et fonctionnement : banc soumis sous le runner p001 (`hash_runner e4fb211cee5ebe04`), motifs binaires à recouvrement contrôlé, `n_taches = 3`, recouvrement ∈ {0, 8} (rec 4 en diagnostic), graines 0..39, `apprendre` par pas, `repondre` par position ; métrique décisionnelle déclarée `retention_agregee_p001` (moyenne pos1+pos2, pas de 0.125) ; décision par test de permutation à retournement de signe (2ⁿ motifs, p exacte), IC BCa pour la magnitude, ρ en estimation. Régime B (EXPLORATION).
Propriétés testées et résultats :
- Contraste apparié rec 8 − rec 0 sur l'agrégat (nt=3) par signe-flip exact — DISTINGUABLE au sens du test exact (p < 0.05 à n = 40) ; SEUL statut revendiqué : ni « certifié », ni « preuve qualifiée ».
- Portée — LIMITÉE : rien sur la robustesse ; RIEN dans 350 ne mesure l'« érosion » ; appariement par graine de RNG NON CAUSAL (ρ = 0.10270, estimation sans seuil).
- Statut de 350 — EXPERIMENT_VALID au registre, mais session **LIVRABLE_REJECTED** : le gate `claims_experimentales` relève que 350 est citée comme montrant un résultat sans être EXPERIMENT_VALID enregistrée (Concepteur, Documentaliste) ⇒ aucun chiffre de 350 n'est opposable ici.
- Nom `retention_agregee_p001` — EMPRUNT D'IDENTITÉ : à renommer `retention_agregee_350` ; p001 ne contient AUCUNE des métriques du banc.
- Définition de l'agrégat (I5) — RÉFUTÉ : moyenne de pos1 et pos2 (profondeurs 2 et 1) ; ne mesure pas l'érosion de la tâche la plus ancienne.
- Prévision a priori de demi-largeur (I4 : 0.098) — FAUSSE deux fois (R274) : support à 8 atomes, sd héritée non calculée ; valeur descriptive avec la sd observée : 0.0641.
- Couple inter-motifs / intra-motif bruitée par condition (I6(1), R280) — PUBLIÉ : inter DÉCROÎT avec le recouvrement ; intra CONSTANT à 4.0 ⇒ NON INFORMATIF (tautologique).
- Attribution causale « chute d'`acquisition_pos3` portée par l'inter-motifs » — RETIRÉE (R277) : contrôle par construction seulement.
- `retention_pos3` — HORS AGRÉGAT et NON-RÉTENTION (acquisition retardée) ⇒ écartée.
- `retention_pos_finale` comme mesure disponible (I6(2)) — ABSENTE ⇒ I6(2) PARTIELLEMENT NON SATISFAIT.
- Témoin `sans_memoire` — NON INFORMATIF.
- Lecture « effet des nuls / conservatisme » — RETIRÉE : recalcul sans les 4 nuls donne p identique.
- `bruit_test_bits` — EXTENSION NON PUBLIÉE (traçabilité), PAS une rupture de protocole prouvée : p001 déclare `bruit_bits: 2` ; le banc atteste `bruit_bits=2` ET `bruit_test_bits=4`, aucune ligne de metrics ne porte ce dernier.
- I7.γ (runner p001 accepte-t-il `seeds` > 3 ?) — NON TRANCHÉE : p001 déclare `seeds [0,1,2]`, plancher 2⁻³ = 0.125, incapable d'atteindre p < 0.05 ⇒ rattachement à p001 CLOS PAR DÉFAUT D'INSTRUMENT (précédent 247), sauf extension déclarée AVANT exécution.
- Unité d'appariement (graine de RNG vs motif) — OUVERTE : si l'échangeabilité pertinente est celle des motifs, la p actuelle n'est pas la bonne p-value et le verdict changerait ; aucune source lue ne tranche.
- P1 de la 251 — SOUTENUE (24 décisions, dernières par la Critique) ; FINAL_GATE **LIVRABLE_REJECTED** (`claims_experimentales`) ; DRIFT_NONE ; aucun incident ; 1,1119 USD (105 appels, 2 recherches web).
- Couverture des preuves (251) — AUCUNE expérience valide relue ; 95 identifiants non relus ni écartés (66 à 344) ; QUATRE statuts périmés (348 et 280).

### Mission 252 — désignation de la suite (proposition 253) : bilan, novelty-check, clôture de p001
Structure et fonctionnement : mission de décision pure (aucune exécution, quota de développement 0) ; bilan sur les synthèses vivantes et le registre, novelty-check web sourcé pour chaque candidat finaliste, écriture de la proposition 253 ; régime déclaré pour 253 : **A/B** (développement puis exploration sous p002), pas C.
Propriétés testées et résultats :
- Livrable — PRODUIT et FERMÉ : proposition 253 complète et autonome (bloc canonique, marqueurs `<!-- DEBUT PROPOSITION -->` / `<!-- FIN PROPOSITION -->` uniques), P1 **SOUTENUE** rendue par la Critique (11 décisions, toutes SOUTENUE) ; FINAL_GATE **LIVRABLE_OK** ; DRIFT_NONE ; aucun incident ; 0,7867 USD (71 appels, 9 recherches web).
- Acquis expérimental nouveau — AUCUN : aucune expérience soumise, aucun chiffre produit ; les chiffres hérités (dont 350) sont explicitement déclarés NON OPPOSABLES au gate.
- Unité d'échangeabilité (graine de RNG vs motif) — SOURCÉE, NON TRANCHÉE : quatre [CLAIM_SUPPORTE] (permutation appariée exacte NAACL 2022 ; revue Mathematics 2024 §3 ; pseudoréplication BMC Neuroscience 2010 ; guide CASRAI) établissent que le choix de l'unité expérimentale fonde la validité du test, sans trancher notre cas ; une [URL_NON_CONFIRMEE] (HTTP 403) écartée.
- Défaut de mesure de l'agrégat p001 — VÉRIFIÉ POSITIVEMENT : `retention_agregee_p001` = (pos1+pos2)/2 sur **120/120 lignes** ⇒ l'agrégat IGNORE pos3 ; l'amendement « agrégat recalculable, contrôle exécuté » est formulé comme RECOMMANDATION pour 253, non comme fait établi.
- Clôture de p001 comme objet de mesure — DÉCIDÉE en 252 : p001 ne publie ni structure de phase, ni matrice par graine, ni profondeur de l'agrégat ⇒ il ne peut porter ni la rétention par position ni l'érosion ; la suite se place sous p002 (encodeur), première brique d'une représentation apprise.
- Passerelle plus-proche-voisin → encodeur — SOURCÉE : trois [URL_OK] (Encoders and Ensembles for Task-Free CL, arXiv:2105.13327 ; What is the role of memorization in CL, arXiv:2505.17664 ; CL of Long Topic Sequences, ECIR 2022) appuient la distinction clés exactes vs représentation apprise ; aucune ne certifie un résultat de notre montage.
- Couverture des preuves (252) — AUCUNE expérience valide relue (mission dispensée) ; 95 identifiants valides non relus ni écartés (66 à 348).

## Chapitre 9 — désignations et missions de décision 238, 240, 242, 244, 246, 248, 252
Structure et fonctionnement : missions de désignation pure (aucune exécution) ; bilan, novelty-check web, écriture de la proposition suivante.
Propriétés testées et résultats :
- 238 → 239 — P1 SOUTENUE ; HOLD (`inference_validation`) ; 0,7451 USD.
- 240 → 241 — P1 SOUTENUE ; HOLD (`inf-2-Critique-1`) ; 0,5207 USD.
- 242 → 243 — P1 SOUTENUE ; HOLD (`infi-8-livrable-1`) ; 0,6779 USD.
- 244 → 245 — P1 SOUTENUE ; LIVRABLE_OK, DRIFT_NONE ; 0,9937 USD.
- 246 → 247 — P1 SOUTENUE ; LIVRABLE_OK, DRIFT_NONE ; 1,2598 USD.
- 248 → 249 — P1 SOUTENUE ; LIVRABLE_HOLD ; 1,0639 USD.
- 252 → 253 — P1 SOUTENUE (11/11 décisions) ; **LIVRABLE_OK**, DRIFT_NONE, aucun incident ; 0,7867 USD ; aucun acquis expérimental.
- Novelty-checks — OBTENUS (21, 6, 3+5, 22, 27, 9 recherches) ; ÉCARTÉES : OneNoughtOne [403], Auckland [403], AI-AGENT-Skills [404], FeynmanWiki [404], guide de pseudoréplication zubairkhalid [403].
- Portée — AUCUN résultat expérimental nouveau dans ces sept sessions.

## Chapitre 10 — discipline de clôture anti-entonnoir (239, 247, 249, 251, 252)
Structure et fonctionnement : missions d'exécution sous protocole gelé, clause de clôture écrite d'avance ; missions de désignation tenues de déclarer le fil et son critère de clôture.
Propriétés testées et résultats :
- Clôture sur clause écrite d'avance — APPLIQUÉE quatre fois : 239 (branche 3 d'I9) ; 247 (issue (iii) d'I8) ; 249 (issue (v) d'I7 : pouvoir insuffisant à 3 graines ⇒ montée en graines, pas de quatrième banc) ; 251 (issue (α) d'I7 : DISTINGUABLE au sens du test exact).
- « Le mode d'échec observé n'est pas celui prévu » — RÉFUTÉ en 239 ; « contraste non mesurable PAR CONSTRUCTION » — LAISSÉE OUVERTE.
- « Une recommandation n'est pas un fait » — CONFIRMÉ (248, 252) ; « un résultat négatif propre ferme un axe » — APPLIQUÉ.
- Fil 247 (baselines de p001) — CLOS sur l'issue (iii).
- Fil « rendre p001 informatif » — PREMIER ACQUIS POSITIF en 249 ; la 251 ajoute la DISTINGUABILITÉ du contraste, sans mesure de l'érosion ; la 252 CLÔT le rattachement à p001 comme objet de mesure (défaut de mesure vérifié sur 120/120 lignes) et ouvre le fil sous p002.
- Anti-entonnoir (I2) — APPLIQUÉ en 252 : après les missions 249 et 251 sans verdict de qualification et trois missions d'affinage sur p001, la suite est placée sur un front neuf (encodeur sous p002) plutôt qu'un quatrième banc sur p001.
