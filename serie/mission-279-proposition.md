# Mission 279 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur un ensemble fixe de 12 essais de la tâche 1 (4 motifs × 3 bruitages, dénominateur écrit), v007 retient-il plus que v002 sur les 3 graines (delta ≥ 1/12), ou le +0.1667 du registre est-il un artefact de quantification ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_prototype('memoire-test')` (référence v002, registre append-only, protocole p002), puis `lire_archives` sur SYNTHESE-TECHNIQUE.md (chapitres 8 et 9). Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour. Attention : la doc PROTOTYPE.md est périmée (« 16 bits, 3 tâches ») — le protocole p002 fait foi (`dim 32, 5 tâches, capacite 12`).

I2. LA MÉTRIQUE EST CONSTRUITE PAR LE BANC, PAS LUE DANS LE RUNNER, ET N'EST PAS `retention_tache_suivie`. Le banc (régime C, contrat en 10 points obligatoire) : (a) crée le prototype via `creer` et l'entraîne via `apprendre` sur les 5 tâches de p002 dans l'ordre du `rejeu_plan`, graines [0,1,2] ; (b) construit un ensemble de test FIXE de **12 essais** de la tâche 1 (4 motifs × 3 bruitages distincts, `bruit_bits=2`), écrit dans `metrics.json` (motifs ET bruitages, pas seulement le score) ; (c) mesure `retention_t1_fixe` = précision sur ces 12 essais, après chaque étape et en final ; (d) publie le dénominateur (12) et le moment de mesure. Aucune lecture de `eval/runner.py` n'est tentée ni supposée. `retention_t1_fixe` est une grandeur NOUVELLE, distincte de `retention_tache_suivie` du runner : aucun résultat de ce banc ne s'écrit `##V<id>#EVALUEE#`.

I3. ÉCHELON 0 AVANT TOUTE MESURE (R290). Avant de mesurer quoi que ce soit, appeler chaque fonction de l'interface canonique (`creer`, `apprendre`, `repondre`, `etat_vers`, `etat_depuis`) sur le code chargé pour v002 **et** pour v007 (`historique/v007/`). Si le code de v007 n'est pas chargeable ou si une fonction manque, la mission documente l'inaccessibilité et applique I6 (clôture NON TESTABLE). Aucune comparaison v002 vs v002 n'est présentée comme un résultat sur v007.

I4. TÉMOIN DE HASARD DÉRIVÉ DU CODE, PAS POSTULÉ. Le banc publie : (i) la forme de sortie de `repondre` lue dans le code exécuté (`voir_code=true`) ; (ii) la probabilité de hasard **calculée** par comptage exhaustif sur les sorties possibles ; (iii) le score d'un prototype **jamais entraîné** (`sans_memoire`), mesuré. Si (iii) s'écarte de (ii) de plus d'un essai sur 12, le banc est déclaré CASSÉ et rien n'est conclu.

I5. CONTRÔLE DE NON-TRIVIALITÉ (R285/R287/R288). Si `retention_t1_fixe(v002)` ≥ 11/12, la tâche est déclarée TROP FACILE : la comparaison v002/v007 est **non concluante par censure au plafond**, et le seul verdict recevable de la branche est « durcir les données (bruit, séparation inter-motifs) avant toute comparaison de politique ». Une comparaison censurée n'est jamais rapportée comme « nulle ».

I6. CRITÈRE DE SORTIE DUR, ÉCRIT D'AVANCE — GRANDEUR JAMAIS PUBLIÉE. `retention_t1_fixe` à dénominateur 12 n'existe dans aucun artefact. Positif : moyenne des 3 graines `v007 − v002 ≥ 1/12`, détail par graine publié, `sans_memoire` conforme à I4, v002 < 11/12 ⇒ la rétention de v007 est établie hors runner et l'axe éviction rouvre sur base attestée. Négatif propre : écart < 1/12 avec variance non nulle et v002 < 11/12 ⇒ le +0.1667 du registre est un artefact de quantification ; axe « éviction sous p002 » **CLOS** avec ce motif. Sortie dure : échec de I3 ou de I4 ⇒ axe **CLOS NON TESTABLE PAR LES AGENTS**, renvoyé à l'opérateur — aucune cinquième mission d'affinage du même fil (anti-entonnoir I2 : 275, 277, 279 sans verdict).

I7. PAS DE MARQUEUR SANS FAIT AU REGISTRE. Un résultat de banc s'écrit `##E<id>#VALID#` ou `##E<id>#INVALID#` (vérifié au registre des bancs) ; un résultat de version s'écrit `##V<id>#EVALUEE#` (vérifié contre versions.json) ; jamais `##H` sans expérience VALID. `cout` est exclu des non-dégradations (sens contradictoire non résolu, ch.8). Le banc ne promeut rien, ne modifie aucun code.py, ne soumet aucune candidate.

### Hors périmètre

Création d'un second prototype ; modification du runner ou tentative de le lire ; changement de capacité, de `dim` ou de `rejeu_plan` ; toute expérience sur les bancs historiques P=17 ; promotion de version (décision d'opérateur) ; toute nouvelle candidate (v008) ; toute politique hybride fréquence+récence.

### Ce que vous avez à faire

1. Lire l'état réel : `lire_prototype('memoire-test')`, `lire_archives` SYNTHESE-TECHNIQUE.md (chapitres 8 et 9), `inventaire_experiences`, `decrire_experience` sur tout banc réutilisé.
2. Échelon 0 (I3) : vérifier sur le code exécuté que l'interface canonique fonctionne pour v002 et pour `historique/v007/` ; documenter tout échec avant toute mesure.
3. Écrire le banc (régime C) avec contrat en 10 points : variable manipulée = version (v002, v007) ; témoin = `sans_memoire` ; métrique = `retention_t1_fixe` sur 12 essais fixes, après chaque étape et en final ; graines [0,1,2] ; publier essais, dénominateur, moment, forme de sortie, hasard calculé.
4. Vérifier I4 et I5 point par point, relire le code exécuté (`voir_code=true`).
5. Appliquer I6 et rendre le verdict : axe éviction ROUVERT sur base attestée, CLOS (artefact de quantification), ou CLOS NON TESTABLE.

### Contraintes

Quota de développement : 3 soumissions maximum pour cette session. Aucune nouvelle hypothèse. Contrat expérimental en 10 points OBLIGATOIRE (régime C) : sans contrat, l'exécution est EXECUTED_UNVALIDATED et n'étaye aucune conclusion. Toute affirmation de résultat s'écrit uniquement sous forme marquée (`##E<id>#VALID#`, `##V<id>#EVALUEE#`) et seulement si le registre la soutient. Ne jamais supposer un paramètre ou une métrique depuis son nom : appeler `decrire_experience` ou lire le code exécuté d'abord. Une métrique identique sur v002 et v007 exige une explication (levier réellement exercé ?), jamais une conclusion automatique.
