# SYNTHESE-TECHNIQUE — état après mission 254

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
- Statuts périmés récurrents — 270, 271, 330, 333, 340, 342 (23 en 231) ; 277 et 274 en 234 ; 344 en 236 ; 239 en 238 ; 241 et 240 en 240 ; aucune en 241 ; UNE en 242, 244, 246 (268) ; UNE en 248 (249) ; aucune en 249 ; DEUX en 251 (348 et 280) ; aucune en 254.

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

## Chapitre 8 — memoire-test : p001, candidates sous p002 (345, 346), canal d'exécution, bancs 348 et 350

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)
Structure et fonctionnement : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; p001 (`hash_runner` e4fb211cee5ebe04) : quatre métriques, `seeds [0,1,2]`, `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, promotion pareto ; témoins `kv_table` (PLAFOND) et `mlp`. Registre : v001 `executee` (237), v002 `executee` (239), référence courante AUCUNE.
Propriétés testées et résultats :
- P1 de la mission 237 — NON CONCLUANT : 345 et 346 toutes deux EXPERIMENT_INVALID, 0 enregistrement.
- Registre des versions (238) — VIDE à l'issue de 236, 237 et 238.
- p001, structure de phase — ABSENTE : ni `phase`, ni `moment`, ni découpage par position, ni `identifiant_*` ⇒ clauses p002 « moment », « non-égalité », « retention formelle » CRÉATRICES (VALIDÉ).
- 345 — `--bras` et `--bruit_test_bits` JAMAIS LUS ⇒ 0 enregistrement. 346 — `identifiant_<m>` et `n_graines_discordantes_<m>` JAMAIS MESURÉES ⇒ 0 enregistrement.
- 346, câblage — DÉFAUT ÉTABLI : `bruit_test_bits` n'atteint que `generalisation_test` ⇒ bit-égalité NON INTERPRETABLE ; « métrique morte » RÉFUTÉ comme diagnostic. `courbe_retention_pos2` = `None` ; défauts contraires à I5.
- Contrôle de non-égalité binaire — INSUFFISANT : trois indicateurs (inerte / saturée / résolution) + TRAÇABILITÉ du câblage ; identifiance sur la GRILLE COMPLÈTE.
- Triplet (granularité, n_graines, MDES) comme condition SUFFISANTE — RÉFUTÉ ; MDES sous 346 ≈ 0.08 ; p002 NON GELÉ (R268).
- Canal d'exécution (238) — ÉTABLI : seul `code.py` est modifiable ; le runner est la SEULE source de vérité.
- « Écrire les métriques après chaque pas » — RÉFUTÉE ; « difficulté réelle = procédurale » NON PROUVÉE (`inf-1-Concepteur-1` OUVERTE).
- Quota — 239 : 1/6 ; 241 : 3/6, AUCUNE consommée ; 247 : 6/6, AUCUNE consommée ; 249 : DEUX soumissions en ÉCHEC D'INFRASTRUCTURE ; 253 : AUCUNE ; 254 : quota 0/0 par construction, AUCUNE soumission.
- Non-informativité de p001 (246) — ÉTABLIE : la difficulté réelle n'est PAS le statut `evaluee` mais la non-informativité de p001 ; saturation DÉCLARÉE, PAS observée.

### Mission 239 — candidate à table bornée + éviction LRU sous p001 (v002)
Structure et fonctionnement : `code.py` en table de capacité bornée avec éviction LRU, `capacite` (4 / ≥12 paires), contraste apparié par graine (I4, R278).
Propriétés testées et résultats :
- v002 `executee`, AUCUNE `evaluee`, référence courante AUCUNE ⇒ I8(i) NON SATISFAIT.
- Matrice par graine ABSENTE ⇒ I8(ii) NON SATISFAIT ; contraste capacité NON TESTÉ ; I6 NON TESTABLE.
- `retention` = 1.0 — TROIS CAUSES INDISCERNABLES ⇒ NON CONCLUANT ; plafond DÉCLARÉ.
- Sous-fil CLOS (branche 3 d'I9) ; P1 sans décision ⇒ LIVRABLE_HOLD ; 0,7361 USD.

### Mission 247 — faisabilité d'un chemin d'exécution des trois baselines sur p001
Structure et fonctionnement : p001 gelé ; trois baselines déclarées comme trois CHEMINS DE RÉPERTOIRES sans nom de module importable ; quota 6/6, aucune consommée.
Propriétés testées et résultats :
- Chemin d'exécution des baselines sur p001 — NON ATTESTÉ : clôture sur l'issue (iii) d'I8 PAR DÉFAUT D'ATTESTATION ⇒ « absence d'INSTRUMENT EXPOSÉ AUX AGENTS ».
- `lire_prototype` / `decrire_experience` / `ou_sont_les_scripts` — aucun ne désigne les baselines ; le code soumis n'est jamais ajouté à `banc/`.
- Voie « banc soumis importe » — RETIRÉE ; voie « réimplémente » — FERMÉE PAR L'INVARIANT (I4). Porte (d) — SECONDE MAIN ; porte (a) — NON TESTÉE POSITIVEMENT.
- Précisions par graine 0/1/2 et `cout` — NON TESTÉS ; quatre contrôles consignés pour toute collecte future.
- P1 NON_CONCLUANTE ; LIVRABLE_OK ; DRIFT_NONE ; 0,7696 USD ; AUCUNE convergence indépendante.

### Mission 248 — désignation de la suite (proposition 249)
Propriétés testées et résultats :
- Acquis expérimental nouveau — AUCUN ; couverture des preuves nulle.
- Novelty-check — OBTENU et SOURCÉ (12 recherches, 14 vérifications ; cinq [CLAIM_SUPPORTE] neuves) ; le SENS « charge/recouvrement dégradent la récupération » DÉJÀ TRANCHÉ ⇒ LOCALISATION sur `memoire-test` reste ouverte.
- P1 SOUTENUE ; LIVRABLE_HOLD ; 1,0639 USD ; « une inférence opérationnelle non prouvée se réécrit en RECOMMANDATION ». Statut périmé : expérience 249 (R231).

### Mission 249 — banc 348 : rétention par position vs recouvrement sous p001
Structure et fonctionnement : banc soumis sous p001 (`seeds [0,1,2]`), motifs à recouvrement contrôlé, grille fixée d'avance (rec ∈ {0,4,8}, `n_taches` ∈ {3,5}, témoin `temoin_canal`), mesure après le dernier `apprendre` (I10). Artefact : **348**, `dev-20261209-195823-444916`, **EXPERIMENT_VALID**, 18 enregistrements, régime B.
Propriétés testées et résultats :
- Validité de 348 — VALIDÉ : contrat vérifié, phases attestées, bornes [0,1] (I12) ; valeurs 0.0 / 0.25 / 0.5 / 0.75 / 1.0.
- `retention_pos<k>` au contrat (inf-4) — VALIDÉ : clés DISTINCTES et bornées, séparées de la MSE ; sortie de `repondre` NON DOCUMENTÉE.
- « `retention_pos_finale` = dernière position ANTÉRIEURE » — RÉFUTÉ : identique à `retention_pos3` sur les 9 lignes nt=3 ; pos3 = tâche COURANTE (R277).
- « La mémoire érode les tâches antérieures » — RÉFUTÉ comme conclusion de 348 (inf-5 vérifiée).
- `retention_pos3` par graine — DÉCROÎT : rec 0 = 0.50/1.00/0.50 ; rec 4 = 0.50/0.75/0.75 ; rec 8 = 0.00/0.25/0.00 ⇒ banc INFORMATIF (critère (i) SATISFAIT).
- Pente en contraste apparié (I6) — NON CONCLUANTE au sens d'I7 : `pos2` de SIGNE OPPOSÉ graine 1, IC TOUCHE zéro ⇒ échec ATTENDU (arXiv:2511.19794).
- Diagnostics A1 et A4 — NON OBSERVÉS ; `acquisition_pos3` = 0.5 à rec 8 : fait majeur NON EXPLIQUÉ. Clause I11 — NON PUBLIÉE. Témoin canal — NON SATISFAIT.
- P1 SOUTENUE ; LIVRABLE_HOLD ; DRIFT_NONE ; deux échecs d'infrastructure (quota 3/6) ; H433 NON TESTÉE ; 0,7874 USD.

### Mission 251 — banc 350 : 40 graines, contraste apparié rec 8 vs rec 0 (signe-flip exact)
Structure et fonctionnement : banc soumis sous le runner p001, motifs binaires à recouvrement contrôlé, `n_taches = 3`, recouvrement ∈ {0, 8}, graines 0..39 ; métrique déclarée `retention_agregee_p001` ; permutation à retournement de signe, IC BCa. Régime B.
Propriétés testées et résultats :
- Contraste apparié rec 8 − rec 0 (nt=3) — DISTINGUABLE au sens du test exact (p < 0.05 à n = 40) ; SEUL statut revendiqué : ni « certifié », ni « preuve qualifiée ».
- Portée — LIMITÉE : rien sur la robustesse ; rien ne mesure l'« érosion » ; appariement par graine de RNG NON CAUSAL (ρ = 0.10270).
- Statut de 350 — EXPERIMENT_VALID au registre, mais session **LIVRABLE_REJECTED** (`claims_experimentales`) ⇒ aucun chiffre de 350 n'est opposable.
- Nom `retention_agregee_p001` — EMPRUNT D'IDENTITÉ : p001 ne contient AUCUNE des métriques du banc.
- Définition de l'agrégat (I5) — RÉFUTÉ : moyenne de pos1 et pos2 (profondeurs 2 et 1). Prévision a priori de demi-largeur (0.098) — FAUSSE deux fois (R274) ; valeur descriptive avec sd observée : 0.0641.
- Couple inter/intra-motifs (I6(1), R280) — PUBLIÉ : inter DÉCROÎT, intra CONSTANT à 4.0 ⇒ NON INFORMATIF.
- Attribution causale de la chute d'`acquisition_pos3` — RETIRÉE (R277). `retention_pos_finale` — ABSENTE ⇒ I6(2) partiellement non satisfait. Témoin `sans_memoire` — NON INFORMATIF. Lecture « effet des nuls » — RETIRÉE.
- `bruit_test_bits` — EXTENSION NON PUBLIÉE (traçabilité), PAS une rupture de protocole. I7.γ — NON TRANCHÉE : plancher 2⁻³ = 0.125 ⇒ rattachement à p001 CLOS PAR DÉFAUT D'INSTRUMENT.
- Unité d'appariement (graine de RNG vs motif) — OUVERTE en 251 ; TRANCHÉE en 253 (chapitre 9).
- P1 SOUTENUE (24 décisions) ; DRIFT_NONE ; 1,1119 USD. Couverture : 95 identifiants non relus ; QUATRE statuts périmés (348 et 280).

### Mission 252 — bilan, novelty-check, désignation de la suite (proposition 253)
Structure et fonctionnement : mission de décision pure, aucun banc soumis.
Propriétés testées et résultats :
- Acquis expérimental nouveau — AUCUN ; couverture des preuves dispensée par la mission.
- Défaut de mesure de l'agrégat p001 — VÉRIFIÉ : (pos1+pos2)/2 sur 120/120 lignes ⇒ l'agrégat IGNORE pos3.
- p001 comme objet de mesure — CLOS : ni structure de phase, ni matrice par graine, ni profondeur ⇒ la suite se place sous p002 (encodeur).
- Unité d'échangeabilité (graine vs motif) — SOURCÉE (quatre [CLAIM_SUPPORTE]) mais NON TRANCHÉE.
- Proposition 253 — ÉCRITE, complète et autonome ; P1 SOUTENUE (11/11) ; LIVRABLE_OK ; DRIFT_NONE ; 0,7867 USD.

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

## Chapitre 10 — mission 254 : désignation de la suite (proposition 255) et novelty-check
Structure et fonctionnement : mission de décision PURE — quota 0, aucune hypothèse nouvelle, aucun banc soumis ; bilan lu dans les synthèses vivantes et l'inventaire ; novelty-check par `chercher_web` et `proposer_ressource` (16 recherches, 15 vérifications) ; trois agents, 66 appels, 0,8296 USD.
Propriétés testées et résultats :
- Acquis expérimental nouveau de la 254 — AUCUN : aucune expérience soumise, aucun chiffre produit ; la mission rend un LIVRABLE (proposition 255), pas un résultat.
- P1 de la 254 — SOUTENUE après SEPT NON_CONCLUANTE (tours 1 à 7) puis HUIT SOUTENUE ; les tours initiaux reprochaient au novelty-check de ne pas porter sur « l'architecture ou le mécanisme repris » (I2).
- Seuil I2 du novelty-check — NON ATTEINT au sens STRICT : atteint seulement comme CONDITIONS DE VALIDITÉ DE LA MESURE (`np.save`/`np.load` préservant dtype et shape ; « stability gap » / moment d'évaluation) ; ZÉRO source sur le mécanisme testé, ZÉRO source tranchant la question de fond. Inférence `inf-5-Documentaliste-1` VÉRIFIÉE sur pièces.
- « Projection aléatoire fixe + tête simple » comme front neuf — RÉFUTÉ : mécanisme PUBLIÉ (RanPAC, NeurIPS 2023, arXiv:2307.02251 ; RanDumb, NeurIPS 2024) ⇒ recadrage I2(b) : seule la LOCALISATION reste ouverte.
- Géométrie HDLSS du montage (16 bits, 12 motifs, plus proche voisin) — DÉGRADATION DOCUMENTÉE par la littérature (Machine Learning Springer ; arXiv:2407.05145) ⇒ l'hypothèse implicite « la projection ne peut pas nuire » est CONTRAIRE aux sources lues.
- Thèse « d ∈ {16, 8, 4} ne franchit aucun régime JL » (`inf-2-Concepteur-1`) — NON ÉTABLIE : RETIRÉE huit fois, puis RÉOUVERTE par la Critique au dernier tour (JL porte sur n POINTS, pas sur un protocole séquentiel bruité ; le paramètre décisif est le rapport d/d_in et la distance inter-motifs, non contrôlée) ; à traiter en 255 comme PRÉDICTION À RÉFUTER.
- Capacité critique d'une mémoire associative à seuil de charge — SENS TRANCHÉ (Amit, Gutfreund & Sompolinsky 1987, α_c ≈ 0.138·N) ⇒ non reproposable comme question de fond.
- Contrat de reprise « sauvegarde → rechargement » — PRÉCÉDENT MÉTHODOLOGIQUE EXISTANT (MegaCpp : égalité EXACTE sans tolérance, distincte de la dérive numérique tolérée) ; aucune source ne décrit la sérialisation d'une mémoire associative du prototype ⇒ question de fond OUVERTE.
- Fils examinés et ÉCARTÉS sans preuve ou déjà tranchés — composition KV × rejeu (quatre artefacts sans verdict, I2 interdit un cinquième banc) ; fil rejeu × SI (CLOS, NON TRANCHABLE sur P=17) ; politique de tampon (verdict enregistré) ; baselines de p001 (défaut d'attestation) ; projection aléatoire fixe (sens tranché).
- Anti-entonnoir (I2) — APPLIQUÉ : la suite n'est ni un quatrième banc sur p001 ni un affinage de KV×rejeu ; elle porte sur un front resté ouvert (persistance/reprise et localisation de la représentation sous p002).
- Quatre précisions de code formulées comme EXIGENCES DE CONTENU de la 255, pas comme amendements d'invariants (remarque de l'arbitre). Désaccord consigné NON TRANCHÉ : la durabilité « continuer d'apprendre après reprise ».
- Couverture des preuves (254) — aucune expérience valide relue (mission dispensée) ; 96 identifiants valides non relus ni écartés (66 à 350) ; AUCUN statut périmé relevé.
- P1 SOUTENUE ; FINAL_GATE LIVRABLE_OK (13 contrôles PASS) ; DRIFT_NONE ; aucun incident ; 0,8296 USD.

## Chapitre 11 — dette méthodologique transverse (règles R267–R288)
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
