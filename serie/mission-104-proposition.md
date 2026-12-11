# Mission 104 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**MODÈLE CANONIQUE DE LA MISSION**

**Question exacte** : Le design dose appariée sur les quatre blocs (W1, b1, W2, b2), rejoué sous un contrat où chaque métrique de décision est rendue comme colonne par graine, produit-il un effet non monotone sur la rétention (old_mse) conforme à la prédiction théorique, avec appariement prouvé par colonne avant tout test ?

**Invariants** :
I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md ; `inventaire_experiences`. Acquis citables : 252/253/254 EXPERIMENT_INVALID pour motifs contractuels (métrique déclarée non rendue, mauvais ancrage, témoin non exécuté) ; question 099 NON_TESTÉE mécaniquement.
I2. CONTRAT D'EXÉCUTION : (a) `decrire_experience` AVANT tout usage d'un script de `banc/` — ne jamais supposer un paramètre ou une métrique depuis son nom ; (b) dose appariée sur les quatre blocs, delta mesuré APRÈS la dose et AVANT l'érosion (R99) ; (c) la colonne `ecart_appariement_relatif` est ÉCRITE dans metrics.json PAR GRAINE ET PAR PAIRE de blocs, seuil chiffré 1e-3 déclaré dans le contrat, confrontée au seuil AVANT tout TOST ; si elle est absente du run : INVALIDE_METHODOLOGIQUEMENT (motif déjà identifié, famille 252-254 : déclarée ≠ rendue, R101) ; (d) toute métrique de décision est une colonne nommée du run (R100) ; (e) témoins fonctionnellement distincts, pas de doublon mécanique (leçon gele/no_replay, R95).
I3. NOVELTY-CHECK hérité : prédiction non monotone = arXiv:2601.16880 [URL_OK] — à élever en [SOURCE_LUE] avant tout usage prédictif (R98) ; arXiv:2601.18699 et arXiv:2209.04836 [CLAIM_SUPPORTE]. La 104 teste coût, conditions et granularité, jamais le seul sens de l'effet.
I4. CLAUSE DE CLÔTURE BORNÉE : si la 104 rend INVALIDE pour un motif contractuel DÉJÀ identifié en 252-254 (métrique attestée absente, mauvais ancrage, témoin non exécuté), l'axe est clos et le candidat 2 devient successeur, avec novelty-check AVANT désignation. Un motif contractuel NOUVEAU relance le cycle.
I5. Verdict sur la ligne P1 au format exact ; seul EXPERIMENT_VALID est citable comme fait scientifique ; toute métrique citée mentionne le dossier `experiences_labo/...`, le SHA256 du manifeste et sa validité.

**Hors périmètre** : dépenses externes, invitation d'agents, pivot hors axe rétention/coût, nouvelle direction sans `proposer_hypothese`.

**Ce que vous avez à faire** : 1) bilan I1 (lire les synthèses vivantes, ne pas ré-établir l'état) ; 2) enregistrer l'hypothèse via `proposer_hypothese` ; 3) `decrire_experience` sur le script choisi ; 4) soumettre le banc ; 5) relecture par graine dans cet ordre : `ecart_appariement_relatif` vs 1e-3, puis TOST, puis old_mse/new_mse par bloc ; 6) verdict P1.

**Contraintes** : quota de développement : deux soumissions de développement au maximum pour cette session (la seconde uniquement en cas d'échec technique, pas de résultat non concluant). Aucune dépense externe. Aucune nouvelle hypothèse après l'enregistrement initial.
