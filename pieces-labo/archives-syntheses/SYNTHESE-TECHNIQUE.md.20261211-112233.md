# SYNTHESE-TECHNIQUE — état après mission 263

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Version resserrée : acquis antérieurs conservés en forme condensée ; le détail mission par mission est dans la synthèse banalisée et les rapports archivés.)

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
Structure et fonctionnement : bancs historiques ; puis tanh 6→2→1 (P=17), MSE, SGD lr=0.05, phase A 200 pas, ancrage si=1, phase B rejeu contingent + pénalité SI, phase neutre de mesure ; 2×2 × 16 graines.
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
- Statuts périmés récurrents — 23 en 231 ; 277/274 en 234 ; 344 en 236 ; 239 en 238 ; aucune en 241 ; UNE en 242, 244, 246, 248 et 261 ; aucune en 249, 254, 257, 258, 259, 260 et 262 ; DEUX en 251 ; QUATRE en 263 (262 ×1, 355 ×3).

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

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)
Structure et fonctionnement : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; p001 (`hash_runner` e4fb211cee5ebe04) : quatre métriques, `seeds [0,1,2]`, `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, promotion pareto ; témoins `kv_table` (PLAFOND) et `mlp`. Registre : v001 `executee` (237), v002 `executee` (239) puis promue `reference` (b45b2333c7f8e03a) ; v003 `evaluee` (1c354d03b01c42eb), constatée 257, re-mesurée sous p002 en 258 ; v004 `evaluee` (15afa835aedef883, 259). Référence courante lue en 261 : **v002**.
Propriétés testées et résultats :
- P1 de la 237 — NON CONCLUANT : 345 et 346 toutes deux EXPERIMENT_INVALID, 0 enregistrement. Registre des versions VIDE à l'issue de 236-238.
- p001, structure de phase — ABSENTE ⇒ clauses p002 « moment », « non-égalité », « retention formelle » CRÉATRICES (VALIDÉ).
- 345 — `--bras`/`--bruit_test_bits` JAMAIS LUS ⇒ 0 enr. 346 — `identifiant_<m>`/`n_graines_discordantes_<m>` JAMAIS MESURÉES ⇒ 0 enr. ; `bruit_test_bits` n'atteint que `generalisation_test` ⇒ bit-égalité NON INTERPRETABLE ; `courbe_retention_pos2` = `None`.
- Contrôle de non-égalité binaire — INSUFFISANT : trois indicateurs (inerte / saturée / résolution) + TRAÇABILITÉ du câblage ; identifiance sur la GRILLE COMPLÈTE.
- Triplet (granularité, n_graines, MDES) comme condition SUFFISANTE — RÉFUTÉ ; MDES sous 346 ≈ 0.08 ; p002 NON GELÉ (R268).
- Canal d'exécution (238) — ÉTABLI : seul `code.py` modifiable, le runner SEULE source de vérité ; « difficulté réelle = procédurale » NON PROUVÉE.
- Quota — 239 : 1/6 ; 241 : 3/6 AUCUNE ; 247 : 6/6 AUCUNE ; 249 : DEUX échecs d'infrastructure ; 253 : AUCUNE ; 254 : 0/0 ; 257 : aucune pour l'échelon 1 ; 258 : 0/0 ; 259 : 1/6, aucun `.py` produit ; 260 : 0/0 ; 261 : 2/6 dont UNE sur échec d'infrastructure ; 262 : 0/0 ; 263 : 0/3 mission (0/6 outil), désaccord de comptage NON TRANCHÉ.
- Non-informativité de p001 (246) — ÉTABLIE ; saturation DÉCLARÉE, PAS observée.
- p002 en vigueur (257) — hash_runner `b5ecfe6005aef1e7`, dim 32, seeds [0,1,2], 5 tâches, 4 motifs, capacite 12, `metrique_retention_tache=1`.
- p002 en vigueur (259) — hash_runner `d9a3dc34c264f576` (≠ `b5ecfe6005aef1e7` déclaré) ; capacite 12, n_taches 5, motifs_par_tache 4, pas_par_tache 3, dim 32, bruit_bits 2, seeds [0,1,2], rejeu_plan [[2,1],[3,1]] ; cinq métriques : acquisition, retention, retention_tache_suivie, generalisation, cout.
- Mesures runner v002 (257) — acquisition 1.0, retention 1.0, generalisation 0.9167, cout 36.0 ; retention de référence = 0.7916666666666666 = 19/24 exactement, NON DISCRIMINANT.
- v003 `evaluee` (257) — PRÉEXISTE au registre (opérateur) ; +0.3333 au registre (et non 1.0−0.75 = 0.25) ⇒ aucune valeur de PROTOTYPE.md n'est une mesure sans relecture de l'artefact.
- v002 sous p002 (258) — `retention_tache_suivie` = 0.75 ; acquisition = 1.0 ; generalisation = 1.0 ; retention = 19/24 ; cout = 84.0.
- v003 sous p002 (258) — éviction par FRÉQUENCE DE RÉ-ÉCRITURE (cascade de persistance, Fusi 2005 simplifiée) ; `retention_tache_suivie` = 1.0 (vs 0.75) MAIS acquisition courante = 0.6 (vs 1.0) ⇒ COMPROMIS stabilité/plasticité CARACTÉRISÉ ; règle pareto NON passée.

### Missions 239 à 253 — sous-fil prototype sous p001
Structure et fonctionnement : 239 candidate v002 ; 247 faisabilité des baselines ; 248 désignation ; 249 banc 348 ; 251 banc 350 (40 graines) ; 252 bilan et clôture de p001 ; 253 relecture par graine de 350.
Propriétés testées et résultats :
- 239 — v002 `executee`, aucune `evaluee`, matrice par graine ABSENTE ⇒ I8(i)/I8(ii) NON SATISFAITS ; `retention` = 1.0 à TROIS CAUSES INDISCERNABLES ; sous-fil CLOS par fait de PROTOCOLE.
- 247 — chemin d'exécution des trois baselines sur p001 NON ATTESTÉ ⇒ clôture PAR DÉFAUT D'ATTESTATION ; quota 6/6, AUCUNE consommée.
- 248 — aucun acquis expérimental ; « charge/recouvrement dégradent la récupération » DÉJÀ TRANCHÉ ⇒ LOCALISATION ouverte.
- 249 (banc **348**, `dev-20261209-195823-444916`, VALID, 18 enr.) — INFORMATIF : `retention_pos3` par graine NON CONSTANT ; « la mémoire érode les tâches antérieures » RÉFUTÉ ; seuil d'I6 NON atteint ; témoin canal NON SATISFAIT.
- 251 (banc **350**, 40 graines) — DISTINGUABLE au sens du test exact, SANS statut de preuve qualifiée ; LIVRABLE_REJECTED ⇒ aucun chiffre opposable ; agrégat = (pos1+pos2)/2 ⇒ I5 RÉFUTÉ.
- 252 — défaut de mesure de l'agrégat p001 VÉRIFIÉ sur 120/120 lignes ⇒ l'agrégat IGNORE pos3 ; p001 CLOS comme objet de mesure.
- 253 — paires au plafond CENSURÉES PAR CONSTRUCTION (R287), BILATÉRALE (R288) ; différences discrètes en multiples de 1/k (R281) ; filtrer PAR TÉMOIN (R284) ; unité « motif » DÉJÀ MOYENNÉE (R283) ; RNG unique ⇒ pas de « réinitialisation du bruit » (R282).

### Mission 257 — échelons 0 et 2 publiés (355, 354, 352), échelon 1 non franchi
Structure et fonctionnement : prototype `memoire-test` sous p002 ; échelon 0 = diagnostic d'interface avec trace complète ; échelon 1 = une version `evaluee` produite DANS la mission ; échelon 2 = reprise d'état clé par clé + témoin de corruption non vacant.
Propriétés testées et résultats :
- Échelon 0 (exp. **355**, VALID) — PUBLIÉ AVEC TRACE COMPLÈTE : `dev-20261210-153126-788239/sortie`, SHA256 `d18a77baf47bfd0d40235ef7b44a4024bd58cd6b5cc78abafe9545a5794d31eb` ; 12/12 `statut=OK`, `traceback_complet` VIDE, `len_retour=4`, `n_cles_etat=3`, en dim 16 ET 32.
- Échelon 0, exp. **352** (VALID) — `dev-20261210-143814-860968`, SHA256 `f9a576d5368a1fffc4a0ca67f13b5f53d084b83f2b7a34092ba6355b0026cd84` ; 15 lignes `statut=OK`.
- Échelon 2 (exp. **354**, VALID) — reprise d'état clé par clé, test de SÉRIALISATION et non de compétence ; témoin de corruption NON VACANT.
- Échelon 1 — NON FRANCHI : aucune version `evaluee` PRODUITE DANS LA MISSION (v003 préexiste, opérateur).
- Cause du `tuple index out of range` du 351 — NON LOCALISÉE : signature `creer(dim, dim)` RÉFUTÉE (352) ; « dim 16 incompatible » RÉFUTÉE par sa propre prémisse ; aliasing RÉFUTÉ ; identité de `code_proto` ÉCARTÉE (`hash_code_proto` = `sha256(sorted(dir()))`, insensible au contenu).
- Seul fait établi sur le 351 — CHANGEMENT D'ÉTAT DU MONDE entre 12:25 et 15:31 ; cause NON DÉPARTAGEABLE.
- `eval/runner.py` — NON LU ⇒ nomenclature rétention/acquisition tranchée seulement au niveau DÉCLARATIF de p002.
- P1 de la 257 — NON_CONCLUANTE (24 décisions) ; LIVRABLE_HOLD ; DRIFT_NONE ; 1,5506 USD (141 appels).

### Mission 259 — v004 : éviction hybride récence + λ·fréquence, identité v004≡v002
Structure et fonctionnement : candidate **v004** sous p002 inchangé ; score d'éviction `récence_normalisée + λ · fréquence_ré_écriture` ; UNE seule `soumettre_candidature` ; régime B déclaré ⇒ aucun marqueur de preuve qualifiée.
Propriétés testées et résultats :
- v004 au registre — `evaluee` (code `15afa835aedef883`) ; deltas vs v002 TOUS +0.0000 sauf `cout` −0.0000 ⇒ IDENTITÉ v004 ≡ v002, 3 graines, 5 étapes.
- Contraste λ — NON LU : aucune métrique du runner n'en dépend ; un contraste non lu n'est PAS un contraste négatif.
- Mécanisme de l'identité — NON ÉTABLI ; départage exige `historique/v004/code.py`, hors outils.
- « v004 reproduit LRU, cause interne à la candidate » — RÉFUTÉ comme sur-conclusion ; deltas RELATIFS.
- « L'éviction est un levier opérant sous p002 » — ÉTABLI (v003 : acquisition −0.4000, retention +0.1842, retention_tache_suivie +0.3333, generalisation −0.4000).
- `retention_tache_suivie` de v003 — AU PLAFOND (1.0) ⇒ toute HAUSSE par v004 STRUCTURELLEMENT INOBSERVABLE (support {0, .25, .5, .75, 1.0}).
- Contraste λ, borne de mesure — table (12) franchie à l'étape 4 seulement ⇒ zéro décision d'éviction aux étapes 1-3 alors que les 8 ré-écritures de la tâche 1 ont lieu aux étapes 2-3. CALCUL SUR LE PROTOCOLE, conditionné.
- « L'hybride améliore le compromis stabilité/plasticité » — HORS DE PORTÉE de p002.
- Contrôle I5 — NON SATISFAIT : delta intra-version de `retention_tache_suivie` = −1.0000 vs `final` 0.75 ⇒ PENTE NON INTERPRÉTABLE (R290). Contrôle I6 (`cout`) — CONSTANT (84 = 60 + 24) ⇒ EXCLU du pareto.
- Critère de clôture I9 — (i) NON ÉVALUÉ ; (ii) NON ATTEINT. « p002 ne discrimine pas les politiques d'éviction » — NON POSABLE (v003 déplace `retention_tache_suivie` sous le même p002).
- H450 — NON TRANCHÉE ; `inf-8-Concepteur-1` OUVERTE et CONTESTÉE ; promotion de v004 AUCUNE.
- Fait durable — DÉFAUT DE HARNAIS : code par version ILLISIBLE par les agents, champs d'état non remontés ; 1/6 soumissions consommées, aucun `.py` produit.
- P1 de la 259 — NON_CONCLUANTE (24 décisions) ; LIVRABLE_HOLD ; DRIFT_NONE ; 0,7993 USD (80 appels).

### Missions 260 et 262 — désignation pure : novelty-checks sourcés, propositions 261 et 263
Structure et fonctionnement : sessions de DÉCISION pure (quota 0/0, aucune expérience, aucune hypothèse nouvelle). 260 : novelty-check (2 [CLAIM_SUPPORTE], 4 [URL_OK]) et proposition 261 (non lancée). 262 : bilan des sources vivantes, novelty-check du fil « éviction / consolidation sous capacité bornée », proposition 263, 15 recherches web.
Propriétés testées et résultats :
- Objet des sessions — AUCUNE EXPÉRIENCE ; couverture des preuves sans objet ; les expériences valides non relues restent NON RELUES.
- 260, sources [CLAIM_SUPPORTE] — DEUX : Benna & Fusi 2016 (DOI 10.1038/nn.4401), Fusi, Drew & Abbott 2005 (Neuron 45(4):599-611) ⇒ mécanisme DOCUMENTÉ, véhicule RECEVABLE ; conditions et granularité de l'éviction sous capacité bornée NON ÉTABLIES sur CE prototype.
- 260, pistes [URL_OK] — QUATRE, NON LUES ; « éviction guidée par l'interférence » NI ÉTABLIE NI ÉCARTÉE.
- 260, bornage du fil éviction — un nouveau banc sous p002 inchangé serait un RE-MESURAGE non recevable (I5 anti-re-mesurage) ; deux réserves bloquantes déclarées (`n_evictions` ; clause « préalable unique → 262 »).
- 262, sources [CLAIM_SUPPORTE] citées — Forgetting and Eviction in AI Agent Memory ; Forget Forgetting arXiv:2502.07274v5 ; Priority Decay vs LRU ; Fusi 2005 ; Neural Subspace Reallocation arXiv:2606.30067 ; Díaz-Rodríguez et al. arXiv:1810.13166 ; When Prediction Doesn't Pay (alphaXiv) ; An Appraisal of Incremental Learning Methods §4.5 ; arXiv:2611.04309.
- 262, pistes restées [URL_OK] — arXiv:2609.03900, MemoryAgentBench, arXiv:2608.26846, arXiv:2507.10443 : NON LUES, aucun fait affirmé.
- 262, cadrage BWT — delta de `retention` entre 1re et dernière étape lu comme BWT intra-run, métrique STANDARD (Díaz-Rodríguez ; §4.5) — cadrage, pas preuve qualifiée ; avertissement « recency near-optimal » consigné (contre-indication à une éviction hybride naïve).
- 262, question exacte de la 263 — 256 caractères (marge 144 sous la borne 400) ; dépendance conditionnelle échelon 0 → volet éviction DÉCLARÉE.
- Décisions P1 — 260 : SOUTENUE (15 décisions) ; 262 : SOUTENUE (11 décisions). FINAL_GATE : LIVRABLE_OK pour les deux (12 PASS) ; DRIFT_NONE ; aucun incident ; 0,5487 USD (260) et 0,9393 USD (262).

### Mission 263 — échelon 0 sous p002 : le cardinal de clés distinctes n'est PAS observable (356 INVALID)
Structure et fonctionnement : mission exécutante sous p002 **inchangé** (capacité 12, 5 tâches, 4 motifs/tâche, 3 pas/tâche, dim 32, seeds [0,1,2], rejeu_plan [[2,1],[3,1]]). Un seul artefact produit : expérience **356** (`dev-20261211-094747-697111`), banc publiant `n_evictions_cumul` par étape et deux métriques de cardinal, lu après `apprendre` en phase `entrainement`. Aucune candidate soumise : volet p003 / v005 / matrice BWT conditionnellement NON EXÉCUTÉ (I3). Quota 0/3 mission (0/6 outil), désaccord de comptage non tranché.
Propriétés testées et résultats :
- Échelon 0 sous p002 (exp. **356**) — INVALIDE_METHODOLOGIQUEMENT : EXPERIMENT_INVALID au registre, motif « poids cles/valeurs jamais modifiés après init » ⇒ l'échelon 0 n'est PAS RENDU.
- Cardinal de clés distinctes avant franchissement — INDÉTERMINÉ PAR LES SOURCES LUES : le code exécuté affecte `cles = etat["cles"]` et ne publie JAMAIS `len(etat["cles"])` ; les deux métriques de cardinal valent `len(etat)` = 3 (champs `cles`, `n_evictions`, `valeurs`), indépendamment de la capacité 12 ⇒ `n_cles_distinctes_fournies` = 3 est un cardinal de SCHÉMA, pas un cardinal de table.
- `n_evictions_cumul` de 356 — CHIFFRE NON OPPOSABLE : 0 aux étapes 1-9, 5 à l'étape 10, 10 aux étapes 13-15, identique sur les 3 graines ; l'OBJET ÉVINCÉ N'EST PAS IDENTIFIÉ ⇒ un compteur qui s'incrémente n'établit pas qu'une capacité de 12 est franchie.
- « La pression de sélection existe réellement sur ce prototype » — RÉFUTÉ ; formulation contrôlée retenue : « un compteur nommé `n_evictions` s'incrémente à partir de l'étape 10, identiquement sur 3 graines ; l'objet évincé n'est pas identifié ».
- « Le calendrier de pression est arithmétiquement déterminé (4 clés/pas, saturation au pas 3) » — RÉFUTÉ sur pièce de code : `_generer_motifs` tire 4 motifs par TÂCHE (20 au total) et `_construire_exemples` fournit les mêmes 4 motifs aux 3 pas d'une tâche ⇒ ≈ 4×(n° de tâche) clés distinctes ; saturation entre les pas 4 et 7, pas au pas 3.
- « 3 clés distinctes < 12 ⇒ pas de saturation possible » — RÉFUTÉ : la prémisse confond cardinal de schéma (3) et cardinal de table.
- « Même un banc VALID ne rend pas l'échelon 0 » — RETIRÉE par ses auteurs : défaut de traçabilité, non impossibilité.
- « 1.0 en absolu » comme valeur dérivée (v003) — RETIRÉE : le niveau 1.0 est PUBLIÉ dans la doc du prototype ; la règle I5 (pas de soustraction de deltas) reste juste.
- « Aucune métrique du runner ne dépend de λ » — RETIRÉE comme fait opposable : p002 ne déclare aucun λ ⇒ « ignoré » et « sous le seuil » INDISCERNABLES ; seul fait opposable : « deltas v004 tous +0.0000 ».
- Contraste v002→v003 sur `retention_tache_suivie` (0.75 → 1.0) — CENSURÉ PAR LE PLAFOND dans son bras v003 (R285/R288) : écart PLAFONNÉ, non une réduction de BWT ; ≤ 3 paires appariables ⇒ aucune inférence statistique fondée.
- Manque C (niveaux par tâche et par étape) — NON PUBLIÉ : la matrice `R_i,j` par tâche et par étape est ABSENTE du registre ; un delta intra-version n'en tient pas lieu.
- Volet p003 / v005 / matrice BWT (étapes 3-5) — NON EXÉCUTÉ : conditionné à un échelon 0 « non » MESURÉ (I3) ; p003 reste bloquée par I4 (écriture opérateur).
- Statuts périmés (couverture des preuves) — QUATRE : 262 déclarée invalide (registre VALID) ; 355 déclarée invalide ×3 (registre VALID).
- Statut final de la 263 — **P1 = NON_TESTEE** (24 décisions, dernière rendue par la Critique) ; FINAL_GATE **LIVRABLE_OK** (12 contrôles PASS ; couverture_preuves N_A) ; DRIFT_NONE ; aucun incident ; 0,9259 USD (100 appels) ; 355 relue, 98 expériences valides non relues.
