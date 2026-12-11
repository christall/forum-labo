# SYNTHESE-TECHNIQUE — état après mission 246 (désignation : proposition 247 SOUTENUE, LIVRABLE_OK)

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
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ ; conclusion autorisée AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ, identité additive = ARTEFACT DE MOYENNE ; rejeu→old = −1.6986, rejeu→new = +0.5413.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; `predict` seulement après `_labo.phase('mesure')` ⇒ contraste CUMULATIF (R277).
- Régime « petit » invoqué en 228 — NON VIERGE : c'est le banc certifié 335.
- Statuts périmés récurrents — 270, 271, 330, 333, 340, 342 (23 occurrences en 231) ; 277 et 274 en 234 ; 344 en 236 ; 75 et 237 en 237 ; 239 en 238 ; 241 et 240 en 240 ; aucune en 241 ; UNE en 242 (268) ; UNE en 244 (268) ; UNE en 246 (268, même divergence rapport/registre).

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 — tirage {informe, aleatoire, aucun} × rejeu {0,1}, P=17, 16 graines ; 332 — σ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0 ; 335 — trois tâches, ordres appariés A→B→C vs C→B→A, rejeu RARE, 32 cellules (VALID).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; diff_simple ÉTABLIE comme old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée (constante 0.0).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ comme mécanisme de rétention (206) : GEL TOTAL 17/17 paramètres (R220) ; informe ≡ aleatoire (32/32) ⇒ interaction NULLE PAR CONSTRUCTION ; gel partiel : AUCUNE dose mesurée.
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet non nul mais hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ ÉTABLIE EN POPULATION (R²=0.99955), NON exacte par graine.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; SENS DÉJÀ TRANCHÉ (210) ⇒ I2 interdit de le reproposer ; effet d'ordre et identité de la tâche de départ (218) : inférence RETIRÉE.
- Identité de tâche entre ordres des clés `retention_pos*` de 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32 ⇒ 335 n'est PAS un régime vierge ; sous `n_taches=3`, `pos3` est la tâche COURANTE, le témoin doit porter sur `pos1`/`pos2` (R277).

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

## Chapitre 8 — memoire-test : protocole p001, candidates sous p002 (345, 346) et canal d'exécution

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
- 346, câblage — DÉFAUT ÉTABLI : `bruit_test_bits` n'atteint que `generalisation_test` ⇒ bit-égalité NON interprétable ; « métrique morte / facteur inerte » RÉFUTÉ comme diagnostic.
- `courbe_retention_pos2` du code de 346 — `None` : « la courbe démarre à 0.0 » RÉFUTÉ ; défauts `motifs_par_tache=3`, `pas_par_tache=4` CONTRAIRES à I5.
- Contrôle de non-égalité binaire — INSUFFISANT : trois indicateurs (inerte / saturée / résolution insuffisante) + TRAÇABILITÉ du câblage facteur→métrique ; identifiance à évaluer sur la GRILLE COMPLÈTE.
- Triplet (granularité, n_graines, effet_min_detectable) comme condition SUFFISANTE — RÉFUTÉ ; MDES sous 346 ≈ 0.08 (ordre de grandeur) ; conditions (a)–(g) ÉNONCÉES, AUCUNE DÉMONTRÉE ; p002 NON GELÉ (R268).
- Canal d'exécution du prototype (238) — ÉTABLI : les agents ne modifient QUE `code.py` via `soumettre_candidature` ; le runner est la SEULE source de vérité ; aucun point d'écriture de métriques dans l'interface.
- Candidate « écrire les métriques après chaque pas » — RÉFUTÉE : critère INATTEIGNABLE ; « difficulté réelle = procédurale (canal) » NON PROUVÉE (`inf-1-Concepteur-1` OUVERTE).
- Quota de soumissions — 0 en 238 ; 239 : 1/6 ; 241 : 3/6 disponibles, AUCUNE consommée ; 242, 244 et 246 : 0 (sessions de décision).
- Non-informativité de p001 (246) — ÉTABLIE dans son périmètre strict : la difficulté réelle n'est PAS d'obtenir le statut `evaluee` (plomberie, visée en 245) mais la non-informativité de p001 (quatre scalaires sans dimension graine ; `retention` = 1.0 sur toutes les graines ne discrimine rien) ; la saturation est DÉCLARÉE (PROTOTYPE.md § Limites connues : « la précision 1-NN est triviale sur motifs bien séparés », les candidates « devront rendre les tâches plus dures »), PAS observée — aucune baseline de p001 n'a jamais été exécutée ⇒ « la difficulté réelle EST la difficulté de la tâche » LAISSÉE HORS PÉRIMÈTRE de l'inférence vérifiée.

### Mission 239 — candidate à table bornée + éviction LRU sous p001 (v002)

Structure et fonctionnement : `code.py` modifié en table de paires à capacité bornée avec éviction LRU, paramètre `capacite` (4 paires / ≥12 paires), contraste apparié par graine (I4, R278) ; une seule soumission consommée.
Propriétés testées et résultats :
- v002 `executee` (code `b45b2333c7f8e03a`), AUCUNE entrée `evaluee`, référence courante AUCUNE ⇒ I8(i) NON SATISFAIT ; aucun échec au runner ⇒ branche I9 « échec au runner » SANS OBJET.
- Matrice de performance par graine — ABSENTE (4 métriques SCALAIRES, `seeds [0,1,2]`) ⇒ I8(ii) NON SATISFAIT ; contraste `retention`(4) < `retention`(≥12) NON TESTÉ, I8(iv) NON ÉVALUABLE.
- I6 (vivacité de `capacite`) NON TESTABLE (aucune `_candidat.py` relisible, cycle 425 vide) ; « facteur inerte » NON PRONONÇABLE ⇒ NON TESTÉ ; I7 NON VÉRIFIABLE (aucune valeur par graine, un seul `cout` = 36).
- `retention` = 1.0 sur v002 — TROIS CAUSES INDISCERNABLES (plafond de tâche / absence d'érosion / mesure avant éviction) ⇒ NON CONCLUANT ; « précision 1-NN triviale » = PLAFOND DÉCLARÉ, PAS UNE BORNE DÉMONTRÉE.
- Branche 3 d'I9 retenue ⇒ sous-fil CLOS sans quatrième affinage ; cause structurelle = ARTEFACT SCALAIRE sans dimension graine × capacité ; lecture cognitive de « mémoire » ÉCARTÉE ; quatre pistes de protocole NON TESTÉES.
- Décision P1 de la 239 — AUCUNE ⇒ LIVRABLE_HOLD ; couverture : aucune expérience relue, 94 non relues ; coût 0,7361 USD, DRIFT_NONE.

## Chapitre 9 — désignation de la suite : proposition 239 (mission 238)

Structure et fonctionnement : mission de désignation pure (quota 0) ; bilan sur les sources vivantes, novelty-check par recherche web, écriture de la proposition 239.
Propriétés testées et résultats :
- Décision P1 de la mission 238 — SOUTENUE (sept décisions) ; complétude de la proposition 239 ATTESTÉE (`final_format` PASS, ALIGNED, DRIFT_NONE).
- Novelty-check sourcé — OBTENU (21 recherches) : [CLAIM_SUPPORTE] Avalanche (arXiv:2104.00405), arXiv:2312.03309, Beyond Not-Forgetting, CLEAR, arXiv:2608.20280, What Eviction Destroys, Rolnick et al. §4.5, CASRAI MDES ; [URL_OK] How Many Seeds Is a Result?, De Lange et al. ; ÉCARTÉE : « Evaluation Protocols for CL » [403].
- `retention` de p001 — PRÉCISÉE (matrice R(i,j), hors diagonale, j≥2) ; « définir des métriques » RÉFUTÉ comme question ; pré-enregistrer une dispersion héritée RÉFUTÉ (R274).
- Matrice par graine de p001 — JAMAIS OBSERVÉE (fait de protocole, confirmé en 239) ; gate 238 LIVRABLE_HOLD (`inference_validation`) ; couverture : 94 non relues, cinq statuts périmés ; coût 0,7451 USD.

## Chapitre 10 — discipline de clôture anti-entonnoir (mission 239)

Structure et fonctionnement : mission d'exécution unique sous protocole gelé p001, clause de clôture écrite d'avance (I9, trois branches) sur un sous-fil limité à trois missions (237, 238, 239).
Propriétés testées et résultats :
- Clôture sur clause écrite d'avance — APPLIQUÉE : branche 3 d'I9 retenue sur faits d'artefact ⇒ sous-fil CLOS.
- « Le mode d'échec observé n'est pas celui que I9 prévoit » — RÉFUTÉ (aucun échec au runner) ; « contraste non mesurable PAR CONSTRUCTION » — LAISSÉE OUVERTE.
- « Une recommandation n'est pas un fait » — CONFIRMÉ ; « un résultat négatif propre ferme un axe » — APPLIQUÉ.

## Chapitre 11 — désignation de la suite : proposition 241 (mission 240)

Structure et fonctionnement : mission de désignation pure (quota 0) ; novelty-check par six recherches web, écriture de la proposition 241 : protocole p002-v0 (métriques positionnées, matrice graine × capacité, contraste apparié, traçabilité facteur→métrique).
Propriétés testées et résultats :
- Décision P1 de la mission 240 — SOUTENUE (onze décisions) ; proposition 241 ATTESTÉE (`final_format` PASS, ALIGNED ; question exacte 247 caractères) ; gate LIVRABLE_HOLD (`inf-2-Critique-1` OUVERTE).
- Inférence de mesurabilité (240) — VÉRIFIÉE (p001 ne publie ni dimension graine ni couple source/cible ; aucune version `evaluee` ; cycle 425 vide), portée MESURABILITÉ.
- `inf-2-Critique-1` — OUVERTE : un contraste nul serait interprétable de trois façons incompatibles (plafond, inertie, renommage).
- Novelty-check (240) — OBTENU (six recherches) : [CLAIM_SUPPORTE] MDPI 2504-4990/8/7/212 ; αc = p/N ≈ 0.138 (MIT 8.592) ; Chaudhry arXiv:1902.10486 et Lopez-Paz & Ranzato — matrice R[i,j] STANDARD ; ÉCARTÉES : OneNoughtOne [403], Auckland [403].
- Fil « faire tourner le prototype » — CLOS (239), NON reproposé ; couverture : 94 non relues, trois statuts périmés ; coût 0,5207 USD.

## Chapitre 12 — exécution du protocole p002-v0 sur memoire-test (mission 241)

Structure et fonctionnement : mission d'exécution sous p002-v0 (matrice graine × capacité, deux témoins I5, contraste apparié + dispersion + saturation I6, moments en position ordinale I7, clôture I8), prototype exécuté via `repondre()` sans modifier `code.py` ; quota 3/6, plafond ≤ 10 exécutions.
Propriétés testées et résultats :
- Exécution effective de p002-v0 — AUCUNE : cinq tours de contrats, zéro run, aucune soumission consommée, cycle 425 VIDE ⇒ toute valeur sur le prototype INCONNUE.
- Décision P1 de la 241 — NON_TESTEE (vingt-quatre décisions, la dernière par la Critique) ; LIVRABLE_OK, DRIFT_NONE, aucun incident.
- `capacite` au sens I4 — NON TESTÉ (p001 n'a aucune notion de capacité) ; conformité I4 lisible dans les artefacts NON ÉTABLIE (p/N écrit par le script producteur = valeur DÉCLARÉE).
- Attestation de I4 par delta de `len(etat_vers(...)[cle_table])` — RÉFUTÉE comme EXCLUSIVE : 345 se donne sa propre table, 346 déduplique ⇒ le delta mesure le RETENU, non le DEMANDÉ ⇒ attestation DOUBLE exigée (passés ET stockés), leur désaccord étant l'information.
- Contraste `capacite=2` dégénéré — INFÉRENCE RETIRÉE ; canal de traçabilité I3 « matrice recalculée depuis la même série » REJETÉ comme NON FALSIFIANT.
- `n_motifs_par_tache ∈ {2,8}` sans budget apparié (compte ET position) — NON VALIDÉ EN L'ÉTAT (R275, R268) ; position « objet absent du registre » DÉFINITIVEMENT ABANDONNÉE.
- Couverture : aucune relue, 94 non relues ; coût 0,9130 USD (101 appels, 3 recherches).

## Chapitre 13 — désignation de la suite : proposition 243 (mission 242)

Structure et fonctionnement : mission de désignation pure (quota 0) ; novelty-check par trois recherches web soutenues (cinq ressources vérifiées), écriture de la proposition 243 : exécution de p002-v0 sur `memoire-test` (matrice graine × capacité, métrique indexée par position R[i,j], courbe d'apprentissage par pas, contraste apparié à budget d'exemples égal).
Propriétés testées et résultats :
- Décision P1 de la mission 242 — SOUTENUE (quinze décisions) ; proposition 243 ATTESTÉE par le gate (`final_format`, `mission_conflict`, `canonical_model`, `claims_experimentales` PASS ; ALIGNED ; DRIFT_NONE).
- Gate 242 — LIVRABLE_HOLD sur un seul composant (`inference_validation`, `infi-8-livrable-1` OUVERTE) ; aucun incident ; 0,6779 USD.
- `infi-8-livrable-1` (p001 ne peut produire de matrice R[i,j]) — OUVERTE au gate, tenue pour VALIDÉE par l'arbitre ⇒ fait établi, statut de gate HOLD.
- Novelty-check 242 — [CLAIM_SUPPORTE] arXiv:2609.03900, arXiv:2205.13452 (stability gap), MDPI 2504-4990/8/7/212 ; [SOURCE_LUE] arXiv:1810.13166 ; [URL_OK] dépôt de benchmark continual-learning.
- Fil « faire tourner le prototype » en l'état — NON reproposé (métrique indexée DÉCLARÉE NOUVELLE) ; couverture : 94 non relues, un statut périmé (268) ; la session désigne, elle ne mesure pas.

## Chapitre 14 — désignation de la suite : proposition 245 (mission 244)

Structure et fonctionnement : mission de désignation pure (quota 0) ; novelty-check par 22 recherches web, écriture de la proposition 245 : mesurer le seuil de charge (capacité) de la mémoire associative du prototype — rétention par position selon le nombre de motifs stockés, sous éviction LRU, témoin `kv_table` en plafond, recomptage explicite des motifs stockés.
Propriétés testées et résultats :
- Décision P1 de la mission 244 — SOUTENUE (trois décisions, la dernière comptant) ; LIVRABLE_OK, DRIFT_NONE, aucun incident ; 0,9937 USD (92 appels, 22 recherches, 0 échec).
- Complétude de la proposition 245 — ATTESTÉE par le gate : `final_format`, `mission_conflict`, `canonical_model`, `duplicate_check`, `factual_validation`, `decision_scientifique`, `claims_experimentales` PASS ; ALIGNED.
- Novelty-check de la mission 244 — OBTENU : [CLAIM_SUPPORTE] Amit-Gutfreund-Sompolinsky (seuil de charge ≈ 0,138·N), arXiv:2605.05189, arXiv:2507.21479, arXiv:2608.19013, mem0 (éviction), CALM (MDPI), arXiv:2609.03900, arXiv:2611.38487, arXiv:2502.12388, arXiv:1607.07526, arXiv:2502.15900, Farquhar & Gal 2018, Shiplight ; [URL_OK] arXiv:2507.21479, arXiv:2609.03900, Atlas of Emergence (Hopfield).
- SENS « il existe un seuil de charge » — DÉJÀ ÉTABLI par la littérature ⇒ la proposition ne revendique pas le sens, elle mesure son existence locale sur `memoire-test`.
- Réserve de l'arbitre (I5) — phrase de finalité placée après `FIN PROPOSITION` ⇒ ne serait pas lancée (constat de gate, pas résultat).
- Réserve de la Critique — « coût lu via `etat_vers` » NON ATTESTÉ par la documentation relue ⇒ option à conditionner ou recomptage à imposer.
- Couverture des preuves (244) — AUCUNE expérience valide relue ; 66 à 344 non relues ni écartées ; UN statut périmé (268).
- Portée de la session 244 — AUCUN résultat expérimental nouveau : la session désigne, elle ne mesure pas.

## Chapitre 15 — désignation de la suite : proposition 247 (mission 246)

Structure et fonctionnement : mission de désignation pure (quota de développement 0, aucune nouvelle hypothèse, aucune exécution) ; bilan sur les sources vivantes (SYNTHESE-TECHNIQUE, SYNTHESE-BANALISEE, PROTOTYPE.md de `memoire-test`, inventaire des expériences) et novelty-check par 27 recherches web ; écriture de la proposition 247 : rendre p001 informatif — tâches plus dures et baselines de référence exécutées sous p001, publication par graine (0/1/2) avec dispersion, hash attendu/obtenu, lecture par graine et non par agrégat.
Propriétés testées et résultats :
- Décision P1 de la mission 246 — SOUTENUE (quatre décisions successives, la dernière par la Critique) ; FINAL_GATE LIVRABLE_OK ; DRIFT_NONE ; aucun incident ; 1,2598 USD (110 appels, 27 recherches web, 0 échec).
- Complétude de la proposition 247 — ATTESTÉE par le gate : `mission_conflict`, `canonical_model`, `active_question`, `active_question_alignment` (ALIGNED), `drift`, `duplicate_check`, `factual_validation`, `decision_scientifique`, `inference_validation` (aucune inférence non résolue), `final_format`, `claims_experimentales` — tous PASS.
- `couverture_preuves` du gate — N_A (sans objet : la mission dispense de preuve expérimentale) ; AUCUNE expérience valide relue, 66 à 344 non relues ni écartées.
- Inférence principale de la 246 — VÉRIFIÉE (Documentaliste) dans son périmètre strict : la difficulté réelle n'est PAS d'obtenir le statut `evaluee` (plomberie, visée en 245) mais la NON-INFORMATIVITÉ de p001 ; « la difficulté réelle EST la difficulté de la tâche » LAISSÉE HORS PÉRIMÈTRE, aucune baseline de p001 n'ayant jamais été exécutée.
- Novelty-check de la mission 246 — OBTENU (27 recherches) : [CLAIM_SUPPORTE] Avalanche (arXiv:2104.00405), CLEVA-Compass (arXiv:2110.03331), Zylos Research (eval harness integrity), Shakudo (self-improving harness), arXiv:2608.19013 (Harness CL), Harness Versioning/Release Identity/Rollback, Promotion Gate I/O (Traigent/tvl), Arize AI (evaluation gating), Bureau of AI (evaluation harness), arXiv:2602.16763 (benchmark saturation), Permsai, Renndoerfer (ceiling effects, puissance statistique), Lakens (pré-enregistrement) ; [URL_OK] Continual Learning Bench, arXiv:2610.08544 (planchers/plafonds/headroom) ; ÉCARTÉES : AI-AGENT-Skills [404], FeynmanWiki [404], Renndoerfer (domaine non résolu).
- Portée de la session 246 — AUCUN résultat expérimental nouveau : la session désigne, elle ne mesure pas.
