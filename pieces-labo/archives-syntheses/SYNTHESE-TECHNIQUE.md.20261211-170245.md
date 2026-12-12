# SYNTHESE-TECHNIQUE — état après mission 275

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Acquis antérieurs très condensés — détail dans SYNTHESE-BANALISEE.md et rapports archivés.)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; 330 INVALIDE_METHODOLOGIQUEMENT.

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

## Chapitre 4 — bancs historiques et composition rejeu × SI (P=17)
Structure et fonctionnement : bancs historiques ; tanh 6→2→1 (P=17), MSE, SGD lr=0.05, phase A 200 pas, ancrage si=1, phase B rejeu contingent + pénalité SI, phase neutre de mesure ; 2×2 × 16 graines.
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie ; audit contrat↔metrics.json CLOS (284/286/287/289 VALID ; 285/288 INVALID) ; fil granularité CLOS faute d'expérience valide.
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires et budgets VIVANTS ; point de calcul LOCALISÉ (197).
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 5 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326 VALID) ; 330 INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne ≲ 0.05 ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; contraste CUMULATIF (R277) ; régime « petit » NON VIERGE (= 335).
- Statuts périmés — 23 en 231 ; 277/274 en 234 ; 344 en 236 ; QUATRE en 263 ; UNE en 266 et 269 (357, non retenues) ; AUCUN en 264-268, 270, 271, 272, 274 et 275.

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 — tirage {informe, aleatoire, aucun} × rejeu {0,1}, P=17, 16 graines ; 332 — σ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0 ; 335 — trois tâches, ordres appariés A→B→C vs C→B→A, rejeu RARE, 32 cellules (VALID).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; diff_simple = old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ (206) : GEL TOTAL 17/17 (R220).
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; proportionnalité en σ EN POPULATION (R²=0.99955).
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; effet d'ordre (218) : inférence RETIRÉE.
- Identité de tâche entre ordres dans 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide 32/32 ; `retention_pos3` = 0 sur 32/32 ; pos3 = tâche COURANTE (R277).

## Chapitre 7 — banc 337, 340, 341, 342, 343, 344
Structure et fonctionnement : 337 (INVALID) ; 340 (VALID, 16 × 3) ; 341 (VALID, 16 × 2) ; 342 (VALID, 32 × 3) ; 343 (7 cellules × 32 graines) ; 344 (VALID, 2 bras × 32).
Propriétés testées et résultats :
- 337 — budget substitué PRODUIT mais NON CERTIFIÉ ; dose NON APPARIÉE ; SIGNE INVERSE entre ordres ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé ; budget apparié NON DISCRIMINANT (3200/3200/0) ; colonne `bras` DÉCORATIVE.
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, disp. 0.459) ; d_acq NON CERTIFIÉ (0.0913, 14/16) ; confondant `n_exemples_vus` PUBLIÉ, NON CONTRÔLÉ.
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs (32/32) ; sous-puissance 1.459 × ⇒ fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; localisation inter-bras RÉFUTÉE (R277) ; deux MSE écrites AVANT la phase C ⇒ bit-identiques PAR CONSTRUCTION.
- 344 — non-identifiance VALIDÉE : deux métriques bit-identiques sur 32 graines ; seules `retention_A_apres_3` (33.680822 vs 36.212129) portent une conclusion.
- Attribution des trois INVALID (337, 338, 339) — RÉFUTÉE comme imputable au gate : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — prototype memoire-test (p002) : cardinal de table et versions v002–v006

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous protocole p002 (`hash_runner` d9a3dc34c264f576 ; capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]] ; `metrique_retention_tache: 1`). Interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (plus-proche-voisin Hamming). 357 (EXPERIMENT_VALID, manifeste `8cdfe7ce6ce4e497f6909b79646023de354c98d16d5ef74cff1ca75b446478b5`) mesure le cardinal de TABLE. Registre des versions (relu en 275) : v002/référence, v003/evaluee, v004/evaluee, v005/evaluee, v006/evaluee ; courbe finale de v002 : acquisition=1.0, generalisation=1.0, retention=0.7916666666666666, retention_tache_suivie=0.75, cout=84.0. Mission 275 : candidate v006 soumise (réserve dédiée par tâche, capacité totale 12), session close en LIVRABLE_HOLD.
Propriétés testées et résultats :
- Cardinal de TABLE (non cardinal de schéma) après `apprendre`, par graine et par pas — VALIDÉ : 4 → 8 → 12, plafonné à 12.
- Témoin `table_vierge` — VALIDÉ : [0, 0, 0] sur les 3 graines.
- Round-trip de sérialisation — VALIDÉ : cardinal 12/12, non paresseux, pas d'aliasing.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉ : compteur sérialisé, ABSENT des métriques du banc.
- `acquisition` comme mesure de rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle : `_evaluer` interroge `(m, m)`).
- `retention_tache_suivie` comme contraste dans 357 — NON CONCLUANT : 1.0 sur 3 × 15 pas, sans variance (R284/R179).
- Écart inter-graines de `retention` et `generalisation` dans 357 — NUL par construction ⇒ usage inférentiel interdit.
- `cout` comme coût dans 357 — INVALIDE comme coût : c'est un CARDINAL (`_n_cles`).
- Indice interne d'éviction dans 357 — NON CONCLUANT : `retention` = 0.5 au pas 4 n'atteste pas l'objet évincé.
- Désaccord de prédictions état appris / état vidé (I4.b) — NON INTERPRÉTABLE : mesure l'ACCÈS et le repli, PAS la persistance sous éviction.
- Statut de I7.ii (« la table porte réellement les motifs ») — NON INTERPRÉTABLE : contrôle discriminant non exécuté.
- `retention_tache_suivie` = −1.0000 de la documentation v002 — INVALIDE_METHODOLOGIQUEMENT (impossible pour une précision bornée).
- Code exécuté de 357, `_evaluer` (266) — `retention` calculée sur un ensemble CROISSANT (4→8→12→16→20) sur table plafonnée à 12 ⇒ décroissance ATTENDUE PAR CONSTRUCTION.
- Attribution de la décroissance de `retention` à la politique d'éviction — RÉFUTÉ : artefact de formule.
- Contribution mesurable de la politique d'éviction dans 357 — NON OBSERVABLE : `desaccord_p2_p2prime_par_motif` = [0,0,0], `aliasing_p2_p3` = [False × 3].
- Contraste de deux politiques d'éviction sur ce prototype — NON TESTÉ : 357 ne teste qu'une politique.
- Découpage de `retention` en matrice `R[i,j]` sous p002 inchangé — NON RECEVABLE comme mission (`metrique_retention_tache: 1` ⇒ R[i,1] ; re-mesurage habillé, I5).
- Déclarabilité du protocole p003 par les agents — NON ATTESTÉE (bloc JSON du runner).
- Matrice `R[i,j]` à dénominateur fixe — NON TESTÉE : aucune expérience soumise en 267, 269, 271, 272, 274 ni 275.
- Re-lisibilité des états `etat/v002` et `etat/v003` — NON ATTESTÉE (état post-rejeu contaminé, `rejeu_plan [[2,1],[3,1]]`).
- Forme du compteur de fréquence de v003 (décroissance ou non) — NON ATTESTÉE : code non lu ; ouverte après 269, 271, 272, 274 et 275.
- Distance inter-motifs sous `dim=32, bruit_bits=2` — INCONNUE ; bruit RELATIF non déclaré.
- Étape 0 de 269 (lire le calcul de rétention du runner) — NON FRANCHIE : `eval/runner.py` inaccessible.
- Constructibilité de `R[i,j]` par le runner — NON ATTESTÉE : paramètre bloquant NOMMÉ, pas un résultat.
- Ordre d'agrégation de `retention` (graines × tâches) — NON DÉCLARÉ.
- Sens de `cout` (270) — CONTRADICTION ÉTABLIE ET NON RÉSOLUE : p002 dit « exemples vus cumulés », v002 publie 84.0, la synthèse 265 lit `_n_cles` ⇒ DEUX SENS INCOMPATIBLES ; `cout` RETIRÉ des garde-fous et EXCLU de « non dégradées ».
- Fil « éviction hybride fréquence+récence à compteurs à décroissance » (270) — DÉSIGNÉ comme suite ; non réfutée.
- Verdict de mission 271 — NON CONCLUANTE (P1, 24 décisions) : mission de PROPOSITION ; AUCUNE candidate soumise, AUCUNE expérience VALID relue, AUCUN marqueur ; LIVRABLE_OK ; DRIFT_NONE ; 0,5865 USD.
- Lecture conjointe `acquisition` × `retention_tache_suivie` (271) — NON PRONONÇABLE : n'existe qu'APRÈS exécution d'une candidate ; verdict STRUCTUREL.
- Bases d'agrégation (271) — DISTINCTES : `retention` = 19/24, `retention_tache_suivie` = 9/12 ; seuil 0.02 sur 0.7917 = 0.01583 absolu, INFÉRIEUR au pas 1/24 (0.04167).
- Conclusion « non-dégradation = stabilité exacte » (271) — NON RETENUE : inférence sur le dénominateur 24 RETIRÉE ; seul le fait 19/24 subsiste.
- Amélioration mécanique d'`acquisition` au-delà de la référence — IMPOSSIBLE À DÉMONTRER (271) : v002 publie 1.0 ; seuil 0.02 en max exigerait ≥ 1.02 ⇒ seule la non-dégradation [0.98 ; 1.0] est évaluable.
- « Point unique » de mesure saturée (271) — RETIRÉ au profit d'une bande `acquisition ∈ [0.98 ; 1.0]`.
- v003 comme avancement (271) — EXCLUE de I6 : DÉPLACEMENT (acq −0.4000, gen −0.4000, rts +0.3333).
- v004 comme candidate (271) — EXCLUE de I6 pour « aucun contraste testé » : cinq deltas exactement nuls, codes différents.
- Lecture d'un « succès » sur deltas nuls (271) — REFUSÉE (« v004 bis »).
- Application de I6 en 271 — AUCUNE ISSUE DÉCLENCHÉE ⇒ axe éviction NI clos NI avancé ; décompte inchangé (1 candidate effective, 0 promotion).
- Protocole p002 relu au runner (272) — FAIT ÉTABLI : capacite 12, n_taches 5, motifs_par_tache 4, pas_par_tache 3 ⇒ 20 motifs demandés pour 12 emplacements ; rejeu_plan [[2,1],[3,1]] ; seeds [0,1,2] ; metrique_retention_tache 1.
- Régime de charge de p002 (272) — SOUS-CAPACITÉ (working set > cache) : l'éviction est sollicitée PAR CONSTRUCTION ; écart inter-politiques documenté comme PETIT, échec non attribuable à la politique seule (2607.00394, 2608.20280, HPCA 2012 [CLAIM_SUPPORTE]).
- Saturation de la référence v002 sur `retention_tache_suivie` (272) — OBSERVABLE AVANT TOUTE CANDIDATE (apprentissage intra-version −1.0000 ; `retention` −0.5000) ; statut : lecture d'interface.
- v005 au registre des versions (274) — FAIT ÉTABLI par lecture du registre (rapport 274, `lire_prototype('memoire-test')`) : v005/evaluee, deltas vs v002 — acquisition −0.3000, retention_tache_suivie +0.3333 ; protocole p002, moyennes sur seeds [0,1,2]. Statut : lecture d'artefact, pas un résultat produit par la session.
- « Deux politiques distinctes ⇒ même déplacement ⇒ levier politique borné » (274) — RÉFUTÉ comme inférence : v003 (acq −0.4000) et v005 (acq −0.3000) ne rendent PAS le même effet global ; l'égalité sur `retention_tache_suivie` (+0.3333 des deux côtés) est une COÏNCIDENCE DE QUANTIFICATION (métrique discrète, dénominateur 12 — R283/R281), pas une identité de mécanisme ni une preuve de saturation.
- Écartement de la candidate C1 « granularité d'allocation de capacité par tâche » (274) — DÉCISION de session : écartée par ANTI-RE-MESURAGE (I5) ; le levier est un mécanisme DOCUMENTÉ (CORE arXiv:2402.01348 [CLAIM_SUPPORTE] ; GEM 2017 [URL_OK] ; Scientific Reports s41598-025-31685-9 [URL_OK] ; survey arXiv:2407.09061 [URL_OK]) et la manipulation envisagée ne dépassait pas le re-mesurage d'un contraste déjà tranché ; aucun chiffre nouveau produit.
- Verdict de mission 274 — NON CONCLUANTE (P1, 14 décisions, dernière par la Critique) : PROPOSITION ; quota 0 ; AUCUNE soumission, AUCUNE expérience VALID relue, AUCUN marqueur ; FINAL_GATE LIVRABLE_HOLD sur le SEUL `inference_validation` (inférence ouverte `infi-8-livrable-1`, OPERATIONAL) ; DRIFT_NONE ; aucun incident ; 1,1874 USD (99 appels, 18 recherches web).
- v006 au registre des versions (275) — FAIT ÉTABLI par lecture du registre : v006/evaluee, candidate « réserve dédiée à la tâche 1 + pool partagé, somme effective des capacités = 12 » ; le registre porte, comme pour v003 et v005, un delta `retention_tache_suivie` de **+0.3333** vs v002 (moyennes seeds [0,1,2]). Statut : lecture d'artefact, PAS un résultat de la session.
- Attribution du delta `retention_tache_suivie` +0.3333 au levier « répartition de capacité par tâche » — NON ÉTABLIE : aucun artefact lu n'atteste ni le support ni le DÉNOMINATEUR de `retention_tache_suivie` dans le runner ; 357 mesure une AUTRE grandeur sous le même nom (tâches suivies [2,3], dénominateur 8 motifs, constante 1.0) ⇒ `rts_denominateur` NON ATTESTÉ.
- Explication « l'égalité +0.3333 sur v003/v005/v006 = même saut discret de dénominateur » (275) — INFÉRENCE RÉFUTÉE (résolution enregistrée, convergence INDEPENDANT) : le fait brut d'égalité subsiste, son explication n'est étayée par aucun artefact lu.
- Dossier de run de v006 adressable par `lire_resultats` — NON : `lire_resultats(dossier='historique/v006')` REFUSÉ ⇒ valeurs PAR GRAINE de v006 NON ACCESSIBLES ; seul l'agrégat du registre est lisible.
- `retention_tache_suivie` dans 357 (recalcul 275) — CONSTANTE : 1.0 sur 15 étapes × 3 graines (support {1.0}) ; dénominateur visible 4 motifs/tâche suivie × 2 tâches suivies = 8 ; `suivies = sorted(set(rt for rt,_ in REJEU_PLAN)) = [2,3]` ⇒ rts porte sur les tâches 2 et 3, PAS sur la tâche 1 du protocole.
- Application du critère de clôture I5 en 275 — AUCUNE ISSUE DÉCLENCHÉE : critère négatif (`rts < 0.91667` ou `acquisition < 0.98`) non déclenché sur l'agrégat (1.0 ; 1.0), critère positif INAPPLICABLE (prémisse I4 non vérifiée) ⇒ ni NÉGATIF PROPRE ni positif exploratoire ; p003 (capacité 16) NON ouvert.
- Contrôles I4/I6 de la mission 275 — PARTIELLEMENT ATTESTÉS : pas d'anomalie d'ordre de grandeur sur les valeurs publiées ; capacité effective 12 et phase de mesure post-rejeu NON attestées dans un artefact lu ⇒ comparaison NON INTERPRÉTABLE, et une non-lecture ne se convertit pas en verdict.
- Statut de la mission 275 — LIVRABLE_HOLD : P1 SANS DÉCISION (`factual_validation` et `decision_scientifique` bloquants) ; DRIFT_NONE ; 36 × MODEL_OK ; un incident (timeout de développement, quota 2/6) ; 1,2779 USD.
- Novelty-check de 275 — SOURCÉ à trois états : [CLAIM_SUPPORTE] arXiv:2606.30067v1 (Neural Subspace Reallocation) ; [URL_OK] Szabó, *Interference and memory capacity limitations* (avertissement contre la lecture d'un cran entier 0.75→1.0 comme différence de capacité) ; [URL_NON_CONFIRMEE] (HTTP 403) version eScholarship du CORE ⇒ ne soutient aucune affirmation.
- Écart entre le mécanisme de v006 et celui de CORE — ÉTABLI par lecture de la source : CORE (arXiv:2402.01348) alloue le buffer **piloté par le taux d'oubli** (boucle de rétroaction) sur un rejeu génératif ; v006 = **réserve fixe + pool, sans rétroaction**, sur une table de paires à 12 cases ⇒ **v006 n'implémente pas CORE** ; la source ne prédit donc pas le résultat de v006.

## Chapitre 9 — désignation de la suite : bilan + novelty-check (missions 268 à 275)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)
Structure et fonctionnement : missions de DÉSIGNATION / PROPOSITION / EXÉCUTION sous régime (A) : lire les sources vivantes, conduire un novelty-check sourcé (trois états de confiance), écrire une proposition successeur autonome, la juger en P1. 269 portée par 268 ; 270 par 269 ; 271 par 270 (HOLD, SOUTENUE) ; 272 par 271 ; 274 par 272 (LIVRABLE_OK, P1 SOUTENUE) ; 274 s'achève en LIVRABLE_HOLD ; 275 exécute la candidate v006 désignée en 274 et se clôt en LIVRABLE_HOLD sans décision.
Propriétés testées et résultats :
- Désignation par novelty-check sourcé sur le bilan réel des acquis (268) — VALIDÉ : P1 = SOUTENUE (10 décisions), proposition 269 complète ; LIVRABLE_OK, DRIFT_NONE ; 0,5767 USD.
- Proposition du labo en mode ouvert (269) — NON ABOUTIE : LIVRABLE_REJECTED (`mission_conflict`, `active_question`) ; `proposer_angle` REFUSÉ MÉCANIQUEMENT ; P1 = NON_TESTEE ×24.
- Désignation reprise après un rejet (270) — VALIDÉ : P1 = SOUTENUE (8 décisions) ; HOLD sur le SEUL `inference_validation`.
- Proposition portée par 270 (271) — NON ABOUTIE EN EXÉCUTION : livrable principal absent ; NON_CONCLUANTE ×24 ; LIVRABLE_OK ; DRIFT_NONE ; 0,5865 USD.
- Couverture des preuves dans une mission de proposition — SANS OBJET (`couverture_preuves` N/A ; 100 VALID non relues en 271, 272 et 274 : périmètre de session ; même constat en 275).
- Marquage des résultats déclarés — AUCUN marqueur `##H…#`/`##E…#` posé en 268, 269, 270, 271, 272, 274 ni 275 ; `claims_experimentales` PASS.
- Chiffres v002/v003/v004/v005 cités — NON OPPOSABLES : lectures d'interface / registre, aucun recalcul (R286).
- Désignation de la suite en 272 — VALIDÉE : P1 = SOUTENUE ×12 ; proposition 273 complète ; LIVRABLE_OK sur TOUS les composants ; 0,5732 USD.
- Novelty-check de 272 — SOURCÉ, trois états : [CLAIM_SUPPORTE] ARC (FAST 2003), DIP/HPCA 2012, 2608.20280, 2607.00394, IJSRT, LFU2/IJRITCC, 2610.00366, synthèse 2Q/LRU-K/ARC (dev.to) ; [URL_NON_CONFIRMEE] (403) thèse UT Austin / insertion adaptative (Qureshi) ⇒ aucune affirmation au nom de cette source.
- Deux inférences de 272 — VÉRIFIÉES, convergence INDEPENDANT : (a) les deux régimes documentés encadrent p002 sans le couvrir ⇒ ni gain ni échec de v005 prédictibles a priori ; (b) un échec de v005 sous p002 n'est pas imputable à la politique seule ⇒ clôture SCINDÉE (politique / capacité), DEUX leviers.
- Contenu de la proposition 273 — v005 = insertion froide + éviction fréquence+récence, capacité p002 INCHANGÉE ; critère de clôture scindé ; pas de nouveau banc, pas de re-mesurage (I5 respecté).
- Contradiction documentation ↔ protocole (doc « 3 tâches » vs `n_taches: 5`) — NON RÉSOLUE ; réserve NON BLOQUANTE (le runner fait foi).
- Clôture d'un axe par ces sessions — AUCUNE : ni 268, ni 269, ni 270, ni 271, ni 272, ni 274, ni 275 ne produisent de verdict expérimental ; un REJECTED, un HOLD ou un LIVRABLE_OK de gate n'est pas un négatif scientifique.
- Novelty-check de 274 — SOURCÉ, trois états déclarés : [CLAIM_SUPPORTE] CORE/arXiv:2402.01348 (allocation adaptative de rejeu par tâche), arXiv:2101.08543, Kanerva (NeurIPS 1988, NASA 1989), arXiv:2606.30067, Findings NAACL 2025 (frontière de Pareto stabilité/plasticité) ; [URL_OK] GEM arXiv:1706.08840, Scientific Reports s41598-025-31685-9, survey arXiv:2407.09061 ; [URL_NON_CONFIRMEE] (403) version eScholarship du CORE ⇒ ne soutient aucune affirmation.
- Inférence ouverte en 274 (`infi-8-livrable-1`, marqueur « donc ») — NON RÉSOLUE : « compromis stabilité/plasticité = frontière de Pareto (Findings NAACL 2025), donc un déplacement de point n'est pas un gain » ; prémisses ABSENTES ; impact OPERATIONAL ; SEUL composant bloquant du gate.
- Inférence vérifiée en 274 — VALIDÉE (état verifiee, convergence INDEPENDANT) : « deux politiques distinctes ⇒ même déplacement ⇒ politique bornée » RÉFUTÉ comme inférence (égalité de valeur = coïncidence de quantification, R283/R281).
- Verdict de mission 274 — NON CONCLUANTE ; LIVRABLE_HOLD sur `inference_validation` seul ; DRIFT_NONE ; aucun incident ; 1,1874 USD.
- Mission 275 : exécution sous régime (A) déclaré — FAIT : une candidate (v006) soumise, quota 2/6 consommé (un timeout de développement) ; deltas mécaniques du runner comparés à v002 sur p002 inchangé ; AUCUN contrat en 10 points, AUCUNE statistique ⇒ aucun delta du runner n'est un résultat scientifique opposable.
- Mission 275 : décision P1 — ABSENTE (`factual_validation` HOLD, `decision_scientifique` HOLD sur 1/1 proposition) ⇒ LIVRABLE_HOLD ; DRIFT_NONE ; 36 contrôles MODEL_OK ; 1,2779 USD (142 appels modèles, 4 recherches web).
- Mission 275 : inférence principale — RÉFUTÉE et ENREGISTRÉE (voir chapitre 8) ; aucune inférence non résolue ⇒ `inference_validation` PASS.
- Mission 275 : statuts périmés — QUATRE signalés (357 déclarée invalide par Critique et par Concepteur ×2 alors que le registre dit EXPERIMENT_VALID ; 261 idem par Documentaliste) : un statut prononcé au fil des tours ne vaut pas statut de registre (R231).
- Mission 275 : suite recommandée — CONSIGNÉE, non exécutée : clôture « axe non tranché — instrumentation insuffisante » ; zéro quota supplémentaire ; demande d'instrumentation (`rts_denominateur`, capacité effective, phase de mesure) avant toute nouvelle candidate.
