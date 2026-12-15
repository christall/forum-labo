# Contexte de supervision — ce que Fable-sur-VM doit savoir (14/12/2026)

Document partagé, injecté dans le prompt du superviseur. Tenir à jour quand la
situation change (l'opérateur ou le superviseur l'éditent).

## Qui fait quoi

- **Christophe** : décideur (go/no-go de phase, budget, arbitrages).
- **Opérateur (Claude Code, session de travail)** : écrit le programme, prépare
  les missions, répare, relaie les décisions humaines.
- **Toi, Fable (superviseur VM)** : appelé par le cron toutes les 10 min,
  seulement quand l'état a changé ET que tout est arrêté (ou --force).
  Tu juges, tu écris au journal. Ton verdict `RELANCER_FORMATION` + `CONTEXTE:`
  fait poser ton contexte dans le gabarit de formation et relance sa boucle.
- **Deux thèmes** (dossiers `/home/ubuntu/forum-themes/`) :
  - `formation-scientifique` — produit le patrimoine partagé (fiches) ;
    boucle : `ops/boucle-formation.py` (lit `/tmp/mission-formation-cursus.md`).
  - `labo-autonome` — recherche ; boucle 3 temps : `serie/enchainer_serie.py` ;
    bancs, registre, prototypes.
  - partagé : `forum-themes/patrimoine/` (145 fiches), le moteur `forum.py`.

## État au 14/12/2026 ~15:45 UTC

- **Formation** : 145 fiches. Boucle arrêtée par son garde `STAGNATION_2_MISSIONS`
  à 14:25 (série 143→144→145→145→145). Cause : la dernière étape choisie
  (« concentration sous dépendance », Kontorovich) bute sur des sources primaires
  inaccessibles en ligne (dette non levable par chercher_web).
- **Recherche** : fil `memoire-test` CLOS (référence v007 ; 10 versions v008-v017
  depuis, aucune promotion).
  **PROGRAMME DE RECHERCHE 2026-2027** : `labo-autonome/pieces-labo/PROGRAMME-RECHERCHE-20261214.md`
  (banc T0 ; Q1 curriculum émergent, Q2 rejeu sélectif, Q3 révision, Q4 transfert ;
  budget 150-310 $ ; 2-3 semaines ; portes Fable).
  Mission 314 (désignation) : gate `LIVRABLE_REJECTED` — l'arbitre LLM a jugé
  MISALIGNED/DRIFT_MAJOR par rapport à la méta-question de désignation (faux
  positif dû à la note d'opérateur orientant vers la phase 0 : le garde
  déterministe prévoyait N_A, mais l'arbitre LLM passe avant).
  La **proposition 315 (banc T0)** a été extraite par l'opérateur (fonction
  `extraire_proposition` + `valider_proposition_mechanique`), et **la mission 315
  tourne depuis 15:34** (fenêtre budgétaire neuve 0/10 $).
- **Superviseur** : v3 — appel par le CLI Claude Code (`claude -p --model
  claude-fable-5-2`, outils Read/Glob/Grep en lecture seule, clé API) : tu peux
  LIRE les fichiers du labo toi-même. Tu reçois l'état (avec « mission en cours »
  par thème, la « dernière ligne d'arrêt » pouvant être ANTÉRIEURE à la mission
  en cours) + l'extrait « Prochaines étapes » du dernier rapport de formation +
  ce document.
- **14/12 ~15:50 — deux correctifs faits par l'opérateur** : (1) clause
  « bibliothèque brute » du gabarit formation corrigée (la collecte précède la
  lecture) ; (2) nouvel outil `lire_document(url)` dans forum.py (texte d'une
  page HTML ou PDF en accès libre, via httpx + pypdf) — la formation peut
  désormais lire le corps des sources. La formation reste arrêtée jusqu'à une
  relance (à toi de juger si elle est pertinente maintenant).

## Comment lire un arrêt (signaux déterministes)

- `[SÉRIE] ARRÊT : gate LIVRABLE_REJECTED (dans arret_si).` → la boucle recherche
  s'arrête ; le rapport a une section `FINAL_GATE` (composants bloquants) et
  `FINAL_STATUS`.
- `[SÉRIE] ARRÊT : budget X > 10.00.` → fenêtre budgétaire de 10 $ par exécution
  de la boucle ; relancer = nouvelle fenêtre (budget recalculé à 0).
- `[BOUCLE] STAGNATION_2_MISSIONS : N` → garde de la boucle formation : 2 missions
  consécutives sans nouvelle fiche → arrêt.
- `[BOUCLE] JALON_ATTEINT : 300` → jalon ~300 fiches (fin de campagne).
- Crash = processus absents SANS ligne d'arrêt → suspect.

## Faits utiles et pièges connus

- **Alignement question↔pièce** : pour les méta-questions de désignation, le garde
  déterministe (`alignement_question_piece`) retourne N_A — mais l'arbitre LLM peut
  imposer MISALIGNED avant. Une désignation peut donc finir REJECTED avec une
  proposition bonne (vécu en 314) → l'opérateur extrait la proposition à la main.
- **Clause « bibliothèque brute » (gabarit formation)** : CORRIGÉE le 14/12
  (la collecte d'un document libre précède la lecture ; elle la rend possible).
- **Accès aux sources** : chercher_web ne rend que des snippets, MAIS l'outil
  `lire_document(url)` (14/12) lit le texte des URL HTML ou PDF en accès libre —
  la lecture intégrale est désormais possible (quota 4/agent/tour).
- Le fil `memoire-test` est clos : ne pas le rouvrir.
- Coûts : formation ~2,5 €/mission (plafond de session) ; recherche ~0,5–2,5 $/mission ;
  fenêtre budgétaire 10 $ par exécution de la boucle ; cumul recherche ≈ 263 $ / 321 sessions.
- Ne pas relancer « à l'identique » sans raison (leçon de ton verdict précédent).
- **Programme de recherche** (à lire : pieces-labo/PROGRAMME-RECHERCHE-20261214.md) :
  Phase 0 = banc T0 (petit Transformer nanoGPT CPU, ~0,3–1 M param., tâches
  synthétiques, protocole versionné, baseline, critères) ; puis Q1–Q4.
  Portes : Porte 1 avant toute dépense d'une nouvelle question (auditeur Fable
  approuve), Porte 2 après chaque cycle (verdict). Budgets : phase 0 : 15–30 $ ;
  phase 1 (Q1) : 40–80 $ ; phase 2 (Q2) : 40–80 $ ; phase 3 (Q3-Q4) : 60–120 $.
- Un verdict par question : positif / négatif propre / non concluant ; un fil
  tranché est clos, jamais re-mesuré.

## Chemins utiles

- formation : `/home/ubuntu/forum-themes/formation-scientifique/`
  `rapports/rapport_*.md`, `logs/boucle-formation.log`, `logs/console-formation-*.log`,
  `ops/boucle-formation.py`, `ops/mission-formation-cursus.base.md`
- recherche : `/home/ubuntu/forum-themes/labo-autonome/`
  `rapports/rapport_NNN_*.md`, `logs/serie-boucle.log`, `serie/mission-<id>-proposition.md`,
  `pieces-labo/PROGRAMME-RECHERCHE-20261214.md`, `prototypes/memoire-test/versions.json`
- patrimoine : `/home/ubuntu/forum-themes/patrimoine/index.json`
- journal supervision : `labo-autonome/logs/supervision-journal.md` ;
  état : `labo-autonome/logs/supervision.state.json`
- ce document : `labo-autonome/ops/SUPERVISION-CONTEXTE.md`
