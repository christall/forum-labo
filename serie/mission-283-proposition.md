# Mission 283 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (283)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Une candidate qui porte elle-même, dans son code, un ensemble de motifs gelé évalué à chaque étape, publie-t-elle une rétention à dénominateur constant qui distingue v009 de v007 là où les métriques p002 ne distinguent plus ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire d'abord `lire_prototype('memoire-test')` (doc, registre v001→v008, résultats v007, protocole p002) et `lire_archives('AMBITION.md')`. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour. Les chiffres de `lire_prototype` sont des **lectures d'artefact**, jamais des résultats opposables.

I2. CANAL ÉTABLI, PAS SUPPOSÉ. `lire_prototype` dit : « Les agents ne modifient que code.py via soumettre_candidature » ; le runner est la SEULE source de vérité. Le protocole p002 vit dans `eval/` et n'est **pas versionnable par un agent** : aucune demande de modification de protocole n'est recevable. La seule instrumentation disponible est **dans la candidate** (`apprendre`, `etat_vers`).

I3. ÉCHELON 0 DE DIAGNOSTIC, AVANT TOUTE INTERPRÉTATION. La mission commence par vérifier, par retour d'outil, que : (a) `etat_vers` d'une candidate exécutée publie bien une clé de compteur gelé ; (b) le runner appelle `etat_vers` **après chaque étape** et pas seulement en fin de run — sinon le compteur est un point final déguisé en courbe et le fil s'arrête ; (c) cette clé est restituable par `lire_resultats`. Si l'un des trois échoue, la mission **s'arrête proprement**, l'écrit, et ne dérive pas vers un pivot d'instrumentation déguisé.

I4. UNE SEULE MODIFICATION DE COMPOSANT vs v007 (référence courante). Une seule candidate (v009). Pas de re-mesurage : les contrastes acquisition/rétention de v003-v008 sont clos par leurs verdicts.

I5. NOVELTY-CHECK SOURCÉ. Le fil reprend deux mécanismes **documentés** et non reproposés comme objets : ensemble de référence fixe évalué à chaque point de contrôle (arXiv:2606.27634v2) et courbe de rétention par étape plutôt qu'un score final (arXiv:2609.32771). Il ne repropose pas : stability gap générique, dépasser la capacité d'une mémoire hebbienne-Hopfield, Hopfield moderne > classique, rejeu > rien, éviction bornée (v001-v007, anti-brique-isolée).

I6. ANTI-ENTONNOIR. Compte actuel : 279 INVALID + 281 NON_CONCLUANTE = **2**. Une seule tentative autorisée sous ce fil ; en cas d'échec, la 284 ouvre un front neuf.

I7. FORMAT DES RÉSULTATS. Toute affirmation de résultat s'écrit UNIQUEMENT en forme marquée `##H<id>#CONFIRMEE#` / `##H<id>#REFUTEE#` / `##E<id>#VALID#` / `##E<id>#INVALID#` / `##V<id>#EVALUEE#` (vérifiée contre `versions.json`). Une affirmation non marquée n'est pas opposable.

I8. GARDE-FOU DE TRANSPARENCE (pas d'intégrité). Le jeu gelé est tiré à `creer` par une graine **déclarée et publique dans `code.py`**, et la liste effective des motifs gelés est publiée dans `etat_vers`. Ceci rend le choix **visible**, pas **impossible** : un jeu tiré avant toute expérience est sélectionnable, et un tiers ne peut pas recalculer sa difficulté sans le runner. En conséquence **le test est la DIVERGENCE** entre le compteur gelé et les métriques du runner (`retention`, `retention_tache_suivie`) — jamais l'amélioration du compteur seul, et jamais une prétention que le compteur « bat » une métrique déjà à 0.875.

I9. `cout` HORS CRITÈRE DE SUCCÈS. Une évaluation interne à chaque étape consomme des exemples et dégradera `cout` par construction. `cout` est **rapporté** (pour information) et n'entre ni dans le critère de clôture ni dans un jugement d'amélioration : sinon le fil se clorait sur un artefact de comptage.

### Hors périmètre

Modification de `eval/` ou du protocole p002 ; création d'un second prototype ; éviction (v001-v007) ; re-mesurage de la pente intra-version de v007 ; dépenses externes ; toute conclusion statistique (régime A) ; promotion sur la base de `cout`.

### Ce que vous avez à faire

1. **Lire l'état** (I1) : `lire_prototype('memoire-test')`, `lire_archives('AMBITION.md')`, `inventaire_experiences`.
2. **Échelon 0** (I3) : vérifier par retour d'outil (a) que `etat_vers` est lu, (b) **qu'il est appelé après chaque étape**, (c) que ses clés sont restituables. Écrire le constat, même négatif ; s'arrêter proprement si l'un échoue.
3. **Candidature v009** (I4) : une seule modification de `code.py` vs v007 — la candidate tient un **jeu gelé de motifs** (tiré une fois à `creer`, graine publique) jamais réappris, et publie dans `etat_vers` (i) le compteur de rappel sur ce jeu, (ii) la liste des motifs gelés.
4. **Mesure** : exécuter la candidate sur p002 ; comparer, à chaque étape et pour les 3 graines, le compteur gelé vs `retention`/`retention_tache_suivie` du runner ; rapporter `cout` pour information.
5. **Verdict** : appliquer le critère de clôture ci-dessous, écrire le résultat en forme marquée (I7), promouvoir ou non selon la règle pareto.

### Contraintes

Quota de développement : **3 soumissions** par session (compteur du forum) ; une seule candidate attendue. Régime **A DÉVELOPPEMENT** : pas de contrat en 10 points, pas de bootstrap, pas de prétention statistique. Le protocole p002 est **inchangé** ; toute tentative de le modifier est hors périmètre. **Critère de clôture, écrit d'avance, NON statistique** : le fil est clos si (i) l'échelon 0 montre que `etat_vers` n'est pas lu, n'est appelé qu'en fin de run, ou n'est pas restituable (→ le seul objet restant est le canal, à déclarer comme pivot explicite) ; ou (ii) le compteur gelé est **constant** sur toutes les étapes et toutes les graines (métrique morte, R291) ; ou (iii) v009 ne diffère de v007 sur aucune métrique publiée hors `cout`. **Cette mission sert la finalité parce qu'elle rend pour la première fois mesurable, à dénominateur constant et sans toucher `eval/`, la conservation d'acquis d'une mémoire associative au fil d'une séquence — exactement l'apprentissage durable qu'AMBITION.md §1 et §7 nomment et que p002, saturé (20 motifs pour 12 emplacements), ne peut structurellement pas montrer.**
