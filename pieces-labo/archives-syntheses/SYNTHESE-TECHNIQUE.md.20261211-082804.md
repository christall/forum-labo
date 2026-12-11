# SYNTHESE-TECHNIQUE — état après mission 257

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
- Statuts périmés récurrents — 23 en 231 ; 277 et 274 en 234 ; 344 en 236 ; 239 en 238 ; aucune en 241 ; UNE en 242, 244, 246 ; UNE en 248 ; aucune en 249 ; DEUX en 251 (348 et 280) ; aucune en 254 ; aucune en 257.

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
- 343, code exécuté — `mse_A_apres_A` et `mse_C_pas1` écrites AVANT la phase C ⇒ bit-identiques PAR CONSTRUCTION.
- 344 — non-identifiance VALIDÉE : deux métriques bit-identiques sur 32 graines ; `retention_A_apres_3` 33.680822 vs 36.212129 ⇒ seules ces dernières portent une conclusion.
- Attribution des trois INVALID (337, 338, 339) — RÉFUTÉE comme imputable au gate : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — memoire-test : p001, candidates sous p002, bancs 348 et 350

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)
Structure et fonctionnement : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; p001 (`hash_runner` e4fb211cee5ebe04) : quatre métriques, `seeds [0,1,2]`, `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, promotion pareto ; témoins `kv_table` (PLAFOND) et `mlp`. Registre : v001 `executee` (237), v002 `executee` (239) puis promue `reference` par l'opérateur (code b45b2333c7f8e03a) ; v003 `evaluee` (opérateur, code 1c354d03b01c42eb), constatée en 257.
Propriétés testées et résultats :
- P1 de la mission 237 — NON CONCLUANT : 345 et 346 toutes deux EXPERIMENT_INVALID, 0 enregistrement.
- Registre des versions (238) — VIDE à l'issue de 236, 237 et 238.
- p001, structure de phase — ABSENTE : ni `phase`, ni `moment`, ni découpage par position, ni `identifiant_*` ⇒ clauses p002 « moment », « non-égalité », « retention formelle » CRÉATRICES (VALIDÉ).
- 345 — `--bras` et `--bruit_test_bits` JAMAIS LUS ⇒ 0 enregistrement. 346 — `identifiant_<m>` et `n_graines_discordantes_<m>` JAMAIS MESURÉES ⇒ 0 enregistrement.
- 346, câblage — DÉFAUT ÉTABLI : `bruit_test_bits` n'atteint que `generalisation_test` ⇒ bit-égalité NON INTERPRETABLE ; « métrique morte » RÉFUTÉ comme diagnostic ; `courbe_retention_pos2` = `None` ; défauts contraires à I5.
- Contrôle de non-égalité binaire — INSUFFISANT : trois indicateurs (inerte / saturée / résolution) + TRAÇABILITÉ du câblage ; identifiance sur la GRILLE COMPLÈTE.
- Triplet (granularité, n_graines, MDES) comme condition SUFFISANTE — RÉFUTÉ ; MDES sous 346 ≈ 0.08 ; p002 NON GELÉ (R268).
- Canal d'exécution (238) — ÉTABLI : seul `code.py` est modifiable ; le runner est la SEULE source de vérité.
- « Écrire les métriques après chaque pas » — RÉFUTÉE ; « difficulté réelle = procédurale » NON PROUVÉE (`inf-1-Concepteur-1` OUVERTE).
- Quota — 239 : 1/6 ; 241 : 3/6, AUCUNE consommée ; 247 : 6/6, AUCUNE consommée ; 249 : DEUX soumissions en ÉCHEC D'INFRASTRUCTURE ; 253 : AUCUNE ; 254 : quota 0/0, AUCUNE ; 257 : aucune soumission consommée pour l'échelon 1.
- Non-informativité de p001 (246) — ÉTABLIE : la difficulté réelle n'est PAS le statut `evaluee` mais la non-informativité de p001 ; saturation DÉCLARÉE, PAS observée.
- p002 en vigueur (257) — hash_runner `b5ecfe6005aef1e7`, dim 32, seeds [0,1,2], 5 tâches, 4 motifs, capacite 12, `metrique_retention_tache=1`.
- Mesures runner v002 (257) — acquisition 1.0, retention 1.0, generalisation 0.9167, cout 36.0, delta intra-version generalisation −0.25 ; retention de référence v002 = 0.7916666666666666 = 19/24 exactement, NON DISCRIMINANT.
- v003 `evaluee` (257) — PRÉEXISTE au registre (opérateur) ⇒ l'affirmation « aucune version `evaluee` » d'I1 est CONTREDITE PAR RETOUR D'OUTIL ; +0.3333 au registre (et non 1.0−0.75 = 0.25) ⇒ aucune valeur de PROTOTYPE.md n'est une mesure sans relecture de l'artefact.

### Missions 239 à 252 — sous-fil prototype sous p001 (acquis conservés)
Structure et fonctionnement : 239 candidate v002 sous p001 ; 247 faisabilité des baselines ; 248 désignation ; 249 banc 348 ; 251 banc 350 (40 graines) ; 252 bilan et clôture de p001 comme objet de mesure.
Propriétés testées et résultats :
- 239 — v002 `executee`, aucune `evaluee`, matrice par graine ABSENTE ⇒ I8(i) et I8(ii) NON SATISFAITS ; `retention` = 1.0 à TROIS CAUSES INDISCERNABLES ; sous-fil CLOS par fait de PROTOCOLE ; 0,7361 USD.
- 247 — chemin d'exécution des trois baselines (`mlp/`, `rejeu/`, `kv_table/`) sur p001 NON ATTESTÉ, clôture PAR DÉFAUT D'ATTESTATION ; quota 6/6, AUCUNE consommée ; quatre contrôles consignés ; 0,7696 USD.
- 248 — aucun acquis expérimental ; novelty-check SOURCÉ ; « charge/recouvrement dégradent la récupération » DÉJÀ TRANCHÉ ⇒ LOCALISATION ouverte.
- 249 (banc **348**, `dev-20261209-195823-444916`, VALID, 18 enr.) — banc INFORMATIF : `retention_pos3` par graine NON CONSTANT (rec 0 = 0.50/1.00/0.50 ; rec 4 = 0.50/0.75/0.75 ; rec 8 = 0.00/0.25/0.00) ; « `retention_pos_finale` = position antérieure » RÉFUTÉ (identique à pos3) ; « la mémoire érode les tâches antérieures » RÉFUTÉ ; seuil d'I6 NON atteint (pos2 de signe opposé graine 1, IC touchant zéro) ; `acquisition_pos3` = 0.5 à rec 8 NON EXPLIQUÉ ; témoin canal NON SATISFAIT.
- 251 (banc **350**, 40 graines, rec 8 vs rec 0) — DISTINGUABLE au sens du test exact, SANS statut de preuve qualifiée ; session LIVRABLE_REJECTED (`claims_experimentales`) ⇒ aucun chiffre opposable ; `retention_agregee_p001` = EMPRUNT D'IDENTITÉ ; agrégat = (pos1+pos2)/2 ⇒ I5 RÉFUTÉ ; prévision a priori de demi-largeur FAUSSE deux fois (R274) ; témoin `sans_memoire` NON INFORMATIF ; rattachement à p001 CLOS par défaut d'instrument.
- 252 — défaut de mesure de l'agrégat p001 VÉRIFIÉ sur 120/120 lignes ⇒ l'agrégat IGNORE pos3 ; p001 CLOS comme objet de mesure ; proposition 253 écrite ; LIVRABLE_OK.

### Mission 257 — memoire-test sous p002 : échelons 0 et 2 publiés (355, 354, 352), échelon 1 non franchi

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)
Structure et fonctionnement : prototype `memoire-test` sous p002 (hash_runner `b5ecfe6005aef1e7`, dim 32, seeds [0,1,2], 5 tâches, 4 motifs, capacite 12) ; interface canonique `creer(dim_entree, dim_sortie)` / `etat_vers` / `etat_depuis` / `repondre` / `soumettre_candidature`. Trois échelons ordonnés (I3) : échelon 0 = diagnostic d'interface avec trace complète ; échelon 1 = une version `evaluee` produite DANS la mission ; échelon 2 = reprise d'état clé par clé + témoin de corruption non vacant.
Propriétés testées et résultats :
- Échelon 0 (exp. **355**, VALID) — PUBLIÉ AVEC TRACE COMPLÈTE : `dev-20261210-153126-788239/sortie`, manifeste SHA256 `d18a77baf47bfd0d40235ef7b44a4024bd58cd6b5cc78abafe9545a5794d31eb` ; 12/12 `statut=OK`, `traceback_complet` VIDE, `len_retour=4`, `n_cles_etat=3`, forme `dim/cles/valeurs/n_evictions`, en direct et par copie, en dim 16 ET 32.
- Échelon 0, exp. **352** (VALID) — `dev-20261210-143814-860968`, manifeste SHA256 `f9a576d5368a1fffc4a0ca67f13b5f53d084b83f2b7a34092ba6355b0026cd84` ; 15 lignes toutes `statut=OK` : `creer` ×6 → dict len 4 (`cles,dim,n_evictions,valeurs`), `etat_vers` ×3 → dict len 3, `etat_depuis` ×3 → dict len 4, `repondre` ×3 → ndarray shape (16,) float64 ; aucune exception.
- Échelon 2 (exp. **354**, VALID) — reprise d'état vérifiée clé par clé, déclarée comme test de SÉRIALISATION et non de compétence ; témoin de corruption avec `n_desaccords_temoin_corruption > 0` comme critère de NON-VACUITÉ.
- Échelon 1 — NON FRANCHI : aucune version `evaluee` PRODUITE DANS LA MISSION (v003 `evaluee` préexiste, opérateur) ⇒ la compétence ne peut être présentée comme preuve qualifiée.
- Cause du `tuple index out of range` du 351 — NON LOCALISÉE : l'inférence « désaccord de signature sur `creer(dim, dim)` » est RÉFUTÉE par 352 (appel positionnel accepté, interface documentée `creer(dim_entree, dim_sortie)`) ; les causes alternatives (retour de `etat_vers` non-dict, `repondre` attendant une autre forme) sont également NON RÉALISÉES.
- « dim 16 incompatible avec l'état p002 (dim 32) » comme cause du 351 — RÉFUTÉE PAR SA PROPRE PRÉMISSE : 355 réussit précisément en dim 16 (12/12).
- Aliasing comme cause du 351 — RÉFUTÉ par 355 : round-trip `creer`→`etat_vers`→`etat_depuis` réussi 12/12.
- « Identité de `code_proto` différente » comme cause survivante — ÉCARTÉE : aucun hash du SOURCE de 351 n'est archivé ; le `hash_code_proto` de 355 est `sha256(sorted(dir(code_proto)))`, INSENSIBLE au contenu, et `version_module=None`.
- Contraste dim 16/32 sur prototype vierge comme test de la cause — SANS MÉCANISME : `etat_vers` sur état vierge rend une forme fixe indépendante de la dimension apprise ⇒ aucune cellule de ce type ne départagera la cause (hors périmètre).
- Seul fait établi sur le 351 — un CHANGEMENT D'ÉTAT DU MONDE entre 12:25 et 15:31 (code du prototype ou environnement d'import) ; cause précise NON DÉPARTAGEABLE avec les artefacts existants (preuves manquantes : hash du source de 351, inexistant ; lecture des 389 caractères finaux).
- Indice NON CONCLUANT — `_ordre_cles` du banc 351 postule des clés `dtype_relu_identique__*` ABSENTES de la forme réelle ⇒ piste de lecture, pas cause affirmée.
- `eval/runner.py` — NON LU ⇒ nomenclature rétention/acquisition tranchée seulement au niveau DÉCLARATIF de p002 (`sens`), pas au niveau de l'implémentation ; « moyenne vide à l'étape 1 : 0 conventionnel ou étape exclue » SANS RÉPONSE DE CODE.
- `retention` de v002 = 0.7916666666666666 = 19/24 — NON DISCRIMINANT (compatible avec 0 conventionnel comme avec étape exclue).
- Numérotation des versions — `v002 reference` (code b45b2333c7f8e03a) et `v003 evaluee` (code 1c354d03b01c42eb) CONSTATÉES ; le statut « aucune `evaluee` » d'I1 est PÉRIMÉ.
- P1 de la 257 — NON_CONCLUANTE (24 décisions, dernière rendue par la Critique) : échelon 0 publié avec trace ET échelon 2 VALID, mais échelon 1 non tenté, `eval/runner.py` non lu, cause du 351 non localisée ⇒ issue NON_CONCLUANTE d'I7, avec diagnostic publiable.
- FINAL_GATE — LIVRABLE_HOLD, bloqué par `inference_validation` : `inf-8-Concepteur-1` et `inf-8-Critique-1` OUVERTES ; DRIFT_NONE ; aucun incident ; 1,5506 USD (141 appels).

## Chapitre 9 — mission 253 : contraste apparié sur p001, censure au plafond, lecture par graine
Structure et fonctionnement : artefact **350** (`dev-20261210-112109-192216`), contraste apparié rec 8 − rec 0 sur la métrique bornée [0,1] `retention_pos1` (précision sur k=4 motifs, support {0.25, 0.5, 0.75, 1.0}), 40 graines, témoins `vraie` et `sans_memoire`.
Propriétés testées et résultats :
- Session 253 — aucune exécution nouvelle (quota 0), un artefact relu (350), régressions de méthodes R281–R288 ; P1 SOUTENUE ; LIVRABLE_OK.
- Distribution des différences par graine sur `retention_pos1` — DISCRÈTE en multiples de 1/k et TRÈS ASYMÉTRIQUE : −0.75 ×3, −0.5 ×12, … (R281).
- Paires au PLAFOND dans le bras de référence — CENSURE PAR CONSTRUCTION (R287), BILATÉRALE (R288).
- « 18/40 paires censurées » — FAIT MATÉRIEL RECALCULÉ sur l'artefact validé (R286).
- Support et distribution — FILTRER PAR TÉMOIN : le support global mélange des témoins à variance nulle (`sans_memoire` = 0.0) ⇒ statistique globale NON INTERPRÉTABLE (R284).
- Unité « motif » — DÉJÀ MOYENNÉE dans la métrique (support = k valeurs distinctes) ⇒ pas de résolution par motif (R283). Réinitialisation du bruit sous un flux RNG unique — NON DISPONIBLE (R282).
- `dist_min_inter_motifs` par condition (R280) — 3.40 / 2.00 / 0.75 sont des MOYENNES par graine : rec0 ∈ {0..5} (médiane 3), rec4 ∈ {0..3} (médiane 2), rec8 ∈ {0,1,2} (médiane 1) ; intra bruitée = 4.00 sur 120 lignes.
- Le banc 350 reste — INFORMATIF mais DÉGRADÉ graduellement (médianes 3 > 2 > 1) ; aucun statut de preuve qualifiée.

## Chapitre 10 — missions 254 et 257 : désignation de la suite et novelty-check
Structure et fonctionnement : mission 254 de décision PURE — quota 0, aucun banc soumis ; novelty-check par `chercher_web` et `proposer_ressource` (16 recherches, 15 vérifications) ; trois agents, 66 appels, 0,8296 USD. La 257 reprend le fil désigné mais ne franchit pas l'échelon 1 (chapitre 8).
Propriétés testées et résultats :
- Acquis expérimental nouveau de la 254 — AUCUN : aucune expérience soumise, aucun chiffre produit ; la mission rend un LIVRABLE (proposition 255), pas un résultat.
- Seuil I2 du novelty-check — NON ATTEINT au sens STRICT : atteint seulement comme CONDITIONS DE VALIDITÉ DE LA MESURE (`np.save`/`np.load` préservant dtype et shape ; « stability gap » / moment d'évaluation) ; ZÉRO source sur le mécanisme testé, ZÉRO source tranchant la question de fond.
- « Projection aléatoire fixe + tête simple » comme front neuf — RÉFUTÉ : mécanisme PUBLIÉ (RanPAC, NeurIPS 2023, arXiv:2307.02251 ; RanDumb, NeurIPS 2024) ⇒ recadrage I2(b) : seule la LOCALISATION reste ouverte.
- Géométrie HDLSS du montage — DÉGRADATION DOCUMENTÉE par la littérature ⇒ l'hypothèse « la projection ne peut pas nuire » est CONTRAIRE aux sources lues.
- Thèse « d ∈ {16, 8, 4} ne franchit aucun régime JL » — NON ÉTABLIE : RETIRÉE huit fois, puis RÉOUVERTE au dernier tour ; entre dans la suite comme PRÉDICTION À RÉFUTER, jamais comme acquis.
- Capacité critique d'une mémoire associative à seuil de charge — SENS TRANCHÉ (α_c ≈ 0.138·N) ⇒ non reproposable comme question de fond.
- Contrat de reprise « sauvegarde → rechargement » — PRÉCÉDENT MÉTHODOLOGIQUE EXISTANT (égalité EXACTE sans tolérance) ; aucune source ne décrit la sérialisation d'une mémoire associative du prototype ⇒ question de fond OUVERTE.
- Fils ÉCARTÉS — composition KV × rejeu ; fil rejeu × SI ; politique de tampon ; baselines de p001 ; projection aléatoire fixe. Anti-entonnoir (I2) APPLIQUÉ.
- Couverture des preuves (254) — aucune expérience valide relue (mission dispensée) ; 96 identifiants valides non relus ni écartés (66 à 350) ; AUCUN statut périmé relevé.
- P1 de la 254 — SOUTENUE après sept NON_CONCLUANTE puis huit SOUTENUE ; FINAL_GATE LIVRABLE_OK (13 contrôles PASS) ; DRIFT_NONE ; 0,8296 USD.

## Chapitre 11 — dette méthodologique transverse (règles R267–R290)
Structure et fonctionnement : règles de méthode accumulées, applicables à tout banc futur ; aucune structure neuronale propre.
Propriétés testées et résultats :
- Un outil qui échoue sur un filtre n'est pas une preuve d'absence (R267) — ÉTABLI.
- Une MOYENNE ne remplace pas le PAR GRAINE ; un contraste mesuré après la fin d'une phase est CUMULATIF (R277) — ÉTABLI.
- Une dispersion attendue doit être CALCULÉE avant exécution (R274) — ÉTABLI.
- Sur une métrique bornée [0,1], vérifier AVANT le test du signe le nombre de paires au PLAFOND dans le bras de référence (R285, R287) : censure par construction, BILATÉRALE (R288) — ÉTABLI.
- Filtrer PAR TÉMOIN avant toute statistique de support/distribution (R284) — ÉTABLI.
- Une métrique de précision sur k items a l'unité déjà moyennée : pas de résolution par item (R283) — ÉTABLI.
- Un banc à RNG unique ne permet pas de « réinitialiser le bruit » : scinder la RNG (R282) — ÉTABLI.
- Trancher une inférence portant un chiffre vérifiable par RECALCUL sur l'artefact validé, pas par débat (R286) — ÉTABLI.
- Une inférence retirée par son auteur ne fonde aucun fil ; une prémisse contestée sans outil reste OUVERTE et visible (254) — ÉTABLI.
- Un novelty-check qui ne porte que sur les conditions de validité de la mesure ne satisfait pas I2 au sens strict (254) — ÉTABLI.
- Avant de concevoir un banc mesurant une propriété d'un prototype (reprise d'état, persistance, identité après rechargement), exécuter d'abord un ÉCHELON 0 de diagnostic de l'interface (R290) — ÉTABLI ; APPLIQUÉ en 257 (355, 352).
- Vérifier l'ensemble des API autorisées du bac à sable avant de rédiger un cahier des charges de soumission (R289) — ÉTABLI.
- Un `except Exception` qui n'écrit que `str(ex)` ne localise pas l'erreur : exiger `traceback.format_exc()` complet, `type(ex).__name__`, `type()` et `len()` du retour (I3 de la 257) — ÉTABLI.
- Un hash de `sorted(dir(module))` n'atteste pas l'identité d'une version : insensible au contenu du source ; sans `__version__` ni hash de source, une différence de comportement entre deux dates n'est pas imputable (257) — ÉTABLI.
- Une inférence dont une prémisse contredit la conclusion ne peut être vérifiée : elle se résout en `refutee` ou se retire (257) — ÉTABLI.
