# Mission 122 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Après une dose de perturbation sur W1 (tanh 6→2, sonde softmax réentraînée sur h dosé), la récupération partielle (≈28 % ; 4–65 % par graine) est-elle bornée par (a) destruction d'information dans h, (b) capacité de la sonde de relecture, ou (c) budget d'optimisation de la recalibration — et le contraste de capacité de sonde sépare-t-il (a) de (b) ?

**Invariants** :
I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro. Acquis : 273 (VALID) — ré-entraînement COMPLET ⇒ récupération 4–65 % par graine (g0 ≈4 %, g2 ≈65 %) ; `delta_norm_abs` 0.671–0.757 ne prédit PAS la récupération. 272 (VALID) clôt W2/b2 ; 269/267 invalides.
I2. NOVELTY-CHECK. Sources citables : arXiv:2501.13453 [CLAIM_SUPPORTE, extraits relus par deux agents] — l'oubli « spurious » relève de l'alignement et se récupère par ré-entraînement limité de la tête ; notre régime W1 contredit ce pronostic. aclanthology.org/2021.blackboxnlp-1.29 [URL_OK, source primaire ancrée, non lue intégralement] — le résultat de sonde dépend de la couche et du protocole, mais ne porte PAS le claim de sous-estimation. Synthèse emergentmind/Forgetting Probe [CLAIM_SUPPORTE, SECONDAIRE] — porte ce claim ; à traiter comme MOTIVATION, jamais comme fait primaire. Reste OUVERT et non traité par ces sources : le triplet (destruction × capacité × budget) sur notre banc, et le budget de recalibration.
I3. DISCRIMINATION À TROIS VOIES. Manipulées : `--capacite_sonde {lineaire, mlp8, mlp32}` (sans ce contraste, (a) et (b) sont indistinguables par construction) ; `--n_iter_sonde {400, 2000}` avec témoin de plateau. Contrôlées : même h dosé, même split, même graine par cellule, même dose (f=0.25). MÉTRIQUE OBLIGATOIRE : `cos_delta_poids_pre` par graine (exposition de la direction de dose) — sans elle, les trois voies restent confondues avec la direction. Récupération rendue PAR GRAINE (R122).
I4. DÉCISION P1 sur sa propre ligne, format exact « DECISION P1 : <SOUTENUE|REFUTEE|NON_CONCLUANTE|NON_TESTEE|INVALIDE_METHODOLOGIQUEMENT> — justification ».

**Hors périmètre** : nouveau banc hors tanh 6→2 ; réouverture du collapse W2/b2 (clos par 272) ; hypothèse non falsifiable ; dépenses externes.

**Ce que vous avez à faire** :
1. Lire les synthèses vivantes et l'inventaire (I1).
2. Étape 0 — VIABILITÉ (clause d'arrêt R116) : relire le code de 273 au-delà de la fenêtre 8000/15157 (R125) et vérifier si le témoin c est recopié ou recalculé ; s'il est décoratif, le recalculer. Si la viabilité échoue, clore NON_CONCLUANT documenté, sans chaîne.
3. Enregistrer UNE hypothèse falsifiable via `proposer_hypothese` AVANT tout développement.
4. Construire le banc : h dosé (W1, f=0.25), sonde 3 capacités × 2 budgets, ≥5 graines, contraste de capacité sur le MÊME h.
5. Rendre par graine : `fraction_recuperee`, `ll_plateau`, `n_iter_atteint`, `cos_delta_poids_pre`. Métriques décisives sous ~8000 caractères (R125).
6. Contrat 10 points AVANT `soumettre_developpement` ; verdicts `[EXPÉRIENCE VALIDÉE/INVALIDE]`.

**Contraintes** : Quota de développement : 3 soumissions maximum pour cette session (le nombre réel est affiché par l'outil) ; 1 correction technique au plus. Témoins obligatoires (paramètre + valeur mécanique) : `capacite_sonde=lineaire` (référence) ; `n_iter_sonde=400` (référence) ; plateau de ll comme témoin de convergence. Critères par graine obligatoires (R122) ; stratifier sur `cos_delta_poids_pre` ou augmenter les graines (dispersion 16×). Clause d'arrêt de chaîne R116 dès l'étape 0. Un seul banc nouveau.
