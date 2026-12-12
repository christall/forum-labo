# SYNTHESE-TECHNIQUE — état après mission 278

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Acquis antérieurs condensés — détail dans SYNTHESE-BANALISEE.md et rapports archivés.)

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
- Statuts périmés — 23 en 231 ; 277/274 en 234 ; 344 en 236 ; QUATRE en 263 ; UNE en 266 et 269 (357, non retenues) ; AUCUN en 264-268, 270, 271, 272, 274, 275 ; en 278 UNE signalée (277) mais VÉRIFIÉE : le registre dit EXPERIMENT_VALID (R231).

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

## Chapitre 8 — prototype memoire-test (p002) : cardinal de table et versions v002–v007

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous protocole p002 (`hash_runner` d9a3dc34c264f576 ; capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; bruit 2 bits ; seeds [0,1,2] ; rejeu_plan [[2,1],[3,1]] ; `metrique_retention_tache: 1`). Interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; table associative bornée à 12 clés (plus-proche-voisin Hamming). 357 (EXPERIMENT_VALID) mesure le cardinal de TABLE. Registre des versions : v002/référence, v003/evaluee, v004/evaluee, v005/evaluee, v006/evaluee, v007/evaluee ; courbe finale de v002 : acquisition=1.0, generalisation=1.0, retention=0.7917, retention_tache_suivie=0.75, cout=84.0. Mission 275 : candidate v006 soumise, clôture LIVRABLE_HOLD. Mission 278 : désignation de la suite après v007, clôture LIVRABLE_HOLD (deux inférences opérationnelles non résolues).
Propriétés testées et résultats :
- Cardinal de TABLE (non cardinal de schéma) après `apprendre`, par graine et par pas — VALIDÉ : 4 → 8 → 12, plafonné à 12.
- Témoin `table_vierge` — VALIDÉ : [0, 0, 0] sur les 3 graines ; round-trip de sérialisation 12/12, sans aliasing — VALIDÉ.
- Instrumentation de l'éviction (`n_evictions`) — NON TESTÉ : compteur sérialisé, ABSENT des métriques du banc (R293).
- `acquisition` comme mesure de rétention dans 357 — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle : `_evaluer` interroge `(m, m)`).
- `retention_tache_suivie` comme contraste dans 357 — NON CONCLUANT : 1.0 sur 3 × 15 pas, sans variance (R284/R179) ; écart inter-graines de `retention`/`generalisation` NUL par construction.
- `cout` comme coût dans 357 — INVALIDE comme coût : c'est un CARDINAL (`_n_cles`) ; sens contradictoire non résolu (270) ⇒ RETIRÉ des garde-fous.
- Code exécuté de 357, `_evaluer` (266) — `retention` calculée sur un ensemble CROISSANT (4→8→12→16→20) sur table plafonnée à 12 ⇒ décroissance ATTENDUE PAR CONSTRUCTION ; attribution à la politique d'éviction RÉFUTÉE.
- Contribution mesurable de la politique d'éviction dans 357 — NON OBSERVABLE (`desaccord_p2_p2prime_par_motif` = [0,0,0], `aliasing_p2_p3` = [False × 3]) ; contraste de deux politiques NON TESTÉ.
- Découpage de `retention` en matrice `R[i,j]` sous p002 inchangé — NON RECEVABLE comme mission (re-mesurage habillé, I5).
- Déclarabilité de p003 par les agents — NON ATTESTÉE ; `eval/runner.py` inaccessible (étape 0 de 269 NON FRANCHIE) ; matrice `R[i,j]` à dénominateur fixe NON TESTÉE (aucune expérience en 267, 269, 271, 272, 274, 275, 278).
- Forme du compteur de fréquence de v003 — NON ATTESTÉE ; re-lisibilité des états `etat/v002`/`etat/v003` NON ATTESTÉE (post-rejeu contaminé).
- v003 comme avancement — EXCLUE de I6 : acq −0.4000, gen −0.4000, rts +0.3333 ; v004 EXCLUE (cinq deltas exactement nuls) ; lecture d'un « succès » sur deltas nuls REFUSÉE.
- Amélioration mécanique d'`acquisition` au-delà de v002 — IMPOSSIBLE À DÉMONTRER (plafond 1.0) ⇒ seule la non-dégradation [0.98 ; 1.0] est évaluable.
- v005 au registre (274) — FAIT ÉTABLI (lecture de registre) : acquisition −0.3000, retention_tache_suivie +0.3333.
- « Deux politiques distinctes ⇒ même déplacement ⇒ levier politique borné » (274) — RÉFUTÉ comme inférence : l'égalité sur `rts` est une COÏNCIDENCE DE QUANTIFICATION (R283/R281), pas une identité de mécanisme.
- Candidate C1 « granularité d'allocation de capacité par tâche » (274) — ÉCARTÉE par ANTI-RE-MESURAGE (I5) ; levier DOCUMENTÉ (CORE arXiv:2402.01348 [CLAIM_SUPPORTE] ; GEM 2017, Scientific Reports, survey [URL_OK]).
- v006 au registre (275) — FAIT ÉTABLI : réserve dédiée à la tâche 1 + pool partagé, somme effective des capacités = 12 ; delta `rts` +0.3333 vs v002, acquisition et generalisation à 1.0.
- Attribution du delta `rts` +0.3333 (v003/v005/v006) — NON ÉTABLIE : `rts_denominateur` NON ATTESTÉ ; 357 mesure une AUTRE grandeur sous le même nom (tâches suivies [2,3], dénominateur 8, constante 1.0) ; explication « même saut discret de dénominateur » RÉFUTÉE (275).
- Dossier de run de v006 adressable par `lire_resultats` — NON ⇒ valeurs PAR GRAINE inaccessibles ; seul l'agrégat du registre est lisible.
- Critère de clôture I5 de 275 — AUCUNE ISSUE DÉCLENCHÉE (ni NÉGATIF PROPRE ni positif exploratoire) ⇒ p003 (capacité 16) NON ouvert ; comparaison NON INTERPRÉTABLE (capacité effective et phase de mesure non attestées).
- Statut de la mission 275 — LIVRABLE_HOLD : P1 SANS DÉCISION (`factual_validation` et `decision_scientifique` bloquants) ; DRIFT_NONE ; 36 × MODEL_OK ; un incident (timeout, quota 2/6) ; 1,2779 USD.
- Écart entre v006 et CORE — ÉTABLI par lecture de la source : CORE alloue le buffer piloté par le taux d'oubli (rétroaction) sur un rejeu génératif ; v006 = réserve fixe + pool, sans rétroaction ⇒ v006 n'implémente pas CORE ; la source ne prédit pas son résultat.
- v007 au registre (278) — FAIT ÉTABLI (lecture de registre) : v007/evaluee ; deltas vs v002 — `retention_tache_suivie` +0.1667, acquisition / retention / generalisation 0.0 ⇒ première version candidate qui améliore la rétention de la tâche répétée SANS dégrader aucune autre métrique publiée ; règle pareto satisfaite au vu de ces deltas (la promotion reste un acte d'opérateur, non exécuté en 278).
- Trajectoire des leviers sous p002 (v003 → v005 → v006 → v007) — FAIT DE REGISTRE : v003 (acq −0.40) → v005 (acq −0.30) → v006 (levier raté) → v007 (pareto pur, rts +0.1667) ; le coût de la rétention sur l'acquisition DIMINUE jusqu'à s'annuler.
- « Le fil améliorer-encore-le-pareto depuis v007 est ouvert mais son signal est quantifié à un cran près (échelle 12 pas), donc indistinguable d'un artefact de quantification » (278) — INFÉRENCE NON RÉSOLUE (prémisses absentes, OPERATIONAL) : le constat « un cran » est une lecture de résolution (R283/R287) ; l'indistinguabilité n'est pas établie en forme.
- « Le contournement par banc est donc sémantiquement aligné sur p002, pas un changement de sujet » (278) — INFÉRENCE NON RÉSOLUE (prémisses absentes, OPERATIONAL) ; le texte de p002 n'est pas cité littéralement.
- Instrumentation sous p002 (278) — NON LEVÉE : `rts_denominateur` NON ATTESTÉ, phase de mesure non attestée, dossier de run de v006 non adressable ; aucune mission d'instrumentation dédiée n'est proposée (le verrou n'est pas un fil séparé).

## Chapitre 9 — désignation de la suite : bilan + novelty-check (missions 268 à 278)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)
Structure et fonctionnement : missions de DÉSIGNATION / PROPOSITION / EXÉCUTION sous régime (A) : lire les sources vivantes, conduire un novelty-check sourcé (trois états de confiance), écrire une proposition successeur autonome, la juger en P1. 269 portée par 268 ; 270 par 269 ; 271 par 270 ; 272 par 271 ; 274 par 272 (LIVRABLE_OK, P1 SOUTENUE) puis HOLD ; 275 exécute la candidate v006 et se clôt en LIVRABLE_HOLD sans décision ; 278 désigne la suite après v007 et se clôt en LIVRABLE_HOLD (deux inférences opérationnelles non résolues).
Propriétés testées et résultats :
- Désignation par novelty-check sourcé sur le bilan réel des acquis (268, 270, 272) — VALIDÉE : P1 = SOUTENUE, propositions 269/271/273 complètes ; 272 obtient LIVRABLE_OK sur tous les composants.
- Proposition en mode ouvert (269) — NON ABOUTIE : LIVRABLE_REJECTED (`mission_conflict`, `active_question`) ; P1 = NON_TESTEE ×24.
- Proposition portée par 270 (271) — NON ABOUTIE EN EXÉCUTION : livrable absent ; NON_CONCLUANTE ×24 ; LIVRABLE_OK.
- Couverture des preuves dans une mission de proposition — SANS OBJET (`couverture_preuves` N/A ; 100 VALID non relues en 271, 272, 274, 275, 278 : périmètre de session).
- Marquage des résultats déclarés — AUCUN marqueur `##H…#`/`##E…#`/`##V…#` en 268 à 275 ni 278 ; `claims_experimentales` PASS ; chiffres des versions NON OPPOSABLES (lectures de registre, R286).
- Novelty-check de 272 — SOURCÉ : [CLAIM_SUPPORTE] ARC (FAST 2003), DIP/HPCA 2012, 2608.20280, 2607.00394, IJSRT, LFU2/IJRITCC, 2610.00366 ; [URL_NON_CONFIRMEE] (403) thèse Qureshi ⇒ aucune affirmation au nom de cette source.
- Deux inférences de 272 — VÉRIFIÉES (INDEPENDANT) : régimes documentés encadrant p002 sans le couvrir ; échec non imputable à la politique seule ⇒ clôture SCINDÉE.
- Contradiction documentation ↔ protocole (doc « 3 tâches » vs `n_taches: 5`) — NON RÉSOLUE ; réserve NON BLOQUANTE.
- Clôture d'un axe par ces sessions — AUCUNE : ni 268 à 275 ni 278 ne produisent de verdict expérimental ; REJECTED, HOLD et LIVRABLE_OK de gate ne sont pas des négatifs scientifiques.
- Novelty-check de 274 — SOURCÉ : [CLAIM_SUPPORTE] CORE/arXiv:2402.01348, arXiv:2101.08543, Kanerva 1988/1989, arXiv:2606.30067, Findings NAACL 2025 ; [URL_OK] GEM arXiv:1706.08840, Scientific Reports s41598-025-31685-9, survey arXiv:2407.09061 ; [URL_NON_CONFIRMEE] (403) eScholarship CORE.
- Inférence ouverte en 274 (`infi-8-livrable-1`) — NON RÉSOLUE (prémisses absentes, OPERATIONAL) ; inférence « deux politiques ⇒ même déplacement » RÉFUTÉE (verifiee).
- Verdict de mission 274 — NON CONCLUANTE ; LIVRABLE_HOLD sur `inference_validation` seul ; DRIFT_NONE ; 1,1874 USD.
- Mission 275 : exécution sous régime (A) — candidate v006 soumise (quota 2/6, un timeout) ; aucun contrat en 10 points, aucune statistique ⇒ aucun delta du runner n'est opposable ; P1 ABSENTE ⇒ LIVRABLE_HOLD ; 1,2779 USD.
- Mission 278 : session de DÉSIGNATION — quota 0 (aucune soumission) ; P1 rendue NON_CONCLUANTE par l'Assembleur après DIX P1 SOUTENUE (Documentaliste/Concepteur/Critique) : la proposition 279 est écrite et complète mais son novelty-check ne cite pas deux sources sourcées (faits internes au prototype et au registre seulement) et la pertinence du banc parallèle reste partiellement justifiée (lieu de prise de la valeur finale de `retention_tache_suivie` non dit).
- Mission 278 : novelty-check EFFECTIVEMENT conduit — 11 ressources [CLAIM_SUPPORTE] vérifiées (Farquhar & Gal 2018 ; Diaz-Rodriguez 1810.13166 ; De Lange 2205.13452 ; Brenndoerfer BWT/FWT ; arXiv:2608.20280v2 politiques d'éviction ; Fusi 2005 ; Benna & Fusi 2016 ; Kaplanis 2018) + 1 [URL_OK] (Memorizing Transformers 2203.08913) ; 12 recherches web ; coût 0,5731 USD.
- Mission 278 : LIVRABLE_HOLD — composant bloquant UNIQUE `inference_validation` (deux inférences opérationnelles non résolues, `infi-8-livrable-1` et `infi-8-livrable-2`) ; tous les autres composants PASS ; DRIFT_NONE ; MODEL_OK ×12 ; aucun incident.
- Mission 278 : statut périmé signalé — expérience 277 déclarée invalide par un agent alors que le registre dit EXPERIMENT_VALID ; vérifié, AUCUN statut périmé effectif (R231).
- Mission 278 : aucune promotion de version exécutée — la promotion de v007 (règle pareto satisfaite) reste un acte d'opérateur ; la suite envisagée est un durcissement de protocole (p003) ou une v008, non exécuté.
