# SYNTHESE-TECHNIQUE — état après mission 249 (banc 348 sous p001)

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
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires et budgets d'état VIVANTS ; témoin 'figee' NON EXÉCUTÉ ; point de calcul LOCALISÉ (197) ; I_s = B − A EXACTEMENT.
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 5 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID) ; 330 (201) INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne ≲ 0.05 ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ, identité additive = ARTEFACT DE MOYENNE ; rejeu→old = −1.6986, rejeu→new = +0.5413.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; `predict` seulement après `_labo.phase('mesure')` ⇒ contraste CUMULATIF (R277).
- Régime « petit » invoqué en 228 — NON VIERGE : c'est le banc certifié 335.
- Statuts périmés récurrents — 270, 271, 330, 333, 340, 342 (23 occurrences en 231) ; 277 et 274 en 234 ; 344 en 236 ; 75 et 237 en 237 ; 239 en 238 ; 241 et 240 en 240 ; aucune en 241 ; UNE en 242 (268) ; UNE en 244 (268) ; UNE en 246 (268) ; UNE en 248 (expérience 249) ; aucune en 249.

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 — tirage {informe, aleatoire, aucun} × rejeu {0,1}, P=17, 16 graines ; 332 — σ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0 ; 335 — trois tâches, ordres appariés A→B→C vs C→B→A, rejeu RARE, 32 cellules (VALID).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; diff_simple ÉTABLIE comme old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée (constante 0.0).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ comme mécanisme de rétention (206) : GEL TOTAL 17/17 paramètres (R220) ; informe ≡ aleatoire (32/32) ⇒ interaction NULLE PAR CONSTRUCTION.
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet non nul mais hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ ÉTABLIE EN POPULATION (R²=0.99955), NON exacte par graine.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; SENS DÉJÀ TRANCHÉ (210) ⇒ I2 interdit de le reproposer ; effet d'ordre et identité de la tâche de départ (218) : inférence RETIRÉE.
- Identité de tâche entre ordres des clés `retention_pos*` de 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32 ⇒ 335 n'est PAS un régime vierge ; sous `n_taches=3`, `pos3` est la tâche COURANTE (R277).

## Chapitre 7 — banc 337, 340, 341, 342, 343, 344
Structure et fonctionnement : 337 (INVALID, 64 enregistrements) ; 340 (VALID, 16 graines × 3 bras) ; 341 (VALID, 16 × 2) ; 342 (VALID, 32 × 3) ; 343 (224 enregistrements = 7 cellules × 32 graines) ; 344 (VALID, 2 bras × 32 graines).
Propriétés testées et résultats :
- 337 — budget substitué PRODUIT mais NON CERTIFIÉ ; dose de projection ACTIVE mais NON APPARIÉE (≈2.65× / 1.75×) ; SIGNE INVERSE entre ordres ; contrat EN GABARITS ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) excluant zéro mais du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé ⇒ prémisse NON TESTABLE.
- 340, budget apparié — SATISFAIT À 0 % mais NON DISCRIMINANT (3200/3200/0) ; colonne `bras` DÉCORATIVE ; corr 0.9997 ⇒ REPRODUCTIBILITÉ, pas généralisation.
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, dispersion 0.459), d_acq NON CERTIFIÉ (0.0913, 14/16, dispersion 1.022 > 0.5) ; confondant `n_exemples_vus` 200 vs 150 PUBLIÉ, NON CONTRÔLÉ.
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs, constant sur 32/32 graines ; sous-puissance 1.459 × ⇒ fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; localisation par écart inter-bras RÉFUTÉE (R277) ; fil rejeu / β / position CLOS sur fait lu.
- 343, code exécuté — `mse_A_apres_A` et `mse_C_pas1` écrites AVANT la phase C ⇒ bit-identiques entre bras PAR CONSTRUCTION ; `beta_rejeu ∈ {0.0, 0.05}` MANIPULÉ ; position textuelle d'une métrique NON SUFFISANTE.
- 344 — non-identifiance VALIDÉE : `mse_A_apres_A` (0.030841) et `mse_C_pas1` (41.377157) bit-identiques sur 32 graines ; `retention_A_apres_3` 33.680822 vs 36.212129 ⇒ les deux premières ne portent AUCUNE conclusion.
- Attribution des trois INVALID (337, 338, 339) (231) — RÉFUTÉE comme imputable au gate ou au nommage : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — memoire-test : p001, candidates sous p002 (345, 346), canal d'exécution, banc 348

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)
Structure et fonctionnement : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; p001 (`hash_runner` e4fb211cee5ebe04) : quatre métriques (acquisition, retention, generalisation, cout), `seeds [0,1,2]`, `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, promotion pareto ; témoins `kv_table` (PLAFOND) et `mlp`. Registre : v001 `executee` (237, `73354cbc42ed1d3c`), v002 `executee` (239, `b45b2333c7f8e03a`), référence courante AUCUNE.
Propriétés testées et résultats :
- P1 de la mission 237 — NON CONCLUANT : 345 et 346 toutes deux EXPERIMENT_INVALID, 0 enregistrement.
- Registre des versions (238) — VIDE à l'issue de 236, 237 et 238.
- p001, structure de phase — ABSENTE : ni `phase`, ni `moment`, ni découpage par position, ni métrique `identifiant_*` ⇒ clauses p002 « moment », « non-égalité », « retention formelle » CRÉATRICES (VALIDÉ).
- 345, motif d'invalidité — `--bras` et `--bruit_test_bits` JAMAIS LUS ⇒ 0 enregistrement.
- 346, motif d'invalidité — `identifiant_<m>` et `n_graines_discordantes_<m>` JAMAIS MESURÉES ⇒ 0 enregistrement.
- 346, câblage — DÉFAUT ÉTABLI : `bruit_test_bits` n'atteint que `generalisation_test` ⇒ bit-égalité NON INTERPRETABLE ; « métrique morte / facteur inerte » RÉFUTÉ comme diagnostic.
- `courbe_retention_pos2` du code de 346 — `None` : « la courbe démarre à 0.0 » RÉFUTÉ ; défauts `motifs_par_tache=3`, `pas_par_tache=4` CONTRAIRES à I5.
- Contrôle de non-égalité binaire — INSUFFISANT : trois indicateurs (inerte / saturée / résolution insuffisante) + TRAÇABILITÉ du câblage facteur→métrique ; identifiance à évaluer sur la GRILLE COMPLÈTE.
- Triplet (granularité, n_graines, effet_min_detectable) comme condition SUFFISANTE — RÉFUTÉ ; MDES sous 346 ≈ 0.08 (ordre de grandeur) ; conditions (a)–(g) ÉNONCÉES, AUCUNE DÉMONTRÉE ; p002 NON GELÉ (R268).
- Canal d'exécution du prototype (238) — ÉTABLI : les agents ne modifient QUE `code.py` via `soumettre_candidature` ; le runner est la SEULE source de vérité ; aucun point d'écriture de métriques dans l'interface.
- Candidate « écrire les métriques après chaque pas » — RÉFUTÉE : critère INATTEIGNABLE ; « difficulté réelle = procédurale (canal) » NON PROUVÉE (`inf-1-Concepteur-1` OUVERTE).
- Quota de soumissions — 0 en 238 ; 239 : 1/6 ; 241 : 3/6 disponibles, AUCUNE consommée ; 242, 244, 246, 248 : 0 ; 247 : 6/6 disponibles, AUCUNE consommée (quota NON BLOQUANT) ; 249 : 1/6 puis 3/6 consommées, les DEUX soumissions en ÉCHEC D'INFRASTRUCTURE (« aucun fichier .py produit », tours 3 et 6).
- Non-informativité de p001 (246) — ÉTABLIE dans son périmètre strict : la difficulté réelle n'est PAS d'obtenir le statut `evaluee` mais la non-informativité de p001 (quatre scalaires sans dimension graine ; `retention` = 1.0 sur toutes les graines ne discrimine rien) ; la saturation est DÉCLARÉE, PAS observée ⇒ « la difficulté réelle EST la difficulté de la tâche » LAISSÉE HORS PÉRIMÈTRE.

### Mission 239 — candidate à table bornée + éviction LRU sous p001 (v002)

Structure et fonctionnement : `code.py` modifié en table de paires à capacité bornée avec éviction LRU, paramètre `capacite` (4 paires / ≥12 paires), contraste apparié par graine (I4, R278) ; une seule soumission consommée.
Propriétés testées et résultats :
- v002 `executee` (code `b45b2333c7f8e03a`), AUCUNE entrée `evaluee`, référence courante AUCUNE ⇒ I8(i) NON SATISFAIT ; aucun échec au runner.
- Matrice de performance par graine — ABSENTE (4 métriques SCALAIRES) ⇒ I8(ii) NON SATISFAIT ; contraste `retention`(4) < `retention`(≥12) NON TESTÉ.
- I6 (vivacité de `capacite`) NON TESTABLE ; « facteur inerte » NON PRONONÇABLE ⇒ NON TESTÉ ; I7 NON VÉRIFIABLE.
- `retention` = 1.0 sur v002 — TROIS CAUSES INDISCERNABLES ⇒ NON CONCLUANT ; « précision 1-NN triviale » = PLAFOND DÉCLARÉ, PAS UNE BORNE DÉMONTRÉE.
- Branche 3 d'I9 retenue ⇒ sous-fil CLOS ; cause structurelle = ARTEFACT SCALAIRE sans dimension graine × capacité.
- Décision P1 de la 239 — AUCUNE ⇒ LIVRABLE_HOLD ; 0,7361 USD.

### Mission 247 — faisabilité d'un chemin d'exécution des trois baselines sur p001

Structure et fonctionnement : p001 gelé ; trois baselines déclarées dans PROTOTYPE.md sous forme de trois CHEMINS DE RÉPERTOIRES (`eval/baselines/mlp/`, `rejeu/`, `kv_table/`), SANS nom de module Python importable ; interface décrite comme contrat `code.py` → `eval/runner.py`. Quota : 6/6 disponibles, aucune consommée.
Propriétés testées et résultats :
- `lire_prototype(memoire-test)` — référence courante AUCUNE ; v001 et v002 `executee` ; aucune `evaluee` ; baselines = trois chemins de répertoires.
- `decrire_experience` — 13 scripts disponibles + 6 non disponibles ; AUCUN ne désigne `mlp/`, `rejeu/`, `kv_table/`.
- `verifier_fait_interface(ou_sont_les_scripts)` — le code soumis s'exécute UNE SEULE FOIS dans `experiences_labo/dev-*` et n'est JAMAIS ajouté à `banc/`.
- `verifier_fait_interface(quota_soumissions)` — 6/6 disponibles ⇒ le quota n'est PAS le blocage.
- Chemin d'exécution des trois baselines sur p001 — NON ATTESTÉ : clôture sur l'issue (iii) d'I8 PAR DÉFAUT D'ATTESTATION, requalifiée « absence d'INSTRUMENT EXPOSÉ AUX AGENTS ».
- Voie « banc soumis importe les baselines » — RETIRÉE : un échec d'import serait INVALID/EXECUTED_UNVALIDATED ; 345 et 346 INVALID à 0 enregistrement ⇒ non opposables.
- Voie « banc soumis réimplémente les baselines » — FERMÉE PAR L'INVARIANT (I4), PAS PAR LA TECHNIQUE.
- Porte (d) « une synthèse d'agent atteste l'absence d'exécution » — TESTÉE SANS TRACE : document de SECONDE MAIN ⇒ « refermée » NON retenu.
- Porte (a) « point d'entrée de runner exposé par l'opérateur » — NON TESTÉE POSITIVEMENT.
- Précisions par graine 0/1/2 — NON TESTÉES : aucun triplet n'existe ; plafond nominal 1.0 DÉCLARÉ, NON INSTANCIÉ.
- `cout` par graine — NON TESTÉ : aucune valeur observée.
- Grille de plausibilité 1/12 — ÉNONCÉE, NON APPLIQUÉE.
- Contrôles consignés pour toute collecte future — quatre : moment de `retention` ; non-mélange des mécanismes ; plausibilité d'ordre de grandeur ; cohérence de grille (précision dans [0,1] ; `cout` entier positif croissant).
- Décision P1 de la 247 — NON_CONCLUANTE ; LIVRABLE_OK ; DRIFT_NONE ; 0,7696 USD.
- Couverture des preuves (247) — AUCUNE expérience relue ; 72 identifiants non relus (66 à 344).
- Convergence indépendante en 247 — AUCUNE : mêmes retours d'outil ⇒ RÉPÉTITION, PAS VALIDATION CROISÉE.

### Mission 248 — désignation de la suite (bilan + novelty-check, proposition 249)

Structure et fonctionnement : mission de DÉSIGNATION pure ; bilan sur les sources vivantes, novelty-check sourcé par recherche web, écriture de la proposition 249.
Propriétés testées et résultats :
- Acquis expérimental nouveau en 248 — AUCUN ; couverture des preuves nulle (66 non relues, 66 à 344).
- Novelty-check de la 248 — OBTENU et SOURCÉ : 12 recherches, 14 vérifications ; cinq sources [CLAIM_SUPPORTE] neuves (alphaXiv 2504.04560 ; arXiv:2307.05747 ; arXiv:2511.19794 ; MDPI 2504-4990/8/7/212 ; arXiv:2512.16871 et De Lange et al.) ; une [URL_OK] ; UNE [URL_NON_CONFIRMEE] (OneNoughtOne, 403).
- Revendication du novelty-check — SITUATION, PAS INTERDICTION : le SENS « charge/recouvrement dégradent la récupération » est DÉJÀ TRANCHÉ ⇒ reste ouverte la LOCALISATION sur `memoire-test`.
- Décision P1 de la 248 — SOUTENUE ; FINAL_GATE LIVRABLE_HOLD (`infi-8-livrable-1`).
- Correction d'arbitre consignée (248) — « une inférence opérationnelle non prouvée se réécrit en RECOMMANDATION ».
- Contrôle de dérive (248) — DRIFT_NONE ; 24 MODEL_OK ; aucun incident ; 1,0639 USD.
- Statut périmé relevé en 248 — expérience 249 déclarée invalide par la Critique alors que le registre la donne EXPERIMENT_VALID (R231).
- Convergence indépendante en 248 — AUCUNE revendiquée.

### Mission 249 — banc 348 : rétention par position vs recouvrement sous p001

Structure et fonctionnement : banc soumis sous p001 (`hash_runner` e4fb211cee5ebe04, `seeds [0,1,2]`), motifs binaires à recouvrement contrôlé (bits partagés = paramètre du banc), grille fixée d'avance à 7 exécutions (1 principale sans argument + recouvrement ∈ {0,4,8} + `n_taches` ∈ {3,5} + 1 témoin `temoin_canal`), `apprendre` par pas, `repondre` par position, mesure après le dernier `apprendre` (I10). Le banc recalcule `retention_pos1..3` (précision par position, dans [0,1]) et publie en regard `retention_pos1..3_mse` et `retention_agregee_p001` (I5). Artefact : expérience **348**, dossier `experiences_labo/dev-20261209-195823-444916`, SHA256 du manifeste `ec55ac65c19b9b02211d8e0b99f4e33970fadfb63c59e1c678d0d10c3811bf35`, **EXPERIMENT_VALID**, 18 enregistrements, régime B (EXPLORATION).
Propriétés testées et résultats :
- Validité de l'artefact 348 — VALIDÉ : contrat vérifié mécaniquement, phases attestées, métriques mesurées au bon moment ; bornes [0,1] vérifiées sur `retention_pos1..3` et `retention_agregee_p001` (I12) ; valeurs observées 0.0 / 0.25 / 0.5 / 0.75 / 1.0.
- Définition de `retention_pos<k>` déclarée au contrat (inf-4) — VALIDÉ : précision par position publiée sous clés DISTINCTES et bornées, séparée de la MSE (`retention_pos1..3_mse`) ; l'agrégat p001 (`retention_agregee_p001`) est rapporté EN REGARD, jamais substitué (I5). Point faible subsistant : l'interprétation de la sortie de `repondre` reste NON DOCUMENTÉE.
- « `retention_pos_finale` = dernière position ANTÉRIEURE » — RÉFUTÉ : sur les 9 lignes `n_taches=3`, `retention_pos_finale` est IDENTIQUE à `retention_pos3` (code relu : `ret_final = retention[n_taches]`) et `retention_agregee_p001` = moyenne `range(1, n_taches)` = pos1..pos2 ⇒ sous `n_taches=3`, pos3 est la tâche COURANTE (R277 reconduit).
- « La mémoire érode les tâches antérieures » — RÉFUTÉ comme conclusion de 348 (inf-5 vérifiée) : 348 appuie « le rappel de la tâche la plus récente chute avec le recouvrement » ; les deux énoncés sont des FAITS DIFFÉRENTS.
- `retention_pos3` par graine à `n_taches=3` — DÉCROÎT avec le recouvrement : rec 0 = 0.50 / 1.00 / 0.50 ; rec 4 = 0.50 / 0.75 / 0.75 ; rec 8 = 0.00 / 0.25 / 0.00 (graines 0/1/2) ⇒ courbe par graine NON CONSTANTE : critère (i) de la mission SATISFAIT, le banc est INFORMATIF.
- Pente de `retention_pos_finale` vs recouvrement en contraste apparié par graine (I6) — NON CONCLUANTE au sens d'I7 : la réserve écrite d'avance est CONFIRMÉE ; `pos2` a une pente de SIGNE OPPOSÉ sur graine 1 (+0.03125) et l'IC de l'agrégat pos1..pos2 TOUCHE zéro ⇒ échec d'I7 ATTENDU (arXiv:2511.19794), pas un échec du montage.
- Diagnostic A1 (rétention constante à recouvrement élevé + `acquisition` chutant) — NON OBSERVÉ : la rétention n'est pas constante à rec 8.
- Diagnostic A4 (`acquisition` = 1.0 même à recouvrement 8) — NON OBSERVÉ : `acquisition_pos3` = 0.5 à rec 8.
- `acquisition_pos3` = 0.5 à rec 8 avec pos1/pos2 ≥ 0.75 — FAIT MAJEUR NON EXPLIQUÉ : il affaiblit toute lecture en termes de rétention ; `acquisition`@8 est une lecture de DIAGNOSTIC, non décisionnelle (I6).
- Clause I11 (`n_bits_communs_effectifs`, compteur de recouvrement effectif) — NON PUBLIÉE : absente de l'inventaire de 348 (vérifié) ⇒ I11 reste DÉCLARATIVE, non servie.
- Témoin canal — NON SATISFAIT : `temoin_canal` constant à 1, aucune seconde valeur distincte exécutée dans le cycle.
- Statut de p001 après 348 — INCHANGÉ : aucune version `evaluee`, référence courante AUCUNE ; 348 est un artefact de BANC (régime B), pas une version du prototype ; aucun résultat exploratoire n'est présenté comme preuve qualifiée (I2).
- Décision P1 de la 249 — SOUTENUE (14 décisions, deux NON_TESTEE intermédiaires, dernière par le Concepteur) ; FINAL_GATE **LIVRABLE_HOLD** (bloquant : `inference_validation`, `inf-6-Concepteur-1` OUVERTE) ; DRIFT_NONE.
- Incidents de la 249 — DEUX échecs d'infrastructure « DÉVELOPPEMENT SANS CODE EXÉCUTABLE » (tours 3 et 6) ; quota passé à 3/6 ; ARRÊT AUTOMATIQUE de la session après le second ⇒ aléa NON scientifique.
- H433 (mécanisme « bascule de voisinage », bruit fixe) — NON TESTÉE : enregistrée, aucun artefact exécuté ⇒ ne fonde aucune conclusion.
- Prédicat « la fraction mal rattachée croît avec `bruit_test_bits` » — RETIRÉ (tautologie) : `dist_moy_intra_motif_bruite` est une fonction déterministe de `bruit_test_bits` (4.0 partout avec bruit=4) ⇒ le prédicat croît par construction ; simplification « bruit ∈ {2,4,6} » RETIRÉE par son auteur.
- Coût et volume (249) — 0,7874 USD (83 appels deepseek, 0 recherche web, 0 appel en échec).

## Chapitre 9 — désignations et missions de décision 238, 240, 242, 244, 246, 248

Structure et fonctionnement : missions de désignation pure (quota de développement 0, aucune exécution) ; bilan sur les sources vivantes, novelty-check par recherche web, écriture de la proposition suivante.
Propriétés testées et résultats :
- 238 → proposition 239 — P1 SOUTENUE (sept décisions) ; LIVRABLE_HOLD (`inference_validation`) ; 0,7451 USD.
- 240 → proposition 241 — P1 SOUTENUE (onze décisions) ; HOLD (`inf-2-Critique-1`) ; 0,5207 USD.
- 242 → proposition 243 — P1 SOUTENUE (quinze décisions) ; HOLD (`infi-8-livrable-1`) ; 0,6779 USD.
- 244 → proposition 245 — P1 SOUTENUE (trois décisions) ; LIVRABLE_OK, DRIFT_NONE ; 0,9937 USD.
- 246 → proposition 247 — P1 SOUTENUE (quatre décisions) ; LIVRABLE_OK, DRIFT_NONE ; inférence principale VÉRIFIÉE pour son noyau ; 1,2598 USD.
- 248 → proposition 249 — P1 SOUTENUE (treize décisions) ; LIVRABLE_HOLD (`infi-8-livrable-1`) ; DRIFT_NONE ; 1,0639 USD.
- Novelty-checks — OBTENUS à chaque fois (21, 6, 3+5 ressources, 22, 27 recherches) : [CLAIM_SUPPORTE] Avalanche (arXiv:2104.00405), CLEVA-Compass (arXiv:2110.03331), arXiv:2602.16763, Renndoerfer, Lakens, AGP (αc ≈ 0.138·N) ; ÉCARTÉES : OneNoughtOne [403], Auckland [403], AI-AGENT-Skills [404], FeynmanWiki [404].
- Portée — AUCUN résultat expérimental nouveau dans ces six sessions.

## Chapitre 10 — discipline de clôture anti-entonnoir (239, 247, 249)
Structure et fonctionnement : missions d'exécution sous protocole gelé, clause de clôture écrite d'avance (issues énumérées, fil clos à l'une d'elles).
Propriétés testées et résultats :
- Clôture sur clause écrite d'avance — APPLIQUÉE trois fois : 239 (branche 3 d'I9) ; 247 (issue (iii) d'I8, défaut d'attestation) ; 249 (issue (v) d'I7 : « mesure lisible, pouvoir discriminant insuffisant à 3 graines », successeur = MONTÉE EN GRAINES du runner, PAS un quatrième banc).
- « Le mode d'échec observé n'est pas celui prévu » — RÉFUTÉ en 239 ; « contraste non mesurable PAR CONSTRUCTION » — LAISSÉE OUVERTE.
- « Une recommandation n'est pas un fait » — CONFIRMÉ (248) ; « un résultat négatif propre ferme un axe » — APPLIQUÉ.
- Fil 247 (baselines de p001) — CLOS sur l'issue (iii) : aucune cinquième désignation ; évaluation d'une candidate DIFFÉRÉE faute d'instrument, nommée comme telle.
- Fil « rendre p001 informatif » — PREMIER ACQUIS POSITIF en 249 : le banc 348 produit une courbe PAR GRAINE non constante qui distingue les conditions de recouvrement ⇒ la non-informativité de p001 n'est plus un constat sans issue ; le pouvoir discriminant reste toutefois INSUFFISANT à 3 graines (I7).
