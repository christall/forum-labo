# Synthèse technique — acquis (labo)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée `y = (1−λ)·tanh(Wu) + λ·m`.

**Propriétés testées et résultats.**
1. La mémoire protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026, 037) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; σ inerte — RÉFUTÉ ; exp 65 — INVALIDE_METHODOLOGIQUEMENT ; sans_memoire comme témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion` — RÉFUTÉ ; grad_norm_ratio ≈1 — RÉFUTÉ ; decorrelation ≈0 — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent — VALIDÉ (228, hyp. 195) ; régime non saturé — VALIDÉ (073quater).
7. λ curseur monotone — RÉFUTÉ (72) ; `mem_access_ops` coût — RÉFUTÉ (12.0 constant).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

**Structure et fonctionnement.** `banc_quatre_bras.py` : `gele`, `no_replay`, `contingent`, `non_contingent` ; rejeu entrant dans W ; métrique `old_mse_brut`.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) dans `banc/` — RÉFUTÉ (076) ; exp 233 — INVALIDE_METHODOLOGIQUEMENT ; exp 232 — NON CONCLUANT.
3. Variante à norme appariée — RÉFUTÉ (`ecart_relatif_norme` = 0.000000) ; traçabilité de 233 — RÉFUTÉ (`seed` = None).
4. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection rang 8, six bras), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage des projecteurs — NON CONCLUANT (−0,027, IC ∋ 0) ; révision contrôlée bat le gel — VALIDÉ (−0,144) ; référence R domine — VALIDÉ (0,069).
2. Loi C, avantage spécifique — RÉFUTÉ (D4) ; gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation M, mémoire KV optionnelle (λ=0,5), tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants — RÉFUTÉ (029) ; méta-appris bat réglé — RÉFUTÉ (025) ; la grille de validation bouge m — VALIDÉ ; budget égal garanti — VALIDÉ.
2. sans_memoire comme témoin — RÉFUTÉ (031) ; métrique post-fusion = rétention — RÉFUTÉ (024bis) ; --graine_debut — VALIDÉ ; σ_mem croisable — VALIDÉ.

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex ; détail des 40 propriétés dans CATALOGUE-STRUCTURES-NEURONALES.md.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ ; P03 norme >1 prédit l'instabilité — RÉFUTÉ ; P09 gel par importance — NON CONCLUANT ; N10 sonder avant de choisir — RÉFUTÉ.
2. S05 vérification coûteuse — VALIDÉ pour l'acquisition, NON CONCLUANT pour le transfert ; S06 réviser sa confiance — RÉFUTÉ.
3. L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS ; RigL, Kalman/RLS, Synaptic Intelligence — littérature seulement.

## Chapitre 6 — Banc 240 : plan factoriel support × règle de cible (mission 084)

**Structure et fonctionnement.** Banc tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, témoins `gele`, `no_replay`, `nul_recalculee` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et cible — RÉFUTÉ : deux cellules par support sont des doublons.
2. `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines), nuancé 087 : redondance FONCTIONNELLE ; `nul_recalculee` indépendant — RÉFUTÉ.
3. À support nul seule la voie W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation en ligne — RÉFUTÉ (`y_rep` calculé AVANT la boucle) ; érosion `iid|courante` — RÉFUTÉ.
4. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ : mélange 8 actifs + 16 à 0 ; 0.875466 n'est la moyenne d'aucune condition (R90).
5. `ops_rule` coût — RÉFUTÉ (constant = 8, non rendu) ; quatre blocs instrumentés — RÉFUTÉ.
6. `atol_nul_recalculee` (≈44.8) falsifiable — RÉFUTÉ (max `old_mse` 8.77 ; R91).
7. Classement des règles stable entre graines — RÉFUTÉ ; `compute_interaction` — RÉFUTÉ.
8. `nul|courante ≡ nul|nul_recalculee` sur l'artefact entier — NON CONCLUANT (fenêtre 60/72, R85).
9. Décision P1 de 084 — NON_CONCLUANTE.

## Chapitre 7 — Novelty-check littérature (077–093, 096–098, 103, 108, 109, 113, 114, 115)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation. 089 : 10 recherches, 13 vérifications, deux [URL_OK] élevées en [CLAIM_SUPPORTE] (R98). 093 : 19 recherches, 13 vérifications. 096 et 097 : aucune recherche web. **098** : 9 recherches Tavily, neuf ressources vérifiées HTTP 200. **103** : 10 recherches Tavily, trois ressources élevées en [CLAIM_SUPPORTE] ; deux [URL_OK], trois [URL_NON_CONFIRMEE] (403). **108** : TOST delta/direction à norme appariée, dose hors zone d'indifférence. **109** : 12 recherches Tavily, 9 vérifications HTTP ; [CLAIM_SUPPORTE] : Lakens 2017 (PMC5502906), tutoriel TOST préprint TU/e, arXiv:2611.23245, MetricGate (puissance TOST apparié), TOSTER, arXiv:2608.01624, arXiv:2602.11169, arXiv:2606.18024 ; [URL_OK] non élevées : arXiv:2611.23245 (version HTML), EmergentMind ; [URL_NON_CONFIRMEE] : Lakens, Scheel & Isager 2018 (SAGE et AMPPS, 403). **113** : 22 recherches Tavily, 18 vérifications HTTP, 0 appel en échec ; [CLAIM_SUPPORTE] : arXiv:2505.20970 (shifts représentationnels), Davari et al. CVPR 2022 (sonde linéaire par couche), Hewitt & Liang D19-1275 (tâches de contrôle / sélectivité de sonde), CKA (Kornblith et al. 2019), arXiv:2501.13453 et arXiv:2512.20634 (spurious forgetting) ; [URL_OK] : arXiv:2506.04377 (Replay Can Provably Increase Forgetting), arXiv:2502.06422 (reste INTERDITE, R108/R115, non citée dans la proposition 114). **114** : 4 recherches Tavily, 2 vérifications HTTP (controleur, tour 8) ; re-ancrage R115 de deux identifiants : arXiv:2203.13381 = Davari et al., CVPR 2022 ([CLAIM_SUPPORTE], résumé lu via extrait de recherche) ; Hewitt & Liang D19-1275, EMNLP-IJCNLP 2019, pages 2733–2743 ([URL_OK], texte intégral non lu). **115** : 4 recherches Tavily, 2 vérifications HTTP (tour 2) ; Hewitt & Liang D19-1275 élevé en **[SOURCE_LUE]** (métadonnées ACL : titre exact, EMNLP 2019, pages 2733–2743 ; texte intégral non relu — usage citable limité à l'existence de la méthode des tâches de contrôle et à sa référence) ; Davari et al. reste **[URL_OK]** : titre et venue CVPR 2022 re-confirmés, mais le numéro arXiv 2203.13381 n'est PAS confirmé — piste seulement, non citable.

**Propriétés testées et résultats.**
1. Le pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI (Brenndoerfer).
2. Borne de dose du contenu nul — NON CONCLUANT (403, R75) ; Mix-CD couvre la borne minimale — RÉFUTÉ.
3. Candidats (a)/(b) de 077 — RÉFUTÉS ; candidat (d) recadré — RETENU ; désignation par biais de disponibilité — RÉFUTÉ.
4. Pseudo-rehearsal et « cible = sortie courante » — ÉTABLI [CLAIM_SUPPORTE] (Atkinson ; Li & Hoiem) ; dissociation support × règle — NON TESTÉ.
5. (081) Règle de cible comme levier — [CLAIM_SUPPORTE] ; cibles par réseau mémoire — [CLAIM_SUPPORTE] (Shin) ; Li & Hoiem source du sens — RÉFUTÉ.
6. (083) Cible soft > dure — ÉTABLI (Hinton) ; cibles du replay — ÉTABLI (van de Ven) ; OpenReview — RÉFUTÉ (403).
7. (084) « Les méthodes documentées gèlent les cibles » — RÉFUTÉ.
8. (085) Dose/budget de rejeu variable — ÉTABLI (Brignac ; Chaudhry) ; coût découplable — ÉTABLI (Fedus) ; dose élevée ne protège pas — ÉTABLI (GRASP).
9. (085) « dose → protection » reproposable pour le SENS — RÉFUTÉ ; consolidation offline vierge — RÉFUTÉ ; entrée vraie × cible distillée — ÉTABLI (van de Ven) ; Robins 1995 citable — RÉFUTÉ (403).
10. (086) TOST comme critère d'équivalence — [URL_OK] (Lakens 2017), lecture complète NON TESTÉE.
11. (087) Oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — ouverte.
12. (087) TOST à bornes SESOI — [CLAIM_SUPPORTE] (Lakens 2017 ; Lakens, Scheel & Isager 2018) ; SAGE 403.
13. (089) L'oubli se mesure par la chute de performance ancienne — ÉTABLI (Kirkpatrick 2017 ; Kemker 2018).
14. (089) « Couches hautes oublient plus » — ÉTABLI (Ramasesh ; LLRD ; Zhao) ; profil par bloc à dose appariée — RÉFUTÉ (aucune source).
15. (089) Delta de poids seul comme proxy — RÉFUTÉ (UPGD) ; SESOI justifié hors données — ÉTABLI ; [URL_OK] comme état terminal — RÉFUTÉ (R98).
16. (090) Grand delta ⇒ grand oubli — RÉFUTÉ comme équation (OGD, Farajtabar 2020) ; non-uniformité à établir par notre banc — RÉFUTÉ comme enjeu.
17. (093) Ancrage temporel de la rétention — ÉTABLI (Lopez-Paz & Ranzato ; NeurIPS 2024) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence) ; similarité entre tâches = facteur de confusion — ÉTABLI (Lee et al.).
18. (093) SENS « couches profondes = source disproportionnée » — ÉTABLI (Ramasesh) ; granularité par bloc — NON TESTÉ ; distinction par pertinence déjà existante — ÉTABLI (Zhao, PMLR v202).
19. (096) Aucune ressource nouvelle — CONSTAT. 20. (097) Aucune ressource nouvelle — CONSTAT.
21. (098) SENS « couches hautes = source principale de l'oubli » — ÉTABLI (Ramasesh, arXiv:2007.07400) ; reproposable comme objet de test — RÉFUTÉ (hors périmètre du modèle canonique).
22. (098) Arithmétique de tâche — ÉTABLI (Ilharco, arXiv:2212.04089) ; sélection des composants par importance — ÉTABLI (arXiv:2411.16139) ; restauration globale non sélective comme unique option — RÉFUTÉ.
23. (098) Magnitude des mises à jour comme prédicteur de l'oubli — ÉTABLI (arXiv:2602.20796) ⇒ « delta seul » insuffisant.
24. (098) TOST à deux niveaux (graine × item), nombre de graines justifié — ÉTABLI (arXiv:2610.23700).
25. (098) Régularisation adaptative par couche pondérée par la valeur propre du Hessien — ÉTABLI (arXiv:2608.15901) : effet « position de bloc » plausible, modulé par une propriété locale.
26. (098) « Delta seul » prédicteur suffisant — RÉFUTÉ (Gradient Projection Memory, arXiv:2103.09762).
27. (098) Localisation de l'oubli unique et stable dans la littérature — RÉFUTÉ (arXiv:2610.09835 ; arXiv:2406.09935) ⇒ mesure fonctionnelle exigée.
28. (103) La localisation de l'oubli par DISTANCE DE POIDS est un état de l'art, pas une mesure fonctionnelle — ÉTABLI [CLAIM_SUPPORTE] (arXiv:2601.18699 : 15–23 % de têtes réorganisées, seuil 2.5 σ, couches basses) ⇒ l'effet fonctionnel à norme appariée reste OUVERT.
29. (103) Le weight matching couche par couche (Git Re-Basin, arXiv:2209.04836) traite la symétrie de permutation — ÉTABLI [CLAIM_SUPPORTE] ; il n'établit PAS de dissociation fonctionnelle delta/position à norme appariée — OUVERT.
30. (103) Le TOST exige des bornes fixées a priori à partir du SESOI — ÉTABLI [CLAIM_SUPPORTE] (Lakens, PMC5502906) ⇒ le seuil 1e-3 de la proposition 104 est déclaré, non ajusté après coup.
31. (103) Preprint TOST TU/e — [URL_OK] seulement ; Kotha et al. arXiv:2309.10105 — [URL_OK] seulement ; Isager & Fitzgerald, Stack Overflow, Lakens SAGE — [URL_NON_CONFIRMEE] (403) : non citables.
32. (109) TOST : bornes d'équivalence fixées a priori sur une échelle d'effet, comparaison de grandeurs commensurables — ÉTABLI [CLAIM_SUPPORTE] (Lakens 2017, PMC5502906 ; tutoriel préprint TU/e).
33. (109) La conclusion d'équivalence serait structurellement impossible à n=5–10 — RÉFUTÉ : elle dépend du rapport SESOI/variance/n (tutoriel TOST ; MetricGate) ; la sous-puissance ne fonde pas non plus une conclusion de différence.
34. (109) arXiv:2611.23245 définit l'équivalence d'état d'entraînement par la RÉPONSE à une perturbation calibrée — ÉTABLI [CLAIM_SUPPORTE] ; c'est la notion que les contrats 255/257/259/261 cherchaient sans la nommer.
35. (109) Lakens, Scheel & Isager 2018 (SAGE/AMPPS) — [URL_NON_CONFIRMEE] (403) : non citable ; le préprint TU/e porte le claim.
36. (109) EmergentMind « minimal norm weight perturbations » — [URL_OK] seulement, agrégateur, non élevé (R98/R104).
37. (113) La mesure du profil de décodabilité par sonde est un instrument EXISTANT de la littérature CL — ÉTABLI [CLAIM_SUPPORTE] (Davari et al., CVPR 2022 : sonde linéaire par couche ; arXiv:2505.20970 : shifts représentationnels à la couche cachée) ⇒ proposer « mesurer le profil fonctionnel par sonde » comme idée neuve est RÉFUTÉ ; seule la granularité (par bloc, à dose appariée, sur banc minuscule) reste ouverte.
38. (113) Le SENS du profil par profondeur reproposable comme objet de test — RÉFUTÉ (Davari 2022 ; Ramasesh ; Zhao).
39. (113) Une sonde doit être interprétée CONTRE une tâche de contrôle (cibles permutées) — ÉTABLI [CLAIM_SUPPORTE] (Hewitt & Liang, D19-1275, critère de sélectivité) ⇒ clause de design du successeur : sonde contrôle obligatoire.
40. (113) « Une représentation peut changer sans perte de connaissance » (sortie ≠ représentation) — ÉTABLI [CLAIM_SUPPORTE] (Davari 2022 ; arXiv:2501.13453) ⇒ non reproposable tel quel ; c'est le cadrage, pas la découverte.
41. (113) CKA (Kornblith et al. 2019) offre une mesure de similarité représentationnelle sans sonde, greffable sur le même banc — ÉTABLI [CLAIM_SUPPORTE] comme instrument alternatif ; non exécuté au labo.
42. (113) Le rejeu aléatoire peut AUGMENTER l'oubli (non-monotonie en nombre d'échantillons rejoués) — [URL_OK] seulement (arXiv:2506.04377) : contre-exemple à « plus de rejeu protège toujours », non élevé en preuve.
43. (113) arXiv:2502.06422 (« Spurious Forgetting », ICLR 2025) — [URL_OK] seulement, reste INTERDITE (R108/R115) et absente de la proposition 114 — CONSTAT.
44. (113) L'identifiant arXiv:2505.20970 avait été attribué à « Davari et al. 2022 » — RÉFUTÉ : le titre réel est « Measuring Representational Shifts in Continual Learning: A Linear Transformation Perspective » (ré-ancrage R108/R115).
45. (114) arXiv:2203.13381 correspond bien à « Probing Representation Forgetting in Supervised and Unsupervised Continual Learning » (Davari et al., CVPR 2022) — VALIDÉ [CLAIM_SUPPORTE] (re-ancrage R115 par recherche du numéro seul ; résumé lu via extrait, texte intégral non lu) ; l'extrait soutient « a model's representation can change without losing knowledge about prior tasks ».
46. (114) Hewitt & Liang, D19-1275 : titre, venue (EMNLP-IJCNLP 2019, Hong Kong) et pages 2733–2743 confirmés par l'anthologie ACL — VALIDÉ ; statut [URL_OK] seulement (texte intégral non relu), le détail mécanique du control task reste NON TESTÉ.
47. (115) Hewitt & Liang, D19-1275 : référence élevée en [SOURCE_LUE] (métadonnées ACL relues : titre exact, EMNLP 2019, pages 2733–2743) — VALIDÉ ; le texte intégral n'est toujours pas relu, donc le détail mécanique de la tâche de contrôle reste NON TESTÉ. La méthode des tâches de contrôle (sélectivité de sonde) est citable comme EXISTANTE et comme fondement du témoin plancher exigé par I3.
48. (115) Davari et al. : titre et venue CVPR 2022 re-confirmés, mais l'identifiant arXiv 2203.13381 n'est PAS confirmé par le re-ancrage de cette session — il reste [URL_OK] (URL répond), donc NON citable comme preuve (R98/R115). La distinction décodabilité ≠ oubli qu'il porte (I4) est conservée comme cadrage, non comme claim supporté.

## Chapitre 8 — Banc sonde hors échantillon, 4 blocs × 3 doses (mission 114, exp 266)

**Structure et fonctionnement.** Banc tanh 6→2 sur données synthétiques : `X ~ N(0,1)` en R^6, classes `y = argmax(X@A.T)` (régions coniques de R^6, séparables par hyperplans) ; split train/test fixé a priori par index (716 exemples d'entraînement / 308 de test). Phase 2 : perturbation d'un seul bloc porteur `bloc ∈ {W1, b1, W2, b2}` à norme fixée `eps ∈ {0.0, 0.05, 0.1}` — `deltas[bloc] = rng.normal(...)/norme*eps`, tous les autres blocs recevant `np.zeros(shape)`. Mesure : sonde softmax réentraînée sur les représentations post-perturbation (train) et évaluée hors échantillon (test) — `sonde_acc_test` ; témoin plancher = `tanh(X@R1.T)` avec `R1 ~ N(0, 0.1²)` (projection quasi linéaire aléatoire R^6→R^16) — `plancher_acc_test`, `gain_vs_plancher`. Graines 0–4. Exp 266 = EXPERIMENT_VALID (dossier `dev-20261202-221025-328807`).

**Propriétés testées et résultats.**
1. La sonde hors échantillon bat le témoin plancher — VALIDÉ : `plancher_acc_test` 0.889–0.942 par graine, `gain_vs_plancher` strictement > 0 (min ≈ 0.003) ; le plancher reste élevé par construction (pré-activations d'écart-type ≈ 0.1·√6 ≈ 0.245, tanh quasi identité, erreur cubique ≈ 0.5 %), donc le gain mesure un résidu de non-linéarité.
2. La sonde dissocie la perte fonctionnelle du bloc porteur — RÉFUTÉ : à `eps` fixé, `sonde_acc_test` est identique pour les quatre blocs porteurs (seed 0, eps=0.1 : W1 0.974026 / b1 0.970779 / W2 0.964286 / b2 0.964286 ; seed 1 : 0.948052 / 0.951299 / 0.948052 / 0.948052) — écarts ≤ 0.0033, soit 1 exemple de test sur 308.
3. Le delta est réellement appliqué au bloc porteur (pas de code mort) — VALIDÉ : `delta_phase2_norm_W1` = 0.050000 quand W1 est porteur (seed 0, eps=0.05) et 0.000000 sinon ; lecture du code exécuté `_candidat.py` confirmant l'affectation par bloc et les zéros ailleurs.
4. Le croisement magnitude↔bloc (`permutation_blocs`) est le seul levier réel de 257 — RÉFUTÉ : la prémisse « le delta appliqué sous permutation a des normes égales à d'autres blocs ⇒ levier de magnitude » est contredite par `delta_phase2_norm_W1/fraction` = 1.134852 constant aux 4 doses (seed 0) et par l'effet nul de 266 à norme appariée ; l'hétérogénéité de normes entre blocs sous permutation (W1 0.680911 / b1 0.751156 / W2 0.389585, seed 0, f=0.6) n'établit qu'une hétérogénéité de normes, pas un effet fonctionnel.
5. « Sans témoin de recalibration, chute d'accuracy ≠ perte d'information » — NON CONCLUANT (inférence laissée OUVERTE, impact OPERATIONAL) ; c'est le seul bloquant du gate final (`inference_validation`).
6. Le design 266 départage la question posée (décodabilité vs magnitude du delta) — NON CONCLUANT : la sonde est insensible au bloc porteur à `eps` fixé, indépendamment de `eps` ; aucun effet fonctionnel mesurable n'est extrait sur ce banc.
7. Décision P1 de 114 — NON_CONCLUANTE (Critique, dernière de 19 décisions : 4 NON_TESTEE puis 15 NON_CONCLUANTE) ; statut final LIVRABLE_HOLD, DRIFT_NONE, dérive nulle, 13 composants PASS, seul bloquant `inference_validation`.

**Note de méthode (R118).** Avant d'interpréter un facteur manipulé comme une dose, vérifier dans le code exécuté que la réalisation aléatoire est partagée à travers les niveaux du facteur : si la graine du générateur incorpore la valeur du facteur, la « dose » n'est pas appariée. Et (R117) une variable manipulée à norme fixée par construction peut être mécaniquement active et produire un effet nul — c'est exactement le cas de 266.

## Chapitre 9 — Banc tanh 6→2, norme de delta appariée et effet du bloc porteur (mission 115, exp 268)

**Structure et fonctionnement.** Même banc tanh 6→2 que le chapitre 8 (données synthétiques, split fixé a priori, sonde HOS figée entraînée pré-dose, évaluée hors échantillon post-dose, témoin plancher Hewitt & Liang). Différence de design : le générateur de delta est instancié **une seule fois par graine**, l'unité directionnelle `unit[bloc]` est tirée dans la boucle graine **avant** les boucles bloc × dose, la permutation du témoin est tirée **hors** des boucles de dose, et la sonde est entraînée avant `phase('dose')` puis jamais réentraînée (R118/R119 conformes, vérifié sur le code exécuté `_candidat.py` via `voir_code=true`). Facteurs : `bloc ∈ {W1, b1, W2, b2}` × `f ∈ {0.05, 0.25}` (norme RELATIVE `delta_norm_rel = f`), 5 graines. Métriques écrites par ligne : `poids_pre_norm`, `delta_norm_abs`, `delta_norm_rel`, `cos_dir`, `hos_accuracy`, `hos_marge_moyenne`. Exp 268 = EXPERIMENT_VALID (dossier `dev-20261202-230606-238759`, 40 lignes).

**Propriétés testées et résultats.**
1. À norme RELATIVE égale, la norme ABSOLUE du delta varie fortement entre blocs — VALIDÉ : à f = 0.05, `delta_norm_abs` W1 = 0.122/0.109/0.181/0.262/0.173 selon la graine vs b1 = 0.038/0.043/0.036/0.030 — facteur ~7 entre blocs sur une même graine (seed 3 : W1 0.262420 vs b1 0.036243).
2. La norme (relative) seule organise la perte de décodabilité ; le bloc n'apporte pas de part explicative propre au-delà de l'échelle du bloc — VALIDÉ (preuve directe) : à f = 0.05 et graine appariée, `hos_accuracy` est quasi identique entre blocs (seed 3 : W1 0.595000 ; b1 0.603750 ; W2 0.603750 ; b2 0.603750) alors que les normes absolues diffèrent d'un facteur ~7.
3. La dispersion inter-graines de `hos_accuracy` est portée par l'échelle du bloc (‖poids_pre‖), pas par le bloc — VALIDÉ : ‖poids_pre‖ varie de 2.18 à 5.25 (W1) et de 0.60 à 2.34 (b1) selon la graine, et `hos_accuracy` varie de 0.528 à 0.756 — la perte suit la graine.
4. Le test propre de la question active est le COLLAPSE des quatre courbes en abscisse `delta/‖poids_pre[bloc]‖` — VALIDÉ comme critère (inférence VÉRIFIÉE par l'arbitre) : collapse ⇒ la norme relative suffit, non-collapse ⇒ part structurelle propre. Tout appariement unique (absolu ou relatif) confond structure et facteur d'échelle.
5. W1 : perte de décodabilité nette en appariement relatif — VALIDÉ ; b1 : profil quasi plat — VALIDÉ ; W2 : exactement invariant par construction du point de lecture sur h — VALIDÉ (constat de construction, non un effet mesuré).
6. La question active (le bloc porteur porte-t-il une part explicative propre ?) — NON CONCLUANTE : 268 montre que la norme relative organise la perte et que le bloc n'ajoute pas d'effet visible à graine appariée, mais le collapse n'est pas testé comme test formel ; la question reste NON TRANCHÉE.
7. Décision P1 de 115 — NON_CONCLUANTE (dernière de 29 décisions : 7 NON_TESTEE, 15 INVALIDE_METHODOLOGIQUEMENT, 7 NON_CONCLUANTE) ; statut final LIVRABLE_OK, DRIFT_NONE, dérive nulle, 13 composants PASS, aucune inférence non résolue, `couverture_preuves` N_A (mission dispensée).
8. Distinction de témoin à préserver dans toute conclusion ultérieure — CONSIGNÉE (arbitre) : témoin « labels permutés » (réalisation canonique Hewitt & Liang) ≠ témoin « représentations permutées » ; les deux ne sont pas interchangeables.

**Note de méthode (R118/R119).** Le défaut de 266 (générateur de delta re-tiré par (graine, bloc, eps), donc magnitude jamais manipulée à direction fixe) est corrigé dans 268 : `unit[bloc]` est tiré une fois par graine avant les boucles bloc/dose et la permutation du témoin est tirée hors des boucles de dose. Vérifier cette propriété dans le CODE SOUMIS au moment de la soumission — pas sur la déclaration d'hypothèse enregistrée.
