# SYNTHESE-TECHNIQUE — état après mission 285

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Acquis antérieurs condensés — détail chronologique dans SYNTHESE-BANALISEE.md.)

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
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; sous 330 l'acquisition est DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne ≲ 0.05 ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; contraste CUMULATIF (R277) ; régime « petit » NON VIERGE (= 335).
- Statuts périmés — 23 en 231 ; 277/274 en 234 ; 344 en 236 ; QUATRE en 263 ; UNE en 266 et 269 ; AUCUN en 264-268, 270-272, 274, 275 ; en 278 UNE (277) mais VÉRIFIÉE EXPERIMENT_VALID (R231) ; AUCUN en 281 et 282 ; en 284 TROIS signalés mais registre EXPERIMENT_VALID ⇒ AUCUN effectif ; en 285 UN signalement (294) CONTREDIT par le registre (EXPERIMENT_VALID) ⇒ AUCUN statut périmé effectif.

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

## Chapitre 8 — prototype memoire-test (p002) : versions v002–v008

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous protocole p002 (`hash_runner` d9a3dc34c264f576 ; capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]] ; `metrique_retention_tache: 1`). Interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (plus-proche-voisin Hamming). 357 (EXPERIMENT_VALID) mesure le cardinal de TABLE. Registre : v002/référence historique, v003/v004/v005/v006/v008 `evaluee`, v007/RÉFÉRENCE (vérification opérateur terminée). Final v002 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.75, cout=84.0. Final v007 (référence) : acquisition=1.0, generalisation=1.0, retention=0.7916666666666666, retention_tache_suivie=0.875, cout=84.0. Statuts de session : 275 et 278 HOLD ; 279 REJECTED (358/359 INVALID) ; 280/281/282 OK ; 284 HOLD ; 285 HOLD (P1 SANS DÉCISION).
Propriétés testées et résultats :
- Cardinal de TABLE (non cardinal de schéma) après `apprendre`, par graine et par pas — VALIDÉ : 4 → 8 → 12, plafonné à 12.
- Témoin `table_vierge` — VALIDÉ : [0, 0, 0] sur les 3 graines ; round-trip de sérialisation 12/12, sans aliasing — VALIDÉ.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉ dans 357 : ABSENT des métriques du banc (R293) ; dans 359 publié en VALEUR (8, delta 4) mais 359 est INVALID ⇒ aucun résultat.
- `acquisition` comme mesure de rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle : `_evaluer` interroge `(m, m)`).
- `retention_tache_suivie` comme contraste dans 357 — NON CONCLUANT : 1.0 sur 3 × 15 pas, sans variance (R284/R179) ; écart inter-graines NUL par construction.
- `cout` comme coût dans 357 — INVALIDE comme coût : c'est un CARDINAL (`_n_cles`) ⇒ RETIRÉ des garde-fous (270).
- Code exécuté de 357, `_evaluer` (266) — `retention` calculée sur un ensemble CROISSANT (4→8→12→16→20) sur table plafonnée à 12 ⇒ décroissance ATTENDUE PAR CONSTRUCTION ; attribution à la politique d'éviction RÉFUTÉE.
- Dénominateur PAR ÉTAPE de `retention_tache_suivie` dans 357 (279) — ÉTABLI : `suivies` = {2,3} ; `suiv_motifs` de taille 0 (t=0,1), 4 (t=2), 8 (t=3,4) ⇒ VARIABLE avec l'étape, jamais 12 ; ce n'est PAS le dénominateur de la valeur FINALE du registre (R295).
- Valeur FINALE du registre (279) — FAIT ÉTABLI : v002 `rts` = 0.75, v007 delta +0.1667 ⇒ 0.9167 = 11/12 à l'arrondi 4 décimales ; le +0.1667 n'est PAS un résidu d'un dénominateur 4 ou 8.
- « Tous les deltas du registre sont des fractions de 12 » (279) — RÉFUTÉ : v003 0.1842, v005 0.1382, v006 −0.3421 ; 0.75 = 3/4 non plus.
- Contribution mesurable de la politique d'éviction dans 357 — NON OBSERVABLE (`desaccord_p2_p2prime_par_motif` = [0,0,0], `aliasing_p2_p3` = [False × 3]) ; contraste de deux politiques NON TESTÉ.
- Découpage de `retention` en matrice `R[i,j]` sous p002 inchangé — NON RECEVABLE comme mission (re-mesurage habillé, I5).
- Déclarabilité de p003 par les agents — NON ATTESTÉE ; `eval/runner.py` inaccessible ; matrice `R[i,j]` à dénominateur fixe NON TESTÉE.
- Forme du compteur de fréquence de v003 — NON ATTESTÉE ; re-lisibilité des états `etat/v002`/`etat/v003` NON ATTESTÉE (post-rejeu contaminé).
- v003 comme avancement — EXCLUE de I6 : acq −0.4000, gen −0.4000, rts +0.3333 ; v004 EXCLUE (cinq deltas exactement nuls) ; lire des deltas nuls comme un succès est REFUSÉ.
- Amélioration mécanique d'`acquisition` au-delà de v002 — IMPOSSIBLE À DÉMONTRER (plafond 1.0) ⇒ seule la non-dégradation [0.98 ; 1.0] est évaluable.
- v005 au registre (274) — FAIT ÉTABLI : acquisition −0.3000, retention_tache_suivie +0.3333.
- « Deux politiques distinctes ⇒ même déplacement ⇒ levier politique borné » (274) — RÉFUTÉ : égalité sur `rts` = COÏNCIDENCE DE QUANTIFICATION (R283/R281).
- Candidate C1 « granularité d'allocation de capacité par tâche » (274) — ÉCARTÉE par ANTI-RE-MESURAGE (I5) ; levier DOCUMENTÉ (CORE arXiv:2402.01348 [CLAIM_SUPPORTE]).
- v006 au registre (275) — FAIT ÉTABLI : réserve dédiée à la tâche 1 + pool partagé, somme effective = 12 ; delta `rts` +0.3333 vs v002, acquisition et generalisation à 1.0.
- Attribution du delta `rts` +0.3333 (v003/v005/v006) — NON ÉTABLIE : `rts_denominateur` NON ATTESTÉ ; 357 mesure une AUTRE grandeur sous le même nom ; « même saut discret de dénominateur » RÉFUTÉE (275).
- Dossier de run de v006 adressable par `lire_resultats` — NON ⇒ valeurs PAR GRAINE inaccessibles ; seul l'agrégat du registre est lisible.
- Critère de clôture I5 de 275 — AUCUNE ISSUE DÉCLENCHÉE ⇒ p003 (capacité 16) NON ouvert.
- Écart entre v006 et CORE — ÉTABLI : CORE alloue le buffer piloté par le taux d'oubli sur un rejeu génératif ; v006 = réserve fixe + pool, sans rétroaction ⇒ v006 n'implémente pas CORE ; la source ne prédit pas son résultat.
- v007 au registre (278) — FAIT ÉTABLI : deltas vs v002 — `rts` +0.1667, acquisition / retention / generalisation 0.0 ⇒ première version candidate qui améliore la rétention de la tâche répétée SANS dégrader aucune autre métrique publiée ; règle pareto satisfaite.
- Statut de v007 après vérification opérateur (VERIF-279-OPERATEUR-20261212.md) — FAIT DE REGISTRE : v007 est RÉFÉRENCE (6/12 vs 0/12 sur 12 essais fixes, 3 graines) ⇒ ne pas re-promouvoir, repartir de cette référence.
- Trajectoire des leviers sous p002 (v003 → v005 → v006 → v007) — le coût de la rétention sur l'acquisition DIMINUE jusqu'à s'annuler.
- Instrumentation sous p002 (278) — NON LEVÉE : `rts_denominateur` NON ATTESTÉ, phase de mesure non attestée, dossier de run de v006 non adressable.
- Banc 358 (279) — EXPERIMENT_INVALID : `échelon0_v002_ok` = 0, TypeError « cannot unpack non-iterable numpy.float64 » ; cause = forme d'argument contre une signature DOCUMENTÉE (`apprendre(proto, exemples, rng)`).
- Banc 359 (279) — EXPERIMENT_INVALID au registre (motif : cles/valeurs/n_evictions jamais modifiés après initialisation) ⇒ AUCUN de ses chiffres n'étaye une conclusion.
- Boucle d'entraînement de 359 (279) — DÉFAUT MÉCANIQUE LU : `ordre_entrainement.append((etape, etape))` ⇒ un seul motif par tâche et par étape au lieu des 4 motifs × 3 pas de p002 ⇒ « l'échec de 359 est purement un défaut de publication » RÉFUTÉ (R299).
- Échelon 0 sur v007 (279) — NON FRANCHI dans 359 : `echelon0_v007_ok` = 0, trois ModuleNotFoundError ; `importlib` indisponible ⇒ chargement effectif NON DÉMONTRÉ.
- Forme de sortie de `repondre` (279) — LUE : `numpy.ndarray`, shape=(32,), dtype=float64 ; le « hasard par comptage exhaustif » de 359 (0.08333, `n_sorties_distinctes` = 1) mesure une DIVERSITÉ, pas une probabilité (R300) ⇒ témoin de hasard NON VALIDÉ.
- `retention_t1_fixe` comme grandeur de contraste (279) — NON TESTÉE VALABLEMENT : construite par le banc (12 essais = 4 motifs × 3 bruitages, `bruit_bits=2`), DISTINCTE de `rts` du runner, mais aucun banc VALID ne la publie ⇒ dénominateur et moment NON ATTESTÉS.
- Inférences de 279 — RÉFUTÉES : (a) « le +0.1667 est un résidu d'arrondi » ; (b) « aucune métrique de contraste n'est attestée dans l'artefact de 359 » (R294/R298) ; (c) « les deltas de `rts` sont des fractions de dénominateur 12 » ; (d) « l'échec de 359 est un défaut de publication » ; (e) « la rétention 1.0 des tâches 2-3 mesure une érosion ». VÉRIFIÉES : dénominateur par étape de `rts` = 0/4/8.
- v008 au registre (281) — FAIT DE REGISTRE LU : v008/evaluee, mémoire associative différentiable (Hopfield moderne, éq. (28), β=2.0, capacité 12, seuil 0.5, 1 itération, code `28213e1a481249ee`) ; deltas vs référence : acquisition +0.0000, retention −0.1382, retention_tache_suivie −0.4286, generalisation +0.0000, cout −0.0000.
- Domination de v008 sur v007 (281) — RÉFUTÉE : aucune métrique améliorée au-delà de `seuil_rel` = 0.02 ; les deux écarts négatifs dépassent le seuil d'un ordre de grandeur ⇒ NON-DOMINATION ÉTABLIE.
- Contrôle de non-dégénérescence de v008 (β effectif, entropie d'attention, motifs stockés, convention de bits, dénominateur de `rts`) — NON LU ⇒ SECONDE BRANCHE d'I6 NON LUE, pas échouée ; attribution à l'équation (28) INDÉCIDABLE.
- Pente intra-version de v008 — NON PUBLIÉE par la candidate ; la pente de la RÉFÉRENCE v007 est publiée par le runner : retention −0.5000, retention_tache_suivie −0.5000, acquisition +0.0000, generalisation +0.0000, exemples_vus +72.0.
- Conversion d'un delta de moyennes en essais k/N (281) — REFUSÉE (R297) : ni 1/24 ni 1/12 ne sont des dénominateurs établis.
- Dénominateur effectif de `retention` / `rts` (281) — NON TRANCHÉ : 24 compatible, 12 incompatible pour `retention`, 48 non exclu ⇒ hypothèse, non fait.
- Base des deltas de v008 — NON DOCUMENTÉE dans la vue ; non tranchable sans accès au dossier d'expérience.
- Statut de la clôture du fil Hopfield (281) — `evaluee` n'est ni EXPERIMENT_VALID ni une promotion ; régime B (I3) ⇒ « compétence non observée », JAMAIS une preuve.
- Trois défauts de canal consignés en 281 — (a) le dossier `experiences_labo/` + SHA256 n'existe pas comme canal ; (b) aucune candidate ne publie de pente intra-version ; (c) la base des deltas n'est pas documentée.
- Pente intra-version de la RÉFÉRENCE v007 (282) — FAIT DE REGISTRE, DISTINCT d'un delta : acquisition +0.0000, retention −0.5000, retention_tache_suivie −0.5000, generalisation +0.0000, exemples_vus +72.0 ⇒ « −0.5000 = régression du prototype contre v002 » est ERRONÉ.
- Statut du −0.5000 de pente de v007 (282) — NON ATTRIBUABLE au prototype : le *stability gap* est un phénomène GÉNÉRIQUE de l'apprentissage continuel, « consistently observed » y compris avec rejeu (van de Ven, slides Invicta 2024, [SOURCE_LUE]).
- Mesure de rétention à dénominateur CONSTANT (282) — NON DISPONIBLE sous p002 : arXiv:2606.27634 [CLAIM_SUPPORTE] prescrit un ensemble de référence FIXE ; `retention` du runner est calculée sur un ensemble CROISSANT (266) ⇒ la décroissance n'est pas séparable de l'élargissement du dénominateur.
- Évaluation en cours de flux plutôt qu'au point final (282) — NON APPLIQUÉE sous p002 : arXiv:2609.03900 et arXiv:2609.32771 [CLAIM_SUPPORTE] ; le runner publie un final et une pente, pas de courbe par étape sur base fixe.
- Cadrage de capacité (282) — DISTINCTION ÉTABLIE : arXiv:2503.00241 [URL_OK] traite la capacité du MODÈLE, PAS la borne de la TABLE d'éviction de p002 (12).
- Dépendance à l'ORDRE des tâches et transfert (282) — NON MESURÉE : 335 existe mais son identité de tâche entre ordres est RÉFUTÉE (219).
- Contrôle du moment de relevé d'un compteur vs le moment de mesure du runner (282) — EXIGENCE TEXTUELLE CONSIGNÉE (remarque d'arbitre), pas un résultat.
- Statut de la mission 284 — LIVRABLE_HOLD : gate bloqué sur le SEUL `inference_validation` (`infi-8-livrable-1`, OPERATIONAL) ; DRIFT_NONE ; 14 décisions P1 (13 SOUTENUE), dernière SOUTENUE ; quota 0 ; aucune expérience VALID relue ; 67 appels, 16 recherches web, 0,8229 USD.
- Contestation du troisième claim ICML 2026 (284) — CONSIGNÉE comme débat interne, claim NON requalifié ; aucune conséquence sur les acquis expérimentaux.
- `cout` de 357 ≠ `cout` du registre p002 (284) — CORRECTION FACTUELLE : dans le code de 357, `_evaluer` définit `cout = _n_cles(proto)` (occupation de table, 4/8/12) ; le registre v007 publie `cout = 84.0` (exemples vus, pente `exemples_vus: +72.0000`) ⇒ deux grandeurs homonymes, deux dénominateurs (R295). RETRAITS ACTÉS : « `cout` figé à 12 = saturation » ; « 357 mal localisé par accident ».

## Chapitre 9 — banc de contraste base d'évaluation FIXE vs base CROISSANTE sur v007 (mission 285)
Structure et fonctionnement : banc hors runner destiné à mesurer `retention` et `retention_tache_suivie` sur DEUX bases — base FIXE (jeu arrêté au nombre de tâches vues à l'étape de mesure) et base CROISSANTE (formule `_evaluer` actuelle, 4→8→12→16→20 sur table plafonnée à 12, cf. 266) — sur le MÊME code de référence v007, mêmes graines [0,1,2], même bruit. Régime B (I3) déclaré. Protocole imposé : échelon 0 publié avant mesure (I7 : import `code_proto` fourni par le backend, PAS `importlib` — différence mécanique déclarée avec 358/359/361) ; témoin d'appariement au runner AVANT toute mesure (I5 : reproduire `retention` = 0.7917 et `retention_tache_suivie` = 0.875 à graines [0,1,2], tolérance écrite d'avance) ; trois objets jamais confondus (I6) ; critères de sortie écrits d'avance (I8) : (a) bases équivalentes ⇒ le biais de dénominateur n'explique pas la chute ; (b) bases différentes ⇒ biais quantifié et `rts` non interprétable ; (c) témoin échoué ⇒ fil clos comme non testable avec valeurs d'échec ; (d) `code_proto` non chargeable ⇒ clôture immédiate.
Propriétés testées et résultats :
- Étude préalable (I2) avec verdict d'antériorité — CONDUITE : deux sources [CLAIM_SUPPORTE] (CLEVA-Compass arXiv:2110.03331 ; Diaz-Rodriguez et al., hal-01951488) ; le jeu d'évaluation FIXE pour la comparabilité est une CONVENTION ÉTABLIE, la valeur du biais de dénominateur pour une table de capacité 12 sous p002 reste OUVERTE.
- Échelon 0 sur v007 par le canal `code_proto` — NON PUBLIÉ dans le rapport ⇒ chargement de `code_proto` et fonctionnement d'`apprendre`/`repondre` NON DÉMONTRÉS (ni infirmés).
- Témoin d'appariement I5 (reproduire 0.7917 / 0.875) — ÉCHOUÉ : le registre soutient l'échec du témoin et aucune valeur par graine n'est publiée dans le rapport ⇒ issue (c) d'I8 DÉCLENCHÉE : fil CLOS comme NON TESTABLE avec ce banc.
- Mesure `retention` / `retention_tache_suivie` sur base FIXE vs base CROISSANTE — NON EXÉCUTÉE : aucun chiffre par graine ni par étape n'est produit ⇒ question 285 SANS RÉPONSE.
- Bras à dénominateur CONSTANT (correctif du biais) — NON SOUMIS : les recommandations des agents (troisième bras, transmission de `capacite` à `creer`, publication du mapping tâche→précision) sont consignées comme DÉFAUTS DE SPÉCIFICATION, pas comme actions retenues (quota, I7, I4).
- Marquage de résultat (`##E<id>#VALID#` / `INVALID`) — AUCUN POSÉ (unanime) : le registre soutient l'échec du témoin I5, pas une réponse à la question.
- Mapping tâche→précision / formule du bloc final du banc — NON LISIBLE : fenêtre 0–8000 sur 14 310, bloc final hors fenêtre (manquement collectif inscrit par la Critique t12) ⇒ ni le mécanisme d'exclusion de `fixe`, ni la formule `rts`, ni l'indexation ne sont tranchables.
- Nature de l'instabilité inter-étapes des précisions — NON TRANCHÉE : « bruit d'évaluation par étape » (Concepteur t12) et « indexation par présentation » (Critique t12) compatibles avec les artefacts lus ; aucune n'est départageable sans le bloc final.
- Appariement tâche→précision entre les deux bases — AUCUN TÉMOIN PUBLIÉ : identité du docstring INVÉRIFIABLE, ni confirmée ni infirmée.
- Distinction des trois objets (I6) — RESPECTÉE : diagnostic `retention` (convention) séparé de `rts` (dynamique de substrat) ; aucune conclusion sur la pente intra-version tirée d'une comparaison de bases.
- Statut de la mission 285 — LIVRABLE_HOLD : P1 SANS DÉCISION (`factual_validation` et `decision_scientifique` HOLD) ; `claims_experimentales` PASS ; `couverture_preuves` N_A ; DRIFT_NONE (36 × MODEL_OK) ; quota de développement non consommé ; AUCUNE expérience VALID relue ; aucun incident ; 162 appels modèles, 4 recherches web, 1,4967 USD ; aucune inférence non résolue.
- Statut périmé signalé en 285 (294) — CONTREDIT par le registre (EXPERIMENT_VALID) ⇒ AUCUN statut périmé effectif (R231).
