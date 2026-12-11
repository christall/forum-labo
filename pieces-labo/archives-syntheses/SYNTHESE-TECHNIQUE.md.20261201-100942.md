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
9. σ sur les cues nouveaux, pré-fusion — NON TESTÉ (jamais exécuté ; état confirmé par l'opérateur le 30/11, invariant I1 de la mission 077).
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
3. Un bras à contenu nul (β>0, table de zéros) est disponible dans `banc/` — RÉFUTÉ : décrire_experience('banc_quatre_bras.py') ne renvoie que quatre bras, aucune table de contenu ; le contraste exige du code nouveau (mission 076, tour 7).
4. Expérience 233 (banc cinq bras, bras contenu_nul, 8 graines, a ∈ {0 ; 0.5}) recevable — INVALIDE_METHODOLOGIQUEMENT (motif enregistré : poids `t`/`u`/`s` jamais modifiés après initialisation).
5. Expérience 232 recevable — NON CONCLUANT (EXECUTED_UNVALIDATED, sans bras contenu_nul).
6. Variante secondaire à norme initiale appariée discriminante — RÉFUTÉ (négatif propre) : `init_reseau(seed, a)` partagé entre bras, `ecart_relatif_norme` = 0.000000 partout, facteur d'échelle = 1.0 par construction — le secondaire ne discrimine rien dans ce design (exp 233).
7. Traçabilité par graine de 233 — RÉFUTÉ : colonne `seed` à None partout ; `melange_cues` ne consomme pas la graine → 8 graines = 8 initialisations, pas 8 scènes de cues.
8. Deux bras bit-identiques sur toutes les graines de 233 (principale vs secondaire) — VALIDÉ comme constat de paramètre inerte, pas d'effet nul (R76/R83).
9. Localisation du motif d'invalidité `t`/`u`/`s` (faux positif de déclaration vs vrai poids mort) — CAUSE ÉTABLIE (30/11, mission 078) : `poids_concernes` écrit en PROSE (« tous les poids, 400 pas ») et itéré caractère par caractère par le contrôle `apprentissage_reel` ; durci mécaniquement — `valider_contrat` refuse désormais toute valeur non-liste d'identifiants.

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
1. P01 persistance/transmission — VALIDÉ (étalon analytique).
2. P02 topologie A→B — VALIDÉ comme observation, aucun avantage fonctionnel.
3. P03 norme >1 prédit l'instabilité — RÉFUTÉ.
4. P04 voisinage spatial — RÉFUTÉ.
5. N01 trois cellules gardent un signe — VALIDÉ (bistabilité protège du bruit diffus).
6. P05 association Hebb — VALIDÉ (étalon déterministe).
7. P06 delta + rejeu — VALIDÉ.
8. P07 protéger des poids/directions — VALIDÉ sur ce sous-espace.
9. P08 crédit synaptique — VALIDÉ (portée limitée).
10. P09 gel par importance — NON CONCLUANT pour la protection.
11. P13 calendrier appris — VALIDÉ sur ce compromis.
12. P10 réservoir + ridge — VALIDÉ pour le décodage.
13. P11 projection transfère — VALIDÉ.
14. P12 registres à décalage — VALIDÉ au délai programmé.
15. N02 lecture conjointe — VALIDÉ (spécialisation fournie).
16. N03 porte apprise — VALIDÉ (score bilinéaire).
17. N04 RNN/GRU témoins — VALIDÉ comme témoin.
18. N05 témoins d'écriture + Bayes — VALIDÉ sous la loi du banc.
19. N06 recalibrage en ligne — VALIDÉ dans le mélange spécifié.
20. N07 protéger ou rejouer — VALIDÉ (compromis).
21. N08 banque de politiques — VALIDÉ pour la conservation.
22. N09 même porte, plusieurs repères — VALIDÉ si orientation informative.
23. N10 sonder avant de choisir — RÉFUTÉ (critère primaire).
24. S01 table factorisée + BFS — VALIDÉ.
25. S02 induction de règles — VALIDÉ dans la grammaire.
26. S03 sonde payée — VALIDÉ (compromis).
27. S04 journal épisodique + rejeu — VALIDÉ.
28. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert.
29. S06 réviser sa confiance — NÉGATIF pour le critère primaire.
30. S07 petit graphe de détecteurs — VALIDÉ pour la sélection.
31. S08 allouer un bit de mémoire — VALIDÉ, échec de diagnostic sous bruit.
32. D01 modèle du monde + énumération — VALIDÉ comme référence.
33. D02 mot d'actions observé — VALIDÉ comme témoin.
34. D03 substitution — VALIDÉ ; hypothèse q — RÉFUTÉ.
35. Explication spectrale du cycle 003 — RÉFUTÉ.
36. Attribution rejeu/projecteur au crédit synaptique — INVALIDE_METHODOLOGIQUEMENT.
37. Campagnes 007-A/007-B — preuve locale insuffisante.
38. Entrées externes L06/L07 — non auditées, non citables.
39. Protocoles A2/B/C/E/F — protocole seulement, NON TESTÉ. A2 (organisation acquise) : jamais exécuté, état confirmé par l'opérateur le 30/11 (I1 de la mission 077).
40. RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement, NON TESTÉ.
