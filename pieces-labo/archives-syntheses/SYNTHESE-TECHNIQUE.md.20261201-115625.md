# Synthèse technique — acquis de recherche (labo)

## Chapitre 1 — Réseau tanh 6→2 avec mémoire externe clé-valeur fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant la tâche A, puis une table clé→valeur remplie des paires de A ; phase 2 sur B avec sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`. Banc `protection_kv_durci.py` : `--out`, `--a`, `--sigma_mem`, `--temoin` (7), `--graines`, `--graine_debut`, `--lambda_fusion`.

**Propriétés testées et résultats.**
1. La mémoire protège la SORTIE post-fusion — VALIDÉ (212/213/217).
2. La mémoire protège les POIDS (old_mse_brut) — RÉFUTÉ (036, 050).
3. L'identité des prédictions dépend du contenu de la table — VALIDÉ (026, 037).
4. Le contenu agit à présence égale — VALIDÉ (028 P1).
5. Le contraste pré/post-fusion est recevable — VALIDÉ (041 P1).
6. À λ=1 la lecture mémoire est quasi parfaite — VALIDÉ (217).
7. Le gain de rétention décroît avec a — RÉFUTÉ (65/68).
8. σ inerte sur les cues d'apprentissage — RÉFUTÉ.
9. σ sur les cues nouveaux, pré-fusion — NON TESTÉ (jamais exécuté ; état confirmé le 30/11, I1 de la mission 077).
10. Expérience 65 recevable — INVALIDE_METHODOLOGIQUEMENT.
11. sans_memoire isole le rétrécissement — RÉFUTÉ comme témoin (042).
12. Dépendance à l'initialisation de W — OUVERT.
13. Identité par graine 212/217/219 sur old_mse_brut (1000–1004 : 0.629810 / 0.463246 / 0.283323 / 0.173390 / 0.040458) — VALIDÉ comme constat ; comparaison inter-témoins à variance nulle, donc TAUTOLOGIQUE (053).
14. Rejeu des anciens entrant dans les POIDS en phase 2 du banc actuel — RÉFUTÉ par voir_code (212/219) : seuls les gradients des nouveaux cues touchent W (053).
15. Nom `metriques_post_fusion` correct — RÉFUTÉ : les `*_brut` sont pré-fusion (I2 ; motif 214/218).
16. Question 053 atteignable avec le banc actuel — RÉFUTÉ : développement neuf nécessaire (053).
17. Contraste à trois bras gele/contingent/non_contingent sur old_mse_brut — VALIDÉ (exp 228 EXPERIMENT_VALID, hypothèse 195 confirmée, 073quater) : première clôture du fil principal.
18. weight_delta nul en phase 2 pour le bras gele — NON TESTÉ (exigence de contrat 053).
19. grad_norm_ratio ≈1 comme preuve d'appariement — RÉFUTÉ : tautologique si renormalisation ; preuve = code lu (053).
20. decorrelation_non_contingent ≈0 comme résultat — RÉFUTÉ : attestation nécessaire, à mesurer avant renormalisation (053).
21. Contraste mené en régime NON saturé (a=0) avec plancher gelé en référence — VALIDÉ (073quater ; règle R77).
22. Coût d'acquisition mesuré sur le même design (P2) — VALIDÉ (073quater).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS (contingent vs non_contingent à norme L2 égale)

**Structure et fonctionnement.** Banc `banc_quatre_bras.py` : quatre bras seulement (`gele`, `no_replay`, `contingent`, `non_contingent`), phase 2 avec rejeu des anciens entrant réellement dans W ; `non_contingent` = cibles négatées, **aucune table de contenu**. Métrique principale : `old_mse_brut` (pré-fusion).

**Propriétés testées et résultats.**
1. Le rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (exp 228 EXPERIMENT_VALID, 073quater ; hypothèse 195 confirmée au registre).
2. Le bras `gele` sert de plancher explicite et le contraste est conduit en régime non saturé (a=0) — VALIDÉ (073quater, R77).
3. Un bras à contenu nul (β>0, table de zéros) est disponible dans `banc/` — RÉFUTÉ : `décrire_experience('banc_quatre_bras.py')` ne renvoie que quatre bras, aucune table de contenu ; le contraste exige du code nouveau (mission 076, tour 7).
4. Expérience 233 (banc cinq bras, bras contenu_nul, 8 graines, a ∈ {0 ; 0.5}) recevable — INVALIDE_METHODOLOGIQUEMENT (motif enregistré : poids `t`/`u`/`s` jamais modifiés après initialisation).
5. Expérience 232 recevable — NON CONCLUANT (EXECUTED_UNVALIDATED, sans bras contenu_nul).
6. Variante secondaire à norme initiale appariée discriminante — RÉFUTÉ (négatif propre) : `init_reseau(seed, a)` partagé entre bras, `ecart_relatif_norme` = 0.000000 partout, facteur d'échelle = 1.0 par construction (exp 233).
7. Traçabilité par graine de 233 — RÉFUTÉ : colonne `seed` à None partout ; `melange_cues` ne consomme pas la graine → 8 graines = 8 initialisations, pas 8 scènes de cues.
8. Deux bras bit-identiques sur toutes les graines de 233 (principale vs secondaire) — VALIDÉ comme constat de paramètre inerte, pas d'effet nul (R76/R83).
9. Localisation du motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (30/11, mission 078) : `poids_concernes` écrit en PROSE et itéré caractère par caractère par le contrôle `apprentissage_reel` ; `valider_contrat` refuse désormais toute valeur non-liste d'identifiants.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection de rang 8, six bras, B_o−B_u), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage spécifique des projecteurs (B_o−B_u) — INDÉTERMINÉ (−0,027, IC chevauchant zéro).
2. Révision contrôlée bat le gel (B_u−F) — VALIDÉ (−0,144).
3. La référence R domine — VALIDÉ (0,069).
4. Loi C, avantage spécifique — RÉFUTÉ (reddition D4).
5. Loi C, gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation globale M, mémoire KV optionnelle (λ=0,5), deux tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants sur old_mse_brut — RÉFUTÉ (029).
2. Méta-appris bat réglé à budget égal — RÉFUTÉ (025).
3. La grille de validation bouge m — VALIDÉ (leçon 025).
4. Budget égal garanti — VALIDÉ (audit 025).
5. sans_memoire teste un contraste — RÉFUTÉ comme témoin (audit 031).
6. La métrique post-fusion mesure la rétention — RÉFUTÉ (leçon 024bis).
7. --graine_debut paramétrable — VALIDÉ (audit 031).
8. σ_mem croisable à témoin fixé — VALIDÉ (audit 031).

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex (cellules, plasticité, réservoirs, portes, systèmes symboliques, planificateurs).

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ (étalon analytique). 2. P02 topologie A→B — VALIDÉ comme observation, aucun avantage fonctionnel. 3. P03 norme >1 prédit l'instabilité — RÉFUTÉ. 4. P04 voisinage spatial — RÉFUTÉ. 5. N01 trois cellules gardent un signe — VALIDÉ. 6. P05 association Hebb — VALIDÉ. 7. P06 delta + rejeu — VALIDÉ. 8. P07 protéger des poids/directions — VALIDÉ sur ce sous-espace. 9. P08 crédit synaptique — VALIDÉ (portée limitée). 10. P09 gel par importance — NON CONCLUANT pour la protection. 11. P13 calendrier appris — VALIDÉ sur ce compromis. 12. P10 réservoir + ridge — VALIDÉ pour le décodage. 13. P11 projection transfère — VALIDÉ. 14. P12 registres à décalage — VALIDÉ au délai programmé. 15. N02 lecture conjointe — VALIDÉ. 16. N03 porte apprise — VALIDÉ. 17. N04 RNN/GRU témoins — VALIDÉ comme témoin. 18. N05 témoins d'écriture + Bayes — VALIDÉ sous la loi du banc. 19. N06 recalibrage en ligne — VALIDÉ. 20. N07 protéger ou rejouer — VALIDÉ (compromis). 21. N08 banque de politiques — VALIDÉ. 22. N09 même porte, plusieurs repères — VALIDÉ si orientation informative. 23. N10 sonder avant de choisir — RÉFUTÉ (critère primaire). 24. S01 table factorisée + BFS — VALIDÉ. 25. S02 induction de règles — VALIDÉ dans la grammaire. 26. S03 sonde payée — VALIDÉ (compromis). 27. S04 journal épisodique + rejeu — VALIDÉ. 28. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert. 29. S06 réviser sa confiance — NÉGATIF pour le critère primaire. 30. S07 petit graphe de détecteurs — VALIDÉ pour la sélection. 31. S08 allouer un bit de mémoire — VALIDÉ, échec de diagnostic sous bruit. 32. D01 modèle du monde + énumération — VALIDÉ comme référence. 33. D02 mot d'actions observé — VALIDÉ comme témoin. 34. D03 substitution — VALIDÉ ; hypothèse q — RÉFUTÉ. 35. Explication spectrale du cycle 003 — RÉFUTÉ. 36. Attribution rejeu/projecteur au crédit synaptique — INVALIDE_METHODOLOGIQUEMENT. 37. Campagnes 007-A/007-B — preuve locale insuffisante. 38. Entrées externes L06/L07 — non auditées, non citables. 39. Protocoles A2/B/C/E/F — protocole seulement, NON TESTÉ ; A2 (organisation acquise) jamais exécuté (état confirmé le 30/11, I1 de la mission 077). 40. RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement, NON TESTÉ.

## Chapitre 6 — Novelty-check littérature du pseudo-rehearsal / contenu nul (missions 077, 079, 080, 081)

**Structure et fonctionnement.** Pas une structure de réseau : travail bibliographique sourcé conduit avant toute désignation de la question successeur (invariant I2), sur les candidats (a) organisation acquise, (b) σ sur cues nouveaux, (c) consolidation des acquis / boucle autonome, (d) successeur direct de 076 (borne de dose/coût du contenu nul) — puis, en 079 et 080, sur la dissociation support d'entrée × règle de cible, et en 081 sur les candidats finalistes de la proposition 82.

**Propriétés testées et résultats.**
1. L'existence du pseudo-rehearsal protège contre l'oubli catastrophique — ÉTABLI par la littérature depuis 1995 (Robins, *Connection Science*), [CLAIM_SUPPORTE] : ce fil ne peut plus être proposé pour tester le seul SENS de l'effet (I2).
2. La protection du pseudo-rehearsal est « constante entre tâches mais plus faible » que le replay à vraie distribution — [CLAIM_SUPPORTE] (synthèse Brenndoerfer) : désavantage de couverture admis.
3. La borne de dose du contenu nul est tranchée par la littérature — NON CONCLUANT : sources repérées mais non lues ; PDF en HTTP 403 → [URL_NON_CONFIRMEE], non citable (R75).
4. La sélection d'échantillons sous budget de forward passes (Mix-CD, NAACL Findings 2025) couvre la borne minimale de contenu — RÉFUTÉ.
5. Le candidat (a) « organisation acquise » est un territoire vierge — RÉFUTÉ : travaux 2025 adjacents repérés, [URL_OK] seulement, non lus → nouveauté INDÉTERMINÉE.
6. Le candidat (b) σ sur cues nouveaux a été couvert — RÉFUTÉ : aucune couverture littéraire obtenue → nouveauté INDÉTERMINÉE.
7. Le candidat (d) recadré en interaction volume × nature de la couverture, évaluation séparée clés stockées vs non stockées — RETENU comme finaliste (teste une interaction, pas le seul sens de l'effet).
8. La désignation de (d) repose sur un biais de disponibilité des sources — RÉFUTÉ comme argument.
9. Le pseudo-rehearsal et la règle de cible « cible = sortie courante » sont établis (079) — ÉTABLI, [CLAIM_SUPPORTE] : Atkinson et al., arXiv:1812.02464v6 ; Li & Hoiem, arXiv:1606.09282 → le SENS de l'effet ne peut être reproposé seul.
10. La dissociation support d'entrée × règle de cible est tranchée par la littérature — RÉFUTÉ : aucune des deux sources lues ne trace ce croisement ; le fil reste OUVERT.
11. La couverture du support d'échantillonnage i.i.d. par la littérature est établie — NON CONCLUANT : quota de recherches atteint (R75).
12. Claim restreint I7 de 080 (aucune revendication de « première dissociation ») — VALIDÉ ; SERS (HTTP 403) reste [URL_NON_CONFIRMEE].
13. (081) La règle de cible est un levier distinct du support d'entrée chez Atkinson et al. (arXiv:1812.02464v6, v6 relue tour 5) — [CLAIM_SUPPORTE] ; la source ne rapporte PAS le croisement → recadrage du fil « support × règle de cible ».
14. (081) La littérature connaît déjà des cibles générées dynamiquement par un réseau mémoire distinct — [CLAIM_SUPPORTE] (Shin et al., arXiv:1705.08690, NeurIPS 2017) : la proposition 82 ne revendique aucune première dissociation ; elle teste le croisement SANS générateur, à volume apparié.
15. (081) Li & Hoiem (arXiv:1606.09282) peut servir de source du « sens de l'effet » du pseudo-rehearsal — RÉFUTÉ : c'est LwF (distillation sur sorties), pas un article de pseudo-rehearsal ; source retirée de I2 de la proposition 82 (vérification de traçabilité).
16. (081) Le novelty-check de la proposition 82 atteint le seuil I2 sans réserve — NON CONCLUANT : seuil déclaré par deux sources [CLAIM_SUPPORTE], mais non relues indépendamment par le Critique et van de Ven (arXiv:1802.03875v2) reste une piste [URL_OK] non sourcée — réserve consignée au rapport.

## Chapitre 7 — Banc à quatre bras de la mission 078 : pseudorehearsal (entrées i.i.d.) vs attraction vers une cible nulle

**Structure et fonctionnement.** Banc conçu et **exécuté** en mission 078 : réseau tanh à deux sorties, poids W (entrée→cache) et V (cache→sortie), initialisation identique entre bras (même graine) ; tâche ancienne (8 exemplaires à cibles ±1, stockés) et tâche nouvelle (8 exemplaires). Quatre bras : `gele` (0 pas en phase 2, bande de bruit), `no_replay` (phase 2 = tâche nouvelle seule), `pseudorehearsal` (tâche nouvelle + k présentations d'entrées i.i.d., cible = sortie courante), `cible_nulle` (tâche nouvelle + k présentations d'entrée `zeros_like`, cible zéros). Observables : `old_mse_brut` (clés stockées), `old_mse_non_stockees`, `new_mse` (coût d'acquisition). Deux expériences : 236 (hyp 213) et 237 (hyp 214, corrigée, dossier `experiences_labo/dev-20261130-173327-663714`).

**Propriétés testées et résultats.**
1. Le banc à quatre bras de 078 existe et a été exécuté — VALIDÉ : exp 237 EXPERIMENT_VALID (hyp 214, 8 graines appariées) ; exp 236 (hyp 213) EXPERIMENT_INVALID (`conv_phase1`/`couverture_W`/`couverture_b` absentes des artefacts).
2. `banc_quatre_bras.py` fournit un rejeu i.i.d. ou un bras à contenu nul — RÉFUTÉ : `gele/no_replay/contingent/non_contingent`, `non_contingent` = cibles négatées, aucun contenu nul ; `--a` non lu (grille en dur) ; les 8 exemplaires de chaque tâche sont identiques → code nouveau nécessaire.
3. La prédiction croisée de l'hypothèse 214 (cible_nulle meilleur que pseudorehearsal) — RÉFUTÉ, sens INVERSE : sur `old_mse_brut`, cible_nulle < pseudorehearsal sur **8 graines sur 8** et < no_replay sur 8/8 ; bandes : gele ∈ [0.0151, 0.0457], no_replay ∈ [0.156, 0.493], pseudorehearsal ∈ [0.137, 0.493], cible_nulle ∈ [0.102, 0.252].
4. `cible_nulle` protège les clés NON stockées mieux que `no_replay` — VALIDÉ comme tendance (non appariement strict) : 8/8 ; pseudorehearsal < no_replay 7/8 (exception graine 4).
5. Le contenu nul est gratuit en acquisition — RÉFUTÉ : `new_mse` pseudorehearsal ∈ [0.046, 0.182], cible_nulle > no_replay ∈ [0.018, 0.076] → coût d'acquisition visible (contredit 235).
6. `cible_nulle` et `pseudorehearsal` sont des mécanismes distincts — NON CONCLUANT : différence comportementale 8/8, mais témoin lr=0 non strictement apparié et couverture de mise à jour non lue.
7. L'appariement en volume de présentations contrôle l'attribution causale — RÉFUTÉ (limite de conception) : les deux bras diffèrent sur DEUX axes.
8. Prédiction structurelle : couverture de W ≈ 0 pour `cible_nulle`, > 0 pour `pseudorehearsal` — NON TESTÉ.
9. Bande `gele` calculée mécaniquement — NON TESTÉ : exigence de contrat posée, non vérifiée par lecture de code.
10. Lectures Robins 1995 et French 1999 effectuées — NON TESTÉ : localisées seulement, HTTP 403 → non citables (R75).
11. Le compteur de soumissions de la session 078 vaut 3 — RÉFUTÉ : `quota_soumissions` renvoie 0/6.
12. Le « 0 enregistrement » du registre pour 237 et 238 signifie que les dossiers de run sont vides — RÉFUTÉ (inférence vérifiée, 080) : c'est le format d'enregistrement tabulaire qui manque ; les `metrics.json` contiennent des valeurs par graine. Les valeurs du présent chapitre restent NON RELUES par un canal par graine.

## Chapitre 8 — Désignation de la question successeur 080 (mission 079, session de décision sans exécution)

**Structure et fonctionnement.** Session de décision (quota de développement 0, aucune nouvelle hypothèse) : relit les sources vivantes, conduit un novelty-check sourcé, désigne le fil successeur et écrit la proposition 080.

**Propriétés testées et résultats.**
1. L'état expérimental du banc 078 est établi sur pièce — VALIDÉ : 237 EXPERIMENT_VALID ; 236 INVALID.
2. Le fil pseudo-rehearsal peut être reproposé pour tester le seul sens de l'effet — RÉFUTÉ : tranché par la littérature (ch. 6 pt 9).
3. Le fil « dissociation support d'entrée × règle de cible » est désigné comme question 080 — VALIDÉ (décision de session) ; critère de clôture déclaré : bras croisés dans la bande gele → règle de cible ; dans la bande no_replay → support d'entrée ; sinon interaction non résolue → NON CONCLUANT.
4. La proposition 080 est écrite et complète — VALIDÉ (livrable de session).
5. Le novelty-check de 079 couvre le candidat retenu avec deux sources citables — VALIDÉ (Atkinson ; Li & Hoiem, [CLAIM_SUPPORTE]) ; couverture du support i.i.d. NON CONCLUANT.
6. La session 079 a produit de nouvelles données expérimentales — RÉFUTÉ : quota 0.

## Chapitre 9 — Question 080 : dissociation support d'entrée × règle de cible (mission 080, session de lecture sans exécution)

**Structure et fonctionnement.** La mission 080 devait compléter le banc 237 d'un bras de dissociation pour trancher quel axe porte la protection. La session n'a **rien exécuté** : elle a relu le code exécuté de 237 (`lire_resultats(237, voir_code=true)`) et le `metrics.json` de 238 (dossier `experiences_labo/dev-20261201-094009-829896`), analysé la structure du bras de dissociation et constaté l'absence du canal de lecture exigé.

**Propriétés testées et résultats.**
1. La cartographie bras ↔ cellules du plan 2×2 est lue dans le code — VALIDÉ (I3) : le levier de la cellule de dissociation est confiné au biais à support nul — `X_rep = 0` ⇒ `dW` nul (hors biais). Analyse structurelle, aucune attribution tirée.
2. Le verdict de dissociation support × cible peut être tranché par la mission 080 — NON TESTÉ / NON CONCLUANT : les métriques d'appariement par graine exigées par I6/R84 ne sont rendues par **aucun canal de lecture existant** ; aucune valeur par graine citée (R75). DECISION P1 finale = **NON_TESTEE**.
3. Comparaison EN BANDES et comparaison APPARIÉE donnent le même verdict — NON TESTÉ : la comparaison appariée n'étant jamais rendue, la condition de divergence de R84 n'est pas évaluable.
4. Le registre « 0 enreg. » de 237 et 238 reflète une absence de données — RÉFUTÉ (inférence vérifiée).
5. La réécriture de `metrics.json` peut être soumise sans relecture du squelette d'écriture — RÉFUTÉ : soumission suspendue à juste titre (R81/R82).
6. Contrôle de non-régression exigé (`gele_invariant_ok`, atol 1e-12) — POSÉ comme exigence de contrat, NON TESTÉ.
7. La session 080 a produit de nouvelles données expérimentales — RÉFUTÉ.

## Chapitre 10 — Question 081 : désignation de la suite et proposition 82 (mission 081, session de décision sans exécution)

**Structure et fonctionnement.** Pas une structure de réseau : session de décision (quota de développement 0, aucune nouvelle hypothèse). Bilan des acquis depuis les synthèses vivantes et le portif, relecture du code exécuté de 238 (EXPERIMENT_VALID, dossier `dev-20261201-094009-829896`), novelty-check sourcé des candidats finalistes, désignation du fil successeur et rédaction de la proposition 82 (livrable lançable par l'enchaîneur, corps encadré par `<!-- DEBUT PROPOSITION -->` / `<!-- FIN PROPOSITION -->`).

**Propriétés testées et résultats.**
1. Le design de l'expérience 238 peut produire une signature de la règle de cible — RÉFUTÉ (inférence vérifiée sur le CODE EXÉCUTÉ, `lire_resultats(238, voir_code=true)`) : `sep_f0 = 0.0 if support == 'nul' else |Xr@W0+b0|` est calculé AVANT la boucle de rejeu et ne dépend que du support ; sous `support == 'nul'`, `X_rep = zeros` ⇒ `Y_rep = 0` pour les deux cibles (figée et zéros) ; pour `bras == 'gele'`, `lr_eff = 0` annule toute mise à jour. La règle de cible est donc mécaniquement inerte dans trois des quatre bras.
2. `sep_f0` varie avec la règle de cible — RÉFUTÉ : identique (0.2968785490882756 / 0.5263921712011538 / 0.2304244145008081) pour cellule/gele/no_replay/cible_recalculee et pour figee/zeros à support iid (fenêtre graines 0–2 relue).
3. Un banc à signatures vérifiables (chaque facteur modifie au moins une colonne dédiée, contrôlée mécaniquement) est nécessaire pour la question 82 — VALIDÉ (inférence vérifiée) : relire 238 ne peut pas suffire.
4. La proposition 82 est écrite, complète et autonome (format canonique : marqueurs exacts, invariants numérotés, quota en toutes lettres) — VALIDÉ (livrable de session ; P1 SOUTENUE au tour final du Critique).
5. Le novelty-check de la proposition 82 est sourcé (deux sources [CLAIM_SUPPORTE] : Atkinson et al., Shin et al.) — VALIDÉ ; mais NON DÉFINITIF : sources non relues indépendamment par le Critique, van de Ven reste [URL_OK] non sourcée (réserve explicite de l'arbitre).
6. L'ambiguïté « granularité ∈ {par_graine, par_cellule} » de la proposition 82 est tranchée — NON CONCLUANT : variable d'ÉCRITURE des métriques vs variable de CALCUL de la consolidation ; réserve portée au contrat 10 points, à trancher par l'exécutant (risque de contraste bit-identique).
7. La session 081 a produit de nouvelles données expérimentales — RÉFUTÉ : quota 0/0, aucune soumission, aucun chiffre ; les acquis sont une désignation, une inférence vérifiée sur code et un novelty-check.
8. Deux inférences proposées en session ont été RETIRÉES (non réfutées, sans forme falsifiable) : « la 82 devrait trancher la dissociation » (prescription, pas prédiction mesurable) et « nul × courante coïncide avec nul × constante » (contenu conservé comme amendement A3 de la proposition : entrée de recalcul de la cible courante fixée a priori aux données originales non nulles).

## Acquis de méthode

- Validité à deux niveaux : EXECUTED_UNVALIDATED ≠ EXPERIMENT_VALID.
- Métriques pré-fusion obligatoires (035 P2/050). Témoins non dégénérés par construction. Contrats 10 points ; phases nommées comme dans le code et attestées. Anti-dispersion : quota, hypothèses interdites.
- Ratio à variance nulle = tautologique, jamais « appariement mesuré » (053).
- R76/R83 : deux bras bit-identiques sur toutes les graines = paramètre inerte, pas effet nul.
- R77 : contraste en régime non saturé (a=0) avec plancher gelé explicite.
- R75 : « non fait = non fait » — une vérification non aboutie n'est jamais présentée comme faite.
- R80 : relire le code exécuté avant de conclure au timeout ou à la réécriture d'un banc.
- R82 : dicter explicitement le squelette d'écriture des fichiers du harnais.
- Un novelty-check précède toute désignation ; un fil déjà tranché ne peut être proposé que pour tester coût, conditions, granularité ou interaction.
- Une prédiction de couverture doit être déclarée AVANT comparaison et dépend de la loss codée.
- Le compteur de quota se lit à l'outil, jamais au texte de mission.
- R86 : relire le CODE des deux bancs avant toute comparaison inter-bancs.
- R84 : distinguer comparaison EN BANDES et comparaison APPARIÉE par graine ; divergence → NON_CONCLUANTE.
- Un critère de clôture n'est évaluable que si le canal de lecture rend les métriques qu'il exige (080).
- Une session de décision ne produit aucun chiffre : ses acquis sont des désignations, corrections d'état, analyses structurelles de code et verdicts de novelty-check.
- (081) Avant de désigner un successeur qui « relit » un banc existant, vérifier sur le CODE EXÉCUTÉ que chaque facteur du plan peut produire une signature : un facteur câblé de façon inerte rend le design incapable de trancher (R86 appliqué à la conception, pas seulement à la comparaison).
- (081) Une variable de design nommée dans un contrat doit préciser si elle est variable d'ÉCRITURE (ce qu'on écrit dans les artefacts) ou de CALCUL (ce qui change le comportement du bras) : sans cela deux bras peuvent être bit-identiques et le contraste vide.

## Limites d'échelle et questions ouvertes

Échelle ≤64 neurones, 2 tâches. Ouverts : σ sur les cues nouveaux (pré-fusion, jamais exécuté) ; organisation acquise A2 (jamais exécutée) ; identité des prédictions ; boucle autonome / consolidation des acquis ; borne de dose du contenu nul (littérature non lue) ; discrimination de la zone « intermédiaire basse » de 076 ; **attribution support d'entrée vs règle de cible (question 080) : NON TESTÉE faute de canal de lecture des métriques d'appariement — l'axe se ferme sur une décision NON_TESTEE** ; couverture de mise à jour par bras (masque OU) non lue dans 237 ; témoin lr=0 non strictement apparié dans 237 ; couverture littéraire du support i.i.d. (INDÉTERMINÉE) ; **question 82 : proposition écrite mais non exécutée, avec deux réserves ouvertes (novelty-check non définitif, ambiguïté écriture/calcul de la granularité)**.
