# SYNTHESE-TECHNIQUE — état après mission 299

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat. (Acquis détaillés : SYNTHESE-BANALISEE.md.)
Note 299 : mission de DÉSIGNATION et de BILAN (quota 0/0, aucune hypothèse nouvelle, aucune expérience exécutée ni relue). Aucun chiffre nouveau au registre : la session établit l'état factuel des PRÉMISSES de la proposition 300. P1 finale = SOUTENUE (15 décisions), statut LIVRABLE_HOLD (3 inférences opérationnelles non résolues). Chapitre 13 = acquis de la session.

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
- Oubli catastrophique séquentiel — VALIDÉ ; rejeu contingent seul — VALIDÉ (228, 294).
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
- Clés publiées de 329 — ONZE clés, 128/128 ; « double différence cachée » RÉFUTÉ ; témoin 'figee' DISCRIMANT mais NON VALIDANT.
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
Structure et fonctionnement : prototype `memoire-test` sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]] ; metrique_retention_tache=1). Interface `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (1-PPV Hamming). Registre : v003/v004/v005/v006/v008/v009/v011/v012/v013/v016/v017 `evaluee`, v007 RÉFÉRENCE, v010/v014/v015 `executee_echec`. Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0.
Propriétés testées et résultats :
- Cardinal de TABLE (357, VALID) — 4 → 8 → 12, plafonné à 12 ; témoin `table_vierge` = [0,0,0] ; round-trip 12/12 sans aliasing.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉE : absente des métriques de 357 (R293) ; 359 INVALID.
- `acquisition` comme rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle).
- `cout` de 357 — INVALIDE comme coût : CARDINAL (`_n_cles`) ⇒ retiré des garde-fous (270) ; ≠ `cout` du registre p002 (284, R295).
- `retention` de 357 (266) — ensemble CROISSANT sur table plafonnée à 12 ⇒ décroissance ATTENDUE PAR CONSTRUCTION.
- Dénominateur PAR ÉTAPE de `rts` dans 357 (279) — ÉTABLI : 0 (t=0,1), 4 (t=2), 8 (t=3,4) ; jamais 12 ; valeur finale : v002 0.75, v007 +0.1667 ⇒ 0.9167 = 11/12.
- v003 EXCLUE de I6 ; v004 EXCLUE (cinq deltas nuls) ; v005 `evaluee` (acq −0.3000, rts +0.3333) ; v006 `evaluee` (275, rts +0.3333, attribution NON ÉTABLIE : `rts_denominateur` NON ATTESTÉ).
- v007 `evaluee` (278) — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; promue RÉFÉRENCE par vérification opérateur.
- v008 `evaluee` (281) — Hopfield moderne éq. (28) : retention −0.1382, rts −0.4286 ⇒ domination de v008 sur v007 RÉFUTÉE.
- Bancs 358 et 359 (279) — EXPERIMENT_INVALID ; 359 : boucle d'entraînement défaillante (R299) ; témoin de hasard de 359 = DIVERSITÉ, pas probabilité (R300).
- Pente intra-version de v007 (282) — retention −0.5000, rts −0.5000 : phénomène GÉNÉRIQUE (*stability gap*), NON attribuable au prototype ; mesure à dénominateur CONSTANT NON DISPONIBLE (arXiv:2606.27634 [CLAIM_SUPPORTE]).
- v013 `evaluee` (292) — deltas vs v007 : acq +0.0000, ret +0.0000, rts −0.4286, gen +0.0000, cout −0.0000 ⇒ AUCUN gain, DÉGRADATION au-delà du seuil 0.02 ⇒ NON AMÉLIORANTE ; compétence NON OPPOSABLE (aucun `voir_code` sur v013 ni v008) ⇒ FAITS DE RUNNER ; résolution GROSSIÈRE (−0.4286 = −3/7).
- Pente de rétention (question 292) — NON MESURÉE : la comparaison v013↔v007 ne publie que des deltas finaux.
- v014 et v015 (294) — `executee_echec`, même ligne `shape_base.py:289` (`vstack`, 32 vs 64) ; la disparition du vstack en v016 n'établit PAS la cause (R308).
- v016 `evaluee` (294) — RÉGRESSION TRIPLE vs v007 : acquisition −0.6, retention −0.3618, generalisation −0.8 ⇒ NON AMÉLIORANTE ; vérifier que la version comparée est bien celle qu'on croit (R307).
- v008 → v016 sans gain — ÉTABLI : aucune candidate pareto-améliorante au-delà de v007.
- v017 `evaluee` (298) — écriture par perte de reconstruction, capacité 12 inchangée : le registre porte `evaluee`, mais AUCUN chiffre n'est opposable (cf. chapitre 12) ⇒ FAIT DE RUNNER, non interprétable.
- Granularité de la matrice R sous p002 (299) — NON ÉTABLIE : `lire_prototype` publie « étapes : 5 » pour v007 alors que p002 déclare `n_taches=5, pas_par_tache=3` ; aucun artefact ne déclare si R a une ligne par tâche ou par pas ⇒ toute population de témoin écrite d'avance est un POSTULAT (cf. chapitre 13).
- Lisibilité de `etat/v007/` (299) — NI ÉTABLIE NI EXCLUE : aucun retour d'outil du jour ne la publie ; un silence d'outil ne fonde pas une inférence d'absence (R267).
- `retention` comme mesure de décrue d'oubli PURE (299) — NON : c'est la « précision moyenne sur les tâches antérieures », incluant la tâche 1 REJOUÉE (`rejeu_plan=[[2,1],[3,1]]`) ⇒ la pente mélange tâche rejouée et tâches non rejouées (inférence OUVERTE, impact OPERATIONAL ; dépend de la granularité de R).

## Chapitre 6 — banc de contraste base FIXE vs base CROISSANTE sur v007 (mission 285)
Structure et fonctionnement : banc hors runner mesurant `retention` et `rts` sur base FIXE et base CROISSANTE, sur le code de référence v007, graines [0,1,2]. Régime B. Échelon 0 publié avant mesure (I7) ; témoin d'appariement au runner (0.7917 / 0.875) ; quatre issues écrites d'avance (I8).
Propriétés testées et résultats :
- Témoin d'appariement I5 — ÉCHOUÉ ⇒ issue (c) DÉCLENCHÉE : fil CLOS comme NON TESTABLE avec ce banc.
- Mesure base FIXE vs CROISSANTE — NON EXÉCUTÉE ⇒ question SANS RÉPONSE ; échelon 0 par `code_proto` NON PUBLIÉ ⇒ chargement NON DÉMONTRÉ ; marquages `##E…#` AUCUN POSÉ.
- Étude préalable (I2) — CONDUITE : CLEVA-Compass arXiv:2110.03331, Diaz-Rodriguez et al. hal-01951488 [CLAIM_SUPPORTE].

## Chapitre 7 — artefact 363 et clôture du fil « instrumentation auto-portée » (missions 286, 291, 292)
Structure et fonctionnement : artefact 363 (dict brut, 8 clés) — `echelon0_charge`, `retention_croissante`, `retention_fixe`, `retention_tache_suivie_croissante`, `retention_tache_suivie_fixe`, `retention_detail_par_tache`, `acquisition`, `temoin_i5` ; `retention_detail_par_tache` = 30 entrées, vide à l'étape 1 des deux bases.
Propriétés testées et résultats :
- `capacite_effective`, `n_evictions`, `temoin_identite` dans 363 — ABSENTES ⇒ ni capacité effective, ni éviction, ni témoin d'identité attestés.
- `retention_detail_par_tache` comme substitut de la matrice `R[i,j]` — NON ⇒ matrice à dénominateur fixe NON PUBLIÉE.
- Témoin d'appariement I5 de 363 — ÉCHOUÉ ⇒ fil « instrumentation auto-portée » CLOS, NON rouvert.
- 363 relue par graine (291) — valeurs IDENTIQUES sur les graines 0/1/2 ⇒ population FIXE et DÉTERMINISTE ; NaN à l'étape 1.
- 363 comme ESTIMATION d'un effet — RÉFUTÉ : écart-type inter-graines NUL ⇒ aucune IC tirable ; compatible avec la clôture 285/286 (I6, statuée en 292), NON ROMPANTE.

## Chapitre 8 — table de motifs v007 ⊕ couche linéaire en ligne (candidates v009–v012, mission 287)
Structure et fonctionnement : table de motifs de v007 CONSERVÉE + couche linéaire (`W`, `b`) mise à jour par gradient à chaque exemple, sans frontière de tâche ; la couche ne répond QUE si la table ne trouve aucun motif à Hamming ≤ `bruit_bits`. p002 inchangé. Registre : v009, v011, v012 `evaluee`, v010 `executee_echec`.
Propriétés testées et résultats :
- Étude préalable task-free (I2) — CONDUITE : Purushwalkam & Gupta, arXiv:1903.08671 [SOURCE_LUE].
- Antériorité de la question — « PARTIELLEMENT ÉTABLI » : UniMem (EMNLP 2026) reste [URL_OK] — NON LUE ; portée CONFINÉE : seuls PLAFOND, PLANCHER et COÛT à p002 restent testables.
- v009, v011, v012 — RÉSULTAT NON ÉTABLI : aucune comparaison concluante à v007 ; mécanisme du résultat nul NON DÉPARTAGÉ (cinq candidats) ; `historique/v012/code.py` NON LUE ; `etat/v012/` NON VALIDE comme pièce de contrôle (circularité).
- Verdict P1 de la mission 287 — NON_CONCLUANTE ; LIVRABLE_OK ; 70 appels, 3 recherches web, 0,6302 USD.

## Chapitre 9 — missions de désignation, bilan et banc à contrat 288–292 (chapitres fusionnés)
Structure et fonctionnement : cinq missions sans mesure nouvelle exploitable — 288 (désignation pure, quota 0), 289 (attribution statique, quota 0), 290 (banc à contrat, expérience 365), 291 (désignation de la suite + proposition 292), 292 (développement, candidate v013, expérience 366).
Propriétés testées et résultats :
- 288 — CONSTRUCTIF SANS ACQUIS MESURABLE ; anti-re-mesurage NON ENFREINT ; candidates hors référence et hors échec = SIX (SEPT avec v013) ; « aucune version ne dépasse le seuil 0.02 » corrigé en « aucune version candidate pareto-améliorante » (R295).
- 289 — DÉRIVE : accès à `historique/v009|v011|v012/code.py` NON TESTÉ, contrôles (a)–(f) TOUS NON RENDUS ⇒ signatures NON ATTRIBUÉES (v009 acq/ret/gen +0.0000, rts −0.1429 ; v011 −1.0000 ×4 ; v012 ret −1.0000, rts −1.0000) ; antériorité CITÉE : SDM (arXiv:2303.11934), SDMLP, arXiv:2605.10795, arXiv:2605.05189 [CLAIM_SUPPORTE] ; MLflow [URL_NON_CONFIRMEE] (HTTP 403).
- 290 (365) — EXPERIMENT_INVALID ⇒ aucun chiffre ne fonde un mécanisme ; (ii) « couche non entraînée » vs (vi) « entrée nulle » INDISTINGUABLES ; défaut = MAUVAIS PLAN D'ÉCHANTILLONNAGE (2 graines sur 3 sans motif −1).
- 291 — novelty-check CONDUIT : *Learn the Time to Learn* (arXiv:2209.08660) [CLAIM_SUPPORTE] ⇒ le rejeu fixe de p002 n'est pas optimal ; quatre sources [URL_OK] NON LUES ; motif INVALID « métrique déclarée jamais écrite » CONFIRMÉ sur 364, 365, 358, 359, 360, 362.
- 292 (366, VALID) — v013 NON AMÉLIORANTE (cf. chapitre 5) ; `retention_tache_suivie` NON DIAGNOSTIQUE (tâche 1 rejouée aux étapes 2 et 3) ; fil « table⊕couche / v008–v013 » CLOS par NÉGATIF PROPRE ; revue du code exécuté NON FAITE ⇒ compétence NON OPPOSABLE.
- 288 à 292 — statuts : 288 LIVRABLE_OK (SOUTENUE, 0,9660 USD) ; 289 LIVRABLE_OK (NON_CONCLUANTE, 0,7434 USD) ; 290 LIVRABLE_OK (NON_CONCLUANTE, 0,7927 USD) ; 291 LIVRABLE_OK (SOUTENUE, 0,4470 USD) ; 292 LIVRABLE_OK (SOUTENUE, 1,0074 USD).

## Chapitre 10 — désignation de la suite et proposition 296 (mission 295)
Structure et fonctionnement : mission de DÉSIGNATION pure (quota 0, aucune hypothèse, aucune expérience, aucun chiffre nouveau au registre). Objet examiné : le prototype `memoire-test` sous p002 (référence v007 ; v008→v016 sans gain ; v016 en régression triple). Objet désigné : le régime « très faible volume de rejeu × substrat associatif borné × signal de progrès », à mesurer avec variance et IC par bras, en excluant le re-mesurage de v007/p002 et le raffinement de l'éviction.
Propriétés testées et résultats :
- Verdict de constructivité du segment écoulé (I1) — DÉRIVE : (i) question de la décrue tranchée depuis 282 et reproposée ; (ii) aucun observable d'éviction dans les artefacts ; (iii) quota d'exécution à 0.
- Bilan des acquis mobilisé (I1) — LU SUR LES SOURCES VIVANTES : synthèses technique et banalisée, patrimoine partagé, registre des versions.
- Novelty-check (I2) — CONDUIT ET SOURCÉ : contraste uniforme vs priorisé DÉJÀ ÉTABLI à budget apparié (arXiv:2407.09702 [CLAIM_SUPPORTE]) ; gain du non-uniforme CONDITIONNÉ au faible volume de rejeu (arXiv:2605.10236v4 [CLAIM_SUPPORTE]) ; antériorité de la QUESTION TESTÉE PARTIELLEMENT ÉTABLIE (reste la variance et l'IC par bras).
- Statut de la proposition 296 — ÉCRITE (marqueurs DEBUT/FIN PROPOSITION, titres de niveau 3, question exacte en citation, invariants « I1. »).
- Décision P1 de la mission 295 — AUCUNE DÉCISION RENDUE : LIVRABLE_HOLD sur `factual_validation`, `decision_scientifique` et `inference_validation` ; DRIFT_NONE ; MODEL_OK ×24 ; 125 appels, 32 recherches web, 1,6422 USD ; aucune expérience VALID relue (102 non relues).

## Chapitre 11 — proposition 296 : antériorité sourcée sur les structures candidates (mission 296)
Structure et fonctionnement : mission de PROPOSITION en mode ouvert, sans exécution et sans quota consommé. Corpus d'antériorité sur les structures mises en concurrence — Echo State Network, MLP en ligne + rejeu (Avalanche), Hopfield moderne à états continus, cadre de métriques d'apprentissage continu — et novelty-check à huit ressources vérifiées (4 [URL_OK] + 4 [CLAIM_SUPPORTE]). Décision P1 rendue 24 fois, toutes NON_CONCLUANTE.
Propriétés testées et résultats :
- Étude préalable et antériorité (I3) — CONDUITE ET SOURCÉE : quatre [CLAIM_SUPPORTE] (ESN de Jaeger 2001 ; Avalanche/Carta et al. ; Hopfield moderne Ramsauer et al. ICLR 2021 ; métriques d'apprentissage continu Díaz-Rodríguez et al. 2018) ; quatre [URL_OK] seulement — NON LUES.
- « La capacité d'une mémoire associative binaire est intrinsèquement bornée à O(d) » — RÉFUTÉ comme argument d'antériorité : Hopfield moderne donne une capacité exponentielle en la dimension.
- « Il faut un réseau entraîné par SGD pour séparer des motifs » — NON ÉTABLI : l'ESN (réservoir fixe, lecture ridge en forme close) est un témoin à bas coût ⇒ DISPONIBLE, NON EXÉCUTÉ.
- Composant « MLP en ligne + rejeu » (AMORCES-IDEES-V2 §A1) — DISPONIBLE (Avalanche, MIT ; baselines EWC/SI/GEM/LwF) ⇒ NON réimplémenté, NON exécuté.
- Question « quelle mesure de rétention est valide » — ANTÉRIORITÉ MÉTHODOLOGIQUE DISPONIBLE : matrice R entraînement×test, transferts, oubli (Díaz-Rodríguez et al. 2018) ⇒ mesure à dénominateur FIXE documentée, NON IMPLÉMENTÉE sous p002.
- Verdict P1 de la mission 296 — NON_CONCLUANTE (dernière décision, Critique) ; statut LIVRABLE_OK ; DRIFT_NONE ; aucun incident ; 140 appels, 10 recherches web, 1,5540 USD ; aucune expérience VALID relue (66 non relues ni écartées).
- Statuts périmés signalés au rapport (283, 295, 352, 366 déclarées invalides par des agents alors que le registre indique EXPERIMENT_VALID) — NON RETENUS (R231) : le registre fait foi.
- Limite de la session 296 — modèle canonique en MODE DÉGRADÉ (9 acteurs bruités retirés).

## Chapitre 12 — écriture par gradient (perte de reconstruction) contre écriture forward-only itérative, à appariement — candidate v017 (mission 298)
Structure et fonctionnement : candidate v017 sur `memoire-test` — table associative bornée à capacité 12 INCHANGÉE, interface canonique conservée, protocole p002 inchangé (cinq métriques, trois graines, régime B) ; l'écriture des cellules passe par une PERTE DE RECONSTRUCTION optimisée par gradient au lieu de l'écriture directe `kv_table` de v007. Témoins exigés par I7 : (a) v007 ; (b) forward-only ITÉRATIF à passes et opérations égales ; (c) égalisation du budget d'hyperparamètres. Compteurs d'appariement exigés par I4 : `n_passes_ecriture`, `n_operations_ecriture`, `n_hyperparametres_regles`, publiés des DEUX côtés.
Propriétés testées et résultats :
- Statut de v017 au registre — `evaluee` (référence toujours v007).
- Chiffres de v017 opposables — AUCUN : `lire_resultats(dossier='historique/v017', voir_code=true)` refusé cinq fois sur cinq tours ; le code soumis vit dans `experiences_labo/dev-*`, où aucune expérience n'a été créée pour v017 ⇒ ni `metrics.json` ni `_candidat.py` lisibles.
- Publication des trois compteurs d'I4 — NON FAITE des deux côtés ⇒ aucun appariement attesté ; revue de code (I8) NON EXERÇABLE (contrôles ni satisfaits ni violés).
- Signe du contraste gradient vs forward-only itératif sous p002 — NON ÉTABLI : cause du zéro INCONNUE.
- Attribution du zéro de v017 à « la borne exacte de capacité » (via v016) — RÉFUTÉE (I8) : v016 est une variante d'ÉVICTION, v017 une écriture par PERTE ⇒ conclusion croisée entre bras INTERDITE. Formulation retenue : « le zéro exact n'est pas une signature imposée par le runner ; sa cause reste inconnue pour v017 ».
- Lecture « le gradient fait moins bien » — REFUSÉE, non soutenue par personne ; banc tiers réimplémentant les deux règles REFUSÉ (mesurerait une RÉIMPLÉMENTATION) ; resoumission sans cause nouvelle REFUSÉE (quota 1/6).
- Issues (b) et (c) d'I9 — INDÉCIDABLES : un bras dont on ne peut attester ni l'écriture effective ni le coût n'a pas concouru ; marqueurs `##H…#`, `##E…#`, `##V…#` AUCUN POSÉ (I10).
- Étude préalable (I1) — CONDUITE : GradMem (arXiv:2603.13875, [CLAIM_SUPPORTE]) établit l'avantage du gradient à MÉMOIRE appariée, croissant avec le nombre de pas, mais SANS appariement du calcul ni du réglage ⇒ le résidu testé reste OUVERT.
- Verdict P1 de la mission 298 — NON_CONCLUANTE (dernière décision, Critique ; 17 décisions) ; statut LIVRABLE_OK ; tous gates PASS ; DRIFT_NONE ; 87 appels, 5 recherches web, 0,7716 USD ; aucune expérience VALID relue (103 non relues).
- Limite de la session 298 — modèle canonique en MODE DÉGRADÉ (7 acteurs bruités retirés).
- Désaccord NON TRANCHÉ — nature du compteur `n_ecritures_effectives` : « rendre lisible un état déjà sérialisable » vs « OBSERVABLE NOUVEAU » ; relève d'une décision de modèle.
- Fil « table associative bornée » — NON CLOS par les huit échecs de variantes d'éviction (v009–v016) ; NON CLOS par v017 (aucune mesure opposable).

## Chapitre 13 — désignation de la suite et proposition 300 : bilan, constructivité et antériorité de la question testée (mission 299)
Structure et fonctionnement : mission de DÉSIGNATION pure — quota de développement 0/0, aucune hypothèse nouvelle, aucune expérience soumise ni relue (66 expériences VALID listées comme non relues ni écartées, aucune écartée avec motif). Objet examiné : le prototype `memoire-test` sous p002 (référence v007 ; v017 `evaluee` sans chiffre opposable ; v008→v016 sans gain). Objet désigné (proposition 300) : publier SANS DÉVELOPPEMENT la granularité effective de la matrice R et la lisibilité de `etat/v007/`, avant de fixer toute population de témoin.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES : `lire_prototype('memoire-test')`, `verifier_fait_interface(ou_sont_les_scripts)`, `inventaire_experiences` et les deux synthèses vivantes ⇒ état repris, non ré-établi.
- Verdict de constructivité du segment écoulé (I1) — CONSTRUCTIF : verdicts enregistrés, obstacle réel nommé (granularité de R non publiée), aucun re-mesurage d'un contraste tranché ; contrôle de dérive de la session : DRIFT_NONE.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT ET SOURCÉ, quatre sources [CLAIM_SUPPORTE] : GEM (Lopez-Paz & Ranzato, NeurIPS 2017), pyCLAD v0.2.0 (BWT/FWT), Continual Learning Benchmark (srvCodes, MIT), GradMem (arXiv:2603.13875v2).
- Antériorité de la méthode « matrice R rétrospective par étape » — DÉJÀ ÉTABLIE et STANDARD (trois implémentations indépendantes) ⇒ la question ouverte est son APPLICATION à nos artefacts, pas sa validité ; la 300 ne re-teste donc pas la méthode.
- Granularité de R sous p002 — NON ÉTABLIE (inférence VÉRIFIÉE, convergence INDÉPENDANTE) : « la forme de R n'est pas établie ; toute population de témoin écrite d'avance est un postulat ; la 300 doit la PUBLIER avant de la fixer ».
- Décomposition de `retention` par tâche (rejouée vs non rejouée) — NON ÉTABLIE (inférence OUVERTE, impact OPERATIONAL) : elle exige la granularité de R, donc dépend de la publication ci-dessus.
- Statut du livrable 299 — LIVRABLE_HOLD : `inference_validation` bloquant sur `inf-6-Critique-1`, `infi-8-livrable-1`, `infi-8-livrable-2` ; tous les autres gates PASS ; DRIFT_NONE ; MODEL_OK ×18 ; aucun incident ; aucun agent invité ni retiré ; 65 appels, 4 recherches web, 0,8058 USD.
- Décision P1 de la mission 299 — SOUTENUE (15 décisions, dernière rendue par l'Assembleur du livrable ; trois NON_CONCLUANTE intermédiaires) ; proposition 300 écrite et autonome, encadrée par les marqueurs DEBUT/FIN PROPOSITION.
- Couverture des preuves de la 299 — aucune expérience VALID relue ni écartée avec motif (66 valides non relues) ⇒ AUCUN chiffre nouveau au registre.
- Limite de la session 299 — aucune conclusion sur le COMPORTEMENT du prototype n'est possible (quota 0/0) : la session n'établit que l'état factuel des prémisses, pas des résultats d'expérience.
