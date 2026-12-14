# Mission 302 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (302)

### Question exacte

> À budget d'octets apparié et balayé (256 o / 1 Ko / 8 Ko), comment le désavantage relatif d'une table d'exemplaires plafonnée par le budget varie-t-il face à un réseau à paramètres partagés, sur acquisition, rétention et généralisation sous bruit, à graines et protocole p002 fixes ?

### Invariants

I1. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE HYPOTHÈSE. (1) Lire au moins une [SOURCE_LUE] et la résumer en une phrase : le protocole Equal-Byte (https://www.mdpi.com/2504-4990/8/7/212), qui tient le total d'octets stockés constant entre concurrents à chaque budget testé. (2) `chercher_web` + `proposer_ressource` sur la QUESTION TESTÉE (« comparaison exemplaires vs réseau appariée en octets, balayée en budget ») et écrire le verdict : instrument [CLAIM_SUPPORTE] (fiche f1797165737-74f37b, MDPI lu) ; application à deux familles structurellement différentes [OUVERT] — aucune source lue ne la réalise. (3) N'exécuter que sur l'aspect non établi : la FORME de la courbe de désavantage relatif en budget, pas l'existence d'un compromis capacité/rétention. Si l'étape (2) établit que ce balayage existe déjà, la mission documente et s'arrête sans expérience.

I2. UN SEUL FACTEUR MANIPULÉ : le budget d'octets, à trois valeurs REMPLIES (256 o / 1 Ko / 8 Ko). Tout le reste est contrôlé : `dim`=32, `n_taches`=5, `motifs_par_tache`=4, `pas_par_tache`=3, `bruit_bits`=2, `rejeu_plan` [[2,1],[3,1]], seeds [0,1,2]. Conversion déclarée et fixée : **4 octets par item de table** (`dim`=32 bits = 4 o) et **4 octets par paramètre float32**. Aucune autre unité n'est employée. La borne 0.138·N (Hopfield-Hebb) est [HYPOTHESE] et ne fonde aucun budget.

I3. LA CAPACITÉ DE LA TABLE EST DÉRIVÉE DU BUDGET, ET ATTESTÉE. Le code de la candidate doit calculer `capacite_effective = budget_octets // 4` et ÉCRIRE cette valeur dans metrics.json pour chaque budget. Une exécution qui publie `capacite`=12 constant sur les trois budgets est INVALIDE (contrôle (1) : la courbe serait muette par construction). La constante p002 `capacite`=12 n'est PAS utilisée comme capacité de la table.

I4. POINT PORTEUR PRÉ-DÉCLARÉ ET VERDICT SUR LA FORME. Le point porteur est **1 Ko** (médian), fixé avant le tir. La conclusion porte sur la **forme** de la courbe entre les trois budgets — monotonie ou croisement — selon un critère écrit d'avance : *croisement* = le signe du désavantage relatif (table − réseau) change entre deux budgets adjacents pour une même métrique et une même graine. Un **non-croisement dans la plage testée est un résultat** (« pas de croisement dans 256 o–8 Ko »), pas un échec.

I5. MÉTRIQUES PUBLIÉES PAR BUDGET, SANS PORTEUR A PRIORI. Pour chaque budget et chaque graine : `acquisition_etape_k`, `retention`, `generalisation`, `cout`, `capacite_effective`, et les octets réellement occupés par chaque bras. Aucune métrique n'est désignée porteuse a priori : `acquisition` et `generalisation` passent par le même `repondre`, donc la saturation d'items les frappe ensemble — le croisement est constaté sur les métriques publiées, jamais présumé sur une.

I6. PRÉDICTIONS FALSIFIABLES, DANS LES DEUX SENS. (a) Si à 1 Ko la table (256 items pour 20 motifs) égale le réseau sur les trois métriques à toutes les graines, alors le désavantage relatif est nul à ce budget — résultat, pas échec. (b) Si `generalisation` de la table égale celle du réseau à tous les budgets, la tolérance au bruit n'est pas un avantage d'architecture à cette échelle (elle est triviale sur motifs bien séparés — limites de PROTOYPE.md). (c) À 8 Ko, le réseau a 2048 paramètres pour 60 paires d'entraînement (5×4×3) : si sa `generalisation` BAISSE sous celle de 1 Ko, c'est un résultat de capacité (surapprentissage), à rapporter comme tel et intégré au critère de croisement.

I7. TÉMOINS ET VALIDITÉ. Témoin mécanique : le bras réseau à budget 8 Ko doit reproduire, à graine et configuration égales, les métriques de v007 sous p002 (tolérance `seuil_rel` 0.02) ; un écart non expliqué classe l'exécution INVALIDE. Le témoin v007 est **conditionnel** : si le registre ne permet pas de relire v007 par graine (R267), la mission le déclare et publie le témoin comme non exécuté, sans conclure sur la validité par ce canal. Critère de validité global : phases attestées via `_labo`, `capacite_effective` écrite par budget, trois graines par budget, aucune métrique hors bornes (précision ∉ [0,1] ou MSE ≫ 1 sur cible binaire = erreur d'unité, pas un résultat).

### Hors périmètre
Créer un second prototype ; modifier p002 ; affiner une politique d'éviction ; toute conclusion sur une hypothèse déjà tranchée sans nouvel aspect non établi.

### Ce que vous avez à faire
1. Exécuter I1 (lecture + recherche + verdict écrit) avant toute hypothèse.
2. Écrire le contrat en 10 points et le passer dans `soumettre_developpement`, avec `--budget_octets` lu réellement en argparse (3 valeurs) et `capacite_effective` écrite dans metrics.json.
3. Publier la courbe par budget et par graine, puis rendre le verdict sur la forme (I4).
4. Consigner au registre et mettre à jour la synthèse technique.

### Contraintes
Quota de développement : la valeur réelle de la session (consulter `verifier_fait_interface(quota_soumissions)` avant de soumettre). Aucune conclusion sans `[EXPÉRIENCE VALIDÉE]`. Les résultats s'écrivent uniquement sous forme marquée. Ne pas re-mesurer un contraste déjà tranché : la seule chose testée ici est la forme de la courbe en budget.
