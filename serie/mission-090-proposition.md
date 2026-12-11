# Mission 090 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (090)

### MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur le banc tanh 6→2, à **dose de mise à jour appariée** (learning rate du seul bloc ciblé, nombre de pas constant), le delta par bloc (W1, b1, W2, b2) révèle-t-il un profil d'oubli non uniforme, et ce profil est-il stable entre graines et entre moitiés de grille, avec une borne d'équivalence **écrite dans les lignes de résultats** ?

**Invariants** :
- I1. **État = sources vivantes** : lire `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md) et `inventaire_experiences` avant toute conclusion. Ne pas ré-établir l'état depuis zéro.
- I2. **Instrumentation par bloc obligatoire** : `norme_delta_W1`, `norme_delta_b1`, `norme_delta_W2`, `norme_delta_b2` doivent être calculées `init → fin de phase 2` et **écrites dans `metrics.json`** ; un delta absent des artefacts invalide l'expérience.
- I3. **Dose appariée déclarée avant codage** : le learning rate du bloc ciblé et le nombre de pas sont des arguments `argparse` ; le coût est défini comme **nombre d'opérations appliquées par bloc** (pas un compteur de boucle — R88/R87), écrit dans `rows`.
- I4. **Borne d'équivalence lisible (R96)** : σ inter-graines **hors du bras testé** (anti-circularité), seuil recalculé, **confronté** et **écrit dans `rows`** comme `borne_violee` ; le cas dégénéré seuil = 0 est neutralisé explicitement.
- I5. **Décision P1** sur sa propre ligne, format exact `DECISION P1 : <SOUTENUE|REFUTEE|NON_CONCLUANTE|NON_TESTEE|INVALIDE_METHODOLOGIQUEMENT> — justification`.

**Hors périmètre** : reproposer le SENS « la tête oublie plus » (établi : Ramasesh 2020, Zhao 2023) ; nouvelle hypothèse non testable ; dépenses externes.

**Ce que vous avez à faire** :
1. Bilan I1 des sources vivantes.
2. Écrire et exécuter le banc à quatre blocs instrumentés séparément, avec `--lr_cible`, `--lr_reste`, `--n_pas`, `--graines`, et témoins `gele` et `sans_modification`.
3. Relire les résultats par graine et vérifier l'écriture de σ/seuil/`borne_violee` dans `rows` (I4).
4. Rendre un verdict par bloc : profil stable / instable / non concluant.

**Contraintes** : quota de développement : 3 soumissions maximum cette session ; aucun test du seul SENS ; toute métrique de coût doit être différenciante (vérifier qu'elle varie entre blocs), sinon la déclarer non informative.
