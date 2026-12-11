# Synthèse technique — acquis de recherche (labo)

## Chapitre 1 — Réseau tanh 6→2 avec mémoire externe clé-valeur fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, puis table clé→valeur remplie des paires de A ; phase 2 sur B avec sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`. Banc `protection_kv_durci.py`.

**Propriétés testées et résultats.**
1. La mémoire protège la SORTIE post-fusion — VALIDÉ (212/213/217).
2. La mémoire protège les POIDS (old_mse_brut) — RÉFUTÉ (036, 050).
3. L'identité des prédictions dépend du contenu de la table — VALIDÉ (026, 037).
4. Le contenu agit à présence égale — VALIDÉ (028 P1).
5. Le contraste pré/post-fusion est recevable — VALIDÉ (041 P1).
6. À λ=1 la lecture mémoire est quasi parfaite — VALIDÉ (217).
7. Le gain de rétention décroît avec a — RÉFUTÉ (65/68).
8. σ inerte sur les cues d'apprentissage — RÉFUTÉ.
9. σ sur les cues nouveaux, pré-fusion — NON TESTÉ.
10. Expérience 65 recevable — INVALIDE_METHODOLOGIQUEMENT.
11. sans_memoire isole le rétrécissement — RÉFUTÉ comme témoin (042).
12. Dépendance à l'initialisation de W — OUVERT.
13. Identité par graine 212/217/219 sur old_mse_brut — VALIDÉ comme constat ; comparaison inter-témoins TAUTOLOGIQUE (053).
14. Rejeu des anciens entrant dans les POIDS en phase 2 du banc actuel — RÉFUTÉ par voir_code (212/219).
15. Nom `metriques_post_fusion` correct — RÉFUTÉ : les `*_brut` sont pré-fusion.
16. Question 053 atteignable avec le banc actuel — RÉFUTÉ.
17. Contraste à trois bras gele/contingent/non_contingent sur old_mse_brut — VALIDÉ (exp 228, hypothèse 195).
18. weight_delta nul en phase 2 pour le bras gele — NON TESTÉ.
19. grad_norm_ratio ≈1 comme preuve d'appariement — RÉFUTÉ (tautologique).
20. decorrelation_non_contingent ≈0 comme résultat — RÉFUTÉ (attestation nécessaire).
21. Contraste en régime NON saturé (a=0) avec plancher gelé — VALIDÉ (073quater ; R77).
22. Coût d'acquisition mesuré sur le même design (P2) — VALIDÉ (073quater).
23. Le levier λ est un curseur monotone de rétention — RÉFUTÉ (exp 72 : old_mse non monotone en λ).
24. `mem_access_ops` mesure un coût opératoire différenciant — RÉFUTÉ : constante (12.0) sur toutes graines, tous λ, tous témoins (exp 72).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS (contingent vs non_contingent à norme L2 égale)

**Structure et fonctionnement.** `banc_quatre_bras.py` : quatre bras (`gele`, `no_replay`, `contingent`, `non_contingent`), phase 2 avec rejeu des anciens entrant réellement dans W ; `non_contingent` = cibles négatées, aucune table de contenu. Métrique principale : `old_mse_brut`.

**Propriétés testées et résultats.**
1. Le rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (exp 228, 073quater).
2. Le bras `gele` sert de plancher explicite en régime non saturé (a=0) — VALIDÉ (073quater).
3. Un bras à contenu nul (β>0, table de zéros) est disponible dans `banc/` — RÉFUTÉ (076, tour 7).
4. Expérience 233 recevable — INVALIDE_METHODOLOGIQUEMENT (poids t/u/s jamais modifiés).
5. Expérience 232 recevable — NON CONCLUANT (EXECUTED_UNVALIDATED).
6. Variante secondaire à norme initiale appariée discriminante — RÉFUTÉ (négatif propre) : `ecart_relatif_norme` = 0.000000.
7. Traçabilité par graine de 233 — RÉFUTÉ : colonne `seed` à None.
8. Deux bras bit-identiques sur toutes les graines de 233 — VALIDÉ comme constat de paramètre inerte (R76/R83).
9. Localisation du motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE ; `valider_contrat` refuse désormais toute valeur non-liste.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection de rang 8, six bras, B_o−B_u), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage spécifique des projecteurs (B_o−B_u) — INDÉTERMINÉ (−0,027, IC chevauchant zéro).
2. Révision contrôlée bat le gel (B_u−F) — VALIDÉ (−0,144).
3. La référence R domine — VALIDÉ (0,069).
4. Loi C, avantage spécifique — RÉFUTÉ (reddition D4).
5. Loi C, gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation globale M, mémoire KV optionnelle (λ=0,5), tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants sur old_mse_brut — RÉFUTÉ (029).
2. Méta-appris bat réglé à budget égal — RÉFUTÉ (025).
3. La grille de validation bouge m — VALIDÉ (025).
4. Budget égal garanti — VALIDÉ (audit 025).
5. sans_memoire teste un contraste — RÉFUTÉ comme témoin (031).
6. La métrique post-fusion mesure la rétention — RÉFUTÉ (024bis).
7. --graine_debut paramétrable — VALIDÉ (031).
8. σ_mem croisable à témoin fixé — VALIDÉ (031).

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex (cellules, plasticité, réservoirs, portes, systèmes symboliques, planificateurs). Détail des 40 propriétés : voir le CATALOGUE-STRUCTURES-NEURONALES.md ; résultats inchangés.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ (étalon analytique).
2. P03 norme >1 prédit l'instabilité — RÉFUTÉ.
3. P09 gel par importance — NON CONCLUANT pour la protection.
4. N10 sonder avant de choisir — RÉFUTÉ (critère primaire).
5. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert.
6. S06 réviser sa confiance — NÉGATIF pour le critère primaire.
7. Entrées externes L06/L07 — non auditées, non citables.
8. Protocoles A2/B/C/E/F — NON TESTÉS ; A2 jamais exécuté.
9. RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement, NON TESTÉ.

## Chapitre 6 — Banc 240 : plan factoriel support d'entrée × règle de cible (mission 084)

**Structure et fonctionnement.** Banc neuf (084) sur modèle tanh 6→2, sans générateur. Facteurs `--support {iid, nul}` × `--cible {courante, figee, zeros}`, plus `--volume`, témoins `gele`, `no_replay`, `nul_recalculee`. Clé `bras|support|cible|seed`. Métriques : `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Expérience 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare l'effet du support de celui de la règle de cible — RÉFUTÉ : deux cellules par support sont des doublons mécaniques ; séparabilité non identifiable.
2. `gele` et `no_replay` sont deux témoins distincts — RÉFUTÉ : identiques bit-pour-bit sur les 8 graines `iid|courante` ; nuancé en 087 : redondance FONCTIONNELLE, non structurelle.
3. `nul_recalculee` est indépendant de `nul|courante` — RÉFUTÉ : identiques au chiffre sur les 4 graines nul visibles.
4. À support nul, seule la voie W2/b2 bouge (W1 inerte, `db1 ≠ 0`) — VALIDÉ par calcul de gradient sur le code relu.
5. La règle « courante » est une auto-distillation en ligne — RÉFUTÉ : `y_rep` calculé AVANT la boucle, cible figée.
6. L'érosion sous `iid|courante` contredit Atkinson/Shin — RÉFUTÉ : prémisse tombée, inférence rejetée.
7. `lr_eff_count` moyen (0.533333) mesure la cellule `(iid,courante)` — RÉFUTÉ : agrège 8 runs actifs et 16 enregistrements à 0 ; 0.875466 n'est la moyenne d'aucune condition (R90).
8. `ops_rule` mesure un coût différenciant — RÉFUTÉ : constant (= 8) dès `lr_eff>0`, et non rendu par `lire_resultats`.
9. Les quatre blocs sont instrumentés séparément — RÉFUTÉ : aucun delta par bloc exposé.
10. `atol_nul_recalculee` (≈44.8) est falsifiable — RÉFUTÉ : max `old_mse` observé 8.77, différences typiques 0–2.5 ; témoin décoratif (R91).
11. Le classement des règles est stable de graine en graine — RÉFUTÉ.
12. Les valeurs `old_mse` > 1 (8.77, 10.42, 11.76) sont des résultats citables — NON CONCLUANT.
13. `compute_interaction` calcule l'interaction sur la bonne variable — RÉFUTÉ : clés par défaut pour les témoins et calcul sur `new_mse`.
14. La redondance `nul|courante ≡ nul|nul_recalculee` est vérifiée sur l'artefact entier — NON CONCLUANT : fenêtre 60/72 (R85).
15. La fin du code exécuté de 240 est lue — NON TESTÉ : 1939 car. sur 9939 non lues.
16. Deux relances filtrées sur `temoins` rendent des données — NON CONCLUANT : retours vides (R79).
17. Décision P1 de 084 — NON_CONCLUANTE (Critique).

## Chapitre 7 — Novelty-check littérature (missions 077, 079–089)

**Structure et fonctionnement.** Travail bibliographique sourcé avant toute désignation de question successeur (I2) : candidats de 077–085, cadrage TOST (086), cadrage de la proposition 088 (087), cadrage de la proposition 090 (089). En 088 : aucune recherche nouvelle. En 089 : 10 recherches web, 13 vérifications de ressources, les deux [URL_OK] du tour 3 élevées en [CLAIM_SUPPORTE] au tour 4 (R98).

**Propriétés testées et résultats.**
1. L'existence du pseudo-rehearsal protège contre l'oubli catastrophique — ÉTABLI depuis 1995 (Robins) : le SENS ne peut plus être reproposé seul.
2. La protection du pseudo-rehearsal est plus faible que le replay à vraie distribution — ÉTABLI (synthèse Brenndoerfer).
3. La borne de dose du contenu nul est tranchée par la littérature — NON CONCLUANT : sources en HTTP 403 (R75).
4. Mix-CD (NAACL Findings 2025) couvre la borne minimale de contenu — RÉFUTÉ.
5. Le candidat (a) « organisation acquise » est un territoire vierge — RÉFUTÉ : travaux 2025 adjacents non lus → nouveauté INDÉTERMINÉE.
6. Le candidat (b) σ sur cues nouveaux est couvert — RÉFUTÉ : aucune couverture → INDÉTERMINÉE.
7. Le candidat (d) recadré en interaction volume × nature de la couverture — RETENU comme finaliste.
8. La désignation de (d) repose sur un biais de disponibilité — RÉFUTÉ comme argument.
9. Pseudo-rehearsal et règle « cible = sortie courante » sont établis (079) — ÉTABLI [CLAIM_SUPPORTE] (Atkinson et al. ; Li & Hoiem).
10. La dissociation support d'entrée × règle de cible est tranchée par la littérature — RÉFUTÉ : fil OUVERT.
11. La couverture du support d'échantillonnage i.i.d. est établie — NON CONCLUANT (R75).
12. Claim restreint I7 de 080 — VALIDÉ.
13. (081) La règle de cible est un levier distinct du support d'entrée chez Atkinson et al. — [CLAIM_SUPPORTE] ; la source ne rapporte PAS le croisement.
14. (081) La littérature connaît des cibles générées dynamiquement par un réseau mémoire distinct — [CLAIM_SUPPORTE] (Shin et al.).
15. (081) Li & Hoiem peut servir de source du « sens de l'effet » du pseudo-rehearsal — RÉFUTÉ : c'est LwF.
16. (081) Le novelty-check de 082 atteint le seuil I2 sans réserve — NON CONCLUANT.
17. (083) Le SENS de l'effet « cible soft > cible dure » est déjà établi — ÉTABLI (Hinton, Vinyals & Dean).
18. (083) Les cibles du replay se discutent par scénario d'apprentissage continu — ÉTABLI (van de Ven et al.).
19. (083) Les supports d'entrée du replay sont couverts — ÉTABLI (Atkinson & McCane ; Atkinson et al.).
20. (083) La revue des régularisations indépendantes des données (OpenReview) est citable — RÉFUTÉ : HTTP 403.
21. (083) Le novelty-check de la proposition 084 est sourcé au sens de I2 — VALIDÉ.
22. (084) La prémisse « les méthodes documentées gèlent les cibles pendant le fine-tuning » est supportée — RÉFUTÉ.
23. (084) Aucune ressource nouvelle proposée ni vérifiée pendant 084 — constat.
24. (085) La dose/budget de rejeu est une variable d'étude explicite — ÉTABLI [CLAIM_SUPPORTE] : Brignac et al. ; Chaudhry et al.
25. (085) Le coût/budget de rejeu est découplable de la taille du buffer — ÉTABLI [CLAIM_SUPPORTE] : Fedus et al. ; Watch Your Step.
26. (085) Une dose de rejeu élevée ne protège pas nécessairement davantage — ÉTABLI [CLAIM_SUPPORTE] : GRASP ; Replay Can Provably Increase Forgetting.
27. (085) Le fil « dose → protection » peut être reproposé pour le seul SENS — RÉFUTÉ : borné par la littérature ; seule reste ouverte la granularité.
28. (085) Le principe d'une consolidation offline (« sleep ») est vierge — RÉFUTÉ : arXiv:2606.03979 et Scixa [URL_OK] couvrent le principe.
29. (085) Le croisement « entrée vraie × cible distillée » existe comme méthode — ÉTABLI au niveau du principe (van de Ven et al.) ; reste le croisement systématique à coût apparié.
30. (085) Robins 1995 est citable comme ressource vérifiée — RÉFUTÉ : HTTP 403 (R75).
31. (085) Le novelty-check de la proposition 086 est sourcé au sens de I2 — VALIDÉ : quatre [CLAIM_SUPPORTE] + deux [URL_OK].
32. (085) La pièce ferme de 085 est exploitable par l'enchaîneur — RÉFUTÉ : LIVRABLE_HOLD, `final_format` multiples_debuts/multiples_fins, DRIFT_MAJOR (R92).
33. (086) Les TOST opérationnalisent un critère d'équivalence — SOURCE LOCALISÉE [URL_OK] (Lakens 2017, dépôt TU/e) ; lecture complète NON faite.
34. (086) Le critère d'effondrement exigé par I7 est opérationnalisé — NON CONCLUANT : inférence OUVERTE.
35. (087) L'oubli n'est pas uniforme entre les paramètres — ÉTABLI [CLAIM_SUPPORTE] (Zhao et al., ICML 2023) : le SENS ne peut plus être reproposé seul.
36. (087) L'oubli se localise dans la couche de sortie — ÉTABLI [CLAIM_SUPPORTE] (Lesort, George & Rish) ; reste ouvert : la granularité sur notre banc.
37. (087) Le TOST est citable comme procédure à bornes dérivées d'un SESOI — [CLAIM_SUPPORTE] (Lakens 2017 dépôt TU/e ; Lakens, Scheel & Isager 2018) ; SAGE reste 403.
38. (087) Une note secondaire (papernotes.org, ICLR 2026) peut fonder un claim — RÉFUTÉ : [URL_OK] seulement.
39. (087) Le novelty-check de la proposition 088 satisfait I2 — VALIDÉ.
40. (088) Une ressource nouvelle a été proposée ou vérifiée pendant 088 — RÉFUTÉ : aucune ressource, 0 recherche web.
41. (089) L'oubli se mesure comme chute de performance sur tâche ancienne, pas comme déplacement de poids — ÉTABLI [CLAIM_SUPPORTE] (Kirkpatrick et al. 2017, arXiv:1612.00796 ; Kemker et al. 2018, PDF AAAI ; synthèse d'évaluation en apprentissage continu BWT/FWT).
42. (089) Le SENS « couches hautes oublient plus, couches basses restent stables » est établi dans la littérature — ÉTABLI [CLAIM_SUPPORTE] (Ramasesh, Lewkowycz & Dyer, arXiv:2007.07400 ; Emergent Mind « Layer Freezing » ; pratique LLRD, mbrenndoerfer.com ; Zhao et al. 2023).
43. (089) Un profil d'érosion fonctionnelle (`old_mse`) par bloc à dose appariée est établi dans la littérature consultée — RÉFUTÉ : aucune source trouvée dans le corpus t1–t4 ; fil OUVERT (absence notée ; non trouvée ≠ inexistante).
44. (089) Un delta de poids seul est un proxy suffisant de l'érosion fonctionnelle — RÉFUTÉ : UPGD (arXiv:2404.00781) rapporte une corrélation faible de la magnitude des poids à l'utilité vraie → l'instrument `old_mse`/`new_mse` par bras est nécessaire, non optionnel (inférence VÉRIFIÉE, convergence indépendante des trois agents).
45. (089) Le SESOI d'un TOST doit être justifié indépendamment des données qu'il contrôle — ÉTABLI [CLAIM_SUPPORTE] (Lakens 2017, primer PMC ; Lakens, Scheel & Isager, tutoriel OSF) : bornes fixées à l'avance, puissance déclarée avant exécution.
46. (089) Le novelty-check de la proposition 090 satisfait I2 — VALIDÉ : au moins deux sources citables par candidat retenu, citées dans la proposition.
47. (089) Le fil 090 a un appel d'audience pratique fort — RÉFUTÉ : la justification honnête est méthodologique (inférence VÉRIFIÉE : SENS établi, pratique LLRD opérationnelle, profil par bloc à dose appariée non établi).
48. (089) Deux sources [URL_OK] peuvent servir d'état terminal d'un novelty-check — RÉFUTÉ : élévation exigée et faite (R98).
