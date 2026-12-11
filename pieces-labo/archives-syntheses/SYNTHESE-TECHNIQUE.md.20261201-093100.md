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
9. Localisation du motif d'invalidité `t`/`u`/`s` (faux positif de déclaration vs vrai poids mort) — NON CONCLUANT : `t`, `u`, `s` absents de la partie visible du code exécuté de 233 (réseau réduit à W 2×6 et b 2), fin du fichier non lue (R75).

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

## Chapitre 6 — Novelty-check littérature du pseudo-rehearsal / contenu nul (mission 077)

**Structure et fonctionnement.** Pas une structure de réseau : un travail bibliographique sourcé conduit avant toute désignation de la question successeur (invariant I2), sur les candidats (a) organisation acquise, (b) σ sur cues nouveaux, (c) consolidation des acquis / boucle autonome, (d) successeur direct de 076 (borne de dose/coût du contenu nul).

**Propriétés testées et résultats.**
1. L'existence du pseudo-rehearsal (réentraînement sur entrées aléatoires de contenu nul, sortie du réseau courant prise comme cible, sans stockage d'anciennes données) protège contre l'oubli catastrophique — ÉTABLI par la littérature depuis 1995 (Robins, *Connection Science*), [CLAIM_SUPPORTE] : ce fil ne peut plus être proposé pour tester le seul SENS de l'effet (I2).
2. La protection du pseudo-rehearsal est « constante entre tâches mais plus faible » que le replay à vraie distribution, « car les entrées aléatoires ne couvrent pas la vraie distribution d'entrée » — [CLAIM_SUPPORTE] (synthèse Brenndoerfer, « Replay Methods ») : le désavantage de couverture est un fait littéraire admis, pas une hypothèse à tester seule.
3. La borne de dose du contenu nul (combien d'entrées, quelle proportion) est tranchée par la littérature — NON CONCLUANT : sources repérées (Robins 1995 ; Robins & McCallum 1999) mais non lues, et le PDF escholarship de Robins & McCallum 1999 renvoie HTTP 403 → [URL_NON_CONFIRMEE], non citable (R75).
4. La sélection d'échantillons sous budget de forward passes (Mix-CD, NAACL Findings 2025) traite la borne minimale de contenu — RÉFUTÉ comme couverture du sujet : la littérature récente optimise la SÉLECTION d'échantillons, pas la borne minimale de contenu.
5. Le candidat (a) « organisation acquise » est un territoire vierge de littérature — RÉFUTÉ : travaux 2025 adjacents repérés (« Emergent Generalization by Representation Learning », arXiv 2607.10430 ; « Fractured Entangled Representation »), [URL_OK] seulement, non lus → nouveauté INDÉTERMINÉE, non désigné par défaut.
6. Le candidat (b) σ sur cues nouveaux a été couvert par le novelty-check — RÉFUTÉ : aucune couverture littéraire obtenue (quota de recherches atteint) → nouveauté INDÉTERMINÉE, ni étendue ni écartée.
7. Le candidat (d) recadré en interaction volume × nature de la couverture (cibles appariées = sortie du réseau courant, jamais les vraies cibles), évaluation séparée clés stockées vs non stockées, plancher gelé explicite — RETENU comme finaliste, conforme à I2 (teste une interaction, pas le seul sens de l'effet).
8. La désignation de (d) repose sur la disponibilité des sources plutôt que sur la continuité programmatique — RÉFUTÉ comme argument : biais de disponibilité explicitement écarté ; la désignation repose sur la zone « intermédiaire basse » de 076 non discriminée.

## Chapitre 7 — Banc à quatre bras de la mission 078 : pseudorehearsal (entrées i.i.d.) vs attraction vers une cible nulle

**Structure et fonctionnement.** Conception posée en mission 078 (tour 1), **jamais exécutée**. Réseau tanh à deux sorties, poids W (entrée→cache) et V (cache→sortie), initialisation identique entre bras (même graine) ; une tâche ancienne (8 exemplaires à cibles ±1, stockés) et une tâche nouvelle (8 exemplaires). Quatre bras : `gele` (0 pas en phase 2, bande de bruit), `no_replay` (phase 2 = tâche nouvelle seule), `pseudorehearsal` (phase 2 = tâche nouvelle + k présentations d'entrées tirées i.i.d., cible = sortie courante du réseau), `cible_nulle` (phase 2 = tâche nouvelle + k présentations d'entrée `zeros_like` et cible zéros). Appariement : acquisition identique tous bras, k identique entre les deux bras qui rejouent, graines appariées. Observables dans l'ordre réel : convergence de phase 1 (contrôle), couverture de mise à jour par bras (masque OU des indices ayant reçu un gradient non nul pendant le rejeu, déclarée avant comparaison), bande `gele` [min,max] inter-graines calculée avant lecture des bras expérimentaux, puis `old_mse_brut` sur clés stockées et `old_mse_non_stockees` sur clés non stockées (mesures après la phase 2 du bras concerné, I5). Hypothèse enregistrée : id 213.

**Propriétés testées et résultats.**
1. Le banc à quatre bras de 078 existe et a été exécuté — NON TESTÉ : aucune expérience du cycle 78 n'existe (inventaire vide au tour 1), aucune soumission de développement aboutie ; non fait = non fait (R75).
2. `banc_quatre_bras.py` fournit un rejeu i.i.d. ou un bras à contenu nul — RÉFUTÉ : bras `gele/no_replay/contingent/non_contingent`, `non_contingent` = cibles négatées, aucun contenu nul ; `--a` non lu (grille en dur) ; les 8 exemplaires de chaque tâche sont identiques (rejeu = direction constante, pas i.i.d.) → code nouveau nécessaire, `corriger_banc` insuffisant.
3. `cible_nulle` protège la rétention mieux que `no_replay` (P1, apparié par graine, hors bande gele) — NON TESTÉ (prédiction posée, aucune donnée).
4. `cible_nulle` et `pseudorehearsal` sont des mécanismes distincts — NON TESTÉ ; la falsification par identité bit à bit est déclarée RECEVABLE comme déclencheur d'enquête sur le paramètre réellement lu, jamais comme verdict de non-distinctivité (critique du tour 1, R76/R83).
5. Prédiction structurelle : couverture de W ≈ 0 pour `cible_nulle` (dW = delta·xᵀ = 0 avec x = 0, hors biais) et > 0 pour `pseudorehearsal` — NON TESTÉ ; posée comme asymétrie prévue à déclarer avant comparaison (I3), à vérifier dans le code de la loss avant d'accepter tout résultat.
6. Bande `gele` calculée mécaniquement (bloc n'ayant accès qu'aux runs `gele`, vérifiable par lecture de code) — NON TESTÉ : exigence de contrat posée au tour 1, non implémentée.
7. L'appariement en volume de présentations contrôle l'attribution causale au support d'entrée vs à la règle de cible — RÉFUTÉ (limite de conception) : `pseudorehearsal` (entrées i.i.d., cible = sortie courante) et `cible_nulle` (entrée zéro, cible zéros) diffèrent sur DEUX axes ; sans bras de dissociation (`pseudorehearsal` à cible zéros ou `cible_courante` à entrée nulle), un écart hors bande établit une différence comportementale, pas l'attribution à un axe.
8. Le support d'échantillonnage des entrées i.i.d. est sourcé — NON CONCLUANT : choix déclaré (uniforme borné), non sourcé (I6(a)) ; la règle de cible du pseudorehearsal n'est pas non plus listée par la mission et est adoptée comme choix déclaré (proposition de changement de modèle chg-2-documentaliste-1, UNRESOLVED).
9. Lectures Robins 1995 et French 1999 exigées par I6 effectuées — NON TESTÉ : localisées seulement ([URL_OK] : transcription du séminaire CMU du 15/11/1995, distincte de l'article *Connection Science* ; page de synthèse de tiers pour French 1999) ; le draft pré-publication de l'article Robins et l'eScholarship renvoient HTTP 403 → non citables (R75) ; aucun contenu porté à leur nom.
10. Le compteur de soumissions de développement de la session vaut 3 — RÉFUTÉ : `verifier_fait_interface(quota_soumissions)` renvoie 0/6 consommées, 0/2 corrections ; le « 3 » est un plancher de disponibilité, pas le compteur réel.

## Acquis de méthode

- Validité à deux niveaux : EXECUTED_UNVALIDATED ≠ EXPERIMENT_VALID.
- Métriques pré-fusion obligatoires (035 P2/050).
- Témoins non dégénérés par construction.
- Contrats 10 points ; phases nommées comme dans le code et attestées.
- Anti-dispersion : quota, hypothèses interdites.
- Ratio à variance nulle = tautologique, jamais « appariement mesuré » (053).
- R76/R83 : deux bras bit-identiques sur toutes les graines = paramètre inerte, pas effet nul ; vérifier que les colonnes censées varier varient.
- R77 : conduire le contraste en régime non saturé (a=0) avec plancher gelé en référence explicite.
- R75 : « non fait = non fait » — une vérification non aboutie n'est jamais présentée comme faite (ex. HTTP 403 d'une source, lecture annoncée puis non effectuée).
- R80 : relire le code exécuté avant de conclure au timeout ou à la réécriture d'un banc.
- R82 : dicter explicitement le squelette d'écriture des fichiers du harnais (contrôle statique plus strict que Python).
- Un novelty-check doit précéder toute désignation ; un fil déjà tranché par la littérature ne peut être proposé que pour tester coût, conditions, granularité ou interaction — jamais le seul sens de l'effet.
- Une prédiction de couverture de mise à jour doit être déclarée AVANT comparaison et dépend de la loss effectivement codée (078, tour 1) ; une exigence de calcul « avant lecture » n'est recevable que si le code rend le bloc vérifiable (pas une promesse procédurale).
- Le compteur de quota se lit à l'outil, jamais au texte de mission (078, tour 2 : 0/6 et non 3).

## Limites d'échelle et questions ouvertes

Échelle ≤64 neurones, 2 tâches. Ouverts : σ sur les cues nouveaux (pré-fusion, jamais exécuté) ; organisation acquise A2 (jamais exécutée) ; identité des prédictions ; boucle autonome / consolidation des acquis ; borne de dose du contenu nul (littérature non lue) ; localisation du motif d'invalidité `t`/`u`/`s` de l'exp 233 ; discrimination de la zone « intermédiaire basse » de 076 ; banc à quatre bras de 078 (pseudorehearsal vs cible nulle) — conçu, jamais exécuté ; attribution support d'entrée vs règle de cible, non dissociable dans le design à quatre bras.
