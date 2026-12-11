# Amendement daté — préenregistrement B v5

**Date : 20 novembre 2026**  
**Statut : amendement opérationnel pour la qualification sur réglage; v5 source conservée sans modification.**  
**Périmètre :** définition vérifiable de la mémoire logique et tâche de transfert. Les bras, le contraste primaire `B_o − B_u`, les seuils et règles de décision de la v5 ne changent pas. Les 24 mondes d’estimation et les lots réservés restent fermés.

La v5 source demeure `PREENREGISTREMENT-B-V5.md`, SHA‑256 `c7d58c91bc982bcea321a92cfe5493d2c3a7c3d293cb2ee25c9453f0dc465b96`. Le présent document précise son interprétation pour la qualification; il ne remplace pas le gel d’origine.

## 1. Mémoire plafonnée

Le plafond de 32 Kio (`32 768` octets) porte sur **l’état logique persistant de l’agent**, au pic de chaque phase. Il ne représente pas le RSS Python. Les nombres float32, uint64 et octets ci-dessous sont une **convention de sérialisation et de comptage**, pas une description fidèle de l’encodage de tous les objets en mémoire. Les historiques et fenêtres utilisent des `array('f')`; les projecteurs, poids et nombreuses variables temporaires sont des listes de `float` Python, donc leur représentation réelle n’est pas float32.

### Schéma canonique reprenable

Tous les nombres flottants persistants sont comptés sur 4 octets; identifiants, temps, échéances et références sur 8 octets. Le manifeste contient les paramètres fixes, la version du code et les graines initiales; le checkpoint d’un état en cours conserve les valeurs ci-dessous. Les références aux mêmes expériences ne dupliquent pas leur contenu.

| Catégorie | Règle canonique |
|---|---:|
| Projecteur courant | `dimension × rang × 4`; compté une fois. `R`, qui lit l’historique complet, n’en possède pas. |
| Tête courante | `nombre_de_poids × 4`. |
| Record unique | Historique brut de 54 float32 (216 o); quatre scalaires float32 (16 o); quatre champs uint64 `idx, emit, due, block_k` (32 o); deux prédictions de copie float32 (8 o); sept indicateurs d’état à un octet. Total de base : **279 o**. `None` est représenté par un indicateur et un emplacement numérique réservé. |
| Code auxiliaire dans un record | 9 float32, soit 36 o, si présent; compté une seule fois avec le record. |
| Références de collections | 8 o par entrée de tampon, cache auxiliaire ou file de retours en attente. Un record partagé entre collections est stocké une fois et conserve une référence par collection. La clé d’attente est l’identifiant du record et n’est pas dupliquée. |
| Fenêtre d’observations | `nombre de scalaires × 4`, au plus `9 × 6 × 4 = 216 o`. |
| Générateurs pseudoaléatoires du modèle | Pour chacun des deux PCG64 : état 128 bits (16 o), incrément 128 bits (16 o), indicateur de cache gaussien (1 o) et valeur de cache float32 (4 o), soit 37 o chacun. Les graines de départ figurent dans le manifeste. |
| Métadonnées de reprise | Cinq uint64 : `seen_eligible`, versions des projecteurs principal et auxiliaire, prochain bloc, compteur d’opérations; quatre octets de mode/stratégie/gel/arrêt. |
| Bloc actif | `k,t,a` (3 uint64), référence de `P` (8 o; `P` alias du projecteur courant), `n` (uint64), deux pertes float32, quatre octets de contrôle; identifiants consommés effectivement présents (8 o chacun); `Pc` compté une fois si présent; poids de chaque copie de tête (9 float32 par copie présente). |

Les journaux de prédictions, de retours et de blocs sont des artefacts d’audit non lus par la politique et sont exclus de l’état logique plafonné. Les cibles futures, graines de vérité et données d’évaluation restent côté évaluateur. Le compteur enregistre les catégories, la phase et le total, et l’audit vérifie que les catégories somment au total exporté.

### Espaces temporaires et mémoire réelle

Les espaces temporaires sont rapportés séparément et **ne sont pas ajoutés au plafond de mémoire persistante**, conformément au terme « persistante » de la v5. Ils sont suivis par phase sous une estimation canonique reproductible : pour les propositions ordinaires `216 n + 1 672` octets; pour `B_c`, `8 n² + 2 912` octets; pour un pas normal d’entraînement `3×54×4 + 55×4 + 256`; pour un pas de transfert `4×54×4 + 55×4 + 256`. Ce sont des estimations logiques de workspace, pas des mesures d’allocations Python.

Le processus publie en plus son `ru_maxrss` à titre descriptif, évaluateur et journaux compris. Cette valeur n’est ni par bras ni directement comparable au plafond logique de l’agent.

## 2. Tâche de transfert

Le transfert secondaire utilise, pour chaque monde, quatre **nouveaux coefficients** gaussiens normalisés dans les quatre directions F1 du même monde. Le mélange orthogonal du monde est conservé. Les observations, le bruit de cible et les délais sont neufs; chaque flux est partagé et apparié entre les bras du monde. Les graines sont dérivées de SHA‑256 avec le lot, l’identifiant du monde et un nom de composant distinct (`transfert`, `transfert-observations`, `transfert-bruit`, `transfert-delais`). Aucun chemin de graine de l’agent ou des diagnostics ne code le lot `reglage` en dur; le lot de réglage le passe explicitement.

Les bras compacts héritent uniquement d’une copie du projecteur actuellement installé `P` (nommé `U` dans le code). Leurs poids de tête, tampon, records, cache auxiliaire, fenêtre, bloc et générateurs d’entraînement antérieurs sont libérés; la tête neuve est nulle, l’historique est reconstruit depuis huit observations de contexte puis la neuvième observation, et la file d’apprentissage ne contient que les historiques bruts des retours non encore échus. Une cible n’entre dans l’état de l’apprenant qu’à son échéance. Les 128 prédictions sont émises avant traitement des retours échus de cette émission; les retours au-delà sont censurés. Les paramètres de tâche et générateurs d’environnement sont évaluateur, pas hérités par l’agent.

`R` est la référence pleine-histoire : il n’hérite d’aucun projecteur et entraîne une tête neuve sur l’historique complet. Son rôle de référence est distinct du transfert « P seul » des bras compacts.

Le compteur de mémoire maximale est mis à jour pendant ces 128 émissions. Il compte le projecteur transmis, la tête neuve, la fenêtre, les historiques en attente et les métadonnées de reprise; l’état d’apprentissage antérieur a été retiré. Le sous-plafond de 2 M d’opérations de transfert demeure inclus dans les 100 M par bras et monde de la v5.

## 3. Qualification et décision

La qualification rejoue les huit mondes de réglage et compare les émissions, retours, décisions de blocs et scores préquentiels à l’archive pré-amendement. Le changement de graines de transfert est intentionnel : les flux de transfert deviennent séparés par lot; les scores de transfert peuvent donc différer pour cette seule raison. Les trajectoires et scores de la phase d’apprentissage principale doivent rester identiques. L’audit vérifie les fichiers détaillés de mémoire par catégorie et phase, les 128 émissions et les graines par lot/monde, en plus des plafonds.

Aucun résultat de réglage ne modifie les bras, le contraste ou les règles de décision. Toute limite de mémoire qui imposerait une modification d’un bras entraîne une consignation préalable et l’arrêt de qualification de ce bras; elle ne justifie pas un ajustement silencieux. L’ouverture des 24 mondes est une décision distincte après revue des résultats de cette qualification.
