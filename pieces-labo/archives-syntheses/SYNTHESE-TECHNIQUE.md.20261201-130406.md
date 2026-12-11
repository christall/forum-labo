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
17. Contraste à trois bras gele/contingent/non_contingent sur old_mse_brut — VALIDÉ (exp 228 EXPERIMENT_VALID, hypothèse 195 confirmée, 073quater).
18. weight_delta nul en phase 2 pour le bras gele — NON TESTÉ (exigence de contrat 053).
19. grad_norm_ratio ≈1 comme preuve d'appariement — RÉFUTÉ : tautologique si renormalisation ; preuve = code lu (053).
20. decorrelation_non_contingent ≈0 comme résultat — RÉFUTÉ : attestation nécessaire, à mesurer avant renormalisation (053).
21. Contraste mené en régime NON saturé (a=0) avec plancher gelé en référence — VALIDÉ (073quater ; R77).
22. Coût d'acquisition mesuré sur le même design (P2) — VALIDÉ (073quater).
23. Le levier λ est un curseur monotone de rétention — RÉFUTÉ (exp 72 relue : old_mse non monotone en λ).
24. `mem_access_ops` mesure un coût opératoire différenciant — RÉFUTÉ : constante (12.0) sur toutes graines, tous λ et tous témoins (exp 72) — métrique de coût non honnête.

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

## Chapitre 6 — Banc 240 : plan factoriel support d'entrée × règle de cible (mission 084)

**Structure et fonctionnement.** Banc neuf écrit en 084 sur le modèle tanh 6→2 (≤64 neurones, 2 tâches), sans générateur. Facteurs : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, plus `--volume`, avec témoins `gele`, `no_replay`, `nul_recalculee`. Enregistrement par clé `bras|support|cible|seed`. Métriques : `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Expérience 240 = EXPERIMENT_VALID (seule expérience relue de la session ; les expériences valides 66–81, 112/113, 212/213, 217, 219, 223, 228, 234/235, 237–239 n'ont pas été relues cette session).

**Propriétés testées et résultats.**
1. Le plan 2×3 de 240 permet de séparer l'effet du support de celui de la règle de cible — RÉFUTÉ : sur trois « cellules » par support, deux sont des doublons mécaniques ; la séparabilité support/règle n'est pas identifiable sur ce design (inférence vérifiée, convergence indépendante).
2. `gele` et `no_replay` sont deux témoins distincts — RÉFUTÉ : identiques bit-pour-bit sur les 8 graines de `iid|courante` (même ternaire `lr_eff=0` dans les deux branches ; ex. seed 5000 : 0.000191/3.117513 ×2 ; seed 5006 : 0.011469/1.666129 ×2).
3. `nul_recalculee` est un témoin indépendant de `nul|courante` — RÉFUTÉ : identiques au chiffre sur les 4 graines nul visibles (4.529405/10.423411 ; 0.047009/1.785483 ; 1.005231/11.756284 ; 0.400362/1.383382), la cible étant partagée (`y_rep = forward(T_NEW_X[0])`).
4. À support nul, seule la voie W2/b2 bouge (W1 inerte, `h = tanh(b1) ≠ 0`, `db1 = dh·dtanh ≠ 0`) — VALIDÉ par calcul de gradient sur le code relu ; conséquence : une seule voie active à support nul.
5. La règle de cible « courante » est une auto-distillation en ligne (cible = sortie du réseau en cours de mise à jour) — RÉFUTÉ : dans le code exécuté, `y_rep` est calculé AVANT la boucle de rejeu, c'est une cible figée.
6. L'érosion observée sous `iid|courante` contredit le sens établi par Atkinson/Shin — RÉFUTÉ : la prémisse « courante = auto-distillation en ligne » tombe (propriété 5) et les abstracts relus ne mentionnent pas le gel des cibles pendant le fine-tuning ; l'inférence est rejetée.
7. `lr_eff_count` moyen de la cellule `(iid,courante)` (0.533333) mesure cette condition — RÉFUTÉ : la cellule agrège 8 runs actifs (`lr_eff_count=1.6`) et 16 enregistrements à `lr_eff=0` ; recomposition exacte : moyenne 8 runs actifs ≈ 2.617, 16 rows témoins ≈ 0.0048 → 0.875466 pour `old_mse` ; 0.875466 n'est la moyenne d'aucune condition (R90).
8. `ops_rule` mesure un coût différenciant — RÉFUTÉ : `ops_rule += N_ENTREES·N_SORTIES` (= 8) est constant dès que `lr_eff>0` — compteur de boucle, pas un coût (même pathologie que `mem_access_ops`, propriété 24 du chapitre 1) ; `ops_rule` n'est de surcroît pas rendu par `lire_resultats`.
9. Les quatre blocs (W1, b1, W2, b2) sont instrumentés séparément dans 240 — RÉFUTÉ : aucun delta par bloc n'est exposé ; l'angle « quatre blocs » n'est pas mesurable sur 240.
10. `atol_nul_recalculee` (≈44.8) est un témoin d'équivalence falsifiable — RÉFUTÉ : jamais confrontée dans la portion lue ; max `old_mse` observé = 8.77, différences inter-bras typiques 0–2.5 → aucun résultat possible ne peut la violer (R91). Le témoin d'équivalence est décoratif.
11. Le classement des règles est stable de graine en graine (une « signature » d'ordre) — RÉFUTÉ : classement non stable sous `iid` comme sous `nul` à 8 graines.
12. Les valeurs `old_mse` > 1 (8.77, 10.42, 11.76) de 240 sont des résultats citables — NON CONCLUANT : valeurs d'ordre de grandeur surprenantes, signalées comme suspectes, non citées comme résultats.
13. `compute_interaction` de 240 calcule l'interaction du plan sur la bonne variable — RÉFUTÉ : `m[(support,cible)]` indexe des clés par défaut `(iid, courante)` pour `gele`/`no_replay` (hybride structurel) et le calcul porte sur `new_mse` alors que la question porte sur `old_mse`.
14. La redondance `nul|courante ≡ nul|nul_recalculee` est vérifiée sur l'artefact entier — NON CONCLUANT : confirmée sur 10 lignes lues + moyennes identiques, fenêtre 60/72 ; 12 lignes non lues (fin de `nul_recalculee` 5004–5007, `nul|zeros` entier) — conclusion conditionnelle (R85).
15. La fin du code exécuté de 240 (1939 car. sur 9939) est lue — NON TESTÉ : fin non lue ; toute conclusion de mécanisme reste conditionnelle à cette fenêtre (R85).
16. Deux relances de `lire_resultats(240)` filtrées sur `temoins` rendent des données — NON CONCLUANT : retours vides (piège R79), aucune conclusion tirée.
17. Décision P1 de la mission 084 — NON_CONCLUANTE (rendue par le Critique ; 18 décisions successives, 4 NON_TESTEE puis 14 NON_CONCLUANTE) : la question « les effets du support et de la règle de cible sont-ils séparables ? » n'est pas tranchée, faute de cellules réellement distinctes dans le design exécuté.

## Chapitre 7 — Novelty-check littérature du pseudo-rehearsal / contenu nul (missions 077, 079, 080, 081, 083, 084)

**Structure et fonctionnement.** Pas une structure de réseau : travail bibliographique sourcé conduit avant toute désignation de la question successeur (invariant I2), sur les candidats (a) organisation acquise, (b) σ sur cues nouveaux, (c) consolidation des acquis / boucle autonome, (d) successeur direct de 076 (borne de dose/coût du contenu nul) — puis, en 079 et 080, sur la dissociation support d'entrée × règle de cible, en 081 sur les candidats finalistes de la proposition 82, en 083 sur les candidats finalistes de la proposition 084 (croisement support × cible à coût instrumenté ; consolidation / boucle autonome), et en 084 sur le cadrage du sens de l'effet (Atkinson ; Shin ; NeurIPS 2025 SERS).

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
10. La dissociation support d'entrée × règle de cible est tranchée par la littérature — RÉFUTÉ : aucune des deux sources lues ne trace ce croisement ; le fil reste OUVERT (confirmé en 084 : seul le croisement est testé, aucune revendication de « première »).
11. La couverture du support d'échantillonnage i.i.d. par la littérature est établie — NON CONCLUANT : quota de recherches atteint (R75).
12. Claim restreint I7 de 080 (aucune revendication de « première dissociation ») — VALIDÉ ; SERS (HTTP 403) reste [URL_NON_CONFIRMEE].
13. (081) La règle de cible est un levier distinct du support d'entrée chez Atkinson et al. (arXiv:1812.02464v6, v6 relue tour 5) — [CLAIM_SUPPORTE] ; la source ne rapporte PAS le croisement → recadrage du fil « support × règle de cible ».
14. (081) La littérature connaît déjà des cibles générées dynamiquement par un réseau mémoire distinct — [CLAIM_SUPPORTE] (Shin et al., arXiv:1705.08690, NeurIPS 2017) : la proposition 82 ne revendique aucune première dissociation ; elle teste le croisement SANS générateur, à volume apparié.
15. (081) Li & Hoiem (arXiv:1606.09282) peut servir de source du « sens de l'effet » du pseudo-rehearsal — RÉFUTÉ : c'est LwF (distillation sur sorties), pas un article de pseudo-rehearsal ; source retirée de I2 de la proposition 82.
16. (081) Le novelty-check de la proposition 82 atteint le seuil I2 sans réserve — NON CONCLUANT : seuil déclaré par deux sources [CLAIM_SUPPORTE], mais non relues indépendamment par le Critique et van de Ven (arXiv:1802.03875v2) reste une piste [URL_OK] non sourcée — réserve consignée au rapport.
17. (083) Le SENS de l'effet « cible soft > cible dure » est déjà établi — ÉTABLI (Hinton, Vinyals & Dean, arXiv:1503.02531, [URL_OK]) : le fil « cible » ne peut être reproposé que sur l'interaction à coût apparié, jamais sur le seul sens de l'effet (I2).
18. (083) Les cibles du replay se discutent déjà par scénario d'apprentissage continu (Task-IL/Domain-IL/Class-IL) — ÉTABLI au niveau scénario (van de Ven et al., arXiv:1809.10635 ; Nature Communications 11:4069, 2020 — [URL_OK], extraits lus seulement) : ce qui reste ouvert est le croisement support × règle de cible à volume et coût appariés, pas le principe d'une cible contextuelle.
19. (083) Les supports d'entrée du replay (pseudo-entrées générées vs vraies entrées) sont couverts par la littérature — ÉTABLI (Atkinson & McCane, arXiv:1802.03875 [CLAIM_SUPPORTE] ; Atkinson et al., arXiv:1812.02464v6 [CLAIM_SUPPORTE]) : le fil 084 porte sur le croisement et l'instrumentation du coût, non sur l'existence du support.
20. (083) La revue des régularisations indépendantes des données (OpenReview) est citable — RÉFUTÉ : HTTP 403, [URL_NON_CONFIRMEE] ; non citable (R75).
21. (083) Le novelty-check de la proposition 084 est sourcé au sens de I2 — VALIDÉ : trois sources [CLAIM_SUPPORTE] (Atkinson et al. ; Atkinson & McCane ; SERS NeurIPS 2025, page abstract officielle recoupée au tour 8) plus deux [URL_OK] de cadrage (van de Ven ; Hinton et al.), citées dans la proposition. Réserves déclarées : corps complet de SERS non lu, OpenReview en 403.
22. (084) La prémisse documentaire « les méthodes documentées rejouent des cibles pré-calculées puis figées, donc `courante` n'a pas de pendant direct » est supportée au niveau [CLAIM_SUPPORTE] — RÉFUTÉ : aucune mention du gel des cibles pendant le fine-tuning dans les abstracts relus (arXiv:1812.02464, arXiv:1705.08690) ; l'inférence qui en dépendait est rejetée.
23. (084) Aucune ressource nouvelle n'a été proposée ni vérifiée pendant la session — constat ; le novelty-check de 084 repose sur les sources déjà en mémoire (4 recherches web, 0 vérification de ressource).
