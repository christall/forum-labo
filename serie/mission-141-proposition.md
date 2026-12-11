# Mission 141 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (141)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur un banc numpy/BLAS figé, quel backend est chargé, sur quel chemin (GEMM ou GEMV) et dans quelle unité le seuil de dispatch s'applique-t-il, et la divergence bit-à-bit entre threads=1 et threads=4 (k=5) est-elle observable et attribuable — ou l'effectivité du multithread reste-t-elle non démontrable sur ce banc ?

**Invariants** :
- **I1. ÉTAT = SOURCES VIVANTES.** Lire `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md) et `inventaire_experiences` avant tout. Exp 290 (cycle 139) est **EXPERIMENT_INVALID** (R169) : seules ses observations techniques sont citables.
- **I2. EFFECTIVITÉ À TROIS NIVEAUX, LE TROISIÈME DÉCLARÉ FAIBLE.** (a) variable d'env = *demande* ; (b) `threadpool_info()`/`num_threads`/`np.show_config()` = *existence du pool et identité du backend*, **jamais dispatch d'un appel** [CLAIM_SUPPORTE, README threadpoolctl] ; (c) observation d'appel : seul le ratio wall-clock t1/t4 est disponible, **contrôle de cohérence seulement**, jamais preuve du seuil (circulaire). Le contrat sépare « pool présent » de « appel dispatché ».
- **I3. BACKEND ET CHEMIN IDENTIFIÉS AVANT TOUTE COURBE.** Phase P1, lecture seule : backend (OpenBLAS/MKL) et **chemin + unité** du seuil — `GEMM_MULTITHREAD_THRESHOLD` est homogène à une taille dans `gemv.c` mais à un nombre d'opérations flottantes dans `gemm.c` [CLAIM_SUPPORTE, OpenBLAS #742]. Si MKL identifié : « variabilité nulle » seulement si CNR **activé** (`MKL_CBWR`/`mkl_cbwr_set`) ET threads **fixés intra-bras** [CLAIM_SUPPORTE, doc oneMKL CNR] ; CNR ne prédit rien entre threads différents.
- **I4. SÉQUENCEMENT VERROUILLÉ.** Toute métrique d'effectivité est écrite AVANT la première cellule de divergence ; une métrique d'identification écrite après la phase qu'elle conditionne ne teste rien. Le contrat déclare l'ordre, le code l'atteste par `_labo.phase()`.
- **I5. ÉMISSION SUFFIXÉE DÈS LA DÉCLARATION.** Chaque métrique déclarée sous son nom final avec suffixe littéral (ex. `divergence__gemm_t4_grande`), jamais de gabarit `__<bras>` (R160, R167, R169). Sortie = un **nombre** (comptes de runs distincts sur k=5, positions de bits divergentes), jamais un booléen. Métrique identique sur toutes les cellules ⇒ explication exigée (R120).
- **I6. SORTIES PRÉ-DÉCLARÉES, ASYMÉTRIQUES, SANS TROU, SANS SORTIE MORTE (R170, R171).** Toute sortie est un **prédicat binaire par cellule** (divergence observée oui/non à chaque (taille, chemin) déclaré) : aucune sortie ne dépend d'une tendance, donc la grille de 2 tailles suffit (R171). (1) durées t1/t4 indistinguables à grande taille, k=5 ⇒ **NON_CONCLUANTE bornée, fil clos sur ce banc** ; cette sortie n'autorise JAMAIS « le multithread n'est pas effectif » — k=5 borne un effet, il ne prouve pas une absence. (2) divergence observée sur toutes les cellules déclarées avec cohérence de durée ⇒ SOUTENUE. (3) divergence observée sur certaines cellules et pas d'autres, sans cohérence de durée ⇒ NON_CONCLUANTE. (4) backend non identifiable ⇒ NON_TESTEE, pas INVALID. (5) divergence observée MAIS ratio t1/t4 incohérent ⇒ NON_CONCLUANTE (attribution impossible : chemin possiblement non multithreadé). (6) effectivité démontrable MAIS divergence **non détectée** à k=5 ⇒ négatif propre sur ce banc, jamais « pas de divergence » généralisé (la divergence peut exister sous le seuil de détection de k=5). Aucune sortie non listée ne peut être improvisée après exécution.

**Hors périmètre** : revendiquer la découverte du non-déterminisme FP multithread (établi) ; proposer ReproBLAS comme solution (piste non lue) ; dépense externe.

**Ce que vous avez à faire** :
1. Confirmer le motif R169 de 290 via `inventaire_experiences(cycle=139)`.
2. `decrire_experience` avant tout script de `banc/` ; ne jamais supposer un paramètre depuis son nom.
3. **Formuler et enregistrer l'hypothèse falsifiable** (au plus une nouvelle) avant le contrat : référent de I6(2) (R170-C).
4. Contrat 10 points AVANT `soumettre_developpement`, phases dans l'ordre réel : **P1 identification** (backend, chemin, unité ; lecture seule) → **P2 effectivité** (threads 1 puis 4, grande taille, ratio de durée) → **P3 contraste** (2 tailles contrastées sur le chemin déclaré) → **P4 répétitions k=5**. Témoin : threads=1 même taille. Variables : `threads` ∈ {1,4} × `taille` (2 valeurs).
5. Soumettre, **puis** analyser en citant `lire_resultats`.
6. Comptage du plan (vérifié par outil) : k=5 est une **boucle intra-exécution**, jamais 5 exécutions ; `threads=1` se déclare **une seule fois** (témoin), doublons retirés par le plafond. Plan ≤ 10, refusé AVANT développement sinon.
7. Si P1 ou P2 échoue : appliquer I6(1)/(4)/(5), clore le fil, ne pas affiner.

**Contraintes** : le nombre réel de soumissions restantes est celui que renvoie `verifier_fait_interface(quota_soumissions)`, à consulter avant tout appel — aucune constante lue ailleurs ne fait foi. Au plus une hypothèse nouvelle ; plan ≤ 10 exécutions ; toute métrique non écrite sous son nom exact rend l'expérience INVALID.
