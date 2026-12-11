# Mission 159 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (159)

### MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur un banc à deux tâches où les deux bras partagent données, dimension d'entrée, cibles et architecture, où l'état de trace n'est ni remis à zéro entre phases ni reconstruit dans la fonction de mesure, et où le budget d'état est compté des deux côtés avec un témoin nul à k égal, la forme de la trace (exponentielle unique vs cascade à deux états) change-t-elle la rétention de la tâche 1 — et sinon, le fil trace/déclencheur doit-il être déclaré clos ?

**Invariants**
- **I1. ÉTAT = SOURCES VIVANTES.** Lire d'abord `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md ; puis `inventaire_experiences`. Ne pas reconstruire l'état de mémoire.
- **I2. 300/301/302 NON INTERPRÉTABLES — aucun chiffre cité comme effet.** Motifs relus par code (fenêtre 0→8000/9948 du `_candidat.py` de 302) : (a) `E = np.zeros(k)` en tête de `erreur_mse_expo`/`erreur_absolue_expo` + `E[:] = 0.0` avant l'interférence ⇒ trace non persistante ; (b) `Random(graine)` vs `Random(graine+1)`, k=2 vs k=4 ⇒ contraste confondu à trois facteurs ; (c) `budget_*` écrits hors boucle (4 vs 4) ; (d) `acq_mnt` jamais passé à `_labo.metrique` ; (e) `_labo.phase("mesure_retention")` après la mesure et dans la boucle ; (f) acquisition MSE vs rétention erreur absolue ⇒ rapports inter-phases = artefacts d'unité ; (g) `appariement_acq` mesure une coïncidence numérique entre deux tâches distinctes, non un appariement.
- **I3. PRÉCONDITIONS GARANTIES PAR CONSTRUCTION.** Un seul `random.Random(graine)` fournit patterns et cibles, **consommé une seule fois**, partagé par les deux bras ; `k` identique ; même cible ; même architecture de prédiction ; seule la forme de la trace diffère.
- **I4. TRACE PERSISTANTE — état porté ET non reconstruit à la mesure.** L'état de trace est porté entre acquisition, interférence et mesure ; **aucune** fonction de mesure ne fait `E = np.zeros(...)` ni équivalent — elle **reçoit** l'état. Vérification : la mesure de rétention utilise l'état tel qu'il est **à la fin de l'interférence**.
- **I5. BUDGET COMPTÉ, PAS DÉCLARÉ.** `budget_etat__<bras>` compte les scalaires d'état effectivement portés à chaque pas (longueur des vecteurs d'état lue dans la structure), **apparié** entre bras. Appariement impossible ⇒ écrire l'échec et clore — jamais substituer une constante.
- **I6. TÉMOIN NUL TOTAL ÉMIS À `k` ÉGAL.** `M_nul_total` (zéro, jamais entraîné) de dimension **k partagée** par les deux bras (I3), avec métriques `*_mnt` **écrites** dans metrics.json.
- **I7. MÉTRIQUE UNIQUE (MSE)** pour acquisition et rétention ; pas de comparaison inter-phases d'unités différentes.
- **I8. PHASES AVANT MESURES.** `_labo.phase("mesure_retention")` attestée **avant** le calcul des métriques de rétention, une seule fois hors boucle de graines.
- **I9. CRITÈRE DE CLÔTURE SUR LES PRÉCONDITIONS SEULES (R185, R188).** Écrire **d'avance deux phrases de clôture distinctes** — (1) « précondition d'interprétabilité échouée » (I3–I8 non tenues, constat sur le ban) ; (2) « préconditions tenues, effet non concluant » (écart apparié par graine non distinguable de la variabilité inter-graines du même bras, **sans IC bootstrap**). Cas (2) ⇒ fil DÉCLARÉ CLOS NON_CONCLUANT, pas affiné une quatrième fois.
- **I10. ENREGISTREMENT D'HYPOTHÈSE.** La 159 doit appeler `proposer_hypothese` **avant** `soumettre_developpement` — la 158 ne peut pas le faire (refus mécanique constaté). Sans cela la soumission échoue.
- **I11. PERTINENCE (I5 de la mission).** Cette mission sert la finalité du programme parce qu'elle tranche si la **forme d'une trace persistante** change la rétention à budget d'état compté et données partagées — une propriété **temporelle** de la plasticité — ou déclare le fil clos.

**Hors périmètre** : instrumentation du laboratoire pour elle-même (vérificateurs, audits de registre), ré-exécution de 300/301/302, nouvelle hypothèse sur le principe remplaçante/accumulative (tenu pour tranché, source en [URL_OK] à revérifier avant citation).

**Ce que vous avez à faire**
1. Lire les synthèses vivantes et l'inventaire (I1).
2. Enregistrer l'hypothèse du banc via `proposer_hypothese` (I10).
3. Écrire un banc NEUF (aucun script de `banc/` ne fait cela) : données/dimension/cible/architecture partagées, trace **portée et non reconstruite à la mesure**, trace exponentielle unique vs cascade à 2 états à budget compté apparié, témoin nul à k égal émis, métrique unique MSE, délai manipulé (≥2 valeurs), ≥5 graines.
4. Rendre un contrat expérimental en 10 points AVANT `soumettre_developpement`, phases dans leur ordre réel, métriques datées, témoins avec paramètre+valeur.
5. Conclure selon I9, avec la phrase de clôture qui correspond au cas observé.

**Contraintes**
- Quota de développement : tel qu'affiché par `verifier_fait_interface(quota_soumissions)` — un nombre limité de soumissions par session, comptées par le système ; ne pas resoumettre sans raison nouvelle.
- Interdiction de citer 300/301/302 comme acquis (I2).
- Sources du novelty-check, statuts réels : arXiv:2506.14598 (proceedings ICLR 2026) **[CLAIM_SUPPORTE]** — comparaison de formes de trace à délai arbitraire déjà publiée, la 159 ne revendique que le régime à préconditions garanties ; Singh & Sutton 1996 **[URL_OK]** (non relu, piste non revérifiée — incohérence avec SYNTHESE-TECHNIQUE ch. 7 à corriger avant citation) ; Gerstner 2013 **[URL_OK]**, non citable.
