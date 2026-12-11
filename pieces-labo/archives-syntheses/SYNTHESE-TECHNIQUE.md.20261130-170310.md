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
9. σ sur les cues nouveaux, pré-fusion — OUVERT.
10. Expérience 65 recevable — INVALIDE_METHODOLOGIQUEMENT.
11. sans_memoire isole le rétrécissement — RÉFUTÉ comme témoin (042).
12. Dépendance à l'initialisation de W — OUVERT.
13. Identité par graine 212/217/219 sur old_mse_brut (1000–1004 : 0.629810 / 0.463246 / 0.283323 / 0.173390 / 0.040458) — VALIDÉ comme constat ; comparaison inter-témoins à variance nulle, donc TAUTOLOGIQUE (053).
14. Rejeu des anciens entrant dans les POIDS en phase 2 du banc actuel — RÉFUTÉ par voir_code (212/219) : seuls les gradients des nouveaux cues touchent W (053).
15. Nom `metriques_post_fusion` correct — RÉFUTÉ : les `*_brut` sont pré-fusion (I2 ; motif 214/218).
16. Question 053 atteignable avec le banc actuel — RÉFUTÉ : développement neuf nécessaire (053).
17. Contraste à trois bras gele/contingent/non_contingent sur old_mse_brut — NON TESTÉ (hypothèses 179/180, contrat rédigé, aucune exécution ; P1/P2/P3 NON_TESTEES).
18. weight_delta nul en phase 2 pour le bras gele — NON TESTÉ (exigence de contrat 053).
19. grad_norm_ratio ≈1 comme preuve d'appariement — RÉFUTÉ : tautologique si renormalisation ; preuve = code lu (053).
20. decorrelation_non_contingent ≈0 comme résultat — RÉFUTÉ : attestation nécessaire, à mesurer avant renormalisation (053).

## Chapitre 2 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection de rang 8, six bras, B_o−B_u), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage spécifique des projecteurs (B_o−B_u) — INDÉTERMINÉ (−0,027, IC chevauchant zéro).
2. Révision contrôlée bat le gel (B_u−F) — VALIDÉ (−0,144).
3. La référence R domine — VALIDÉ (0,069).
4. Loi C, avantage spécifique — RÉFUTÉ (reddition D4).
5. Loi C, gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 3 — Réseau LIF à impulsions (64 neurones)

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

## Chapitre 4 — Structures historiques de recherche-ia (catalogue Codex)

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
39. Protocoles A2/B/C/E/F — protocole seulement, NON TESTÉ.
40. RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement, NON TESTÉ.

## Acquis de méthode

- Validité à deux niveaux : EXECUTED_UNVALIDATED ≠ EXPERIMENT_VALID.
- Métriques pré-fusion obligatoires (035 P2/050).
- Témoins non dégénérés par construction.
- Contrats 10 points ; phases nommées comme dans le code et attestées.
- Anti-dispersion : quota, hypothèses interdites.
- Ratio à variance nulle = tautologique, jamais « appariement mesuré » (053).

## Limites d'échelle et questions ouvertes

Échelle ≤64 neurones, 2 tâches. Ouverts : σ sur cues nouveaux (pré-fusion) ; identité des prédictions ; boucle autonome ; développement à trois bras de la mission 053 (rejeu entrant dans les poids).
