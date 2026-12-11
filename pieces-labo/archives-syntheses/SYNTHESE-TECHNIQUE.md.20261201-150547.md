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

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex (cellules, plasticité, réservoirs, portes, systèmes symboliques, planificateurs). Détail des 40 propriétés : voir le CATALOGUE-STRUCTURES-NEURONALES.md ; résultats inchangés depuis la synthèse précédente.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ (étalon analytique).
2. P03 norme >1 prédit l'instabilité — RÉFUTÉ.
3. P09 gel par importance — NON CONCLUANT pour la protection.
4. N10 sonder avant de choisir — RÉFUTÉ (critère primaire).
5. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert.
6. S06 réviser sa confiance — NÉGATIF pour le critère primaire.
7. Entrées externes L06/L07 — non auditées, non citables.
8. Protocoles A2/B/C/E/F — NON TESTÉS ; A2 (organisation acquise) jamais exécuté.
9. RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement, NON TESTÉ.

## Chapitre 6 — Banc 240 : plan factoriel support d'entrée × règle de cible (mission 084)

**Structure et fonctionnement.** Banc neuf (084) sur modèle tanh 6→2 (≤64 neurones, 2 tâches), sans générateur. Facteurs : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, plus `--volume`, avec témoins `gele`, `no_replay`, `nul_recalculee`. Enregistrement par clé `bras|support|cible|seed`. Métriques : `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Expérience 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare l'effet du support de celui de la règle de cible — RÉFUTÉ : deux « cellules » par support sont des doublons mécaniques ; séparabilité non identifiable.
2. `gele` et `no_replay` sont deux témoins distincts — RÉFUTÉ : identiques bit-pour-bit sur les 8 graines de `iid|courante` (même ternaire `lr_eff=0`) ; nuancé en 087 : redondance FONCTIONNELLE (états identiques, poids inchangés), non structurelle.
3. `nul_recalculee` est indépendant de `nul|courante` — RÉFUTÉ : identiques au chiffre sur les 4 graines nul visibles (cible partagée).
4. À support nul, seule la voie W2/b2 bouge (W1 inerte, `db1 ≠ 0`) — VALIDÉ par calcul de gradient sur le code relu.
5. La règle « courante » est une auto-distillation en ligne — RÉFUTÉ : `y_rep` calculé AVANT la boucle, cible figée.
6. L'érosion sous `iid|courante` contredit Atkinson/Shin — RÉFUTÉ : prémisse tombée (prop. 5), inférence rejetée.
7. `lr_eff_count` moyen (0.533333) mesure la cellule `(iid,courante)` — RÉFUTÉ : agrège 8 runs actifs (1.6) et 16 enregistrements à 0 ; 0.875466 n'est la moyenne d'aucune condition (R90).
8. `ops_rule` mesure un coût différenciant — RÉFUTÉ : `+= N_ENTREES·N_SORTIES` (= 8) constant dès `lr_eff>0`, et non rendu par `lire_resultats`.
9. Les quatre blocs (W1, b1, W2, b2) sont instrumentés séparément — RÉFUTÉ : aucun delta par bloc exposé.
10. `atol_nul_recalculee` (≈44.8) est falsifiable — RÉFUTÉ : max `old_mse` observé 8.77, différences typiques 0–2.5 ; témoin décoratif (R91).
11. Le classement des règles est stable de graine en graine — RÉFUTÉ.
12. Les valeurs `old_mse` > 1 (8.77, 10.42, 11.76) sont des résultats citables — NON CONCLUANT : signalées suspectes, non citées.
13. `compute_interaction` calcule l'interaction sur la bonne variable — RÉFUTÉ : clés par défaut `(iid, courante)` pour les témoins et calcul sur `new_mse`.
14. La redondance `nul|courante ≡ nul|nul_recalculee` est vérifiée sur l'artefact entier — NON CONCLUANT : fenêtre 60/72, 12 lignes non lues (R85).
15. La fin du code exécuté de 240 est lue — NON TESTÉ : 1939 car. sur 9939 non lues.
16. Deux relances filtrées sur `temoins` rendent des données — NON CONCLUANT : retours vides (R79).
17. Décision P1 de 084 — NON_CONCLUANTE (Critique).

## Chapitre 7 — Novelty-check littérature du pseudo-rehearsal / contenu nul / replay / granularité (missions 077, 079–081, 083–087)

**Structure et fonctionnement.** Travail bibliographique sourcé conduit avant toute désignation de question successeur (invariant I2). Fil historique : candidats (a) organisation acquise, (b) σ sur cues nouveaux, (c) consolidation / boucle autonome, (d) successeur direct de 076 ; puis dissociation support d'entrée × règle de cible (079–081) ; puis candidats de la proposition 084 (083–084) ; en 085, candidats de la proposition 086 (dose/budget de rejeu ; consolidation ; trace mesurable × coût réel) ; en 086, cadrage méthodologique du critère d'effondrement (TOST) ; en 087, cadrage de la proposition 088 (granularité de l'oubli tête vs corps, TOST).

**Propriétés testées et résultats.**
1. L'existence du pseudo-rehearsal protège contre l'oubli catastrophique — ÉTABLI depuis 1995 (Robins, *Connection Science*) : le SENS de l'effet ne peut plus être reproposé seul (I2).
2. La protection du pseudo-rehearsal est plus faible que le replay à vraie distribution — ÉTABLI (synthèse Brenndoerfer) ; désavantage de couverture admis.
3. La borne de dose du contenu nul est tranchée par la littérature — NON CONCLUANT : sources en HTTP 403, [URL_NON_CONFIRMEE] (R75).
4. La sélection d'échantillons sous budget de forward passes (Mix-CD, NAACL Findings 2025) couvre la borne minimale de contenu — RÉFUTÉ.
5. Le candidat (a) « organisation acquise » est un territoire vierge — RÉFUTÉ : travaux 2025 adjacents [URL_OK] non lus → nouveauté INDÉTERMINÉE.
6. Le candidat (b) σ sur cues nouveaux est couvert — RÉFUTÉ : aucune couverture obtenue → nouveauté INDÉTERMINÉE.
7. Le candidat (d) recadré en interaction volume × nature de la couverture — RETENU comme finaliste.
8. La désignation de (d) repose sur un biais de disponibilité — RÉFUTÉ comme argument.
9. Pseudo-rehearsal et règle « cible = sortie courante » sont établis (079) — ÉTABLI [CLAIM_SUPPORTE] (Atkinson et al., arXiv:1812.02464v6 ; Li & Hoiem, arXiv:1606.09282).
10. La dissociation support d'entrée × règle de cible est tranchée par la littérature — RÉFUTÉ : le fil reste OUVERT.
11. La couverture du support d'échantillonnage i.i.d. est établie — NON CONCLUANT (quota de recherches, R75).
12. Claim restreint I7 de 080 (aucune revendication de « première dissociation ») — VALIDÉ.
13. (081) La règle de cible est un levier distinct du support d'entrée chez Atkinson et al. — [CLAIM_SUPPORTE] ; la source ne rapporte PAS le croisement.
14. (081) La littérature connaît des cibles générées dynamiquement par un réseau mémoire distinct — [CLAIM_SUPPORTE] (Shin et al., arXiv:1705.08690).
15. (081) Li & Hoiem peut servir de source du « sens de l'effet » du pseudo-rehearsal — RÉFUTÉ : c'est LwF, source retirée de I2 de 082.
16. (081) Le novelty-check de 082 atteint le seuil I2 sans réserve — NON CONCLUANT : seuil atteint mais non relu indépendamment.
17. (083) Le SENS de l'effet « cible soft > cible dure » est déjà établi — ÉTABLI (Hinton, Vinyals & Dean, arXiv:1503.02531).
18. (083) Les cibles du replay se discutent par scénario d'apprentissage continu — ÉTABLI au niveau scénario (van de Ven et al., arXiv:1809.10635).
19. (083) Les supports d'entrée du replay (pseudo-entrées vs vraies entrées) sont couverts — ÉTABLI (Atkinson & McCane, arXiv:1802.03875 ; Atkinson et al., arXiv:1812.02464v6).
20. (083) La revue des régularisations indépendantes des données (OpenReview) est citable — RÉFUTÉ : HTTP 403.
21. (083) Le novelty-check de la proposition 084 est sourcé au sens de I2 — VALIDÉ : trois [CLAIM_SUPPORTE] + deux [URL_OK] de cadrage.
22. (084) La prémisse « les méthodes documentées gèlent les cibles pendant le fine-tuning » est supportée — RÉFUTÉ : aucune mention dans les abstracts relus ; inférence rejetée.
23. (084) Aucune ressource nouvelle proposée ni vérifiée pendant 084 — constat.
24. (085) La dose/budget de rejeu est une variable d'étude explicite dans la littérature — ÉTABLI [CLAIM_SUPPORTE] : Brignac et al. (ICCVW 2023) ; Chaudhry et al. (arXiv:1902.10486).
25. (085) Le coût/le budget de rejeu est découplable de la taille du buffer — ÉTABLI [CLAIM_SUPPORTE] : Fedus et al. (ICML 2020) ; Watch Your Step (arXiv:2404.10758).
26. (085) Une dose de rejeu élevée ne protège pas nécessairement davantage — ÉTABLI [CLAIM_SUPPORTE] : GRASP (arXiv:2308.13646) ; Replay Can Provably Increase Forgetting (arXiv:2506.04377).
27. (085) Le fil « dose → protection » peut être reproposé pour tester le seul SENS de l'effet — RÉFUTÉ : borné par la littérature ; seule reste ouverte la granularité (coût par bloc, conditions, interaction).
28. (085) Le principe d'une phase de consolidation offline (« sleep ») est un territoire vierge — RÉFUTÉ : arXiv:2606.03979 [URL_OK] et Scixa oct. 2026 [URL_OK] couvrent le principe → candidat recadré, non retenu.
29. (085) Le croisement « entrée vraie × cible distillée » existe comme méthode — ÉTABLI au niveau du principe (van de Ven et al., arXiv:1809.10635v2, [URL_OK]) : la question ouverte est le croisement systématique à coût apparié.
30. (085) Robins 1995 est citable comme ressource vérifiée — RÉFUTÉ : HTTP 403, [URL_NON_CONFIRMEE] (R75).
31. (085) Le novelty-check de la proposition 086 est sourcé au sens de I2 — VALIDÉ : quatre [CLAIM_SUPPORTE] minimum + deux [URL_OK] de cadrage ; réserves : Robins 403, Scixa non lue.
32. (085) La pièce ferme de la mission 085 est exploitable par l'enchaîneur — RÉFUTÉ : LIVRABLE_HOLD, `final_format` = multiples_debuts ; multiples_fins, DRIFT_MAJOR ; contenu non mis en cause, forme seule (R92).
33. (086) Les tests d'équivalence (TOST) opérationnalisent un critère d'équivalence — SOURCE LOCALISÉE ET VÉRIFIÉE [URL_OK] : Lakens (2017), https://pure.tue.nl/ws/files/80918653/lakeequi2017.pdf ; lecture complète NON faite.
34. (086) Le critère d'effondrement exigé par I7 est opérationnalisé dans la proposition — NON CONCLUANT : ni tolérance ni critère de « courbe unique » définis ; l'inférence reste OUVERTE.
35. (087) L'oubli n'est pas uniforme entre les paramètres d'un réseau en apprentissage continu — ÉTABLI [CLAIM_SUPPORTE] (Zhao et al., ICML 2023, PMLR v202) : le SENS de l'effet « granularité de l'oubli » ne peut plus être reproposé seul.
36. (087) L'oubli se localise dans la couche de sortie (tête) et y a des mécanismes identifiables — ÉTABLI [CLAIM_SUPPORTE] (Lesort, George & Rish, arXiv:2106.01834 : trois sources d'oubli dans la couche de sortie). Reste ouvert pour 088 : la granularité du constat sur notre banc (tête vs corps, par bloc, à dose appariée), pas le sens.
37. (087) Le TOST est citable comme procédure d'équivalence à bornes dérivées d'un SESOI — [CLAIM_SUPPORTE] (Lakens 2017 dépôt TU/e ; Lakens, Scheel & Isager 2018, tutoriel) ; la version journal (SAGE) reste HTTP 403, [URL_NON_CONFIRMEE], non citable.
38. (087) Une note de lecture secondaire (papernotes.org, ICLR 2026, « Heads Collapse, Features Stay ») peut fonder un claim — RÉFUTÉ : [URL_OK] seulement, source non académique non lue ; sert de piste d'hypothèse mécaniste, jamais de preuve.
39. (087) Le novelty-check de la proposition 088 satisfait I2 — VALIDÉ : au moins deux sources citables par candidat retenu (Zhao et al. [CLAIM_SUPPORTE] ; Lesort et al. [CLAIM_SUPPORTE] ; Lakens [CLAIM_SUPPORTE]), citées dans la proposition ; réserves déclarées : SAGE 403, papernotes non académique, corps de Zhao et al. non lu.

## Chapitre 8 — Désignation de la suite et cadre de la proposition 086 (mission 085)

**Structure et fonctionnement.** Session de décision à quota 0, sans expérience ni hypothèse nouvelle : bilan tiré des synthèses vivantes et du registre, novelty-check sourcé des finalistes, désignation d'un fil successeur, rédaction de la proposition 086.

**Propriétés testées et résultats.**
1. Le bilan de la mission 085 est tiré des sources vivantes et non d'un état figé (I1) — VALIDÉ.
2. Le fil « consolidation / boucle autonome » reste un candidat finaliste — RÉFUTÉ : principe déjà couvert (chap. 7 prop. 28) ; recadré, non retenu.
3. Le fil retenu est « chaque facteur laisse une trace mesurable non dupliquée + coût = calcul réellement appliqué, compté par bloc », croisé avec la dose — DÉSIGNÉ : il prolonge l'échec propre de 084 et teste ce que la littérature laisse ouvert, pas le seul sens.
4. Le versant comparatif « le successeur le plus rentable » est une inférence établie — RÉFUTÉ : inférence RETIRÉE par son auteur.
5. L'inférence « le décalage texte-encadré / consensus est résorbable par l'étape 0 de 086 » est recevable — RÉFUTÉ : RETIRÉE ; l'exigence survit comme livrable vérifiable.
6. La proposition 086 a été rédigée comme livrable lançable — VALIDÉ quant au contenu ; INVALIDE_METHODOLOGIQUEMENT quant à la forme assemblée (marqueurs DEBUT/FIN dupliqués).
7. Le novelty-check de 086 satisfait I2 — VALIDÉ : six sources citables dont quatre [CLAIM_SUPPORTE], plus deux [URL_OK].
8. Décision P1 de la mission 085 — NON_CONCLUANTE ; gate final LIVRABLE_HOLD (DRIFT_MAJOR, `final_format`, `active_question_alignment`).
9. Aucune expérience exécutée en 085 — CONSTAT : quota 0, aucun chiffre produit ; coût de session 0.7482 USD.

## Chapitre 9 — Mission 086 : proposition 086 soumise au jugement (session de décision, quota 0)

**Structure et fonctionnement.** Session de décision à quota 0, sans expérience ni chiffre nouveau. Modèle canonique construit en mode DÉGRADÉ (acteurs bruités retirés) ; arbitre LLM indisponible (réponse vide, repli déterministe) — jugements sur contrôles déterministes seuls.

**Propriétés testées et résultats.**
1. La proposition 086 est jugée lançable par les trois rôles — VALIDÉ comme décision rendue : P1 = SOUTENUE (Critique), 20 SOUTENUE sur 21.
2. La décision P1 de 086 est enregistrée comme SOUTENUE par le gate — RÉFUTÉ : `decision_scientifique` PASS mais une décision NON_CONCLUANTE clôt la séquence ; statut final LIVRABLE_REJECTED.
3. Le gate final de 086 est franchi — RÉFUTÉ : LIVRABLE_REJECTED (`drift` = DRIFT_MAJOR ; `inference_validation` = inférence non résolue d'impact LEGAL_REGULATORY, inf-1-Concepteur-1).
4. La session 086 est alignée sur la question active — RÉFUTÉ : DRIFT_MAJOR consigné alors que `active_question` et `active_question_alignment` passent.
5. L'inférence « 086 lançable seulement si le contrat définit `cout_ops` avant code, nomme le mécanisme d'écart de coût à dose égale, distingue gel sélectif de dose 0, déclare le critère loi vs famille de lois » — OUVERTE (LEGAL_REGULATORY), elle bloque le gate ; ni résolue ni retirée.
6. L'inférence « critère d'effondrement à opérationnaliser (tolérance R91) + séparation réapprentissage / rééquilibrage par support » — OUVERTE (OPERATIONAL).
7. L'inférence « dissociation coût/support déjà spécifiée si `cout_ops` compte les poids réellement modifiés » — OUVERTE, RÉOUVERTE : la clause n'est dans aucun contrat de 086 et le code de 240 ne la satisfait pas.
8. L'inférence « 086 doit (i) recalcul en ligne si « courante » est une distillation, (ii) compter les écritures appliquées, (iii) déclarer la puissance du TOST avant exécution » — VÉRIFIÉE pour (i) seulement (code de 240 : `y_rep` hors boucle) ; (ii) et (iii) restent exigences de contrat. Fenêtre : 8000/9939 caractères ; trois lectures de la MÊME fenêtre = une seule validation.
9. L'inférence « la borne d'équivalence doit être dérivée du run à blanc, pas d'une formule a priori » — VÉRIFIÉE : `atol_nul_recalculee` = 44.8 calculée avant `init_weights`, max observé 8.77 (R91).
10. Aucune expérience exécutée en 086 — CONSTAT ; le run à blanc obligatoire reste NON TESTÉ.
11. La couverture des preuves de 086 est suffisante — NON CONCLUANT : une seule expérience valide relue (240) ; 24 expériences ni relues ni écartées (R85).
12. Coût de la session 086 — CONSTAT : 0.4971 USD (58 appels modèles, 1 recherche web, 0 échec).

## Chapitre 10 — Mission 087 : désignation de la suite et proposition 088 (session de décision, quota 0)

**Structure et fonctionnement.** Session de désignation à quota de développement 0 : aucune expérience exécutée, aucune hypothèse nouvelle, aucun chiffre nouveau. Objet : bilan des acquis à partir des sources vivantes, novelty-check sourcé des candidats finalistes (13 recherches web, 19 vérifications de ressources), désignation du fil successeur, rédaction de la proposition 088 encadrée par les marqueurs de découpe. Fil désigné : granularité de l'oubli (tête vs corps, delta par bloc) à dose de rejeu appariée, avec critère d'équivalence TOST à borne dérivée du run à blanc.

**Propriétés testées et résultats.**
1. Le bilan de la mission 087 est tiré des synthèses vivantes et du registre, non d'un état figé (I1) — VALIDÉ.
2. Un fil déjà tranché par la littérature peut être reproposé pour son seul SENS — RÉFUTÉ : la non-uniformité de l'oubli entre paramètres est établie (Zhao et al. [CLAIM_SUPPORTE]) et la localisation de l'oubli dans la couche de sortie est établie (Lesort et al. [CLAIM_SUPPORTE]) ; 088 teste donc la granularité sur notre banc à dose appariée, pas le sens.
3. Le candidat « granularité de l'oubli tête vs corps, delta par bloc » est retenu comme fil successeur — DÉSIGNÉ : il prolonge l'échec propre de 084 (aucun delta par bloc instrumenté) et teste ce que la littérature laisse ouvert.
4. Le novelty-check de la proposition 088 atteint le seuil I2 (deux sources citables minimum par candidat retenu) — VALIDÉ : Zhao et al. (ICML 2023, PMLR v202) et Lesort, George & Rish (arXiv:2106.01834), [CLAIM_SUPPORTE] ; Lakens (2017) et Lakens, Scheel & Isager (2018) [CLAIM_SUPPORTE] pour le TOST.
5. La version journal de Lakens 2017 (SAGE) est citable — RÉFUTÉ : HTTP 403, [URL_NON_CONFIRMEE] ; seule la version dépôt libre TU/e est citable.
6. La note « Heads Collapse, Features Stay » (papernotes.org) peut fonder un claim — RÉFUTÉ : [URL_OK] seulement, source secondaire non académique non lue ; utilisée comme piste d'hypothèse mécaniste, jamais comme preuve.
7. La proposition 088 est écrite, complète et autonome (section « Proposition de mission suivante (088) », question exacte ≤400 caractères, invariants numérotés, hors-périmètre, quota en toutes lettres, sources citées) — VALIDÉ.
8. Le corps de la proposition 088 est encadré par `<!-- DEBUT PROPOSITION -->` et `<!-- FIN PROPOSITION -->`, chacun exactement une fois (R92) — VALIDÉ.
9. Décision P1 de la mission 087 — SOUTENUE (rendue par le Critique ; dernière décision de la séquence : 18 SOUTENUE encadrant 3 NON_CONCLUANTE en début de session) ; gate final LIVRABLE_OK, DRIFT_NONE.
10. Le gate final de 087 est franchi — VALIDÉ : LIVRABLE_OK ; composants PASS (mission_conflict, canonical_model, active_question, drift, duplicate_check, factual_validation, decision_scientifique, inference_validation, final_format, active_question_alignment, claims_experimentales) ; `couverture_preuves` = N_A (mission dispensant d'exigence de preuve expérimentale).
11. Une inférence est restée non résolue en 087 — RÉFUTÉ : aucune inférence déclarée ni marqueur inférentiel détecté ; `inference_validation` = PASS.
12. La correction de session 8 sur `gele` vs `no_replay` est une redondance structurelle — RÉFUTÉ (nuance consignée) : c'est une redondance FONCTIONNELLE (états identiques, poids inchangés), pas structurelle.
13. La couverture des preuves de 087 est complète — NON CONCLUANT : une seule expérience valide relue (235) ; 24 expériences valides (66–70, 72–75, 79–81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 237, 238, 239) ne sont ni relues ni écartées (R85).
14. Une expérience a été exécutée en 087 — RÉFUTÉ : quota de développement 0, aucun chiffre produit ; coût de session 0.6696 USD (69 appels modèles, 13 recherches web, 0 échec).
15. Le Model Guardian garantit l'absence de violations subtiles — NON CONCLUANT : garde déterministe et conservateur (limite déclarée au rapport) ; 24 verdicts MODEL_OK consignés.
