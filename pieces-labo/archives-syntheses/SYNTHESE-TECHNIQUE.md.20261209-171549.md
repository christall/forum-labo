# SYNTHESE-TECHNIQUE — état après mission 242 (désignation : proposition 243 SOUTENUE, LIVRABLE_HOLD)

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
- Statuts périmés récurrents — 270, 271, 330, 333, 340, 342 (23 occurrences en 231) ; 277 et 274 en 234 ; 344 en 236 ; 75 et 237 en 237 ; 239 en 238 ; 241 et 240 en 240 ; aucune occurrence relevée en 241 ; en 242 : UNE occurrence relevée (268 déclarée invalide par la Critique alors que le registre indique EXPERIMENT_VALID).

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines, témoins 'principal' et 'figee') ; 331 — tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17, 16 graines ; 332 — σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, rejeu FIXÉ ; 335 — trois tâches, ordres appariés A→B→C contre C→B→A, rejeu RARE, 32 cellules (VALID).
Propriétés testées et résultats :
- Clés réellement publiées de 329 — ONZE clés, 128/128 ; diff_simple ÉTABLIE comme old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée (constante 0.0).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ comme mécanisme de rétention (206) : GEL TOTAL 17/17 paramètres (R220) ; informe ≡ aleatoire (32/32) ⇒ interaction NULLE PAR CONSTRUCTION ; gel partiel : AUCUNE dose mesurée.
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet non nul mais hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ ÉTABLIE EN POPULATION (R²=0.99955), NON exacte par graine.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; question de SENS DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de la reproposer sur le SENS ; effet d'ordre et identité de la tâche de départ (218) : inférence RETIRÉE.
- Identité de tâche entre ordres des clés `retention_pos*` de 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32 ⇒ 335 n'est PAS un régime vierge ; sous `n_taches=3`, `pos3` est la tâche COURANTE, le témoin doit porter sur `pos1`/`pos2` (R277).

## Chapitre 7 — banc 337, 340, 341, 342, 343, 344 : composition, mesure conjointe et code exécuté
Structure et fonctionnement : 337 (INVALID, 64 enregistrements) ; 340 (VALID, 16 graines × 3 bras, tanh 6→2, H=16 K=32 taux 0.8) ; 341 (VALID, 16 graines × 2 bras) ; 342 (VALID, 32 graines × 3 bras) ; 343 (224 enregistrements = 7 cellules × 32 graines) ; 344 (VALID, 2 bras × 32 graines).
Propriétés testées et résultats :
- 337, attestabilité du budget substitué — PRODUITE DANS LE FICHIER, NON CERTIFIÉE ; dose de projection ACTIVE mais NON APPARIÉE (≈2.65× / 1.75×) ; SIGNE INVERSE entre ordres ; contrat EN GABARITS ⇒ EXPERIMENT_INVALID.
- 340, question de la mission — NON CONCLUANTE : IC (+0.000166 ; +0.003157) excluant zéro mais du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé ⇒ prémisse NON TESTABLE.
- 340, budget apparié — SATISFAIT À 0 % mais NON DISCRIMINANT (`n_exemples_reinjectes` 3200/3200/0) ; colonne `bras` DÉCORATIVE ⇒ diagnostic « absence d'exécution séparée » RETIRÉ.
- 340, portée des IC (231) — corr 0.9997 ⇒ l'IC mesure la REPRODUCTIBILITÉ, pas la généralisation ; ordre éq < dés < aucun FAIT ÉTABLI mais NON ATTRIBUABLE.
- 341, question de la mission — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, dispersion 0.459), d_acq NON CERTIFIÉ (0.0913, 14/16, dispersion 1.022 > 0.5).
- 341, robustesse et confondant — échec de dispersion ROBUSTE À L'ÉCHELLE ; confondant `n_exemples_vus` 200 vs 150 PUBLIÉ, NON CONTRÔLÉ ; contrôle no-op VALIDÉ.
- 342, compteurs de budget — DÉSAPPARIEMENT STRUCTUREL, constant sur 32/32 graines ; contrastes CONFONDUS ; sous-puissance ÉTABLIE (1.459 ×) ⇒ fixer a priori 32 graines.
- 343, égalité du travail d'apprentissage — RÉFUTÉE (R276) ; localisation du mécanisme par écart inter-bras — RÉFUTÉE (R277) : écart CUMULATIF ; fil rejeu / β / position CLOS sur fait lu.
- 343, code exécuté — `mse_A_apres_A` et `mse_C_pas1` écrites AVANT `_labo.phase("phase_C")` ⇒ bit-identiques entre bras PAR CONSTRUCTION ; `beta_rejeu ∈ {0.0, 0.05}` = coefficient des pas REJOUÉS (MANIPULÉ) ; `beta_effectif` = 0.05 CONTRÔLÉ.
- 343, position textuelle d'une métrique — NON SUFFISANTE : `mse_C_pas1` écrite entre `phase_B` et `phase_C` reste NON INFORMATIVE sur l'effet du rejeu en phase C.
- 344, non-identifiance de deux primaires — VALIDÉ : `mse_A_apres_A` (0.030841) et `mse_C_pas1` (41.377157) bit-identiques entre `rejeu_apparie` et `sans_rejeu` graine 0, sur 32 graines appariées ; `retention_A_apres_3` = 33.680822 vs 36.212129 ⇒ les deux premières ne portent AUCUNE conclusion.
- 343/344, contrôle « cohérence d'échelle inter-runs à nom identique » — RÉFUTÉ comme contrôle de DISCRIMINABILITÉ ; contrôle de VALIDITÉ, HORS PÉRIMÈTRE.
- Attribution des trois INVALID (337, 338, 339) (231) — RÉFUTÉE comme imputable au gate ou au nommage : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — 

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
memoire-test : protocole p001, candidates sous p002 (345, 346) et canal d'exécution

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)
Structure et fonctionnement : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; protocole p001 (`hash_runner` e4fb211cee5ebe04) : quatre métriques nommées (acquisition, retention, generalisation, cout), `seeds [0,1,2]`, `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, promotion pareto ; témoins `kv_table` (PLAFOND) et `mlp`. Registre append-only : v001 `executee` (237, `73354cbc42ed1d3c`), v002 `executee` (239, `b45b2333c7f8e03a`), référence courante AUCUNE.
Propriétés testées et résultats :
- P1 de la mission 237 — NON CONCLUANT : 345 et 346 sont toutes deux EXPERIMENT_INVALID avec 0 enregistrement.
- Registre des versions (238) — VIDE à l'issue de 236, 237 et 238.
- p001, structure de phase — ABSENTE : ni `phase`, ni `moment`, ni découpage par position, ni métrique `identifiant_*`.
- Caractère CRÉATEUR (non correcteur) des clauses p002 « moment », « non-égalité », « définition formelle de retention » — VALIDÉ : p001 ne contient aucun de ces champs.
- 345, motif d'invalidité — `--bras` et `--bruit_test_bits` JAMAIS LUS ⇒ EXPERIMENT_INVALID, 0 enregistrement.
- 346, motif d'invalidité — `identifiant_<m>` et `n_graines_discordantes_<m>` JAMAIS MESURÉES ⇒ EXPERIMENT_INVALID, 0 enregistrement ; son `metrics.json` reste citable comme fait d'ARTEFACT.
- 346, câblage du facteur — DÉFAUT ÉTABLI : `bruit_test_bits` n'atteint que `generalisation_test` ; `acquisition_t3`, `retention_pos1/pos2` utilisent `bruit_bits` fixe ⇒ bit-égalité NON interprétable comme propriété de la métrique.
- « `acquisition_t3` bit-identique = métrique morte / facteur inerte » — RÉFUTÉ comme diagnostic : DÉFAUT DE CÂBLAGE du facteur.
- `courbe_retention_pos2` dans le code exécuté de 346 — `None` : « la courbe démarre à 0.0 dès la phase 1 » est RÉFUTÉ.
- Paramètres par défaut du code de 346 — `motifs_par_tache=3`, `pas_par_tache=4`, CONTRAIRES à I5 (4 et 3) et non déclarés ⇒ violation de contrat.
- `identifiant` / `n_graines_discordantes` dans 346 — calculés sur UN SEUL niveau de bruit ⇒ identifiance INSUFFISANTE ; à évaluer sur la GRILLE COMPLÈTE.
- Contrôle de non-égalité binaire — INSUFFISANT : remplacé par trois indicateurs (inerte / saturée / résolution insuffisante) + condition de TRAÇABILITÉ du câblage facteur→métrique.
- Triplet (granularité, n_graines, effet_min_detectable) comme condition SUFFISANTE — RÉFUTÉ comme suffisant.
- Effet minimal détectable sous 346 — ORDRE DE GRANDEUR ~0.08 ; valeur exacte NON ARRÊTÉE.
- Conditions (a)–(g) du protocole d'évaluation intra-version — EXIGENCES ÉNONCÉES, AUCUNE DÉMONTRÉE.
- p002 — NON GELÉ : aucune clause adossée à une mesure produite (R268).
- Canal d'exécution du prototype (238) — ÉTABLI : les agents ne modifient QUE `code.py` via `soumettre_candidature` ; le runner est la SEULE source de vérité ; l'interface ne comporte AUCUN point d'écriture de métriques ; les quatre métriques de p001 sont produites par le runner.
- Candidate « écrire les métriques après chaque pas » — RÉFUTÉE dans son principe : critère INATTEIGNABLE indépendamment du mécanisme.
- Quota de soumissions — 0 restant en 238 ; 239 : 1/6 ; 241 : 3/6 consommées, corrections 1/2, reste 3, AUCUNE soumission consommée ; 242 : 0/6 (session de décision, quota 0).
- « Difficulté réelle = procédurale (canal) » (238) — NON PROUVÉE par ses prémisses ; `inf-1-Concepteur-1` laissée OUVERTE ; RECOMMANDATION, pas fait.

### Mission 239 — candidate à table bornée + éviction LRU sous p001 (v002)

Structure et fonctionnement : `code.py` modifié en table de paires à capacité bornée avec éviction LRU, paramètre `capacite` (4 paires / ≥12 paires), contraste apparié par graine (I4, R278) ; une seule soumission consommée.
Propriétés testées et résultats :
- Soumission et statut — v002 `executee` (code `b45b2333c7f8e03a`) ; AUCUNE entrée `evaluee` ; référence courante AUCUNE ⇒ I8(i) NON SATISFAIT.
- Exécution au runner — AUCUN échec ⇒ branche I9 « échec au runner » SANS OBJET.
- Matrice de performance par graine — ABSENTE : 4 métriques SCALAIRES, `seeds [0,1,2]`, sans dimension graine ni capacité ⇒ I8(ii) NON SATISFAIT.
- Contraste `retention`(4) < `retention`(≥12) — NON TESTÉ, non mesurable dans la voie actuelle ⇒ I8(iv) NON ÉVALUABLE.
- I6 — vivacité de `capacite` — NON TESTABLE : aucune `_candidat.py` relisible ; `inventaire_experiences(cycle=425)` vide.
- Verdict « facteur inerte » — NON PRONONÇABLE ⇒ vaudrait NON TESTÉ.
- I7 — plausibilité des valeurs — NON VÉRIFIABLE : aucune valeur par graine ; un seul point `cout` = 36.
- `retention` = 1.0 sur v002 — TROIS CAUSES INDISCERNABLES (plafond de tâche / absence d'érosion / mesure avant éviction) ⇒ NON CONCLUANT.
- « Précision 1-NN triviale » (limite p001) — PLAFOND DÉCLARÉ, PAS UNE BORNE DÉMONTRÉE.
- Branche de clôture I9 — TROISIÈME BRANCHE retenue ⇒ sous-fil CLOS, sans quatrième affinage.
- Cause structurelle du NON TESTÉ — l'ARTEFACT SCALAIRE sans dimension graine × capacité.
- Lecture cognitive de « mémoire » — ÉCARTÉE par principe ; LRU/FIFO/CLOCK cités comme PISTE.
- Quatre pistes de protocole non tranchées — matrice tâche×tâche ; bruit ≥6 bits ; ensembles d'exemples différents par capacité ; canal `voir_code` ⇒ NON TESTÉES.
- Décision P1 de la mission 239 — AUCUNE DÉCISION RENDUE au format du gate ⇒ LIVRABLE_HOLD (blocage de livraison).
- Couverture des preuves (239) — AUCUNE expérience valide relue ; 94 identifiants non relus (66 à 344) ; cycle 425 VIDE.
- Coût 239 — 0,7361 USD (99 appels, 0 recherche web, 0 échec) ; DRIFT_NONE, aucun incident.

## Chapitre 9 — désignation de la suite : proposition 239 (mission 238)

Structure et fonctionnement : mission de désignation pure (quota 0) ; bilan sur les sources vivantes, novelty-check par recherche web, écriture de la proposition 239.
Propriétés testées et résultats :
- Décision P1 de la mission 238 — SOUTENUE (sept décisions).
- Complétude de la proposition 239 — ATTESTÉE : `final_format` PASS, `active_question_alignment` ALIGNED, `drift` DRIFT_NONE.
- Novelty-check sourcé — OBTENU : 21 recherches web ; [CLAIM_SUPPORTE] Avalanche (arXiv:2104.00405), arXiv:2312.03309, Beyond Not-Forgetting (NeurIPS 2022), CLEAR (NeurIPS 2021), arXiv:2608.20280, What Eviction Destroys, Rolnick et al. §4.5, CASRAI MDES ; [URL_OK] How Many Seeds Is a Result?, De Lange et al. ; ÉCARTÉE : « Evaluation Protocols for Continual Learning » [URL_NON_CONFIRMEE 403].
- Définition de `retention` dans p001 — PRÉCISÉE (De Lange et al., matrice R(i,j)) : hors diagonale, colonnes j≥2.
- « Définir des métriques de rétention/acquisition » comme question — RÉFUTÉ (déjà standardisé).
- Pré-enregistrement d'une dispersion héritée — RÉFUTÉ : MDES calculé APRÈS exécution (R274).
- Matrice par graine de p001 — JAMAIS OBSERVÉE : fait de protocole, confirmé en 239.
- Gate 238 — LIVRABLE_HOLD sur `inference_validation` (OPERATIONAL).
- Couverture des preuves (238) — 94 valides non relues ; cinq statuts périmés.
- Coût 238 — 0,7451 USD (63 appels, 21 recherches web).

## Chapitre 10 — discipline de clôture anti-entonnoir (mission 239)

Structure et fonctionnement : mission d'exécution unique sous protocole gelé p001, clause de clôture écrite d'avance (I9, trois branches) sur un sous-fil limité à trois missions (237, 238, 239).
Propriétés testées et résultats :
- Clôture sur clause écrite d'avance — APPLIQUÉE : branche 3 d'I9 retenue sur faits d'artefact ⇒ sous-fil CLOS.
- Inférence « le mode d'échec observé n'est pas celui que I9 prévoit » — RÉFUTÉE : aucun échec au runner.
- Inférence « contraste non mesurable PAR CONSTRUCTION » — LAISSÉE OUVERTE : l'établi est l'indisponibilité DANS LA VOIE ACTUELLE.
- « Une recommandation n'est pas un fait » — CONFIRMÉ.
- « Un résultat négatif propre ferme un axe » — APPLIQUÉ.

## Chapitre 11 — désignation de la suite : proposition 241 (mission 240)

Structure et fonctionnement : mission de désignation pure (quota 0) ; bilan sur les sources vivantes, novelty-check par six recherches web, écriture de la proposition 241 : protocole d'évaluation p002-v0 pour `memoire-test` — métriques positionnées, matrice graine × capacité, contraste apparié, traçabilité du câblage facteur→métrique.
Propriétés testées et résultats :
- Décision P1 de la mission 240 — SOUTENUE (onze décisions).
- Complétude de la proposition 241 — ATTESTÉE : `final_format` PASS, ALIGNED, DRIFT_NONE, `mission_conflict` PASS, `canonical_model` PASS ; question exacte 247 caractères.
- Gate 240 — LIVRABLE_HOLD sur `inference_validation` (`inf-2-Critique-1` OUVERTE, OPERATIONAL) ; `couverture_preuves` N_A.
- Inférence de mesurabilité (240) — VÉRIFIÉE : p001 ne publie ni dimension graine ni couple (tâche_source, tâche_cible) ; aucune version `evaluee` ; cycle 425 vide. Portée : MESURABILITÉ.
- `inf-2-Critique-1` (240) — OUVERTE : un contraste nul serait interprétable de trois façons incompatibles (plafond, inertie, renommage).
- Novelty-check (240) — OBTENU, six recherches : [CLAIM_SUPPORTE] MDPI (https://www.mdpi.com/2504-4990/8/7/212) ; αc = p/N ≈ 0.138 (MIT 8.592) ; Chaudhry et al. arXiv:1902.10486 et Lopez-Paz & Ranzato NeurIPS 2017 — la matrice R[i,j] est le STANDARD ; ÉCARTÉES : OneNoughtOne [403], Auckland [403].
- Statut du fil « faire tourner le prototype » — CLOS (239) et NON reproposé.
- Couverture des preuves (240) — aucune relue ; 94 non relues ; trois statuts périmés.
- Coût 240 — 0,5207 USD (50 appels, 6 recherches web).

## Chapitre 12 — exécution du protocole p002-v0 sur memoire-test (mission 241)

Structure et fonctionnement : mission d'exécution sous p002-v0 (matrice graine × capacité, deux témoins I5, contraste apparié + dispersion + saturation I6, moments en position ordinale I7, clôture écrite d'avance I8), prototype exécuté via `repondre()` sans modifier `code.py`. Quota : 3/6 consommées, corrections 1/2, plafond d'exécutions ≤ 10.
Propriétés testées et résultats :
- Exécution effective de p002-v0 — AUCUNE : cinq tours (t4→t8) de textes de contrat, zéro run ; aucune soumission consommée ; cycle 425 VIDE ⇒ toute valeur sur le prototype est INCONNUE.
- Décision P1 de la mission 241 — NON_TESTEE (vingt-quatre décisions, la dernière par la Critique) ; LIVRABLE_OK, DRIFT_NONE, aucun incident.
- `capacite` au sens I4 — NON TESTÉ : p001 relu ce cycle (`hash_runner e4fb211cee5ebe04`, `n_taches=3`, `seeds [0,1,2]`) n'a aucune notion de `capacite`.
- Conformité I4 lisible dans les artefacts — NON ÉTABLIE : `etat_vers(proto)` n'atteste qu'un `dict {str: ndarray}` ; une colonne p/N écrite par le script producteur est une valeur DÉCLARÉE ⇒ exigence de contrat, pas fait vérifié.
- Attestation de I4 par delta de `len(etat_vers(...)[cle_table])` comme SEULE voie non décorative — RÉFUTÉ (exclusivité) : 345 se donne sa propre table et un `repondre()` local ; 346 déduplique les clés ⇒ le delta mesure le RETENU, non le DEMANDÉ ⇒ attestation DOUBLE exigée (passés journalisés ET stockés), leur désaccord étant l'information.
- Contraste `capacite=2` dégénéré — INFÉRENCE RETIRÉE : facteur absent de tout code exécuté.
- Canal de traçabilité I3 « matrice directe vs recalculée depuis la même série » — REJETÉ comme NON FALSIFIANT.
- Facteur `n_motifs_par_tache ∈ {2,8}` sans budget apparié (compte ET position) — NON VALIDÉ EN L'ÉTAT (R275, R268) ⇒ formulation INADMISSIBLE dans un contrat.
- Position « la question présuppose un objet absent du registre » — DÉFINITIVEMENT ABANDONNÉE.
- Couverture des preuves (241) — aucune relue ; 94 non relues ; cycle 425 VIDE.
- Coût 241 — 0,9130 USD (101 appels : 0,8890 ; 3 recherches : 0,0240 ; 0 échec).

## Chapitre 13 — désignation de la suite : proposition 243 (mission 242)

Structure et fonctionnement : mission de désignation pure (quota de développement 0, aucune nouvelle hypothèse, aucune exécution) ; bilan sur les sources vivantes (SYNTHESE-TECHNIQUE, SYNTHESE-BANALISEE, grille d'avancement, `lire_prototype`), novelty-check par trois recherches web soutenues (cinq ressources vérifiées), écriture de la proposition 243 : exécution du protocole p002-v0 sur `memoire-test` avec matrice graine × capacité, métrique indexée par position R[i,j], courbe d'apprentissage par pas, contraste apparié à budget d'exemples égal.
Propriétés testées et résultats :
- Décision P1 de la mission 242 — SOUTENUE (quinze décisions, la dernière par l'Assembleur du livrable).
- Complétude de la proposition 243 — ATTESTÉE par le gate : `final_format` PASS, `active_question_alignment` ALIGNED, `mission_conflict` PASS, `canonical_model` PASS, `drift` DRIFT_NONE, `claims_experimentales` PASS ; `couverture_preuves` N_A.
- Gate de la mission 242 — LIVRABLE_HOLD sur un seul composant : `inference_validation` — `infi-8-livrable-1` OUVERTE (OPERATIONAL) ; aucun incident ; 0,6779 USD (56 appels : 0,6539 ; 3 recherches web : 0,0240 ; 0 échec).
- Inférence `infi-8-livrable-1` (le protocole p001 ne peut produire de matrice R[i,j]) — OUVERTE au gate ; l'arbitre la tient pour VALIDÉE (la métrique agrégée documentée ne peut produire une matrice indexée par position) ⇒ le fait est établi, le statut de gate reste HOLD.
- Novelty-check de la mission 242 — OBTENU, cinq ressources vérifiées : [CLAIM_SUPPORTE] arXiv:2609.03900 (évaluation conditionnée au temps et à la capacité), arXiv:2205.13452 (stability gap, évaluation continue), MDPI 2504-4990/8/7/212 (protocole non-infériorité à octets égaux) ; [SOURCE_LUE] arXiv:1810.13166 (métriques holistiques, courbe et AUC) ; [URL_OK] dépôt de benchmark continual-learning (courbes par graine puis agrégation mean ± std).
- Fil « faire tourner le prototype » en l'état — NON reproposé : la 243 exécute p002-v0 avec une métrique indexée DÉCLARÉE NOUVELLE (p001 ne la produit pas).
- Couverture des preuves (242) — AUCUNE expérience valide relue ; 94 identifiants valides non relus ni écartés (66 à 344) ; un statut périmé relevé (268).
- Portée de la session 242 — AUCUN résultat expérimental nouveau : la session désigne, elle ne mesure pas.
