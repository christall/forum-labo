# Mission 096 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (096)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Le classement d'érosion fonctionnelle entre les quatre blocs (W1, b1, W2, b2) d'un réseau tanh 6→2 est-il stable sur graines étendues, et reste-t-il ordonné une fois normalisé par le nombre de paramètres, à dose de phase 2 appariée ?

**Invariants**
- I1. ÉTAT = registre. Relire d'abord exp 249 (EXPERIMENT_VALID, `dev-20261201-220638-783423`) : `erosion`, `old_mse_fin_phase1`, `delta_phase2_norm_*` sont déjà rendues. Ne pas ré-établir.
- I2. Étendre les graines (≥ 20) et rendre le classement PAR GRAINE **et** agrégé, en brut ET normalisé (division par √(nombre de paramètres du bloc) : W1 √24, b1 √4, W2 √8, b2 √2). Un classement agrégé sans dispersion par graine n'est pas un résultat.
- I3. Borne d'équivalence type TOST, SESOI dérivé indépendamment des données du run, et **confrontée** dans le code aux écarts réellement observés (leçon R91 : une atol supérieure à l'étendue dynamique est décorative). La borne doit être écrite dans `metrics.json`.
- I4. Séparer le delta du bloc ciblé de l'érosion : mesurer `erosion` dans chaque bras ciblé ET un bras où le delta est appliqué à un bloc **non** ciblé en évaluation, pour tester si l'érosion suit le delta ou la position du bloc.
- I5. Témoins obligatoires : `gele` et `sans_phase2` doivent rendre `erosion` exactement 0.000000 sur les quatre blocs — sinon le run est invalide.
- I6. Décision finale au format `DECISION P1 : …` avec un seul des cinq statuts.

**Hors périmètre** : mémoire KV, fusion λ, architectures nouvelles, dépenses externes.

**Ce que vous avez à faire**
1. Lire 249 et `decrire_experience` avant tout script.
2. Écrire un banc dérivé de 249 (mêmes phases, `_labo.phase`/`_labo.metrique` attestés, `--seeds`, `--lr_cible`, `--bloc_cible`, `--temoins` réellement lus via argparse avec defaults).
3. Rendre `classement_brut_<seed>`, `classement_norm_<seed>`, `classement_brut_agrege`, `classement_norm_agrege`, la matrice de concordance inter-graines (Kendall ou taux d'accord pairwise), et le SESOI confronté.
4. Soumettre avec un contrat en 10 points (variables contrastées : `bloc_cible` ∈ {W1,b1,W2,b2} ; `lr_cible` ∈ {0.0, 0.1}).

**Contraintes** : quota de développement 2 soumissions maximum pour cette session (la première doit suffire ; la seconde est une correction technique déclarée). Hypothèse à référencer : celle de 249 (hyp. 230) ou une nouvelle hypothèse du cycle. Aucune conclusion tirée d'un run non validé.
