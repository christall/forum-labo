# SYNTHESE-TECHNIQUE — état après mission 259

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
- Statuts périmés récurrents — 23 en 231 ; 277 et 274 en 234 ; 344 en 236 ; 239 en 238 ; aucune en 241 ; UNE en 242, 244, 246 ; UNE en 248 ; aucune en 249 ; DEUX en 251 (348 et 280) ; aucune en 254 ; aucune en 257 ; aucune en 258 ; aucune en 259.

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

## Chapitre 8 — 

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
memoire-test : p001, candidates sous p002, bancs 348 et 350
Structure et fonctionnement : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; p001 (`hash_runner` e4fb211cee5ebe04) : quatre métriques, `seeds [0,1,2]`, `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, promotion pareto ; témoins `kv_table` (PLAFOND) et `mlp`. Registre : v001 `executee` (237), v002 `executee` (239) puis promue `reference` par l'opérateur (code b45b2333c7f8e03a) ; v003 `evaluee` (opérateur, code 1c354d03b01c42eb), constatée en 257, re-mesurée sous p002 en 258.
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
- Quota — 239 : 1/6 ; 241 : 3/6, AUCUNE consommée ; 247 : 6/6, AUCUNE consommée ; 249 : DEUX soumissions en ÉCHEC D'INFRASTRUCTURE ; 253 : AUCUNE ; 254 : quota 0/0, AUCUNE ; 257 : aucune soumission consommée pour l'échelon 1 ; 258 : quota 0/0 (session de décision), AUCUNE ; 259 : 1/6 consommée, AUCUN fichier .py produit (échec d'infrastructure).
- Non-informativité de p001 (246) — ÉTABLIE : la difficulté réelle n'est PAS le statut `evaluee` mais la non-informativité de p001 ; saturation DÉCLARÉE, PAS observée.
- p002 en vigueur (257) — hash_runner `b5ecfe6005aef1e7`, dim 32, seeds [0,1,2], 5 tâches, 4 motifs, capacite 12, `metrique_retention_tache=1`.
- p002 en vigueur (259, fenêtre relue) — hash_runner `d9a3dc34c264f576` (≠ `b5ecfe6005aef1e7` déclaré dans la proposition) ; capacite 12, n_taches 5, motifs_par_tache 4, pas_par_tache 3, dim 32, bruit_bits 2, seeds [0,1,2], rejeu_plan [[2,1],[3,1]] ; cinq métriques : acquisition, retention, retention_tache_suivie (« précision sur la tâche RÉPÉTÉE (tâche 1) »), generalisation, cout (« exemples vus cumulés »).
- Mesures runner v002 (257) — acquisition 1.0, retention 1.0, generalisation 0.9167, cout 36.0, delta intra-version generalisation −0.25 ; retention de référence v002 = 0.7916666666666666 = 19/24 exactement, NON DISCRIMINANT.
- v003 `evaluee` (257) — PRÉEXISTE au registre (opérateur) ⇒ l'affirmation « aucune version `evaluee` » d'I1 est CONTREDITE PAR RETOUR D'OUTIL ; +0.3333 au registre (et non 1.0−0.75 = 0.25) ⇒ aucune valeur de PROTOTYPE.md n'est une mesure sans relecture de l'artefact.
- v002 sous p002 (258, note d'opérateur) — RE-MESURÉE : capacité 12, 5 tâches, rejeu planifié de la tâche 1 aux étapes 2-3 ; `retention_tache_suivie` = 0.75 ; acquisition = 1.0 ; generalisation = 1.0 ; retention = 0.7916666666666666 (19/24) ; cout = 84.0.
- v003 sous p002 (258, note d'opérateur) — MESURÉE : éviction par FRÉQUENCE DE RÉ-ÉCRITURE (cascade de persistance, Fusi 2005 simplifiée) ; `retention_tache_suivie` = 1.0 (vs 0.75 pour v002) MAIS acquisition courante = 0.6 (vs 1.0) ⇒ COMPROMIS stabilité/plasticité CARACTÉRISÉ ; règle pareto NON passée ⇒ PAS de promotion automatique (comportement correct).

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

### Mission 259 — memoire-test v004 : éviction hybride récence + λ·fréquence, identité v004≡v002 sous p002
Structure et fonctionnement : candidate **v004** de `memoire-test` sous p002 inchangé (capacite 12, n_taches 5, motifs_par_tache 4, pas_par_tache 3, dim 32, bruit_bits 2, seeds [0,1,2], rejeu_plan [[2,1],[3,1]], hash_runner `d9a3dc34c264f576`). Politique d'éviction hybride : `score = récence_normalisée + λ · fréquence_ré_écriture`, λ lu sur DEUX valeurs internes (lent, rapide), grille INTERNE au code, UNE seule `soumettre_candidature`. `etat_vers` doit exposer `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante` (aucune écriture de métrique runner). Régime B déclaré (exploration ; 3 graines, précision discrète en 1/4 — R285/R287/R288) ⇒ aucun marqueur de preuve qualifiée posé.
Propriétés testées et résultats :
- v004 au registre — `evaluee`, code `15afa835aedef883` ; deltas vs v002 TOUS +0.0000 sauf `cout` −0.0000 ⇒ IDENTITÉ v004 ≡ v002 sur les cinq métriques runner, 3 graines, 5 étapes.
- Contraste λ (lent vs rapide) — NON LU : aucune métrique du runner n'en dépend ; un contraste non lu n'est PAS un contraste négatif.
- Mécanisme de l'identité v004≡v002 — NON ÉTABLI : trois lectures restent hypothèses (« paramètre mort », « γ dominant », « compteurs jamais >1 ») ; départage exige la lecture de `historique/v004/code.py`, NON disponible via les outils du laboratoire.
- « v004 reproduit LRU, cause interne à la candidate » — RÉFUTÉ comme sur-conclusion : v003 n'implémente pas le score de v004 (ARCHITECTURE-V003 §1 : compteur cumulatif SANS décroissance + tie-break insertion) ; « v002=λ=0, v003=λ→∞ » est une analogie de vocabulaire, pas une identité de mécanisme ; les deltas du registre sont RELATIFS (archive §2).
- « L'éviction est un levier opérant sous p002 » — ÉTABLI (v003 déplace acquisition −0.4000, retention +0.1842, retention_tache_suivie +0.3333, generalisation −0.4000) ⇒ l'identité v004≡v002 n'est PAS imputable à l'insensibilité du harnais ; l'inférence inverse (`inf-5-Critique-1`) est RÉFUTÉE.
- `retention_tache_suivie` de v003 — AU PLAFOND (0.75 + 0.3333 = 1.0) ⇒ toute HAUSSE par v004 est STRUCTURELLEMENT INOBSERVABLE ; seule une baisse ou une égalité est mesurable (support discret {0, .25, .5, .75, 1.0}, 4 motifs/tâche).
- Contraste λ, borne de mesure — à l'étape 3 les deux λ ont NÉCESSAIREMENT des tables identiques (occupation 4/8/12/16/20 après les étapes 1..5 : la borne 12 n'est franchie qu'à l'étape 4) ⇒ zéro décision d'éviction aux étapes 1-3, alors que les 8 ré-écritures de la tâche 1 ont lieu aux étapes 2-3 ; au plus 8 décisions d'éviction aux étapes 4-5, dont aucune ne concerne un motif ré-écrit. Vérifié comme CALCUL SUR LE PROTOCOLE, conditionné à « les ré-écritures du rejeu sont des insertions nouvelles » (si mises à jour en place, `re_ecritures_par_motif` monte sans pression d'éviction).
- « L'hybride améliore le compromis stabilité/plasticité » — HORS DE PORTÉE de p002 : les cinq métriques sont des précisions sur 3 graines (résolution 1/4) + un coût ; aucune ne mesure un compromis. Le mot « compromis » n'apparaît que dans la prose de la doc v003 (interprétation d'opérateur).
- Contrôle bloquant I5 (moment de mesure) — NON SATISFAIT : delta intra-version de `retention_tache_suivie` = −1.0000, incohérent avec `final` = 0.75 ⇒ la PENTE est déclarée NON INTERPRÉTABLE ; la mesure reste enregistrée (régime d'artefact d'ordre de mesure, R290).
- Contrôle I6 (`cout`) — CONSTANT sur les bras λ (dérivé du plan : 84 = 60 + 24, delta v002→v003 = −0.0000) ⇒ `cout` EXCLU de la comparaison pareto comme métrique morte par construction.
- Critère de clôture I9 (i) — NON ÉVALUÉ : les champs d'état (`compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante`) ne sont PAS remontés ⇒ aucune discrimination d'éviction n'est lisible.
- Critère de clôture I9 (ii) — NON ATTEINT : aucun déplacement qualitatif de trajectoire entre λ lent et rapide n'est observé, mais le contraste λ n'a jamais été rendu observable.
- « p002 ne discrimine pas les politiques d'éviction » (forme généralisée) — NON POSABLE : FAUSSE si généralisée (v003 déplace `retention_tache_suivie` sous le même p002).
- H450 (une éviction est-elle sollicitée sur le chemin mesuré ?) — NON TRANCHÉE ; conditionne la lecture « λ jamais consulté » (`inf-8-Concepteur-1`, OUVERTE et CONTESTÉE : sa prémisse P3 suppose la branche d'éviction atteinte).
- Promotion de v004 — AUCUNE : règle pareto non passée ; aucun marqueur de preuve qualifiée posé (régime B).
- Suites conditionnelles NOTÉES, non exécutées — (1) lecture de `historique/v004/code.py` en PRIORITÉ ABSOLUE (débloquerait (i), (ii), (iv), (v)) ; (2) `eviction_egalite` ∈ {ordre_insertion, aléatoire} ; (3) p003 `capacite 20` avec protocole VERSIONNÉ (jamais un paramètre interne déguisé « sous p002 inchangé »).
- Fait durable de la session — DÉFAUT DE HARNAIS : code par version ILLISIBLE par les agents, champs d'état non remontés ; seule chose établie de façon robuste.
- Incident — ÉCHEC D'INFRASTRUCTURE : aucun fichier `.py` produit, 1/6 soumissions consommées (Concepteur, tour 4).
- P1 de la 259 — NON_CONCLUANTE (24 décisions, dernière rendue par la Critique) ; FINAL_GATE LIVRABLE_HOLD, bloqué par `inference_validation` (`inf-8-Concepteur-1`) ; DRIFT_NONE ; 0,7993 USD (80 appels).
