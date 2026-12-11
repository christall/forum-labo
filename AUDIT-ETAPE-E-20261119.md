# Audit indépendant Étape E — Mission 013 (qualification mémoire clé-valeur) — 19/11/2026

Mission « Fiabiliser l'autonomie scientifique du laboratoire » — Étape D
(expérience de qualification conduite par le laboratoire) et Étape E (audit
indépendant). Tout ce qui suit est re-dérivé des sources primaires
(registre.sqlite, `logs/evenements_20261119-111205.jsonl`, artefacts
`experiences_labo/dev-*`, code `forum.py` déployé), jamais du rapport du
laboratoire seul.

## 1. Verdict Étape D — sans détour

**L'expérience de qualification n'a pas pu être exécutée validement.**
Le cycle de 10 étapes a été conduit de bout en bout (5 tours, 15
contributions, 3 soumissions de code, 10 exécutions tentées) mais **0
exécution a abouti**, **0 verdict EXPERIMENT_VALID ni EXPERIMENT_INVALID** n'a
été rendu, et le gate final a rejeté le livrable. Conformément au §18
(« si l'expérience scientifique ne peut pas être exécutée validement,
arrête-toi et explique pourquoi. Ne fabrique pas de résultat ») : **pas de
relance**, le livrable de l'Étape D est cette explication. La question
scientifique (65/68) reste OUVERTE.

## 2. Faits établis (sources primaires)

| Fait | Source |
|---|---|
| Session 013 : 5 tours, 15 contributions, 4 agents (1 invitation acceptée), 0 incident, 84 appels modèles, coût 0,3319 $ | `evenements_20261119-111205.jsonl`, console |
| 13 hypothèses nouvelles (70-82), toutes `proposee`, cycle 13 — chacune une reformulation de 65/68 ou d'une reformulation précédente | `registre.sqlite`, table hypotheses |
| 3 soumissions `soumettre_developpement` : exp58 (Critique, AVEC contrat complet, plan de 8 exécutions), exp59 et exp60 (Documentaliste, SANS contrat, 1 exécution chacune) — **succes=0 sur les 3** | registre, lignes 58-60 |
| 10 exécutions planifiées au total, **10 échecs** : dossiers `sortie/run_1..run_7` (exp58) ne contenant que le code stagé, **aucun fichier d'évidence** (`_labo_evidence.jsonl`, `metrics.json`) dans aucun run | artefacts `experiences_labo/dev-20261119-{112149,114651,114931}` |
| 2 rejets de code par le contrôle sandbox : `open()` chemin non littéral (Documentaliste), `import os` + `open()` non littéral (Critique) | événements `code_candidat_rejete` |
| 0 événement `experience_executee` : l'outil `demander_experience` n'a jamais été invoqué | événements |
| Gate final : `claims_experimentales` REJECTED (hypothèse 77 présentée comme confirmée/réfutée sans expérience VALIDÉE), `factual_validation` HOLD (revue croisée non conclue) → **LIVRABLE_REJECTED** | événement `gate_final` |
| Gate du rapport : **3 violations anti-fabrication** (dont l'arbre de décision « si aucune différence significative, 77 est falsifiée ; sinon, confirmée » et deux citations auto-référentielles du rejet) | événement `gate_final_rapport` |
| Invitation `mainteneur_labo` (deepseek) acceptée à 12:13:01 — **aucune contribution** avant la fin de session (12:18) | événements |
| Un brouillon inline (jamais soumis) simulait des poids modifiés (`max_abs_weight = 0.1 + 0.9*a` écrit à la main) — dénoncé par le Critique et le Concepteur (qui montre en plus que sa prédiction est arithmétiquement impossible : old_mse=0 partout pour λ=1) | contributions 12:09 et 12:13 |
| Les 3 codes RÉELLEMENT soumis entraînent correctement les poids (SGD réel, métriques calculées sur les poids réels) — le défaut « poids jamais modifiés » de 67 n'a PAS été reproduit dans le code exécuté | `_candidat.py` des 3 dossiers |

## 3. Pourquoi l'exécution valide a échoué — chaîne causale

### 3.1 Cause directe (technique) : argparse requis + plan à paramètres vides

`_plan_executions_contractuelles(contrat, {})` (forum.py:1451) construit
l'exécution principale avec les paramètres de base — **toujours `{}`** pour
`soumettre_developpement` (forum.py:1755). Les 3 codes déclaraient des
arguments `required=True` (`--seed --a --condition` pour exp58 ;
`--condition --a` pour exp59/60) sans valeurs par défaut. Chaque exécution
mourait donc sur argparse avant la première attestation `_labo` :
- exp58 : 8/8 échecs (principale sans aucun paramètre ; témoins avec un seul
  paramètre ; contrastes avec `--a` seul — à chaque fois un argument requis
  manquant) ;
- exp59/60 : 1/1 échec (paramètres `{}`).

Le message retourné par l'outil était explicite : `[CODE NOUVEAU — CONTRÔLE
OK MAIS EXÉCUTION ÉCHOUÉE]` + raisons (le Documentaliste le cite : «
l'interpréteur a indiqué que les arguments obligatoires `--condition` et
`--a` n'étaient pas fournis »). Le vérificateur mécanique Niveau 2 ne s'est
jamais déclenché (forum.py:1761 : il ne tourne que si l'exécution
principale a réussi) — d'où `validite: non_verifiee` sur les 3 lignes.

**Lacune contributrice d'outillage** : le protocole de preuve injecté
(forum.py:1719) impose « déclarer chaque variable manipulée et chaque témoin
en argparse » sans prévenir que l'exécution principale reçoit `{}` — un
argparse naturellement écrit avec `required=True` est condamné d'avance. Le
Concepteur l'a déduit seul (« chaque argument argparse doit avoir un
default, le script doit boucler lui-même sur la grille »).

### 3.2 Cause organisationnelle : un faux diagnostic qui a gagné la session

Le Documentaliste a transformé l'échec d'exécution en théorie
d'infrastructure : « le script n'est pas dans `banc/`, donc rien n'est
possible » — et a invité un « mainteneur » pour l'y placer. Ce diagnostic
est **faux** : `soumettre_developpement` exécute le code une fois et rend
tout dans sa réponse, il n'écrit JAMAIS dans `banc/` (le message de succès
de l'outil le dit textuellement, forum.py:1775-1779 — mais aucune soumission
n'a jamais atteint le succès, donc le labo ne l'a jamais lu). C'est
exactement l'erreur que R1 enseigne depuis le 19/11.

Le Concepteur l'a réfuté à chaque tour, en citant R1 explicitement (« R1
s'applique : ne pas chercher le script dans banc/ ») et en identifiant la
vraie cause (defaults manquants). Le débat n'a **pas convergé** : 2 agents
(Documentaliste, puis Critique sur le step_finish) contre 1. Les deux
derniers tours ont été consommés par la piste mainteneur — qui n'a produit
**aucune contribution** (acceptée 5 minutes avant la fin).

### 3.3 Ce qui n'est PAS la cause

Ni le sandbox (les rejets de code étaient corrects et ont été corrigés),
ni les fournisseurs (0 appel en échec), ni le plafond de coût (0,33 $ sur
1,50 €), ni le modèle canonique (construit valide au pré-vol et en session).

## 4. Ce qui a fonctionné (contrôles, tous vérifiés en conditions réelles)

1. **Sandbox** : 2 rejets corrects de code non conforme (chemins
   dynamiques, import os).
2. **Gate `claims_experimentales`** : a attrapé la présentation de
   l'hypothèse 77 comme confirmable/réfutable sans expérience validée — le
   défaut n° 8 du cycle 12, à nouveau commis, à nouveau bloqué.
3. **Anti-fabrication du rapport** : 3 violations détectées (le rapport
   n'est pas passé).
4. **Revue par les pairs** : le brouillon à métriques écrites à la main a
   été dénoncé AVANT toute soumission ; le Concepteur a prouvé
   arithmétiquement qu'une prédiction du brouillon était inobservable.
5. **Mémoire méthodologique** : R1 citée nommément par le Concepteur — la
   règle est lue et utilisée par au moins un agent (mais ne suffit pas à
   faire converger le débat).

## 5. Limites de traçabilité constatées

- **Les retours d'outils ne sont pas archivés en événements** : le texte
  exact retourné par `soumettre_developpement` à l'agent (raisons d'échec,
  verdicts) n'existe que dans la mémoire conversationnelle et les citations
  des agents. L'audit a dû reconstituer les raisons d'échec à partir des
  citations + de l'état des artefacts. Un événement `outil_resultat`
  (agent, outil, texte retourné) rendrait l'audit entièrement autonome.
- `verification: None` + `validite: non_verifiee` sur les 3 expériences est
  correct (le vérificateur ne s'est jamais déclenché) mais ne distingue pas
  « échec avant exécution » de « échec en exécution » — le champ `resume`
  ne porte pas les raisons d'échec.

## 6. Lecture pour l'Étape F (bilan de fiabilité)

Le laboratoire a cette session : produit un contrat expérimental
scientifiquement solide (exp58 : témoins, critères de réfutation, graines
appariées), détecté une quasi-fabrication en revue, réfuté un faux
diagnostic — et **échoué à exécuter la moindre expérience valide**, laissé
le faux diagnostic consommer la session, et produit 13 reformulations d'une
question déjà formulée deux fois correctement. Les contrôles opérateur
(sandbox, gate, anti-fabrication) ont tous tenu ; la défaillance est dans
l'exécution du cycle par le collectif, pas dans les garde-fous.

Recommandations candidates (petites, testables, réversibles — à trancher en
Étape F) : (a) archiver les retours d'outils en événements ; (b) ajouter au
protocole de preuve : « l'exécution principale reçoit `{}` — chaque argument
argparse doit avoir un `default` » ; (c) étudier un mécanisme de convergence
quand 1 agent réfute avec preuve et que la majorité persiste (hors périmètre
de cette mission : pas de nouvel orchestrateur ni d'architecture).
