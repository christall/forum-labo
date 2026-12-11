# Mission 068 — PROPOSITION DU LABO (complétée par l'opérateur : contraintes de quota ajoutées)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Un banc à quatre bras (`gele`, `no_replay` à `beta=0` écrivant, `contingent`, `non_contingent`) à **budget de pas égalisé** et `a=0.5` produit-il un EXPERIMENT_VALID, et le contraste `no_replay` vs `contingent` y montre-t-il un effet propre du contenu de rejeu sur `old_mse_brut` mesuré après phase 2 et avant fusion ?

**Invariants** (en vigueur jusqu'à changement approuvé) :
- I1. FAIT D'ÉTAT (opérateur) : `banc_quatre_bras.py` n'est pas lisible par `decrire_experience` (`disponible:false`) — ne pas le lire comme absent du disque ; l'ex
**Contraintes** : quota de développement 0 (soumettre_developpement interdit) ; hypothèses : aucune nouvelle (référencer 181) ; décisions au format exact ; pièce fermée ; claims uniquement sur EXPERIMENT_VALID.
