# Synthèse technique — acquis de recherche (labo)

## Chapitre 1 — Réseau tanh 6→2 avec mémoire externe clé-valeur fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, puis table clé→valeur des paires de A ; phase 2 sur B avec sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`. Banc `protection_kv_durci.py`.

**Propriétés testées et résultats.**
1. La mémoire protège la SORTIE post-fusion — VALIDÉ (212/213/217) ; la mémoire protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu de la table → identité des prédictions — VALIDÉ (026, 037) ; contenu à présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 lecture quasi parfaite — VALIDÉ (217).
3. Gain de rétention décroît avec a — RÉFUTÉ (65/68) ; σ inerte sur cues d'apprentissage — RÉFUTÉ ; exp 65 recevable — INVALIDE_METHODOLOGIQUEMENT ; sans_memoire comme témoin — RÉFUTÉ (042) ; dépendance à l'init de W — OUVERT.
4. Identité par graine 212/217/219 — VALIDÉ comme constat ; comparaison inter-témoins — TAUTOLOGIQUE (053) ; rejeu des anciens dans les POIDS en phase 2 — RÉFUTÉ par voir_code.
5. `metriques_post_fusion` correct — RÉFUTÉ (`*_brut` pré-fusion) ; grad_norm_ratio ≈1 comme preuve — RÉFUTÉ (tautologique) ; decorrelation ≈0 — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent sur old_mse_brut — VALIDÉ (228, hyp. 195) ; régime non saturé — VALIDÉ (073quater, R77).
7. λ curseur monotone — RÉFUTÉ (exp 72) ; `mem_access_ops` coût différenciant — RÉFUTÉ (constante 12.0).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant réellement dans W. Métrique principale : `old_mse_brut`.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Bras à contenu nul (β>0) dans `banc/` — RÉFUTÉ (076) ; exp 233 recevable — INVALIDE_METHODOLOGIQUEMENT ; exp 232 — NON CONCLUANT.
3. Variante à norme appariée discriminante — RÉFUTÉ (négatif propre, `ecart_relatif_norme` = 0.000000) ; traçabilité par graine de 233 — RÉFUTÉ (`seed` = None).
4. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE refusé par `valider_contrat`.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection de rang 8, six bras, B_o−B_u), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage spécifique des projecteurs — INDÉTERMINÉ (−0,027, IC chevauchant zéro) ; révision contrôlée bat le gel — VALIDÉ (−0,144) ; référence R domine — VALIDÉ (0,069).
2. Loi C, avantage spécifique — RÉFUTÉ (reddition D4) ; gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation globale M, mémoire KV optionnelle (λ=0,5), tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants — RÉFUTÉ (029) ; méta-appris bat réglé à budget égal — RÉFUTÉ (025) ; la grille de validation bouge m — VALIDÉ ; budget égal garanti — VALIDÉ.
2. sans_memoire comme témoin — RÉFUTÉ (031) ; la métrique post-fusion mesure la rétention — RÉFUTÉ (024bis) ; --graine_debut paramétrable — VALIDÉ ; σ_mem croisable — VALIDÉ.

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex. Détail des 40 propriétés : voir CATALOGUE-STRUCTURES-NEURONALES.md.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ ; P03 norme >1 prédit l'instabilité — RÉFUTÉ ; P09 gel par importance — NON CONCLUANT ; N10 sonder avant de choisir — RÉFUTÉ.
2. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert ; S06 réviser sa confiance — NÉGATIF.
3. Entrées L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS ; RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement.

## Chapitre 6 — Banc 240 : plan factoriel support × règle de cible (mission 084)

**Structure et fonctionnement.** Banc tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, témoins `gele`, `no_replay`, `nul_recalculee` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et règle de cible — RÉFUTÉ : deux cellules par support sont des doublons.
2. `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines) ; nuancé en 087 : redondance FONCTIONNELLE ; `nul_recalculee` indépendant — RÉFUTÉ.
3. À support nul seule la voie W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation en ligne — RÉFUTÉ (`y_rep` calculé AVANT la boucle) ; érosion `iid|courante` — RÉFUTÉ.
4. `lr_eff_count` moyen mesure `(iid,courante)` — RÉFUTÉ : mélange 8 runs actifs + 16 à 0 ; 0.875466 n'est la moyenne d'aucune condition (R90).
5. `ops_rule` coût différenciant — RÉFUTÉ (constant = 8 dès `lr_eff>0`, non rendu) ; quatre blocs instrumentés séparément — RÉFUTÉ.
6. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ : max `old_mse` 8.77 ; témoin décoratif (R91).
7. Classement des règles stable entre graines — RÉFUTÉ ; `compute_interaction` — RÉFUTÉ (clés par défaut, sur `new_mse`).
8. Redondance `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85).
9. Décision P1 de 084 — NON_CONCLUANTE (Critique).

## Chapitre 7 — Novelty-check littérature (missions 077–093, 096)

**Structure et fonctionnement.** Travail bibliographique sourcé avant toute désignation (I2) : candidats 077–085, cadrage 086–094. En 089 : 10 recherches, 13 vérifications, deux [URL_OK] élevées en [CLAIM_SUPPORTE] (R98). En 093 : 19 recherches, 13 vérifications. En 096 : aucune recherche web, aucune ressource proposée.

**Propriétés testées et résultats.**
1. Le pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; protection plus faible que le replay à vraie distribution — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul tranchée — NON CONCLUANT (HTTP 403, R75) ; Mix-CD (NAACL 2025) couvre la borne minimale — RÉFUTÉ.
3. Candidats (a) et (b) de 077 — RÉFUTÉS ; candidat (d) recadré en interaction volume × nature — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
4. Pseudo-rehearsal et « cible = sortie courante » — ÉTABLI [CLAIM_SUPPORTE] (Atkinson et al. ; Li & Hoiem) ; dissociation support × règle — fil OUVERT.
5. (081) Règle de cible comme levier distinct — [CLAIM_SUPPORTE] ; cibles par réseau mémoire distinct — [CLAIM_SUPPORTE] (Shin et al.) ; Li & Hoiem comme source du sens — RÉFUTÉ.
6. (083) « Cible soft > cible dure » — ÉTABLI (Hinton et al.) ; cibles du replay — ÉTABLI (van de Ven et al.) ; revue OpenReview — RÉFUTÉ (403).
7. (084) « Les méthodes documentées gèlent les cibles » — RÉFUTÉ.
8. (085) Dose/budget de rejeu variable — ÉTABLI (Brignac ; Chaudhry) ; coût découplable du buffer — ÉTABLI (Fedus) ; dose élevée ne protège pas forcément — ÉTABLI (GRASP).
9. (085) Fil « dose → protection » reproposable pour le seul SENS — RÉFUTÉ ; consolidation offline vierge — RÉFUTÉ ; entrée vraie × cible distillée — ÉTABLI au principe (van de Ven).
10. (085) Robins 1995 citable — RÉFUTÉ (403) ; pièce ferme de 085 — RÉFUTÉ (LIVRABLE_HOLD, R92).
11. (086) TOST comme critère d'équivalence — [URL_OK] (Lakens 2017), lecture complète NON faite.
12. (087) Oubli non uniforme entre paramètres — ÉTABLI [CLAIM_SUPPORTE] (Zhao et al. 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort et al.) ; granularité sur notre banc : ouverte.
13. (087) TOST à bornes dérivées d'un SESOI — [CLAIM_SUPPORTE] (Lakens 2017 ; Lakens, Scheel & Isager 2018) ; SAGE 403.
14. (089) L'oubli se mesure par la chute de performance ancienne, pas par un déplacement de poids — ÉTABLI [CLAIM_SUPPORTE] (Kirkpatrick 2017 ; Kemker 2018).
15. (089) « Couches hautes oublient plus » — ÉTABLI [CLAIM_SUPPORTE] (Ramasesh ; LLRD ; Zhao) ; profil d'érosion par bloc à dose appariée — RÉFUTÉ (aucune source) : fil OUVERT.
16. (089) Un delta de poids seul comme proxy de l'érosion — RÉFUTÉ (UPGD, arXiv:2404.00781) ; SESOI justifié indépendamment des données — ÉTABLI (Lakens 2017).
17. (089) [URL_OK] comme état terminal — RÉFUTÉ (R98).
18. (090) Grand déplacement de poids ⇒ grand oubli — RÉFUTÉ comme équation : OGD (Farajtabar et al. 2020, arXiv:1910.07104) ; élevé en [CLAIM_SUPPORTE] en 093.
19. (090) La non-uniformité du profil par bloc à établir par notre banc — RÉFUTÉ comme enjeu : seul le SENS est établi hors labo.
20. (093) Ancrage temporel de la rétention — ÉTABLI [CLAIM_SUPPORTE] (Lopez-Paz & Ranzato, arXiv:1706.08840 ; NeurIPS 2024 : Δε_RT).
21. (093) La permutation de l'ordre des tâches domine la variance des graines — ÉTABLI [CLAIM_SUPPORTE] (Bell & Lawrence, arXiv:2205.13323).
22. (093) La similarité entre tâches est un facteur de confusion à déclarer — ÉTABLI [CLAIM_SUPPORTE] (Lee et al., PMLR v162 ; arXiv:2405.20236).
23. (093) SENS « couches profondes = source disproportionnée de l'oubli » — ÉTABLI [CLAIM_SUPPORTE] (Ramasesh, Dyer & Raghu) ; granularité par bloc : OUVERT.
24. (093) Une distinction de paramètres par pertinence existe déjà — ÉTABLI [CLAIM_SUPPORTE] (Zhao et al., PMLR v202).
25. (096) Aucune ressource nouvelle proposée ni vérifiée — CONSTAT : session d'exécution, sans novelty-check.

## Chapitre 8 — Mission 085 : désignation de la suite et proposition 086 (quota 0)

**Structure et fonctionnement.** Session de décision à quota 0 : bilan des sources vivantes, novelty-check sourcé, désignation, rédaction de la proposition 086.

**Propriétés testées et résultats.**
1. Bilan de 085 tiré des sources vivantes (I1) — VALIDÉ ; fil « consolidation / boucle autonome » — RÉFUTÉ.
2. Fil « trace mesurable non dupliquée + coût réellement appliqué par bloc » croisé avec la dose — DÉSIGNÉ ; versant « successeur le plus rentable » — RETIRÉ.
3. Proposition 086 lançable — VALIDÉ au contenu ; INVALIDE_METHODOLOGIQUEMENT quant à la forme (marqueurs dupliqués) ; novelty-check I2 — VALIDÉ.
4. Décision P1 de 085 — NON_CONCLUANTE ; LIVRABLE_HOLD (DRIFT_MAJOR) ; coût 0.7482 USD.

## Chapitre 9 — Mission 086 : proposition 086 soumise au jugement (quota 0)

**Structure et fonctionnement.** Session de décision à quota 0, sans expérience. Modèle canonique DÉGRADÉ ; arbitre LLM indisponible.

**Propriétés testées et résultats.**
1. Proposition 086 jugée lançable (20 SOUTENUE sur 21) — VALIDÉ comme décision ; gate — RÉFUTÉ : LIVRABLE_REJECTED.
2. Gate final de 086 franchi — RÉFUTÉ : DRIFT_MAJOR ; inférence LEGAL_REGULATORY non résolue ; alignement question active — RÉFUTÉ.
3. Inférences de contrat (coût, gel sélectif, critère loi vs famille) — OUVERTE ; critère d'effondrement — OUVERTE.
4. « (i) recalcul en ligne » — VÉRIFIÉE ; « borne dérivée du run à blanc » — VÉRIFIÉE (44.8 vs max 8.77, R91).
5. Aucune expérience exécutée — CONSTAT ; coût 0.4971 USD.

## Chapitre 10 — Mission 087 : désignation de la suite et proposition 088 (quota 0)

**Structure et fonctionnement.** Session de désignation à quota 0 : bilan, novelty-check sourcé (13 recherches, 19 vérifications), rédaction de la proposition 088 encadrée. Fil désigné : granularité de l'oubli à dose appariée, TOST à borne dérivée du run à blanc.

**Propriétés testées et résultats.**
1. Bilan de 087 tiré des synthèses et du registre (I1) — VALIDÉ ; fil déjà tranché reproposable pour son seul SENS — RÉFUTÉ.
2. Candidat « granularité de l'oubli tête vs corps » — DÉSIGNÉ ; novelty-check de 088 — VALIDÉ ; Lakens 2017 (SAGE) — RÉFUTÉ (403).
3. Proposition 088 écrite, complète, autonome — VALIDÉ ; corps encadré une seule fois (R92) — VALIDÉ ; P1 de 087 — SOUTENUE ; LIVRABLE_OK, DRIFT_NONE.
4. `gele` vs `no_replay` : redondance structurelle — RÉFUTÉ (FONCTIONNELLE) ; couverture des preuves complète — NON CONCLUANT ; quota 0 (0.6696 USD).

## Chapitre 11 — Mission 088 : la borne d'équivalence interne est-elle confrontée ?

**Structure et fonctionnement.** Banc à quatre blocs (W1, b1, W2, b2) ; dose = learning rate du seul bloc ciblé ; rétention `old_mse` ; borne d'équivalence interne au run. Objet : bilan I1, phase 0 de relecture (234, 238, 239, 240 avec `voir_code=true`), contrat, soumission, lecture, verdict I8. 0 recherche web.

**Propriétés testées et résultats.**
1. Question 088 tranchée — NON CONCLUANTE : trois maillons vérifiés, le quatrième d'issue invérifiable ; σ non conforme à I5.
2. Un canal de `lire_resultats` rend les colonnes de la borne — RÉFUTÉ : 45/45 lignes sans σ/sesoi/confrontations ; erreur mécanique sur `series=confrontations` ; σ du code ≠ σ-I5.
3. Borne recalculée ET confrontée dans le même code — NON CONCLUANT (R96 non satisfaite en valeurs) ; couverture des preuves complète — NON CONCLUANT (22 ni relues ni écartées).
4. La reprise est la seule voie restante — INFÉRENCE OUVERTE (OPERATIONAL, inf-8-Concepteur-1) ; critère de clôture listé.
5. Gate final de 088 — RÉFUTÉ (LIVRABLE_HOLD) ; DRIFT_NONE ; coût 0.7876 USD.

## Chapitre 12 — Mission 090 : profil de delta par bloc à dose appariée (bancs 244 et 245)

**Structure et fonctionnement.** Modèle tanh 6→2 à quatre blocs. Banc **244** (EXPERIMENT_VALID) : `init` sauvegarde W0, `phase1` n'écrit aucun delta, `phase2` est la première à calculer `norme_delta_*` ; `gele` avec `lr_cible=0.0` ; `sans_modification` sans phase 2 ; `lr_reste ∈ {0.01, 0.1}`, 8 graines. Banc **245** : `--lr_cible`, `--lr_reste`, `--n_pas`, `--graines`, témoins `gele`/`sans_modification` — **EXPERIMENT_INVALID**.

**Propriétés testées et résultats.**
1. Question 090 tranchée — NON_CONCLUANTE : P1 finale NON_CONCLUANTE (Critique) après 22 décisions ; aucun artefact exploitable.
2. Banc 245 exploitable — INVALIDE_METHODOLOGIQUEMENT : `lr_cible` hors de `_labo.parametre` ; contraste des doses non prouvé par run.
3. Banc 244 teste la question 090 — RÉFUTÉ : ses `norme_delta_*` ne mesurent pas l'oubli seul.
4. `norme_delta_*` ancrée sur l'`init` — VALIDÉ : `sans_modification` a des deltas non nuls, identiques à `gele` par graine (seed 0 : W1 = 0.336182) et identiques entre lr_reste 0.01 et 0.1 (0.336182 / 0.205298 / 0.721836).
5. Terme de phase 1 commun à tous les bras à graine égale — VALIDÉ : classement inter-blocs contaminé.
6. `gele` ne gèle que le bloc cible — VALIDÉ : bloc W2, seed 0 → W1 = 0.360826 puis 0.802097, b1 = 0.208201 puis 0.285258, W2 = 0.721836 aux deux lr_reste.
7. Docstring de `gele` (« lr_cible = 0 sur tous les blocs ») — RÉFUTÉ : seul le bloc ciblé est gelé.
8. Quatre blocs instrumentés, deltas dans `metrics.json` (I2) — VALIDÉ pour 244 ; NON TESTÉ pour 245.
9. Borne d'équivalence écrite dans `rows` et confrontée (I4, R96) — NON CONCLUANT : champs présents dans le code de 245 mais fin de fichier non lue (R85).
10. Métrique de coût différenciante — NON CONCLUANT / non rendu.
11. Profil mesuré = profil d'OUBLI — RÉFUTÉ : `old_mse` sur snap1 et `new_mse` sur snap2 ; profil de PLASTICITÉ au mieux.
12. Part du profil brut due à la dimension des blocs (ratio 2.15 vs √3) — INFÉRENCE VÉRIFIÉE (inf-6-Critique-1) ; classement brut-vs-normalisé non rendu.
13. Diagnostic « seed = None » = appariement rompu — RÉFUTÉ : suspect documenté ; exiger le rendu de `seed` en reprise.
14. Gate final de 090 — RÉFUTÉ : LIVRABLE_HOLD ; DRIFT_NONE ; seul bloquant `inference_validation`.
15. Alignement de 090 sur la question active — VALIDÉ (DRIFT_NONE) ; coût 0.8945 USD.
16. Model Guardian suffisant pour les violations subtiles — NON CONCLUANT.

## Chapitre 13 — Mission 093 : désignation de la suite et proposition 094 (quota 0)

**Structure et fonctionnement.** Session de décision à quota 0 : aucune expérience, aucune hypothèse nouvelle. Bilan des sources vivantes, novelty-check sourcé (19 recherches, 13 vérifications), désignation du fil successeur, rédaction de la proposition 094 encadrée. Fil désigné : **extension du banc 247** — ajout d'une tâche B, `old_mse` mesurée APRÈS la phase 2, ordre A→B fixé et déclaré, classement brut ET normalisé rendu.

**Propriétés testées et résultats.**
1. Bilan de 093 tiré des sources vivantes (I1) — VALIDÉ.
2. Le banc 247 (EXPERIMENT_VALID) ne mesure pas la rétention — RÉFUTÉ : `old_mse = mse_loss(y1, Y)` avec `y1 = forward(snap1, X)` est évaluée sur le snapshot d'après la phase 1 ; `make_data()` unique ⇒ une seule tâche pour les phases 1 et 2.
3. `old_mse` de 247 insensible à la phase 2 — VALIDÉ : constante à 0.020788 sur les 8 conditions alors que `delta_phase2_norm_W1` varie (0.011549 à 0.069578).
4. `delta_phase2_norm_<bloc>` effectivement rendue par 247 — VALIDÉ : squelette réutilisable, contrairement au motif d'invalidité de 246/248.
5. Le squelette 247 (8 graines × 4 blocs × 2 doses + témoin actif) est opérationnel — VALIDÉ : 64 enregistrements, EXPERIMENT_VALID (hyp. 229).
6. Désignation d'un successeur sur le motif supposé du NON_CONCLUANTE de 092 — INFÉRENCE REMPLACÉE : la désignation repose sur les faits relus dans l'artefact de 247.
7. Fixer et déclarer l'ordre A→B par construction — INFÉRENCE VÉRIFIÉE (Bell & Lawrence, arXiv:2205.13323).
8. La question 094 est désignable sans banc neuf — INFÉRENCE VÉRIFIÉE : extension de 247, prémisses relues par trois agents.
9. Novelty-check de la proposition 094 satisfait I2 — VALIDÉ.
10. Proposition 094 complète et autonome, corps encadré une seule fois (R92) — VALIDÉ.
11. Décision P1 de 093 — SOUTENUE (Critique) ; gate final RÉFUTÉ : **LIVRABLE_HOLD**, seul bloquant `inference_validation` ; `drift` = DRIFT_NONE.
12. Couverture des preuves de 093 — NON CONCLUANT : 247 seule relue ; 29 expériences valides ni relues ni écartées.
13. Statut périmé consigné en 093 — CONSTAT : 247 déclarée invalide 8 fois alors que le registre la porte EXPERIMENT_VALID.
14. Coût de 093 — CONSTAT : 0.9567 USD (91 appels modèles, 19 recherches web, 0 échec).
15. Limites déclarées de 093 — CONSTAT : arbitre LLM indisponible ; Model Guardian déterministe et conservateur.

## Chapitre 14 — Mission 096 : classement d'érosion par bloc sur graines étendues, brut et normalisé (banc 250)

**Structure et fonctionnement.** Modèle tanh 6→2 à quatre blocs (W1, b1, W2, b2). Banc **250** (EXPERIMENT_VALID, `dev-20261201-232937-316137`, manifeste SHA256 `37e4c1a8552d2cdf0e403da4f6290bd2b11933d4f047462a4e8487cbd3eb586d`) : 20 graines, 16 conditions = 4 blocs ciblés × 2 doses (`lr_cible` ∈ {0.0, 0.1}) + témoins `gele` et `sans_phase2`, soit 320 enregistrements. `lr_cible` = 0.1 = bras actif `main` ; 0.0 = bras `gele`. Appariement par état initial : `old_mse_fin_phase1` = 0.019339 identique sur les 16 conditions. Métriques par condition : `erosion`, `delta_phase2_norm_<bloc>`. La session relit 249 (état, non ré-établi, I1) et exécute 250 ; aucune recherche web, aucune ressource proposée. Modèle canonique DÉGRADÉ (3 acteurs bruités retirés) ; arbitre LLM indisponible (repli déterministe).

**Propriétés testées et résultats.**
1. L'expérience 250 est recevable — VALIDÉ : EXPERIMENT_VALID, contrat vérifié, 20 graines, 320 enregistrements.
2. Appariement par état initial entre les 16 conditions — VALIDÉ : `old_mse_fin_phase1` = 0.019339 identique partout.
3. Classement brut agrégé de l'érosion (bras `main`, `lr_cible` = 0.1) — ÉTABLI : W1 (1.005837) > W2 (0.854286) > b2 (0.298314) > b1 (0.248189).
4. Deltas normalisés agrégés correspondants — ÉTABLI : W1 = 2.926786 ; b1 = 1.517196 ; W2 et b2 ≈ 0.
5. Le classement brut d'érosion est l'inverse du classement de delta normalisé pour b1/b2 — VALIDÉ : b1 a un delta normalisé ~2× celui de b2 et une érosion INFÉRIEURE.
6. L'érosion suit linéairement l'amplitude du delta normalisé — RÉFUTÉ (inférence VÉRIFIÉE, convergence indépendante).
7. Un classement normalisé s'interprète comme « érosion par unité de déplacement » — RÉFUTÉ (inférence VÉRIFIÉE) : érosion et delta normalisé doivent être confrontés dans le même bras (métrique `ratio_erosion_sur_delta_norm_<bloc>`).
8. La séparation delta / position du bloc par un bras d'annulation mesurant un bloc non ciblé — RÉFUTÉ : `erosion_annulation ≡ 0` par construction (le bras restaure le seul bloc ciblé via `snap_*`, code exécuté car. 0–8000/14128) ; 320 enregistrements en 16 conditions (4 `gele` + 8 `main` + 4 `sans_phase2`), aucune condition « annulation » ; la séparation exigerait DEUX blocs déplacés puis restauration d'un seul (inférence VÉRIFIÉE).
9. Les colonnes `classement_brut_<seed>`, `classement_norm_<seed>`, `*_agrege` sont rendues par le run — RÉFUTÉ : le filtre `metriques` renvoie « aucune n'existe dans ce fichier » ; `par_graine` ne rend que l'en-tête ⇒ classement par graine et concordance inter-graines illisibles par tout canal (R100).
10. Le rang fin entre b1 et b2 (écart 0.0501) est établi — NON CONCLUANT : écart inférieur au SESOI 0.3403 et issu d'un recalcul externe sur moyennes, non d'un TOST ; ni preuve de non-monotonie ni preuve de monotonie.
11. L'inférence « `erosion` n'est pas un proxy monotone du delta ; rang fin non établi » — RETIRÉE (Concepteur) : clause de statut épistémique non falsifiable + question du rang fin INVÉRIFIABLE dans cette interface ; contenu empirique conservé et reporté à la mission 097 (invariant (d) : classements par graine comme colonnes de run).
12. Les témoins `gele` et `sans_phase2` rendent `erosion` = 0.000000 sur les quatre blocs (I5) — NON CONCLUANT : aucun canal de lecture ne rend la valeur par graine des témoins ; l'invariant n'est pas vérifié en valeurs.
13. Décision P1 de 096 — NON_CONCLUANTE (Critique, dernière décision) après 10 décisions P1 (1 NON_TESTEE puis 9 NON_CONCLUANTE) ; statut final **LIVRABLE_OK** ; `drift` = DRIFT_NONE ; `inference_validation` PASS (aucune inférence non résolue).
14. Couverture des preuves de 096 — NON CONCLUANT : 249 et 250 relues ; 30 expériences valides ni relues ni écartées (66–70, 72–75, 79–81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237, 238, 239, 240, 241, 243, 244, 247).
15. Coût de 096 — CONSTAT : 1.0701 USD (124 appels modèles, 0 recherche web, 0 échec).
16. Limites déclarées de 096 — CONSTAT : modèle canonique dégradé (CANONICAL_MODEL_INVALID au démarrage, 3 acteurs bruités retirés) ; arbitre LLM indisponible (réponse vide, repli déterministe) ; Model Guardian déterministe et conservateur.
