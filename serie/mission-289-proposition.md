# Mission 289 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (289)

### Question exacte

> Attribuer statiquement chaque signature de v009, v011 et v012 (dont `acquisition` exactement inchangée) à une ligne de code nommée, après verdict explicite sur la position de mesure de `rts` et l'identité du runner v007↔v012 — et dire si la couche modifie la sortie de `repondre` quand la table répond déjà.

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_prototype('memoire-test')` (registre `versions.json`, référence v007, protocole p002 en entier) et `lire_archives` sur SYNTHESE-TECHNIQUE.md et SYNTHESE-BANALISEE.md. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour. Faits opposables à reprendre : v009 (acq +0.0000, retention +0.0000, rts −0.1429, gen +0.0000), v011 (−1.0000 ×4), v012 (acq +0.0000, retention −1.0000, rts −1.0000, gen +0.0000) ; p002 = `n_taches:5`, `motifs_par_tache:4`, `capacite:12`, `bruit_bits:2`, `rejeu_plan:[[2,1],[3,1]]`, seeds [0,1,2], `hash_runner:"d9a3dc34c264f576"`.

I2. VERDICT DE CONSTRUCTIVITÉ DU SEGMENT ÉCOULÉ : **DÉRIVE** (instrumentale et de non-conclusion répétée) — preuves : v009–v012 `evaluee` sans aucun delta au-delà du seuil 0.02 dans le bon sens sur `retention`/`retention_tache_suivie`, aucune expérience du registre créée, `historique/v012/code.py` non lu, hash non recalculé, mission 287 close en P1 NON_CONCLUANTE après 17 NON_CONCLUANTE cumulées. La présente mission **corrige le cap par la lecture attributive** : elle ne produit **aucune** version candidate.

I3. ÉTUDE PRÉALABLE ET ANTÉRIORITÉ, OBLIGATOIRES AVANT TOUTE CONCLUSION : (1) lire au moins une source à `lu=true` et en résumer le contenu en une phrase ; (2) `chercher_web` + `proposer_ressource` sur la question testée (« ajouter un composant paramétrique à une mémoire associative saturée change-t-il l'acquisition ? ») ; pistes à examiner en priorité, [URL_OK] seulement à ce jour : https://arxiv.org/html/2303.11934v1 (SDM continual learner) et https://ojs.aaai.org/index.php/AAAI/article/view/39960/43921 (SDMLP). (3) Écrire le verdict d'antériorité au statut exact : « famille publiée, signe établi (DualNet, Semi-parametric Memory Consolidation, PAMT — [CLAIM_SUPPORTE] mission 286) ; régime saturation+ajout de couche : NON TROUVÉ, recherche déclarée suffisante/insuffisante ». Interdiction d'écrire « non couvert » comme fait.

I4. CONTRÔLES NOMMÉS, chacun rendu avec sa ligne de code citée : (a) `etat_vers` contient `W`/`b` sous clés distinctes et `etat_depuis` les relit ; (b) forme de sortie de `repondre` vs cible au point de décision (le `vstack` de v010 prouve que ce point a cassé) ; (c) ratio qualitatif — nombre d'appels de mise à jour de `W`/`b` par appel de `apprendre`, comparé à la taille de la liste `exemples` reçue (égal / inférieur / nul). **Aucun nombre magique, aucun dénominateur non attesté (R295)** ; (d) intégrité : fonction de hachage et troncage déclarés, `hash_runner` du protocole comme étalon de la convention du labo ; (e) position de mesure de `retention_tache_suivie` dans le cycle étape/rejeu, et identité du `hash_runner` entre v007 et v012 — **verdict explicite rendu AVANT toute attribution ; si le runner a changé, aucun delta inter-versions n'est comparable et la mission s'arrête là** ; (f) la couche modifie-t-elle la sortie de `repondre` sur un exemple où la table répond déjà (chemin de décision où la sortie couche remplace la sortie table) — piste privilégiée pour expliquer `acquisition` à +0.0000 exactement.

I5. ATTRIBUTION PAR SIGNATURE. Chaque signature reçoit une ligne nommée, **y compris une cause hors de la liste (a)-(f)**. v011 (−1.0000 ×4) n'est **pas** attribuée à la même ligne que v009/v012 sans preuve de code explicite. Une signature non attribuée est déclarée telle — jamais forcée sur un candidat.

I6. ISSUE DURE ET VOIE DE REPLI. Si `historique/<v>/code.py` n'est pas atteignable par un **chemin nommé**, écrire « NON TESTABLE — accès au code absent », ne consommer aucune soumission, et écrire la voie de repli (demande de publication des trois fichiers, ou version de contrôle instrumentée publiant ses invariants) **pour une mission ultérieure**. Ne pas improviser d'accès.

I7. PÉRIMÈTRE : régime **B** (exploration), **quota de développement 0**, **aucune** soumission de candidate, **aucune** expérience au registre, **aucune** nouvelle hypothèse. Aucune conclusion scientifique qualifiée n'est tirée ; un résultat exploratoire n'est jamais présenté comme preuve.

I8. FORMAT DES RÉSULTATS : toute affirmation sur une hypothèse ou une expérience s'écrit sous forme marquée (`##H<id>#CONFIRMEE#`, `##E<id>#VALID#`, `##V<id>#EVALUEE#`) — et seulement si le fait est au registre ; v009/v011/v012 relèvent de `versions.json`, pas d'une expérience. Dans les exemples, `<id>` reste littéral.

### Hors périmètre

Soumission de version candidate ; exécution d'expérience ; modification de `code.py` ; re-mesure du dénominateur de `rts` ou de la formule de rétention (fil instrumentation clos) ; ré-ouverture du débat sur la borne `≤`/`<` de la distance de Hamming (retiré, table saturée) ; toute intégration d'implémentation externe sans licence/dépendances vérifiées ; dépense externe.

### Ce que vous avez à faire

1. Lire les sources vivantes (I1) et rendre le verdict de constructivité (I2) tel quel.
2. Faire l'étude préalable et le novelty-check avec verdict écrit (I3).
3. Déterminer, par chemin nommé, l'accès à `historique/<v>/code.py` pour v009, v011, v012 ; sinon issue dure (I6).
4. Rendre (e) **avant** toute attribution : position de la mesure de `rts` et identité du runner.
5. Rendre (a)-(d) et (f), chacun avec la ligne de code citée.
6. Attribuer chaque signature à une ligne nommée, hors liste autorisée (I5).
7. Écrire la proposition 290 : soit la correction à appliquer (si une ligne fautive est identifiée), soit la version de contrôle instrumentée (si le défaut est dans la mesure), soit la clôture du fil avec son motif.

### Contraintes

- Quota de développement : **0** pour cette session de décision ; aucune candidate, aucune expérience, aucune nouvelle hypothèse.
- Rapport final contenant le livrable complet et fermé, avec la décision P1 au format exact.
- Le pilote ne peut pas modifier les bancs certifiés ; il lit, il cite, il attribue.
- Toute affirmation de résultat suit le format marqué (I8) ; une affirmation non marquée n'est pas opposable.
