# Mission 092 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur le banc tanh 6→2 à quatre blocs (W1, b1, W2, b2), le profil d'érosion fonctionnelle mesuré par `old_mse` APRÈS la phase 2 est-il non uniforme, stable entre graines et entre moitiés de grille, à dose instrumentale appariée en learning rate, le delta par bloc normalisé servant de covariable ?

**Invariants** :
- **I1.** ÉTAT = SOURCES VIVANTES : `lire_archives` sur SYNTHESE-TECHNIQUE.md (chap. 7, 12) puis SYNTHESE-BANALISEE.md ; `inventaire_experiences`. Ne pas ré-établir depuis zéro ; ne contredire qu'avec un retour d'outil du jour.
- **I2.** MÉTRIQUE PRIMAIRE = `old_mse` mesuré **après** la phase 2 (R99 : une mesure prise avant l'étape qui l'altère ne teste rien). Le delta par bloc (`delta_phase2_norm_<bloc>`, normalisé par nombre d'éléments — chap. 12 prop. 12) est **covariable explicative**, jamais variable dépendante.
- **I3.** PHASE 0 OBLIGATOIRE avant toute conclusion : relire le code exécuté de 245 (`lire_resultats(voir_code=true)`) pour établir que `lr_cible` et `lr_reste` passent par `_labo.parametre` et que chaque dose déclarée est **exécutée et prouvée par run** (motif d'invalidation de 245). Échec ⇒ STOP, pas de conclusion.
- **I4.** TÉMOINS DISTINCTS, non doublons (leçon 240) : `gele` (bloc ciblé `lr_cible=0`, autres actifs) ET `phase2_dose_nulle` (phase 2 exécutée, `lr_cible=lr_reste=0`). `sans_phase2` est un contrôle d'ancrage, pas un témoin d'équivalence.
- **I5.** PREUVE PAR BRAS : pour chaque bras à dose > 0, `delta_phase2_norm_<bloc ciblé>` > 0 exigé ; sinon le bras est **déclaré mort** et exclu du profil (leçon 245 : paramètre déclaré mais jamais lu).
- **I6.** APPARIEMENT EN lr, jamais en delta réalisé (doser lr égal sur des blocs de sensibilités différentes EST l'information cherchée ; apparier sur delta confondrait cause et effet).
- **I7.** BORNE D'ÉQUIVALENCE recalculée sur run à blanc, **confrontée** dans le même code, falsifiable (R91/R96) et **rendue** dans `rows` avec `seuil`, `sigma`, `borne_violee`.
- **I8.** STABILITÉ : profil évalué par graine (≥8) ET sur deux moitiés disjointes de la grille de doses ; un profil qui ne survit pas aux deux moitiés est NON CONCLUANT.
- **I9.** MÉTRIQUE DE COÛT : toute métrique de coût invariante entre blocs doit être déclarée non informative, pas citée comme résultat.

**Hors périmètre** : rejouer le *sens* de la non-uniformité (établi : Zhao 2023 ; Ramasesh 2020) ; toute mesure de delta comme variable dépendante ; expériences hors tanh 6→2 ; dépenses externes.

**Ce que vous avez à faire** : (1) bilan I1 ; (2) phase 0 (I3) ; (3) rédiger le contrat 10 points AVANT `soumettre_developpement` (variables manipulées, contrôlées, phases dans l'ordre réel, témoins I4, métriques avec leur moment, prédictions falsifiables, critères) ; (4) soumettre le banc (quota 3) ; (5) relire `lire_resultats` par graine, vérifier I2/I5/I7/I8 ; (6) verdict I8.

**Contraintes** : quota de développement 3 pour cette session ; aucune nouvelle hypothèse hors celle enregistrée par `proposer_hypothese` en début de session ; hypothèses existantes citées si la mission les désigne ; le rapport final contient le livrable complet ET fermé, ET la décision P1.

**Sources du novelty-check** : Zhao et al. 2023, PMLR v202 [CLAIM_SUPPORTE] ; Ramasesh et al. 2020, arXiv:2007.07400 [CLAIM_SUPPORTE] ; Kirkpatrick et al. 2017 [CLAIM_SUPPORTE] (oubli = chute de performance) ; UPGD arXiv:2404.00781 [SOURCE_LUE] (delta seul insuffisant).
