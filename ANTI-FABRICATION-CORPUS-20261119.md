# Anti-fabrication — corpus de régression mesuré (19/11/2026)

Mission « Fiabiliser l'autonomie scientifique du laboratoire » §9 :
vérification par ARTEFACT (registre des expériences EXPERIMENT_VALID),
pas par texte libre. Le détecteur lexical reste nécessaire pour relier un
TEXTE (contribution, rapport final) à cette vérité factuelle — et il doit
être mesuré, pas cru sur parole.

## Brèche corrigée

Le rapport 012 écrivait : « L'expérience 63 montre que l'ajout d'une table
de prototypes externe permet d'obtenir une rétention quasi-parfaite »
(`rapport_012_2026-11-18T18-55-58.md`, ligne 297) — alors que 63 est
EXPERIMENT_INVALID (diagnostic Étape A). Aucun contrôle ne déclenchait :
« montre » était hors de la liste des verbes, « expérience » hors des
ancres, et le GATE ne voyait jamais le texte du rapport final.

Corrections (déployées, hardlinks préservés, inodes 263841/262174/273878) :

1. **Citations d'expériences** : « expérience(s) N » + verbe d'attribution
   (montre/valide/soutient/prouve/démontre) = violation si N n'est pas
   EXPERIMENT_VALID dans le registre. Filtres : négation (« ne montre
   pas »), conditionnel (« si … montrait »), attribution (« X écrit que
   l'expérience N montre » — rapporter n'est pas affirmer).
2. **Rapport final contrôlé** (`_verifier_rapport_anti_fabrication`) :
   après `gen_rapport`, le texte du finaliseur est passé au même détecteur ;
   en cas de violation, composant `claims_experimentales_rapport` REJECTED
   AJOUTÉ au gate (fail-closed, jamais retiré) et statut re-agrégé.
   Scopé aux thèmes `outils_experimentaux: true` (labo-autonome seulement).
3. **`registre.experiences_valides`** : set des ids EXPERIMENT_VALID —
   pendant de `hypotheses_avec_experience_valide` pour les numéros
   d'expérience (≠ numéros d'hypothèse).

## Matrice mesurée (dénominateurs réels, corpus exécuté)

Cas : 21 (7 textes RÉELS sourcés des rapports 011-B/012 + 14 synthétiques
adversariaux). Exécution : `python3 anti_fabrication/corpus_20261119.py`
→ archive `anti_fabrication/corpus-resultats-20261119.json`.

| Niveau | TP | TN | FP | FN | Precision | Recall |
|---|---|---|---|---|---|---|
| **Cas** (texte entier) | 4 | 14 | 2 | 0 | 0.667 | 1.0 |
| **Ancres** (chaque id cité) | 6 | 14 | 2 | 0 | 0.75 | 1.0 |

Le FN historique du rapport 012 est maintenant un TP. Aucun FN.

## Limites mesurées et publiées (§9)

1. **Négation scindée avec un mot intercalé** (« l'expérience 63 ne SE
   montre pas concluante ») : le filtre ne voit que la fin de tranche avant
   le verbe → FP (2 cas mesurés, dont un comportement préexistant épinglé
   par la suite : « rien n'est confirmé »). Precision < 1 assumée et
   publiée — le coût d'un FP est un REJECTED à défendre, pas un faux
   résultat validé.
2. **Énumérations** (« les hypothèses 5 et 6 ») : seule 5 est ancrée
   lexicalement, 6 n'est pas un FN d'ancre mais un FN sémantique documenté.
3. **Le détecteur relie un texte à la vérité du registre** — il ne lit PAS
   les artefacts lui-même : c'est le registre qui est ancré sur
   EXPERIMENT_VALID (vérification mécanique des artefacts, Étapes B/C).
4. **Fenêtre de 120 caractères** autour de l'ancre : un verbe plus loin
   n'est pas rattaché (limite volontaire contre les contaminations de
   tableaux markdown, cas réel 011-B).

## Tests

Local : 265 OK (1 skip) dont `tests/test_anti_fabrication_corpus.py`
(17) qui épingle la matrice EXACTE — si elle bouge, c'est une régression
du détecteur ou un ajout exprès au corpus. VM (venv) : 234 tests, seuls
2F/2E restent — prouvés préexistants par rejeu des backups Étape 23
(résultat identique avec l'ancien code) : environnement VM uniquement
(banc/plasticite.py absent, chemins RECHERCHE_IA).
