# Mémoire méthodologique — règles courtes vérifiables + mesure d'usage (19/11/2026)

Mission « Fiabiliser l'autonomie scientifique du laboratoire » §16/§14/§15 :
améliorer la mémoire méthodologique EXISTANTE (pas la reconstruire), avec des
règles courtes et vérifiables, et mesurer son usage avec des numérateurs ET
des dénominateurs réels.

## 1. Amélioration livrée (déployée, hardlinks préservés, inodes 263841/273878)

1. **Colonne `regle_courte`** dans `enseignements` (registre.py) : distillat
   en UNE phrase, courte et vérifiable, à côté de l'enonce long (trace
   citable). Migration idempotente par `connecter()` (motif PRAGMA table_info
   + ALTER TABLE) — les registres existants ne perdent rien. Backfill des 7
   enseignements existants via `fixer_regle_courte` (refuse tout écrasement :
   une règle fixée ne se réécrit pas en silence — cohérent avec l'append-only
   de la table).
2. **Format citable « R<id> »** dans `resume_enseignements` (forum.py) : le
   prompt injecte désormais `- R3. [controle_utile] <regle_courte> (source :
   ...)` — un agent peut citer « R3 », un comptage lexical exact le retrouve.
   Repli sur l'enonce quand la règle courte n'existe pas.

Les 7 règles distillées (fidèles aux enonces d'origine, aucune nouvelle
affirmation) :

| R | Catégorie | Règle courte |
|---|---|---|
| R1 | erreur_technique | soumettre_developpement exécute le code UNE SEULE FOIS et ne laisse rien dans banc/ — après un succès, ne pas le resoumettre pour la même expérience, ni chercher le script via decrire/demander_experience. |
| R2 | erreur_scientifique | Toute métrique de rétention se calcule APRÈS l'étape qui peut l'éroder (ex. après la phase 2), jamais avant — vérifier le moment du calcul dans le script. |
| R3 | controle_utile | Avant de citer une valeur numérique comme résultat, vérifier son ordre de grandeur (MSE entre cibles ±1 valant des centaines = instabilité numérique probable, pas un résultat). |
| R4 | methode_inefficace | Avec groq/gpt-oss-120b, un tour au-delà d'environ 8000 tokens échoue en erreur 413 — résumer en interne avant de continuer un tour qui grossit. |
| R5 | controle_utile | Toujours exporter max_abs_weight (et le nombre de poids gelés) dans le JSON de sortie — sans ce champ, l'invariant I2 est invérifiable. |
| R6 | controle_utile | Avant de citer les médianes de resume.json, vérifier via decrire_experience ce qu'il agrège réellement — sinon recalculer le contraste sur les lignes brutes. |
| R7 | amelioration_procedure | Avant de choisir une nouvelle direction, vérifier si elle répète la plasticité/protection locale déjà explorée (cycles 006-010) ou explore un territoire réellement différent. |

## 2. Mesure d'usage — instrument et résultat réel

Instrument : `memoire_methodologique/mesure_usage_20261119.py` (exécuté sur
la VM contre les archives RÉELLES des 10 sessions de labo-autonome — 102
contributions `agent_chunk` au total). Archive complète (extraits centrés sur
chaque citation, auditable) : `mesure-usage-20261119.json`.

Trois classes de citations distinguées :
- **`#id`** — « enseignement #5 » : usage explicite d'une règle existante ;
- **`[catégorie]`** — « enseignement [erreur_scientifique] » : attribué à la
  règle UNIQUE de la catégorie à cet instant (sinon non attribué) ;
- **`R<id>`** — le format citable du prompt (déployé ce jour).

Écartées des numérateurs (mais comptées et archivées) : les PROPOSITIONS
(« Enseignement #8 à consigner », id inexistant — 4 occurrences) et les
RÉFÉRENCES DE CYCLE (« enseignement 9 » sans # = session 9, pas un id — 1
occurrence).

**Dénominateur réel par règle** : le nombre de contributions horodatées APRÈS
la création de la règle (une règle ne peut être utilisée avant d'exister).
Les 66 contributions des sessions antérieures à la première création (17/11
et 18/11 avant 15h) sont exclues de TOUTES les fenêtres par construction —
le total scanné est 102, les fenêtres se partagent les 36 contributions des
sessions 011-A/011-B/012 selon la date de création de chaque règle.

| Règle | #id | [catégorie] | R | Dénominateur (contributions dans la fenêtre) |
|---|---|---|---|---|
| R1 | 0 | 1 | 0 | 36 |
| R2 | 0 | 4 | 0 | 36 |
| R3 | 0 | 0 | 0 | 36 |
| R4 | 0 | 1 | 0 | 36 |
| R5 | 1 | 0 | 0 | 18 |
| R6 | 0 | 0 | 0 | 17 |
| R7 | 0 | 1 | 0 | 12 |

Lecture honnête du tableau :
- **R2 est la règle la plus citée** (4 citations [erreur_scientifique], toutes
  dans sa fenêtre, contenu vérifié dans les extraits : « la rétention doit
  être mesurée après la phase qui pourrait l'éroder » repris par le Critique
  et le Concepteur de 012) — l'erreur scientifique du cycle 9 a réellement
  guidé les tours suivants.
- **R5 : 1 citation #id** (« Enseignement #5 », Documentaliste 011-B tour 4)
  — la règle que le forum a lui-même produite a été recitée dans la même
  session.
- **R3 : 0** — non pas parce que sa substance était absente (l'ordre de
  grandeur des MSE a été débattu dans 6 contributions de 012), mais parce que
  sa catégorie `controle_utile` est partagée avec R5/R6 : les citations
  `[controle_utile]` sont AMBIGUËS et l'instrument refuse d'attribuer au
  hasard. Zéro ambigu = zéro compté. C'est une limite publiée, pas un échec.

## 3. Limites publiées (§9)

1. **R=0/36 est une BASELINE, pas un verdict** : le format R<id> a été déployé
   le 19/11, après les trois sessions mesurées — aucune citation n'était
   possible par construction. La même commande sur les prochaines sessions
   donnera le premier numérateur réel du format.
2. **Attribution par catégorie sans vérification de contenu** : cas mesuré —
   Critique 011-A cite « enseignement [methode_inefficace] sur les MSE
   irréalistes » : catégorie de R4, contenu de R3. L'attribution est à la
   catégorie unique, pas à l'intention de l'agent.
3. **Pas de numérateur par mots-clés** : écarté après inspection. Le
   vocabulaire d'une règle peut dominer une session sans que la règle soit
   utilisée — cas vérifié : `max_abs_weight` apparaît dans 12/12 contributions
   de 011-B, mais c'est la discussion du PROBLÈME à l'origine de R5 (règle
   née de cette session, origine 'forum'), pas son usage. Un comptage lexical
   lâche serait un proxy fragile : il n'y en a pas ici.
4. **L'instrument mesure des citations explicites, pas l'effet causal** d'une
   règle sur le comportement. Une règle peut guider sans être citée (et
   inversement) — la mesure est un plancher d'usage attesté, pas un plafond
   d'influence.

## 4. Tests et déploiement

- Local : 279 tests OK (1 skip) dont `tests/test_mesure_usage.py` (8) :
  classes de citations, fenêtres temporelles, dénominateurs, propositions et
  références de cycle écartées, « R2 = 0.95 » (formule) exclu des citations R.
- VM (venv) : suite complète relancée, seuls les 2F/2E préexistants attendus
  (environnement VM : banc/plasticite.py absent, chemins RECHERCHE_IA).
- Déploiement : backups `*.avant-etape-24-20261119-114121` + registre
  sauvegardé avant backfill ; écriture in-place (hardlinks préservés, inodes
  vérifiés ×5) ; registre modifié uniquement en AJOUT (colonne + 7 règles),
  aucune ligne existante réécrite.

## 5. Rejouer la mesure

```bash
# sur la VM, dans /home/ubuntu/forum-themes/labo-autonome :
/home/ubuntu/forum/.venv/bin/python -c "
import sys; sys.path.insert(0, '/home/ubuntu/forum')
from memoire_methodologique import mesure_usage_20261119 as m
import glob, json
r = m.mesurer('registre.sqlite', sorted(glob.glob('logs/evenements_*.jsonl')))
print(m.afficher(r))
open('mesure-usage-20261119.json','w').write(json.dumps(r, ensure_ascii=False, indent=2))
"
```
