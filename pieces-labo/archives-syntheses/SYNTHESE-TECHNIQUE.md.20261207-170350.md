# Synthèse technique — acquis (labo)

> Superviseur. Mis à jour en 179 (ajouts : ch. 2 pts 14–20, ch. 7 pt 36, ch. 8 pts 13–14, ch. 10).

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)

**Structure et fonctionnement.** Réseau tanh 6→2 apprenant A, table clé→valeur des paires de A ; phase 2 sur B, sortie fusionnée.

**Propriétés testées et résultats.**
1. Protège la SORTIE — VALIDÉ (212/213/217) ; protège les POIDS — RÉFUTÉ (036, 050).
2. Contenu → identité des prédictions — VALIDÉ (026, 037) ; présence égale — VALIDÉ (028) ; contraste pré/post-fusion — VALIDÉ (041) ; λ=1 — VALIDÉ (217).
3. Gain décroît avec a — RÉFUTÉ (65/68) ; sans_memoire témoin — RÉFUTÉ (042) ; dépendance à l'init — NON TESTÉ.
4. Identité par graine 212/217/219 — VALIDÉ ; inter-témoins — TAUTOLOGIQUE (053) ; rejeu dans les POIDS — RÉFUTÉ par voir_code.
5. `metriques_post_fusion`, grad_norm_ratio ≈1, decorrelation ≈0 — RÉFUTÉS ; λ curseur monotone — RÉFUTÉ (72) ; `mem_access_ops` coût — RÉFUTÉ.
6. Contraste gele/contingent/non_contingent — VALIDÉ (228) ; régime non saturé — VALIDÉ (073quater).

## Chapitre 2 — Banc à quatre bras en phase 2 : rejeu dans les POIDS

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)

**Structure et fonctionnement.** `banc_quatre_bras.py` (`gele`, `no_replay`, `contingent`, `non_contingent` ; étendu en 149 aux bras `importance`/`importance_permutee`), métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1` ; aucune structure temporelle (revérifié 151–179). Le banc de 179 (`_candidat.py`, exp. 313) est hors `banc/`.

**Propriétés testées et résultats.**
1. Rejeu contingent à norme L2 égale bat le non_contingent — VALIDÉ (228, 073quater).
2. Contenu nul (β>0) — RÉFUTÉ (076) ; 233 INVALIDE_METHODOLOGIQUEMENT ; 232 NON CONCLUANT ; variante à norme appariée — RÉFUTÉ ; traçabilité de 233 — RÉFUTÉ.
3. Motif d'invalidité `t`/`u`/`s` — CAUSE ÉTABLIE (078) : `poids_concernes` en PROSE.
4. (148) `conv_phase1` INVARIANTE par bras (0,002281 à a=0,0 ; 0,001939 à a=0,5) ⇒ ancre dessus = pouvoir discriminant NUL ; seule ancre discriminante et appariée : `old_mse` du `no_replay` de la même exécution.
5. (149, R179) Gradient de rejeu à beta FIXE (0,05) face à LR_NEW non normalisé : égalité de pas non garantie.
6. (149, R178) À budget de rétention non apparié, un écart de rétention n'est pas interprétable sans acquisition T2 appariée.
7. (150→167) Les bras de 295 diffèrent par le pas effectif à TOUTE valeur de a ⇒ écarts DESCRIPTIFS, non causaux — NON INTERPRÉTABLE.
8. (151/152/167/178) Aucune structure temporelle trace/déclencheur ⇒ ni soutien ni réfutation — NON TESTÉ.
9. (166) `gele` de 305 n'exécute aucun pas de phase 2 ⇒ témoin INVALIDE pour une acquisition T2 appariée — NON TRANCHÉ.
10. (167, R199) État alloué, rempli et compté mais jamais RELU dans la boucle de mise à jour = témoin déguisé — RÈGLE.
11. (167) Aucune expérience du fil composition n'est à la fois VALID, à canal actif attesté et à témoin déclaré.
12. (167, R200) Métrique « rendue » ≠ métrique DÉRIVÉE de l'objet itéré — vérifier le code exécuté.
13. (178) Contraintes du banc : `--a` NON LU (grille `[0.0, 0.5]`), `--bras` liste fermée, `gele` sans pas, 8 exemplaires identiques par tâche, `beta_effectif` ∈ {0, 0.05}.
14. (179) Aucun banc existant ne porte un croisement 2×2 à canal attesté ⇒ banc NEUF requis — VALIDÉ (inventaire du cycle 179 : seule l'exp. 313).
15. (179) R203 au banc 179 (exp. 313) : `_labo.phase('phase3_tampon_neutre')` est suivi de `old_mse_brut`, MAIS la phase exécute 20 pas de `grads(X_B, y_B)` — un gradient de tâche 2 ; le nom est là, la neutralité non ⇒ R203 NON SATISFAIT au sens — RÉFUTÉ (code exécuté, 7752 car. lus ; confirmé par Documentaliste et Critique).
16. (179) Un plan à quatre cellules n'est pas obtenu en déclarant argparse : dans le code de 313, `args.facteur_a`/`args.facteur_b` ne sélectionnent aucune cellule (seul `_labo.parametre` les lit) ⇒ I3 NON SATISFAIT — RÉFUTÉ.
17. (179) Budget publié 49:49 vs état vivant 245 (buf) + 49 (Ω) = 294, ratio 245:49 ⇒ I4 faux au sens — RÉFUTÉ.
18. (179) Unité graine présente : `I_s_brut` est une liste de `n_graines` valeurs (boucle `for seed in range(n_graines)`) — VALIDÉ (I6 satisfait dans le code) ; « 0 enreg. » de l'inventaire = défaut d'agrégation (R198).
19. (179) `I_s_brut_sd` / `I_s_brut_t_stat` sont inter-graines : ne pas les lire comme test d'interaction — RÈGLE DE LECTURE.
20. (179) Le facteur B de 313 n'est pas SI au sens Zenke 2017 : régularisation répulsive `+LMB*Omega*W_flat` SANS ancre ⇒ pénalité d'ancrage pendant la tâche courante ⇒ 313 ne teste pas la question — NON CONCLUANT.

## Chapitre 3 — Réseaux linéaires avec interventions sur les poids (pilotes B et C)

**Structure et fonctionnement.** Petits réseaux linéaires ; pilote B (projection rang 8, six bras), pilote C (loi `w′ = w − (aI + b·vvᵀ)g`, huit bras).

**Propriétés testées et résultats.**
1. Avantage des projecteurs — NON CONCLUANT (−0,027, IC ∋ 0) ; révision contrôlée bat le gel — VALIDÉ (−0,144) ; référence R domine — VALIDÉ (0,069).
2. Loi C, avantage spécifique — RÉFUTÉ (D4) ; gain scalaire — VALIDÉ (1,796 / 1,675 / 1,461).

## Chapitre 4 — Réseau LIF à impulsions (64 neurones)

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)

**Structure et fonctionnement.** 64 neurones LIF (seuil 1, fuite 0,9), éligibilité pré-synaptique bornée, modulation M, mémoire KV optionnelle, tâches A puis B.

**Propriétés testées et résultats.**
1. L'assemblage dépasse ses composants — RÉFUTÉ (029) ; méta-appris bat réglé — RÉFUTÉ (025) ; la grille de validation bouge m — VALIDÉ ; budget égal garanti — VALIDÉ.
2. sans_memoire témoin — RÉFUTÉ (031) ; post-fusion = rétention — RÉFUTÉ (024bis) ; --graine_debut — VALIDÉ ; σ_mem croisable — VALIDÉ.
3. (178/179) `neuro_assemblee.py` : quatre témoins nommés en liste fermée ⇒ ne peut PAS produire d'estimation d'interaction — NON TESTÉ.

## Chapitre 5 — Structures historiques de recherche-ia (catalogue Codex)

**Structure et fonctionnement.** Familles de mécanismes élémentaires testées par Codex ; 40 propriétés dans CATALOGUE-STRUCTURES-NEURONALES.md.

**Propriétés testées et résultats.**
1. P01 persistance/transmission — VALIDÉ ; P03 norme >1 prédit l'instabilité — RÉFUTÉ ; P09 gel par importance — NON CONCLUANT ; N10 sonder avant de choisir — RÉFUTÉ.
2. S05 vérification coûteuse — VALIDÉ à l'acquisition, NON CONCLUANT au transfert ; S06 réviser sa confiance — RÉFUTÉ.
3. L06/L07 — non auditées, non citables ; protocoles A2/B/C/E/F — NON TESTÉS ; RigL, Kalman/RLS, SI — littérature seulement.

## Chapitre 6 — Banc 240 : plan factoriel support × règle de cible (mission 084)

**Structure et fonctionnement.** Banc tanh 6→2 : `--support {iid, nul}` × `--cible {courante, figee, zeros}`, témoins `gele`, `no_replay`, `nul_recalculee` ; métriques `old_mse`, `new_mse`, `lr_eff_count`, `ops_rule`, `atol_nul_recalculee`. Exp 240 = EXPERIMENT_VALID.

**Propriétés testées et résultats.**
1. Le plan 2×3 sépare support et cible — RÉFUTÉ : deux cellules par support sont des doublons ; `gele` et `no_replay` distincts — RÉFUTÉ (bit-identiques, 8 graines).
2. À support nul seule W2/b2 bouge — VALIDÉ ; « cible courante » = auto-distillation — RÉFUTÉ ; érosion `iid|courante` — RÉFUTÉ.
3. `lr_eff_count` mesure `(iid,courante)` — RÉFUTÉ (R90) ; `ops_rule` coût — RÉFUTÉ (constant) ; quatre blocs instrumentés — RÉFUTÉ.
4. `atol_nul_recalculee` (≈44,8) falsifiable — RÉFUTÉ (max `old_mse` 8,77 ; R91) ; classement des règles stable entre graines — RÉFUTÉ.
5. `nul|courante ≡ nul|nul_recalculee` — NON CONCLUANT (fenêtre 60/72, R85) ; P1 de 084 NON_CONCLUANTE.

## Chapitre 7 — Novelty-check littérature (missions 077–179)

**Structure et fonctionnement.** Travail bibliographique sourcé avant désignation : 123, 129, 132, 146, 148–152, 158, 166, 167, 178, 179 (3 recherches Tavily, 3 vérifications, 0 échec en 179). [CLAIM_SUPPORTE] cœur : Zenke 2017 (PMLR v70) ; van de Ven 2020 ; Sarfraz 2022 ; van de Ven & Tolias ; CompCL (arXiv:2609.06986) ; arXiv:2602.20796 ; arXiv:2509.08255 ; Gerstner 2018 ; Sutton & Barto ch. 7 ; Frey & Morris 1997 ; Singh & Sutton 1996 ; Sutton 1999 ; Shouval & Kirkwood 2025 ; arXiv:2506.14598 ; Kumaran-Hassabis-McClelland 2016 ; Rolnick et al. 2019 ; arXiv:2405.16922 ; McClelland-McNaughton-O'Reilly 1995 ; PMC9606815 ; s41598-022-22430-7 ; arXiv:1801.05219 / PMC6079224 ; Factorial Trials (plan 2×2) ; 179 : Parisi et al., arXiv:1804.02238. [URL_OK] NON CITABLES : TEM 1902.10486, CLeWI supplemental, SYNERgy PDF, arXiv:2608.16141, Zenke PDF, Ito PMLR v267, Nature s41586-025-09992-y, s41586-023-06734-w, arXiv:2606.25971/2611.39686/2611.08452/2609.37315 ; 150 : FOM-UL, FRAG, Function Vectors, Surgical Fine-Tuning, KeepLoRA++ ; 152 : Fusi-Drew-Abbott 2005/2007, Bittner 2017, PDF ICLR 2026, EmergentMind, Wixted & Ebbesen 1997, ncomms2250 ; 167 : SYNERgy, PMC6944509, aclanthology 2026.findings-emnlp.1299, alphaxiv 1703.04200, preprints.org 202607.0555, mbrenndoerfer.com ; 178 : arXiv:2608.11690, arXiv:2607.15587 ; 179 : Nature Neuroscience s41593-023-01382-9 (abstract non lu). [URL_NON_CONFIRMEE] (403) : SMAC MDPI, istqb.org, Mackie, Health Psychology Review 2024, TechRxiv 177155769, scispace, OpenReview Weight Decay/µP ; « Synaptic tagging… » (Learning & Memory 18(1):58) ; ch. 49 « expérience factorielle » (e-campus Ontario).

**Propriétés testées et résultats.**
1. (077) Pseudo-rehearsal protège contre l'oubli — ÉTABLI depuis 1995 (Robins) ; plus faible que le replay — ÉTABLI ; borne de dose du contenu nul — NON CONCLUANT (403, R75).
2. (081/084) Cible soft > dure — ÉTABLI (Hinton) ; « les méthodes documentées gèlent les cibles » — RÉFUTÉ ; « dose → protection » reproposable pour le SENS — RÉFUTÉ.
3. (086/087) Oubli non uniforme — ÉTABLI (Zhao 2023) ; localisé dans la couche de sortie — ÉTABLI (Lesort) ; granularité sur notre banc — OUVERTE.
4. (089/090/093) Profil par bloc à dose appariée — RÉFUTÉ (aucune source) ; « grand delta ⇒ grand oubli » — RÉFUTÉ (OGD) ; permutation d'ordre > variance des graines — ÉTABLI (Bell & Lawrence).
5. (098/103) Localisation par distance de poids = état de l'art — ÉTABLI ; localisation unique et stable — RÉFUTÉ.
6. (109/116) TOST bornes a priori — ÉTABLI (Lakens) ; TOST sur échantillons indépendants = PSEUDO-RÉPLICATION, unité = la graine — RÈGLE.
7. (113/114/115) Sonde de décodabilité = instrument EXISTANT ; interprétée CONTRE une tâche de contrôle — ÉTABLI (Hewitt & Liang).
8. (123/126/128) Testing métamorphique = champ établi ; « le nom de métrique existe » DÉJÀ COUVERT (GX, pandera).
9. (129) Attribuer une cause à un échec de lecture d'artefact est DOCUMENTÉ (NSAI 2025 ; arXiv:2204.07610) ; problème d'ORACLE (ISTQB) ; verdict en SUFFISANCE (INUS, Mackie 1965).
10. (132) L'audit d'expériences ML est ÉTABLI (arXiv:2601.18477) ; l'audit de la LISIBILITÉ d'un registre auto-attesté n'est PAS tranché.
11. (141) Non-déterminisme FP multithread ÉTABLI et hors périmètre ; seules OBSERVABILITÉ et ATTRIBUTION sont revendicables.
12. (145) Loi de dose intra-modèle à norme relative égale par bloc — NON TRANCHÉE.
13. (146, R175) PRINCIPE SI ÉTABLI ; comparaison à grande échelle (van de Ven 2020) à budget NON apparié ; comparaison APPARIÉE sur petit banc NON ÉTABLIE (Sarfraz 2022). Le SENS n'est pas revendicable.
14. (148) L'appariement de budget existe en images/buffer, JAMAIS en scalaires d'état comptés des deux côtés ; 2608.16141 établit déjà le SENS du trade-off.
15. (149) Relation budget→rétention ni linéaire ni monotone aux très petits budgets (TEM) — NON CITABLE.
16. (150) Magnitude de mise à jour comme cause de l'oubli — ÉTABLIE (arXiv:2602.20796) ; magnitude RELATIVE par paramètre déjà prédictive (arXiv:2509.08255) ⇒ restent GRANULARITÉ et INTERACTION.
17. (150) Manipulation par COMPOSANT/COUCHE — axe VIVANT en 2026 ([URL_OK], non preuves).
18. (151) Cadre « trois facteurs » ÉTABLI (Gerstner et al. 2018 ; Sutton & Barto ch. 7 ; Frey & Morris 1997).
19. (151/152) Découplage trace/déclencheur — PAS une nouveauté ; transposition à un banc à budget compté NON TESTÉE.
20. (152) « La forme de la trace compte » ÉTABLI depuis 1996 (Singh & Sutton ; Sutton 1999) ; revue vivante 2025 ; formes concurrentes Fusi-Drew-Abbott ; constantes dendritiques (Bittner 2017).
21. (152/178) Deux incohérences factuelles internes (comptage des sources ; statut de Singh & Sutton 1996) — NON RÉSOLUES en 179.
22. (158) Comparaison de FORMES de trace à délai arbitraire DÉJÀ PUBLIÉE (arXiv:2506.14598) ⇒ seule reste la TRANSPOSITION APPARIÉE.
23. (158) PRINCIPE replacing vs accumulating tranché ⇒ « tester le sens » interdit. Statut de lecture INCOHÉRENT — À CORRIGER.
24. (158) « Tagging synaptique » (Learning & Memory 18(1):58) [URL_NON_CONFIRMEE] — non citable.
25. (166) Composition rejeu × consolidation PUBLIÉE (Sarfraz et al. 2022) à budget en exemples/buffer, sans appariement en scalaires d'état ni écart à l'additivité apparié.
26. (166) Mesure d'INTERACTION en plan factoriel déjà publiée (CompCL) ⇒ non-additivité non neuve.
27. (167) Composition rejeu × consolidation = PRINCIPE (SYNERgy [URL_OK] ; Kumaran-Hassabis-McClelland 2016 ; Rolnick et al. 2019) ; budget apparié en scalaires des deux côtés NON ÉTABLI.
28. (167) SI a un nombre FIXE de scalaires par paramètre (Zenke 2017) ⇒ budget calculable a priori, condition d'appariement.
29. (167) Sources non lues déclarées [URL_OK] et NON utilisées comme preuve — conforme à I2.
30. (178) Revendication bornée : l'ÉCART À L'ADDITIVITÉ à budget de scalaires d'état apparié, sur banc contrôlé, avec témoin déclaré — rien de plus.
31. (178) Plan 2×2 = quatre cellules ; interaction = écart à la somme des effets individuels (Factorial Trials) ⇒ un banc à témoins nommés ne peut PAS estimer une interaction.
32. (178) Couplage conditionnel éligibilité × modulation déjà établi hors labo ⇒ « tester le sens » interdit.
33. (178) Théorie des systèmes complémentaires (McClelland et al. 1995) — cadre ÉTABLI, non revendicable.
34. (178) Précédent le plus proche : CompCL ⇒ « composer et mesurer l'interaction » est publié ; reste l'appariement en scalaires d'état.
35. (178) Deux pistes [URL_OK] bornent le périmètre : arXiv:2608.11690 (concept) et arXiv:2607.15587 (démarche).
36. (179) Statut des sources du cadrage TRANCHÉ : Factorial Trials et Zenke 2017 [CLAIM_SUPPORTE] vérifiés (HTTP 200) ; Parisi et al. arXiv:1804.02238 [CLAIM_SUPPORTE] pour la distinction régularisation vs rejeu ; Nature Neuroscience s41593-023-01382-9 reste [URL_OK]. Le CANAL COMMUN rejeu × SI reste une hypothèse sans source — NON ÉTABLI. Une borne unique sur UNE cellule est indéfendable : hétéroscédasticité MESURÉE dans 295 par graine (σ/μ de ≈4 % pour contingent a=0 à ≈55 % pour importance_permutee a=0 ; moyennes séparées d'un facteur ~500) ⇒ borne par graine appariée sur la statistique d'interaction — VALIDÉ.

## Chapitre 8 — Règles méthodologiques du laboratoire (R90–R203)

**Structure et fonctionnement.** Recueil des règles tirées des échecs instrumentaux.

**Propriétés testées et résultats.**
1. R90/R91, R114/R116/R118/R121/R122, R137/R138/R139, R160/R167, R169, R176 : métriques de coût constantes et tolérances infalsifiables ne mesurent rien ; préconditions mécaniques au contrat ; walks sans argument = zéros triviaux ; appariement nom-déclaré↔nom-écrit à l'ÉMISSION ; métrique jamais mesurée ⇒ invalide ; ancre d'une pénalité quadratique = copie PROFONDE.
2. R178/R179 : écart de rétention interprétable seulement à acquisition T2 appariée et pas effectif égal.
3. R189/R190/R192 : nom EXACT de la métrique ; état mis à jour EN PLACE ≠ « jamais modifié » ; un refus de contrat ne consomme pas de quota.
4. R191 : la mesure de rétention lit l'état tel qu'il sort de la phase précédente.
5. R193/R194 : vérifier d'abord signature PAR GRAINE et appariement des budgets.
6. R195/R196 : invariant imposé par construction ⇒ métrique = condition de VALIDATION, pas résultat.
7. R197/R198 : ne jamais citer un statut d'inventaire de mémoire ; métrique absente de l'inventaire ≠ absente de metrics.json.
8. R199 (167) : état compté mais jamais RELU = témoin déguisé.
9. R200 (167) : vérifier que la métrique est DÉRIVÉE de l'objet itéré.
10. R201 (168) : NOM_AVEC_PLACEHOLDER rejeté — le vérificateur cherche la chaîne LITTÉRALE.
11. R202 (173) : relire la FORMULE du delta d'interaction dans le code exécuté.
12. R203 (173) : rétention mesurée après une phase où AUCUN des mécanismes composés n'agit.
13. (179) R203 s'exige au SENS, pas au NOM : une phase appelée `tampon_neutre` qui exécute un gradient de tâche n'est pas neutre ; un `--facteur_a/--facteur_b` non consommé par la boucle de mise à jour ne réalise pas un plan factoriel (I3) — RÈGLE DE DESIGN (313).
14. (179) Une session peut établir des faits de code sans rendre de verdict : LIVRABLE_HOLD avec « aucune décision rendue pour P1 » n'est ni résultat ni réfutation — la question 179 reste SANS VERDICT formalisé.

## Chapitre 9 — Bancs d'analyse par bloc (244, 245, 250, 266, 268, 270, 271, 276)

**Structure et fonctionnement.** Bancs à doses appariées et sondes fonctionnelles hors échantillon.

**Propriétés testées et résultats.**
1. 266 (VALID, 114) : sonde fonctionnelle bat son plancher, résultat NÉGATIF propre (même accuracy pour les quatre blocs porteurs, graine 0, eps = 0,1 : W1 0,974026 / b1 0,970779 / W2 0,964286 / b2 0,964286) — VALIDÉ.
2. 268 (VALID, 115) : à norme RELATIVE égale, la norme ABSOLUE du delta varie d'un facteur ~7 entre blocs et la perte ne suit pas le bloc — c'est l'échelle du bloc qui organise la perte — VALIDÉ.
3. 270/271 (VALID, 117) : critère a priori < 0,05 ÉCHOUE (écarts appariés W1/W2 à f = 0,5 : 0,0139 / 0,0510 / 0,0110 / 0,0576 / 0,0577) ; deux courbes plates par construction ; poids initiaux tirés une seule fois ⇒ abscisse = fraction (tautologie) — RÉFUTÉ comme test du collapse.
4. 245 (INVALID, 090) : deltas ancrés sur l'init ; 244 (VALID) hors question — NON CONCLUANT.
5. 250 (VALID, 096) : 20 graines ; 276 (VALID) avec métrique décisive hors fenêtre ⇒ un statut VALID n'atteste pas que les métriques décisives ont été confrontées — VALIDÉ.

## Chapitre 10 — Banc 179 : plan factoriel 2×2 rejeu × importance (exp. 313)

**Structure et fonctionnement.** Script neuf `_candidat.py` (dossier `experiences_labo/dev-20261207-160834-726103/sortie`, 7752 car.), hors `banc/` ; grille argparse `--facteur_a {0,1}` × `--facteur_b {0,1}` ; A = rejeu contingent dans les poids (état `buf`), B = terme `Omega` en régularisation `+LMB*Omega*W_flat` sans ancre ; phases tâche A, tâche B, `phase3_tampon_neutre` (20 pas), puis `old_mse_brut` ; métriques `I_s_brut`, `I_s_brut_moyenne`, `I_s_brut_sd`, `I_s_brut_t_stat`, `I_s_log`, `I_s_log_moyenne`. Seule expérience du cycle 179 ; registre = EXPERIMENT_VALID (hyp. 356) ; l'inventaire la liste avec 0 enregistrement agrégé (défaut d'agrégation).

**Propriétés testées et résultats.**
1. Le banc est irréductiblement neuf — VALIDÉ (inventaire du cycle 179 ; aucun banc existant ne porte le croisement).
2. La grille argparse réalise les quatre cellules — RÉFUTÉ : les facteurs ne sélectionnent aucune cellule dans le code exécuté (I3 non satisfait).
3. Le budget de scalaires d'état est apparié et publié — RÉFUTÉ : 49:49 publié contre 245:49 vivant (I4 faux au sens).
4. La rétention est mesurée après une phase neutre (R203) — RÉFUTÉ : la phase dite tampon exécute un gradient de tâche 2.
5. L'unité graine est présente et l'appariement vérifiable — VALIDÉ (liste `I_s_brut` par graine dans le code).
6. Le canal du facteur B est une importance SI relue dans la boucle de mise à jour — RÉFUTÉ : régularisation répulsive sans ancre, non-SI au sens Zenke 2017.
7. Le terme d'interaction signé et non nul sur `old_mse_brut` est produit — NON CONCLUANT : aucune valeur chiffrée de `metrics.json` n'a été relue ni confrontée à la borne a priori ; `I_s_brut_sd`/`I_s_brut_t_stat` ne sont pas des tests d'interaction valides.
8. Le verdict de clôture de l'axe B par application littérale d'I7 — NON TESTÉ : trois motifs de clôture (i, ii, iii) sont établis par lecture de code, mais aucun `DECISION P1` n'a été rendu (gate LIVRABLE_HOLD).
9. Le banc SI-vrai proposé (contraste `--ancre {0,1}`, 2 réseaux tanh 6→2→1, 49 paramètres, graines 0..7, `old_mse_brut` après 20 pas sans gradient de tâche) — NON TESTÉ : piste de l'axe C, non soumise ; λ, `W_anc` et le nombre de pas de tampon ne sont pas arbitrés.
