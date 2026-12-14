# SYNTHESE-TECHNIQUE — état après mission 298

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Acusis détaillés : SYNTHESE-BANALISEE.md.)
Note 298 : mission de DÉVELOPPEMENT (candidate v017, écriture par perte de reconstruction sur la table de `memoire-test`). Aucun chiffre nouveau n'est opposable : v017 est `evaluee` au registre, mais son run n'est ni relisible (`historique/v017/metrics.json` et `_candidat.py` inaccessibles) ni rattaché à `experiences_labo/dev-*`. P1 finale = NON_CONCLUANTE (17 décisions : 9 NON_TESTEE puis 8 NON_CONCLUANTE). Chapitre 12 = acquis de la session.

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

## Chapitre 5 — prototype memoire-test (p002) : versions v002–v017

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]]). Interface `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (1-PPV Hamming). Registre : v003/v004/v005/v006/v008/v009/v011/v012/v013/v016/v017 `evaluee`, v007 RÉFÉRENCE, v010/v014/v015 `executee_echec`. Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0.
Propriétés testées et résultats :
- Cardinal de TABLE (357, VALID) — 4 → 8 → 12, plafonné à 12 ; témoin `table_vierge` = [0,0,0] ; round-trip 12/12 sans aliasing.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉE : absente des métriques de 357 (R293) ; 359 INVALID.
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
- Mesure à dénominateur CONSTANT sous p002 (282) — NON DISPONIBLE (arXiv:2606.27634 [CLAIM_SUPPORTE]).
- v013 `evaluee` (292) — acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.5, cout=84.0 ; deltas vs v007 : acq +0.0000, ret +0.0000, rts −0.4286, gen +0.0000, cout −0.0000 ⇒ AUCUN gain, une DÉGRADATION au-delà du seuil 0.02 ⇒ NON AMÉLIORANTE.
- Statut de compétence de v013 — NON OPPOSABLE : aucun `lire_resultats(voir_code=true)` sur le code soumis de v013 (ni de v008) ⇒ deltas = FAITS DE RUNNER.
- Résolution du compteur p002 — GROSSIÈRE : 4 motifs × 5 tâches ; −0.4286 = −3/7 ne se décompose sur aucune population déclarée.
- Pente de rétention (question 292) — NON MESURÉE : la comparaison v013↔v007 ne publie que des deltas finaux.
- v014 et v015 (294) — `executee_echec`, même ligne `shape_base.py:289` (`vstack`, 32 vs 64) ; la disparition du vstack en v016 n'établit PAS la cause (R308).
- v016 `evaluee` (294) — RÉGRESSION TRIPLE vs v007 : acquisition −0.6, retention −0.3618, generalisation −0.8 ⇒ NON AMÉLIORANTE ; vérifier que la version comparée est bien celle qu'on croit (R307).
- v008 → v016 sans gain — ÉTABLI sur le registre : aucune candidate pareto-améliorante au-delà de v007.
- v017 `evaluee` (298) — écriture par perte de reconstruction sur la table, capacité 12 inchangée : le registre porte `evaluee`, mais AUCUN chiffre n'est opposable (cf. chapitre 12) ⇒ FAIT DE RUNNER, non interprétable.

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
- 363 relue par graine (291) — écart croissante > fixe dès l'étape 4, valeurs IDENTIQUES sur les graines 0/1/2 ⇒ population FIXE et DÉTERMINISTE ; NaN à l'étape 1.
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
- Verdict P1 de la mission 287 — NON_CONCLUANTE ; LIVRABLE_OK ; 70 appels, 3 recherches web, 0,6302 USD.

## Chapitre 9 — missions de désignation, bilan et banc à contrat 288–292 (chapitres fusionnés)
Structure et fonctionnement : cinq missions sans mesure nouvelle exploitable — 288 (désignation pure, quota 0), 289 (attribution statique, quota 0), 290 (banc à contrat, expérience 365), 291 (désignation de la suite + proposition 292), 292 (développement, candidate v013, expérience 366).
Propriétés testées et résultats :
- 288 — CONSTRUCTIF SANS ACQUIS MESURABLE ; anti-re-mesurage NON ENFREINT ; candidates hors référence et hors échec = SIX (SEPT avec v013) ; « aucune version ne dépasse le seuil 0.02 » corrigé en « aucune version candidate pareto-améliorante » (R295).
- 289 — DÉRIVE : accès à `historique/v009|v011|v012/code.py` NON TESTÉ, contrôles (a)–(f) TOUS NON RENDUS ⇒ signatures NON ATTRIBUÉES (v009 acq/ret/gen +0.0000, rts −0.1429 ; v011 −1.0000 ×4 ; v012 ret −1.0000, rts −1.0000).
- 289 — antériorité CITÉE : SDM (arXiv:2303.11934), SDMLP, Factual recall in linear associative memories (arXiv:2605.10795), Sharp Capacity Thresholds (arXiv:2605.05189) [CLAIM_SUPPORTE] ; MLflow [URL_NON_CONFIRMEE] (HTTP 403).
- 290 (365) — EXPERIMENT_INVALID ⇒ aucun chiffre ne fonde un mécanisme ; (ii) « couche non entraînée » vs (vi) « entrée nulle » restent INDISTINGUABLES ; défaut = MAUVAIS PLAN D'ÉCHANTILLONNAGE (2 graines sur 3 sans motif −1).
- 291 — novelty-check CONDUIT : *Learn the Time to Learn* (arXiv:2209.08660) [CLAIM_SUPPORTE] ⇒ le rejeu fixe de p002 n'est pas optimal ; quatre sources [URL_OK] NON LUES.
- 291 — motif INVALID « métrique déclarée jamais écrite » CONFIRMÉ sur 364, 365, 358, 359, 360, 362.
- 292 (366, VALID) — v013 NON AMÉLIORANTE : acq +0.0000, ret +0.0000, gen +0.0000, cout −0.0000, retention_tache_suivie −0.4286 (0.5 vs 0.875) ; `retention_tache_suivie` NON DIAGNOSTIQUE (tâche 1 rejouée aux étapes 2 et 3).
- 292 — fil « table⊕couche / candidates v008–v013 » CLOS par NÉGATIF PROPRE ; clôture de mesure à RÉSOLUTION GROSSIÈRE (−0.4286 = −3/7 ne se décompose sur aucune population déclarée) ; revue du code exécuté NON FAITE ⇒ compétence NON OPPOSABLE.
- 288 à 292 — statuts : 288 LIVRABLE_OK (SOUTENUE, 0,9660 USD) ; 289 LIVRABLE_OK (NON_CONCLUANTE, 0,7434 USD) ; 290 LIVRABLE_OK (NON_CONCLUANTE, 0,7927 USD) ; 291 LIVRABLE_OK (SOUTENUE, 0,4470 USD) ; 292 LIVRABLE_OK (SOUTENUE, 1,0074 USD).

## Chapitre 10 — désignation de la suite et proposition 296 (mission 295)
Structure et fonctionnement : mission de DÉSIGNATION pure (quota 0, aucune hypothèse, aucune expérience, aucun chiffre nouveau au registre). Objet examiné : le prototype `memoire-test` sous p002 (référence v007 ; v008→v016 sans gain ; v016 en régression triple). Objet désigné : le régime « très faible volume de rejeu × substrat associatif borné × signal de progrès », à mesurer avec variance et IC par bras, en excluant le re-mesurage de v007/p002 et le raffinement de l'éviction.
Propriétés testées et résultats :
- Verdict de constructivité du segment écoulé (I1) — DÉRIVE : (i) question de la décrue tranchée depuis 282 et reproposée ; (ii) aucun observable d'éviction dans les artefacts ; (iii) quota d'exécution à 0.
- Bilan des acquis mobilisé (I1) — LU SUR LES SOURCES VIVANTES : synthèses technique et banalisée, patrimoine partagé, registre des versions.
- Novelty-check (I2) — CONDUIT ET SOURCÉ : contraste uniforme vs priorisé DÉJÀ ÉTABLI à budget apparié (arXiv:2407.09702 [CLAIM_SUPPORTE]) ; gain du non-uniforme CONDITIONNÉ au faible volume de rejeu (arXiv:2605.10236v4 [CLAIM_SUPPORTE]).
- Antériorité de la QUESTION TESTÉE (I2) — PARTIELLEMENT ÉTABLIE : reste à établir la variance et l'IC par bras, pas le signe moyen.
- Statut de la proposition 296 — ÉCRITE (marqueurs DEBUT/FIN PROPOSITION, titres de niveau 3, question exacte en citation, invariants « I1. »).
- Décision P1 de la mission 295 — AUCUNE DÉCISION RENDUE : LIVRABLE_HOLD sur `factual_validation`, `decision_scientifique` et `inference_validation` ; DRIFT_NONE ; MODEL_OK ×24 ; 125 appels, 32 recherches web, 1,6422 USD.
- Couverture des preuves de la 295 — aucune expérience VALID relue (102 valides non relues) ⇒ aucun chiffre ajouté.
- Statut d'antériorité de la 295 — PARTIELLEMENT ÉTABLI ; les pistes [URL_OK] seulement (arXiv:2612.00075v1, arXiv:2612.12835v2, arXiv:2605.22884, Zylos) ne sont pas citées comme preuve.
- Statut de la mission 295 — LIVRABLE_HOLD ; composants bloquants : `factual_validation`, `decision_scientifique`, `inference_validation`.

## Chapitre 11 — proposition 296 : antériorité sourcée sur les structures candidates (mission 296)
Structure et fonctionnement : mission de PROPOSITION en mode ouvert, sans exécution et sans quota consommé. Corpus d'antériorité sur les structures mises en concurrence — Echo State Network (réservoir récurrent fixe, lecture linéaire apprise), MLP en ligne + rejeu (Avalanche / continual-learning-baselines), Hopfield moderne à états continus, cadre de métriques d'apprentissage continu — et novelty-check à huit ressources vérifiées (4 [URL_OK] + 4 [CLAIM_SUPPORTE]). Décision P1 rendue 24 fois, toutes NON_CONCLUANTE.
Propriétés testées et résultats :
- Étude préalable et antériorité (I3) — CONDUITE ET SOURCÉE : huit ressources vérifiées, dont quatre [CLAIM_SUPPORTE] (ESN de Jaeger 2001 ; Avalanche/Carta et al. ; Hopfield moderne Ramsauer et al. ICLR 2021 ; métriques d'apprentissage continu Díaz-Rodríguez et al. 2018) ; quatre [URL_OK] seulement — NON LUES.
- « La capacité d'une mémoire associative binaire est intrinsèquement bornée à O(d) » — RÉFUTÉ comme argument d'antériorité : Hopfield moderne donne une capacité exponentielle en la dimension ⇒ l'argument de « capacité bornée » sur motifs binaires ne peut plus être invoqué sans nuance.
- « Il faut un réseau entraîné par SGD pour séparer des motifs » — NON ÉTABLI : l'ESN (réservoir fixe, lecture ridge en forme close) est un témoin à bas coût ⇒ témoin DISPONIBLE, NON EXÉCUTÉ.
- Composant « MLP en ligne + rejeu » comme implémentation publiée réutilisable (AMORCES-IDEES-V2 §A1) — DISPONIBLE (Avalanche, MIT ; baselines EWC/SI/GEM/LwF) ⇒ NON réimplémenté, NON exécuté.
- Question « quelle mesure de rétention est valide » — ANTÉRIORITÉ MÉTHODOLOGIQUE DISPONIBLE : matrice R entraînement×test, transferts, oubli (Díaz-Rodríguez et al. 2018, [CLAIM_SUPPORTE]) ⇒ mesure à dénominateur FIXE documentée, NON IMPLÉMENTÉE sous p002.
- Verdict P1 de la mission 296 — NON_CONCLUANTE (dernière décision, Critique).
- Statut de la mission 296 — LIVRABLE_OK ; DRIFT_NONE ; aucun incident ; aucun agent invité ni retiré ; 140 appels modèles, 10 recherches web, 1,5540 USD.
- Couverture des preuves de la 296 — aucune expérience VALID relue ; 66 expériences valides non relues ni écartées ⇒ aucun chiffre nouveau au registre.
- Statuts périmés signalés au rapport (283, 295, 352, 366 déclarées invalides par des agents alors que le registre indique EXPERIMENT_VALID) — NON RETENUS (R231) : le registre fait foi.
- Limite de la session 296 — modèle canonique en MODE DÉGRADÉ (CANONICAL_MODEL_INVALID au démarrage : 9 acteurs bruités retirés) ⇒ garde moins puissant, sans conséquence sur les faits consignés.

## Chapitre 12 — écriture par gradient (perte de reconstruction) contre écriture forward-only itérative, à appariement — candidate v017 (mission 298)
Structure et fonctionnement : candidate v017 sur `memoire-test` — table associative bornée à capacité 12 INCHANGÉE, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` conservée, protocole p002 inchangé (cinq métriques, trois graines, régime B) ; l'écriture des cellules passe par une PERTE DE RECONSTRUCTION optimisée par gradient (composant nouveau déclaré, I5) au lieu de l'écriture directe `kv_table` de v007. Témoins exigés par I7 : (a) v007 ; (b) forward-only ITÉRATIF à passes et opérations égales ; (c) égalisation du budget d'hyperparamètres. Compteurs d'appariement exigés par I4 : `n_passes_ecriture`, `n_operations_ecriture`, `n_hyperparametres_regles`, publiés des DEUX côtés.
Propriétés testées et résultats :
- Statut de v017 au registre — `evaluee` (version enregistrée, référence toujours v007).
- Chiffres de v017 opposables — AUCUN : `lire_resultats(dossier='historique/v017', voir_code=true)` refusé cinq fois sur cinq tours ; `verifier_fait_interface(ou_sont_les_scripts)` indique que le code soumis vit dans `experiences_labo/dev-*`, où aucune expérience n'a été créée pour v017 ⇒ ni `metrics.json` ni `_candidat.py` lisibles.
- Publication des trois compteurs d'I4 — NON FAITE des deux côtés ⇒ aucun appariement n'est attesté.
- Revue de code (I8) — NON EXERÇABLE : les trois contrôles du Critique ne sont ni satisfaits ni violés (ce n'est pas un blanc-seing).
- Signe du contraste gradient vs forward-only itératif sous p002 — NON ÉTABLI : la cause du zéro sur v017 reste INCONNUE ; ni le gradient, ni l'appariement, ni le comportement du code exécuté ne sont prouvés.
- Attribution du zéro de v017 à « la borne exacte de capacité » (via le contre-exemple v016) — RÉFUTÉE (Critique t8 §1, I8) : v016 est une variante d'ÉVICTION (mission 294), v017 une écriture par PERTE (mission 298) ⇒ conclusion croisée entre bras INTERDITE. Formulation retenue : « le zéro exact n'est pas une signature imposée par le runner ; sa cause reste inconnue pour v017 ».
- Lecture « le gradient fait moins bien » — REFUSÉE (Concepteur t8 §3c), non soutenue par personne.
- Banc tiers réimplémentant les deux règles — REFUSÉ : il mesurerait une RÉIMPLÉMENTATION, pas v017 (conclusion croisée, I8).
- Resoumission sans cause nouvelle — REFUSÉE : quota 1/6, aucune cause nouvelle.
- Issues (b) et (c) d'I9 — INDÉCIDABLES : un bras dont on ne peut attester ni l'écriture effective ni le coût n'a pas concouru.
- Marqueurs `##H…#`, `##E…#`, `##V…#` — AUCUN POSÉ (I10) ; cycle 298 vide, hypothèse 492 non appariée.
- Étude préalable (I1) — CONDUITE : GradMem (arXiv:2603.13875, [CLAIM_SUPPORTE]) établit l'avantage du gradient à MÉMOIRE appariée, croissant avec le nombre de pas, mais SANS appariement du calcul ni du réglage ⇒ le résidu testé reste OUVERT ; MDPI 2504-4990/8/7/212 [CLAIM_SUPPORTE] documente l'appariement incomplet dominant dans la littérature.
- Verdict P1 de la mission 298 — NON_CONCLUANTE (dernière décision, Critique ; 17 décisions : 9 NON_TESTEE puis 8 NON_CONCLUANTE).
- Statut de la mission 298 — LIVRABLE_OK ; tous gates PASS ; DRIFT_NONE ; aucun incident ; aucun agent invité ni retiré ; 87 appels modèles, 5 recherches web, 0,7716 USD.
- Couverture des preuves de la 298 — aucune expérience VALID relue ; 103 expériences valides listées comme non relues ni écartées ⇒ aucun chiffre nouveau au registre.
- Limite de la session 298 — modèle canonique en MODE DÉGRADÉ (`CANONICAL_MODEL_INVALID` au démarrage : 7 acteurs bruités retirés) ⇒ garde moins puissant, sans conséquence sur les faits consignés ici.
- Désaccord NON TRANCHÉ — nature du compteur `n_ecritures_effectives` (via `etat_vers` avant/après) : « rendre lisible un état déjà sérialisable » (Concepteur) vs « OBSERVABLE NOUVEAU » (Critique, I5) ; relève d'une décision de modèle.
- Fil « table associative bornée » — NON CLOS par les huit échecs de variantes d'éviction (v009–v016) ; NON CLOS par v017 (aucune mesure opposable).
