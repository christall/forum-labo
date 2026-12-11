# Mission 229 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (229)

### Question exacte

> À budget d'exemples vus STRICTEMENT égal (200 par bras, 50 pas courants substitués par 50 pas rejoués) et graines appariées sur P=17, le gain de rétention du rejeu contingent survit-il à l'appariement, et à quel coût sur l'acquisition de la tâche courante mesurée dans la même exécution ?

### Invariants
I1. Lire d'abord les sources vivantes : `lire_archives` SYNTHESE-TECHNIQUE.md et SYNTHESE-BANALISEE.md, puis `inventaire_experiences` ; ne pas ré-établir l'état depuis zéro.
I2. Le fil « rejeu/β/position » est CLOS (341, 342, 343 sans verdict tranché ; 343 exécute 50 pas à coefficient nul dans le bras β=0). Ne pas le rouvrir ; le coefficient β n'est PAS une variable manipulée (fixé à 0,05 dans les deux bras).
I3. Deux bras : `rejeu_apparie` (150 pas sur la tâche courante + 50 pas rejoués, = 200 exemples vus) et `sans_rejeu` (200 pas sur la tâche courante). Le budget d'exemples vus est ÉGAL par construction ; c'est la **substitution** qui est manipulée, pas le volume.
I4. Le contrôle de budget n'est PAS l'égalité des compteurs (attendue par construction, famille R267) mais : (a) `n_pas_qui_modifient_W` — incrémenté seulement après vérification d'un delta non nul sur les poids — égal entre bras ; (b) la POSITION des pas rejoués déclarée et attestée (R275) ; (c) témoin mécanique `beta_rejeu=0` où `n_pas_qui_modifient_W` doit être strictement inférieur à `n_pas_comptes` ; si les deux coïncident, le compteur est décoratif et le verdict est INVALIDE_METHODOLOGIQUEMENT.
I5. Appariement graine à graine : 32 graines minimum, `seed` non vide sur 100 % des enregistrements, une ligne par (graine × bras).
I6. Une SEULE quantité décisionnelle : le contraste apparié par graine de `retention_A_apres_3` (MSE sur A, mesurée après la phase 3 et avant toute phase 4) entre bras. Critère au niveau du CONTRASTE apparié, jamais au niveau des niveaux (R278).
I7. Dispersion attendue PUBLIÉE avant exécution comme `sd1²+sd2²−2·corr·sd1·sd2` (R273), jamais une « formule simplifiée » ni une valeur héritée sans provenance (R274). Critère de soutien : IC bootstrap 95 % du contraste apparié excluant zéro ET dispersion observée ≤ 1,5 × dispersion attendue publiée.
I8. Métrique secondaire déclarée comme telle (pas de multiplicité cachée) : `mse_acquisition_courante_apres_3` (MSE sur C à la fin de la phase 3), pour le coût d'acquisition.
I9. Contrôle no-op : `mse_A_apres_A` et `mse_C_pas1` identiques entre bras à graine fixée (écart 0,0), vérifié par relevé d'outil, non auto-déclaré (R267).
I10. Contrat en 10 points passé dans l'argument `contrat` avant `soumettre_developpement`, phases DANS LEUR ORDRE RÉEL avec poids concernés ; toute métrique décisive relue par `lire_resultats(par_graine=true)`.

### Hors périmètre
Varier β ; position intra-phase comme variable (elle est contrôlée, pas manipulée) ; plus de trois phases ; composition KV × rejeu ; importance paramétrique ; toute mesure de rétention prise après la phase qu'elle prétend mesurer.

### Ce que vous avez à faire
1. Lire les synthèses vivantes et l'inventaire (I1).
2. Écrire le contrat 10 points (I10) : variable manipulée = `bras` ∈ {rejeu_apparie, sans_rejeu} ; contrôles = budget I3/I4, position I4(b), graines I5 ; témoins = `sans_rejeu` (plancher) et `beta_rejeu=0` (témoin de compteur I4(c)) ; prédictions falsifiables (le gain survit / le gain disparaît / le gain survit avec coût d'acquisition) ; critères de validité/soutien/réfutation.
3. Implémenter le banc : trois phases A→B→C, tampon borné, rejeu contingent en substitution de 50 pas courants ; mesurer `retention_A_apres_3` et `mse_acquisition_courante_apres_3` ; 32 graines appariées.
4. Soumettre UNE fois ; publier par graine les compteurs (comptés ET réécrits), les deux métriques et le contraste apparié avec IC et dispersion observée vs attendue.

### Contraintes
- Quota de développement : 1 soumission pour cette session ; aucune resoumission sans raison nouvelle.
- Aucune expérience hors du banc décrit ; aucune nouvelle hypothèse si la mission l'interdit.
- Les variables et témoins doivent être des arguments argparse réellement lus, avec default (l'exécution principale est lancée sans argument) ; le code importe `_labo` et atteste phases, métriques et graines.
- Une métrique décisive calculée avant l'étape qu'elle prétend mesurer ne teste rien : vérifier le moment de calcul dans le code généré.
- Si le témoin I4(c) échoue ou si les compteurs réécrits diffèrent, le verdict est INVALIDE_METHODOLOGIQUEMENT, pas NON_CONCLUANTE.
