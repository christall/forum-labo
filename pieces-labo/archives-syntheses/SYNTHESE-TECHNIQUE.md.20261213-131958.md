# SYNTHESE-TECHNIQUE — état après mission 296

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Acusis détaillés : SYNTHESE-BANALISEE.md.)
Note 296 : mission de PROPOSITION (mode ouvert). Aucune expérience, aucun chiffre nouveau au registre ; P1 finale = NON_CONCLUANTE (24 décisions, toutes NON_CONCLUANTE). Le chapitre 16 consigne les acquis de la session.

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; 330 INVALIDE_METHODOLOGIQUEMENT.
- Facteur KV sur les primaires (325) — RÉFUTÉ (MSE identiques kv=0/kv=1).
- Interaction KV × rejeu (333, 209) — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne ≲ 0.05 ; cinquième banc NON RECEVABLE (I2).

## Chapitre 2 — linéaires des pilotes B/C

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)
Structure et fonctionnement : réseaux linéaires des pilotes B et C, oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique séquentiel — VALIDÉ (pilotes B/C).
- Rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique SI seule (295) — VALIDÉ mais NON INTERPRÉTABLE.
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ⇒ fil CLOS comme NON TRANCHABLE sur P=17.
- Fil dose/collapse — RÉFUTÉ comme voie ; audit contrat↔metrics.json CLOS.

## Chapitre 3 — LIF 64

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Couche LIF isolée — VALIDÉ (archives).
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs de mécanisme 329, 331, 332, 335 et bancs 337–344
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 tirage × rejeu ; 332 σ sur les poids ; 335 trois tâches, ordres appariés, 32 cellules (VALID) ; 337 (INVALID) ; 340 (VALID, 16×3) ; 341 (VALID, 16×2) ; 342 (VALID, 32×3) ; 343 (7 cellules × 32) ; 344 (VALID, 2 × 32).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ (206) : GEL TOTAL 17/17 (R220).
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; inférence d'effet d'ordre RETIRÉE (218).
- Identité de tâche entre ordres dans 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ ; `seed` vide 32/32 ; `retention_pos3` = 0 sur 32/32.
- 337 — budget substitué NON CERTIFIÉ ; dose NON APPARIÉE ; SIGNE INVERSE entre ordres ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; budget apparié NON DISCRIMINANT (3200/3200/0).
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507) ; d_acq NON CERTIFIÉ (0.0913, 14/16).
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs (32/32) ; sous-puissance 1.459 × ⇒ fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; deux MSE écrites AVANT la phase C ⇒ bit-identiques PAR CONSTRUCTION.
- 344 — non-identifiance VALIDÉE : deux métriques bit-identiques sur 32 graines.
- Attribution des trois INVALID (337, 338, 339) au gate — RÉFUTÉE : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 5 — prototype memoire-test (p002) : versions v002–v016

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]]). Interface `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (1-PPV Hamming). Registre : v003/v004/v005/v006/v008/v009/v011/v012/v013/v016 `evaluee`, v007 RÉFÉRENCE, v010/v014/v015 `executee_echec`. Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0.
Propriétés testées et résultats :
- Cardinal de TABLE (357, VALID) — 4 → 8 → 12, plafonné à 12 ; témoin `table_vierge` = [0,0,0] ; round-trip 12/12 sans aliasing.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉE : absente des métriques de 357 (R293) ; 359 INVALID ⇒ aucun résultat.
- `acquisition` comme rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle).
- `cout` de 357 — INVALIDE comme coût : c'est un CARDINAL (`_n_cles`) ⇒ retiré des garde-fous (270).
- `cout` de 357 ≠ `cout` du registre p002 (284) — deux grandeurs homonymes, deux dénominateurs (R295).
- `retention` de 357 (266) — ensemble CROISSANT sur table plafonnée à 12 ⇒ décroissance ATTENDUE PAR CONSTRUCTION.
- Dénominateur PAR ÉTAPE de `rts` dans 357 (279) — ÉTABLI : 0 (t=0,1), 4 (t=2), 8 (t=3,4) ; jamais 12.
- Valeur FINALE du registre (279) — v002 `rts` = 0.75, v007 +0.1667 ⇒ 0.9167 = 11/12.
- v003 — EXCLUE de I6 ; v004 EXCLUE (cinq deltas nuls) ; v005 `evaluee` (acq −0.3000, rts +0.3333).
- v006 `evaluee` (275) — rts +0.3333, acq/gen 1.0 ; attribution NON ÉTABLIE (`rts_denominateur` NON ATTESTÉ).
- v007 `evaluee` (278) — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; puis promue RÉFÉRENCE par vérification opérateur.
- v008 `evaluee` (281) — Hopfield moderne éq. (28) : retention −0.1382, rts −0.4286 ⇒ domination de v008 sur v007 RÉFUTÉE.
- Bancs 358 et 359 (279) — EXPERIMENT_INVALID ; 359 : boucle d'entraînement défaillante (R299) ; témoin de hasard de 359 = DIVERSITÉ, pas probabilité (R300).
- Pente intra-version de v007 (282) — retention −0.5000, rts −0.5000 : phénomène GÉNÉRIQUE (*stability gap*), NON attribuable au prototype.
- Mesure à dénominateur CONSTANT sous p002 (282) — NON DISPONIBLE (arXiv:2606.27634 [CLAIM_SUPPORTE] prescrit un ensemble FIXE).
- v013 `evaluee` (292) — acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.5, cout=84.0 ; deltas vs v007 : acq +0.0000, ret +0.0000, rts −0.4286, gen +0.0000, cout −0.0000 ⇒ AUCUN gain, une DÉGRADATION au-delà du seuil 0.02 ⇒ NON AMÉLIORANTE.
- Statut de compétence de v013 — NON OPPOSABLE : aucun `lire_resultats(voir_code=true)` sur le code soumis de v013 (ni de v008) ⇒ deltas = FAITS DE RUNNER.
- Résolution du compteur p002 — GROSSIÈRE : 4 motifs × 5 tâches ; −0.4286 = −3/7 ne se décompose sur aucune population déclarée.
- Pente de rétention (question 292) — NON MESURÉE : la comparaison v013↔v007 ne publie que des deltas finaux.
- v014 et v015 (294) — `executee_echec`, même ligne `shape_base.py:289` (`vstack`, 32 vs 64) ; la disparition du vstack en v016 n'établit PAS la cause (R308).
- v016 `evaluee` (294) — RÉGRESSION TRIPLE vs v007 : acquisition −0.6, retention −0.3618, generalisation −0.8 ⇒ NON AMÉLIORANTE ; vérifier que la version comparée est bien celle qu'on croit (R307).
- v008 → v016 sans gain — ÉTABLI sur le registre : aucune candidate pareto-améliorante au-delà de v007.

## Chapitre 6 — banc de contraste base FIXE vs base CROISSANTE sur v007 (mission 285)
Structure et fonctionnement : banc hors runner mesurant `retention` et `rts` sur base FIXE et base CROISSANTE, sur le code de référence v007, graines [0,1,2]. Régime B. Échelon 0 publié avant mesure (I7) ; témoin d'appariement au runner (0.7917 / 0.875) ; quatre issues écrites d'avance (I8).
Propriétés testées et résultats :
- Témoin d'appariement I5 — ÉCHOUÉ ⇒ issue (c) DÉCLENCHÉE : fil CLOS comme NON TESTABLE avec ce banc.
- Mesure base FIXE vs CROISSANTE — NON EXÉCUTÉE ⇒ question SANS RÉPONSE.
- Échelon 0 par `code_proto` — NON PUBLIÉ ⇒ chargement NON DÉMONTRÉ.
- Marquage `##E<id>#VALID#`/`INVALID` — AUCUN POSÉ.
- Étude préalable (I2) — CONDUITE : CLEVA-Compass arXiv:2110.03331, Diaz-Rodriguez et al. hal-01951488 [CLAIM_SUPPORTE].

## Chapitre 7 — artefact 363 et clôture du fil « instrumentation auto-portée » (missions 286, 291, 292)
Structure et fonctionnement : artefact 363 relu en mission 286 (dict brut) : 8 clés — `echelon0_charge`, `retention_croissante`, `retention_fixe`, `retention_tache_suivie_croissante`, `retention_tache_suivie_fixe`, `retention_detail_par_tache`, `acquisition`, `temoin_i5` ; `retention_detail_par_tache` = 30 entrées, vide à l'étape 1 des deux bases.
Propriétés testées et résultats :
- `capacite_effective` dans 363 — ABSENTE ⇒ capacité effective NON ATTESTÉE.
- `n_evictions` dans 363 — ABSENTE ⇒ instrumentation de l'éviction NON ATTESTÉE.
- `temoin_identite` dans 363 — ABSENTE ⇒ aucun témoin d'identité publiable.
- `retention_detail_par_tache` comme substitut de la matrice `R[i,j]` — NON ⇒ matrice à dénominateur fixe NON PUBLIÉE.
- Témoin d'appariement I5 de 363 — ÉCHOUÉ ⇒ fil « instrumentation auto-portée » CLOS, NON rouvert.
- 363 relue par graine (291) — EXISTENCE d'un écart croissante > fixe dès l'étape 4, valeurs IDENTIQUES sur les graines 0/1/2 ⇒ population FIXE et DÉTERMINISTE ; NaN à l'étape 1.
- 363 comme ESTIMATION d'un effet — RÉFUTÉ : écart-type inter-graines NUL ⇒ aucune IC tirable.
- Compatibilité de 363 avec la clôture 285/286 (I6, statuée en 292) — COMPATIBLE, NON ROMPANTE.

## Chapitre 8 — table de motifs v007 ⊕ couche linéaire en ligne (candidates v009–v012, mission 287)
Structure et fonctionnement : table de motifs de v007 CONSERVÉE + couche linéaire (`W`, `b`) mise à jour par gradient à chaque exemple, sans frontière de tâche ; la couche ne répond QUE si la table ne trouve aucun motif à Hamming ≤ `bruit_bits`. p002 inchangé. Registre : v009, v011, v012 `evaluee`, v010 `executee_echec`.
Propriétés testées et résultats :
- Étude préalable task-free (I2) — CONDUITE : Purushwalkam & Gupta, arXiv:1903.08671 [SOURCE_LUE].
- Antériorité de la question — « PARTIELLEMENT ÉTABLI » : UniMem (EMNLP 2026) reste [URL_OK] — NON LUE.
- Portée de la question 287 — CONFINÉE : seuls PLAFOND, PLANCHER et COÛT à p002 restent testables.
- v009, v011, v012 — RÉSULTAT NON ÉTABLI : aucune comparaison concluante à v007.
- Mécanisme du résultat nul — NON DÉPARTAGÉ : cinq mécanismes candidats ; `historique/v012/code.py` NON LUE ; hash non recalculé contre `570da171eab8ca87`.
- `etat/v012/` comme pièce de contrôle — NON VALIDE (circularité).
- Verdict P1 de la mission 287 — NON_CONCLUANTE ; statut LIVRABLE_OK ; 70 appels, 3 recherches web, 0,6302 USD.

## Chapitre 9 — désignation, bilan de constructivité et proposition 289 (mission 288)
Structure et fonctionnement : mission de DÉSIGNATION pure (quota 0).
Propriétés testées et résultats :
- Verdict de constructivité du segment écoulé — CONSTRUCTIF SANS ACQUIS MESURABLE.
- Anti-re-mesurage (I5) — NON ENFREINT.
- Novelty-check — CONDUIT : « couche paramétrique en ligne ajoutée à une table de motifs » PARTIELLEMENT ÉTABLI (DualNet, PAMT, UniMem).
- Lecture de `historique/v012/code.py` — TOUJOURS NON EXÉCUTÉE ⇒ attribution du zéro NON TRANCHÉE.
- Correction de formulation — « aucune version ne dépasse le seuil 0.02 » → « aucune version candidate pareto-améliorante » (R295).
- Décompte des candidates hors référence et hors échec — SIX ; porté à SEPT avec v013 en 292.
- Verdict P1 — SOUTENUE ; statut LIVRABLE_OK, DRIFT_NONE, MODEL_OK ×21, 79 appels, 20 recherches, 0,9660 USD ; statut périmé signalé (354) NON RETENU (R231).

## Chapitre 10 — lecture attributive des signatures v009/v011/v012 (mission 289)
Structure et fonctionnement : mission d'ATTRIBUTION STATIQUE, régime B, quota 0. Signatures : v009 (acq +0.0000, ret +0.0000, rts −0.1429, gen +0.0000), v011 (−1.0000 sur les quatre), v012 (acq +0.0000, ret −1.0000, rts −1.0000, gen +0.0000). Hashes : v009 `66e415ab85d4df2f`, v011 `74319a2b74f9664d`, v012 `570da171eab8ca87` ; `hash_runner` `d9a3dc34c264f576`.
Propriétés testées et résultats :
- Verdict de constructivité du segment (I2) — DÉRIVE.
- Accès à `historique/v009|v011|v012/code.py` — NON TESTÉ ; issue dure sur « accès NON TESTÉ ».
- Contrôles (a)–(f) — TOUS NON RENDUS ; AUCUNE attribution ⇒ signatures NON ATTRIBUÉES.
- Étude préalable et antériorité (I3) — CONDUITE et CITÉE : SDM (arXiv:2303.11934), SDMLP (AAAI 39960), Factual recall in linear associative memories (arXiv:2605.10795), Sharp Capacity Thresholds (arXiv:2605.05189) — [CLAIM_SUPPORTE].
- Statut de la ressource MLflow — [URL_NON_CONFIRMEE] (HTTP 403).
- Verdict P1 — NON_CONCLUANTE ; statut LIVRABLE_OK, DRIFT_NONE, 69 appels, 8 recherches, 0,7434 USD.

## Chapitre 11 — banc à contrat « table 1-PPV Hamming capacité 12 + couche linéaire W·x+b » (mission 290, expérience 365)
Structure et fonctionnement : banc à contrat (quota 1, 10 points) instrumentant la structure GÉNÉRIQUE « table 1-PPV Hamming capacité 12 + couche linéaire `W·x+b` », sans rien attribuer à v009/v011/v012.
Propriétés testées et résultats :
- Statut de l'expérience 365 — EXPERIMENT_INVALID ⇒ aucun chiffre n'en fonde une conclusion de mécanisme.
- Table signature→mécanisme — NON PRODUITE : (ii) « couche non entraînée » vs (vi) « entrée nulle » restent INDISTINGUABLES.
- `n_erreurs` — observable d'ÉTAT CONSTATÉ seulement ; l'inférence « donc bon observable » REFUSÉE.
- `W_identique_apres_apprendre` — LISIBILITÉ NON TRANCHÉE ; `norme_entree_couche_moyenne_etape_k` — NON PUBLIÉE ; `n_presentations` — MANQUANT.
- Défaut de 365 — MAUVAIS PLAN D'ÉCHANTILLONNAGE (2 graines sur 3 sans motif −1).
- Verdict P1 — NON_CONCLUANTE ; statut LIVRABLE_OK ; 83 appels, 0 recherche web, 0,7927 USD ; sixième case TOUJOURS OUVERTE.

## Chapitre 12 — désignation de la suite et proposition 292 (mission 291)
Structure et fonctionnement : mission de DÉSIGNATION pure (quota 0). Objet désigné : la politique d'ÉCRITURE de la table bornée de `memoire-test` sous p002, régime A, cinq métriques runner, par graine, dénominateur/moment/seuil déclarés, critère de clôture écrit d'avance.
Propriétés testées et résultats :
- Relecture des sources vivantes (I1) — CONDUITE.
- Novelty-check (I2) — CONDUIT : cinq ressources, dont une [CLAIM_SUPPORTE] — *Learn the Time to Learn* (arXiv:2209.08660) : un calendrier de rejeu APPRIS bat les calendriers fixes sans surcoût ⇒ le rejeu fixe de p002 n'est pas optimal.
- Quatre sources [URL_OK] seulement — NON LUES : DRIFT (arXiv:2605.12998v1), Cai et al. (ICCV 2021), WritePolicyBench (arXiv:2602.02574v1), protocole equal-byte (MDPI) ⇒ non citables comme preuve.
- Antériorité de la politique d'écriture sous p002 — OUVERTE dans nos artefacts.
- Statut périmé signalé (363, 357, 355, 354) — registre = EXPERIMENT_VALID pour les quatre ⇒ NON RETENU (R231).
- Motif INVALID « métrique déclarée jamais écrite » — CONFIRMÉ sur 364, 365, 358, 359, 360, 362.
- Verdict P1 — SOUTENUE ; statut LIVRABLE_OK, DRIFT_NONE, 37 appels, 5 recherches, 0,4470 USD ; aucune expérience VALID relue.

## Chapitre 13 — bilan de constructivité du segment 288-290 (rendu en mission 291)
Structure et fonctionnement : bilan du segment écoulé (288, 289, 290) mesuré sur les artefacts.
Propriétés testées et résultats :
- Segment 288 — CONSTRUCTIF SANS ACQUIS MESURABLE.
- Segment 289 — DÉRIVE (aucun contrôle rendu, aucune attribution, aucun quota consommé).
- Segment 290 — INSTRUMENTATION SANS RÉSULTAT (365 EXPERIMENT_INVALID ; aucun mécanisme départagé ; quota 1 consommé).
- Verdict global — CONSTRUCTIF MAIS SANS GAIN MESURÉ.

## Chapitre 14 — développement 292 : candidate v013 sur p002 (politique d'écriture) — expérience 366
Structure et fonctionnement : mission de DÉVELOPPEMENT en régime A. La candidate v013 modifie le traitement des exemples rejoués dans la table bornée de `memoire-test` ; elle est évaluée par le runner p002 (inchangé) et comparée mécaniquement à la référence v007. L'expérience 366 est EXPERIMENT_VALID au registre.
Propriétés testées et résultats :
- v013 vs v007 sur les cinq métriques p002 — AUCUN GAIN (acq +0.0000, ret +0.0000, gen +0.0000, cout −0.0000) ; une DÉGRADATION : retention_tache_suivie −0.4286 (0.5 vs 0.875) ⇒ NON AMÉLIORANTE.
- Définition opérante de « mieux exploiter les passes » — VÉRIFIÉE SUR CAS RÉEL.
- `retention_tache_suivie` comme gain recevable mais NON DIAGNOSTIQUE — VÉRIFIÉ AU PROTOCOLE (tâche 1 rejouée aux étapes 2 et 3).
- Contrainte de périmètre : candidate sans étape/tâche/plan ⇒ sous-cas seulement ; un nul ne réfute pas Zhang (arXiv:2307.05747 [CLAIM_SUPPORTE]).
- Plafond structurel de capacité (12 pour 20 motifs) — SYMÉTRIQUE ⇒ ne peut produire un faux négatif PROPRE à la candidate.
- Statut de l'expérience 366 — EXPERIMENT_VALID au registre MAIS DÉFAUT DE MESURE ; aucun chiffre n'en est cité.
- Revue du code exécuté de v013 et de v008 — NON FAITE ⇒ conclusion de compétence NON OPPOSABLE.
- Verdict de clôture I7 — NÉGATIF PROPRE ENREGISTRÉ : fil « table⊕couche / candidates v008–v013 » CLOS par verdict négatif.
- Portée de la clôture — CLÔTURE DE MESURE, À RÉSOLUTION GROSSIÈRE ; −0.4286 = −3/7 ne se décompose sur aucune population déclarée.
- Dernière soumission du quota — NON DÉPENSÉE (aurait produit un `EXECUTED_UNVALIDATED`).
- Verdict P1 de la mission 292 — SOUTENUE (dernière décision) ; statut LIVRABLE_OK ; 97 appels, 3 recherches web, 1,0074 USD.
- Couverture des preuves de la 292 — aucune expérience VALID relue ; aucun marqueur `##E366#VALID#` ni `##V013#EVALUEE#` posé.
- Statut d'antériorité (I1) de la 292 — « partiellement établi » / « ouvert » : Zhang arXiv:2307.05747 [CLAIM_SUPPORTE] établit que la STRUCTURE du rejeu est le levier.

## Chapitre 15 — désignation de la suite et proposition 296 (mission 295)
Structure et fonctionnement : mission de DÉSIGNATION pure (quota 0, aucune hypothèse, aucune expérience, aucun chiffre nouveau au registre). Objet examiné : le prototype `memoire-test` sous p002 (référence v007 ; v008→v016 sans gain ; v016 en régression triple). Objet désigné : un verrou non su du substrat associatif borné — le régime « très faible volume de rejeu × substrat associatif borné × signal de progrès », à mesurer avec variance et intervalle de confiance par bras, en excluant explicitement le re-mesurage de v007/p002 et le raffinement de la politique d'éviction.
Propriétés testées et résultats :
- Verdict de constructivité du segment écoulé (I1) — DÉRIVE : (i) la question de la décrue est tranchée depuis 282 et a pourtant été reproposée ; (ii) aucun observable d'éviction n'existe dans les artefacts ; (iii) le quota d'exécution est à 0, rendant toute candidate annoncée fausse.
- Bilan des acquis mobilisé (I1) — LU SUR LES SOURCES VIVANTES : synthèses technique et banalisée, patrimoine partagé (~39 fiches, dépréciées exclues), registre des versions.
- Novelty-check (I2) — CONDUIT ET SOURCÉ : contraste uniforme vs priorisé DÉJÀ ÉTABLI à budget apparié en RL et en prédiction non-RL (arXiv:2407.09702 [CLAIM_SUPPORTE]) ; gain du non-uniforme CONDITIONNÉ au faible volume de rejeu (arXiv:2605.10236v4 [CLAIM_SUPPORTE]).
- Antériorité de la QUESTION TESTÉE (I2) — PARTIELLEMENT ÉTABLIE : reste à établir la variance et l'IC par bras dans ce régime, pas le signe moyen du contraste.
- Statut de la proposition 296 — ÉCRITE (marqueurs DEBUT/FIN PROPOSITION, sections en titres de niveau 3, question exacte en citation, invariants « I1. »).
- Décision P1 de la mission 295 — AUCUNE DÉCISION RENDUE : rapport clos en LIVRABLE_HOLD sur `factual_validation`, `decision_scientifique` (1/1 proposition sans décision) et `inference_validation` ; DRIFT_NONE ; MODEL_OK ×24 ; aucun incident ; 125 appels, 32 recherches web, 1,6422 USD.
- Couverture des preuves de la 295 — aucune expérience VALID relue (102 valides non relues) ⇒ la mission n'ajoute aucun chiffre au registre.
- Statut d'antériorité de la 295 — PARTIELLEMENT ÉTABLI ; les pistes [URL_OK] seulement — NON LUES (arXiv:2612.00075v1, arXiv:2612.12835v2, arXiv:2605.22884, Zylos) ne sont pas citées comme preuve.
- Statut de la mission 295 — LIVRABLE_HOLD ; composants bloquants : `factual_validation`, `decision_scientifique`, `inference_validation`.

## Chapitre 16 — proposition 296 : antériorité sourcée sur les structures candidates (mission 296)
Structure et fonctionnement : mission de PROPOSITION en mode ouvert, sans exécution et sans quota consommé (aucune expérience soumise, aucun chiffre nouveau au registre). Travail produit : un corpus d'antériorité sur les structures que la proposition 296 met en concurrence — Echo State Network (réservoir récurrent fixe, lecture linéaire apprise), MLP en ligne + rejeu (Avalanche / continual-learning-baselines), Hopfield moderne à états continus, cadre de métriques d'apprentissage continu — et un novelty-check à huit ressources vérifiées (4 [URL_OK] + 4 [CLAIM_SUPPORTE]) sur la question testée. Verdict de constructivité du segment écoulé (I1) rendu ; décision P1 rendue 24 fois (Documentaliste, Concepteur, Critique), toutes NON_CONCLUANTE.
Propriétés testées et résultats :
- Étude préalable et antériorité (I3) — CONDUITE ET SOURCÉE : huit ressources vérifiées, dont quatre [CLAIM_SUPPORTE] (ESN de Jaeger 2001 ; Avalanche/Carta et al. ; Hopfield moderne Ramsauer et al. ICLR 2021 ; métriques d'apprentissage continu Díaz-Rodríguez et al. 2018) ; quatre [URL_OK] seulement — NON LUES (site Avalanche, continual-learning-baselines, ReservoirPy, Lomonaco et al. CVPRW 2021).
- « La capacité d'une mémoire associative binaire est intrinsèquement bornée à O(d) » — RÉFUTÉ comme argument d'antériorité : Hopfield moderne (Ramsauer et al., [CLAIM_SUPPORTE]) donne une capacité exponentielle en la dimension ⇒ l'argument de « capacité bornée » sur motifs binaires ne peut plus être invoqué sans nuance.
- « Il faut un réseau entraîné par SGD pour séparer des motifs » — NON ÉTABLI : l'ESN (réservoir fixe, lecture ridge en forme close) est un témoin à bas coût de cette hypothèse ([CLAIM_SUPPORTE] pauljmello/Echo-State-Networks ; [URL_OK] ReservoirPy) ⇒ témoin DISPONIBLE, NON EXÉCUTÉ.
- Composant « MLP en ligne + rejeu » comme implémentation publiée réutilisable (AMORCES-IDEES-V2 §A1) — DISPONIBLE (Avalanche, MIT ; baselines EWC/SI/GEM/LwF) ⇒ NON réimplémenté, NON exécuté.
- Question « quelle mesure de rétention est valide » (débat p002 `retention` vs `retention_tache_suivie`) — ANTÉRIORITÉ MÉTHODOLOGIQUE DISPONIBLE : cadre de métriques d'apprentissage continu (matrice R entraînement×test, backward/forward transfer, oubli ; Díaz-Rodríguez et al. 2018, [CLAIM_SUPPORTE]) ⇒ mesure à dénominateur FIXE documentée, NON IMPLÉMENTÉE sous p002.
- Verdict de constructivité du segment écoulé (I1) — RENDU à chaque tour (24 décisions).
- Verdict P1 de la mission 296 — NON_CONCLUANTE (dernière décision, Critique).
- Statut de la mission 296 — LIVRABLE_OK ; DRIFT_NONE ; aucun incident ; aucun agent invité ni retiré ; 140 appels modèles, 10 recherches web, 1,5540 USD.
- Couverture des preuves de la 296 — aucune expérience VALID relue ; 66 expériences valides listées comme non relues ni écartées ⇒ aucun chiffre nouveau au registre.
- Statuts périmés signalés au rapport (283, 295, 352, 366 déclarées invalides par des agents alors que le registre indique EXPERIMENT_VALID) — NON RETENUS (R231) : le registre fait foi.
- Limite de la session — modèle canonique construit en MODE DÉGRADÉ (CANONICAL_MODEL_INVALID au démarrage : 9 acteurs bruités retirés) ⇒ garde moins puissant, sans conséquence sur les faits consignés ici.
