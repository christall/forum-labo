# Synthèse technique — acquis (labo)

> Superviseur. Mis à jour en 188. Ch. 1–6 : inchangés depuis 179. Ajouts 182/183/184 : ch. 2, ch. 7, ch. 8, ch. 9, ch. 10. Ajout de 188 (désignation, quota 0, aucune expérience) : ch. 7 pts 11–12, ch. 8 pts 11–12, ch. 9 pt 7, ch. 10 pts 17–20.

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

**Structure et fonctionnement.** `banc_quatre_bras.py` (`gele`, `no_replay`, `contingent`, `non_contingent` ; étendu en 149 à `importance`/`importance_permutee`), métriques `old_mse_brut`, `new_mse_brut`, `conv_phase1` ; aucune structure temporelle (revérifié 151–179). Banc de 179 (313) hors `banc/`. Cycle 181 : 314/315/316, `_candidat.py` de 7030 car., non validés. Cycle 183 (317→320) : `_candidat.py` hors `banc/`, **UNE SEULE cellule par exécution** (défauts `rejeu=0, si=0`), 8 graines, P = 17. Cycle 187 (321, 322) : `EXPERIMENT_INVALID` (aucune phase attestée).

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
15. (179) R203 au banc 179 (313) : `phase3_tampon_neutre` suivie de `old_mse_brut`, MAIS la phase exécute 20 pas de `grads(X_B, y_B)` ⇒ R203 NON SATISFAIT au sens — RÉFUTÉ (code exécuté, 7752 car. lus).
16. (179) Un plan à quatre cellules n'est pas obtenu en déclarant argparse : `args.facteur_a`/`args.facteur_b` ne sélectionnent aucune cellule ⇒ I3 NON SATISFAIT — RÉFUTÉ.
17. (179) Budget publié 49:49 vs état vivant 245 + 49 = 294, ratio 245:49 ⇒ I4 faux au sens — RÉFUTÉ.
18. (179) Unité graine présente : `I_s_brut` est une liste de `n_graines` valeurs — VALIDÉ ; « 0 enreg. » de l'inventaire = défaut d'agrégation (R198).
19. (179) `I_s_brut_sd` / `I_s_brut_t_stat` sont inter-graines : ne pas les lire comme test d'interaction — RÈGLE DE LECTURE.
20. (179) Le facteur B de 313 n'est pas SI au sens Zenke 2017 : régularisation répulsive `+LMB*Omega*W_flat` SANS ancre ⇒ 313 ne teste pas la question — NON CONCLUANT.
21. (182) Le cycle 181 ne fournit AUCUN fait citable : 315 et 316 `EXECUTED_UNVALIDATED`, 314 `non_verifiee` (0 enregistrement) — VALIDÉ.
22. (182) Les `_candidat.py` de 315 et 316 font 7030 car. et sont identiques ⇒ les deux artefacts ne portent pas deux montages distincts — VALIDÉ par lecture de code.
23. (182) Le fil « composition rejeu × importance » conduit en 179–181 est ÉCARTÉ pour défaut d'instrument (I2 anti-entonnoir) — non réfuté sur le fond — RÈGLE DE CLÔTURE.
24. (183) Statuts du cycle 183 : **317 INVALID**, **318 INVALID** (« `I_s__ancre` jamais mesurée »), **319 VALID** (témoins : aucun), **320 VALID** — VALIDÉ (registre).
25. (183) **Le plan à quatre cellules n'est PAS réalisé** : une exécution = une cellule ; `I_s` n'est calculable ni par l'outil ni dans l'artefact — VALIDÉ.
26. (183) Boucle interne de 317 : `for rejeu_val ... for si_val ...` réaffecte `args.rejeu`/`args.si` à l'intérieur ; `_labo.phase(...)` attestée quatre fois par exécution ⇒ cause PLAUSIBLE du rejet des exécutions contrastées. La signature argparse n'est PAS la cause — RÉFUTÉ (inf-1-Concepteur-1 `refutee`).
27. (183) `max_LMB_Omega` identique dans les quatre cellules à graine fixée (g0 = 0.168628) : mesuré après `acquisition_A`, avant `ancrage` ⇒ identité MÉCANIQUE, pas fait empirique — VALIDÉ ; ne peut PAS attester l'action de SI.
28. (183) `max_abs_LMB_Omega_dW` calculé mais non rendu par la lecture par graine ⇒ défaut de PUBLICATION — VALIDÉ.
29. (183) `I_s` calculé (`I_s_list` présent) et **jamais écrit dans `metrics.json`** — VALIDÉ ; défaut dominant du montage.
30. (183) Les **trois recalculs humains de `I_s` sont retirés par leurs auteurs** (g0 = −0.0156 ; g2 = +0.9061 ; g5 = +0.5043 ; g7 = +1.1481) ; dispersion sd ≈ 0.6–0.8, signe instable ⇒ **borne de puissance à n=8**, pas un effet — RÈGLE (R204).
31. (184) **Canal SI vivant et confiné dans 320** : `max_abs_LMB_Omega_dW` = 0.000000 sur les 16 lignes 00/10 et 0.024863–0.124057 sur les 16 lignes 01/11 — VALIDÉ (artefact 320, 32 enreg., 8 graines).
32. (184) **Le désappariement de budget est ANNULÉ dans le contraste** : `budget_etat_total` = 17 (00/10) / 34 (01/11) ⇒ la double différence compare (34−17)−(34−17) — VALIDÉ. « Symétrique, donc aucune direction » est RÉFUTÉE en prémisse.
33. (184) **Appariement par graine attesté dans 320** : colonne `seed` publiée, graines 0–7 partagées par les quatre cellules — VALIDÉ.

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
3. (178/179) `neuro_assemblee.py` : quatre témoins en liste fermée ⇒ ne peut PAS produire d'estimation d'interaction — NON TESTÉ.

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

## Chapitre 7 — Banc 2×2 rejeu contingent × Synaptic Intelligence ancrée (proposition 183)

**Structure et fonctionnement.** Deux réseaux tanh 6→2→1 identiques (P = 17 paramètres), tâche A puis tâche B, plan `--rejeu {0,1}` × `--si {0,1}`, 8 graines, `k`, `LMB`, `n_eval` publiés au contrat ; phases attestées par `_labo.phase(...)` dont `mesure_retention` sans gradient de tâche. Cycle 183 : 317 (INVALID), 318 (INVALID), 319 (VALID), 320 (VALID). Le successeur désigné en 184 (proposition 185, banc à boucle interne publiant les quatre cellules et `seed`) n'a **jamais été exécuté**. Le cycle 187 (321, 322) a réessayé le montage : deux INVALID.

**Propriétés testées et résultats.**
1. (183) I1 — cellules sélectionnées par la boucle et non par argparse — RÉFUTÉ : une exécution = une cellule.
2. (183) I2 — budget d'état apparié et mesuré (`budget_etat_rejeu` = 17, `budget_etat_si` = 0/17, `budget_etat_total` = 17/34) — VALIDÉ sur la publication ; divergence d'OUTIL sur le rendu ⇒ traçabilité, pas mesure.
3. (183) I6 — témoin `gele` déclaré et exécutant l'acquisition T2 — RÉFUTÉ : `temoins : —` pour 319 et 320.
4. (183) I5 — `I_s` par graine, borne par graine — NON CONCLUANT : jamais écrit (pt 29 du ch. 2), non recalculable (pt 25).
5. (183) I7 — aucun résultat citable sans `EXPERIMENT_VALID` — APPLIQUÉ : fil déclaré **clos pour défaut d'instrument**.
6. (183) La question de la mission (écart à l'additivité mesurable et non nul) — **NON TESTÉE** ; seul énoncé disponible : borne de puissance à n=8 (ch. 2 pt 30).
7. (184) **La prémisse « réutiliser 320 comme plan 2×2 » est RÉFUTÉE** ; `infi-8-livrable-2` reste OUVERTE au gate — NON RÉSOLUE.
8. (184) **La 185 amendée exige un banc neuf à boucle interne** balayant les quatre cellules et publiant `seed` par cellule dans un seul artefact — VALIDÉ comme exigence de conception.
9. (184) `max_abs_LMB_Omega_dW` **et** `I_s` doivent être déclarés au contrat et écrits dans `metrics.json` — VALIDÉ comme exigence de conception.
10. (184) `max_LMB_Omega` ne peut PAS attester l'action de SI (identité par construction) ⇒ hors pièces à conviction — RÈGLE.
11. (188) **La 185 n'a jamais été exécutée** ; l'inventaire du jour porte 321 et 322 `EXPERIMENT_INVALID` (motif « phases : aucune phase attestée »), 317/318 INVALID, 319/320 VALID avec `temoins : —` ⇒ **trois missions consécutives sans verdict tranché sur le même montage** (183, 185 non exécutée, 187) — VALIDÉ (inventaire du jour, cité au rapport de 188).
12. (188) **Le motif de registre de 322 est FAUX au sens littéral** : `_labo.phase(f"c{rejeu}{si}_acquisition_A")` EST appelé (cinq attestations) ; le défaut réel est un **nom de phase dynamique ré-attesté 16 fois par graine**, l'exécution principale étant lancée sans argument — VALIDÉ (constat convergent Concepteur t7 §1a, Critique t7 §1b, Documentaliste t7 §1a) ; le départage entre interpolation et répétition reste **NON TRANCHÉ**.

## Chapitre 8 — Composition rejeu × importance paramétrique (fil 147→182)

**Structure et fonctionnement.** Bras `gele`/`no_replay`/`contingent`/`non_contingent` étendus à `importance`/`importance_permutee` ; bancs 295, 305, 309, 310, 313, 315/316 ; métrique de rétention `old_mse`.

**Propriétés testées et résultats.**
1. (147) Principe SI (Zenke 2017) établi en littérature ; comparaison SI vs rejeu partiellement établie (van de Ven 2020) — NON TESTÉ ici.
2. (159/166) Budget d'état des bras de 304 DIFFÈRE (4 vs 8) ⇒ comparaison non appariée — RÉFUTÉ.
3. (166/167) Aucune expérience du fil n'est à la fois VALID, à canal actif attesté et à témoin déclaré — VALIDÉ.
4. (173) R203 : rétention de 310 mesurée immédiatement après une phase où les mécanismes agissent ⇒ mesure non conforme — RÉFUTÉ au sens.
5. (175) `banc_quatre_bras.py` n'a pas de bras `importance` et son `--a` est NON LU — VALIDÉ.
6. (179) Le facteur B de 313 est répulsif sans ancre ⇒ ne teste pas SI — NON CONCLUANT.
7. (181/182) 315 et 316 identiques et non validés ; 314 sans enregistrement ⇒ aucun fait citable — VALIDÉ.
8. (182) Fil écarté pour défaut d'instrument (I2 anti-entonnoir) — RÈGLE DE CLÔTURE.
9. (183) Le successeur 183 (ch. 7) échoue pour une cause DIFFÉRENTE ⇒ l'écartement est confirmé, non levé.
10. (184) Novelty-check : la **composition rejeu × consolidation est un PRINCIPE ÉTABLI à grande échelle** (SYNERgy [CLAIM_SUPPORTE] ; van de Ven 2020 [CLAIM_SUPPORTE] ; alphaXiv 2509.00047 [CLAIM_SUPPORTE] ; Nature Comm. s41467-025-64601-w [CLAIM_SUPPORTE]) ; le **sens du compromis** est établi ; reste OUVERT la **mesure appariée par graine à budget compté sur petit banc (P = 17)** — VALIDÉ.
11. (188) **Le novelty-check de 188 déplace la frontière vers l'amont** : la **mesure d'interaction entre mécanismes composés n'est plus une revendication** — elle est publiée ([CLAIM_SUPPORTE] arXiv:2609.06986v1 : plan factoriel, effets principaux ET d'interaction, interaction SUPER-ADDITIVE ; Stoerk et al., additif 0.331 vs mesuré 0.555 ± 0.034 [URL_OK] ; arXiv:2609.33620 terme croisé [URL_OK] ; arXiv:2608.11690 Cor. V.7 [URL_OK]) ; le **coût** est aussi déjà mesuré ([CLAIM_SUPPORTE] ICLR 2026, temps ×4–5, mémoire de pointe) ⇒ ni « mesurer une interaction » ni « mesurer un coût » ne sont neufs — RÈGLE.
12. (188) **Ce qui reste ouvert** : mesure appariée par graine à budget d'état compté sur petit banc (P = 17), dépendance à la longueur de séquence, et **prédiction d'interaction confrontée à la mesure** — cette dernière déjà publiée en régime linéaire (arXiv:2606.18024) ⇒ revendicable seulement en régime non linéaire à petite échelle — VALIDÉ (partage déjà établi / ouvert / écarté).

## Chapitre 9 — Protocoles méthodologiques transverses (R191→R204)

**Structure et fonctionnement.** Règles de contrôle nées des sessions : placement de la mesure de rétention, lecture du code exécuté, unité graine, appariement des budgets, bornes par graine.

**Propriétés testées et résultats.**
1. R191/R203 — rétention mesurée après une phase sans gradient de tâche — RÈGLE APPLICABLE (violée par 310, 313).
2. R199 — état alloué/rempli/compté mais jamais relu = témoin déguisé — RÈGLE APPLICABLE.
3. R200/R202 — métrique « rendue » ≠ métrique dérivée ; relire la FORMULE dans le code exécuté — RÈGLE APPLICABLE.
4. R204 — tout recalcul d'une statistique dérivée doit citer ses quatre valeurs d'entrée — RÈGLE (183).
5. R198/R197 — ne jamais citer un statut d'inventaire de mémoire ; appeler l'outil au même tour — RÈGLE APPLICABLE.
6. (184) **Une inférence opérationnelle non résolue bloque le livrable même quand la décision scientifique est SOUTENUE** — RÈGLE DE LECTURE DU GATE (constat).
7. (188) **Le motif d'invalidité du registre n'est pas une description du code** : le lire comme un symptôme (« aucune phase attestée »), non comme un diagnostic (« le script n'utilise pas `_labo.phase` »), qui peut être littéralement faux (322, ch. 7 pt 12) — RÈGLE NOUVELLE : re-vérifier la cause dans le code exécuté avant de la citer.

## Chapitre 10 — Défauts d'instrument documentés (registre de clôture)

**Structure et fonctionnement.** Catalogue des défauts de montage qui invalident une mesure sans réfuter l'hypothèse scientifique ; liste de contrôle avant toute nouvelle soumission.

**Propriétés testées et résultats.**
1. `poids_concernes` en PROSE ⇒ invalidité (078).
2. Cellules sélectionnées par argparse et non par la boucle de mise à jour (179, 183) — RÉFUTÉ.
3. Budget d'état déclaré ≠ état vivant (179 : 49:49 vs 294) — RÉFUTÉ.
4. Rétention mesurée après un gradient de tâche (310, 313) — RÉFUTÉ.
5. Régularisation répulsive sans ancre présentée comme SI (313) — RÉFUTÉ.
6. `gele` n'exécutant aucun pas de T2 (305, 317) — RÉFUTÉ.
7. Métrique calculée dans la boucle et jamais écrite dans `metrics.json` (318 `I_s__ancre`, 320 `I_s`) — RÉFUTÉ ; le vérificateur l'attrape quand le contrat la déclare, pas quand elle est omise.
8. Métrique mesurée AVANT la phase où le mécanisme agit (183 : `max_LMB_Omega`) — RÉFUTÉ comme pièce à conviction.
9. Attestations de phase répétées quatre fois par exécution (183, 317) — RÉFUTÉ.
10. Recalculs humains divergents d'une statistique dérivée sans citation des entrées (183) — RÈGLE R204.
11. Un plan à quatre cellules exécuté en quatre exécutions séparées n'est pas un plan 2×2 lisible (183) — RÉFUTÉ.
12. Divergence d'outil sur le rendu d'une métrique (`budget_etat_si`/`budget_etat_total`) : défaut de traçabilité, non de mesure (183).
13. Fil clos pour défaut d'instrument après échec répété du même montage (I7, 183) — RÈGLE DE CLÔTURE.
14. (184) **Statuts périmés** : 320 déclarée invalide par deux agents alors que le registre la porte EXPERIMENT_VALID — écart de dossier à corriger, sans effet sur les valeurs citées (R197).
15. (184) **Couverture des preuves vide** : `expériences valides relues = []` et 75 expériences valides « ni relues ni écartées » ⇒ les acquis reposent sur l'inventaire et les lectures d'artefact du jour — DÉFICIT CONSIGNÉ.
16. (184) **Puissance n = 8** : le fil SI × rejeu est clos « non concluant à cette puissance », jamais affiné (I2) ; tout successeur doit soit augmenter la puissance, soit changer de montage — RÈGLE.
17. (188) **Nom de phase dynamique** : une attestation `_labo.phase(f"c{rejeu}{si}_acquisition_A")` ré-attestée 16 fois par graine fait refuser les phases au vérificateur (321, 322) — RÉFUTÉ comme forme d'attestation ; le nom de phase doit être STATIQUE et l'exécution doit lire ses arguments (ch. 7 pt 12).
18. (188) **Trois échecs consécutifs du même montage** (183 : plan non réalisé ; 185 jamais exécutée ; 187 : phases non attestées) ⇒ le montage 2×2 rejeu × SI est **CLOS** et ne peut être reproposé, même « réparé », sans front neuf (I2 anti-entonnoir) — RÈGLE DE CLÔTURE (inférence `verifiee` au rapport de 188).
19. (188) **Couverture des preuves toujours vide** : `expériences valides relues = aucune`, 75 expériences valides listées « ni relues ni écartées » ; statuts périmés signalés sur 320 (par trois agents) et sur 228 (par un agent) alors que le registre les porte EXPERIMENT_VALID — DÉFICIT CONSIGNÉ (gate en N_A).
20. (188) **Une proposition formellement complète peut manquer sa condition de fond** : la 189 a été écrite et encadrée, mais son novelty-check n'était pas sourcé par recherche_web/proposer_ressource au tour et les deux mécanismes certifiés assemblés n'étaient pas nommés ⇒ P1 = NON_CONCLUANTE, statut LIVRABLE_HOLD (5 inférences opérationnelles ouvertes) — RÈGLE DE LECTURE : I2 porte sur la traçabilité des sources, pas sur la présence d'un paragraphe.
