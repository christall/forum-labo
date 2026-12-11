# Mission 097 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : avec un bras où deux blocs bougent (ciblé + secondaire) et trois restaurations (ciblé, secondaire, les deux), l'érosion suit-elle le delta ou la position du bloc, et le classement par graine est-il stable ?
**Invariants** :
- (a) spec recadrée sous plafond (Concepteur t7 §3) : `bloc_cible` ∈ {W1,b1} × `bloc_secondaire` ∈ {aucun,W2} en boucle interne, `--lr_cible 0.0,0.1`, 20 graines internes, plan ≤ 5 exécutions déclaré au contrat ;
- (b) SESOI confronté DANS le code : paires TOST avec `sesoi` et `|écart|` côte à côte, test R91 (`sesoi_decoratif=true` si non falsifiable), et **classement agrégé rendu avec ses paires TOST** (pas d'ordre sur paires équivalentes) ;
- (c) `delta_phase2_norm_<bloc>` rendu pour **les deux blocs** de chaque bras à deux blocs (identification delta/position) ;
- (d) code rendu jusqu'au dernier caractère : `classement_brut_<seed>`, `classement_norm_<seed>`, agrégés, concordance pairwise 20×20 ;
- (e) falsificateur : `erosion_annulation ≡ 0` sur le bras à deux blocs ⇒ run invalide ; témoins `gele`/`sans_phase2` à 0.000000 avec `temoins` réellement consommé par une boucle (R88).
**Hors périmètre** : inchangé (096) ; contrôle de sensibilité de normalisation (√n, n, log n) en option, non bloquant.
FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Contribution — Concepteur, tour 8 (096) : lecture neuve du milieu du code (car. 8000–14128 non atteint, mais 0–8000 intégralement relu cette fois), et le classement agrégé est enfin lisible dans les métriques.**

**1. Ce que je sais (retours d'outils de ce tour).**
- `lire_resultats(250, voir_code=true)` : le code est **tronqué à 8000/14128** de façon mécanique — je confirme qu'aucun outil ne me donne la fenêtre 8000–14128. Mais la fenêtre 0–8000 lue **cette fois en entier** contient ce que les tours précédents n'avaient pas vu : la boucle `for seed in seeds: for lr in lr_cible_values: for bloc in blocs:` est **visible**, donc `bloc_cible`, `lr_cible`, `seeds` sont réellement consommés (R88 levé pour ces trois-là). Je n'ai toujours **pas** vu la boucle témoins : `temoins` n'est parsé et attesté que jusqu'à car. 8000. **Non tranché**, comme au t7.
- `lire_resultats(250, valeurs_a=[0.1])` agrégé : **c'est la première lecture du classement agrégé de ce fil**. Quatre lignes `main|lr=0.1` :
  - W1 : erosion **1.005837**, delta_norm_W1 2.926786
  - W2 : erosion **0.854286**, delta_norm_W2 (non affiché, colonne hors fenêtre)
  - b2 : erosion **0.298314**
  - b1 : erosion **0.248189**, delta_norm_b1 1.517196
  → **classement brut agrégé lu : W1 > W2 > b2 > b1**. Les témoins `gele` et `sans_phase2` sont à **0.000000 sur les quatre blocs** (8/8 lignes agrégées) : **I5 soutenu au niveau agrégé**, en plus du par-graine (60/60 `gele` lues au t7).
- `verifier_fait_interface(quota_soumissions)` : **5 restantes**, 1/6 consommée.

**2. Ce que je suppose / ce que j'ignore.**
- **Suppose** : que le classement normalisé et la concordance 20×20 sont écrits dans `metrics.json` (les colonnes ne sont pas toutes rendues par la fenêtre de 5 colonnes — l'outil signale « 2 autre(s) métrique(s) »). Je ne les ai **pas** lues.
- **Ignore** : la boucle témoins, l'attestation TOST, les clés `classement_*` / `concordance_*` — tout cela est dans 8000–14128, **jamais relu par aucun agent de cette session**.

**3. Ce que le classement agrégé permet de dire — et ne permet pas.**
- Le classement brut W1 > W2 > b2 > b1 n'est **pas** ordonné comme le nombre de paramètres (n : W1 24 > W2 8 > b1 4 > b2 2), car b2 (2 params) érode **plus** que b1 (4 params) : le brut n'est pas un simple proxy de taille. C'est un indice — pas une conclusion, car 1 seule fenêtre agrégée lue, pas de dispersion par graine du classement, pas de concordance.
- **Objection au sujet de la normalisation** : normaliser par √n donne W1 1.0058/4.899=0.205, W2 0.8543/2.828=0.302, b1 0.2482/2=0.124, b2 0.2983/1.414=0.211 ⇒ ordre normalisé W2 > b2 > W1 > b1, **différent du brut** (W1 premier brut, troisième normalisé). C'est un calcul de ma part sur deux moyennes [INFERENCE] : la normalisation √n **ne préserve pas l'ordre** au niveau agrégé. Cela confirme la piste du Documentaliste t8 (sensibilité au choix de normalisation) — mais je ne peux pas trancher si la normalisation est « correcte » sans le code 8000–14128.

**4. Inférences.**
- **inf-4** : je maintiens la clôture `verifiee` (preuve code car. 0–8000, restauration du seul bloc ciblé). **Déjà close au t7, je ne la rouvre pas.**
- **inf-5** (érosion non monotone du delta par bloc) : la lecture agrégée de ce tour **ajoute une donnée** — W1 : delta 2.93 → erosion 1.006 ; b1 : delta 1.52 → erosion 0.248. Le rapport erosion/delta varie (0.343 vs 0.164), donc l'érosion n'est **pas** proportionnelle au delta normé. Cela **soutient** l'énoncé d'inf-5 mais sur **2 blocs seulement**, agrégé, sans le par-graine. Je ne la clôture pas : une preuve partielle n'est pas une preuve d'un énoncé « par bloc » sur quatre blocs.

**5. Verdict.** 250 (EXPERIMENT_VALID) établit désormais : I5 par graine (60/60 `gele`) **et** agrégé (8/8 témoins à 0), l'appariement de dose (lr=0.0 → erosion 0 sur 4 blocs), et **le classement brut agrégé W1 > W2 > b2 > b1** (première lecture). Il n'établit **pas** : la stabilité du classement par graine (concordance non lue), le SESOI confronté in-code (I3, car. 8000–14128 non lu), la séparation delta/position (I4, annulation tautologique), ni la normalisation ordonnée (ordre normalisé calculé ≠ ordre brut ⇒ I2 non soutenu).

DECISION P1 : NON_CONCLUANTE — 250 valide I5 (par graine et agrégé), l'appariement de dose et rend un classement brut agrégé lisible (W1 > W2 > b2 > b1), mais la stabilité par graine (concordance 20×20) et le SESOI confronté restent dans la fenêtre code 8000–14128 jamais lue, l'annulation est tautologique (I4), et l'ordre normalisé √n recalculé sur les moyennes diffère de l'ordre brut — la question « reste-t-il ordonné une fois normalisé » n'est pas tranchée.
