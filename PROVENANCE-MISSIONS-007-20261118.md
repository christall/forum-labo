# Provenance — missions 007-A et 007-B (18/11/2026)

**Résumé** : les missions 007-A et 007-B, leurs résultats et leurs rapports
n'ont PAS été choisis ni orchestrés par le forum lui-même ni par Claude. Ils
ont été injectés et exécutés par un agent externe (Codex, OpenAI), directement
dans le thème `labo-autonome`. **Ils ne constituent pas une démonstration
d'autonomie scientifique du forum.** Conservés intégralement, sans suppression
ni réécriture — ce fichier est additif, aucun fichier existant n'a été modifié.

## Chronologie reconstituée (preuves mécaniques, pas une estimation)

- `mission-007-A.md`, `mission-007-B.md` : créés 2026-11-18 08:13:15 (mtime).
- `banc/audit-labo-20261118/` (test_protection.py, resultats-distants.json,
  resultats-rejoues.json) : créé 08:14 — audit préalable de Codex.
- `reprise-007/lancer.sh` (script de Codex, présent dans le dossier
  `reprise-007/` qu'il a lui-même créé) : lit les hypothèses 8 et 9
  (`SELECT id FROM hypotheses WHERE cycle=7 AND mission_fichier=?`) déjà
  présentes dans `registre.sqlite` au moment où il s'exécute — donc créées
  par Codex avant ce lancement, par appel direct à `registre.py`, sans passer
  par un outil `forum.py` (aucun outil `forum.py` n'appelle
  `enregistrer_hypothese` à ce jour, confirmé par grep).
- `reprise-007/coordination.log` (écrit par `lancer.sh` lui-même) :
  ```
  START A 2026-11-18T08:16:54Z
  END A code=0 2026-11-18T08:23:27Z
  START B 2026-11-18T08:23:27Z
  END B code=0 2026-11-18T08:28:07Z
  ```
- Rapports produits : `rapports/rapport_007-A_2026-11-18T08-23-27.md` (axe A),
  `rapports/rapport_007-B_2026-11-18T08-28-07.md` (axe B). `rapport.md` (le
  "dernier rapport") pointe sur celui de l'axe B.
- Toutes les expériences dans `experiences_labo/` datées entre 08:19 et 08:28
  tombent dans la fenêtre d'exécution de l'un des deux axes — aucune activité
  labo-autonome détectée après 08:28:07 au moment de cette investigation.

## Marquage dans le registre scientifique

Colonne `hypotheses.origine_decision` ajoutée le 18/11/2026 (migration
non-destructive, `ALTER TABLE`, aucune ligne existante perdue) :

| id | cycle | mission_fichier | origine_decision |
|----|-------|------------------|-------------------|
| 1-5 | 1-5 | mission-001.md … mission-005.md | `historique` (recherche antérieure à ce mécanisme, transcrite depuis recherche-ia au bootstrap du thème) |
| 6, 7 | 6 | mission-006.md (essai 1 rétracté, essai 2 corrigé) | `operateur_claude` |
| 8, 9 | 7 | mission-007-A.md, mission-007-B.md | `operateur_codex` |
| 10 | 6 | mission-006.md (suite, replication) | `indetermine` — **voir note ci-dessous** |

Valeurs possibles désormais : `forum` (agents du forum via un outil dédié —
aucune ligne à ce jour, mécanisme pas encore livré), `operateur_claude`,
`operateur_codex`, `historique`, `indetermine`.

### Note sur l'hypothèse #10 (`indetermine`)

Créée 2026-11-18 08:23:18 ("mission-006.md (suite, replication)"), **aucune
expérience liée** (`experiences.hypothese_id = 10` : zéro ligne). Ni le style
(ne correspond pas au référencement direct `mission-007-X.md` de Codex) ni la
chronologie (9 secondes avant la bascule axe A → axe B) ne permettent de
trancher avec certitude qui l'a créée. Non deviné volontairement — mieux vaut
un flag explicite qu'une attribution fausse. Sans conséquence scientifique
(aucun résultat n'en dépend), mais à garder en tête si l'historique du cycle 6
est réexaminé.

## Conséquence pour la suite

Le laboratoire autonome n'a, à ce jour, produit AUCUNE hypothèse qui provienne
réellement de ses propres agents (toutes les lignes sont `historique`,
`operateur_claude` ou `operateur_codex` — jamais `forum`). C'est précisément
le chantier en cours : un outil `outil_proposer_hypothese` doit permettre aux
agents du forum d'enregistrer eux-mêmes une hypothèse pendant une session,
pour qu'une valeur `forum` devienne possible.

## Addendum (même jour, après nomenclature des rapports)

Les rapports d'origine (`rapport_2026-11-18T08-23-27.md`, `rapport_2026-11-18T08-28-07.md`) ont été renommés en `rapport_007-A_...`/`rapport_007-B_...` (nomenclature avec n° de mission, demande de Christophe le même jour). Noms déjà corrigés ci-dessus. Fichiers originaux sauvegardés en `.avant-renommage-20261118` dans `rapports/`.
