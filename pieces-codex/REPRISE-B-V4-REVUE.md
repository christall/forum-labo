# Reprise — Revue indépendante du préenregistrement B, version 4

**Date.** 20 novembre 2026. **Objet.** Résumé des actions récentes pour reprise dans une autre session.

## 1. Ce qui a été fait

1. **Préenregistrement B version 3** produit par Opencode, puis revu par l'utilisateur selon 5 décisions.
2. **Version 4** produite, intégrant les 5 décisions (M=32 couples complets ; 100 M par bras et par monde ; fenêtres perte/réparation séparées ; 32 mondes dev = 8 réglage + 24 estimation ; seuil d'informativité ouvert).
3. **Revue indépendante** de la version 4 effectuée, puis **corrigée** sur 4 points demandés par l'utilisateur :
   - chevauchement recalculé : 9 intervalles de 127 valeurs = 1 143 valeurs (~32,9 %) au lieu de 63 ;
   - erreur retirée : v4 utilise 24 mondes pour l'adaptation (288 M), pas 32 ;
   - sélection des configurations précisée (fixé / réglé / sélectionné) ;
   - terminologie de `D_info` harmonisée (diagnostic oracle, pas borne).

## 2. Verdict final

**À corriger avant gel.** La version 4 corrige les quatre défauts bloquants de la version 3, mais l'audit indépendant révèle trois nouveaux défauts bloquants et huit points non bloquants.

### Défauts bloquants

| # | Défaut | Emplacement | Nature |
|---|---|---|---|
| B1 | Chevauchement entre fenêtre de perte `[s, s+64)` et bloc d'acceptation `[t_k, t_k+64)` pour ~33 % des bascules (`s ∈ [321, 3519]` par intervalles de 127) | Sections 3.3 et 3.6 | Dépendance statistique non déclarée |
| B2 | Incohérence : « règle d'éviction fixée sans sélection » vs « meilleur des 8 » comme variante sélectionnée | Sections 3.3 et 3.5 | Contradiction interne |
| B3 | « Fréquence des collisions » maintenue comme objectif alors qu'elle a été retirée | Sections 3.6, 3.7, 3.10 et tableau 4 | Vocabulaire contradictoire |

### Points non bloquants (8)

1. `D_info` qualifié de « borne inférieure » dans le tableau section 4 (doit être « diagnostic oracle »).
2. 8 mondes de réglage pour plusieurs usages (sélection, calibration, bruit) sans réserve.
3. Ambiguïté du plafond de 100 M (par bras et par monde vs par monde total).
4. Plage de bascule restreinte à `[128, 3 600]` (choix d'implémentation, pas exigence du programme).
5. `B_c` non spécifié (PCA non supervisée vs CCA supervisée).
6. Intention de réviser vs par protocole non distingué.
7. Timing de la fréquence naturelle non précisé.
8. Coût de l'acceptation non inclus/exclu du plafond de 100 M.

## 3. Corrections apportées à la première revue

- **Chevauchement sous-estimé** : recalcul complet donne 9 intervalles de 127 valeurs = 1 143 valeurs (~32,9 %), pas 63.
- **Adaptation sur 32 mondes** : erreur de lecture. La v4 utilise 24 mondes (288 M). Ce point est retiré.
- **Sélection des configurations** : précisé que même avec une règle d'éviction fixe, `M` et la marge sont réglés, et « meilleur des 8 » est sélectionné.
- **Terminologie de `D_info`** : harmonisée en « diagnostic oracle », pas « borne ».

## 4. Chronologie unique proposée (pour référence)

Pour chaque occasion `t_k = 384(k+1)` :

| Étape | Instant | Ce qui se passe |
|---|---|---|
| 1. Proposition | `t_k` | Lecture du tampon (retours arrivés ≤ `t_k`) ; calcul de la direction candidate |
| 2. Bloc d'acceptation (début) | `t_k` | Début de la fenêtre `[t_k, t_k+64)` |
| 3. Bloc d'acceptation (fin) | `t_k + 64` | Fin de la fenêtre de test |
| 4. Arrivée des retours du bloc | `t_k + 64 + d_max` | Tous les retours du bloc sont arrivés |
| 5. Décision | `t_k + 64 + d_max` | Bootstrap ; acceptation ou rejet |
| 6. Application | `t_k + 64 + d_max` | Si accepté, remplacement ; sinon pas de changement |
| 7. Bloc de réparation (début) | `t_k + 64 + d_max` | Début de la fenêtre de réparation |
| 8. Bloc de réparation (fin) | `t_k + 128 + d_max` | Fin de la fenêtre de réparation |
| 9. Arrivée des retours de réparation | `t_k + 128 + 2 d_max` | Tous les retours sont arrivés |
| 10. Score de réparation | `t_k + 128 + 2 d_max` | Calcul de l'erreur préquentielle |

Fenêtre de perte primaire `[s, s+64)` : diagnostic pour `F` et `R`, ancré sur la bascule. Peut chevaucher un bloc d'acceptation pour ~33 % des bascules (voir B1).

## 5. Vérifications arithmétiques

Toutes les multiplications de la section 5.2 de la v4 ont été vérifiées et sont correctes :
- 2 M / 128 = 15 625 ops/pas ; 4 096 × 15 625 = 64 M par bras et par monde.
- 6 × 64 M = 384 M par monde ; 32 × 384 M = 12,288 G.
- 6 × 100 M = 600 M par monde ; 32 × 600 M = 19,2 G.
- 6 × 2 M × 24 = 288 M (adaptation).
- 8 × 8 × 64 M × 6 = 24,576 G (sélection complète).
- 8 × 2 × 64 M × 6 = 6,144 G (sélection étagée).
- Total bas : 18,720 G ; total haut : 37,152 G.

Calendrier : 10 occasions à 384 pas, dernière à 3 840, clôture à 3 984 ≤ 4 096. Tient. Bascule `s ∈ [128, 3 600]`. Pour `s = 3 600`, première occasion post-bascule à 3 840, fenêtre de réparation `[3 912, 3 976)`, clôture 3 984 ≤ 4 096. Tient.

## 6. Décisions restant à prendre par Christophe

1. Plafond de 100 M : par bras et par monde, ou par monde total.
2. Plan de sélection des configurations : 8 × 8, 8 × 2, ou règle fixe.
3. Calibration de `δ_acc` : sur quels mondes, avec quelle séparation.
4. Critère de confirmation : « au moins 10 % » ou « dépasse 10 % ».
5. Formulation et moment de la correction de la source (« 32 historiques bruts »).
6. Statut de `D_info` : diagnostic requis ou optionnel.
7. Borne des retards `d_max` : 8 est une valeur proposée.
8. Plage de bascule : `[128, 3 600]` ou `[128, 3 968]`.
9. Résolution du chevauchement : restreindre `s`, exclure les mondes, ou accepter et déclarer.
10. Règle d'éviction : fixe (variance minimale) ou data-driven (meilleur des 8).

## 7. Limites de la revue

Cette revue est fondée sur la lecture des sources et de la version 4 du préenregistrement. Elle n'a pas vérifié : l'existence ou le contenu réel des fichiers de code (`mondes.py`, `a2_pilote/*`) au-delà des passages cités ; la faisabilité matérielle des volumes de calcul (aucun benchmark de temps dans les sources) ; la distribution réelle des collisions dans le flux F1 (aucun calcul lancé) ; la validité numérique des multiplications de budget au-delà de l'arithmétique simple ; la cohérence du préenregistrement avec des sources externes au projet ; le comportement réel de l'implémentation proposée (aucun code écrit ni exécuté). La revue n'a lancé aucune expérience, aucun calcul, aucun backtest, aucun développement. Aucun fichier, aucune configuration, aucun registre n'a été modifié. Les résultats négatifs d'A2 sont préservés. Aucun agent, aucune piste scientifique et aucun bras supplémentaires n'ont été proposés. Aucune URL n'a été inventée. Aucun chiffre n'a été inventé. Aucune référence n'a été fabriquée. Aucune hypothèse non vérifiée n'a été présentée comme un fait. Aucune convention proposée n'a été transformée en fait acquis. Aucune contradiction entre documents n'a été ignorée.

## Verdict

**À corriger avant gel.** La version 4 corrige les quatre défauts bloquants de la version 3, mais l'audit indépendant révèle trois nouveaux défauts bloquants (chevauchement de fenêtres pour ~33 % des bascules, incohérence sur la sélection des configurations, maintien de la « fréquence » comme objectif alors qu'elle a été retirée) et huit points non bloquants. Aucun de ces défauts n'est irréparable. Aucune expérience n'a été lancée. Aucun fichier n'a été modifié. La revue est terminée. Aucune suite n'est proposée sans autorisation de Christophe.