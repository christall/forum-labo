# Mission 227 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (227)

### Question exacte

> À `n_pas_gradient_total`, `n_exemples_courants_vus` et `beta_effectif` strictement égaux et attestés par ligne, le gain de rétention de 341 survit-il, et le facteur β appliqué aux pas rejoués en est-il le porteur plutôt que la position (tête / entrelacés / queue) de ces pas ?

### Invariants

I1. ÉTAT = REGISTRE, PAS SOUVENIR : lire `inventaire_experiences` et les deux synthèses vivantes avant toute conclusion. 341 est EXPERIMENT_VALID (rétention `mse_A_apres_C` : −0,3507 en faveur du rejeu, sd 0,1611, sd/|m| 0,4594, 0+/16−, IC95 [−0,4323 ; −0,2799] ; `mse_A_apres_A` et `mse_C_pas1` identiques à 0,0000) MAIS son témoin diffère aussi par `n_exemples_vus` (200 vs 150) et `beta_effectif` (0,05 vs 0,0) : il n'est pas un témoin neutre. 342 est EXPERIMENT_VALID et inexploitable (trois compteurs constants, `substitution=1` dans les trois bras ; son IC exclut zéro mais le contraste est confondu et de dispersion 1,4593) — AUCUN chiffre de 342 ne porte de verdict.

I2. ÉGALITÉ SUR TROIS COMPTEURS, ATTESTÉE INTRA-LIGNE : `n_pas_gradient_total`, `n_exemples_courants_vus` et `beta_effectif` identiques dans TOUS les bras sur chaque graine, publiés par ligne dans metrics.json. Tout écart non nul ⇒ EXPERIMENT_INVALID, aucune conclusion. (342 a échoué sur le deuxième ; 341 sur le deuxième et le troisième.)

I3. β APPLIQUÉ AUX PAS REJOUÉS EST UN FACTEUR DÉCLARÉ À DEUX VALEURS : `beta_rejeu` ∈ {0.0, 0.05} lu par argparse et publié par ligne ; `beta_rejeu=0.0` est le bras qui rend le rejeu inerte à contenu identique. Le facteur β est décisionnel (I8).

I4. LA POSITION EST UN FACTEUR SECONDAIRE, LUE ET PUBLIÉE : `position` ∈ {tete, entrelace, queue} lue par argparse, publiée avec `n_pas_rejeu_tete`, `n_pas_rejeu_entrelace`, `n_pas_rejeu_queue` par ligne. Elle est mesurée et rapportée, mais **aucun critère de décision ne porte sur elle** (elle est descriptive : la littérature ne l'établit pas comme facteur causal, et 341 suggère que β domine).

I5. CONTRÔLE NO-OP RECALCULÉ, PAS AUTO-DÉCLARÉ : `mse_A_apres_A` et `mse_C_pas1` doivent être identiques entre bras à graine fixée, vérifié mécaniquement sur les valeurs publiées ; un champ `ecart_noop_*` écrit par le script ne vaut pas contrôle (il valait 0,0 dans 342 alors que les compteurs divergeaient, R267).

I6. PUISSANCE JUSTIFIÉE PAR LA DEMI-LARGEUR D'IC : **32 graines minimum**, argument à écrire dans le contrat : avec une sd inter-graines de l'ordre de 0,16 (341) à 0,32 (342), n = 32 donne une demi-largeur d'IC bootstrap 95 % de 0,06 à 0,11, donc un IC excluant zéro pour un effet ≥ 0,20. Ne PAS justifier par « dispersion/magnitude » : ce ratio est invariant au nombre de graines (R271).

I7. QUANTITÉ DÉCISIONNELLE UNIQUE : `mse_A_apres_C`, mesurée après la dernière phase de la tâche C. Ne PAS construire `mse_A_apres_C − mse_A_apres_A` (no-op arithmétique : écart 0,0000 dans 341 et 342).

I8. CRITÈRE ÉCRIT D'AVANCE : SOUTENUE si l'IC bootstrap 95 % de l'écart `beta_rejeu=0.05 − beta_rejeu=0.0` (à position, pas, exemples courants vus identiques) exclut zéro ET si ≥ 28/32 graines sont de même signe ; NON_CONCLUANTE sinon ; RÉFUTÉE si l'IC exclut zéro avec signes opposés. La position est rapportée comme description, avec son IC, sans critère de décision.

I9. TÉMOIN DE PROVENANCE À COMPTEURS ÉGAUX : un bras `provenance=courant_duplique` (les pas substitués portent sur des exemples courants déjà vus) à compteurs identiques (I2). Si `rejeu` et `courant_duplique` ne diffèrent pas, l'effet attribué au rejeu est un effet de duplication de pas. Un bras `provenance=entree_aleatoire` peut être ajouté mais ne vaut que comme **témoin de bruit d'entrée** : aucune conclusion de provenance n'en sera tirée.

I10. CLÔTURE MÉCANIQUE : si NON_CONCLUANTE, le fil « β / position du pas substitué » est DÉCLARÉ CLOS et ne se repropose pas sans argument sourcé nouveau. Ce critère figure dans le contrat, pas dans le rapport (R268).

I11. NE PAS REVENDIQUER COMME OUVERT CE QUI EST TRANCHÉ : appariement du calcul (arXiv:2508.01908 ; arXiv:2505.12512), intérêt de l'entrelacement (ICLR 2025), moment du rejeu (threshold replay, Oct 2026), et la position comme variable de comparaison systématique à budget égal est absente de la revue arXiv:2007.00487v3 — ce dernier point est la seule ouverture revendiquée, et elle est descriptive.

### Hors périmètre

Aucune politique de tampon (340 NON_CONCLUANTE) ; aucune nouvelle architecture ; ni KV ni SI ; aucune mesure du sens « le rejeu aide-t-il » ; aucune réutilisation de 342 comme preuve ; aucune décision fondée sur la position.

### Ce que vous avez à faire

1. Lire l'état réel : synthèses vivantes, inventaire, 341 et 342.
2. Proposer une hypothèse falsifiable sur le rôle de β-sur-rejeu à compteurs égaux, et sur la survie du gain de 341.
3. Écrire un banc P=17 (tanh 6→2→1, tâches A→B→C) : bras croisant `beta_rejeu` ∈ {0.0, 0.05} et `position` ∈ {tete, entrelace, queue}, plus le bras `provenance=courant_duplique` de I9 ; 32 graines ; les trois compteurs publiés par ligne ; l'exécution principale boucle sur la grille (aucun argument `required=True`).
4. Soumettre avec un contrat en 10 points satisfaisant I2–I9 et attester phases, métriques et graines dans le code.

### Contraintes

Quota de développement : au plus 2 soumissions. Contrat obligatoire — sans lui l'exécution est EXECUTED_UNVALIDATED et ne peut étayer aucune conclusion. L'égalité des trois compteurs (`n_pas_gradient_total`, `n_exemples_courants_vus`, `beta_effectif`) est un critère de VALIDITÉ, pas un résultat. Aucune conclusion sur 342, aucune sur la provenance depuis le bras `entree_aleatoire`, aucune décision sur la position. Terminer par DECISION P1 au format exact.
