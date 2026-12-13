# SYNTHESE-TECHNIQUE — état après mission 288

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Acquis antérieurs condensés — détail chronologique dans SYNTHESE-BANALISEE.md.)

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
- Fil dose/collapse — RÉFUTÉ comme voie ; audit contrat↔metrics.json CLOS (284/286/287/289 VALID ; 285/288 INVALID).

## Chapitre 3 — LIF 64

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Couche LIF isolée — VALIDÉ (archives).
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs de mécanisme 329, 331, 332, 335 et bancs 337–344
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 tirage × rejeu (16 graines) ; 332 σ sur les poids (16 graines) ; 335 trois tâches, ordres appariés, 32 cellules (VALID) ; 337 (INVALID) ; 340 (VALID, 16×3) ; 341 (VALID, 16×2) ; 342 (VALID, 32×3) ; 343 (7 cellules × 32) ; 344 (VALID, 2 × 32).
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

## Chapitre 5 — prototype memoire-test (p002) : versions v002–v008

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]]). Interface `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (1-PPV Hamming). Registre : v002 référence historique, v003/v004/v005/v006/v008 `evaluee`, v007 RÉFÉRENCE (vérification opérateur). Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0. Statuts de session : 275, 278, 284, 285, 286 HOLD ; 279 REJECTED ; 280/281/282 OK.
Propriétés testées et résultats :
- Cardinal de TABLE (357, VALID) — 4 → 8 → 12, plafonné à 12 ; témoin `table_vierge` = [0,0,0] ; round-trip 12/12 sans aliasing.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉE : absente des métriques de 357 (R293) ; 359 INVALID ⇒ aucun résultat.
- `acquisition` comme rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle).
- `cout` de 357 — INVALIDE comme coût : c'est un CARDINAL (`_n_cles`) ⇒ retiré des garde-fous (270).
- `cout` de 357 ≠ `cout` du registre p002 (284) — deux grandeurs homonymes, deux dénominateurs (R295).
- `retention` de 357 (266) — calculée sur un ensemble CROISSANT (4→8→12→16→20) sur table plafonnée à 12 ⇒ décroissance ATTENDUE PAR CONSTRUCTION.
- Dénominateur PAR ÉTAPE de `rts` dans 357 (279) — ÉTABLI : 0 (t=0,1), 4 (t=2), 8 (t=3,4) ; jamais 12 ; DISTINCT de la valeur FINALE du registre.
- Valeur FINALE du registre (279) — v002 `rts` = 0.75, v007 +0.1667 ⇒ 0.9167 = 11/12 ; « tous les deltas sont des fractions de 12 » RÉFUTÉ.
- v003 — EXCLUE de I6 (acq −0.4000, gen −0.4000, rts +0.3333) ; v004 EXCLUE (cinq deltas nuls) ; v005 `evaluee` (acq −0.3000, rts +0.3333).
- v006 `evaluee` (275) — réserve dédiée tâche 1 + pool, somme = 12 ; rts +0.3333, acq/gen 1.0 ; attribution NON ÉTABLIE (`rts_denominateur` NON ATTESTÉ).
- v007 `evaluee` (278) — rts +0.1667, autres deltas 0.0 ⇒ pareto satisfait ; puis promue RÉFÉRENCE par vérification opérateur (6/12 vs 0/12, 12 essais, 3 graines).
- v008 `evaluee` (281) — Hopfield moderne éq. (28) : retention −0.1382, rts −0.4286 ⇒ domination de v008 sur v007 RÉFUTÉE ; contrôle de non-dégénérescence NON LU.
- Bancs 358 et 359 (279) — EXPERIMENT_INVALID ; 359 : boucle d'entraînement défaillante (`append((etape, etape))`, R299) ; témoin de hasard de 359 = DIVERSITÉ, pas probabilité (R300).
- Pente intra-version de v007 (282) — retention −0.5000, rts −0.5000 : phénomène GÉNÉRIQUE (*stability gap*), NON attribuable au prototype.
- Mesure à dénominateur CONSTANT sous p002 (282) — NON DISPONIBLE (arXiv:2606.27634 [CLAIM_SUPPORTE] prescrit un ensemble FIXE).

## Chapitre 6 — banc de contraste base FIXE vs base CROISSANTE sur v007 (mission 285)
Structure et fonctionnement : banc hors runner mesurant `retention` et `rts` sur base FIXE et base CROISSANTE, sur le code de référence v007, graines [0,1,2]. Régime B. Échelon 0 publié avant mesure (I7, canal `code_proto`) ; témoin d'appariement au runner (0.7917 / 0.875) ; quatre issues de sortie écrites d'avance (I8).
Propriétés testées et résultats :
- Étude préalable (I2) — CONDUITE : CLEVA-Compass arXiv:2110.03331 et Diaz-Rodriguez et al. hal-01951488 [CLAIM_SUPPORTE] ; jeu FIXE = CONVENTION ÉTABLIE, valeur du biais sous p002 OUVERTE.
- Échelon 0 par `code_proto` — NON PUBLIÉ ⇒ chargement de `code_proto` NON DÉMONTRÉ.
- Témoin d'appariement I5 — ÉCHOUÉ ⇒ issue (c) DÉCLENCHÉE : fil CLOS comme NON TESTABLE avec ce banc.
- Mesure base FIXE vs CROISSANTE — NON EXÉCUTÉE : aucun chiffre par graine ⇒ question SANS RÉPONSE.
- Marquage `##E<id>#VALID#`/`INVALID` — AUCUN POSÉ : le registre soutient l'échec du témoin, pas une réponse.
- Statut de la mission 285 — HOLD : P1 SANS DÉCISION ; DRIFT_NONE ; quota non consommé ; 1,4967 USD.
- Statut périmé signalé en 285 (294) — CONTREDIT par le registre ⇒ AUCUN effectif (R231).

## Chapitre 7 — artefact 363 et clôture du fil « instrumentation auto-portée » (mission 286)
Structure et fonctionnement : artefact **363** relu en mission 286 (dict brut `_BRUT`) : **8 clés exactement** — `echelon0_charge`, `retention_croissante`, `retention_fixe`, `retention_tache_suivie_croissante`, `retention_tache_suivie_fixe`, `retention_detail_par_tache`, `acquisition`, `temoin_i5`. `retention_detail_par_tache` = 30 entrées `{graine, etape, base, valeur}`, valeur = liste de précisions par tâche, **vide à l'étape 1 des deux bases** (0/0 déclaré, pas NaN). Mission de DÉSIGNATION : quota 0, aucune expérience exécutée.
Propriétés testées et résultats :
- `capacite_effective` dans 363 — ABSENTE ⇒ capacité effective NON ATTESTÉE.
- `n_evictions` dans 363 — ABSENTE ⇒ instrumentation de l'éviction NON ATTESTÉE.
- `temoin_identite` dans 363 — ABSENTE ⇒ aucun témoin d'identité publiable.
- `retention_detail_par_tache` comme substitut de la matrice `R[i,j]` — NON : cellule VIDE à l'étape 1 des deux bases ⇒ matrice à dénominateur fixe NON PUBLIÉE.
- Témoin d'appariement I5 de 363 — ÉCHOUÉ ⇒ le fil « instrumentation auto-portée » est CLOS par preuve interne reproduite (issue (c) d'I8 de 285), NON rouvert.
- Clôture du fil instrumentation (286) — ACTÉE : les trois verrous de 275 (`rts_denominateur`, acquisition auto-référentielle, dossier de v006 non adressable) ne deviennent PAS un fil séparé.
- Anti-entonnoir (286) — APPLIQUÉ : trois missions consécutives sans verdict closent le fil plutôt que de l'affiner.
- Confinement de la proposition 287 — DÉCLARÉ : le SIGNE de l'effet étant établi (PAMT [CLAIM_SUPPORTE]), la 287 ne peut tester que le PLAFOND, le PLANCHER et le COÛT à notre protocole.
- Novelty-check de la 287 (286) — CONDUIT : DualNet (NeurIPS 2021, arXiv:2110.00175), Semi-parametric Memory Consolidation (arXiv:2504.14727), PAMT (tête mémoire paramétrique) [CLAIM_SUPPORTE] ⇒ famille « table de motifs ⊕ couche paramétrique en ligne » PUBLIÉE ; le sens général n'est PAS à re-tester.
- Statut de la mission 286 — LIVRABLE_HOLD : P1 SOUTENUE ×12 ; gate bloqué sur le SEUL `inference_validation` (`infi-8-livrable-1`, OPERATIONAL) ; DRIFT_NONE ; MODEL_OK ×12 ; quota 0 ; AUCUNE expérience VALID relue ; aucun incident ; 72 appels, 11 recherches web, 0,8412 USD ; AUCUN statut périmé signalé.

## Chapitre 8 — table de motifs v007 ⊕ couche linéaire en ligne (candidates v009–v012, mission 287)
Structure et fonctionnement : la table de motifs de v007 est CONSERVÉE ; s'y ajoute une couche linéaire (poids `W`, biais `b`) mise à jour par gradient à chaque exemple, **sans frontière de tâche**. Règle de combinaison écrite (I4) : la couche linéaire ne produit la réponse QUE si la table ne trouve aucun motif à distance de Hamming ≤ `bruit_bits` ; sinon la table tranche. Protocole p002 inchangé (seeds [0,1,2] ; seuils `seuil_rel` 0.02 ; `cout` 0.1 ; références v007 : retention 0.7917, retention_tache_suivie 0.875, acquisition 1.0, generalisation 1.0, cout 84.0). Registre des versions : **v009 `evaluee`**, **v010 `executee_echec`**, **v011 `evaluee`**, **v012 `evaluee`**. Mission de DÉVELOPPEMENT (régime A) : quota de soumissions partiellement consommé, aucune expérience du registre créée.
Propriétés testées et résultats :
- Étude préalable I2 (1) apprentissage en ligne sans frontière de tâche — CONDUITE : Purushwalkam & Gupta, arXiv:1903.08671 [SOURCE_LUE] / [CLAIM_SUPPORTE] — le régime task-free est DISTINCT et plus dur que le régime task-incremental, les méthodes à frontière explicite ne s'y transposent pas.
- Étude préalable I2 (2) antériorité de la question — VERDICT « PARTIELLEMENT ÉTABLI » : UniMem (EMNLP 2026, aclanthology.org/2026.emnlp-main.1490.pdf) est une antériorité directe (hybride mémoire épisodique + paramétrique en régime boundary-agnostic) mais reste **[URL_OK] seulement — NON LUE** ⇒ non citable comme preuve.
- Portée de la question 287 après ce verdict — CONFINÉE : seuls le PLAFOND, le PLANCHER et le COÛT à notre protocole p002 restent testables ; le SIGNE de l'effet n'est pas à re-tester.
- v009 (candidate, `evaluee`) — RÉSULTAT NON ÉTABLI : aucune comparaison à v007 sur les métriques cibles n'est enregistrée comme concluante.
- v010 — `executee_echec` : ÉCHEC D'EXÉCUTION ⇒ aucun chiffre citable (un run en échec ne fournit aucun résultat, cf. R300/279).
- v011 (candidate, `evaluee`) — RÉSULTAT NON ÉTABLI : la valeur publiée n'est pas départageable d'un défaut (voir la propriété suivante).
- v012 (candidate, `evaluee`) — RÉSULTAT NON ÉTABLI : même classe d'échec que v011 ; le mécanisme producteur n'est pas identifié.
- Métriques cibles de la candidate (retention et retention_tache_suivie vs v007, seuil 0.02) — NON MESURÉES : aucun delta au-delà du seuil n'est enregistré ; **aucune amélioration n'est établie** (I6 : pas de reformulation de la métrique).
- Mécanisme du résultat nul des candidates v011/v012 — NON DÉPARTAGÉ : cinq mécanismes restent candidats — (i) priorité inversée, (ii) couche non entraînée, (iii) défaut de forme, (iv) dénominateur nul, (v) état non sérialisé ; la pièce qui le trancherait (`historique/v012/code.py`) **n'a pas été lue**.
- Lecture de `historique/v012/code.py` et recalcul SHA256 contre `570da171eab8ca87` — NON EXÉCUTÉE : intégrité du code v012 NON VÉRIFIÉE ; contenu de `historique/v011|v012/code.py` et de `etat/v012/` INCONNU.
- `etat/v012/` comme pièce de contrôle — NON VALIDE : lire l'artefact produit par la fonction suspecte ne peut pas mettre cette fonction en cause (circularité) ; désaccord de méthode NON TRANCHÉ.
- Propriété « `etat_vers` inclut-il `W`/`b` dans son dict retourné » — NON ÉTABLIE : statiquement lisible dans le code, non lue.
- La table de motifs trouve-t-elle des motifs sous p002 — NON SU : la règle de priorité (I4) n'a jamais été observée en fonctionnement.
- Ré-échantillonnage des exemples BRUITÉS par le runner (R304) — NON SU : conditionne l'interprétation de tout écart entre deux runs de même graine.
- Échec muet sans `contrat` dans `soumettre_candidature` — CONSTATÉ : une candidate silencieuse produit un `evaluee` qui n'est **pas** compté invalide et encombre l'historique append-only ; coût non chiffré.
- Verdict P1 de la mission 287 — **NON_CONCLUANTE** (dernière décision, Critique), après 7 NON_TESTEE puis 17 NON_CONCLUANTE : la question « la couche améliore-t-elle la rétention » reste **ni soutenue ni réfutée**.
- Statut de la mission 287 — **LIVRABLE_OK** : `factual_validation`, `decision_scientifique`, `claims_experimentales` PASS ; `couverture_preuves` N_A (mission dispensée de preuve expérimentale) ; DRIFT_NONE ; aucune inférence non résolue ; aucun incident ; 70 appels, 3 recherches web, 0,6302 USD.
- Statut périmé signalé en 287 — expérience **354** déclarée invalide par le Documentaliste alors que le registre indique EXPERIMENT_VALID ⇒ à vérifier, **non retenu** (R231).
- Fil « instrumentation auto-portée » dans la 287 — NON ROUVERT (I7 respecté) : aucune re-mesure du dénominateur, aucune modification de la formule de `rts`, aucun retour sur le témoin de 363.

## Chapitre 9 — désignation de la suite : bilan, verdict de constructivité et proposition 289 (mission 288)
Structure et fonctionnement : mission de DÉSIGNATION pure (quota de développement 0, aucune hypothèse nouvelle, aucune expérience exécutée). Le bilan s'appuie sur les deux synthèses vivantes (état après 287) et sur la grille d'avancement ; le novelty-check porte sur la QUESTION testée et non seulement sur le fil (I2, antériorité de la question). Objet examiné : le prototype `memoire-test` (référence v007 ; registre des versions v009/v011/v012 `evaluee`, v010 `executee_echec`) et le zéro non attribué des candidates de la mission 287.
Propriétés testées et résultats :
- Verdict de constructivité du segment écoulé (I1) — **CONSTRUCTIF**, sur artefacts : quatre versions candidates réellement soumises au registre (v009/v011/v012 `evaluee`, v010 `executee_echec`) ; l'étude préalable task-free est CONDUITE et sourcée (Purushwalkam & Gupta arXiv:1903.08671 [SOURCE_LUE]/[CLAIM_SUPPORTE]) ; le régime sans frontière de tâche est un front NOUVEAU, pas un re-mesurage ; la discipline de clôture de 286 a tenu (fil instrumentation non rouvert) ; aucun gain de compétence mesuré ⇒ segment constructif mais SANS acquis mesurable.
- Re-mesurage d'un contraste tranché dans le segment écoulé — **NON CONSTATÉ** : aucune re-mesure de KV×rejeu, de rejeu×SI ni de la politique de tampon ; l'anti-re-mesurage (I5) n'est pas enfreint.
- Novelty-check de la question successeur — **CONDUIT** : le contraste « une couche paramétrique en ligne ajoutée à une table de motifs améliore-t-elle la rétention » est **PARTIELLEMENT ÉTABLI** dans la littérature (DualNet arXiv:2110.00175, PAMT, UniMem EMNLP 2026) ⇒ le SIGNE n'est pas à re-tester ; seuls le PLAFOND, le PLANCHER et le COÛT à p002 restent ouverts.
- Statut de la lecture de `historique/v012/code.py` — **TOUJOURS NON EXÉCUTÉE** : la pièce qui départage les cinq mécanismes du zéro reste non lue ; le hash `570da171eab8ca87` reste non recalculé ⇒ l'attribution du zéro est NON TRANCHÉE.
- État des sources du novelty-check de la 288 — **INSUFFISANT pour une source lue ce tour** : la 288 s'appuie sur le statut [CLAIM_SUPPORTE] acquis en 286 et **déclare explicitement** que la recherche de ce tour ne comporte aucune nouvelle [SOURCE_LUE] ; les pistes nouvelles (SDM/MLP arXiv:2303.11934, SDMLP AAAI, Little By Little ICML 2026, Beyond Endpoint Scores arXiv:2609.03900, Delta Debugging) sont **[URL_OK] seulement — NON LUES**.
- Verdict P1 de la mission 288 — **SOUTENUE** (dernière décision, Critique), après six autres décisions SOUTENUE (Critique, Documentaliste, Concepteur ×2 tours) : la proposition 289 est écrite, complète, porte l'invariant d'antériorité, rend le verdict de constructivité et justifie sa pertinence.
- Statut de la mission 288 — **LIVRABLE_OK** : `mission_conflict`, `canonical_model`, `active_question`, `drift` (DRIFT_NONE), `factual_validation`, `decision_scientifique`, `inference_validation`, `final_format`, `active_question_alignment`, `claims_experimentales` PASS ; `couverture_preuves` N_A ; `duplicate_check` et `seo_demand` sans objet ; MODEL_OK ×21 ; aucun incident ; 79 appels, 20 recherches web, 0,9660 USD.
- Statut périmé signalé en 288 — expérience **354** de nouveau déclarée invalide alors que le registre indique EXPERIMENT_VALID ⇒ **NON RETENU** (R231), même traitement qu'en 285 et 287.
- Correction de formulation actée en 288 — « aucune version ne dépasse le seuil 0.02 » RETIRÉ et remplacé par « **aucune version candidate pareto-améliorante** » : la première formulation laissait croire à une mesure, la seconde décrit l'état du registre (R295).
- Décompte des candidates hors référence et hors échec (288) — **SIX** : v005, v006, v008, v009, v011, v012 (v007 exclue comme référence, v010 exclue comme `executee_echec`) ; cohérent avec le registre des versions.
- Couverture des preuves de la 288 — **AUCUNE expérience VALID relue** ; 66 à 363 listées comme « valides NON relues ni écartées » ⇒ aucune preuve expérimentale n'est apportée par cette mission, conformément à sa dispense.
- Fil « instrumentation auto-portée » dans la 288 — **NON ROUVERT** : aucune re-mesure du dénominateur, aucune modification de `rts`, aucun retour sur le témoin de 363.
