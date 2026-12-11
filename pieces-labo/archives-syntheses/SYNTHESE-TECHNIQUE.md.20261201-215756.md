# Synthèse technique — acquis de recherche (labo)

## Chapitre 1 — Réseau tanh 6→2 avec mémoire externe clé-valeur fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, puis table clé→valeur des paires de A ; phase 2 sur B avec sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`. Banc `protection_kv_durci.py`.

**Propriétés testées et résultats.**
1. La mémoire protège la SORTIE post-fusion — VALIDÉ (212/213/217) ; la mémoire protège les POIDS (old_mse_brut) — RÉFUTÉ (036, 050).
2. Le contenu de la table détermine l'identité des prédictions — VALIDÉ (026, 037) ; contenu à présence égale — VALIDÉ (028 P1) ; contraste pré/post-fusion recevable — VALIDÉ (041 P1) ; λ=1 lecture quasi parfaite — VALIDÉ (217).
3. Gain de rétention décroît avec a — RÉFUTÉ (65/68) ; σ inerte sur cues d'apprentissage — RÉFUTÉ ; σ sur cues nouveaux pré-fusion — NON TESTÉ ; exp 65 recevable — INVALIDE_METHODOLOGIQUEMENT ; sans_memoire isole le rétrécissement — RÉFUTÉ comme témoin (042) ; dépendance à l'initialisation de W — OUVERT.
4. Identité par graine 212/217/219 — VALIDÉ comme constat ; comparaison inter-témoins TAUTOLOGIQUE (053) ; rejeu des anciens dans les POIDS en phase 2 du banc actuel — RÉFUTÉ par voir_code (212/219).
5. Nom `metriques_post_fusion` correct — RÉFUTÉ (`*_brut` pré-fusion) ; question 053 atteignable — RÉFUTÉ ; weight_delta nul en phase 2 pour gele — NON TESTÉ ; grad_norm_ratio ≈1 comme preuve d'appariement — RÉFUTÉ (tautologique) ; decorrelation ≈0 comme résultat — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent sur old_mse_brut — VALIDÉ (228, hyp. 195) ; régime non saturé (a=0) avec plancher gelé — VALIDÉ (073quater, R77) ; coût d'acquisition sur le même design — VALIDÉ.
7. λ curseur monotone de rétention — RÉFUTÉ (exp 72) ; `mem_access_ops` coût différenciant — RÉFUTÉ : constante (12.0) partout (exp 72).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; phase 2 avec rejeu entrant réellement dans W ; `non_contingent` = cibles négatées. Métrique principale : `old_mse_brut`.

**Propriétés testées et résultats.**
1. Le rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater) ; `gele` plancher explicite en régime non saturé — VALIDÉ.
2. Un bras à contenu nul (β>0, table de zéros) dans `banc/` — RÉFUTÉ (076) ; exp 233 recevable — INVALIDE_METHODOLOGIQUEMENT (poids t/u/s jamais modifiés) ; exp 232 — NON CONCLUANT (EXECUTED_UNVALIDATED).
3. Variante à norme appariée discriminante — RÉFUTÉ (négatif propre, `ecart_relatif_norme` = 0.000000) ; traçabilité par graine de 233 — RÉFUTÉ (`seed` = None) ; deux bras bit-identiques — VALIDÉ comme paramètre inerte (R76/R83).
4. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE ; `valider_contrat` refuse toute valeur non-liste.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection de rang 8, six bras, B_o−B_u), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage spécifique des projecteurs (B_o−B_u) — INDÉTERMINÉ (−0,027, IC chevauchant zéro) ; révision contrôlée bat le gel (B_u−F) — VALIDÉ (−0,144) ; la référence R domine — VALIDÉ (0,069).
2. Loi C, avantage spécifique — RÉFUTÉ (reddition D4) ; gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation globale M, mémoire KV optionnelle (λ=0,5), tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants sur old_mse_brut — RÉFUTÉ (029) ; méta-appris bat réglé à budget égal — RÉFUTÉ (025) ; la grille de validation bouge m — VALIDÉ ; budget égal garanti — VALIDÉ (audit 025).
2. sans_memoire teste un contraste — RÉFUTÉ comme témoin (031) ; la métrique post-fusion mesure la rétention — RÉFUTÉ (024bis) ; --graine_debut paramétrable — VALIDÉ (031) ; σ_mem croisable à témoin fixé — VALIDÉ (031).

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex (cellules, plasticité, réservoirs, portes, systèmes symboliques, planificateurs). Détail des 40 propriétés : voir CATALOGUE-STRUCTURES-NEURONALES.md.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ (étalon analytique) ; P03 norme >1 prédit l'instabilité — RÉFUTÉ ; P09 gel par importance — NON CONCLUANT pour la protection ; N10 sonder avant de choisir — RÉFUTÉ (critère primaire).
2. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert ; S06 réviser sa confiance — NÉGATIF pour le critère primaire.
3. Entrées externes L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS (A2 jamais exécuté) ; RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement, NON TESTÉ.

## Chapitre 6 — Banc 240 : plan factoriel support d'entrée × règle de cible (mission 084)

**Structure et fonctionnement.** Banc neuf tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, `--volume`, témoins `gele`, `no_replay`, `nul_recalculee` ; clé `bras|support|cible|seed` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et règle de cible — RÉFUTÉ : deux cellules par support sont des doublons ; séparabilité non identifiable.
2. `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines) ; nuancé en 087 : redondance FONCTIONNELLE ; `nul_recalculee` indépendant de `nul|courante` — RÉFUTÉ (identiques au chiffre).
3. À support nul seule la voie W2/b2 bouge (W1 inerte, `db1 ≠ 0`) — VALIDÉ par calcul de gradient ; la règle « courante » est une auto-distillation en ligne — RÉFUTÉ (`y_rep` calculé AVANT la boucle) ; érosion `iid|courante` contredisant Atkinson/Shin — RÉFUTÉ (prémisse tombée).
4. `lr_eff_count` moyen (0.533333) mesure la cellule `(iid,courante)` — RÉFUTÉ : mélange 8 runs actifs + 16 à 0 ; 0.875466 n'est la moyenne d'aucune condition (R90).
5. `ops_rule` mesure un coût différenciant — RÉFUTÉ (constant = 8 dès `lr_eff>0`, non rendu par `lire_resultats`) ; les quatre blocs sont instrumentés séparément — RÉFUTÉ (aucun delta par bloc exposé).
6. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ : max `old_mse` 8.77, différences typiques 0–2.5 ; témoin décoratif (R91).
7. Classement des règles stable de graine en graine — RÉFUTÉ ; valeurs `old_mse` > 1 (8.77, 10.42, 11.76) citables — NON CONCLUANT ; `compute_interaction` — RÉFUTÉ (clés par défaut, calcul sur `new_mse`).
8. Redondance `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85) ; fin du code exécuté lue — NON TESTÉ (1939/9939) ; relances filtrées — NON CONCLUANT (R79).
9. Décision P1 de 084 — NON_CONCLUANTE (Critique).

## Chapitre 7 — Novelty-check littérature (missions 077, 079–090)

**Structure et fonctionnement.** Travail bibliographique sourcé avant toute désignation (I2) : candidats 077–085, cadrage TOST (086), cadrage 088 (087), cadrage 090 (089). En 088 : aucune recherche. En 089 : 10 recherches, 13 vérifications, deux [URL_OK] élevées en [CLAIM_SUPPORTE] (R98). En 090 : 2 recherches, 1 vérification (OGD, arXiv:1910.07104, [URL_OK]).

**Propriétés testées et résultats.**
1. Le pseudo-rehearsal protège contre l'oubli catastrophique — ÉTABLI depuis 1995 (Robins) : le SENS ne peut plus être reproposé seul ; protection plus faible que le replay à vraie distribution — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul tranchée par la littérature — NON CONCLUANT (HTTP 403, R75) ; Mix-CD (NAACL 2025) couvre la borne minimale — RÉFUTÉ.
3. Candidat (a) « organisation acquise » vierge — RÉFUTÉ (INDÉTERMINÉE) ; candidat (b) σ sur cues nouveaux couvert — RÉFUTÉ (INDÉTERMINÉE) ; candidat (d) recadré en interaction volume × nature — RETENU ; désignation par biais de disponibilité — RÉFUTÉ comme argument.
4. Pseudo-rehearsal et « cible = sortie courante » établis (079) — ÉTABLI [CLAIM_SUPPORTE] (Atkinson et al. ; Li & Hoiem) ; dissociation support × règle tranchée par la littérature — RÉFUTÉ : fil OUVERT ; couverture du support i.i.d. établie — NON CONCLUANT (R75) ; claim restreint I7 de 080 — VALIDÉ.
5. (081) La règle de cible est un levier distinct du support chez Atkinson et al. — [CLAIM_SUPPORTE] ; cibles générées par un réseau mémoire distinct — [CLAIM_SUPPORTE] (Shin et al.) ; Li & Hoiem comme source du « sens de l'effet » — RÉFUTÉ (LwF) ; novelty-check de 082 atteint I2 sans réserve — NON CONCLUANT.
6. (083) « Cible soft > cible dure » établi (Hinton, Vinyals & Dean) ; cibles du replay par scénario — ÉTABLI (van de Ven et al.) ; supports d'entrée couverts — ÉTABLI (Atkinson & McCane et al.) ; revue OpenReview citable — RÉFUTÉ (403) ; novelty-check de 084 sourcé — VALIDÉ.
7. (084) « Les méthodes documentées gèlent les cibles » — RÉFUTÉ ; aucune ressource nouvelle proposée ni vérifiée — constat.
8. (085) Dose/budget de rejeu variable d'étude explicite — ÉTABLI (Brignac et al. ; Chaudhry et al.) ; coût découplable du buffer — ÉTABLI (Fedus et al. ; Watch Your Step) ; dose élevée ne protège pas nécessairement davantage — ÉTABLI (GRASP ; Replay Can Provably Increase Forgetting).
9. (085) Fil « dose → protection » reproposable pour le seul SENS — RÉFUTÉ ; consolidation offline vierge — RÉFUTÉ (arXiv:2606.03979 ; Scixa [URL_OK]) ; croisement « entrée vraie × cible distillée » — ÉTABLI au niveau du principe (van de Ven et al.).
10. (085) Robins 1995 citable — RÉFUTÉ (403) ; novelty-check de 086 sourcé — VALIDÉ ; pièce ferme de 085 exploitable — RÉFUTÉ (LIVRABLE_HOLD, DRIFT_MAJOR, R92).
11. (086) TOST opérationnalisent un critère d'équivalence — SOURCE LOCALISÉE [URL_OK] (Lakens 2017, TU/e), lecture complète NON faite ; critère d'effondrement I7 opérationnalisé — NON CONCLUANT.
12. (087) L'oubli n'est pas uniforme entre paramètres — ÉTABLI [CLAIM_SUPPORTE] (Zhao et al., ICML 2023) ; localisé dans la couche de sortie — ÉTABLI [CLAIM_SUPPORTE] (Lesort, George & Rish) ; granularité sur notre banc : ouverte.
13. (087) TOST citable à bornes dérivées d'un SESOI — [CLAIM_SUPPORTE] (Lakens 2017 ; Lakens, Scheel & Isager 2018) ; SAGE 403 ; papernotes.org comme fondement — RÉFUTÉ ([URL_OK] seulement) ; novelty-check de 088 satisfait I2 — VALIDÉ ; (088) ressource nouvelle — RÉFUTÉ (aucune).
14. (089) L'oubli se mesure comme chute de performance sur tâche ancienne, pas comme déplacement de poids — ÉTABLI [CLAIM_SUPPORTE] (Kirkpatrick et al. 2017 ; Kemker et al. 2018 ; synthèse BWT/FWT).
15. (089) « Couches hautes oublient plus, couches basses restent stables » établi — ÉTABLI [CLAIM_SUPPORTE] (Ramasesh et al., arXiv:2007.07400 ; Emergent Mind ; LLRD ; Zhao et al. 2023) ; profil d'érosion fonctionnelle par bloc à dose appariée dans la littérature consultée — RÉFUTÉ (aucune source, corpus t1–t4) : fil OUVERT.
16. (089) Un delta de poids seul suffit comme proxy de l'érosion fonctionnelle — RÉFUTÉ : UPGD (arXiv:2404.00781) → `old_mse`/`new_mse` par bras nécessaire (inférence VÉRIFIÉE, convergence des trois agents) ; le SESOI doit être justifié indépendamment des données qu'il contrôle — ÉTABLI (Lakens 2017 primer PMC ; tutoriel OSF).
17. (089) Novelty-check de la proposition 090 satisfait I2 — VALIDÉ ; appel d'audience pratique fort — RÉFUTÉ ; [URL_OK] comme état terminal — RÉFUTÉ (R98).
18. (090) Un grand déplacement de poids implique un grand oubli fonctionnel — RÉFUTÉ comme équation : OGD (Farajtabar et al. 2020, arXiv:1910.07104) contraint les mises à jour aux directions orthogonales au gradient ancien. Ressource lue au niveau abstract seulement : **[URL_OK]**, à élever en [SOURCE_LUE]/[CLAIM_SUPPORTE] avant usage probant (R98).
19. (090) La non-uniformité du profil par bloc reste à établir par notre banc — RÉFUTÉ comme enjeu : le SENS est établi hors labo ; seule la granularité sur notre banc est ouverte.

## Chapitre 8 — Désignation de la suite et proposition 086 (mission 085)

**Structure et fonctionnement.** Session de décision à quota 0 : bilan des sources vivantes et du registre, novelty-check sourcé, désignation d'un fil successeur, rédaction de la proposition 086.

**Propriétés testées et résultats.**
1. Le bilan de 085 est tiré des sources vivantes (I1) — VALIDÉ ; le fil « consolidation / boucle autonome » reste finaliste — RÉFUTÉ (principe déjà couvert, chap. 7).
2. Le fil retenu (« trace mesurable non dupliquée + coût réellement appliqué par bloc », croisé avec la dose) — DÉSIGNÉ ; versant comparatif « le successeur le plus rentable » — RÉFUTÉ : RETIRÉE ; inférence de résorption du décalage texte-encadré — RÉFUTÉ : RETIRÉE.
3. La proposition 086 est un livrable lançable — VALIDÉ au contenu ; INVALIDE_METHODOLOGIQUEMENT quant à la forme (marqueurs dupliqués) ; novelty-check de 086 satisfait I2 — VALIDÉ (six sources dont quatre [CLAIM_SUPPORTE]).
4. Décision P1 de 085 — NON_CONCLUANTE ; LIVRABLE_HOLD (DRIFT_MAJOR) ; aucune expérience exécutée ; coût 0.7482 USD.

## Chapitre 9 — Mission 086 : proposition 086 soumise au jugement (quota 0)

**Structure et fonctionnement.** Session de décision à quota 0, sans expérience ni chiffre nouveau. Modèle canonique DÉGRADÉ ; arbitre LLM indisponible (repli déterministe).

**Propriétés testées et résultats.**
1. La proposition 086 jugée lançable par les trois rôles — VALIDÉ comme décision rendue (20 SOUTENUE sur 21) ; décision P1 enregistrée SOUTENUE par le gate — RÉFUTÉ : LIVRABLE_REJECTED.
2. Le gate final de 086 franchi — RÉFUTÉ : DRIFT_MAJOR ; inférence LEGAL_REGULATORY non résolue (inf-1-Concepteur-1) ; alignement question active — RÉFUTÉ.
3. Inférence « contrat : `cout_ops` avant code, mécanisme d'écart de coût, gel sélectif vs dose 0, critère loi vs famille » — OUVERTE (LEGAL_REGULATORY), bloque le gate ; « critère d'effondrement + séparation réapprentissage / rééquilibrage » — OUVERTE (OPERATIONAL) ; « dissociation coût/support si `cout_ops` compte les poids modifiés » — OUVERTE, RÉOUVERTE.
4. Inférence « (i) recalcul en ligne, (ii) écritures appliquées, (iii) puissance du TOST déclarée avant exécution » — VÉRIFIÉE pour (i) seulement (fenêtre 8000/9939) ; « borne dérivée du run à blanc » — VÉRIFIÉE : 44.8 calculée avant `init_weights`, max observé 8.77 (R91).
5. Aucune expérience exécutée en 086 — CONSTAT ; run à blanc NON TESTÉ ; couverture des preuves suffisante — NON CONCLUANT (240 seule relue) ; coût 0.4971 USD.

## Chapitre 10 — Mission 087 : désignation de la suite et proposition 088 (quota 0)

**Structure et fonctionnement.** Session de désignation à quota 0 : aucune expérience, aucun chiffre nouveau. Bilan des sources vivantes, novelty-check sourcé (13 recherches, 19 vérifications), rédaction de la proposition 088 encadrée. Fil désigné : granularité de l'oubli (tête vs corps, delta par bloc) à dose appariée, TOST à borne dérivée du run à blanc.

**Propriétés testées et résultats.**
1. Le bilan de 087 est tiré des synthèses vivantes et du registre (I1) — VALIDÉ ; un fil déjà tranché peut être reproposé pour son seul SENS — RÉFUTÉ.
2. Le candidat « granularité de l'oubli tête vs corps, delta par bloc » — DÉSIGNÉ ; novelty-check de 088 atteint I2 — VALIDÉ ; version journal de Lakens 2017 (SAGE) citable — RÉFUTÉ (403) ; note « Heads Collapse, Features Stay » comme fondement — RÉFUTÉ ([URL_OK] seulement).
3. La proposition 088 écrite, complète et autonome — VALIDÉ ; corps encadré exactement une fois (R92) — VALIDÉ ; décision P1 de 087 — SOUTENUE (Critique) ; LIVRABLE_OK, DRIFT_NONE ; gate franchi — VALIDÉ.
4. Une inférence restée non résolue en 087 — RÉFUTÉ ; `gele` vs `no_replay` : redondance structurelle — RÉFUTÉ (FONCTIONNELLE) ; couverture des preuves de 087 complète — NON CONCLUANT (235 seule relue) ; une expérience exécutée — RÉFUTÉ (quota 0 ; 0.6696 USD) ; le Model Guardian garantit l'absence de violations subtiles — NON CONCLUANT.

## Chapitre 11 — Mission 088 : la borne d'équivalence interne est-elle confrontée ? (aucune expérience nouvelle)

**Structure et fonctionnement.** Banc à quatre blocs (W1, b1, W2, b2) instrumentés séparément ; dose = learning rate du seul bloc ciblé à nombre de pas constant ; rétention `old_mse` ; borne d'équivalence interne au run. Objet : bilan I1, phase 0 de relecture (234, 238, 239, 240 avec `voir_code=true`), contrat, soumission, lecture, verdict I8. Modèle canonique DÉGRADÉ ; 0 recherche web.

**Propriétés testées et résultats.**
1. La question 088 tranchée — NON CONCLUANTE : trois maillons vérifiés, le quatrième confronté in silico mais d'issue invérifiable ; σ non conforme à I5 ; P1 finale NON_CONCLUANTE (Concepteur).
2. Un canal de `lire_resultats` rend les colonnes de la borne — RÉFUTÉ : 45/45 lignes par graine sans σ/sesoi/confrontations ; erreur mécanique sur `series=confrontations` ; la σ du code est celle exigée par I5 — RÉFUTÉ (divergence lettre/esprit consignée par trois agents).
3. La borne recalculée ET confrontée dans le même code — NON CONCLUANT : R96 non satisfaite en valeurs ; la session a produit une expérience ou un chiffre nouveau — RÉFUTÉ (241 et 243 seules relues) ; couverture des preuves complète — NON CONCLUANT (2 relues ; 22 ni relues ni écartées, R85).
4. La reprise est la seule voie restante — INFÉRENCE OUVERTE (OPERATIONAL, inf-8-Concepteur-1) : bloque le gate ; critère de clôture listé (σ hors bras testé, deux moitiés de grille, seuil nul neutralisé, σ/seuil/borne_violee dans `rows`).
5. Le gate final de 088 franchi — RÉFUTÉ (LIVRABLE_HOLD) ; alignement question active — VALIDÉ (DRIFT_NONE) ; revirement du Concepteur supprimant la contradiction de sa position t7 — VALIDÉ ; verdict NON_CONCLUANTE conforme à I8 — VALIDÉ ; coût 0.7876 USD.

## Chapitre 12 — Mission 090 : profil de delta par bloc à dose appariée sur le banc tanh 6→2 (bancs 244 et 245)

**Structure et fonctionnement.** Modèle tanh 6→2 à quatre blocs (W1, b1, W2, b2). Banc **244** (EXPERIMENT_VALID, `dev-20261201-190914-988943`) : phases `init` (sauvegarde W0), `phase1` (N_PAS mises à jour sur X_old, aucun delta enregistré), `phase2` (première où `norme_delta_*` est calculée) ; `gele` construit avec `(bloc, lr_reste, seed, lr_cible=0.0)` ; `sans_modification` sans phase 2 ; `lr_reste ∈ {0.01, 0.1}`, 8 graines. Banc **245** : quatre blocs avec `--lr_cible`, `--lr_reste`, `--n_pas`, `--graines` et témoins `gele`/`sans_modification` — **EXPERIMENT_INVALID** au registre.

**Propriétés testées et résultats.**
1. La question 090 (profil non uniforme par bloc, stable entre graines et moitiés de grille, borne écrite dans `rows`) est tranchée — NON_CONCLUANTE : P1 finale NON_CONCLUANTE (Critique) après 22 décisions (7 NON_TESTEE, 15 NON_CONCLUANTE) ; aucun artefact exploitable ne permet de conclure sur le profil par bloc.
2. Le banc 245 est exploitable — INVALIDE_METHODOLOGIQUEMENT : `lr_cible` tourne hors de `_labo.parametre` et le contraste des doses n'est pas prouvé par run.
3. Le banc 244 teste la question 090 — RÉFUTÉ : ses `norme_delta_*` ne mesurent pas l'oubli seul.
4. `norme_delta_*` de 244 est ancrée sur l'`init`, donc mesure acquisition (phase 1) + mise à jour de phase 2 — VALIDÉ : `sans_modification` (sans phase 2) a des deltas non nuls, identiques à `gele` par graine (seed 0 : W1 = 0.336182 pour les deux) et identiques entre lr_reste 0.01 et 0.1 (seed 0 : 0.336182 / 0.205298 / 0.721836).
5. Le terme de phase 1 est commun à tous les bras à graine égale — VALIDÉ : `phase1` applique les mêmes X_old/Y_old, LR_PHASE1 = 0.1, N_PAS et `init_poids(seed)` sans branche témoin ; pour les bras actifs, `norme_delta_*` = terme commun d'acquisition + terme propre de phase 2 (classement inter-blocs contaminé).
6. `gele` ne gèle que le bloc cible — VALIDÉ : bloc W2, seed 0, lr_reste 0.01 → W1 = 0.360826, b1 = 0.208201, W2 = 0.721836 ; lr_reste 0.1 → W1 = 0.802097, b1 = 0.285258, W2 = 0.721836 (bloc ciblé invariant, autres varient) ; les `old_mse` différents (0.335314 vs 0.292182) s'expliquent par le mouvement des blocs non ciblés.
7. Le docstring de `gele` (« lr_cible = 0 sur tous les blocs ») décrit le code — RÉFUTÉ : le code ne gèle que le bloc ciblé et transmet `lr_reste` aux trois autres.
8. Les quatre blocs sont instrumentés et les deltas écrits dans `metrics.json` (I2) — VALIDÉ pour 244 (`norme_delta_W1`, `b1`, `W2`, `b2` relus par graine) ; NON TESTÉ pour 245 (expérience invalide).
9. La borne d'équivalence est écrite dans `rows` comme `borne_violee` et confrontée (I4, R96) — NON CONCLUANT : σ/seuil/`borne_violee_stabilite`/`borne_violee_profil` et `concordance_moities` existent dans le code de 245 mais la fin du fichier n'a pas été lue (R85) ; un seuil rendu n'est pas un seuil confronté (R96).
10. La métrique de coût est différenciante entre blocs — NON CONCLUANT / non rendu : la contrainte de mission (déclarer non informative toute métrique de coût invariante) n'a pas pu être satisfaite faute de rendu.
11. Le profil mesuré est un profil d'OUBLI — RÉFUTÉ : `old_mse` évalué sur snap1 et `new_mse` sur snap2 laissent toute la phase 2 hors de portée d'une mesure de dégradation ; même un artefact valide ne soutiendrait qu'un profil de PLASTICITÉ différentielle.
12. Une part du profil brut inter-blocs peut être un artefact de dimension (W1 : h×6, W2 : 2×h, b1 : h, b2 : 2 ; ratio W2/W1 ≈ 2.15 vs √3 ≈ 1.73) — INFÉRENCE VÉRIFIÉE (inf-6-Critique-1, convergence INDÉPENDANTE, impact OPERATIONAL) : sans normalisation explicite, « W2 bouge plus que b1 » ne teste rien sur l'uniformité du profil ; la métrique `delta_phase2_norm_<bloc>` existe dans le code mais son classement brut-vs-normalisé n'est pas rendu.
13. Le diagnostic « seed = None » est un appariement rompu — RÉFUTÉ : calcul sain prouvé sur entier local, rendu None inexpliqué → suspect documenté, non diagnostic ; la reprise doit exiger le rendu de `seed` sans coder contre un appariement rompu.
14. Le gate final de 090 est franchi — RÉFUTÉ : **LIVRABLE_HOLD**, `drift` = DRIFT_NONE, `couverture_preuves` = N_A, `factual_validation`/`decision_scientifique`/`claims_experimentales` PASS ; seul composant bloquant `inference_validation` (inf-6-Critique-1, depuis VÉRIFIÉE).
15. La session 090 est alignée sur la question active — VALIDÉ : DRIFT_NONE.
16. Coût de 090 — CONSTAT : 0.8945 USD (98 appels modèles, 2 recherches web, 0 échec) ; coût cumulé 56.2535 USD sur 105 sessions.
17. Le Model Guardian garantit l'absence de violations subtiles en 090 — NON CONCLUANT : garde déterministe et conservateur, modèle canonique construit en mode dégradé.
