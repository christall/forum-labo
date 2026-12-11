# Mission 255 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (255)

### Question exacte

> Un état appris du prototype memoire-test, sérialisé par etat_vers puis reconstruit par etat_depuis, produit-il des sorties identiques à l'état d'origine sur les motifs mémorisés, et la rétention mesurée sur l'état restauré égale-t-elle celle d'avant sérialisation ?

(Question : 254 caractères — sous la borne de 400, comptée.)

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_prototype("memoire-test")` (registre des versions, protocole, documentation de l'interface canonique), `inventaire_experiences`, et les deux synthèses vivantes. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. NOVELTY-CHECK : STATUT EXACT, SANS EMPHASE. Le novelty-check du **mécanisme** est atteint (deux sources lues : le format binaire préserve dtype et shape, les formats texte non ; la performance dépend du moment de l'évaluation en apprentissage perpétuel). La **question de fond** — une mémoire associative bruitée survit-elle à la restauration — n'est tranchée par **aucune** source lue : la mission le déclare et ne s'en prévaut pas.

I3. CONTRÔLE DE PREMIER PAS AVANT TOUTE CONCLUSION. Établir et publier : (a) `etat_vers`/`etat_depuis` sont-ils exerçables depuis le canal d'exécution ? (b) le format exact de la sortie de `repondre` (type, forme, domaine). Si (a) échoue, publier le fait comme **résultat négatif à part entière** (précédent 247 : « un chemin de répertoire n'est pas un point d'entrée ») et, si un repli est utilisé, sérialiser par un format neutre du banc en **nommant dans le titre du résultat** que la conclusion porte sur le banc, pas sur le prototype.

I4. DEUX MESURES SÉPARÉES, JAMAIS CONFONDUES. (i) `etat_relu_identique` : égalité exacte des tableaux relus avec l'état d'origine. (ii) `n_desaccords_reprise` : nombre de couples (motif, position) dont la sortie de `repondre` diffère après restauration, borné [0, n_couples]. La métrique de validité `dtype_relu_identique` (booléen par clé) est publiée ; `n_desaccords_reprise` n'est **interprétée** que si elle vaut vrai — sinon un désaccord peut être un artefact de conversion de dtype.

I5. TÉMOINS INTERNES, JAMAIS EXTERNES. Aucune comparaison aux baselines `mlp/`, `rejeu/`, `kv_table/` (247). (T1) reprise sans altération → 0 désaccord attendu. (T2) corruption volontaire d'un champ **effectivement lu par `repondre`**, champ nommé et publié → désaccords > 0 attendus ; si 0, publier que la mesure est inerte **ou** que le champ choisi ne participait pas à la décision — les deux cas sont distingués, pas confondus.

I6. MOMENT EXACT DE LA RÉTENTION. `retention_apres_reprise_pos<k>` = précision sur les motifs de la position k, mesurée **sur l'état restauré, immédiatement après `etat_depuis`, avant tout nouvel `apprendre`**, bornée [0,1] (une valeur hors bornes est un signal d'alarme, pas un résultat). Toute mesure prise après un apprentissage postérieur porte un autre nom et n'entre pas dans la conclusion sur la reprise (précédent 343).

I7. MÉTRIQUES ATTESTÉES ET ÉCRITES. Toute métrique déclarée au contrat doit apparaître dans metrics.json (motif d'invalidité de 345, 346, 347, 349).

I8. GRILLE DÉCLARÉE AVANT EXÉCUTION. Le banc boucle lui-même sur sa grille ; exécution principale sans argument, chaque paramètre argparse avec un default. Nombre de graines et grille déclarés au contrat avant exécution ; p001 déclare `seeds [0,1,2]`, toute extension est déclarée, pas héritée.

I9. UNE CONCLUSION PAR MÉCANISME, PÉRIMÈTRE NOMMÉ. Un désaccord nul n'établit pas une préservation qualitative de la mémoire ; un désaccord non nul n'établit pas que le prototype est mauvais. Chaque affirmation nomme l'état, la position et le moment mesurés.

I10. RÉGIME B (EXPLORATION) DÉCLARÉ. Mesures reproductibles, sans contrat de qualification ; aucun résultat présenté comme preuve qualifiée.

### Hors périmètre

Projection aléatoire, dimension, recouvrement (fil fermé par le novelty-check). Nouvelle architecture ou nouveau prototype. Exécution des baselines. Toute promotion de version. L'unité d'échangeabilité (hors sujet pour une égalité exacte).

### Ce que vous avez à faire

1. Lire `lire_prototype("memoire-test")` et les synthèses vivantes ; rapporter l'état réel (registre, protocole, référence courante).
2. Exécuter le contrôle de premier pas (I3) et publier son résultat avant toute mesure.
3. Concevoir et soumettre un banc (régime B) qui : crée un état par `apprendre` sur les 3 tâches de p001, mesure la rétention d'avant sérialisation, sérialise par `etat_vers`, reconstruit par `etat_depuis`, mesure la rétention sur l'état restauré **avant tout nouvel apprentissage**, compare les sorties de `repondre` motif par motif, publie `etat_relu_identique`, `dtype_relu_identique`, `n_desaccords_reprise`, et exécute T1 et T2 (champ corrompu nommé).
4. Vérifier à la relecture que chaque métrique attestée est présente dans metrics.json (I7) et que chaque mesure est prise au moment déclaré (I6).
5. Publier le résultat avec son statut de régime B et clore explicitement : reprise identique, partielle, ou non exerçable (résultat négatif nommé).

### Contraintes

Quota de développement : 2 soumissions maximum, dont au plus 1 correction technique documentée (cause / correction / trace). Aucune nouvelle hypothèse exigée : si le registre n'en porte pas, rattacher l'essai à l'hypothèse existante désignée par la mission et passer à l'action. Toute affirmation de résultat s'écrit sous forme marquée (`##H<id>#CONFIRMEE#`, `##H<id>#REFUTEE#`, `##E<id>#VALID#`, `##E<id>#INVALID#`) ; un marqueur sans preuve au registre est rejeté. Une valeur dont l'ordre de grandeur surprend est signalée comme suspecte, jamais citée comme acquise.

Cette mission sert la finalité parce qu'une IA apprenante durable doit d'abord survivre à sa propre sauvegarde : la reprise d'état est la capacité la plus élémentaire de la durabilité, elle est falsifiable par égalité exacte, et aucune expérience du registre ne l'a jamais exercée.
