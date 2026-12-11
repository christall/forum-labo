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

## Chapitre 8 — Désignation de la suite et cadre de la proposition 086 (mission 085)

**Structure et fonctionnement.** Session de décision à quota 0, sans expérience ni hypothèse nouvelle : bilan tiré des sources vivantes et du registre, novelty-check sourcé des finalistes, désignation d'un fil successeur, rédaction de la proposition 086.

**Propriétés testées et résultats.**
1. Le bilan de 085 est tiré des sources vivantes et non d'un état figé (I1) — VALIDÉ.
2. Le fil « consolidation / boucle autonome » reste un candidat finaliste — RÉFUTÉ : principe déjà couvert (chap. 7 prop. 28).
3. Le fil retenu est « chaque facteur laisse une trace mesurable non dupliquée + coût réellement appliqué par bloc », croisé avec la dose — DÉSIGNÉ.
4. Le versant comparatif « le successeur le plus rentable » est une inférence établie — RÉFUTÉ : RETIRÉE par son auteur.
5. L'inférence « le décalage texte-encadré / consensus est résorbable par l'étape 0 de 086 » est recevable — RÉFUTÉ : RETIRÉE.
6. La proposition 086 a été rédigée comme livrable lançable — VALIDÉ au contenu ; INVALIDE_METHODOLOGIQUEMENT quant à la forme (marqueurs dupliqués).
7. Le novelty-check de 086 satisfait I2 — VALIDÉ : six sources citables dont quatre [CLAIM_SUPPORTE].
8. Décision P1 de 085 — NON_CONCLUANTE ; gate LIVRABLE_HOLD (DRIFT_MAJOR).
9. Aucune expérience exécutée en 085 — CONSTAT : quota 0 ; coût 0.7482 USD.

## Chapitre 9 — Mission 086 : proposition 086 soumise au jugement (session de décision, quota 0)

**Structure et fonctionnement.** Session de décision à quota 0, sans expérience ni chiffre nouveau. Modèle canonique en mode DÉGRADÉ ; arbitre LLM indisponible (repli déterministe) — jugements sur contrôles déterministes seuls.

**Propriétés testées et résultats.**
1. La proposition 086 est jugée lançable par les trois rôles — VALIDÉ comme décision rendue : 20 SOUTENUE sur 21.
2. La décision P1 de 086 est enregistrée comme SOUTENUE par le gate — RÉFUTÉ : statut final LIVRABLE_REJECTED.
3. Le gate final de 086 est franchi — RÉFUTÉ : LIVRABLE_REJECTED (`drift` = DRIFT_MAJOR ; inférence non résolue LEGAL_REGULATORY, inf-1-Concepteur-1).
4. La session 086 est alignée sur la question active — RÉFUTÉ : DRIFT_MAJOR consigné alors que `active_question` passe.
5. L'inférence « 086 lançable seulement si le contrat définit `cout_ops` avant code, nomme le mécanisme d'écart de coût à dose égale, distingue gel sélectif de dose 0, déclare le critère loi vs famille de lois » — OUVERTE (LEGAL_REGULATORY), bloque le gate.
6. L'inférence « critère d'effondrement à opérationnaliser + séparation réapprentissage / rééquilibrage par support » — OUVERTE (OPERATIONAL).
7. L'inférence « dissociation coût/support déjà spécifiée si `cout_ops` compte les poids réellement modifiés » — OUVERTE, RÉOUVERTE.
8. L'inférence « 086 doit (i) recalcul en ligne, (ii) compter les écritures appliquées, (iii) déclarer la puissance du TOST avant exécution » — VÉRIFIÉE pour (i) seulement. Fenêtre : 8000/9939 caractères.
9. L'inférence « la borne doit être dérivée du run à blanc » — VÉRIFIÉE : `atol_nul_recalculee` = 44.8 calculée avant `init_weights`, max observé 8.77 (R91).
10. Aucune expérience exécutée en 086 — CONSTAT ; le run à blanc reste NON TESTÉ.
11. La couverture des preuves de 086 est suffisante — NON CONCLUANT : une seule expérience valide relue (240).
12. Coût de la session 086 — CONSTAT : 0.4971 USD (58 appels modèles, 1 recherche web, 0 échec).

## Chapitre 10 — Mission 087 : désignation de la suite et proposition 088 (session de décision, quota 0)

**Structure et fonctionnement.** Session de désignation à quota 0 : aucune expérience exécutée, aucune hypothèse nouvelle, aucun chiffre nouveau. Bilan à partir des sources vivantes, novelty-check sourcé (13 recherches web, 19 vérifications), désignation du fil successeur, rédaction de la proposition 088 encadrée. Fil désigné : granularité de l'oubli (tête vs corps, delta par bloc) à dose appariée, TOST à borne dérivée du run à blanc.

**Propriétés testées et résultats.**
1. Le bilan de 087 est tiré des synthèses vivantes et du registre (I1) — VALIDÉ.
2. Un fil déjà tranché peut être reproposé pour son seul SENS — RÉFUTÉ : non-uniformité (Zhao et al.) et localisation dans la couche de sortie (Lesort et al.) établies.
3. Le candidat « granularité de l'oubli tête vs corps, delta par bloc » est retenu — DÉSIGNÉ.
4. Le novelty-check de la proposition 088 atteint le seuil I2 — VALIDÉ : Zhao et al. et Lesort et al. [CLAIM_SUPPORTE] ; Lakens 2017/2018 pour le TOST.
5. La version journal de Lakens 2017 (SAGE) est citable — RÉFUTÉ : HTTP 403.
6. La note « Heads Collapse, Features Stay » peut fonder un claim — RÉFUTÉ : [URL_OK] seulement.
7. La proposition 088 est écrite, complète et autonome — VALIDÉ.
8. Le corps de la proposition 088 est encadré exactement une fois par les marqueurs (R92) — VALIDÉ.
9. Décision P1 de 087 — SOUTENUE (Critique) ; gate LIVRABLE_OK, DRIFT_NONE.
10. Le gate final de 087 est franchi — VALIDÉ ; `couverture_preuves` = N_A.
11. Une inférence est restée non résolue en 087 — RÉFUTÉ : aucune inférence déclarée.
12. La correction de session 8 sur `gele` vs `no_replay` est une redondance structurelle — RÉFUTÉ : FONCTIONNELLE.
13. La couverture des preuves de 087 est complète — NON CONCLUANT : une seule expérience valide relue (235).
14. Une expérience a été exécutée en 087 — RÉFUTÉ : quota 0 ; coût 0.6696 USD.
15. Le Model Guardian garantit l'absence de violations subtiles — NON CONCLUANT : garde déterministe et conservateur.

## Chapitre 11 — Mission 088 : la borne d'équivalence interne est-elle effectivement confrontée ? (session de décision, aucune expérience nouvelle)

**Structure et fonctionnement.** Session consacrée à la question 088 : banc à quatre blocs W1, b1, W2, b2 instrumentés séparément ; dose = learning rate du seul bloc ciblé à nombre de pas constant ; rétention `old_mse` ; coût apparié au point d'application ; borne d'équivalence interne au run effectivement confrontée. Objet : bilan I1 sur les sources vivantes, phase 0 de relecture (234, 238, 239, 240 avec `voir_code=true`), contrat 10 points, soumission de développement, lecture des résultats, verdict I8. Modèle canonique en mode DÉGRADÉ. Aucune ressource proposée ni vérifiée ; 0 recherche web.

**Propriétés testées et résultats.**
1. La question 088 est tranchée par la session — NON CONCLUANTE : trois maillons vérifiés en valeurs, le quatrième (confrontation effective de la borne) confronté in silico mais d'issue invérifiable, σ non conforme à I5 ; P1 finale NON_CONCLUANTE (Concepteur) après 18 décisions.
2. Un canal de `lire_resultats` rend les colonnes de la borne (`confrontations`/σ/`sesoi`) — RÉFUTÉ : 45/45 lignes relues en mode par graine sans ces colonnes, demandées par nom et absentes ; erreur mécanique sur `series=confrontations` (`_labo_series.jsonl` absent).
3. La σ du code est celle exigée par I5 (σ inter-graines du run, hors bras testé, non empruntée) — RÉFUTÉ : divergence lettre/esprit consignée par trois agents (Critique t7, Documentaliste t8, relecture de code du Concepteur).
4. La borne est recalculée ET confrontée dans le même code — NON CONCLUANT : confrontation présente in silico mais d'issue invérifiable par tout canal ; R96 non satisfaite en valeurs.
5. La session a produit une expérience nouvelle ou un chiffre nouveau — RÉFUTÉ : aucune expérience exécutée, aucune hypothèse nouvelle ; seules 241 et 243 relues.
6. La couverture des preuves de 088 est complète — NON CONCLUANT : 2 expériences valides relues (241, 243) ; 22 expériences valides ni relues ni écartées (R85).
7. La reprise est la seule voie restante pour trancher la question 088 — INFÉRENCE OUVERTE (OPERATIONAL, inf-8-Concepteur-1) : elle bloque le gate final ; critère de clôture listé (σ hors bras testé, confrontation des deux moitiés de grille lr_reste=0.1 et 0.01, neutralisation du cas dégénéré sesoi=0 (R96), écriture de σ/sesoi/borne_violee dans `rows`).
8. Le gate final de 088 est franchi — RÉFUTÉ : LIVRABLE_HOLD ; 13 composants PASS, `couverture_preuves` N_A, mais `inference_validation` = HOLD.
9. La session 088 est alignée sur la question active — VALIDÉ : `drift` = DRIFT_NONE.
10. Le revirement du Concepteur (acceptation des corrections I5 du Critique t7 et du Documentaliste t8) supprime la contradiction de sa position t7 — VALIDÉ ; tension t7-t8 résolue en valeurs sans proclamer la cause exacte dans le schéma (R85).
11. Le verdict NON_CONCLUANTE est conforme à I8 — VALIDÉ : il subordonne la clôture à la reprise et ne déguise pas une absence de mesure en résultat.
12. Coût de la session 088 — CONSTAT : 0.7876 USD (85 appels modèles ; 0 recherche web ; 0 échec) ; coût cumulé 54.6699 USD sur 103 sessions.
13. Le Model Guardian garantit l'absence de violations subtiles en 088 — NON CONCLUANT : garde déterministe et conservateur.
