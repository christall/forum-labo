# Mission 064 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Un banc **créé** sous `banc/` par `corriger_banc` (dérivé du `_candidat.py` de 221), à quatre bras appariés (`gele`, `no_replay` β=0, `contingent`, `non_contingent`), à mise à jour corrigée (`w ← w − lr·g_new + β·g_rej`), **graines 1000-1004**, a=0, permet-il de mesurer un effet **propre** du rejeu contingent vs non contingent sur `old_mse_brut`, séparé de la contribution de l'apprentissage nouveau ?

**Invariants** : I1. `old_mse_brut` mesuré après phase 2, AVANT fusion, sur les 5 graines. I2. Le labo crée le fichier par `corriger_banc` (jamais « corrige » : aucune version antérieure n'existe) et le relit par `decrire_experience` avant exécution. I3. `poids_concernes: [W, b]` littéralement ; `lr` publié ; les deux MSE au même instant. I4. Hypothèse **181** référencée avec son énoncé écrit en clair ; **aucune** hypothèse nouvelle (185 ignorée). I5. Seul `EXPERIMENT_VALID` étaye un verdict.

**Corrections imposées** : C1 signe ; C5 **retirer** `grad_norm_ratio` du contrat, publier `cos_rej` par bras ; C6 publier `weight_delta` par bras **comme covariable obligatoire** ; C7 calcul à la main de la récursion publié **avant** exécution, montrant `|w|` borné.

**Hors périmètre** : `soumettre_developpement`, nouvelles hypothèses, correction des bancs certifiés, dépenses externes.

**Quota** : développement **0** ; `demander_experience` **≤ 4** appels ; hypothèses nouvelles **0** ; `corriger_banc` **1** appel.


FIN_CONTRIBUTION

#### Critique (`deepseek`)
