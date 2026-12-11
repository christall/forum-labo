# Mission 170 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (170)

### MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur le banc composition à ≥ 3 graines déclarées, remplacer le Fisher diagonal au point θ_A par l'intégrale de chemin d'importance de SI (accumulée le long de la phase 1) rend-il le terme d'importance non inerte — normes relatives et prédictions par exemple à l'appui — et l'interaction rejeu × importance devient-elle alors mesurable à budget d'état compté des deux côtés ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences`. Reprendre par outil, jamais de mémoire (R197). État établi : 308 = EXPERIMENT_VALID, **0 enregistrement, 1 graine implicite**, dossier `experiences_labo/dev-20261207-094250-902482/sortie` ; `old_mse__importance` = `old_mse__no_replay` = 1,997355768984081 ; `old_mse__compose` = `old_mse__contingent` = 1,007412219721568 ; `norme_rejeu__importance` = 5,46e-30 ; `n_scalaires_etat` = 4/42/16/46/0/0.

I2. AVANT TOUTE SOUMISSION : `decrire_experience` sur le banc utilisé, `verifier_fait_interface` sur `argument_requis` et `plafond_executions`. Ne jamais supposer un paramètre depuis son nom (R189/R190).

I3. LE CONTRAT DÉCLARE ≥ 3 GRAINES ET UNE GRILLE EXPLICITE. 308 est mono-exécution : aucun contraste n'en est généralisable. Un contrat à 1 graine est refusé comme preuve de clôture. `LAMBDA_IMP` figure comme variable **contrôlée déclarée** (valeur unique, non balayée).

I4. LE MÉCANISME EST RÉPARÉ SELON LA SOURCE PRIMAIRE, pas seulement mesuré. `omega` est l'**intégrale de chemin** de SI (accumulée à chaque pas de phase 1 : `omega_j += -g_j * delta_theta_j`, puis `omega_j = max(omega_j, 0)`), **et non** `fisher(θ_A)`. Le contrat doit montrer par `voir_code=true` que l'accumulation a lieu **dans** la boucle de phase 1 et que `omega` multiplie bien `(θ − θ_A)` dans la boucle de phase 2 (R199/R200).

I5. MÉTRIQUES, littérales par bras (jamais de gabarit `<bras>` — R201, motif exact de l'invalidation de 307) : `norme_omega__<bras>`, `norme_terme_importance__<bras>` (norme L2 de `imp_flat` au premier pas de phase 2), `norme_theta_ecart__<bras>` (norme L2 de `params[:n_imp] − theta_A` au premier pas de phase 2), `norme_rejeu__<bras>`, `pas_effectif__<bras>`, `n_scalaires_etat__<bras>`, et la **série `predictions`** (par exemple) pour au moins `compose`, `contingent`, `importance`, `no_replay`.

I6. CRITÈRE DE NON-DÉGÉNÉRESCENCE, RELATIF et écrit AVANT exécution : soit `rho = norme_terme_importance__importance / norme_terme_importance__contingent`, par graine. Si `rho` < 1e-6 sur toutes les graines **et** que les prédictions de `compose` sont identiques à celles de `contingent` (niveau exemples), la session rend **NON_CONCLUANTE sur l'interaction**, **nomme la cause** (intégrale de chemin insuffisante sur ce banc) et **propose la clôture définitive du fil composition**. Si `rho` ≥ 1e-6 sur au moins une graine et que les prédictions de `compose` diffèrent de `contingent`, lire l'interaction avec `pas_effectif` apparié.

I7. TÉMOINS : `no_replay` **et** `gele` déclarés exécutés dans `temoins` du contrat ; `norme_rejeu__no_replay` = 0 attendu (motif de l'invalidation de 306). `gele` est **écarté comme témoin d'apprentissage** (`old_mse__gele` = 6,51e-31, `new_mse__gele` = 2,0) et conservé comme borne descriptive seulement.

I8. RÉUTILISER L'HYPOTHÈSE 349 (308→349, établi par inventaire). `proposer_hypothese` est INTERDIT. Si 349 n'est plus ouverte, terminer NON_TESTEE avec le motif.

I9. NOVELTY-CHECK DÉJÀ FAIT, À NE PAS RÉCLAMER COMME NOUVEAU : Zenke 2017 établit que le Fisher empirique au minimum s'annule alors que l'intégrale de chemin est proportionnelle au Hessien ; Benzing 2022 établit SI ≈ √Fisher. La mission ne teste donc **pas** « ω est-il nul » (déjà établi) mais **si la réparation rétablit un canal d'effet mesurable sur ce banc**.

I10. PERTINENCE (I5 du programme) : cette mission sert la finalité parce qu'elle est la condition nécessaire pour que l'axe B (composer deux mécanismes certifiés et étudier leur interaction) produise un fait citable ; aucun fil élémentaire nouveau n'est ouvert.

I11. DECISION P1 au format exact « DECISION P1 : <SOUTENUE|REFUTEE|NON_CONCLUANTE|NON_TESTEE|INVALIDE_METHODOLOGIQUEMENT> — justification », sur sa propre ligne, jamais en gras. SOUTENUE si `rho` ≥ 1e-6 et prédictions de `compose` ≠ `contingent` au niveau exemples sur ≥ 3 graines ; NON_CONCLUANTE si I6 se déclenche ; INVALIDE_METHODOLOGIQUEMENT si le contrat n'atteste pas l'accumulation en phase 1.

### Hors périmètre

Création d'hypothèse ; réouverture du fil trace/déclencheur (153) ; tout nouveau fil élémentaire ; dépenses externes ; revendication du sens de l'effet ou de la non-additivité (ch. 7 pts 25-27) ; découverte de la nullité de ω (déjà établie par Zenke 2017).

### Ce que vous avez à faire

1. Lire les synthèses et l'inventaire (I1) ; reprendre les chiffres de 308 par outil.
2. Décrire le banc (I2) ; vérifier quota et plafond d'exécutions.
3. Écrire le contrat avec ≥ 3 graines (I3), l'accumulation en phase 1 (I4) et les métriques littérales (I5).
4. Relire par graine avant tout agrégat (R194) ; vérifier dans le code exécuté que l'accumulation a lieu en phase 1 et que les métriques sont dérivées de l'objet itéré (R199/R200).
5. Appliquer I6 : si `rho` < 1e-6 et prédictions identiques, nommer la cause et proposer la clôture définitive du fil.

### Contraintes

Quota de développement : 1 soumission maximum (2 en cas de correction technique déclarée cause/correction/trace). Aucune nouvelle hypothèse. Citer tout résultat avec le chemin du dossier d'expérience ET le SHA256 du manifeste, et avec sa validité (`EXPERIMENT_VALID` seul citable comme fait ; les autres citables seulement comme observation technique). Noms de métriques LITTÉRAUX (R201). Décision P1 obligatoire, hors gras. Pièce fermée entre `` et ``.
