# Diagnostic Étape A — Cheminement réel hypothèse → rapport, et où la science a franchi les contrôles (19/11/2026)

Rédigé par l'opérateur (Claude) pour la mission « Fiabiliser l'autonomie
scientifique du laboratoire », Étape A. Méthode : lecture du code réellement
exécuté (forum.py, sandbox_experience.py, registre.py, model_canonique.py,
dev_agents_opencode.py), des journaux d'événements et des rapports réels des
sessions 011-A/011-B/012 sur la VM — jamais déduit des noms de fonctions ni de
la documentation. Aucune modification du laboratoire dans cette étape.

## 1. Le cheminement réel (vérifié dans le code)

```
Agent (tour N) appelle soumettre_developpement(instructions=texte libre, hypothese_id)
  │  forum.py:1526 — SpecTache : instructions = prose de l'agent, fichiers_contexte = []
  │                  (forum.py:1543-1547, VIDE EN DUR — l'agent de dev ne reçoit ni
  │                   l'énoncé de l'hypothèse, ni protocole, ni critères)
  ▼
Agent de dev (OpenCode) génère le code — dev_agents_opencode.py:69
  │  `opencode run <instructions>` : zéro connaissance du registre, zéro contrat,
  │  zéro vérification. Il reçoit la prose, il rend des fichiers.
  ▼
valider_code_candidat — sandbox_experience.py:43
  │  SEUL contrôle du code : sûreté statique (imports dans une allowlist
  │  numpy/math/json/… ; appels interdits eval/exec/compile/__import__ ;
  │  open() limité au dossier de sortie). RIEN sur les phases, paramètres,
  │  témoins, métriques, graines, comparaisons.
  ▼
ExecutionLocaleBubblewrap.executer — sandbox_experience.py:187
  │  bwrap + rlimits CPU/RAM. succès = `returncode == 0`
  │  (sandbox_experience.py:255). Un script qui n'apprend rien et écrit un
  │  metrics.json vide « réussit ».
  ▼
enregistrer_experience — registre.py:164 (forum.py:1575)
  │  `succes = resultat_exp.succes` stocké TEL QUEL dans experiences.succes.
  ▼
hypotheses_avec_experience_reussie — registre.py:147
  │  `SELECT DISTINCT hypothese_id WHERE succes = 1` — c'est-à-dire
  │  « a un script sorti avec le code 0 ». C'est CETTE vérité qui alimente
  │  le composant anti-fabrication du gate (forum.py:3462-3464).
  ▼
composants_gate — model_canonique.py:1937 (invoqué forum.py:3470)
  │  11 composants (détail §2). Composant claims_experimentales
  │  (model_canonique.py:2196-2208) : une hypothèse « confirmée/réfutée/
  │  démontrée » sans ligne succes=1 → REJECTED. Avec une ligne succes=1 →
  │  PASS — même si le script était scientifiquement vide.
  ▼
gen_rapport — forum.py:2646 (appelé forum.py:3496, APRÈS le gate)
  │  Assemble config + contributions + synthèse LLM. Aucun contrôle
  │  mécanique sur le texte du rapport. Le gate voit les CONTRIBUTIONS,
  │  jamais le rapport final.
```

**Conséquence structurelle** : la seule notion de « réussite » qui existe de
bout en bout est `exit code 0`. Le niveau 1 (exécution technique) EST le
niveau 2 (validité expérimentale) dans les structures de données — il n'y a
pas de seconde notion.

## 2. Les contrôles qui existent — et ce qu'ils couvrent réellement

| Contrôle | Où | Ce qu'il vérifie réellement | Ce qu'il ne vérifie pas |
|---|---|---|---|
| `valider_code_candidat` | sandbox_experience.py:43 | sûreté AST (imports, eval/exec, chemins) | tout contenu scientifique |
| `defauts_modele` / `construire_modele` | model_canonique.py:555/440 | la structure de la MISSION (invariants I1-I5 du fichier mission) | le code des expériences |
| Composants 1-5 du gate (conflit, modèle, question, dérive, doublon) | model_canonique.py:1957-2057 | éditorial : question de la session vs mission | expériences |
| Composants 6-10 (SEO, validation factuelle, inférences, format, alignement) | model_canonique.py:2059-2188 | pièce éditoriale DEBUT/FIN PIECE, verdicts SUPPORTE des vérificateurs | expériences — pour une mission labo sans pièce : PASS trivial (format/alignement) ou HOLD permanent (validation factuelle jamais conclue) |
| Composant 11 `claims_experimentales` | model_canonique.py:2196 | verbes confirmé/réfuté/démontré à ≤120 car. d'un n° d'hypothèse, avec succès registre | les formulations hors liste (« montre », « opérationnelle »…), et surtout la VALIDITÉ de l'expérience derrière le succes=1 |
| Prompts de rôle (concepteur/critique/documentaliste) | prompts-002/*.txt (VM) | prose LLM : « vérifie quand la métrique est calculée », « signale un ordre de grandeur suspect » | rien de mécanique — et le Critique ne voit que l'extrait stdout (500 car.) + dict de métriques, jamais le code |
| `enseignements` + injection `resume_enseignements` | registre.py:177, forum.py:392 | 12 règles max injectées au system prompt | application — prouvée utile une fois (011-A), absente en 011-B |

## 3. Où les erreurs de 63/67 ont franchi — cinq points, quatre natures

**P1 — Conception. Aucun contrat expérimental entre l'hypothèse et le code.**
`soumettre_developpement` transmet la prose de l'agent à OpenCode, avec
`fichiers_contexte=[]` en dur (forum.py:1543-1547). L'agent de dev n'a jamais
vu l'énoncé de l'hypothèse 67, ni ses témoins, ni le critère de falsification
(décroissance en `a`) que l'agent du forum venait d'écrire. Le script rendu
(1350 lignes, 5 conditions nommées) a la forme d'un protocole et aucune
obligation d'en respecter un.

**P2 — Implémentation. Le seul contrôle du code est la sûreté.**
Exp 63 : boucle alternant les 4 cues dès le pas 1 — aucune phase 1/2. Exp 67 :
`W` jamais entraînée, paramètre `a` jamais lu (5 valeurs → 5 lignes bit-pour-bit
identiques). Les deux scripts passent `valider_code_candidat` sans un
avertissement : rien, dans ce contrôle, n'a de notion de phase, de paramètre
mort ou de témoin.

**P3 — Implémentation. `succes = exit code 0` devient la vérité du registre.**
`ResultatExperience.succes` (sandbox_experience.py:255) → `experiences.succes`
(registre.py:164) → base factuelle du composant anti-fabrication
(registre.py:147). Un script qui écrit `{}` en metrics.json et un hash de son
propre nom « réussit » au même titre qu'une vraie expérience. Le composant
censé bloquer la fabrication est fondé sur la valeur qu'il faudrait justement
ne pas confondre avec une preuve.

**P4 — Vérification. Le gate n'a aucun composant sur le contenu expérimental.**
Preuve par les sessions réelles (journaux de la VM) :
- 011-A (15:25) : HOLD — factual_validation (jamais conclue) + inférences opérationnelles.
- 011-B (15:59) : REJECTED — claims_experimentales sur l'hypothèse 50 « non
  réfutée » dans un tableau markdown : **faux positif** (une critique légitime).
- 012 (18:55) : REJECTED — claims_experimentales sur l'hypothèse 64 « Si l'une
  de ces hypothèses est réfutée, l'hypothèse 64 sera invalidée » : **faux
  positif** (un critère de falsification futur).
Pendant ces mêmes sessions, les expériences 63 et 67 ont été exécutées,
enregistrées succes=1 et exploitées dans le rapport — **aucun composant ne
s'est déclenché sur leur invalidité scientifique**. Les deux seuls REJECTED
réels du cycle étaient des faux positifs du détecteur.

**P5 — Interprétation. Le rapport final n'est contrôlé par rien.**
`gen_rapport` (forum.py:2646) assemble les contributions et la synthèse LLM
après le gate, sans re-vérification. Exemple réel, rapport 012 ligne 297 :
« L'expérience 63 **montre** que l'ajout d'une table de prototypes externe
permet d'obtenir une rétention quasi-parfaite des connaissances anciennes » —
verbe hors de la liste surveillée, expérience sans phases, aucune alerte.
Ligne 609 : « L'hypothèse 67 est maintenant opérationnelle ». La seule
barrière restante est la prose des prompts de rôle — dont la comparaison
011-A/011-B a déjà montré qu'elle ne suffit pas (l'erreur de timing de
métrique a été reproduite sans injection d'enseignements et corrigée avec).

**Vérifié aussi au passage** : la redondance des hypothèses est visible en
temps réel par les agents eux-mêmes (rapport 012 lignes 242 et 626 : « Trois
formulations voisines coexistent donc au registre ») — aucun mécanisme de
déduplication n'existe pour l'arrêter.

## 4. Cartographie des défaillances (délivrable 1)

| # | Défaillance | Nature | Point | Preuve |
|---|---|---|---|---|
| D1 | Pas de contrat expérimental structuré (spécification 10 points) entre hypothèse et code | conception | P1 | `fichiers_contexte=[]` en dur, forum.py:1543 |
| D2 | Contrôle du code limité à la sûreté statique | implémentation | P2 | sandbox_experience.py:43-86 : uniquement imports/appels/chemins |
| D3 | `succes` = exit code 0, propagé au registre comme preuve | implémentation | P3 | sandbox_experience.py:255 ; registre.py:164 |
| D4 | Le composant anti-fabrication est fondé sur cette preuve technique | conception | P3 | model_canonique.py:2196 + registre.py:147 |
| D5 | Gate sans composant de validité expérimentale (phases/paramètres/témoins/métriques) | conception | P4 | les 11 composants, model_canonique.py:1937-2211 |
| D6 | Rapport final non contrôlé mécaniquement (le gate ne voit que les contributions) | vérification | P5 | gen_rapport appelé après le gate, forum.py:3470 puis 3496 |
| D7 | Détecteur anti-fabrication à couverture étroite (8/10 fabrications manquées, mesuré le 18/11) + faux positifs réels en session (50, 64) | implémentation | P4 | AUDIT-63-67-CYCLE12-20261118.md §5 + journaux 011-B/012 |
| D8 | Prompts de rôle = seule barrière d'interprétation, prouvée insuffisante | interprétation | P5 | comparaison 011-A (correction citée) vs 011-B (erreur reproduite) |
| D9 | Aucune déduplication d'hypothèses (61-69 = 1 idée, 9 enregistrements) | conception | — | rapport 012 lignes 242/626 + audit §3 |

## 5. Ce que ce diagnostic implique pour la suite

- **Étape B (statuts à deux niveaux)** doit casser la chaîne P3→P4 : un statut
  `EXECUTED_UNVALIDATED` distinct de tout succès scientifique, et
  `hypotheses_avec_experience_reussie` ne doit plus jamais se réduire à
  `succes=1` — sinon le composant 11 continuera à blanchir des expériences
  vides.
- **Le contrat expérimental (section 5 de la mission)** doit devenir une
  structure de données vérifiée par machine (phases ordonnées, paramètres
  manipulés, témoins exécutés, métriques et leur moment, critères
  d'invalidation), pas un texte libre — c'est le seul point de passage où
  P1 et P2 peuvent être fermés mécaniquement.
- **Étape C (tests de régression)** : les défauts 63/67 (seconde phase
  absente, poids jamais entraînés, paramètre mort, témoin nommé mais non
  exécuté, métrique mesurée avant l'intervention) doivent chacun déclencher
  un contrôle — et les tests doivent tourner contre les scripts réels de
  `experiences_labo/`, pas des reconstitutions.
- Le rapport final doit être couvert par un contrôle (le composant claims ne
  voit pas son texte) — au minimum réinjecter le rapport dans la vérification
  des claims, au mieux vérifier ses affirmations chiffrées contre les
  artefacts.
