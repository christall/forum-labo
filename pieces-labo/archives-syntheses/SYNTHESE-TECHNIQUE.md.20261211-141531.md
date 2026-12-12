# SYNTHESE-TECHNIQUE — état après mission 272

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Acquis antérieurs en forme très condensée — le détail est dans SYNTHESE-BANALISEE.md et les rapports archivés.)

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
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; contraste CUMULATIF (R277) ; régime « petit » NON VIERGE (= 335).
- Statuts périmés — 23 en 231 ; 277/274 en 234 ; 344 en 236 ; QUATRE en 263 ; UNE en 266 et en 269 (357, non retenues) ; AUCUN en 264-268, 270, 271 et 272.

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
Structure et fonctionnement : 337 (INVALID, 64 enr.) ; 340 (VALID, 16 × 3) ; 341 (VALID, 16 × 2) ; 342 (VALID, 32 × 3) ; 343 (7 cellules × 32 graines) ; 344 (VALID, 2 bras × 32).
Propriétés testées et résultats :
- 337 — budget substitué PRODUIT mais NON CERTIFIÉ ; dose NON APPARIÉE (≈2.65× / 1.75×) ; SIGNE INVERSE entre ordres ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé ; budget apparié NON DISCRIMINANT (3200/3200/0) ; colonne `bras` DÉCORATIVE.
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, disp. 0.459) ; d_acq NON CERTIFIÉ (0.0913, 14/16, disp. 1.022) ; confondant `n_exemples_vus` PUBLIÉ, NON CONTRÔLÉ.
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs (32/32) ; sous-puissance 1.459 × ⇒ fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; localisation inter-bras RÉFUTÉE (R277) ; `mse_A_apres_A` et `mse_C_pas1` écrites AVANT la phase C ⇒ bit-identiques PAR CONSTRUCTION.
- 344 — non-identifiance VALIDÉE : deux métriques bit-identiques sur 32 graines ; seules `retention_A_apres_3` (33.680822 vs 36.212129) portent une conclusion.
- Attribution des trois INVALID (337, 338, 339) — RÉFUTÉE comme imputable au gate : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — prototype memoire-test (p002) : cardinal de table, identité des prédictions, lecture conjointe acquisition × rétention (355, 356, 357, 271, 272)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous protocole p002 inchangé (`hash_runner` d9a3dc34c264f576 ; capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; seeds [0,1,2]). Interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis`. Mémoire = table associative bornée à 12 clés (plus-proche-voisin Hamming), sérialisée sous `cles`, `n_evictions`, `valeurs`. 357 (EXPERIMENT_VALID, manifeste `8cdfe7ce6ce4e497f6909b79646023de354c98d16d5ef74cff1ca75b446478b5`) mesure le cardinal de TABLE (`_n_cles(proto)`). Registre des versions : `v001/executee`, `v002/reference`, `v003/evaluee`, `v004/evaluee` ; courbe finale de v002 : acquisition=1.0, generalisation=1.0, retention=0.7916666666666666, retention_tache_suivie=0.75, cout=84.0. Les missions 271 et 272 sont des missions de PROPOSITION : 271 (candidate à éviction hybride fréquence+récence à compteurs à décroissance) s'est achevée SANS AUCUNE SOUMISSION ; 272 a désigné la candidate v005 (insertion froide + éviction) sans rien soumettre (quota 0).
Propriétés testées et résultats :
- Cardinal de TABLE (et non cardinal de schéma) lu après `apprendre`, publié par graine et par pas — VALIDÉ : 4 → 8 → 12, plafonné à 12.
- Témoin `table_vierge` (état initial non appris, cardinal attendu 0) — VALIDÉ : [0, 0, 0] sur les 3 graines.
- Round-trip de sérialisation `etat_depuis(etat_vers(...))` — VALIDÉ : cardinal 12/12, non paresseux, pas d'aliasing.
- Instrumentation de l'éviction (`n_evictions` par pas et par graine) — NON TESTÉ : compteur sérialisé mais ABSENT des métriques du banc.
- `acquisition` comme mesure de rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle) : `_evaluer` interroge `(m, m)` ⇒ 1.0 sur 3 × 15 pas.
- `retention_tache_suivie` comme contraste dans 357 — NON CONCLUANT : 1.0 sur 3 × 15 pas, métrique sans variance (R284/R179).
- Écart inter-graines de `retention` et `generalisation` dans 357 — NUL par construction ⇒ usage inférentiel interdit.
- `cout` comme coût dans 357 — INVALIDE comme coût : `cout` = `_n_cles(proto)`, c'est un CARDINAL, cohérent avec CAPACITE = 12.
- Indice interne d'éviction dans 357 — NON CONCLUANT : `retention` = 0.5 au pas 4 n'atteste pas l'objet évincé.
- Désaccord de prédictions entre état appris et état vidé (I4.b) — NON INTERPRÉTABLE : [20, 20, 20] sur p2↔p3 ; mesure l'ACCÈS et le repli, PAS la persistance sous éviction.
- Statut de I7.ii (« la table porte réellement les motifs ») — NON INTERPRÉTABLE : contrôle discriminant non exécuté.
- `retention_tache_suivie` = −1.0000 de la documentation v002 — INVALIDE_METHODOLOGIQUEMENT : arithmétiquement impossible pour une précision bornée (I5).
- Verdict de mission 263 — NON CONCLUANTE (P1, 24 décisions) ; 356 reste EXPERIMENT_INVALID.
- Code exécuté de 357, fonction `_evaluer` (266) — `retention` calculée sur un ensemble CROISSANT de motifs (4→8→12→16→20) sur une table plafonnée à 12 ⇒ la décroissance (1.0, 1.0, 1.0, 0.6667, 0.5) est ATTENDUE PAR CONSTRUCTION.
- Attribution de la décroissance de `retention` à la politique d'éviction — RÉFUTÉ : artefact de formule ; confond cardinal DEMANDÉ et cardinal EN TABLE.
- Contribution mesurable de la politique d'éviction dans 357 — NON OBSERVABLE : `retention` constante entre les 3 pas d'une même tâche ; `desaccord_p2_p2prime_par_motif` = [0,0,0], hashes P2/P2′ identiques, `aliasing_p2_p3` = [False × 3].
- Contraste de deux politiques d'éviction (LRU vs fréquence) sur ce prototype — NON TESTÉ : 357 ne teste qu'une politique.
- Égalité inter-graines des courbes de 357 — CONSTATÉE : `retention` et `cout` identiques sur les graines 0, 1 et 2.
- Découpage de `retention` en matrice `R[i,j]` sous p002 inchangé — NON RECEVABLE comme mission : `metrique_retention_tache: 1` ⇒ la `retention` publiée est R[i,1] pour tout i ; re-mesurage habillé (I5).
- Verdict de mission 266 — NON CONCLUANTE au sens propre : désignation pure, quota 0/0 ; P1 = SOUTENUE (12 décisions) ; LIVRABLE_HOLD ; DRIFT_NONE.
- Déclarabilité du protocole p003 par les agents (267) — NON ATTESTÉE : p003 est un bloc JSON du runner.
- Matrice `R[i,j]` à dénominateur fixe — NON TESTÉE : aucune expérience soumise en 267, 269, 271 ni 272 ; publication par colonne INFÉRÉE, non lue.
- Re-lisibilité des états `etat/v002` et `etat/v003` — NON ATTESTÉE ; re-lecture sur état post-rejeu contaminé (`rejeu_plan [[2,1],[3,1]]`).
- Forme du compteur de fréquence de v003 (décroissance ou non) — NON ATTESTÉE : code non lu ; ouverte après 269, 271 et 272.
- Distance inter-motifs sous `dim=32, bruit_bits=2` — INCONNUE ; bruit RELATIF non déclaré.
- Verdict de mission 267 — NON TESTÉE (P1, 24 décisions) : quota intact, rien soumis ; LIVRABLE_REJECTED ; 0,6366 USD.
- Clôture du fil éviction sur un négatif (I8 de 269) — NON PRONONCÉE : un négatif sous compteur sans décroissance serait localisé à l'INSTRUMENT, pas à la politique.
- Verdict de mission 269 — NON TESTÉE (P1, 24 décisions) : quota INTACT, rien soumis, aucune VALID relue ; LIVRABLE_REJECTED ; 0,6012 USD.
- Étape 0 de 269 (lire le calcul de rétention du runner AVANT de fixer R[i,j]) — NON FRANCHIE : `eval/runner.py` inaccessible (hash `d9a3dc34c264f576` seule attestation).
- Constructibilité de `R[i,j]` par le runner (I3) — NON ATTESTÉE : le livrable de 269 est un PARAMÈTRE RUNNER BLOQUANT NOMMÉ, pas un résultat ; aucun chiffre opposable.
- Publication conjointe de `R[i,j]` et de l'agrégat de `retention` — NON SATISFAITE : exigence posée, pas une condition de validité démontrée.
- Ordre d'agrégation de `retention` (graines × tâches) — NON DÉCLARÉ.
- Datation de `PROTOTYPE.md` (p001 ou p002 ?) — NON TRANCHÉE ; attribution de l'échec des décompositions de `cout` à la doc RETIRÉE (R286).
- Sens de `cout` (270) — CONTRADICTION ÉTABLIE ET NON RÉSOLUE : p002 déclare « exemples vus cumulés » (`direction: min`, `seuil_rel: 0.1`) ; v002 publie 84.0 ; la synthèse 265 lit `_n_cles` (4/8/12) ⇒ DEUX SENS INCOMPATIBLES. Conséquence : `cout` RETIRÉ des garde-fous de 271 et EXCLU de la condition « non dégradées ».
- Critère de clôture de la mission 271 (décompte d'entrée) — 1 CANDIDATE EFFECTIVE (v003), 0 PROMOTION PARETO ; prémisses non écrites en forme INFERENCE en 270 ⇒ OPERATIONAL non résolues (LIVRABLE_HOLD).
- Fil « éviction hybride fréquence+récence à compteurs à décroissance » (270) — DÉSIGNÉ comme suite ; nom issu de la documentation du prototype, pas du forum ; non réfutée.
- Verdict de mission 270 — NON CONCLUANTE au sens propre : désignation pure, quota 0, rien soumis ; P1 = SOUTENUE (8 décisions) ; LIVRABLE_HOLD sur le seul composant `inference_validation` ; DRIFT_NONE ; 0,7739 USD.
- État de confiance des sources du novelty-check de 270 — MIXTE et DÉCLARÉ : [CLAIM_SUPPORTE] pour Cover & Hart (1967), Beyer et al. (1999), Klautau (JMLR 2003), GEM (NeurIPS 2017), MEMPROBE, arXiv:2610.00366, HTM-EAR, SPACE ; [URL_OK] SEULEMENT pour ARC (Megiddo & Modha, FAST 2003), arXiv:2606.21238, TMLS.NYC et la synthèse emergentmind ; [URL_NON_CONFIRMEE] (403) pour la note OpenReview sur Hamming.
- Verdict de mission 271 — NON CONCLUANTE (P1, 24 décisions toutes NON_CONCLUANTE, dernière par la Critique) : mission de PROPOSITION ; AUCUNE candidate soumise, AUCUNE expérience VALID relue, AUCUN marqueur ; FINAL_GATE LIVRABLE_OK ; DRIFT_NONE ; aucun incident ; 0,5865 USD.
- Lecture conjointe `acquisition` × `retention_tache_suivie` (I4 de 271) — NON PRONONÇABLE : elle n'existe qu'APRÈS exécution d'une candidate ; aucune expérience valide ne la fonde. Le verdict NON_CONCLUANTE est STRUCTUREL, pas un échec de mesure.
- Bases d'agrégation de `retention` et `retention_tache_suivie` (271) — DISTINCTES (fait de source) : `retention` = 19/24, `retention_tache_suivie` = 9/12 ; le seuil 0.02 appliqué à `retention` = 0.7917 vaut 0.01583 absolu, INFÉRIEUR à un pas de grille 1/24 (0.04167).
- Conclusion « non-dégradation de `retention` = stabilité exacte » (271) — NON RETENUE COMME FAIT : dépend de l'inférence sur le dénominateur 24, CONDITIONNELLE ; l'inférence {k/24} est RETIRÉE, seul le fait 19/24 subsiste.
- Amélioration mécanique d'`acquisition` au-delà de la référence — IMPOSSIBLE À DÉMONTRER (271) : v002 publie elle-même `acquisition` = 1.0 ; avec `seuil_rel` = 0.02 en `direction: max`, la promotion exigerait ≥ 1.02, INATTEIGNABLE ⇒ seule la non-dégradation dans [0.98 ; 1.0] est évaluable ; le gain de paire ne peut venir que de `retention_tache_suivie`.
- Lecture « l'espace de mesure est saturé dans la référence » (271) — RÉFUTÉE pour `acquisition` : v002 publie elle-même 1.0 ; la formulation ne vaut que pour `retention_tache_suivie` (0.75, non saturée).
- « Point unique » de mesure saturée (271) — RETIRÉ au profit d'une bande `acquisition ∈ [0.98 ; 1.0]` : marge haute nulle ≠ marge basse nulle ; le 1.0 de v003 est obtenu en dégradant acquisition et generalisation.
- v003 comme avancement (271) — EXCLUE de I6 : DÉPLACEMENT (acquisition −0.4000, generalisation −0.4000, retention_tache_suivie +0.3333) ; une promotion où `acquisition` baisse au-delà de son seuil n'est pas un avancement d'axe.
- v004 comme candidate (271) — EXCLUE de I6 pour « aucun contraste testé » : cinq deltas exactement nuls avec des codes différents (15afa8… vs b45b23…) ; la CAUSE (paramètre mort vs version fonctionnellement identique) n'est pas tranchable depuis les deltas.
- Lecture d'un « succès » sur deltas nuls (271) — REFUSÉE : `acquisition` = 1.0 ET `retention_tache_suivie` = 0.75 exactement ⇒ « v004 bis », pas un succès.
- Application de I6 en 271 — AUCUNE ISSUE DÉCLENCHÉE : ni (i), ni (ii), ni (iii) ⇒ l'axe « éviction hybride » n'est NI clos NI avancé ; décompte d'entrée inchangé (1 candidate effective, 0 promotion).
- Statut du runner courant (271) — NON TRANCHÉ : quel artefact reflète le runner (v002 publié ou exp. 357) reste ignoré des trois rôles ; le moment exact du calcul de `retention_tache_suivie` (I7.a) reste DÉCLARATIF.
- Cas `retention:+0.1842` de v003 (271) — NON TRANCHÉ faute d'artefact v003 lu.
- Protocole p002 relu au runner (272) — FAIT ÉTABLI : `capacite = 12`, `n_taches = 5`, `motifs_par_tache = 4`, `pas_par_tache = 3` ⇒ 20 motifs demandés pour 12 emplacements ; `rejeu_plan = [[2,1],[3,1]]` ; `seeds = [0,1,2]` ; `metrique_retention_tache = 1`.
- Régime de charge de p002 (272) — SOUS-CAPACITÉ (working set > cache) : 20 motifs demandés > 12 emplacements ⇒ l'éviction est sollicitée PAR CONSTRUCTION ; l'écart inter-politiques y est documenté comme PETIT et un échec n'y est pas attribuable à la politique seule (2607.00394, 2608.20280, HPCA 2012 [CLAIM_SUPPORTE]).
- Saturation de la référence v002 sur `retention_tache_suivie` — OBSERVABLE AVANT TOUTE CANDIDATE : apprentissage intra-version `retention_tache_suivie = −1.0000` et `retention = −0.5000` (lecture d'interface du runner, 272) ; statut : lecture d'interface, pas un résultat de session.
- Séparation des deux leviers d'une candidate (insertion vs éviction) — NON TESTÉE : aucune candidate de 271 ou 272 n'a été exécutée ; l'exigence de mobiliser les DEUX leviers est un fait de CONCEPTION (proposition 273), pas une mesure.

## Chapitre 9 — désignation de la suite : bilan + novelty-check (missions 268 à 272)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)
Structure et fonctionnement : missions de DÉSIGNATION / de PROPOSITION (quota 0 ou intact). Le laboratoire lit les sources vivantes, conduit un novelty-check sourcé (trois états de confiance), écrit une proposition successeur autonome et la juge en P1. Aucune hypothèse créée, aucune expérience soumise : la seule production est un document de décision. 269 est portée par la proposition de 268 ; 270 par celle de 269 (269 : LIVRABLE_REJECTED, P1 NON_TESTEE) ; 271 par celle de 270 (270 : LIVRABLE_HOLD, P1 SOUTENUE) ; 272 par celle de 271 (271 : LIVRABLE_OK, P1 NON_CONCLUANTE).
Propriétés testées et résultats :
- Désignation par novelty-check sourcé sur le bilan réel des acquis (268) — VALIDÉ : P1 = SOUTENUE (10 décisions), proposition 269 complète et autonome ; LIVRABLE_OK, DRIFT_NONE ; 0,5767 USD.
- Proposition du labo en mode ouvert (269) — NON ABOUTIE : LIVRABLE_REJECTED (`mission_conflict` : la question enfreint une interdiction qu'elle porte elle-même ; `active_question`) ; `proposer_angle` REFUSÉ MÉCANIQUEMENT ⇒ impasse NOMMÉE ; P1 = NON_TESTEE ×24.
- Désignation reprise après un rejet (270) — VALIDÉ : P1 = SOUTENUE (8 décisions) ; PASS sur `mission_conflict`, `canonical_model`, `active_question`, `drift`, `final_format`, `active_question_alignment`, `claims_experimentales` ; HOLD sur le SEUL `inference_validation`.
- Proposition portée par 270 (271) — NON ABOUTIE EN EXÉCUTION : le livrable principal (une candidate écrite et soumise) n'a pas été produit ; verdict NON_CONCLUANTE ×24 (huit cycles) ; LIVRABLE_OK ; DRIFT_NONE ; aucun incident ; 0,5865 USD.
- Exhaustivité de la couverture des preuves dans une mission de proposition — SANS OBJET : « expériences valides relues : aucune » ; `couverture_preuves` N/A ; 100 expériences VALID restent non relues ni écartées en 271 comme en 272 — périmètre de la session, pas un manque.
- Marquage des résultats déclarés — AUCUN marqueur `##H…#`/`##E…#` posé en 268, 269, 270, 271 ni 272 : aucune hypothèse, aucune expérience ; `claims_experimentales` PASS sur ce constat.
- Chiffres v002/v003/v004 cités en session — NON OPPOSABLES : LECTURES D'INTERFACE (`lire_prototype`), pas des résultats produits par la session ; aucun recalcul conduit (R286).
- Inférence vérifiée en 271 (inf-5-Documentaliste-1) — VALIDÉE : la métrique `retention_tache_suivie` est VIVANTE sur v002 (delta 1re→dernière étape = −1.0000 avec final = 0.75) ; sa valeur INITIALE est INCONNUE.
- Désignation de la suite en 272 — VALIDÉE : P1 = SOUTENUE rendue 12 fois de suite (Documentaliste → Concepteur → Critique, quatre cycles, dernière par la Critique) ; proposition 273 complète et autonome ; FINAL_GATE LIVRABLE_OK sur TOUS les composants (`mission_conflict`, `canonical_model`, `active_question`, `drift` = DRIFT_NONE, `factual_validation`, `decision_scientifique`, `couverture_preuves` N/A, `inference_validation`, `final_format`, `active_question_alignment`, `claims_experimentales`) ; aucun incident ; 0,5732 USD (50 appels modèles, 11 recherches web).
- Novelty-check de 272 — SOURCÉ et DÉCLARÉ à trois états : [CLAIM_SUPPORTE] pour ARC (IBM Research, FAST 2003), DIP/HPCA 2012, arXiv:2608.20280, arXiv:2607.00394, IJSRT (comparaison de politiques), LFU2/IJRITCC, arXiv:2610.00366 et la synthèse secondaire 2Q/LRU-K/ARC (dev.to, non revue par les pairs) ; [URL_NON_CONFIRMEE] (HTTP 403) pour la thèse UT Austin / insertion adaptative (Qureshi) ⇒ l'affirmation « la politique d'INSERTION améliore les charges working set > cache » n'est PAS affirmée au nom de cette source ; seule la source [CLAIM_SUPPORTE] HPCA 2012 soutient le régime de thrashing.
- Deux inférences de 272 — VÉRIFIÉES, convergence INDEPENDANT : (a) les deux régimes documentés (sous-capacité → thrashing ; sur-capacité → politique indifférente) ENCADRENT p002 sans le couvrir ⇒ ni gain ni échec de v005 ne sont prédictibles a priori ; (b) un échec de v005 sous p002 ne peut être imputé à la politique d'éviction seule ⇒ clôture SCINDÉE (politique / capacité) et mobilisation des DEUX leviers (insertion + éviction).
- Contenu de la proposition 273 — candidate v005 = politique d'INSERTION froide (ne pas placer en tête de file un motif vu une seule fois) COMBINÉE à une éviction fréquence+récence, capacité p002 INCHANGÉE (12) ; critère de clôture scindé ; pas de nouveau banc, pas de re-mesurage du même contraste (I5 respecté).
- Contradiction documentation ↔ protocole sur le nombre de tâches (doc « 3 tâches » vs p002 `n_taches: 5`) — NON RÉSOLUE (I8 de 271) ; réserve NON BLOQUANTE, sans effet sur la candidate (le runner est seule source de vérité).
- Réserve de canal sur I4 (attestations de la candidate ≠ mesures du runner) — CONSIGNÉE, non bloquante.
- Points laissés ouverts par l'arbitre de 272 — cohérents avec la section « Ce qui reste ouvert » : sens de `cout`, forme du compteur v003, distance inter-motifs, plafond de `retention_tache_suivie`, contradiction doc 16 bits/3 tâches, capacité 16.
- Clôture d'un axe par ces sessions — AUCUNE : ni 268, ni 269, ni 270, ni 271, ni 272 ne produisent de verdict expérimental ni de négatif propre ; un REJECTED, un HOLD ou un LIVRABLE_OK de gate n'est pas un négatif scientifique ; la grille d'avancement est inchangée sur le fond (aucun axe clos ni ouvert par 268 à 272).
