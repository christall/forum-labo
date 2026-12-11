# Inventaire consolidé des hypothèses 60-69 (cycle 12) — 19/11/2026

Mission « Fiabiliser l'autonomie scientifique du laboratoire » : le cycle 12
a produit 10 hypothèses (60-69, toutes `proposee`, origine `forum`). Cet
inventaire les consolide **sans rien supprimer** : tous les identifiants,
statuts et l'historique du registre sont préservés — aucune ligne modifiée.
Ce qui est consolidé, c'est la LECTURE du cycle.

## 1. Les deux familles — 2 idées scientifiques, pas 10

| Famille | Hypothèses | Question posée | Référence du cluster |
|---|---|---|---|
| F1 — replay génératif | **60** seule | Le replay offline génératif entre phases augmente-t-il rétention ET acquisition à coût constant ? | 60 |
| F2 — mémoire externe clé-valeur/prototypes | **61-69** (9) | Une mémoire externe clé-valeur améliore-t-elle la rétention des cues anciens APRÈS interférence ? | **65, 68** |

Cohérent avec l'audit (`AUDIT-63-67-CYCLE12-20261118.md`, §3) : « deux idées
scientifiques distinctes, pas dix » ; 61-69 = une seule idée reformulée 9
fois avec une précision méthodologique croissante.

## 2. Classification par hypothèse (taxonomie de la mission)

Chaque hypothèse est classée par ce qu'elle apporte RÉELLEMENT par rapport
à sa famille : nouvelle question / nouvelle explication / variante
d'architecture / modification de protocole / reformulation.

| Id | Famille | Classification | Ce qu'elle apporte (ou répète) |
|---|---|---|---|
| 60 | F1 | nouvelle explication | Seule de sa famille : replay génératif offline exécuté ENTRE les phases. Jamais testée (audit §3). |
| 61 | F2 | nouvelle explication | Formulation famille : mémoire associative externe (table de prototypes, hors ligne, sans rétroprop). Niveau général + prédiction falsifiable (rétention plate vs décroissante en a). Peu de témoins explicites. |
| 62 | F2 | variante d'architecture | Spécifie la table : k=4, interpolation gaussienne, réseau 4→2, bornes de coût (+10 % poids, mémoire doublée), grille a ∈ {0, 0.25, 0.5, 0.75, 1}. Formulation initiale, témoins peu explicites. ⚠️ C'est l'hypothèse dont l'expérience 63 est EXPERIMENT_INVALID — voir piège d'identifiants ci-dessous. |
| 63 | F2 | reformulation (inversion suspecte) | Même table de prototypes mais revendique la rétention des cues **NOUVEAUX** (les 8 autres parlent des cues ANCIENS) + accès lecture seule. L'audit : « probablement une inversion/erreur de formulation, pas une direction distincte ». À ne pas retenir comme question propre. |
| 64 | F2 | variante d'architecture | Introduit la fusion λ (table lue + sortie réseau) et nomme 3 témoins (absence de table, table aléatoire, σ_mem→∞) ; k ∝ nombre de tâches, λ>0. |
| 65 | F2 | modification de protocole — **RÉFÉRENCE** | Protocole complet : réseau 4→2, deux tâches successives (cues 0-1 anciens, 2-3 nouveaux), table k=4 écrite après phase 1, gelée, noyau gaussien σ_mem, fusion λ ; **4 témoins nommés dans la même passe** (λ=0 ; table permutée ; σ_mem=1e6 ; table sur cues nouveaux) ; gain décroissant en a ; critère de réfutation explicite. |
| 66 | F2 | reformulation de 64 | Même mécanisme λ, mêmes témoins implicites, conditions explicites : table = cues anciens (pas aléatoires), gain décroît en a, coût ≤ 3× poids. Quasi-doublon de 64/67 (audit). |
| 67 | F2 | reformulation de 66 | Même revendication que 66 (« de façon significative » au lieu des conditions listées), même borne de coût 3×. Doublon le plus net du cluster (audit : 64/66/67 quasi-doublons entre eux). |
| 68 | F2 | modification de protocole — **RÉFÉRENCE** | Même expérience que 65, réseau 4→2 structure fixe, table séparée des poids, écrite après phase 1, gelée ; **3 témoins** (table permutée ; σ_mem→∞ ; λ=0) ; gain strictement décroissant en a ; réfutation si plat en a ou si un témoin reproduit le gain. |
| 69 | F2 | modification de protocole | Même mécanisme + coût ≤ 3× poids + UN élément réellement nouveau : le gain doit se TRANSFÉRER à une tâche de classification distincte. Extension de revendication, pas un nouveau mécanisme. |

Aucune hypothèse 60-69 n'est une « nouvelle question » : ce sont toutes des
revendications de mécanisme. Les questions du cycle se lisent au niveau des
FAMILLES (tableau §1).

## 3. Synthèse sans redondance (identifiants préservés, rien supprimé)

Ce cycle a posé **2 questions** :
1. **(F1) Le replay génératif offline aide-t-il la rétention ?** — jamais
   testé à ce jour.
2. **(F2) Une mémoire externe clé-valeur améliore-t-elle la rétention après
   interférence ?** — testée deux fois (expériences 63, 67) par du code qui
   ne peut pas répondre à la question (aucune seconde phase perturbatrice ;
   audit §4). La question reste OUVERTE : c'est l'objet de l'Étape D.

Formulations de référence retenues pour F2 : **65 et 68** — les seules qui
nomment des témoins et un critère de falsification explicites (audit §3).

## 4. Piège d'identifiants (cause de la confusion de lecture)

**« 63 » désigne DEUX choses** : l'hypothèse 63 (table de prototypes,
cues nouveaux, inversion suspecte) ET l'expérience 63 (EXPERIMENT_INVALID,
exécutée pour l'hypothèse 62). Les numéros d'hypothèses et d'expériences
sont des espaces d'ids DISTINCTS dans le registre — les citer sans
qualificatif est la source exacte de la fabrication du rapport 012
(« L'expérience 63 montre… »), corrigée par le détecteur de citations
(étape anti-fabrication). Dans toute lecture du cycle 12 : préciser
« hypothèse N » ou « expérience N ».

## 5. Ce que cet inventaire ne fait pas

- Aucune ligne du registre n'est modifiée : statuts, énoncés, historique
  intacts (vérifié : `SELECT` seulement).
- Aucune hypothèse n'est « fusionnée » ni « retirée » : la redondance est
  documentée, pas effacée — le registre reste la trace complète.
- Les statuts `proposee` de 60-69 ne sont pas changés : statuer une
  hypothèse (confirmer/réfuter/retracter) est un acte scientifique du forum
  ou de l'opérateur, pas un acte d'inventaire.
