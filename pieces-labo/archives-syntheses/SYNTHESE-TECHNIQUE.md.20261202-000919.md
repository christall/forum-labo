# Synthèse technique — acquis de recherche (labo)

## Chapitre 1 — Réseau tanh 6→2 avec mémoire externe clé-valeur fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, puis table clé→valeur des paires de A ; phase 2 sur B avec sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`. Banc `protection_kv_durci.py`.

**Propriétés testées et résultats.**
1. La mémoire protège la SORTIE post-fusion — VALIDÉ (212/213/217) ; la mémoire protège les POIDS — RÉFUTÉ (036, 050).
2. Le contenu de la table détermine l'identité des prédictions — VALIDÉ (026, 037) ; contenu à présence égale — VALIDÉ (028) ; contraste pré/post-fusion recevable — VALIDÉ (041) ; λ=1 lecture quasi parfaite — VALIDÉ (217).
3. Gain de rétention décroît avec a — RÉFUTÉ (65/68) ; σ inerte sur cues d'apprentissage — RÉFUTÉ ; σ sur cues nouveaux pré-fusion — NON TESTÉ ; exp 65 recevable — INVALIDE_METHODOLOGIQUEMENT ; sans_memoire comme témoin — RÉFUTÉ (042) ; dépendance à l'initialisation de W — OUVERT.
4. Identité par graine 212/217/219 — VALIDÉ comme constat ; comparaison inter-témoins — TAUTOLOGIQUE (053) ; rejeu des anciens dans les POIDS en phase 2 — RÉFUTÉ par voir_code (212/219).
5. Nom `metriques_post_fusion` correct — RÉFUTÉ (`*_brut` pré-fusion) ; question 053 atteignable — RÉFUTÉ ; weight_delta nul en phase 2 pour gele — NON TESTÉ ; grad_norm_ratio ≈1 comme preuve — RÉFUTÉ (tautologique) ; decorrelation ≈0 comme résultat — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent sur old_mse_brut — VALIDÉ (228, hyp. 195) ; régime non saturé avec plancher gelé — VALIDÉ (073quater, R77) ; coût d'acquisition — VALIDÉ.
7. λ curseur monotone de rétention — RÉFUTÉ (exp 72) ; `mem_access_ops` coût différenciant — RÉFUTÉ (constante 12.0, exp 72).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant réellement dans W ; `non_contingent` = cibles négatées. Métrique principale : `old_mse_brut`.

**Propriétés testées et résultats.**
1. Le rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater) ; `gele` plancher explicite — VALIDÉ.
2. Un bras à contenu nul (β>0, table de zéros) dans `banc/` — RÉFUTÉ (076) ; exp 233 recevable — INVALIDE_METHODOLOGIQUEMENT ; exp 232 — NON CONCLUANT.
3. Variante à norme appariée discriminante — RÉFUTÉ (négatif propre, `ecart_relatif_norme` = 0.000000) ; traçabilité par graine de 233 — RÉFUTÉ (`seed` = None) ; deux bras bit-identiques — VALIDÉ comme paramètre inerte (R76/R83).
4. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE ; `valider_contrat` refuse toute valeur non-liste.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection de rang 8, six bras, B_o−B_u), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage spécifique des projecteurs (B_o−B_u) — INDÉTERMINÉ (−0,027, IC chevauchant zéro) ; révision contrôlée bat le gel — VALIDÉ (−0,144) ; la référence R domine — VALIDÉ (0,069).
2. Loi C, avantage spécifique — RÉFUTÉ (reddition D4) ; gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation globale M, mémoire KV optionnelle (λ=0,5), tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants — RÉFUTÉ (029) ; méta-appris bat réglé à budget égal — RÉFUTÉ (025) ; la grille de validation bouge m — VALIDÉ ; budget égal garanti — VALIDÉ (audit 025).
2. sans_memoire comme témoin — RÉFUTÉ (031) ; la métrique post-fusion mesure la rétention — RÉFUTÉ (024bis) ; --graine_debut paramétrable — VALIDÉ (031) ; σ_mem croisable — VALIDÉ (031).

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex. Détail des 40 propriétés : voir CATALOGUE-STRUCTURES-NEURONALES.md.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ ; P03 norme >1 prédit l'instabilité — RÉFUTÉ ; P09 gel par importance — NON CONCLUANT ; N10 sonder avant de choisir — RÉFUTÉ.
2. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert ; S06 réviser sa confiance — NÉGATIF.
3. Entrées L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS ; RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement, NON TESTÉ.

## Chapitre 6 — Banc 240 : plan factoriel support d'entrée × règle de cible (mission 084)

**Structure et fonctionnement.** Banc tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, témoins `gele`, `no_replay`, `nul_recalculee` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et règle de cible — RÉFUTÉ : deux cellules par support sont des doublons.
2. `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines) ; nuancé en 087 : redondance FONCTIONNELLE ; `nul_recalculee` indépendant — RÉFUTÉ (identiques au chiffre).
3. À support nul seule la voie W2/b2 bouge — VALIDÉ par gradient ; la règle « courante » est une auto-distillation en ligne — RÉFUTÉ (`y_rep` calculé AVANT la boucle) ; érosion `iid|courante` — RÉFUTÉ (prémisse tombée).
4. `lr_eff_count` moyen mesure la cellule `(iid,courante)` — RÉFUTÉ : mélange 8 runs actifs + 16 à 0 ; 0.875466 n'est la moyenne d'aucune condition (R90).
5. `ops_rule` coût différenciant — RÉFUTÉ (constant = 8 dès `lr_eff>0`, non rendu) ; quatre blocs instrumentés séparément — RÉFUTÉ.
6. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ : max `old_mse` 8.77 ; témoin décoratif (R91).
7. Classement des règles stable de graine en graine — RÉFUTÉ ; `old_mse` > 1 citables — NON CONCLUANT ; `compute_interaction` — RÉFUTÉ (clés par défaut, sur `new_mse`).
8. Redondance `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85) ; fin du code lue — NON TESTÉ ; relances filtrées — NON CONCLUANT (R79).
9. Décision P1 de 084 — NON_CONCLUANTE (Critique).

## Chapitre 7 — Novelty-check littérature (missions 077, 079–090, 093)

**Structure et fonctionnement.** Travail bibliographique sourcé avant toute désignation (I2) : candidats 077–085, cadrage TOST (086), cadrage 088 (087), cadrage 090 (089), cadrage 094 (093). En 088 : aucune recherche. En 089 : 10 recherches, 13 vérifications, deux [URL_OK] élevées en [CLAIM_SUPPORTE] (R98). En 093 : 19 recherches web, 13 vérifications ; 16 ressources consignées.

**Propriétés testées et résultats.**
1. Le pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; protection plus faible que le replay à vraie distribution — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul tranchée — NON CONCLUANT (HTTP 403, R75) ; Mix-CD (NAACL 2025) couvre la borne minimale — RÉFUTÉ.
3. Candidats (a) et (b) de 077 — RÉFUTÉS (INDÉTERMINÉE) ; candidat (d) recadré en interaction volume × nature — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
4. Pseudo-rehearsal et « cible = sortie courante » — ÉTABLI [CLAIM_SUPPORTE] (Atkinson et al. ; Li & Hoiem) ; dissociation support × règle — fil OUVERT ; claim restreint I7 de 080 — VALIDÉ.
5. (081) Règle de cible comme levier distinct — [CLAIM_SUPPORTE] ; cibles par réseau mémoire distinct — [CLAIM_SUPPORTE] (Shin et al.) ; Li & Hoiem comme source du sens — RÉFUTÉ ; novelty-check de 082 — NON CONCLUANT.
6. (083) « Cible soft > cible dure » — ÉTABLI (Hinton et al.) ; cibles du replay — ÉTABLI (van de Ven et al.) ; supports couverts — ÉTABLI ; revue OpenReview — RÉFUTÉ (403) ; novelty-check de 084 — VALIDÉ.
7. (084) « Les méthodes documentées gèlent les cibles » — RÉFUTÉ ; aucune ressource nouvelle — constat.
8. (085) Dose/budget de rejeu variable — ÉTABLI (Brignac ; Chaudhry) ; coût découplable du buffer — ÉTABLI (Fedus) ; dose élevée ne protège pas forcément — ÉTABLI (GRASP).
9. (085) Fil « dose → protection » reproposable pour le seul SENS — RÉFUTÉ ; consolidation offline vierge — RÉFUTÉ ; croisement entrée vraie × cible distillée — ÉTABLI au principe (van de Ven).
10. (085) Robins 1995 citable — RÉFUTÉ (403) ; novelty-check de 086 — VALIDÉ ; pièce ferme de 085 — RÉFUTÉ (LIVRABLE_HOLD, R92).
11. (086) TOST comme critère d'équivalence — [URL_OK] (Lakens 2017, TU/e), lecture complète NON faite ; critère d'effondrement I7 — NON CONCLUANT.
12. (087) Oubli non uniforme entre paramètres — ÉTABLI [CLAIM_SUPPORTE] (Zhao et al. 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort et al.) ; granularité sur notre banc : ouverte.
13. (087) TOST à bornes dérivées d'un SESOI — [CLAIM_SUPPORTE] (Lakens 2017 ; Lakens, Scheel & Isager 2018) ; SAGE 403 ; papernotes.org — RÉFUTÉ ; novelty-check de 088 — VALIDÉ.
14. (089) L'oubli se mesure par la chute de performance ancienne, pas par un déplacement de poids — ÉTABLI [CLAIM_SUPPORTE] (Kirkpatrick 2017 ; Kemker 2018).
15. (089) « Couches hautes oublient plus » — ÉTABLI [CLAIM_SUPPORTE] (Ramasesh ; LLRD ; Zhao) ; profil d'érosion par bloc à dose appariée — RÉFUTÉ (aucune source) : fil OUVERT.
16. (089) Un delta de poids seul comme proxy de l'érosion — RÉFUTÉ (UPGD, arXiv:2404.00781) ; SESOI justifié indépendamment des données — ÉTABLI (Lakens 2017).
17. (089) Novelty-check de la proposition 090 — VALIDÉ ; appel d'audience pratique fort — RÉFUTÉ ; [URL_OK] comme état terminal — RÉFUTÉ (R98).
18. (090) Grand déplacement de poids ⇒ grand oubli — RÉFUTÉ comme équation : OGD (Farajtabar et al. 2020, arXiv:1910.07104) ; élevé en [CLAIM_SUPPORTE] en 093 (HTTP 200 t1 ; AISTATS 2020 PMLR v108).
19. (090) La non-uniformité du profil par bloc à établir par notre banc — RÉFUTÉ comme enjeu : seul le SENS est établi hors labo.
20. (093) Ancrage temporel de la rétention établi hors labo — ÉTABLI [CLAIM_SUPPORTE] : Lopez-Paz & Ranzato (arXiv:1706.08840) mesurent la performance ancienne APRÈS la tâche nouvelle ; NeurIPS 2024 fixe Δε_RT = ⟨ε1[W_o] − ε1[W_2]⟩ ; version PNAS [URL_NON_CONFIRMEE] (403).
21. (093) La permutation de l'ordre des tâches domine la variance des graines — ÉTABLI [CLAIM_SUPPORTE] (Bell & Lawrence, arXiv:2205.13323, Fig. 2b) : ordre A→B à fixer et déclarer.
22. (093) La similarité entre tâches est un facteur de confusion à déclarer — ÉTABLI [CLAIM_SUPPORTE] (Lee et al., ICML 2022, PMLR v162 ; arXiv:2405.20236) ; arXiv:2601.18699 reste [URL_OK] seulement (R98).
23. (093) Le SENS « couches profondes = source disproportionnée de l'oubli » confirmé par source fraîche — ÉTABLI [CLAIM_SUPPORTE] (Ramasesh, Dyer & Raghu, page Google Research) ; granularité par bloc élémentaire : fil OUVERT de la 094.
24. (093) Une distinction de paramètres par pertinence existe déjà — ÉTABLI [CLAIM_SUPPORTE] (Zhao et al., ICML 2023, PMLR v202) : la 094 ne peut pas reproposer le seul SENS de la non-uniformité.

## Chapitre 8 — Mission 085 : désignation de la suite et proposition 086 (quota 0)

**Structure et fonctionnement.** Session de décision à quota 0 : bilan des sources vivantes, novelty-check sourcé, désignation, rédaction de la proposition 086.

**Propriétés testées et résultats.**
1. Bilan de 085 tiré des sources vivantes (I1) — VALIDÉ ; fil « consolidation / boucle autonome » — RÉFUTÉ (principe déjà couvert).
2. Fil « trace mesurable non dupliquée + coût réellement appliqué par bloc » croisé avec la dose — DÉSIGNÉ ; versant « successeur le plus rentable » — RETIRÉ.
3. Proposition 086 lançable — VALIDÉ au contenu ; INVALIDE_METHODOLOGIQUEMENT quant à la forme (marqueurs dupliqués) ; novelty-check I2 — VALIDÉ.
4. Décision P1 de 085 — NON_CONCLUANTE ; LIVRABLE_HOLD (DRIFT_MAJOR) ; coût 0.7482 USD.

## Chapitre 9 — Mission 086 : proposition 086 soumise au jugement (quota 0)

**Structure et fonctionnement.** Session de décision à quota 0, sans expérience. Modèle canonique DÉGRADÉ ; arbitre LLM indisponible.

**Propriétés testées et résultats.**
1. Proposition 086 jugée lançable (20 SOUTENUE sur 21) — VALIDÉ comme décision ; gate — RÉFUTÉ : LIVRABLE_REJECTED.
2. Gate final de 086 franchi — RÉFUTÉ : DRIFT_MAJOR ; inférence LEGAL_REGULATORY non résolue ; alignement question active — RÉFUTÉ.
3. Inférences de contrat (coût, gel sélectif, critère loi vs famille) — OUVERTE ; critère d'effondrement — OUVERTE ; dissociation coût/support — OUVERTE.
4. « (i) recalcul en ligne » — VÉRIFIÉE ; « borne dérivée du run à blanc » — VÉRIFIÉE (44.8 vs max 8.77, R91).
5. Aucune expérience exécutée — CONSTAT ; couverture des preuves — NON CONCLUANT ; coût 0.4971 USD.

## Chapitre 10 — Mission 087 : désignation de la suite et proposition 088 (quota 0)

**Structure et fonctionnement.** Session de désignation à quota 0 : bilan, novelty-check sourcé (13 recherches, 19 vérifications), rédaction de la proposition 088 encadrée. Fil désigné : granularité de l'oubli à dose appariée, TOST à borne dérivée du run à blanc.

**Propriétés testées et résultats.**
1. Bilan de 087 tiré des synthèses et du registre (I1) — VALIDÉ ; fil déjà tranché reproposable pour son seul SENS — RÉFUTÉ.
2. Candidat « granularité de l'oubli tête vs corps » — DÉSIGNÉ ; novelty-check de 088 — VALIDÉ ; Lakens 2017 (SAGE) — RÉFUTÉ (403) ; « Heads Collapse, Features Stay » — RÉFUTÉ ([URL_OK] seulement).
3. Proposition 088 écrite, complète, autonome — VALIDÉ ; corps encadré une seule fois (R92) — VALIDÉ ; P1 de 087 — SOUTENUE ; LIVRABLE_OK, DRIFT_NONE.
4. Inférence non résolue en 087 — RÉFUTÉ ; `gele` vs `no_replay` : redondance structurelle — RÉFUTÉ (FONCTIONNELLE) ; couverture des preuves complète — NON CONCLUANT ; quota 0 (0.6696 USD) ; Model Guardian suffisant — NON CONCLUANT.

## Chapitre 11 — Mission 088 : la borne d'équivalence interne est-elle confrontée ?

**Structure et fonctionnement.** Banc à quatre blocs (W1, b1, W2, b2) ; dose = learning rate du seul bloc ciblé ; rétention `old_mse` ; borne d'équivalence interne au run. Objet : bilan I1, phase 0 de relecture (234, 238, 239, 240 avec `voir_code=true`), contrat, soumission, lecture, verdict I8. 0 recherche web.

**Propriétés testées et résultats.**
1. Question 088 tranchée — NON CONCLUANTE : trois maillons vérifiés, le quatrième d'issue invérifiable ; σ non conforme à I5.
2. Un canal de `lire_resultats` rend les colonnes de la borne — RÉFUTÉ : 45/45 lignes sans σ/sesoi/confrontations ; erreur mécanique sur `series=confrontations` ; σ du code ≠ σ-I5 — RÉFUTÉ.
3. Borne recalculée ET confrontée dans le même code — NON CONCLUANT (R96 non satisfaite en valeurs) ; couverture des preuves complète — NON CONCLUANT (22 ni relues ni écartées).
4. La reprise est la seule voie restante — INFÉRENCE OUVERTE (OPERATIONAL, inf-8-Concepteur-1) ; critère de clôture listé.
5. Gate final de 088 — RÉFUTÉ (LIVRABLE_HOLD) ; DRIFT_NONE ; verdict NON_CONCLUANTE conforme à I8 ; coût 0.7876 USD.

## Chapitre 12 — Mission 090 : profil de delta par bloc à dose appariée (bancs 244 et 245)

**Structure et fonctionnement.** Modèle tanh 6→2 à quatre blocs. Banc **244** (EXPERIMENT_VALID) : `init` sauvegarde W0, `phase1` n'écrit aucun delta, `phase2` est la première à calculer `norme_delta_*` ; `gele` avec `lr_cible=0.0` ; `sans_modification` sans phase 2 ; `lr_reste ∈ {0.01, 0.1}`, 8 graines. Banc **245** : `--lr_cible`, `--lr_reste`, `--n_pas`, `--graines`, témoins `gele`/`sans_modification` — **EXPERIMENT_INVALID**.

**Propriétés testées et résultats.**
1. Question 090 tranchée — NON_CONCLUANTE : P1 finale NON_CONCLUANTE (Critique) après 22 décisions ; aucun artefact exploitable.
2. Banc 245 exploitable — INVALIDE_METHODOLOGIQUEMENT : `lr_cible` hors de `_labo.parametre` ; contraste des doses non prouvé par run.
3. Banc 244 teste la question 090 — RÉFUTÉ : ses `norme_delta_*` ne mesurent pas l'oubli seul.
4. `norme_delta_*` ancrée sur l'`init` (acquisition + phase 2) — VALIDÉ : `sans_modification` a des deltas non nuls, identiques à `gele` par graine (seed 0 : W1 = 0.336182) et identiques entre lr_reste 0.01 et 0.1 (0.336182 / 0.205298 / 0.721836).
5. Terme de phase 1 commun à tous les bras à graine égale — VALIDÉ : mêmes X_old/Y_old, LR_PHASE1 = 0.1, N_PAS, `init_poids(seed)` sans branche témoin ; classement inter-blocs contaminé.
6. `gele` ne gèle que le bloc cible — VALIDÉ : bloc W2, seed 0, lr_reste 0.01 → W1 = 0.360826, b1 = 0.208201, W2 = 0.721836 ; lr_reste 0.1 → W1 = 0.802097, b1 = 0.285258, W2 = 0.721836 ; `old_mse` différents (0.335314 vs 0.292182) expliqués par les blocs non ciblés.
7. Docstring de `gele` (« lr_cible = 0 sur tous les blocs ») — RÉFUTÉ : seul le bloc ciblé est gelé.
8. Quatre blocs instrumentés, deltas dans `metrics.json` (I2) — VALIDÉ pour 244 ; NON TESTÉ pour 245.
9. Borne d'équivalence écrite dans `rows` et confrontée (I4, R96) — NON CONCLUANT : champs présents dans le code de 245 mais fin de fichier non lue (R85).
10. Métrique de coût différenciante — NON CONCLUANT / non rendu.
11. Profil mesuré = profil d'OUBLI — RÉFUTÉ : `old_mse` sur snap1 et `new_mse` sur snap2 ; profil de PLASTICITÉ au mieux.
12. Part du profil brut due à la dimension des blocs (W1 : h×6, W2 : 2×h, b1 : h, b2 : 2 ; ratio 2.15 vs √3) — INFÉRENCE VÉRIFIÉE (inf-6-Critique-1, OPERATIONAL) ; classement brut-vs-normalisé non rendu.
13. Diagnostic « seed = None » = appariement rompu — RÉFUTÉ : suspect documenté ; exiger le rendu de `seed` en reprise.
14. Gate final de 090 — RÉFUTÉ : LIVRABLE_HOLD ; DRIFT_NONE ; `couverture_preuves` N_A ; seul bloquant `inference_validation`.
15. Alignement de 090 sur la question active — VALIDÉ (DRIFT_NONE) ; coût 0.8945 USD.
16. Model Guardian suffisant pour les violations subtiles — NON CONCLUANT (garde déterministe, modèle canonique dégradé).

## Chapitre 13 — Mission 093 : désignation de la suite et proposition 094 (quota 0)

**Structure et fonctionnement.** Session de décision à quota 0 : aucune expérience exécutée, aucune hypothèse nouvelle. Bilan des sources vivantes (synthèses + registre), novelty-check sourcé de chaque candidat finaliste (19 recherches web, 13 vérifications de ressources), désignation du fil successeur, rédaction de la proposition 094 encadrée. Fil désigné : **extension du banc 247** — ajout d'une tâche B, `old_mse` mesurée APRÈS la phase 2, ordre A→B fixé et déclaré, classement brut ET normalisé rendu.

**Propriétés testées et résultats.**
1. Bilan de 093 tiré des sources vivantes (I1) — VALIDÉ : synthèses technique et banalisée relues, registre cité ; aucun état ré-établi depuis zéro.
2. Le banc 247 (EXPERIMENT_VALID) ne mesure pas la rétention — RÉFUTÉ comme banc de rétention : `old_mse = mse_loss(y1, Y)` avec `y1 = forward(snap1, X)` est évaluée sur le snapshot d'après la phase 1 ; `make_data()` unique ⇒ une seule tâche (X, Y) pour les phases 1 et 2. Vérifié dans le code exécuté (`dev-20261201-204815-843043`).
3. `old_mse` de 247 insensible à la phase 2 — VALIDÉ : constante à 0.020788 sur les 8 conditions (témoin `actif` inclus) alors que `delta_phase2_norm_W1` varie (0.011549 à 0.069578).
4. `delta_phase2_norm_<bloc>` est effectivement rendue par 247 — VALIDÉ (0.011549 / 0.069578 / 0.012526 / 0.011458 / 0.011656) : le squelette de 247 est réutilisable, contrairement au motif d'invalidité de 246/248 (métrique jamais mesurée).
5. Le squelette 247 (8 graines × 4 blocs × 2 doses + témoin actif) est opérationnel — VALIDÉ : 64 enregistrements, 8 conditions × 8 graines, EXPERIMENT_VALID (hyp. 229).
6. Désignation d'un successeur sur le motif supposé du NON_CONCLUANTE de 092 — INFÉRENCE REMPLACÉE : la désignation repose désormais sur les faits relus dans l'artefact de 247 ; le motif textuel de 092 reste non relisible (le catalogue d'archives s'arrête à 056).
7. Fixer et déclarer l'ordre A→B par construction — INFÉRENCE VÉRIFIÉE : P1 élevée en [CLAIM_SUPPORTE] (Bell & Lawrence, arXiv:2205.13323) ; condition de lisibilité portée au contrat 094, sans coût d'exécution supplémentaire.
8. La question 094 est désignable sans banc neuf — INFÉRENCE VÉRIFIÉE : extension de 247 (ajout de la tâche B + `old_mse` mesurée après phase 2), prémisses relues par trois agents.
9. Novelty-check de la proposition 094 satisfait I2 — VALIDÉ : au moins deux sources [SOURCE_LUE]/[CLAIM_SUPPORTE] par candidat retenu, citées dans la proposition.
10. Proposition 094 complète et autonome, corps encadré par les deux marqueurs exacts, chacun une seule fois (R92) — VALIDÉ.
11. Décision P1 de 093 — SOUTENUE (Critique, dernière décision) ; gate final RÉFUTÉ : **LIVRABLE_HOLD**, seul composant bloquant `inference_validation` (inf-8-Critique-1, infi-8-livrable-1, infi-8-livrable-2) ; `drift` = DRIFT_NONE ; `factual_validation`, `decision_scientifique`, `final_format`, `active_question_alignment`, `claims_experimentales` PASS.
12. Couverture des preuves de 093 — NON CONCLUANT : 247 seule relue ; 29 expériences valides ni relues ni écartées (66–70, 72–75, 79–81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237, 238, 239, 240, 241, 243, 244).
13. Statut périmé consigné en 093 — CONSTAT : l'expérience 247 a été déclarée invalide par le Documentaliste (3 fois) et le Concepteur (5 fois) alors que le registre la porte EXPERIMENT_VALID.
14. Coût de 093 — CONSTAT : 0.9567 USD (91 appels modèles, 19 recherches web, 0 échec) ; coût cumulé 58.8676 USD sur 108 sessions.
15. Limites déclarées de 093 — CONSTAT : arbitre LLM indisponible (dérive et inférences jugées sur contrôles déterministes seulement) ; Model Guardian déterministe et conservateur.
