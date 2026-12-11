# Mission 147 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (147)

**MODÈLE CANONIQUE DE LA MISSION**

**Question exacte** : Sur le banc tanh 6→2 (tâche A puis B), à budget d'état apparié et déclaré a priori, une pénalité quadratique pondérée par une importance calculée sur la trajectoire de la phase 1 (type SI) réduit-elle l'oubli de A autant que le rejeu contingent à budget apparié — et l'effet dépend-il de l'appariement importance↔poids (contrôle : importance permutée) ?

**Invariants**
- **I1. Budget apparié, compté et émis** (`n_scalaires_etat__<bras>`) : s'applique UNIQUEMENT aux bras porteurs de la comparaison (`importance`, `importance_permutee`, `rejeu_apparie`) ; tout déséquilibre entre eux ⇒ INVALIDE_METHODOLOGIQUEMENT. Les bras `rejeu_etalon`, `no_replay`, `gele` sont déclarés hors appariement au contrat.
- **I1bis. Règle de comptage chiffrée au contrat AVANT exécution** : poids du modèle + scalaires d'état du bras ; un motif de rejeu compte pour sa dimension complète. Le chiffre est écrit dans le contrat, jamais déduit après coup.
- **I1ter. Deux bras de rejeu** : `rejeu_etalon` (configuration de 228 telle quelle, étalonnage seul, hors appariement) et `rejeu_apparie` (budget I1, porteur de la comparaison). Aucun bras ne cumule les deux rôles.
- **I2. Moment de mesure** : importance écrite à la fin de la phase 1 (`importance_w1_phase1__<bras>`), aucune écriture après une mise à jour de phase 2 ; `old_mse` mesuré après la phase 2 uniquement ; vérifié dans le code exécuté (_candidat.py), pas dans le script de banc.
- **I3. Étalonnage sur `rejeu_etalon`** : reproduit le sens de 228 (bat `no_replay`) ; sinon INVALIDE_METHODOLOGIQUEMENT.
- **I4. Mécanisme et nécessité** : pénalité quadratique pondérée (Zenke 2017), pas de gel top-k ; `importance_permutee` = mêmes valeurs, appariement poids↔importance cassé, somme des importances préservée ; écart non détecté à la résolution employée publié comme tel (R172).
- **I5. ≥ 8 graines**, init tirée par graine (R117/120), TOST à SESOI déclarés a priori, unité = graine.
- **I6. Clôture** : tout verdict clôt le fil, y compris NON CONCLUANT et INVALIDE_METHODOLOGIQUEMENT ; plan B = consolidation des EXPERIMENT_VALID du fond (272, 228, 212/217), jamais un affinage.
- **I7. Deux conclusions séparées** : (a) protection — `importance` bat `no_replay` au-delà du SESOI, sinon RÉFUTÉE sur la protection ; (b) équivalence — TOST `importance` vs `rejeu_apparie`, verdict propre ; protection validée + équivalence indécise = NON_CONCLUANTE sur l'équivalence seule.

**Hors périmètre** : instrumentation du laboratoire ; loi de dose/collapse ; dépenses externes.

**Ce que vous avez à faire** : 1) lire synthèses vivantes + inventaire ; 2) contrat en 10 points — bras ≥ 6 (`importance`, `importance_permutee`, `rejeu_apparie`, `rejeu_etalon`, `no_replay`, `gele` ; `gele` = plafond de référence non porteur d'hypothèse ; comptage I1bis chiffré ; métriques écrites sous leur nom exact, sans gabarit `__<bras>` non résolu, R167/R169) ; 3) soumettre, vérifier I2 dans le code exécuté ; 4) relire par graine, verdict selon I3/I4/I7.

**Contraintes** : quota de développement = celui affiché par `verifier_fait_interface(quota_soumissions)` ; une soumission principale, corrections techniques plafonnées à 2 ; aucune métrique calculée avant l'étape qu'elle mesure. Le sens général étant établi (SI protège : Zenke 2017 ; rejeu > SI en budget d'exemples : van de Ven 2020), la revendication porte sur le régime (budget de scalaires d'état apparié) et sur la nécessité de l'appariement — jamais sur le seul sens de l'effet. **Cette mission sert la finalité parce qu'elle teste un mécanisme de structure neuronale — où va le crédit synaptique : dans des scalaires d'état portés ou dans un rejeu de données — et non l'instrumentation du laboratoire.**
