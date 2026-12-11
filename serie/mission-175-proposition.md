# Mission 175 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (175)

### Question exacte

> Un assemblage rejeu contingent × importance paramétrique, à budget d'état apparié à l'unité près et avec un canal d'importance dont la séparation d'avec le témoin sans mécanisme est attestée, produit-il un écart à l'additivité mesurable et distinct de zéro à graines appariées ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md (ch. 7 pts 26–28, ch. 14 pt 5) puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences`. Faits citables de départ, sur artefacts EXPERIMENT_VALID, **constats techniques et non effets** : 310 rend `old_mse_importance ≡ old_mse_no_replay` à la sixième décimale sur 8/8 (1.474691 / 1.670956 / 2.038910 / 2.199307 / 1.689632 / 1.146144 / 1.933404 / 1.653159) et `seed = None` 8/8 ; 309 rend `n_scalaires_etat` = 532 / 20 / 532, `norme_omega` identique aux quatre bras (0.7081234966323825) et une saillance du terme d'importance de 0,36 %.

I2. BUDGET D'ÉTAT APPARIÉ À L'UNITÉ — CONDITION DE VALIDITÉ. Le budget du bras importance est `n_parametres` scalaires (SI, Zenke 2017). Le budget du bras rejeu est le nombre de scalaires réellement stockés. La validité exige `n_scalaires_etat__importance == n_scalaires_etat__contingent` **à l'unité près**, la métrique étant rendue par bras. Tout écart non nul, même faible (309 : 532 vs 20), rend l'expérience INVALIDE et interdit toute conclusion sur l'interaction. Aucun seuil en pourcentage n'est admis.

I3. BRANCHEMENT ET SÉPARATION ATTESTÉS AVANT LA MESURE. Trois conditions calculées et attestées **avant** que `delta_interaction` ne soit produit : (i) `norme_e_ancien__importance > 0` — le terme est calculé sur les données ANCIENNES (gradient × déplacement, Zenke 2017) ; (ii) `norme_omega__importance ≠ norme_omega__contingent` — 309 montre une importance partagée par tous les bras, qui ne teste rien ; (iii) **séparation observable** : `|old_mse__importance − old_mse__no_replay| > 0` sur au moins 12 graines sur 16, l'écart minimal observé étant déclaré. Sans (iii), le bras importance est un témoin déguisé (R199) et l'interaction se réduit mécaniquement à `compose − contingent` (R202). La saillance `norme_terme_importance_moy__importance / pas_effectif__importance ≥ 5 %` est exigée sur chaque graine ; ce seuil est un **CHOIX de design**, non dérivé d'une source, justifié par le fait que 309 mesure 0,36 % et aurait franchi une précondition « pas > 0 ».

I4. ORDRE DES PHASES ET MOMENT DES MÉTRIQUES. Phase 1 : apprentissage de la tâche ancienne (poids W ; l'importance est accumulée ici). Phase 2 : apprentissage de la tâche nouvelle (poids W ; rejeu et terme d'importance agissent ici s'ils sont dans le bras). Phase 3 : évaluation, **aucun mécanisme composé n'agit**. Toute métrique de rétention (`old_mse__*`) est mesurée en phase 3, APRÈS la phase où les mécanismes agissent (R203). Les conditions I2 et I3 sont attestées avant la production de `delta_interaction`.

I5. INTERACTION DÉFINIE DANS LA MÉTRIQUE DE LA QUESTION. `delta_interaction` = (`old_mse__compose` − `old_mse__contingent`) − (`old_mse__importance` − `old_mse__no_replay`), chaque terme mesuré en phase 3, rendu **par graine** avec `seed` non nul. La formule est écrite dans le code et relue (`lire_resultats(voir_code=true)`) avant toute interprétation (R202). Un `delta_interaction` qui se réduit à `compose − contingent` est un écart de bras, pas une interaction.

I6. TÉMOINS ET GRAINES. Quatre conditions à paramètre mécanique déclaré, chacune argument argparse réellement lu et exécuté : `no_replay` (ni rejeu ni importance), `contingent` (rejeu seul), `importance` (importance seule), `compose` (les deux). **16 graines** avec identifiant enregistré ; une graine manquante ou `None` rend l'expérience INVALIDE.

I7. CRITÈRES ÉCRITS D'AVANCE. (a) Validité : I2, I3, I5, I6 tenus sur toutes les graines — sinon `[EXPÉRIENCE INVALIDE]`, fil assemblage-apparié CLOS, aucune conclusion sur l'interaction. (b) Soutien : validité tenue ET IC 95 % de `delta_interaction` sur les 16 graines excluant zéro ET signe cohérent sur ≥ 13/16. (c) Réfutation : validité tenue ET IC ∋ 0 — additivité non écartée, résultat PROPRE, fil CLOS sans requalification en échec d'instrument. (d) Ouverte : validité tenue mais variabilité inter-graines empêchant de trancher, à déclarer explicitement.

I8. PERTINENCE. Cette mission sert la finalité parce qu'elle produit la première mesure d'INTERACTION d'un assemblage de deux mécanismes certifiés à budget d'état réellement apparié et canal d'importance attesté — tous les échecs antérieurs (295, 305, 309, 310) étant des échecs d'appariement ou de branchement, jamais de mesure.

### Hors périmètre

Revendiquer le sens de l'effet ou « l'interaction existe » (déjà publié) ; un nouveau fil élémentaire ; toute conclusion tirée d'une exécution où I2 ou I3 échoue ; modifier les bancs certifiés de l'étape 1.

### Ce que vous avez à faire

1. Lire les synthèses vivantes et l'inventaire (I1) ; reprendre les constats 309/310 comme constats techniques, jamais comme effets.
2. Écrire le contrat en 10 points AVANT `soumettre_developpement` : phases dans leur ordre réel (I4), témoins (I6), métriques avec nom littéral sans placeholder (R201) et leur moment de mesure.
3. Soumettre : un argument argparse par variable et par témoin (tous avec `default`, l'exécution principale étant lancée sans argument), `_labo.phase()` pour chaque phase, et l'écriture de `n_scalaires_etat__<bras>`, `norme_e_ancien__<bras>`, `norme_omega__<bras>`, `norme_terme_importance_moy__<bras>`, `pas_effectif__<bras>`, `old_mse__<bras>`, `new_mse__<bras>`, `delta_interaction`, `seed`.
4. Relire le code exécuté (`lire_resultats(voir_code=true)`) : formule de `delta_interaction` conforme à I5, conditions I2/I3 calculées avant la mesure d'interaction, `norme_omega` réellement différente entre bras (vérifier qu'elle est DÉRIVÉE de l'état du bras, R200).
5. Rendre le verdict selon I7, avec la clause de clôture.

### Contraintes

Quota de développement : 3 soumissions maximum pour cette session ; une seule exécution principale attendue. Aucune nouvelle hypothèse n'est exigée — référez l'hypothèse existante du fil assemblage. Toute valeur d'ordre de grandeur surprenante doit être signalée comme suspecte, jamais citée comme résultat. Une métrique identique sur toutes les valeurs contrastées exige une explication, jamais une conclusion de soutien.
