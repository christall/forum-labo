# Mission 110 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (110)

### MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur la structure tanh 6→2, la réponse fonctionnelle (delta_old_mse) à une perturbation de dose croît-elle de façon monotone avec la fraction de blocs perturbés, à écart d'appariement rapporté par graine comme covariable, et le TOST à bornes déclarées a priori (SESOI sur l'échelle normalisée) conclut-il à l'équivalence ou à la différence ?

**Invariants** :
1. I1 — ÉTAT = SOURCES VIVANTES : lire `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md) et `inventaire_experiences` avant toute conclusion ; ne pas ré-établir l'état depuis zéro ; 261 est EXPERIMENT_VALID mais sa colonne `borne_observee` est **constante par construction et non interprétable** — ne pas la réutiliser.
2. I2 — DISTINCTION CRITÈRE/VALIDITÉ : le contrat doit séparer explicitement (a) critère de validité du protocole, (b) borne d'équivalence du test (SESOI a priori sur l'échelle de l'effet, cf. Lakens 2017), (c) covariable rapportée. Aucune borne TOST ne peut être un seuil d'appariement.
3. I3 — COVARIABLE PAR GRAINE : `ecart_appariement_relatif` doit être écrit dans metrics.json **par graine et par fraction** (pas seulement agrégé) ; toute analyse doit le rapporter. Un écart médian > 0.05 déclenche la clause d'arrêt.
4. I4 — TÉMOINS INTERPRÉTABLES : `dose_nulle` (delta nul attendu) et `permutation_blocs` (delta non nul, structure détruite) doivent avoir des prédictions distinctes et falsifiables ; un témoin dont l'échec est mécaniquement garanti (R110) est interdit.
5. I5 — CLAUSE D'ARRÊT : si après UNE itération de réparation l'écart d'appariement médian reste > 0.05, la mission clôt le fil par NON_CONCLUANT documenté, sans relancer.

**Hors périmètre** : nouvelle architecture, géométrie, littérature non lue, dépenses externes, réutilisation de `borne_observee`.

**Ce que vous avez à faire** : (1) relire 261 par graine ; (2) écrire le banc à dose × fraction (0.2/0.6/0.8) × 5 graines, calibration itérée par graine ; (3) rapporter `ecart_appariement_relatif`, `delta_old_mse`, `delta_old_mse_normalise` par graine ; (4) exécuter le TOST avec SESOI déclaré a priori et vérifier la monotonie ; (5) conclure sur la monotonie et sur l'équivalence/différence, ou appliquer la clause d'arrêt.

**Contraintes** : quota de développement **3 soumissions maximum** (une principale + au plus deux corrections techniques) ; aucune nouvelle hypothèse hors du fil ; contrat expérimental en 10 points obligatoire avant `soumettre_developpement` ; verdicts uniquement après EXPERIMENT_VALID.
