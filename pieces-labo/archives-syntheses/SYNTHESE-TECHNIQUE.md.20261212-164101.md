# SYNTHESE-TECHNIQUE — état après mission 291

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Acusis antérieurs détaillés : SYNTHESE-BANALISEE.md ; chapitres 1–4 condensés.)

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

## Chapitre 5 — prototype memoire-test (p002) : versions v002–v012

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]]). Interface `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (1-PPV Hamming). Registre : v003/v004/v005/v006/v008 `evaluee`, v007 RÉFÉRENCE (vérification opérateur), v009/v011/v012 `evaluee`, v010 `executee_echec`. Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0.
Propriétés testées et résultats :
- Cardinal de TABLE (357, VALID) — 4 → 8 → 12, plafonné à 12 ; témoin `table_vierge` = [0,0,0] ; round-trip 12/12 sans aliasing.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉE : absente des métriques de 357 (R293) ; 359 INVALID ⇒ aucun résultat.
- `acquisition` comme rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle).
- `cout` de 357 — INVALIDE comme coût : c'est un CARDINAL (`_n_cles`) ⇒ retiré des garde-fous (270).
- `cout` de 357 ≠ `cout` du registre p002 (284) — deux grandeurs homonymes, deux dénominateurs (R295).
- `retention` de 357 (266) — calculée sur un ensemble CROISSANT sur table plafonnée à 12 ⇒ décroissance ATTENDUE PAR CONSTRUCTION.
- Dénominateur PAR ÉTAPE de `rts` dans 357 (279) — ÉTABLI : 0 (t=0,1), 4 (t=2), 8 (t=3,4) ; jamais 12.
- Valeur FINALE du registre (279) — v002 `rts` = 0.75, v007 +0.1667 ⇒ 0.9167 = 11/12.
- v003 — EXCLUE de I6 ; v004 EXCLUE (cinq deltas nuls) ; v005 `evaluee` (acq −0.3000, rts +0.3333).
- v006 `evaluee` (275) — rts +0.3333, acq/gen 1.0 ; attribution NON ÉTABLIE (`rts_denominateur` NON ATTESTÉ).
- v007 `evaluee` (278) — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; puis promue RÉFÉRENCE par vérification opérateur.
- v008 `evaluee` (281) — Hopfield moderne éq. (28) : retention −0.1382, rts −0.4286 ⇒ domination de v008 sur v007 RÉFUTÉE.
- Bancs 358 et 359 (279) — EXPERIMENT_INVALID ; 359 : boucle d'entraînement défaillante (R299) ; témoin de hasard de 359 = DIVERSITÉ, pas probabilité (R300).
- Pente intra-version de v007 (282) — retention −0.5000, rts −0.5000 : phénomène GÉNÉRIQUE (*stability gap*), NON attribuable au prototype.
- Mesure à dénominateur CONSTANT sous p002 (282) — NON DISPONIBLE (arXiv:2606.27634 [CLAIM_SUPPORTE] prescrit un ensemble FIXE).
- Politique d'ÉCRITURE de la table bornée sous p002 — NON TESTÉE : objet de la proposition 292 ; aucune mesure à ce jour.

## Chapitre 6 — banc de contraste base FIXE vs base CROISSANTE sur v007 (mission 285)
Structure et fonctionnement : banc hors runner mesurant `retention` et `rts` sur base FIXE et base CROISSANTE, sur le code de référence v007, graines [0,1,2]. Régime B. Échelon 0 publié avant mesure (I7) ; témoin d'appariement au runner (0.7917 / 0.875) ; quatre issues de sortie écrites d'avance (I8).
Propriétés testées et résultats :
- Étude préalable (I2) — CONDUITE : CLEVA-Compass arXiv:2110.03331 et Diaz-Rodriguez et al. hal-01951488 [CLAIM_SUPPORTE] ; jeu FIXE = CONVENTION ÉTABLIE, valeur du biais sous p002 OUVERTE.
- Échelon 0 par `code_proto` — NON PUBLIÉ ⇒ chargement de `code_proto` NON DÉMONTRÉ.
- Témoin d'appariement I5 — ÉCHOUÉ ⇒ issue (c) DÉCLENCHÉE : fil CLOS comme NON TESTABLE avec ce banc.
- Mesure base FIXE vs CROISSANTE — NON EXÉCUTÉE : aucun chiffre par graine ⇒ question SANS RÉPONSE.
- Marquage `##E<id>#VALID#`/`INVALID` — AUCUN POSÉ.
- Statut de la mission 285 — HOLD : P1 SANS DÉCISION ; DRIFT_NONE ; quota non consommé ; 1,4967 USD.

## Chapitre 7 — artefact 363 et clôture du fil « instrumentation auto-portée » (missions 286 et 291)
Structure et fonctionnement : artefact **363** relu en mission 286 (dict brut `_BRUT`) : **8 clés exactement** — `echelon0_charge`, `retention_croissante`, `retention_fixe`, `retention_tache_suivie_croissante`, `retention_tache_suivie_fixe`, `retention_detail_par_tache`, `acquisition`, `temoin_i5` ; `retention_detail_par_tache` = 30 entrées, **vide à l'étape 1 des deux bases**. Mission 291 : **363 relue PAR GRAINE** (chapitre 12).
Propriétés testées et résultats :
- `capacite_effective` dans 363 — ABSENTE ⇒ capacité effective NON ATTESTÉE.
- `n_evictions` dans 363 — ABSENTE ⇒ instrumentation de l'éviction NON ATTESTÉE.
- `temoin_identite` dans 363 — ABSENTE ⇒ aucun témoin d'identité publiable.
- `retention_detail_par_tache` comme substitut de la matrice `R[i,j]` — NON : cellule VIDE à l'étape 1 des deux bases ⇒ matrice à dénominateur fixe NON PUBLIÉE.
- Témoin d'appariement I5 de 363 — ÉCHOUÉ ⇒ fil « instrumentation auto-portée » CLOS par preuve interne reproduite (issue (c) d'I8 de 285), NON rouvert.
- Clôture du fil instrumentation (286) — ACTÉE : les trois verrous de 275 ne deviennent PAS un fil séparé.
- Statut de la mission 286 — LIVRABLE_HOLD : P1 SOUTENUE ×12 ; gate bloqué sur le SEUL `inference_validation` ; DRIFT_NONE ; MODEL_OK ×12 ; quota 0 ; 72 appels, 11 recherches web, 0,8412 USD.
- 363 relue par graine (291) — **EXISTENCE d'un écart** `retention_croissante` > `retention_fixe` dès l'étape 4 (croissante : NaN, 1.0, 1.0, 0.8, 0.6667 ; fixe : NaN, 1.0, 1.0, 0.6667, 0.5), **valeurs rigoureusement identiques sur les graines 0/1/2** ⇒ population d'évaluation FIXE et DÉTERMINISTE.
- 363 comme **estimation** d'un effet — **RÉFUTÉ** : écart-type inter-graines NUL PAR CONSTRUCTION ⇒ aucune IC, aucune estimation tirable ; l'écart n'est citable que comme **existence** sous population fixe.
- Compatibilité de 363 avec la clôture 285/286 — **NON TRANCHÉE** : à statuer en 292 (I6), sans rouvrir le fil.
- Fil « instrumentation auto-portée » dans la 291 — **NON ROUVERT**.

## Chapitre 8 — table de motifs v007 ⊕ couche linéaire en ligne (candidates v009–v012, mission 287)
Structure et fonctionnement : la table de motifs de v007 est CONSERVÉE ; s'y ajoute une couche linéaire (poids `W`, biais `b`) mise à jour par gradient à chaque exemple, sans frontière de tâche. Règle de combinaison (I4) : la couche ne produit la réponse QUE si la table ne trouve aucun motif à distance de Hamming ≤ `bruit_bits`. p002 inchangé ; références v007 : retention 0.7917, rts 0.875, acquisition 1.0, generalisation 1.0, cout 84.0. Registre : **v009 `evaluee`**, **v010 `executee_echec`**, **v011 `evaluee`**, **v012 `evaluee`**.
Propriétés testées et résultats :
- Étude préalable task-free (I2) — CONDUITE : Purushwalkam & Gupta, arXiv:1903.08671 [SOURCE_LUE]/[CLAIM_SUPPORTE] — le régime task-free est DISTINCT et plus dur.
- Antériorité de la question — « PARTIELLEMENT ÉTABLI » : UniMem (EMNLP 2026) reste **[URL_OK] seulement — NON LUE** ⇒ non citable comme preuve.
- Portée de la question 287 — CONFINÉE : seuls le PLAFOND, le PLANCHER et le COÛT à p002 restent testables ; le SIGNE n'est pas à re-tester.
- v009, v011, v012 (`evaluee`) — RÉSULTAT NON ÉTABLI : aucune comparaison concluante à v007 enregistrée.
- v010 — `executee_echec` : ÉCHEC D'EXÉCUTION ⇒ aucun chiffre citable.
- Métriques cibles (retention et rts vs v007, seuil 0.02) — NON MESURÉES : **aucune amélioration établie**.
- Mécanisme du résultat nul — NON DÉPARTAGÉ : cinq mécanismes candidats (priorité inversée, couche non entraînée, défaut de forme, dénominateur nul, état non sérialisé) ; `historique/v012/code.py` **n'a pas été lue**.
- Lecture de `historique/v012/code.py` et recalcul SHA256 contre `570da171eab8ca87` — NON EXÉCUTÉE : intégrité NON VÉRIFIÉE.
- `etat/v012/` comme pièce de contrôle — NON VALIDE (circularité : l'artefact est produit par la fonction suspecte).
- La table de motifs trouve-t-elle des motifs sous p002 — NON SU : règle de priorité jamais observée en fonctionnement.
- Ré-échantillonnage des exemples BRUITÉS par le runner (R304) — NON SU.
- Échec muet sans `contrat` — CONSTATÉ : une candidate silencieuse produit un `evaluee` non compté invalide ; coût non chiffré.
- Verdict P1 de la mission 287 — **NON_CONCLUANTE** (dernière décision, Critique).
- Statut de la mission 287 — **LIVRABLE_OK** : DRIFT_NONE ; 70 appels, 3 recherches web, 0,6302 USD.
- Statut périmé signalé en 287 (expérience 354) — **NON RETENU** (R231).

## Chapitre 9 — désignation de la suite : bilan, verdict de constructivité et proposition 289 (mission 288)
Structure et fonctionnement : mission de DÉSIGNATION pure (quota 0, aucune hypothèse nouvelle, aucune expérience exécutée). Bilan sur les synthèses vivantes (état après 287) et sur la grille ; novelty-check portant sur la QUESTION testée.
Propriétés testées et résultats :
- Verdict de constructivité du segment écoulé — **CONSTRUCTIF** sur artefacts : quatre candidates réellement soumises ; étude préalable sourcée ; front NOUVEAU (régime sans frontière de tâche) ; discipline de clôture de 286 tenue ; **aucun gain de compétence mesuré** ⇒ constructif SANS acquis mesurable.
- Re-mesurage d'un contraste tranché — **NON CONSTATÉ** : anti-re-mesurage (I5) non enfreint.
- Novelty-check de la question successeur — **CONDUIT** : contraste « couche paramétrique en ligne ajoutée à une table de motifs » **PARTIELLEMENT ÉTABLI** (DualNet, PAMT, UniMem) ⇒ seul le PLAFOND/PLANCHER/COÛT à p002 reste ouvert.
- Statut de la lecture de `historique/v012/code.py` — **TOUJOURS NON EXÉCUTÉE** ; hash non recalculé ⇒ attribution du zéro NON TRANCHÉE.
- Verdict P1 de la mission 288 — **SOUTENUE** (dernière décision, Critique ; sept décisions toutes SOUTENUE).
- Statut de la mission 288 — **LIVRABLE_OK** : DRIFT_NONE ; MODEL_OK ×21 ; aucun incident ; 79 appels, 20 recherches web, 0,9660 USD ; `couverture_preuves` N_A.
- Statut périmé signalé en 288 (expérience 354) — **NON RETENU** (R231).
- Correction de formulation actée en 288 — « aucune version ne dépasse le seuil 0.02 » remplacé par « **aucune version candidate pareto-améliorante** » (R295).
- Décompte des candidates hors référence et hors échec (288) — **SIX** : v005, v006, v008, v009, v011, v012.

## Chapitre 10 — lecture attributive des signatures v009/v011/v012 (mission 289)
Structure et fonctionnement : mission d'ATTRIBUTION STATIQUE, régime **B**, **quota 0**, aucune candidate soumise. Objet : la table de motifs de v007 ⊕ couche linéaire — v009 (acq +0.0000, ret +0.0000, rts −0.1429, gen +0.0000), v011 (−1.0000 sur les quatre), v012 (acq +0.0000, ret −1.0000, rts −1.0000, gen +0.0000) ; `acquisition` exactement inchangée dans les trois cas. Hashes : v009 `66e415ab85d4df2f`, v011 `74319a2b74f9664d`, v012 `570da171eab8ca87` ; `hash_runner` `d9a3dc34c264f576`.
Propriétés testées et résultats :
- Verdict de constructivité du segment écoulé (I2) — **DÉRIVE** (instrumentale et de non-conclusion répétée), rendu tel quel.
- Correction de cap de la mission 289 — APPLIQUÉE : aucune version candidate produite, aucun quota consommé.
- Accès à `historique/v009|v011|v012/code.py` — **NON TESTÉ** (aucun retour d'outil de la session ne porte sur `historique/`) ; issue dure prononcée sur « accès NON TESTÉ », non sur « accès absent ».
- Contrôles (a)–(f) — **TOUS NON RENDUS** faute de code citable.
- Attribution des signatures de v009, v011, v012 — **AUCUNE** : chaque signature reste NON ATTRIBUÉE.
- Inférence « proposition 290 = clôture du fil » — **RETIRÉE**.
- Étude préalable et antériorité (I3) — **CONDUITE et CITÉE** : SDM continual learner (arXiv:2303.11934), SDMLP modularity limitations (AAAI 39960), Factual recall in linear associative memories (arXiv:2605.10795), Sharp Capacity Thresholds (arXiv:2605.05189) — **[CLAIM_SUPPORTE]** ; DSDM (ECCV 2022) reste **[URL_OK]**.
- Contenu établi par ces sources — famille « mémoire associative + composant paramétrique » PUBLIÉE, saturation THÉORISÉE (α_c = n/d²) ; SDMLP documente un cas où le composant clairsemé NUIT ⇒ le signe n'est ni présupposé ni à re-tester.
- Statut de la ressource MLflow — **[URL_NON_CONFIRMEE]** (HTTP 403) ⇒ NON citable.
- Verdict P1 de la mission 289 — **NON_CONCLUANTE** (24 décisions).
- Statut de la mission 289 — **LIVRABLE_OK** : tous gates PASS, `couverture_preuves` N_A, DRIFT_NONE ; 69 appels, 8 recherches web, 0,7434 USD.
- Couverture des preuves de la 289 — aucune expérience VALID relue ⇒ aucun chiffre apporté au registre.
- Marquage de résultats (I8) — **AUCUN marqueur POSÉ**.

## Chapitre 11 — banc à contrat « table 1-PPV Hamming capacité 12 + couche linéaire W·x+b » (mission 290, expérience 365)
Structure et fonctionnement : banc à contrat (quota 1, contrat 10 points) instrumentant la **structure générique** « table 1-PPV Hamming à capacité 12 + couche linéaire `W·x+b` », SANS rien attribuer à v009/v011/v012. Métriques visées : `n_erreurs`, `n_presentations`, `W_identique_apres_apprendre`, `norme_entree_couche_moyenne_etape_k`, `entree_constante`. Objectif : table **signature→mécanisme** avec critère d'observation par mécanisme, clause d'exclusivité, sixième case ouverte.
Propriétés testées et résultats :
- Statut de l'expérience **365** — **EXPERIMENT_INVALID** ⇒ aucun chiffre de 365 ne peut fonder une conclusion de mécanisme.
- Table signature→mécanisme — **NON PRODUITE** : (ii) « couche non entraînée » vs (vi) « entrée nulle » restent **INDISTINGUABLES** par les colonnes publiées.
- `n_erreurs` comme observable — **observable d'ÉTAT CONSTATÉ** (29 en `(0,1,1,0)` vs 30 en `(1,1,1,0)` à seed 0) ; l'inférence « donc bon type d'observable » est **REFUSÉE**.
- « Réduction de rang / un seul observable déguisé trois fois » — **RETIRÉ** par son auteur (Concepteur t8).
- `W_identique_apres_apprendre` — **LISIBILITÉ NON TRANCHÉE** : calculée dans le code, absente des deux passes de `lire_resultats`.
- `norme_entree_couche_moyenne_etape_k` — **NON PUBLIÉE** : seule colonne capable de séparer (ii) de (vi) ; jamais lue.
- `n_presentations` effectif — **MANQUANT** à l'artefact ⇒ contrôle de couverture du plan impossible.
- Renommage en `taux_etiquettes_positives_acquisition` — **RÉFUTÉ comme correctif suffisant** : le calcul est structurellement incapable de mesurer une rétention ; il faut une phase séparée.
- (iv) « erreur rencontrée et non corrigée = mécanisme observé » — **REFUSÉ** (statut INVALID et fond : entrée nulle ⇒ delta = 0).
- (vi) « entrée nulle » — **NON RETENU comme observé** (365 INVALID).
- Défaut de 365 — **MAUVAIS PLAN D'ÉCHANTILLONNAGE** (2 graines sur 3 sans motif −1), non « absence d'observable dépendant de `W` ».
- Resoumission immédiate — **ÉCARTÉE** ; quota 2/6 consommées, reste 4.
- Verdict P1 de la mission 290 — **NON_CONCLUANTE** (28 décisions).
- Statut de la mission 290 — **LIVRABLE_OK** ; aucun incident ; 83 appels, 0 recherche web, 0,7927 USD.
- Limites déclarées de la 290 — modèle canonique en **mode dégradé** (`CANONICAL_MODEL_INVALID` au démarrage).
- Sixième case (attribution à v009/v011/v012) — **TOUJOURS OUVERTE**.
- Issue (i) / fonction de hachage — **RÉSERVE MAINTENUE** : fonction commune non déclarée ⇒ aucun recalcul ne peut être prononcé concluant.

## Chapitre 12 — désignation de la suite, bilan de constructivité et proposition 292 (mission 291)
Structure et fonctionnement : mission de **DÉSIGNATION pure** (quota de développement 0, aucune hypothèse nouvelle, aucune expérience exécutée). Bilan appuyé sur les deux synthèses vivantes (état après 290) et sur les retours d'outils du jour ; le novelty-check porte sur la **question exacte** que la 292 testera. Objet désigné : la **politique d'ÉCRITURE** de la table bornée de `memoire-test` sous p002, régime **A**, cinq métriques runner, par graine, dénominateur/moment/seuil déclarés, critère de clôture écrit d'avance ; question exacte de **196 caractères** (< 400).
Propriétés testées et résultats :
- Relecture des sources vivantes (I1) — **CONDUITE** : synthèses techniques et banalisées, grille, `lire_prototype('memoire-test')`, `inventaire_experiences` ; état repris sans ré-établissement depuis zéro.
- Novelty-check de la question testée (I2) — **CONDUIT** : cinq ressources proposées, dont **une [CLAIM_SUPPORTE]** — *Learn the Time to Learn: Replay Scheduling in Continual Learning* (arXiv:2209.08660) : un calendrier de rejeu APPRIS bat les calendriers fixes sans surcoût ⇒ le rejeu fixe de p002 n'est pas optimal.
- Quatre sources **[URL_OK] seulement — NON LUES** : DRIFT (arXiv:2605.12998v1), Cai et al. (ICCV 2021), WritePolicyBench (arXiv:2602.02574v1), protocole equal-byte (MDPI 8/7/212) ⇒ **non citables comme preuve** ; défaut SIGNALÉ, non résolu.
- Antériorité de la politique d'écriture sous budget d'octets — **OUVERTE à notre protocole** : les sources pertinentes existent mais n'ont pas été lues ; aucun contraste « politique d'écriture sous p002 » n'est établi ni réfuté dans nos artefacts.
- Statut de l'expérience **363** relue par graine (291) — **EXPERIMENT_VALID** au registre ; écart croissante>fixe = **existence**, pas estimation (chapitre 7).
- Statut périmé signalé en 291 (363, 357, 355, 354 dites invalides) — le registre indique **EXPERIMENT_VALID** pour les quatre ⇒ **NON RETENU** (R231).
- Motif INVALID « métrique déclarée jamais écrite » — **CONFIRMÉ au registre du jour** sur 364 et 365, ainsi que 358, 359, 360, 362 ⇒ défaut de chaîne contrat→code→artefact, **pas** de raisonnement.
- Verrou d'ACCÈS à l'artefact de version — **DIAGNOSTIC SOUTENU, CONTENU NON VÉRIFIÉ** : convention écrite et registre v005→v012 complet avec hashes, mais **aucun retour d'outil du jour ne prouve l'accès effectif** à `historique/v012/code.py`.
- Verdict P1 de la mission 291 — **SOUTENUE** (dernière décision, Critique ; onze décisions, toutes SOUTENUE).
- Statut de la mission 291 — **LIVRABLE_OK** : tous gates PASS (`couverture_preuves` N_A, DRIFT_NONE, aucune inférence non résolue, `claims_experimentales` PASS) ; aucun incident ; 37 appels, 5 recherches web, 0,4470 USD.
- Couverture des preuves de la 291 — **aucune expérience VALID relue** au sens de la liste des valides relues ; 363 relue par graine mais **aucun marqueur `##E363#VALID#` posé** ⇒ la mission n'ajoute aucun chiffre nouveau au registre.
- Fil « instrumentation auto-portée » dans la 291 — **NON ROUVERT**.

## Chapitre 13 — bilan de constructivité du segment 288-290 (rendu en mission 291)
Structure et fonctionnement : bilan du segment écoulé depuis la désignation précédente (missions 288, 289, 290), mesuré sur les artefacts : versions au registre, verdicts, motifs d'invalidité.
Propriétés testées et résultats :
- Segment 288 — **CONSTRUCTIF SANS ACQUIS MESURABLE** : quatre candidates réellement soumises en 287, étude préalable sourcée, front neuf, discipline de clôture tenue.
- Segment 289 — **DÉRIVE**, verdict rendu par sa propre mission : aucun contrôle rendu, aucune attribution, aucun quota consommé.
- Segment 290 — **INSTRUMENTATION SANS RÉSULTAT** : une expérience soumise et exécutée, **EXPERIMENT_INVALID** ; aucun mécanisme départagé ; quota 1 consommé.
- Verdict global du segment 288-290 (291) — **CONSTRUCTIF MAIS SANS GAIN MESURÉ** : le seul gain est négatif et propre (365 INVALID avec motif de plan d'échantillonnage) ; aucune compétence fonctionnelle du prototype n'a progressé.
- Correction de cap de la 292 — **DÉCLARÉE** : la proposition ne prolonge pas le diagnostic d'attribution (fil épuisé sur l'accès au code) ; elle passe au **développement du prototype** (politique d'écriture), en régime A.
- Anti-entonnoir (I2) — **APPLIQUÉ** : trois missions consécutives sans verdict tranché sur l'attribution ⇒ front changé, pas affiné.
- Anti-re-mesurage (I5) — **RESPECTÉ** : la 292 ne re-mesure ni KV×rejeu, ni rejeu×SI, ni la politique de tampon.
