# SYNTHESE-TECHNIQUE — état après mission 238 (désignation de la suite : P1 SOUTENUE, proposition 239 écrite ; LIVRABLE_HOLD sur une inférence opérationnelle non résolue)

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
- Statuts périmés récurrents — 270, 271, 330, 333, 340, 342 (23 occurrences en 231) ; 277 et 274 en 234 ; 344 en 236 ; en 237 : 75 et 237 (six occurrences) ; en 238 : 239 déclarée invalide cinq fois par trois agents alors que le registre porte EXPERIMENT_VALID (cinq occurrences).

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines, témoins 'principal' et 'figee') ; 331 — tirage ∈ {informe, aleatoire, aucun} × rejeu ∈ {0,1} sur P=17, 16 graines ; 332 — σ ∈ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0, rejeu FIXÉ ; 335 — trois tâches, ordres appariés A→B→C contre C→B→A, rejeu RARE, 32 cellules (VALID).
Propriétés testées et résultats :
- Clés réellement publiées de 329 — ONZE clés, 128/128 ; diff_simple ÉTABLIE comme old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée (constante 0.0).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ comme mécanisme de rétention (206) : GEL TOTAL 17/17 paramètres (R220) ; informe ≡ aleatoire (écart max 0.0, 32/32) ⇒ interaction NULLE PAR CONSTRUCTION ; gel partiel : AUCUNE dose mesurée.
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet non nul mais hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ ÉTABLIE EN POPULATION (R²=0.99955), NON exacte par graine.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; question de SENS DÉJÀ TRANCHÉE (210) ⇒ I2 interdit de la reproposer sur le SENS ; effet d'ordre et identité de la tâche de départ (218) : inférence RETIRÉE.
- Identité de tâche entre ordres des clés `retention_pos*` de 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32 ⇒ 335 n'est PAS un régime vierge ; sous `n_taches=3`, `pos3` est la tâche COURANTE, le témoin doit porter sur `pos1`/`pos2` (R277).

## Chapitre 7 — banc 337, 340, 341, 342, 343, 344 : composition, mesure conjointe et code exécuté
Structure et fonctionnement : 337 (INVALID, 64 enregistrements) ; 340 (VALID, 48 enregistrements = 16 graines × 3 bras, tanh 6→2, H=16 K=32 taux 0.8) ; 341 (VALID, 32 enregistrements = 16 graines × 2 bras) ; 342 (VALID, 96 enregistrements = 32 graines × 3 bras) ; 343 (224 enregistrements = 7 cellules × 32 graines) ; 344 (VALID, 64 enregistrements = 2 bras × 32 graines, `dev-20261209-095949-915430/sortie`).
Propriétés testées et résultats :
- 337, attestabilité du budget substitué — PRODUITE DANS LE FICHIER, NON CERTIFIÉE ; dose de projection ACTIVE mais NON APPARIÉE (≈2.65× / 1.75×) ; SIGNE INVERSE entre ordres ; contrat EN GABARITS ⇒ EXPERIMENT_INVALID.
- 340, question de la mission — NON CONCLUANTE : IC (+0.000166 ; +0.003157) excluant zéro mais du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé ⇒ prémisse NON TESTABLE.
- 340, budget apparié — SATISFAIT À 0 % mais NON DISCRIMINANT (`n_exemples_reinjectes` 3200/3200/0) ; colonne `bras` DÉCORATIVE ⇒ diagnostic « absence d'exécution séparée » RETIRÉ.
- 340, portée des IC (231) — corr 0.9997 ⇒ l'IC mesure la REPRODUCTIBILITÉ, pas la généralisation ; ordre éq < dés < aucun FAIT ÉTABLI mais NON ATTRIBUABLE.
- 341, question de la mission — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, dispersion 0.459), d_acq NON CERTIFIÉ (0.0913, 14/16, dispersion 1.022 > 0.5).
- 341, robustesse et confondant — échec de dispersion ROBUSTE À L'ÉCHELLE ; confondant `n_exemples_vus` 200 vs 150 PUBLIÉ, NON CONTRÔLÉ ; contrôle no-op VALIDÉ.
- 342, compteurs de budget — DÉSAPPARIEMENT STRUCTUREL, constant sur 32/32 graines ; contrastes CONFONDUS ; sous-puissance ÉTABLIE (1.459 ×) ⇒ fixer a priori 32 graines.
- 343, égalité du travail d'apprentissage — RÉFUTÉE (R276) ; localisation du mécanisme par écart inter-bras — RÉFUTÉE (R277) : écart CUMULATIF ; fil rejeu / β / position CLOS sur fait lu.
- 343, code exécuté (`voir_code=true`) — `mse_A_apres_A` et `mse_C_pas1` écrites AVANT `_labo.phase("phase_C")` ⇒ bit-identiques entre bras PAR CONSTRUCTION (témoins de constance, pas résultats) ; `beta_rejeu ∈ {0.0, 0.05}` = coefficient des pas REJOUÉS (MANIPULÉ) ; `beta_effectif` = 0.05 CONTRÔLÉ.
- 343, position textuelle d'une métrique — NON SUFFISANTE : `mse_C_pas1` est écrite entre `phase_B` et `phase_C`, position textuellement correcte, et reste NON INFORMATIVE sur l'effet du rejeu en phase C ⇒ l'ordre des `_labo.phase` n'est pas un contrôle de discriminabilité.
- 344, non-identifiance de deux primaires — VALIDÉ : `mse_A_apres_A` (0.030841) et `mse_C_pas1` (41.377157) bit-identiques entre `rejeu_apparie` et `sans_rejeu` graine 0, sur 32 graines appariées ; `retention_A_apres_3` = 33.680822 vs 36.212129 ⇒ les deux premières ne portent AUCUNE conclusion.
- 343/344, contrôle « cohérence d'échelle inter-runs à nom identique » — RÉFUTÉ comme contrôle de DISCRIMINABILITÉ : `mse_C_pas1` est reproductible et bit-identique entre bras sur les deux expériences ; l'écart de plage (0.87–1.11 vs 26.5–41.4) relève de la DÉFINITION/unité ⇒ contrôle de VALIDITÉ, HORS PÉRIMÈTRE.
- Attribution des trois INVALID (337, 338, 339) (231) — RÉFUTÉE comme imputable au gate ou au nommage : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — memoire-test : protocole p001, versions candidates sous p002 (345, 346) et canal d'exécution

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)
Structure et fonctionnement : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; protocole p001 (lire_prototype, `hash_runner` e4fb211cee5ebe04) : quatre métriques nommées (acquisition, retention, generalisation, cout), `seeds [0,1,2]`, `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, promotion pareto ; témoins de comparaison `kv_table` (témoin de PLAFOND, jamais concurrent à battre) et `mlp`. Registre append-only des versions : VIDE après 236 et 237.
Propriétés testées et résultats :
- P1 de la mission 237 (première version fonctionnelle sous p002, rétention 1–2 + acquisition 3, courbe intra-version) — NON CONCLUANT : aucune expérience VALID au dossier ; 345 et 346 sont toutes deux EXPERIMENT_INVALID avec 0 enregistrement ⇒ le protocole ne permet pas de conclure.
- Registre des versions de `memoire-test` — VIDE (retour d'outil du jour, 238) : aucune version candidate produite en 236, 237 ni 238 ; la référence reste « aucune », seule v000 est enregistrée sous la forme « v001/executee » dans la grille.
- p001, structure de phase — ABSENTE : ni champ `phase`, ni champ `moment`, ni découpage par position, ni métrique `identifiant_*` (relu, `hash_runner` e4fb211cee5ebe04 identique).
- Caractère CRÉATEUR (non correcteur) des clauses p002 « moment », « non-égalité » et « définition formelle de retention » — VALIDÉ (inférences vérifiées, convergence indépendante) : p001 ne contient aucun de ces champs ; les noms `retention_pos1/pos2/retention_agregee` et `identifiant_*` n'existent dans aucun protocole publié.
- 345, motif d'invalidité — `--bras` et `--bruit_test_bits` JAMAIS LUS par le code exécuté ⇒ EXPERIMENT_INVALID, 0 enregistrement.
- 346, motif d'invalidité — `identifiant_<m>` et `n_graines_discordantes_<m>` JAMAIS MESURÉES ⇒ EXPERIMENT_INVALID, 0 enregistrement ; son `metrics.json` reste citable comme fait d'ARTEFACT (ensemble des noms écrits), jamais comme résultat de bras.
- 346, câblage du facteur (relecture du code exécuté) — DÉFAUT ÉTABLI : `bruit_test_bits` n'atteint que `generalisation_test` ; `acquisition_t3`, `retention_pos1/pos2` utilisent `bruit_bits` fixe (=2) ⇒ bit-égalité entre niveaux NON interprétable comme propriété de la métrique.
- « `acquisition_t3` bit-identique = métrique morte / facteur inerte / non identifiante » — RÉFUTÉ comme diagnostic : la cause est un DÉFAUT DE CÂBLAGE du facteur, non une propriété de la métrique ; reformulé et écarté.
- `courbe_retention_pos2` dans le code exécuté de 346 — `None` (et non `0.0`) : le fait « la courbe démarre à 0.0 dès la phase 1 » est RÉFUTÉ.
- Paramètres par défaut du code de 346 — `motifs_par_tache=3` et `pas_par_tache=4`, CONTRAIRES à I5 (4 et 3) et non déclarés ⇒ violation de contrat constatée.
- `identifiant` / `n_graines_discordantes` dans 346 — calculés sur UN SEUL niveau de bruit (`b0 = args.bruit_test_bits`) ⇒ l'identifiance par graine appariée est INSUFFISANTE ; elle doit être évaluée sur la GRILLE COMPLÈTE.
- Contrôle de non-égalité binaire « identifiant / non identifiant » (cadre I3 tel que discuté avant t8) — INSUFFISANT : remplacé par trois indicateurs (inerte / saturée / résolution insuffisante) complétés par une condition de TRAÇABILITÉ du câblage facteur→métrique.
- Triplet (granularité, n_graines, effet_min_detectable) comme condition SUFFISANTE de validité — RÉFUTÉ comme suffisant : le triplet seul ne suffit pas, la condition de traçabilité du câblage est nécessaire en plus.
- Effet minimal détectable sous 346 — ORDRE DE GRANDEUR ~0.08 seulement ; valeur exacte NON ARRÊTÉE (bootstrap `ic_bootstrap` non exécuté) ; IC95 « exclut zéro de justesse » RETIRÉ par son auteur (diagnostic sur expérience INVALIDE, non résultat).
- Conditions (a)–(g) du protocole d'évaluation intra-version — EXIGENCES ÉNONCÉES, AUCUNE DÉMONTRÉE par une expérience VALID ⇒ statut : exigences non validées.
- p002 — NON GELÉ : aucune clause adossée à une mesure produite ; les clauses sans matière doivent être marquées « non arrêtée » (R268).
- Canal d'exécution du prototype (238) — ÉTABLI par lecture de PROTOTYPE.md (retour d'outil du jour) : les agents ne modifient QUE `code.py` via `soumettre_candidature` ; le runner (`eval/runner.py`, `hash_runner` e4fb211cee5ebe04) est la SEULE source de vérité de l'évaluation ; l'interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ne comporte AUCUN point d'écriture de métriques intermédiaires ; les quatre métriques de p001 sont produites par le runner.
- Candidate dont la valeur ajoutée est « écrire les métriques après chaque pas » — RÉFUTÉE dans son principe (inférence vérifiée, convergence indépendante) : son critère de soutien (4 métriques × 3 graines × tous les pas) est INATTEIGNABLE indépendamment du mécanisme, puisque `apprendre` ne renvoie rien et que le contrat d'interface interdit l'écriture de métriques par `code.py`.
- Quota de soumissions `soumettre_candidature` — 0 restant (`verifier_fait_interface(quota_soumissions)`) : aucun développement libre possible en 239 par ce canal.
- Difficulté réelle la plus récente du prototype = « procédurale (canal) » — NON PROUVÉE par ses prémisses : inférence `inf-1-Concepteur-1` laissée OUVERTE (impact OPERATIONAL) ⇒ c'est elle qui bloque le gate (LIVRABLE_HOLD) ; elle est publiée comme RECOMMANDATION, pas comme fait.

## Chapitre 9 — désignation de la suite : proposition 239 (mission 238)

Structure et fonctionnement : mission de désignation pure (quota de développement 0, aucune nouvelle hypothèse). Bilan sur les sources vivantes (synthèses + registre), novelty-check par recherche web pour chaque candidat finaliste, puis écriture de la proposition 239 au format canonique de l'enchaîneur.
Propriétés testées et résultats :
- Décision P1 de la mission 238 — SOUTENUE (dernière décision rendue par la Critique ; sept décisions convergentes dans le cheminement).
- Complétude de la proposition 239 — ATTESTÉE par le gate : `final_format` PASS (pièce formellement valide), `active_question_alignment` ALIGNED, `drift` DRIFT_NONE, `canonical_model` PASS.
- Novelty-check sourcé — OBTENU : 21 recherches web (Tavily) ; sources retenues en [CLAIM_SUPPORTE] : Avalanche (arXiv:2104.00405), Benchmarking Continual Learning from Cognitive Perspectives (arXiv:2312.03309), Beyond Not-Forgetting (NeurIPS 2022), CLEAR Benchmark (NeurIPS 2021), Which Eviction Policy Should an LLM Cache Use? (arXiv:2608.20280), What Eviction Destroys, Rolnick et al. §4.5 buffers, CASRAI MDES ; sources [URL_OK] : The Lie of the Average (ICLR 2026), How Many Seeds Is a Result?, De Lange et al. (arXiv:1909.08383) ; une source ÉCARTÉE : « Evaluation Protocols for Continual Learning » — [URL_NON_CONFIRMEE] (HTTP 403).
- Définition de `retention` dans p001 — PRÉCISÉE par la littérature (De Lange et al., matrice de performance R(i,j)) : `retention` de p001 n'est PAS définie sur la diagonale et n'existe qu'aux colonnes j≥2 ; la source web qui l'énonçait explicitement est [URL_NON_CONFIRMEE], la référence publiée est la matrice de performance.
- « Définir des métriques de rétention/acquisition » comme question de mission — RÉFUTÉ : déjà standardisé (Avalanche) ⇒ ne peut pas constituer la question d'une mission ; le novelty-check SITUE l'apport, il ne l'autorise pas.
- Pré-enregistrement d'une dispersion héritée pour fixer le nombre de graines — RÉFUTÉ (How Many Seeds Is a Result?) : la dispersion dépend de la famille de modèle ⇒ le MDES se calcule APRÈS exécution sur les écarts observés (cohérent avec R274).
- Matrice par graine de p001 — JAMAIS OBSERVÉE : fait enregistré sur le protocole (aucune exécution VALID sous p001), et non un résultat.
- Gate de la mission 238 — LIVRABLE_HOLD : un seul composant bloquant, `inference_validation` (inf-1-Concepteur-1 ouverte, impact OPERATIONAL) ; tous les autres contrôles PASS.
- Couverture des preuves (238) — 94 expériences valides non relues ni écartées (66 à 344), AUCUNE relue ; cinq statuts périmés relevés (expérience 239 déclarée invalide par trois agents alors que le registre porte EXPERIMENT_VALID).
- Coût de la session — 0,7451 USD (63 appels modèles, 21 recherches web, 0 appel en échec).
