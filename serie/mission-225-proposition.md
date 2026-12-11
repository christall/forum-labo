# Mission 225 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## Proposition de mission suivante (225)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur le banc A→B→C de 341, un bras `rejeu_apparie` (nombre total d'appels à pas_gradient égal à `sans_rejeu`, rejeu par substitution de pas courants) conserve-t-il le gain de rétention de 341 sur mse_A_apres_C (−0,3507) et quel écart inter-bras de mse_C_final publie-t-il ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md (fenêtre 20000+) et SYNTHESE-BANALISEE.md, puis `inventaire_experiences` ; relire 341 par graine (`lire_resultats(experience_id=341, par_graine=true)`) et son code (`voir_code=true`). Références : Δrét = −0,3507 (IC [−0,4296 ; −0,2796], 16/16, ratio 0,459) ; Δacq = +0,0913 (IC [0,0502 ; 0,1373], 14/16, ratio 1,022) ; `mse_C_pas1` identique 16/16.

I2. NOVELTY-CHECK DÉJÀ FAIT, STATUTS DISTINCTS. TRANCHÉ : taille de tampon → rétention (Rolnick et al., NeurIPS 2019, papers.neurips.cc/paper/8327) ; le bénéfice du rejeu dépend du calcul alloué (arXiv:2508.01908) ; budget croissant ⇒ stabilité↑/plasticité↓ en direction (ICLR 2026 « Forget Forgetting » ; arXiv:2608.13600). ÉTABLI COMME STANDARD D'ÉVALUATION : apparier une ressource entre compétiteurs de rejeu (MDPI, https://www.mdpi.com/2504-4990/8/7/212, octets stockés). OUVERT : appariement du CALCUL (pas de gradient) sur un montage jouet — le silence des sources est une [HYPOTHESE] d'absence, pas une preuve ; le régime 8 exemples / 50 pas / tampon 24 est hors du domaine des claims lus. La mission ne teste pas le SENS de l'effet du rejeu.

I3. SÉMANTIQUE DES COMPTEURS, DÉFINIE AVANT EXÉCUTION (R270). `n_pas_gradient_total` = nombre total d'appels à la fonction de pas de gradient (courants + rejeu) ; `n_pas_tache_courante` ; `n_exemples_courants_vus` ; `n_exemples_reinjectes` ; `n_exemples_totaux_vus` = courants + réinjectes. Tous publiés en clés NON suffixées, une ligne par (graine × bras). Le nom `n_pas_sgd_effectues` de 341 est ABANDONNÉ (ambigu : il ne comptait que les pas courants).

I4. LE BRAS `rejeu_apparie` EST LE CŒUR DU CONTRAT. Rejeu par SUBSTITUTION : pour chaque pas substitué, un pas courant est omis et un pas de rejeu (coef beta) est effectué à sa place. Exigences lues sur l'artefact : `n_pas_gradient_total` égal à `sans_rejeu` ; `n_exemples_reinjectes` > 0 ; `n_pas_tache_courante` STRICTEMENT inférieur à celui de `sans_rejeu` (signature de la substitution, R263). Trois bras : `rejeu` (réplique de 341), `rejeu_apparie`, `sans_rejeu` ; graines appariées ; `mse_A_apres_A` et `mse_C_pas1` identiques entre bras exigés (contrôle no-op, écart exactement 0).

I5. QUANTITÉS DÉCISIONNELLES, inter-bras, définies AVANT exécution : (a) **Δrét** = contraste apparié `rejeu_apparie − sans_rejeu` sur `mse_A_apres_C` — seule quantité décisionnelle ; (b) **Δacq** = contraste apparié sur `mse_C_final` — RAPPORTÉ descriptivement, jamais critère de soutien (sa dispersion observée rend tout seuil inatteignable : sd 0,0932, corr inter-bras 0,897, ratio 1,022). IC bootstrap 95 %, ratio dispersion/|moyenne| publié pour les deux. Aucune différence de différences intra-bras : `mse_C_pas1` est un contrôle no-op, pas un terme de soustraction.

I6. PUISSANCE PRÉ-ENREGISTRÉE. Graines ≥ 32 (coût nul sur ce montage), graines appariées entre bras. Le contrat publie, avant exécution, la dispersion attendue de Δrét (sd ≈ 0,0932, corr 0,897 ⇒ sd attendue ≈ 0,04) et le nombre de graines retenu. Le ratio 0,5 est un INDICATEUR RAPPORTÉ, pas un verrou de soutien.

I7. CRITÈRE DE DÉCISION ÉCRIT D'AVANCE (quatre branches, aucune autre) : (i) SOUTENUE si l'IC 95 % de Δrét exclut zéro ET ≥ 90 % des graines sont de même signe ET `n_pas_tache_courante` strictement inférieur est vérifié ; (ii) NON ROBUSTE À LA SUBSTITUTION si ces conditions échouent — 341 ne peut alors plus être citée comme effet du seul mécanisme de rejeu, **sans trancher** entre « effet de volume de calcul » et « effet exigeant des pas sur la tâche courante » ; (iii) NON_CONCLUANTE sinon ; (iv) NON_TESTÉE si les égalités d'I4 ne sont pas satisfaites. Aucun sauvetage par normalisation (R269/R271).

I8. CLAUSE DE CLÔTURE DU FIL. Si le verdict est NON_CONCLUANTE ou NON_TESTÉE, le fil « appariement du calcul » est **déclaré clos sur résultat négatif propre** et ne peut être reproposé sans argument nouveau (troisième mission sur le même montage : 221, 223, 225).

I9. LE CONTRAT PROTÈGE, PAS LE RAPPORT (R268). Les six compteurs d'I3 avec leur définition, les trois exigences d'I4, les définitions d'I5, le pré-enregistrement d'I6 et les quatre branches d'I7 figurent dans le contrat 10 points soumis.

I10. RATTACHEMENT. Expérience rattachée nominativement à l'**hypothèse 414** (celle de 341) ; aucune nouvelle hypothèse (hors périmètre).

I11. VALIDITÉ. Seule une EXPERIMENT_VALID porte un verdict, et elle n'atteste que contrat↔code (R221) : les égalités d'I4 se LISENT sur l'artefact, elles ne se déduisent pas du statut.

I12. PERTINENCE : cette mission sert la finalité parce qu'elle rend prédictible la composition rejeu × importance paramétrique (chap. 5) en séparant la part du mécanisme de celle du budget de calcul — sans quoi toute interaction mesurée au niveau 2 reste ambiguë.

### Hors périmètre

Nouvelle hypothèse au registre ; montée en échelle au-delà de P=17 ; architectures nouvelles ; mécanismes non certifiés ; revendication sur le substrat ou le cerveau biologique ; dépenses externes. **Le contraste `rejeu_apparie` vs `rejeu` ne mesure PAS l'effet de l'appariement** (il change volume ET composition du calcul) : il est publié comme observation, jamais comme résultat.

### Ce que vous avez à faire

1. Relire 341 par graine et son code (I1) ; confirmer Δrét = −0,3507 et Δacq = +0,0913.
2. Écrire et soumettre UN contrat 10 points (I9) avec les six compteurs définis d'I3 et le pré-enregistrement d'I6.
3. Exécuter (une soumission) et publier, par graine, les compteurs des trois bras.
4. Lire l'artefact (I11), appliquer I7, puis I8 si nécessaire.

### Contraintes

Quota de développement : 1 soumission (2 maximum si correction technique). Plafond d'exécutions ≤ 10 (3 bras + témoins). Aucune nouvelle hypothèse (rattachement à 414). Le rapport publie les quatre branches et leurs valeurs mesurées.
