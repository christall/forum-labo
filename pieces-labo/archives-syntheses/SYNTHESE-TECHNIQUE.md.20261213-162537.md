# SYNTHESE-TECHNIQUE — état après mission 303

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat. (Acquis détaillés : SYNTHESE-BANALISEE.md.)

Note 303 : mission de DÉSIGNATION et de BILAN (quota de développement 0, aucune hypothèse nouvelle, aucune expérience soumise ni relue). P1 finale = SOUTENUE (10 décisions ; cheminement unanime Documentaliste/Concepteur/Critique, dernière rendue par la Critique). LIVRABLE_OK ; tous gates PASS ; DRIFT_NONE ; MODEL_OK ×15 ; aucun incident ; aucune inférence non résolue ; 63 appels modèles, 4 recherches web, 0,7291 USD. Le verdict de constructivité du segment écoulé est rendu explicitement (cf. chapitre 9). L'état de référence du prototype est INCHANGÉ (v007).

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
Structure et fonctionnement : prototype `memoire-test` sous p002 (capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]] ; metrique_retention_tache=1). Interface `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (1-PPV Hamming). Registre : v003/v004/v005/v006/v008/v009/v011/v012/v013/v016/v017 `evaluee`, v007 RÉFÉRENCE, v010/v014/v015 `executee_echec`. Final v007 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0. **État de référence au 303 : INCHANGÉ — aucune version soumise ni promue par les missions 302 et 303.**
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
- v013 `evaluee` (292) — deltas vs v007 : acq +0.0000, ret +0.0000, rts −0.4286, gen +0.0000, cout −0.0000 ⇒ AUCUN gain, DÉGRADATION au-delà du seuil 0.02 ⇒ NON AMÉLIORANTE ; compétence NON OPPOSABLE ⇒ FAITS DE RUNNER ; résolution GROSSIÈRE (−0.4286 = −3/7).
- Pente de rétention (question 292) — NON MESURÉE : la comparaison v013↔v007 ne publie que des deltas finaux.
- v014 et v015 (294) — `executee_echec`, même ligne `shape_base.py:289` (`vstack`, 32 vs 64) ; la disparition du vstack en v016 n'établit PAS la cause (R308).
- v016 `evaluee` (294) — RÉGRESSION TRIPLE vs v007 : acquisition −0.6, retention −0.3618, generalisation −0.8 ⇒ NON AMÉLIORANTE ; vérifier que la version comparée est bien celle qu'on croit (R307).
- v008 → v016 sans gain — ÉTABLI : aucune candidate pareto-améliorante au-delà de v007.
- v017 `evaluee` (298) — écriture par perte de reconstruction, capacité 12 inchangée : le registre porte `evaluee`, mais AUCUN chiffre opposable (cf. chapitre 6) ⇒ FAIT DE RUNNER, non interprétable.
- Granularité de la matrice R sous p002 (299) — NON ÉTABLIE : `lire_prototype` publie « étapes : 5 » pour v007 alors que p002 déclare `n_taches=5, pas_par_tache=3` ; aucun artefact ne déclare si R a une ligne par tâche ou par pas ⇒ toute population de témoin écrite d'avance est un POSTULAT.
- Lisibilité de `etat/v007/` (299) — NI ÉTABLIE NI EXCLUE : aucun retour d'outil ne la publie ; un silence d'outil ne fonde pas une inférence d'absence (R267).
- `retention` comme mesure de décrue d'oubli PURE (299) — NON : c'est la « précision moyenne sur les tâches antérieures », incluant la tâche 1 REJOUÉE (`rejeu_plan=[[2,1],[3,1]]`) ⇒ la pente mélange tâche rejouée et tâches non rejouées (inférence OUVERTE, impact OPERATIONAL ; dépend de la granularité de R).
- Capacité 12 pour 5×4 motifs sous p002 — « mémoire suffisante » est une borne LITTÉRAIRE non testée chez nous (ICLR 2026, « Continual Learning in a World of Abundant Memory » [URL_OK]) : si la table est déjà suffisante, un réseau composé n'a PAS DE MARGE ATTENDUE ⇒ conditionne la prédiction de la 302 ; NON TESTÉ.

## Chapitre 6 — bancs hors runner, artefact 363 et missions de désignation 285–299 (chapitres fusionnés)
Structure et fonctionnement : banc base FIXE vs base CROISSANTE sur v007 (285) ; artefact 363 (286/291/292) ; table de motifs ⊕ couche linéaire en ligne, candidates v009–v012 (287) ; missions de désignation et banc à contrat 288–292 ; désignation de la suite et proposition 296 (295, 296) ; écriture par gradient, candidate v017 (298) ; désignation et proposition 300 (299).
Propriétés testées et résultats :
- Témoin d'appariement I5 du banc 285 — ÉCHOUÉ ⇒ fil CLOS comme NON TESTABLE ; mesure base FIXE vs CROISSANTE NON EXÉCUTÉE.
- Artefact 363 — 8 clés seulement ; `capacite_effective`, `n_evictions`, `temoin_identite` ABSENTES ; `retention_detail_par_tache` ne remplace PAS la matrice R[i,j] ; témoin I5 ÉCHOUÉ ⇒ fil « instrumentation auto-portée » CLOS, NON rouvert ; écart-type inter-graines NUL ⇒ aucune IC tirable.
- v009/v011/v012 (287) — RÉSULTAT NON ÉTABLI : aucun delta au-delà de 0.02 ; mécanisme du zéro NON DÉPARTAGÉ (cinq candidats) ; code de v012 NON LU ; `etat/v012/` circulaire.
- 289 — DÉRIVE : contrôles (a)–(f) TOUS NON RENDUS ⇒ signatures des versions NON ATTRIBUÉES ; 290 (365) EXPERIMENT_INVALID (mauvais plan d'échantillonnage).
- 291 — novelty-check CONDUIT : *Learn the Time to Learn* (arXiv:2209.08660) [CLAIM_SUPPORTE] ⇒ le rejeu fixe de p002 n'est pas optimal ; motif INVALID « métrique déclarée jamais écrite » CONFIRMÉ sur 364, 365, 358, 359, 360, 362.
- 292 (366, VALID) — v013 NON AMÉLIORANTE ; fil « table⊕couche / v008–v013 » CLOS par NÉGATIF PROPRE ; revue du code exécuté NON FAITE ⇒ compétence NON OPPOSABLE.
- 295 — DÉRIVE du segment : question de la décrue déjà tranchée (282) reproposée, aucun observable d'éviction, quota 0 ; novelty-check SOURCÉ (arXiv:2407.09702, arXiv:2605.10236v4 [CLAIM_SUPPORTE]).
- 296 — P1 NON_CONCLUANTE ×24, LIVRABLE_OK ; « capacité binaire bornée à O(d) » RÉFUTÉ (Hopfield moderne exponentiel) ; ESN et Avalanche disponibles NON EXÉCUTÉS ; statuts invalides prononcés en séance NON RETENUS (R231).
- 298 (v017) — AUCUN chiffre opposable ; trois compteurs d'appariement NON publiés ; cause du zéro INCONNUE ; attribution via v016 RÉFUTÉE (conclusion croisée entre bras interdite) ; fil « table associative bornée » NON CLOS par v017.
- 299 — CONSTRUCTIF ; granularité de R NON ÉTABLIE ; antériorité de la matrice R rétrospective DÉJÀ ÉTABLIE et STANDARD (GEM, pyCLAD, srvCodes, GradMem) ⇒ la 300 ne re-teste pas la méthode ; LIVRABLE_HOLD sur `inference_validation`.

## Chapitre 7 — désignation de la suite et proposition 302 : bilan, constructivité et antériorité de la question testée (mission 301)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota de développement 0 pour la session, aucune hypothèse nouvelle, aucune expérience soumise ni relue (103 expériences VALID listées comme non relues ni écartées, aucune écartée avec motif). Objet examiné : le prototype `memoire-test` sous p002 (référence v007 inchangée ; v016/v017 `evaluee` ; v014/v015 `executee_echec`). Objet désigné (proposition 302) : mettre en concurrence, à budget d'octets apparié, une mémoire associative tabulaire bornée (v007) et un composant réseau apprenant composé, sur des motifs corrélés — en régime A/B.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES : les deux synthèses vivantes et la grille d'avancement du programme ⇒ état repris, non ré-établi ; aucun chiffre nouveau au registre.
- Verdict de constructivité du segment écoulé (I1) — DÉRIVE rendue explicitement et appuyée au registre et à la synthèse (arbitre : « le verdict DÉRIVE est correctement appuyé au registre et à la synthèse ») ; la 302 est présentée comme CORRECTION DE CAP.
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT ET SOURCÉ : fiche patrimoine du rejeu (arXiv:1706.08840) [CLAIM_SUPPORTE] ; protocole de non-infériorité à budget EN OCTETS (MDPI, 2026) [CLAIM_SUPPORTE] ; et sept [URL_OK] vérifiées (Avalanche arXiv:2104.00405 ; analyse couche-par-couche du rejeu arXiv:2608.11690 ; tampon mémoire Neural Networks 2025 ; mémoire abondante ICLR 2026 ; mémoire centrée agent arXiv:2610.29357 ; mémoire associative neuronale vs table, Cornell ; capacité superlinéaire arXiv:2505.12960) — [URL_OK] = piste, pas preuve.
- Antériorité de la question testée — PARTIELLEMENT ÉTABLIE : « réseau + rejeu bat-il une baseline ? » n'est PAS acquis en général (un tampon mémoire ne garantit ni moins d'oubli ni meilleure généralisation) ⇒ la 302 ne peut tester qu'un aspect NON établi (budget en octets, motifs corrélés, composition).
- Appariement « en items » de p002/p003 — INSUFFISANT au regard du protocole à budget en OCTETS (MDPI 2026 [CLAIM_SUPPORTE]) ⇒ l'appariement en octets devient la forme exigée.
- Statut du livrable 301 — LIVRABLE_OK ; tous gates PASS ; DRIFT_NONE ; MODEL_OK ×24 ; aucun incident ; aucun agent invité ni retiré ; 88 appels modèles, 16 recherches web, 1,0688 USD.
- Décision P1 de la mission 301 — SOUTENUE (24 décisions ; dernière rendue par la Critique ; cinq NON_CONCLUANTE intermédiaires).
- Couverture des preuves de la 301 — aucune expérience VALID relue ni écartée avec motif (103 valides non relues) ⇒ AUCUN chiffre nouveau au registre ; `couverture_preuves` N_A (mission dispensée d'exigence expérimentale).
- Inférences de la session — AUCUNE inférence non résolue ⇒ aucun arbitrage requis.
- Limite de la session 301 — le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper ; aucune conclusion sur le COMPORTEMENT du prototype n'est possible (quota 0/0).

## Chapitre 8 — banc à budget d'octets balayé (256 o / 1 Ko / 8 Ko) : table d'exemplaires plafonnée vs réseau à paramètres partagés (mission 302)
Structure et fonctionnement : banc de la mission 302, protocole p002 contrôlé (dim=32, n_taches=5, motifs_par_tache=4, pas_par_tache=3, bruit_bits=2, rejeu_plan [[2,1],[3,1]], seeds [0,1,2]), UN SEUL facteur manipulé : `budget_octets` lu réellement en argparse et balayé à trois valeurs REMPLIES (256 o / 1 Ko / 8 Ko). Conversion déclarée et fixée : 4 octets par item de table (dim=32 bits) et 4 octets par paramètre float32 ; la borne 0.138·N (Hopfield-Hebb) ne fonde aucun budget. Deux bras : (a) **table d'exemplaires** dont la capacité est DÉRIVÉE du budget (`capacite_effective = budget_octets // 4`, écrite dans metrics.json) ; (b) **réseau à paramètres partagés**. Expérience du cycle : **370, EXPERIMENT_VALID au registre**. Témoin mécanique I7 (v007 sous p002) : **déclaré NON EXÉCUTABLE** (`seed`=None sur les 36 lignes, R267). État du prototype : INCHANGÉ (v007 référence).
Propriétés testées et résultats :
- Lecture réelle de `--budget_octets` (3 valeurs) et écriture de `capacite_effective` par budget — VALIDÉ : la capacité n'est plus la constante p002 (12) et n'est plus constante entre budgets ; `n_evictions` = 36 / 35 / 36 à 256 o ⇒ la capacité AGIT sur le compteur d'éviction.
- Identité bit-à-bit du triplet publié par la table entre capacité 64 et capacité 10⁶ (0 éviction) et entre les trois budgets — ÉTABLI : aucune métrique ne voit le changement de capacité sur ce bras ⇒ le bras table n'est PAS sous contrainte effective à l'évaluation.
- Mécanisme de cette invariance de la table — SUPPOSÉ (clé exacte + `rng_train` recréé identiquement par cellule ⇒ mêmes clés ⇒ mêmes réponses) ; cohérent avec le code lu, mais NON ISOLÉ par un témoin dédié.
- Portée forte d'I4 (« non-croisement mesuré sur la table ») — RESTREINTE : la constance de la table est DÉDUCTIBLE DU CODE AVANT EXÉCUTION ; une table dont la réponse ne dépend pas du budget ne peut pas croiser ⇒ tautologie instrumentale, pas mesure. Le marqueur H499 REFUTEE est MAINTENU au registre, mais la FORME PROPRE à une table plafonnée reste NON TESTÉE.
- Forme de la courbe de désavantage relatif (table − réseau) en budget, pour le bras table — NON TESTÉE : 370 ne teste pas la question posée pour ce bras (résultat impliqué par le code avant l'exécution).
- Paramètre d'éviction — INSTRUMENT À RÉPONSE BINAIRE ET NON MONOTONE EN CAPACITÉ : il agit (`n_evictions` 36/35/36, `len(table)` borné), mais la fonction de lecture (clé exacte + `rng_train` recréé par cellule) le rend invisible dans les métriques ; la qualification « paramètre déclaré mais mort » est REQUALIFIÉE (retirée).
- Témoin « non-effet du budget » sur le réseau 660 o — RETIRÉ par son auteur : les trois valeurs identiques du réseau 660 o à 256/1024/8192 o montrent qu'il ne lit pas `budget_octets` ⇒ témoin de CÂBLAGE, pas propriété scientifique.
- Témoin mécanique I7 (v007, seuil_rel 0.02) — NON EXÉCUTÉ : `seed`=None sur 36/36 lignes (R267) ⇒ la validité n'est pas concluable par ce canal (déclaration exigée par I7, satisfaite).
- Variabilité par graine du réseau apparié — NON PUBLIÉE comme telle ; à déclarer dans toute lecture future.
- Incohérence I2 / I6(c) (2048 paramètres pour 60 paires à 8 Ko) — NON TRANCHÉE.
- Correctif identifié (interrogation par plus proche voisin, ou tir où la table perd des clés utiles à l'évaluation) — NON SOUMIS (changement de MÉCANISME ⇒ décision de mission).
- Statut du livrable 302 — LIVRABLE_OK ; tous gates PASS ; DRIFT_MINOR ; `canonical_model` dégradé autorisé ; aucun incident ; 155 appels modèles, 3 recherches web, 1,7322 USD.
- Décision P1 de la mission 302 — SOUTENUE (24 décisions ; seize NON_CONCLUANTE puis huit SOUTENUE ; dernière rendue par la Critique).
- Couverture des preuves de la 302 — aucune expérience VALID relue ni écartée avec motif (104 VALID listées non relues) ; une seule expérience relue au registre (370, EXPERIMENT_VALID) ; quatorze « statuts périmés » signalés (R231).
- Ressources de la session — deux fiches : *A Model or 603 Exemplars* (arXiv:2205.13218) [CLAIM_SUPPORTE] (appariement mémoire modèle↔exemplaires) et sa page projet LAMDA [URL_OK] ; elles situent l'instrument et ne tranchent pas le verrou I1(3).
- Limites de la session 302 — modèle canonique construit en mode DÉGRADÉ ; fenêtre de code relue PARTIELLE (8000/11229 caractères) ; les moyennes du tour 9 n'ont pas été recalculées.

## Chapitre 9 — désignation de la suite et proposition 304 : bilan, constructivité du segment 302 et antériorité de la question testée (mission 303)
Structure et fonctionnement : mission de DÉSIGNATION et de BILAN — quota de développement 0, aucune hypothèse nouvelle, aucune expérience soumise ni relue (aucune expérience VALID relue ; 103 expériences VALID listées comme non relues ni écartées, aucune écartée avec motif ⇒ `couverture_preuves` N_A). Objet examiné : le prototype `memoire-test` sous p002 (référence v007 inchangée ; v014/v015 `executee_echec`, v016/v017 `evaluee` ; final : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.875, cout=84.0) et le banc 370 de la 302 (bras table non sous contrainte effective). Objet désigné (proposition 304) : faire de la **fonction de lecture** un facteur explicite du banc à budget d'octets — interrogation par plus proche voisin (ou tir où la table perd des clés utiles à l'évaluation) — et publier la courbe de capacité avec `seed` et variabilité par graine.
Propriétés testées et résultats :
- Bilan des acquis (I1) — LU SUR LES SOURCES VIVANTES : SYNTHESE-TECHNIQUE.md, SYNTHESE-BANALISEE.md et grille d'avancement ⇒ état REPRIS et non ré-établi ; aucun chiffre nouveau au registre.
- Verdict de constructivité du segment écoulé (302) — **DÉRIVE** rendue explicitement : trois artefacts d'instrumentation (câblage du budget, requalification du paramètre d'éviction, retrait du témoin de câblage) sans mesure de l'objet ; la courbe table − réseau n'est pas publiée pour le bras table ; aucun chiffre nouveau opposable au-delà de la constance déductible du code.
- Preuve du verdict DÉRIVE — appuyée sur les artefacts du registre et la synthèse : triplet bit-à-bit identique entre capacités et entre budgets ; portée d'I4 restreinte a posteriori ; 370 VALID mais question non testée pour le bras table ; prototype inchangé (aucune version promue).
- Novelty-check de la QUESTION TESTÉE (I2) — CONDUIT : la fonction de lecture comme déterminant de la capacité observable est ÉTABLIE (arXiv:2605.05189 [CLAIM_SUPPORTE] : seuils de capacité top-1 vs listwise) ; la forme d'appariement en octets est ÉTABLIE (Equal-Byte, MDPI 8(7) 212, fiche patrimoine f1797165737-74f37b [CLAIM_SUPPORTE]) ; la condition d'interférence de CLS est ÉTABLIE (patrimoine f1797165539-1bfa94, Kumaran/Hassabis/McClelland 2016 [CLAIM_SUPPORTE]) ⇒ **la 304 ne peut tester que ce qui n'est PAS établi** : l'effet de la fonction de lecture SUR NOTRE SUBSTRAT borné en octets (clé exacte vs plus proche voisin), et le coût de stockage annexe + budget de réglage dans l'appariement.
- Nouveauté du contraste « table vs réseau à budget apparié » — ÉTROITE ET POSSIBLEMENT ARTEFACT DU PROTOCOLE JOUET (32 bits, bruit 2 bits) : déclaré dans la 304 ; l'intérêt principal revendiqué est le **prototype p003**, pas la nouveauté du contraste ; une courbe plate FERME le fil.
- Antériorité de la fonction de lecture sur substrat neuronal dense — ÉTABLIE (NeurIPS 2024, Hopfield ↔ episodic control, dictionnaire neural différentiable [URL_OK]) ⇒ la 304 ne re-teste pas ce point, elle le transpose à une table discrète bornée en octets.
- Critère de clôture du fil — DÉCLARÉ DANS LA 304 (l'arbitre le note : critère explicitement renvoyé à la 304, « à vérifier dans le livrable 304 effectif »).
- Statut du livrable 303 — LIVRABLE_OK ; tous gates PASS ; DRIFT_NONE ; MODEL_OK ×15 ; aucun incident ; aucune inférence non résolue ; aucun agent invité ni retiré ; 63 appels modèles, 4 recherches web, 0,7291 USD.
- Décision P1 de la mission 303 — SOUTENUE (10 décisions, cheminement unanime, dernière rendue par la Critique).
- Couverture des preuves de la 303 — aucune expérience VALID relue ni écartée avec motif (103 valides non relues) ⇒ AUCUN chiffre nouveau au registre ; `couverture_preuves` N_A.
- Limite de la session 303 — le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper (l'arbitre finaliseur les couvre en partie) ; la contradiction 68 vs 100 sur `n_items` est traitée comme FAIT OUVERT BLOQUANT et le retrait du « ≈2/5 » est cohérent ; aucune conclusion sur le COMPORTEMENT du prototype n'est possible (quota 0).
