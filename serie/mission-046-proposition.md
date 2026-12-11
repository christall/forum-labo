# Mission 046 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : à présence de table fixée (mêmes clefs `E.T`, même σ=0.1, graines 1000–1004 appariées, λ_eff=1 **des deux côtés**, `--lambda_fusion 1.0` explicite pour `table_zeros`), le CONTENU de la table est-il la cause de la performance sur les anciens — `old_mse(memoire_seule)` est-il strictement inférieur, graine par graine, à `old_mse(table_zeros, --lambda_fusion 1.0)` ?
**Invariants** : I1 relecture en session ; I3 appariement par graine montré ; I4 quota de développement zéro, aucune nouvelle hypothèse ; **I5** : une conclusion de bornage du contenu exige un contraste de CONTENU à présence fixée, jamais `old_mse` comparé à zéro seul ; **I6** : le vérificateur doit exiger l'exécution de TOUTES les valeurs déclarées dans `variables_manipulees` (217 est VALID avec 1 valeur sur 2).
**Prédiction analytique de référence** : `old_mse(table_zeros, λ_eff=1) = MSE(m − T)` avec `m = w @ 0 = 0` ⇒ `old_mse = mean(T²) = 1` exactement à a=0. Si `memoire_seule` donne `old_mse ≪ 1`, le contenu de la table est la cause de la performance sur les anciens **à travers la fusion** (pas dans les poids, cf. 217).
**Métrique de contrôle** : `old_mse_brut` doit être identique graine par graine entre les deux conditions (doc du banc) — sinon l'appariement est rompu et le contraste invalide.

<!-- FIN PIECE -->

#### Critique (`gpt-oss-120b`)
