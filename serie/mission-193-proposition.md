# Mission 193 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (193)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Une mémoire KV fusionnée et un rejeu contingent, composés sur un plan 2×2 à budget d'état équilibré, produisent-ils un écart à l'additivité mesurable par graine sur la rétention et l'acquisition, avec une métrique d'interaction prouvée vivante (dérivée par cellule, non constante entre graines) ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro. Faits à reprendre tels quels : 324 = EXPERIMENT_VALID mais `I_s` identique dans les quatre cellules d'une même graine ; `I_s_corrige` ≡ `I_s` ; `budget_etat_si` = P constant, jamais alloué (code exécuté `experiences_labo/dev-20261208-085027-181641/sortie/_candidat.py`, fenêtre 0→8000) ; montage 2×2 rejeu × SI CLOS (188).

I2. NOVELTY-CHECK : couvert en amont par la mission 192 (van de Ven & Tolias arXiv:1904.07734 [CLAIM_SUPPORTE] ; SYNERgy arXiv:2206.04016 [CLAIM_SUPPORTE]). Si la session ouvre un autre fil, refaire `chercher_web` + `proposer_ressource` avec deux sources minimum.

I3. LE BANC DOIT ÊTRE NOUVEAU, PAS UNE COPIE DU SQUELETTE 324. Interdits explicites, tirés du code exécuté : (a) déclarer `I_s` hors de la boucle de cellule ; (b) compter un budget d'état « déclaré » sans allocation correspondante (`budget_X = P if x else 0`) ; (c) réutiliser la boucle `for rejeu: for si:` sans publier `I_s` DANS le corps de cellule. Le script doit publier `I_s` et `I_s_corrige` comme `_labo.metrique` à l'intérieur de la boucle de cellule, une valeur par (graine, cellule).

I4. PLAN ÉQUILIBRÉ : les quatre cellules doivent avoir le MÊME budget d'état total ; le budget de la KV (nombre de paires clé→valeur × dimension) et celui du rejeu (taille du buffer × dimension d'entrée) sont comptés en unités effectivement allouées et **publiés par cellule** (`budget_etat_kv`, `budget_etat_rejeu`, `budget_etat_total`). Si l'équilibre exact est impossible, publier l'écart et le déclarer comme limite — ne pas le masquer.

I5. AUTO-TEST DE VIE = CRITÈRE DE VALIDITÉ, PAS OBJET. Le contrat exige un test d'invariance à seuil **fixé a priori et calibré sur l'échelle de la métrique** (rapport : la variation inter-cellules doit dépasser la variabilité inter-graines intra-cellule), PAS un epsilon absolu type 1e-9 relatif (jugé implausible, [HYPOTHESE] de la Critique t1 §4). Si le test échoue, verdict INVALIDE_METHODOLOGIQUEMENT et l'échec est l'acquis.

I6. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE : `I_s` non constante entre graines ET non nulle entre cellules, avec `old_mse_brut`/`new_mse` discriminants entre cellules à graine fixe (R209/R210) ; sinon clôture du fil, pas d'affinage.

### Hors périmètre

Reprise du montage 2×2 rejeu × SI (clos, 188) ; certification d'instrument comme objet de mission ; exécution d'expérience ou soumission de développement par la session de désignation ; dépenses externes.

### Ce que vous avez à faire

1. Bilan (I1) : lire les synthèses vivantes et l'inventaire ; reprendre les faits de 324 sans les ré-établir.
2. Concevoir le banc rejeu × KV conforme à I3/I4 : plan 2×2, budget équilibré et compté, `I_s` publiée par cellule.
3. Fixer a priori le seuil du test d'invariance (I5) et l'écrire dans le contrat.
4. Exécuter une seule fois, lire les résultats par graine, et statuer : `I_s` vivante et écart à l'additivité mesuré, ou INVALIDE_METHODOLOGIQUEMENT avec le mode d'échec nommé.
5. Rendre la pièce fermée avec le dossier `experiences_labo/...` et le SHA256 du manifeste.

### Contraintes

Quota de développement : 1 soumission (correction technique autorisée, plafonnée à 2). Hypothèses : une seule, enregistrée via `proposer_hypothese` avant le développement. Toute métrique citée doit venir d'un artefact avec son dossier et son SHA256. Aucune conclusion tirée d'une fenêtre de lecture tronquée sans le dire.
