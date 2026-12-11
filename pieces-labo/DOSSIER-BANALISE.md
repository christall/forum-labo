# Dossier banalisé — étape 1 « structures élémentaires »

> Ce que le laboratoire a testé, établi, et ce qui reste ouvert — en langage courant, pièce par pièce.

Avancement pondéré : 96.9% (7 axes clos, le 8e à 3 sous-étapes sur 4). Coût cumulé : 20.78 USD sur 56 sessions.

---

### Pièce de la mission 023

` et `

---

### Pièce de la mission 024

` et `

---

### Pièce de la mission 024bis

**Titre** : Un petit réseau artificiel retient-il mieux quand on lui ajoute une mémoire externe ?

**Ce qu'on a testé** : un petit réseau de neurones artificiels (64 unités, règles inspirées des neurones vivants) apprend deux tâches l'une après l'autre. On demande si, en lui ajoutant une mémoire externe — une table qui réinjecte les réponses apprises sur la première tâche — il retient mieux la première tout en apprenant la seconde.

**Ce qu'on a établi** : sur ce banc, la version avec mémoire externe donne une erreur plus basse sur la première tâche sur les 5 graines testées (0.118–0.785 contre 0.471–3.138, soit un facteur ≈4 à chaque graine), et son point de départ est identique au chiffre près à celui de la version sans mémoire. Nous avons aussi établi que les deux conditions « modulation fixe » et « sans mémoire » donnent exactement les mêmes 15 valeurs : ce sont deux noms pour la même condition.

**Ce qui reste ouvert** : cette erreur plus basse est mesurée **après** réinjection de la mémoire ; elle ne prouve pas que le réseau lui-même retient mieux, seulement que le système complet répond mieux. Le rôle propre de l'éligibilité n'est pas isolé (le témoin « sans éligibilité » coupe aussi la modulation). L'apprentissage de la modulation ne montre aucun effet reproductible (meilleur sur 3 graines, pire sur 2). Le gain sur la seconde tâche existe sur 5 graines mais est minuscule. Il manque un témoin « mémoire seule, sans apprentissage » : sans lui, on ne peut pas dire si un ingrédient suffit à lui seul. Une seule taille de réseau, 5 graines, exécutions sans contrat de validité, et le code des exécutions n'est pas relisible : ces chiffres sont des indices, pas une preuve.

**Pourquoi c'est utile** : cela sépare deux questions qu'on confond souvent — « la réponse est-elle juste ? » et « le réseau a-t-il gardé ce qu'il savait ? » — et montre qu'une table externe peut améliorer la première sans rien dire de la seconde. Utile pour concevoir de futurs tests qui mesurent la sortie du réseau seule, avant toute réinjection.

**Notes de vérification** : expériences 106 à 110 relues par graine cette session (`lire_resultats(…, par_graine=true)`, graines 1000–1004, colonnes `old_mse_phase1` / `old_mse` / `new_mse`) ; 106 et 110 identiques sur les 15 valeurs ; `old_mse_phase1` identique entre 106 et 108 sur 5/5 graines, différent pour 107 et 109 ; `decrire_experience(neuro_assemblee.py)` : `old_mse` = post-fusion, fusion KV seulement pour `memoire_externe` ; `lire_resultats(108, voir_code=true)` échoue (« aucun code exécuté relisible ») ; `verifier_fait_interface(ou_sont_les_scripts)` confirme que les runs de `banc/` ne déposent pas leur code dans le dossier de résultats ; les 5 exécutions sont EXECUTED_UNVALIDATED.

---

### Pièce de la mission 025

**Titre** — Apprendre son propre coefficient de plasticité vaut-il mieux que le fixer ? (banc neuro_meta, budget de pas égal)

**Ce qu'on a testé** — Un petit réseau apprend-il mieux à quel point il doit se modifier quand il l'apprend par essais, plutôt que quand ce réglage est fixé à l'avance — à effort d'apprentissage égal ?

**Ce qu'on a établi** — Sur 5 graines appariées, le coefficient appris par essais (différences finies) ne bat pas un coefficient choisi sur une grille de 5 valeurs : 2 graines sur 5 pour la rétention, 1 sur 5 pour l'acquisition (écart 0,009, négligeable). Contre le coefficient fixe (0,5), il gagne la rétention 5/5 mais perd l'acquisition 5/5 — gain douteux, car le bras fixe n'a pas appris la même première tâche (erreur après phase 1 : 0,006–0,300 pour le fixe contre 0,54–0,82 pour le bras appris). Verdict : réfutée ; à la lecture stricte (chiffres du bras appris issus d'une exécution non valide), non concluante. Dans les deux cas : pas de soutien.

**Ce qui reste ouvert** — Le bras « fixe » a reçu son budget sur la première phase, ce qui en fait un mauvais point de comparaison. La valeur apprise (0,27–0,63) est proche de 0,5. Les chiffres du bras appris proviennent d'une exécution que le registre marque non valide. L'apprentissage par essais n'est pas la rétropropagation des travaux de référence.

**Pourquoi c'est utile** — Cela évite de supposer qu'« apprendre le méta-paramètre » est gratuit : ici, à nombre de pas égal, une simple recherche sur 5 valeurs fait aussi bien ou mieux.

**Notes de vérification** — Lignes relues cette session : exp 112 (EXPERIMENT_VALID, grille_iso) seeds 1000–1004 ; exp 113 (EXPERIMENT_VALID, fixe_iso) ; exp 111 (EXPERIMENT_INVALID, meta_coeff — chiffres utilisés avec réserve déclarée) ; colonne old_mse_phase1 relue sur les trois. Sources : metrics.json des dossiers neuro_meta-20261123-093032-027924, -093046-591662, -093008-068674.

---

### Pièce de la mission 026

**Titre** — L'identité des prédictions par exemple dépend-elle du contenu de la table mémoire ? (banc `protection_kv_durci`, a=0, λ=0.5)

**Ce qu'on a testé** — Trois témoins exécutés un par run à a=0 : `vraie` (exp 122), `permutee` (exp 123, roll de 2), `sans_memoire` (exp 124, λ=0), 5 graines fixées par le banc (1000–1004), 2 exemples par graine. Comparaison un-à-un des sorties fusionnées archivées dans la série `predictions` (10 exemples par témoin).

**Ce qu'on a établi** — Appariement prouvé par `old_mse_phase1` identique sur les trois runs. 5 sorties sur 10 basculent de classe entre `vraie` et `permutee` (valeurs citées), dont 4 correct→faux et 1 faux→correct : la dégradation n'est pas unidirectionnelle. Aucune bascule entre `vraie` et `sans_memoire` (20/20 correctes sous 124) : là, seule l'amplitude change (old_mse 0.630→0.159, etc.). Une incohérence de mon tour 5 est corrigée : le décompte est 5, pas 6.

**Ce qui reste ouvert** — `permutee` confond contenu et décalage de clef ; le contrôle `non_selective` n'a pas été exécuté cette session. `predictions_anciens` et `memoire_seule` non relus. 5 graines. Les trois runs sont EXECUTED_UNVALIDATED (aucun contrat) : ces chiffres ne peuvent fonder aucune conclusion de validité.

**Pourquoi c'est utile** — La lacune d'archivage de 017-SC est comblée : l'identité des prédictions est mesurable par exemple, et un changement d'identité apparié est observé entre `vraie` et `permutee` alors qu'il est absent contre `sans_memoire`. Cela déplace l'INDÉTERMINÉE de 017-SC en observation datée, sans trancher « contenu » vs « clef ».

**Notes de vérification** — Sources relues cette session : `decrire_experience(protection_kv_durci.py)` ; `lire_resultats(122/123/124, series=predictions)` ; `lire_resultats(122/123/124, par_graine=true)` ; `inventaire_experiences`. Aucun chiffre de mémoire longue réutilisé. Correction interne : tour 5 comptait 6 bascules « toutes correct→faux » ; relecture des séries → 5 bascules, dont une faux→correct.

---

### Pièce de la mission 027

` / `

---

### Pièce de la mission 028

**Titre.** `protection_kv_durci` : à présence égale, le contenu de la table compte (5/5 graines) ; la présence seule reste confondue avec la fusion

**Ce qu'on a testé.** Quatre runs du banc `protection_kv_durci.py` (réseau tanh 6→2, 12 paramètres, λ=0.5, a=0, graines internes 1000–1004), un par témoin : `vraie` (exp 137), `table_zeros` (138, mêmes clefs, valeurs nulles, même fusion), `sans_memoire` (139, λ_eff=0), `permutee` (140, contexte). Contrastes appariés par graine sur `old_mse_phase1`, `old_mse`, `new_mse`, plus séries `predictions_anciens` par exemple.

**Ce qu'on a établi.** (1) Appariement réel : `old_mse_phase1` identique au chiffre près entre les quatre runs (0.010634 / 0.270398 / 0.007512 / 0.140710 / 0.005864). (2) P1 sur `old_mse` : vraie < table_zeros sur 5/5 graines, écarts 0.503/0.385/0.372/0.416/0.323. (3) Les prédictions par exemple de vraie et table_zeros diffèrent sur chaque exemple relu ; graine 1000, exemple 2 : [+0.942, +0.201] vs [+0.450, −0.291] — les signes diffèrent, donc table_zeros n'est PAS un simple facteur scalaire positif de la sortie de vraie. (4) `permutee` est le pire des quatre (`old_mse` 0.79–1.11) : contenu corrompu à présence égale nuit plus qu'un contenu nul — cohérent avec un mécanisme d'attribution, mais un seul contraste de contexte.

**Ce qui reste ouvert.** (a) P2 : λ diffère entre table_zeros (0.5, m≡0) et sans_memoire (0) ; un témoin « table présente, λ_eff=0 » est nécessaire et n'existe pas dans `--temoin`. (b) Le mécanisme de P1 : poids appris différents vs atténuation de sortie — non démêlé faute de sortie réseau seule (avant fusion) archivée. (c) Aucun a>0 relu : P1 sur `new_mse` non testée là où le contenu pourrait aider. (d) Tous les runs sont `EXECUTED_UNVALIDATED` (I5) : contraste apparié descriptif, pas conclusion validée.

**Pourquoi c'est utile.** Le témoin `table_zeros` fait son travail pour P1 ; la relecture par séries montre que les prédictions diffèrent, y compris en signe, ce qui exclut l'explication « simple écrêtage ». Pour P2, le prochain cycle doit ajouter le témoin manquant plutôt que des graines.

**Notes de vérification.** `decrire_experience(protection_kv_durci.py)` : `--temoin` inclut `table_zeros` (« mêmes clefs que vraie, valeurs NULLES, même fusion ») ; paramètres réels `--out` (requis), `--a`, `--temoin`, `--graines`, `--lambda_fusion` ; métriques `old_mse_phase1` (après phase1, avant table), `old_mse`/`new_mse` (après phase2, sortie fusionnée) ; séries `predictions`/`predictions_anciens`. Chiffres : `lire_resultats(137/138/139/140, par_graine=true)` ; séries `lire_resultats(137, series=predictions_anciens)` et `lire_resultats(138, series=predictions_anciens)`. Suspect signalé : `new_mse` de table_zeros quasi constant 0.265–0.278 — attendu mécanique (m≡0, sortie ≈0.5·y, MSE≈0.25), pas un résultat.

---

### Pièce de la mission 030

**Titre** — Structures élémentaires : bilan global, banalisé et fermé du programme

**Ce qu'on a testé (depuis le début, en langage courant)** — On a demandé à de très petits réseaux de neurones artificiels d'apprendre une première tâche puis une seconde **sans saccager la première**. On a essayé plusieurs protections : une mémoire externe en table clé-valeur, une modulation apprise, un réglage fixe, un réglage choisi par validation, un réglage méta-appris. On a cherché à séparer « l'information est encore dans les poids » de « on sait la ressortir », et à vérifier que deux exécutions du même code donnent les mêmes prédictions.

**Ce qu'on a établi (résultats négatifs honnêtes, un par fil)**
- **Mémoire KV (65/68)** : réfutation conservée mais **à réserve** — 65 est INVALIDE (« poids jamais modifiés ») ; la réfutation repose sur 66/67/68 dont `old_mse` est mesuré **après fusion** (R16). Dans 75, la rétention **avant** fusion est identique entre `vraie` et `sans_memoire` à graine appariée (0.002045/0.035381, graine 0) : aucun effet protecteur sur les poids n'est établi.
- **Pilote B** : indéterminé. **Pilote C** : abandonné (reddition D4).
- **Axe B (025)** : réfuté à budget égal. **Banc neuro (024bis)** : non concluant, repris en 029.
- **Identité des prédictions (026)** : soutenue, avec la réserve qu'une MSE agrégée ne prouve jamais une identité (niveau « exemples » exigé).
- **Décision de programme (027)** : soutenue ; deux arrêts en vigueur, ré-attestés ce tour (114–141).
- **Attribution vs accès (028)** : verdict de la session précédente, **non re-vérifié ici** — non repris comme acquis.
- **029 / 112–113** : aucun contraste propre établi — dans 113, `old_mse` après fusion (14.57) est deux ordres de grandeur au-dessus de `old_mse_phase1` (0.087) ; le mécanisme n'est pas neutre sur la mesure.
- **Rétention avant fusion (75)** : seule expérience portant rétention-avant-fusion, acquisition et coût dans un même design — mais `old_mse_phase1` est **constant sur les 100 conditions** (0.002436) et `sigma_mem` ne change **aucune** colonne. Paramètre probablement non lu ; non utilisé comme résultat.
- **Série 114–141** : 27 exécutions consécutives sans validité scientifique (24 non validées, 3 invalides dont 141 « aucune phase attestée »). Zéro conclusion — et c'est un constat sur la chaîne de production.

**Ce qui reste ouvert** — L'état ligne-à-ligne du YAML ; la cause du déterminisme de `old_mse_phase1` et l'absence d'effet de `sigma_mem` dans 75 (exige `voir_code`, R21) ; le verdict 028 ; un contraste propre « réglage choisi vs imposé » à budget **et** `m` appariés ; l'instabilité inter-graines de la graine 1004.

**Pourquoi c'est utile (ce que la MÉTHODE a apporté)** — Le contrôle mécanique de contrat a transformé 27 runs « terminés sans erreur » en runs sans valeur scientifique : c'est le gain principal, vérifiable au registre. R16 (mesure au bon moment), R17 (deux métriques dans la même passe) et R20 (témoin dégénéré λ=0) ont évité trois fausses conclusions distinctes. Leçon ajoutée : **une métrique constante sur toutes les conditions ne mesure rien** ; et un paramètre qui ne change aucune colonne doit être traité comme non lu jusqu'à preuve du contraire.

**Notes de vérification** — Relu CE tour : `inventaire_experiences(tous_les_cycles=true, limite=40)` (fenêtre 102–141, **tronquée** en bas, limite d'affichage atteinte — ne rien conclure sur 1–101 par cette lecture) ; `lire_resultats(75)` agrégé 100 conditions (dossier `dev-20261120-231655/sortie`) ; `lire_resultats(75, par_graine, temoins=[vraie,sans_memoire], a=0.5)` (96 lignes, 60 affichées) ; `lire_resultats(113)` (dossier `neuro_meta-20261123-093046-591662`). `serie/programme-avancement.yaml` **non relu** (aucun outil fichier) : les huit verdicts restent à re-vérifier par un agent ayant cet accès. Aucune expérience, aucune hypothèse créée (I3) ; quota de développement 0/3.

---

### Pièce de la mission 030bis

**Titre** : Structures élémentaires — bilan honnête de la phase et programme de la suivante.

**Ce qu'on a testé (langage courant)** : si des dispositifs simples — une mémoire externe que l'on consulte, une fusion pondérée entre réseau et mémoire, un méta-apprentissage des hyperparamètres, un assemblage de modules — apportent un avantage mesurable et reproductible sur la rétention des anciennes tâches et l'acquisition des nouvelles, plutôt que de l'attribuer à la forme du réseau.

**Ce qu'on a établi (un négatif par fil)** :
- *Mémoire externe* (exp 68, VALID, 12 graines) : à recouvrement nul (a=0), la fusion mémoire laisse `old_mse` rigoureusement inchangée (identique au chiffre près à `sans_memoire`) et multiplie l'erreur sur les nouveaux items par ≈15–20. À recouvrement total (a=1) elle réduit `old_mse` d'un facteur ≈3,4 mais dégrade encore `new_mse` d'un facteur ≈18. **Il n'existe aucune valeur de `a` testée où la mémoire aide sans coût.**
- *Coût mémoire* (exp 72, VALID) : `mem_access_ops = 12` constant sur toutes graines et tous λ — λ n'est pas un curseur de coût ; l'effet mesuré n'est pas attribuable à un arbitrage coût/bénéfice.
- *Méta vs réglé* (exp 111, INVALID) : le bras méta n'a aucune phase attestée et ses prédictions ne sont reliées à aucune métrique. **Non testé**, et non réfuté.
- *Assemblage vs composants* (exp 141, 94, 95 INVALID ; 96–110 UNVALIDATED) : les poids déclarés appris ne sont jamais modifiés — le terme « apprentissage » du montage est vide. **Non testé.**
- *Mémoire KV durcie* (exp 137–140, UNVALIDATED) : valeurs cohérentes par graine mais statut non valide ; **non concluant**, y compris le contraste vraie vs table_zeros de l'axe 8.
- *Rétention mesurée avant/après fusion* (R16/R17) : la leçon méthodologique du programme est qu'une métrique nommée « rétention » calculée après fusion ne mesure pas la rétention des poids — plusieurs expériences antérieures ont été invalidées pour cette raison.

**Ce qui reste ouvert** : l'écart de 2–3 ordres de grandeur entre `old_mse_phase1` (0.006–0.30) et `old_mse_brut` (1.0–23.0) dans exp 113 — signalé **suspect**, non exploité ; savoir si m=0.1 dans exp 112 est un optimum ou un bord de grille ; l'identité des prédictions sous fusion (axe 6) faute de relecture de la série `predictions` ; les pilotes B et C (axes 2, 3) et la décision 027 (axe 7), non relisibles cette session.

**Pourquoi c'est utile (ce que la méthode a apporté)** : elle a empêché quatre fausses conclusions — (a) lire « poids jamais modifiés » comme une propriété du réseau au lieu d'un défaut de contrat ; (b) compter 8/8 alors qu'un seul axe a un artefact VALID relu ; (c) lire `mem_access_ops` constant comme un coût variable ; (d) conclure « la mémoire dégrade toujours » alors que le signe dépend de `a`. La règle opérationnelle qui en sort : **une expérience n'est une preuve que si le vérificateur mécanique atteste phases, poids modifiés et variables effectivement exécutées.**

**Notes de vérification** : `inventaire_experiences(tous_les_cycles=true, limite=80)` — fenêtre 62→141, tronquée en bas ; `lire_resultats(68, par_graine=true, temoins=[vraie,sans_memoire])` (12 graines × a∈{0,1}) ; `lire_resultats(81, par_graine=true)` (6 témoins × a∈{0,1} × 3 graines) ; `lire_resultats(75, metriques=[old_mse,new_mse,max_abs_weight,memory_cost])` (100 conditions, 12 graines). Statuts registre cités : 65 INVALID, 68 VALID, 72 VALID, 75 VALID, 81 VALID, 82 INVALID, 94 INVALID, 95 INVALID, 96–110 UNVALIDATED, 111 INVALID, 112 VALID, 113 VALID, 137–140 UNVALIDATED, 141 INVALID.

---

### Pièce de la mission 031

` et `

---

### Pièce de la mission 032

` et `

---

### Pièce de la mission 033

# Mission 033 — Vérification indépendante du caractère mort de `--sigma_mem` (tour 6)

## Ce qu'on a testé (relu, pas mémorisé)

`decrire_experience("protection_kv_durci.py")` ce tour : `--sigma_mem` type float, requis false, **défaut null**, description « défaut : valeur du témoin (0.1 sélectif, 1e6 non_selective) ». `--graine_debut` défaut 1000, `--graines` défaut 5, `--lambda_fusion` défaut 0.5, `--a` défaut 0.0. La portée annoncée de σ est donc **par témoin**, pas par argument — la description elle-même documente un paramètre sans effet propre.

`inventaire_experiences(limite=8)` : exp 185–188 toutes **EXPERIMENT_INVALID**, motif à deux branches : (a) « aucune phase attestée dans l'évidence d'exécution — le script n'utilise pas le protocole _ » ; (b) « variable 'sigma_mem' : --sigma_mem déclaré mais jamais lu (args.sigma_mem) — paramètre mort ».

## Ce qu'on a établi (contrôle indépendant du Concepteur)

J'ai relu MESURE PAR MESURE, sans réutiliser ses tableaux :

- exp 185 (permutee, σ=0.1) vs exp 186 (permutee, σ=1e6) : `old_mse` = 1.113376 / 0.921175 / 0.928786 / 0.896590 / 0.788112 ; `new_mse` = 0.557906 / 0.763644 / 0.397183 / 0.420308 / 0.457799 ; `conv_phase1` = 0.010634 / 0.270398 / 0.007512 / 0.140710 / 0.005864 — **identiques seed par seed**.
- exp 187 (vraie, a=0.5, σ=0.1) vs exp 188 (vraie, a=0.5, σ=1e6) : `old_mse` = 0.046860 / 0.178770 / 0.050935 / 0.050802 / 0.075017 ; `new_mse` = 0.322272 / 0.399260 / 0.228702 / 0.419562 / 0.076519 ; `conv_phase1` = mêmes cinq valeurs — **identiques seed par seed**.

Δnew_mse = 0.000000 sur 10 comparaisons appariées → **SUSPECT (I6)**, traité comme « paramètre peut-être non lu », pas comme invariance.

**Preuve par le code exécuté** : `lire_resultats(185, voir_code=true)` a RÉUSSI (8005 caractères) — la limitation R21 ne s'applique pas ici. Le code relu montre `sigma = SIGMA_SELECTIF` / `sigma = SIGMA_LARGE` affectés dans les branches `if args.temoin in ("vraie","memoire_seule")` … `elif args.temoin == "non_selective"` … `else: … sigma = SIGMA_SELECTIF`, puis consommés par `w = np.exp(sims / sigma)` dans `def fusion(U)`. `args.sigma_mem` n'apparaît **qu'une fois**, dans `p.add_argument` : jamais relu dans le corps du calcul. Le verdict du registre est donc reproduit indépendamment, ce tour, sur le fichier réellement exécuté.

**Contrôle de non-dégénérescence** : les quatre configurations ne sont pas des copies d'un même run — `old_mse` passe de 1.11 à 0.79 sur permutee et de 0.047 à 0.179 sur vraie à a=0.5 ; `conv_phase1` dépend de la graine et **que** de la graine, conformément à sa définition (mesure avant la table). Cela valide la lecture I3 : conv_phase1 est le contrôle de convergence, pas une mesure de rétention.

**DECISION P2 : NON_CONCLUANTE.** Motif : le levier σ n'est pas câblé ; aucune des deux branches de la question (« effet sur new_mse à a>0 » / « à témoin=permutee ») n'est testée. Ces quatre runs testent l'absence de câblage, pas l'effet de σ. Aucun développement soumis (quota 0, I4).

## Ce qui reste ouvert

- L'effet réel de σ reste **non testé** : seule la condition de testabilité (câblage) est établie.
- La branche (a) du motif d'invalidité (« aucune phase attestée ») est un défaut distinct de la non-lecture : même un σ correctement câblé laisserait ces runs invalides. Toute mission 034 doit exiger l'import de `_labo` **et** l'attestation des phases, sinon elle échouera pour un autre motif.
- La piste « `non_selective` vs `vraie` » (contraste de témoin, σ réellement 1e6 dans une branche) reste non exploitée : hors périmètre de cette mission.

## Pourquoi c'est utile

Deux contrôles indépendants convergent (registre + code exécuté + données appariées) : c'est le seul cas où une identité parfaite peut être tranchée sans ambiguïté. Sans la relecture `voir_code`, ces dix deltas nuls se liraient à tort comme « σ sans effet ». R27/R26 capitalisent ce contrôle.

## Notes de vérification

- `decrire_experience("protection_kv_durci.py")` (ce tour) : `--sigma_mem` defaut=null ; `--graine_debut` defaut=1000 ; `--lambda_fusion` defaut 0.5.
- `inventaire_experiences(limite=8)` : exp 185/186/187/188 EXPERIMENT_INVALID, double motif cité supra.
- `lire_resultats(185, voir_code=true)` : SUCCÈS ; `args.sigma_mem` absent du corps du calcul ; `sigma` affecté par branche de témoin.
- `lire_resultats(185/186/187/188, par_graine=true, metriques=[seed,old_mse,new_mse,conv_phase1])` : chiffres cités tels quels, appariement seed 1000–1004 vérifié.
- Ordres de grandeur non surprenants (new_mse ∈ [0.077 ; 0.764], old_mse ∈ [0.047 ; 1.113] avec tanh) ; seule anomalie signalée : les identités parfaites (I6).
- `proposer_hypothese` : interdit par la mission (I4) — aucune hypothèse créée.

## Proposition de mission suivante (034)

**Question (< 400 car.)** : Avec `sigma = args.sigma_mem` réellement lu dans le calcul ET les phases attestées via `_labo`, le contraste apparié σ=0.1 vs 1e6 à témoin=permutee/a=0 et à témoin=vraie/a=0.5 (graines 1000–1004) produit-il un Δnew_mse non nul (≥4/5 même signe) avec Δconv_phase1 = 0 ? Le code est-il relisible ?

**Invariants** : I1 chiffres relus dans la session ; I2 appariement par graine, un seul facteur (σ) ; I3 contraste où σ doit agir (permutee/a=0 ; second croisement vraie/a=0.5) ; I4 une seule soumission de développement (quota 1), contrat 10 points, aucune hypothèse ; I5 double livrable (verdict σ + proposition 035) ; I6 identité parfaite entre valeurs de σ = SUSPECTE jusqu'à preuve par code exécuté ; I7 `conv_phase1` doit être invariant à σ, tout écart invalide le contrat ; **I8 (nouveau)** : l'expérience doit être EXPERIMENT_VALID au registre — phases attestées ET paramètre lu — sinon verdict NON_CONCLUANTE, défaut de développement.

**À faire** : (1) `soumettre_developpement` d'une variante avec `sigma = args.sigma_mem if args.sigma_mem is not None else <défaut témoin>`, `import _labo`, `_labo.phase(...)` pour phase1/memoire/phase2/evaluation, boucle interne σ×témoin×a, `--graine_debut`/`--graines` lus ; (2) contrat 10 points dans `contrat` (variables_manipulees : sigma_mem [0.1, 1e6] ; témoins permutee et vraie ; phases dans l'ordre réel, poids = W) ; (3) relire `voir_code=true` et localiser la ligne qui lit `args.sigma_mem` ; (4) relire par_graine, produire les Δ appariés et leur signe ; (5) DECISION P3 + livrable fermé.

**Contraintes** : quota dev 1 (correction technique ≤ 2) ; hypothèses interdites ; registre non modifié ; échec de câblage = défaut de développement, jamais « effet nul ».

---

### Pièce de la mission 034

### Titre
Identité des prédictions par exemple sur `protection_kv_durci` (λ=0.5) : relecture corrigée des séries `predictions` des quatre témoins

### Ce qu'on a testé
Comparaison appariée graine × exemple des classes prédites, lues dans les séries `predictions` (2 exemples × 5 graines) des exp 137 (`vraie`), 138 (`table_zeros`), 139 (`sans_memoire`), 140 (`permutee`), toutes `EXECUTED_UNVALIDATED`. Relecture seule : aucune exécution nouvelle, quota de développement à zéro.

### Ce qu'on a établi
- `vraie` : 1 erreur de signe sur 10 cellules (graine 1, exemple 2, y2 = −0.0245 pour une cible +1).
- `table_zeros` : 0 erreur sur 10, mais toutes les sorties ≈ ±0.47 (amplitude écrasée, marge ≈ 0.03).
- `sans_memoire` : 0 erreur sur 10, sorties ≈ ±0.93 à ±1.00.
- `permutee` : 3 à 4 erreurs sur 10 (graine 1 ex.2 y1=0.023 et y2=−0.020 ; graine 4 ex.1 y2=0.033), toutes sur des sorties proches de zéro.
- Correction explicite : ma pièce du tour 5 attribuait à `vraie` g1 les valeurs [0.9607,−0.9746] ; les séries donnent [0.5064,−0.9415]/[−0.9710,−0.0245]. Les valeurs ±0.96 appartiennent à `sans_memoire` g1.

### Ce qui reste ouvert
- Séparer effet d'amplitude et effet d'identité : `permutee` ne bascule que là où la sortie est quasi nulle ; aucune règle de « au-delà du bruit » n'est publiée dans le script.
- Comptage 3 vs 4 pour `permutee` : dépend d'un seuil non défini.
- `table_zeros` et `sans_memoire` produisent la même carte d'identité avec des amplitudes très différentes : l'identité de classe sur ces 2 exemples à cibles ±1 ne discrimine pas l'attribution.
- Les séries `predictions_anciens` (6 exemples) citées au tour 4 n'ont pas été relues par moi ce tour ; les chiffres « anciens » de ma pièce du tour 5 sont donc à considérer comme non revérifiés.
- Statut de validité : toutes les expériences sont `EXECUTED_UNVALIDATED` (I4 assumé) — aucune ne peut étayer une conclusion au sens du contrat expérimental.

### Pourquoi c'est utile
Le résultat négatif est informatif : sur ce banc, l'identité de prédiction est quasi insensible au contenu (cibles ±1, sortie saturée), et le seul témoin qui la perturbe (`permutee`) la perturbe par atténuation. Toute conclusion antérieure du type « l'identité dépend du contenu » doit donc être reformulée en « l'identité dépend de l'amplitude de sortie, laquelle dépend du témoin » — ce qui n'est pas la même affirmation sur l'attribution.

### Notes de vérification
Séries relues via `lire_resultats(series="predictions", par_graine=true)` : exp 137 (`…/protection_kv_durci-20261123-100425-868834/_labo_series.jsonl`), 138 (`…-100430-420617`), 139 (`…-100435-869458`), 140 (`…-100436-999127`). Validité registre : `EXECUTED_UNVALIDATED` pour les quatre. Inventaire : exp 185–188 (`EXPERIMENT_INVALID`, motif « --sigma_mem déclaré mais jamais lu », cf. R26/R27) — non utilisées. L'amplitude ≈0.47 de `table_zeros` est signalée comme saturation/écrasement, jamais comme bonne performance. Aucune valeur numérique surprenante n'est citée comme acquise : le 0.47 est cohérent entre 10 cellules et 5 graines, donc signalé comme régularité à expliquer, pas comme résultat.

---

### Pièce de la mission 035

## Certification finale — pièce de banalisation globale du programme « structures élémentaires »

### Ce qu'on a testé
Depuis le début, on a demandé à de petits réseaux de neurones de retenir une chose ancienne pendant qu'ils en apprenaient une nouvelle — avec ou sans une mémoire externe qui stocke et restitue du contenu. Huit axes ont été ouverts : mémoire clé-valeur réglable (axe 1), deux pilotes d'architecture (B, C), méta-apprentissage contre réglage fixe (axe 4), banc neuro comparatif (axe 5), identité des prédictions selon le contenu (axe 6), décision de programme (027), attribution vs accès (axe 8), puis une série d'essais « durcis » (156-195).

### Ce qu'on a établi (résultats négatifs honnêtes, un par fil)
- **Axe 1 (KV 65/68)** : clause directionnelle REFUTEE au registre. Exp 68 est VALID, mais `old_mse` est mesuré **après fusion** : à a=0 il vaut exactement le contrôle de convergence de phase 1 (0,002436 pour `vraie`, `sans_memoire` et `old_mse_phase1`). La métrique ne mesure pas la rétention des poids (R16).
- **Axe 2 (pilote B)** : indéterminé — B_o−B_u = −0,027, IC chevauchant zéro (R22).
- **Axe 3 (pilote C)** : avantage spécifique abandonné, reddition D4 (R23).
- **Axe 4 (méta vs réglé)** : REFUTEE à budget égal (verdict de registre, expériences 112/113 non relues cette session).
- **Axe 5 (banc neuro)** : 024bis NON CONCLUANT ; 029 REFUTEE sur `old_mse_brut` — mais aucun de ces chiffres n'est relisible : exp 95 est archivée avec une seule condition et deux colonnes, 172-180 sont EXECUTED_UNVALIDATED.
- **Axe 6 (identité des prédictions, 026)** : SOUTENUE au registre (R24). Indice relu : exp 81 discrimine le contenu sur `new_mse` à a=0 (`vraie` 0,004041 vs `permutee` 0,214876) — mais aucune vérification par exemple n'a été faite, seulement des MSE agrégées.
- **Axe 8 (attribution vs accès)** : P1 SOUTENUE au registre à a=1 ; P2 NON CONCLUANTE. **Non vérifiable ce tour** : à a=0, cinq conditions d'exp 81 partagent la même valeur de `old_mse` (0,003622) — témoin dégénéré (R20).
- **028/029/031 et 156-195** : aucune EXPERIMENT_VALID. 185-188 INVALID pour paramètre `--sigma_mem` jamais lu et phases non attestées (R26/R27) ; 189-195 exécutées sans contrat de validité ; 171-184 sans contrat.

### Ce qui reste ouvert
- Axe 5 : artefacts non relisibles par l'outil — clos administrativement, non vérifié.
- Axe 8 : la métrique citée ne discrimine pas les conditions à a=0.
- Axe 4 : 112/113 non relues.
- Pourquoi cinq conditions se confondent exactement sur `old_mse` à a=0 (exp 81) : hypothèse de banc non tranchée.
- Aucun seuil n'a été fixé pour distinguer « identique par artefact » de « identique par résultat ».

### Pourquoi c'est utile (ce que la MÉTHODE a apporté)
Le contrat en 10 points et le contrôle mécanique ont produit des réfutations nettes au lieu de faux positifs : deux axes clos par échec propre, un indéterminé assumé, un paramètre mort détecté (R26/R27). La méthode a corrigé notre propre mémoire au moins trois fois : « 68 INVALID » était faux (VALID au registre) ; un « appui faible » sur exp 81 était un témoin dégénéré ; et une « identité des témoins » au Tour 5 s'est révélée être une lecture partielle d'une seule colonne. La valeur du programme est d'avoir rendu ses échecs lisibles et de distinguer un axe **clos** d'un axe **vérifié**.

### Notes de vérification
Artefacts relus cette session : `inventaire_experiences(tous_les_cycles=true)` — 25 dernières, 0 EXPERIMENT_VALID ; `lire_resultats(81)` (`experiences_labo/dev-20261121-060201/sortie/metrics.json`, VALID, 36 enregistrements, 12 conditions) ; `lire_resultats(68)` (`dev-20261120-083227/sortie/metrics.json`, VALID, 120 enregistrements, 10 conditions, colonne `cost`) ; enseignements R16, R20, R22-R27. Aucune revendication biologique. Aucune nouvelle expérience, aucune nouvelle hypothèse (I3 respecté).

---

### Pièce de la mission 036

# La rétention réelle : la fusion seule explique-t-elle la rétention apparente ?

## Ce qu'on a testé
Le banc `protection_kv_durci.py` (réseau y=tanh(W@u), 6→2, mémoire clé-valeur, fusion y=(1−λ)·y_réseau+λ·m, λ=0,5), à a=0, graines 1000–1004, quatre témoins : `vraie` (207), `sans_memoire` (208), `permutee` (209), `table_zeros` (210). Comparaison appariée par graine entre `old_mse_brut`/`new_mse_brut` (sortie réseau seule, pré-fusion) et `old_mse`/`new_mse` (post-fusion). Exécutions `EXECUTED_UNVALIDATED` (I4).

## Ce qu'on a établi
- `old_mse_brut` **bit à bit identique** dans les quatre témoins : 0.629810 / 0.463246 / 0.283323 / 0.173390 / 0.040458 (1000→1004).
- `old_mse` post-fusion varie fortement à graine fixe : 0.011145 (vraie, 1004) à 1.113376 (permutee, 1000) ; table_zeros 0.333854–0.662438.
- `old_mse_brut` ≫ `conv_phase1` sur les 5 graines (0.629810 vs 0.010634 ; 0.040458 vs 0.005864) : oubli réel des poids, indépendant de la table.
- **Nouveau** : `new_mse_brut` ≈ 0.0015–0.0031 (réseau seul, acquisition quasi parfaite) contre `new_mse` post-fusion 0.156–0.533 : la fusion dégrade l'acquisition de deux ordres de grandeur.
- **Limite structurelle** : `W` ne reçoit aucun gradient issu de la table (elle n'entre que dans `fusion()`) — le plat entre témoins est garanti par le code, non mesuré.

## Ce qui reste ouvert
La question n'est pas tranchable dans ce design : le contraste poids/lecture est infalsifiable. Testable ailleurs : un témoin où la table entre dans le gradient (l'apprentissage lui-même), de sorte que `old_mse_brut` puisse varier. Fait non exploré : la fusion comme **dégradation** (new_mse ≫ new_mse_brut) — à quantifier proprement avec plusieurs λ.

## Pourquoi c'est utile
Un « conforme à la prédiction » obtenu par construction produirait un SOUTENUE vide et fermerait le fil sur une tautologie. Le fait solide récupéré : oubli des poids mesuré (old_mse_brut ≫ conv_phase1) et fusion qui dégrade l'acquisition (new_mse ≫ new_mse_brut).

## Notes de vérification
- Relectures ce tour : `lire_resultats(207/208/209/210, par_graine=true)` ; dossiers `…-142218-064454` (207), `…-142219-073472` (208), `…-142307-928497` (209), `…-142313-389622` (210).
- `decrire_experience` relu : `old_mse_brut`/`new_mse_brut` = sortie réseau SEUL sans fusion ; `conv_phase1` = contrôle de convergence, pas une rétention.
- Validité : `EXECUTED_UNVALIDATED` — aucune conclusion scientifique tirée ; la décision porte sur l'observabilité.
- Valeur suspecte signalée : `new_mse` sous table_zeros quasi constant (0.265–0.278) vs variable sous vraie (0.156–0.533) — explication mécanique proposée, non conclue sur 5 graines.

## Proposition de mission suivante (037)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : « Sur protection_kv_durci, quand la table clé-valeur entre dans le gradient d'apprentissage (et non seulement dans la fusion), old_mse_brut varie-t-il entre témoins à graine appariée — rendant la rétention dans les poids falsifiable ? »

**Invariants**
- I1. Tout chiffre provient d'une ligne relue pendant la session (lire_resultats, par_graine).
- I2. Comparaisons appariées par graine ; distinction maintenue entre old_mse_brut (réseau seul) et old_mse (post-fusion).
- I3. Prédiction à vérifier : si la table n'entre que dans fusion(), old_mse_brut est identique entre témoins par construction ; si elle entre dans le gradient, old_mse_brut varie — c'est ce qui rend la question falsifiable.
- I4. Exécutions sans contrat = EXECUTED_UNVALIDATED ; quota de développement à zéro tant que la tautologie n'est pas levée.
- I5. Livrable double : verdict banalisé + proposition de mission 038 commençant par le bloc exact « ## MODÈLE CANONIQUE DE LA MISSION ».
- I6. Aucune métrique identique sur toutes les conditions n'est lue comme un soutien sans explication mécanique du code.

**Ce que vous avez à faire**
1. `decrire_experience(protection_kv_durci.py)` et `lire_resultats(207, voir_code=true)` : localiser où clefs/valeurs entrent (lecture seule ou gradient).
2. Exécuter vraie, table_zeros, permutee, sans_memoire, graines 1000–1004.
3. Relire par graine : conv_phase1, old_mse_brut, new_mse_brut, old_mse, new_mse.
4. Calculer (a) Δ old_mse_brut entre témoins par graine, (b) Δ old_mse post-fusion, (c) leur rapport.
5. Rendre `DECISION P1 : <VERDICT>` (SOUTENUE si old_mse_brut varie entre témoins ; REFUTEE s'il est identique ET que le code prouve que la table est lue avant la mesure ; NON_CONCLUANTE si la tautologie persiste).
6. Livrable avec marqueurs `<!-- DEBUT PIECE -->` / `

---

### Pièce de la mission 038

` et `

---

### Pièce de la mission 039

## Titre
Sept archives relues, trois axes vérifiables : pourquoi le 8/8 n'est pas atteignable cette session

## Ce qu'on a testé
Si, les pièces du laboratoire étant désormais relisibles, chacun des huit axes de la grille peut être appuyé par un artefact relu cette session — et si la certification 8/8 est atteignable. Aucune expérience nouvelle, aucune hypothèse nouvelle.

## Ce qu'on a établi
- Les archives sont relisibles : 11 pièces listées (deux rapports de pilotes, rapports 025–029, 031, 036–038). **`rapport_030` est absent de la liste** — signalé, non expliqué.
- **Trois axes sont vérifiables** par une pièce relue : pilote B (effet indéterminé, intervalle recouvrant zéro), pilote C (avantage spécifique abandonné par reddition D4, gain scalaire réel conservé), décision de programme 027 (P1/P2/P3 rendues).
- **Cinq axes ne sont pas vérifiables** : leurs questions existent (rapports 025, 026, 028, 029 relus) mais les exécutions correspondantes sont `EXECUTED_UNVALIDATED` ou `EXPERIMENT_INVALID`, ou la métrique décisive (`old_mse_brut`) manque dans les artefacts.
- Contraste lu mais non recevable sur l'axe 8 : à graine appariée, `old_mse_brut` est identique entre témoins `vraie` et `table_zeros`, tandis que `old_mse` post-fusion diverge fortement — patron attendu d'un effet de lecture, mais runs non validés.
- Le seul paramètre prouvé mort est `--sigma_mem` (runs 185–188, motif mécanique du registre). Une identité sur une métrique pré-fusion n'est jamais une preuve qu'un paramètre post-fusion est mort.
- Valeurs déclarées **suspectes**, non citées comme résultats : `m_final` = 2,0 sur une graine (181/182, non validés) et la dispersion interne de 113 (facteur ~22), supérieure à l'écart entre bras.

## Ce qui reste ouvert
- Ré-exécuter sous contrat les témoins du banc KV pour obtenir des runs `EXPERIMENT_VALID` sur les métriques non confondues qui existent déjà.
- Pourquoi `rapport_030` manque.
- Pourquoi la divergence de phase 1 à graine égale (112 vs 113) n'est pas explicable par lecture (code non relisible pour ces dossiers).

## Pourquoi c'est utile
Un document lisible n'est pas une preuve recevable. Séparer « documenté » de « recevable » évite un 8/8 décoratif et désigne précisément le travail restant : convertir des contrastes déjà lisibles en exécutions valides, plutôt que d'ouvrir de nouvelles questions.

## Notes de vérification
- `lire_archives()` : 11 fichiers, `rapport_030` absent.
- `inventaire_experiences(tous_les_cycles=true, limite=30)` : 196–210 `EXECUTED_UNVALIDATED` avec `old_mse_brut`/`new_mse_brut` ; 189–195 sans ces colonnes ; 185–188 `EXPERIMENT_INVALID` (`--sigma_mem` jamais lu, aucune phase attestée) ; 181/182 `neuro_meta.py` `EXECUTED_UNVALIDATED`.
- `lire_resultats(207, par_graine)` : `old_mse_brut` 0,629810/0,463246/0,283323/0,173390/0,040458 ; `old_mse` 0,159362/0,190477/0,077602/0,046543/0,011145.
- `lire_resultats(210, par_graine)` : `old_mse_brut` identique ; `old_mse` 0,662438/0,575327/0,449914/0,463028/0,333854.
- Rapports relus en entier : 025, 026, 027, 028, 029, 036, 038, RESULTATS-ESTIMATION (B), RESULTATS-ESTIMATION-C.
- Inférence `inf-4-Concepteur-1` résolue **vérifiée** ce tour, périmètre exp. 207/210, niveau « exemples ».
- Aucune ressource web ; toutes les affirmations renvoient à des artefacts internes relus ce tour.

## Proposition de mission suivante (040)
## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : « Les runs 196–210 portent `old_mse_brut` et `new_mse_brut` ; un contraste apparié par graine entre témoins `vraie` et `table_zeros` peut-il être produit sous contrat `EXPERIMENT_VALID`, et la divergence post-fusion y est-elle corroborée ? »

**Invariants** : I1. Toute affirmation provient d'une pièce relue cette session. I2. Un contraste n'est recevable que si les deux conditions sont `EXPERIMENT_VALID`, l'appariement par graine est montré ligne à ligne, `old_mse_brut` est identique à graine égale (contrôle de convergence) et le code exécuté est relisible. I3. Une identité sur métrique pré-fusion n'est jamais interprétée comme preuve qu'un paramètre post-fusion est mort. I4. Quota de développement ZÉRO, hypothèses interdites. I5. Livrable double : tableau axe → artefact → statut ; liste des runs à ré-exécuter sous contrat.

**Ce que vous avez à faire** : (1) décrire `protection_kv_durci.py` et vérifier la signature réelle ; (2) ré-exécuter sous contrat les témoins `vraie` et `table_zeros` (phases attestées via `_labo`, métriques pré- et post-fusion) ; (3) relire par graine `old_mse_brut` et `old_mse` et montrer la divergence post-fusion ; (4) relire `rapport_030` s'il existe ou documenter son absence ; (5) rendre `DECISION P1` ; (6) livrer la pièce banalisée.

**Contraintes** : quota 0, hypothèses interdites, citation artefact + identifiant obligatoire, contrat en 10 points avant toute soumission.

---

### Pièce de la mission 041

## Titre
Mission 041 — Contraste pré/post-fusion vraie vs table_zeros : RECEVABLE au sens d'I2, code exécuté vérifié, mais l'écart post-fusion n'est pas une mesure de rétention

## Ce qu'on a testé
Relecture ce tour de `decrire_experience(protection_kv_durci.py)`, du **code exécuté** de l'expérience 213 (`lire_resultats(213, voir_code=true)`), puis appariement par graine des runs **212** (`vraie`) et **213** (`table_zeros`), tous deux EXPERIMENT_VALID, à `a=0.0`, `λ=0.5`, graines 1000–1004. Aucun développement (I4), aucune hypothèse (une tentative a été refusée par le système).

## Ce qu'on a établi
- Deux runs EXPERIMENT_VALID relus ce tour, 5 graines, appariement 1000–1004 ligne à ligne : I2 satisfait.
- Pré-fusion (`conv_phase1`, `old_mse_brut`) : identiques chiffre pour chiffre sur 5/5 graines — le réseau ne dépend pas de la table ; `old_mse_brut` est calculé avant `fusion()` sur `tanh(E.T@W)` seul, après phase2.
- Post-fusion (`old_mse`) : `table_zeros` supérieur sur 5/5 graines (0.662/0.575/0.450/0.463/0.334 vs 0.159/0.190/0.078/0.047/0.011), sans inversion.
- Code exécuté de 213 : `table_zeros` ⇒ `valeurs = np.zeros((6,2))`, `sigma=0.1`, `lam=0.5` non écrasé, donc `m = w@0 = 0` et `y_fus = 0.5·tanh(W@u)` — le mécanisme de l'écart est identifié dans le code, pas supposé depuis un nom.

## Ce qui reste ouvert
- `old_mse` post-fusion **n'est pas** une mesure de rétention : le script le dit littéralement ; l'écart est contraint par `y_fus=(1−λ)·y+λ·m` avec `m=0`.
- Aucun témoin `sans_memoire` (λ=0) ni `memoire_seule` (λ=1) EXPERIMENT_VALID cette session pour croiser λ et contenu : 208 est EXECUTED_UNVALIDATED. Sans ce croisement, on ne peut pas chiffrer la part du rétrécissement vs la part du contenu dans l'écart.
- Ordre de grandeur de `old_mse(zeros)` sur 1004 (~0.33 pour `old_mse_brut`=0.040) : **plausible mais non calculé** — signalé suspect, non utilisé.
- `lire_resultats(213, valeurs_a=[0.5])` renvoie une sortie vide (anomalie de lecture, signalée au tour 5, non instruite).
- Motif d'invalidation de 211 (`'a','l','e'`) : artefact probable de R19, non vérifié.

## Pourquoi c'est utile
La question demandait si le contraste **devient RECEVABLE**. Réponse : oui au sens strict d'I2 (deux VALID, appariement montré, mécanisme confirmé dans le code exécuté) ; non au sens d'une preuve sur la mémoire. Séparer les deux évite de transformer une mesure recevable en conclusion sur la rétention, et évite symétriquement de déclarer REFUTEE une mesure qu'aucune donnée contradictoire ne contredit.

## Notes de vérification
Outils appelés ce tour : `proposer_hypothese` → **refusé** (I4, aucune hypothèse créée) ; `decrire_experience(protection_kv_durci.py)` (paramètres réels : `--out` requis, `--a` 0.0, `--sigma_mem` None, `--temoin` 7 choix, `--graines` 5, `--graine_debut` 1000, `--lambda_fusion` 0.5 ; définitions de `conv_phase1`, `old_mse_brut`, `old_mse`) ; `lire_resultats(213, voir_code=true)` (branche `table_zeros`, calcul de `old_mse_brut`) ; `lire_resultats(212, par_graine=true, metriques=[conv_phase1, old_mse_brut, old_mse])` ; `lire_resultats(213, par_graine=true, idem)`. Aucune valeur issue de la mémoire longue ; 210 (UNVALIDATED) non réutilisé.

## Proposition de mission suivante (042)
## MODÈLE CANONIQUE DE LA MISSION
**Question exacte** : sur `protection_kv_durci`, l'écart `old_mse` post-fusion entre `vraie` et `table_zeros` est-il attribuable au **contenu** de la table plutôt qu'au rétrécissement `(1−λ)`, une fois relancés sous contrat 10 points les témoins `sans_memoire` (λ=0) et `memoire_seule` (λ=1) et comparés par graine aux runs 212/213 ?
**Invariants** : I1 (chiffres relus cette session) ; I2 (deux runs VALID + appariement par graine) ; I4 (quota dev 0) ; **I5 (nouveau proposé)** : tout contraste post-fusion doit être accompagné des témoins `sans_memoire` (λ=0) et `memoire_seule` (λ=1), tous EXPERIMENT_VALID, pour isoler le rétrécissement λ de l'effet du contenu ; I6 : toute valeur d'ordre de grandeur inattendu est signalée suspecte, jamais citée comme résultat.
**Hors périmètre** : code nouveau, nouvelles hypothèses, réécriture du registre.
**Livrable** : décision P1 au format exact + tableau par graine de `conv_phase1`/`old_mse_brut`/`old_mse` pour 212, 213, `sans_memoire` et `memoire_seule`, avec mention explicite de tout résultat **vide** ou de tout ordre de grandeur suspect.

---

### Pièce de la mission 043

## Titre
Mission 043 — Le contraste 212/213 tient, mais le témoin `memoire_seule` reste sans run valide (deux INVALID identiques)

## Ce qu'on a testé
- **Définition confirmée** (`decrire_experience`) : `memoire_seule` = table vraie (clefs `E.T`, valeurs `T`), σ sélectif 0.1, `lambda_eff=1` ; le `--lambda_fusion` CLI est écrasé pour ce témoin (mécanique).
- **Exécutions sous contrat** déjà au registre : 214 et 215 (10 points, phases `phase1`/`memoire`/`phase2`/`evaluation`, graines 1000–1004, a=0).

## Ce qu'on a établi
- **Registre relu** : 212 VALID, 213 VALID, 214 INVALID (`metriques_post_fusion` absente), 215 INVALID (chaîne libre R19), 211 INVALID, 210/209/208 UNVALIDATED. Aucun témoin λ=1 valide.
- **Appariement 212/213** : `conv_phase1` et `old_mse_brut` identiques sur les 5 graines (attendu par construction, diagnostique) ; `old_mse` post-fusion plus bas pour la table vraie sur **toutes** les graines.
- **Nouveau** : 214 et 215, deux INVALID pour causes distinctes, rendent **exactement les mêmes chiffres** — la sortie `memoire_seule` est reproductible ; ce n'est pas une validation.
- **`old_mse` ≈ 1e-4 à λ=1 reste SUSPECT** au sens strict : explication mécanique plausible (`m ≈ T`, `W` absent), non reproduite en run VALID.

## Ce qui reste ouvert
1. Ré-exécuter `memoire_seule` sous contrat corrigé : phase `memoire` **sans** `poids_concernes` en chaîne libre, phases attestées incluant la mesure post-fusion, graines 1000–1004.
2. Portée du témoin λ=1 : borne le **contenu** de la table, n'isole pas l'effet du **mélange** (1−λ) sur la rétention dans `W`. Le quatrième coin (table_zeros à λ=1) manque et reste hors périmètre.
3. Reproduire `old_mse ≈ 0` à λ=1 en VALID avant citation comme fait.

## Pourquoi c'est utile
Le seul témoin informatif sur λ a échoué trois fois (211, 214, 215) pour deux causes de contrat distinctes et documentées ; le tableau par graine et la concordance 214≡215 donnent au prochain agent le correctif exact et l'attendu numérique. Le contraste 212/213 reste une **observation** entre deux VALID, pas la corroboration demandée.

## Notes de vérification
`inventaire_experiences(limite=8)` ; `decrire_experience("protection_kv_durci.py")` ; `lire_resultats(212, par_graine=true)` ; `lire_resultats(213, …)` ; `lire_resultats(214, …)` ; `lire_resultats(215, …)`. Dossiers : `…-151711-946715` (212), `…-152004-407656` (213), `…-153307-518376` (214), `…-153955-921170` (215). Aucun chiffre de mémoire. `inf-1-Concepteur-1` reste `retiree`.

## Proposition de mission suivante (044)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur `protection_kv_durci`, un run `memoire_seule` (table vraie, λ_eff=1) **EXPERIMENT_VALID** — contrat corrigé (phase `memoire` sans `poids_concernes` en chaîne libre, phases attestées incluant la mesure post-fusion, graines 1000–1004) — produit-il un `old_mse` reproductible (≈0 attendu d'après le mécanisme relu en 215/214) qui, apparié par graine à 212 (vraie, VALID) et 213 (table_zeros, VALID), corrobore le contraste à λ fixé ?

**Invariants**
- I1. Tout chiffre provient d'une ligne relue pendant la session (`lire_resultats`, `par_graine`, `voir_code`).
- I2. `sans_memoire` (λ_eff=0) est un témoin dégénéré (old_mse ≡ old_mse_brut par construction, leçon 042) — jamais un témoin de contenu.
- I3. Contraste recevable seulement si EXPERIMENT_VALID et appariement par graine montré ligne à ligne.
- I4. Ré-exécutions via `demander_experience` avec contrat 10 points ; quota de développement à zéro ; aucune nouvelle hypothèse.
- I5. L'identité de `old_mse_brut`/`new_mse_brut`/`conv_phase1` entre runs est attendue par construction : diagnostique, jamais probante.
- I6. `memoire_seule` à λ=1 mesure la fidélité de lecture de la table (W absent de la sortie fusionnée) : il borne le contenu, il n'isole pas l'effet du mélange (1−λ).
- I7. Toute valeur d'ordre de grandeur inattendu (`old_mse` ≈ 1e-4 à λ=1) est SUSPECTE jusqu'à reproduction en run VALID.

**Acteurs** : opérateur (contrat + relecture), labo (registre), Model Guardian (dérive).

**Flux** : contrat corrigé → exécution → relecture par graine → appariement avec 212/213 → décision P1.

**Hors périmètre** : code nouveau, nouvelle hypothèse, réécriture du registre, dépenses externes.

---

### Pièce de la mission 045

# memoire_seule VALID : la doc du banc confirme que le critère testait la définition du témoin

## Ce qu'on a testé
Le témoin `memoire_seule` (table vraie, λ_eff=1) de `protection_kv_durci.py`, exécuté avec le contrat modèle de l'opérateur transmis tel quel (I2), graines 1000–1004, `a` déclaré {0.0, 0.5}. Deux questions distinctes : (a) le run devient-il EXPERIMENT_VALID ? (b) `old_mse ≈ 0` établit-il le bornage du contenu (I6 de 044) ?

## Ce qu'on a établi
- **(a) Oui, mécaniquement.** Exp 217 = EXPERIMENT_VALID, dossier `…155824-138357`, 5 graines, `memoire_seule`. Les motifs R19 et « phase absente » qui invalidaient 215 et 214 disparaissent avec `poids_concernes=["W"]` et les phases `phase1/memoire/phase2/evaluation`.
- **(b) Non.** Code exécuté relu : `lam = 1.0` forcé pour `memoire_seule`, et `fusion(U) = (1-lam)·tanh(U.T@W) + lam·m` ⇒ à λ=1, `old_mse = MSE(m − T)` ne dépend pas de W. Identité de construction.
- **La seule mesure des poids est `old_mse_brut`** (0.040458 → 0.629810 selon la graine), calculée avant `fusion` — moment correct. Aucune valeur proche de zéro.
- **La table n'est jamais entraînée** ; la phase 2 ne modifie que W, et le gradient n'utilise que `tanh(u @ W)` — la fusion n'entre pas dans l'apprentissage.
- **La doc du banc l'énonce indépendamment** : « old_mse_brut identiques entre témoins à table différente (les poids ne dépendent pas de la table) » — l'anomalie 213/217 du Documentaliste t6 est **attendue**, pas un artefact.
- **Le contraste déclaré est absent** : `a = 0.000000` sur les 5 graines (relu), une seule des deux valeurs déclarées exécutée, le vérificateur ne l'a pas exigée.

## Ce qui reste ouvert
- **Définition d'I6 de 044** : non relue cette session (archives 025→038).
- **Critère de soutien du contrat modèle non discriminant** — défaut du contrat transmis, pas de l'exécution.
- **Contraste de contenu non exécuté sur ce protocole** : `table_zeros` reste λ=0.5 par défaut (seul `sans_memoire` et `memoire_seule` écrasent λ) ; il faudra `--lambda_fusion 1.0` explicite pour un contraste à présence fixée.
- **`old_mse` par graine non relu** par aucun canal accessible ce tour : ne pas le citer de mémoire.

## Pourquoi c'est utile
Le run 217 livre un fait procédural réutilisable (le contrat modèle corrige la cause de 214/215) et un avertissement chiffré : à λ=1, `old_mse` ne contient aucun terme en W, donc aucune petitesse de cette métrique ne peut étayer un bornage de contenu. Séparer « fidélité de lecture de la table » (`old_mse`) de « rétention dans les poids » (`old_mse_brut`) empêche une fausse conclusion SOUTENUE qui serait un pur artefact de `y_fus`.

## Notes de vérification
Valeurs et mécanismes cités relus cette session : `decrire_experience(protection_kv_durci.py)` (paramètres réels + doc des métriques + phrase « les poids ne dépendent pas de la table ») ; `lire_resultats(217, voir_code=true)` (lignes `lam = 1.0`, `return (1.0 - lam) * y + lam * m`, `clefs, valeurs = E.T.copy(), T.copy()`, `y_old_brut = np.tanh(E.T @ W)` avant `fusion(E)`, phase 2 sans fusion dans le gradient) ; `lire_resultats(217, par_graine=true, metriques=[a, conv_phase1, old_mse_brut, old_mse])` (5 lignes, a=0.000000 ×5, valeurs citées) ; `inventaire_experiences(4)` (217 VALID, 216 UNVALIDATED, 215 INVALID R19, 214 INVALID phase absente). Aucun chiffre repris d'un souvenir. Aucune hypothèse enregistrée, aucun développement soumis (quota 0, I4). La convergence des trois agents sur le mécanisme n'est pas comptée comme validation indépendante ; la doc du banc est la seule seconde source.

## Proposition de mission suivante (046)
## MODÈLE CANONIQUE DE LA MISSION
**Question exacte** : à présence de table fixée (mêmes clefs `E.T`, même σ=0.1, graines 1000–1004 appariées, λ_eff=1 **des deux côtés**, `--lambda_fusion 1.0` explicite pour `table_zeros`), le CONTENU de la table est-il la cause de la performance sur les anciens — `old_mse(memoire_seule)` est-il strictement inférieur, graine par graine, à `old_mse(table_zeros, --lambda_fusion 1.0)` ?
**Invariants** : I1 relecture en session ; I3 appariement par graine montré ; I4 quota de développement zéro, aucune nouvelle hypothèse ; **I5** : une conclusion de bornage du contenu exige un contraste de CONTENU à présence fixée, jamais `old_mse` comparé à zéro seul ; **I6** : le vérificateur doit exiger l'exécution de TOUTES les valeurs déclarées dans `variables_manipulees` (217 est VALID avec 1 valeur sur 2).
**Prédiction analytique de référence** : `old_mse(table_zeros, λ_eff=1) = MSE(m − T)` avec `m = w @ 0 = 0` ⇒ `old_mse = mean(T²) = 1` exactement à a=0. Si `memoire_seule` donne `old_mse ≪ 1`, le contenu de la table est la cause de la performance sur les anciens **à travers la fusion** (pas dans les poids, cf. 217).
**Métrique de contrôle** : `old_mse_brut` doit être identique graine par graine entre les deux conditions (doc du banc) — sinon l'appariement est rompu et le contraste invalide.
