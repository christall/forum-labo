# Mission 199 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (199)

### Question exacte

> Sur l'artefact EXPERIMENT_VALID 329 (rejeu×SI, budget apparié 17/56, 16 graines, dérivées calculées par graine depuis les 4 primaires — vérifié dans le code exécuté), l'estimation de l'interaction de rétention (`I_s_cellule`, 16/16 positives) est-elle robuste à un IC bootstrap à 95 % sur les graines, et l'interaction d'acquisition (`I_s_new_cellule`, signe mixte) permet-elle de conclure à un gain NET rétention+acquisition, ou l'effet est-il payé en acquisition ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md **intégralement (ch. 5 ET ch. 7)** puis SYNTHESE-BANALISEE.md ; `inventaire_experiences`. Le ch. 7 porte « Double différence de 329 — VIVANTE et CORRECTE ; I_s_cellule varie d'un facteur ~18 ; R211/R212 = FAUX POSITIF ; diff_simple VIVANTE et CORRECTE ; Témoin figee DISCRIMANT » ; le ch. 5 porte « Interaction rejeu × SI — NON MESURÉE ». Ne pas contredire la source vivante sans retour d'outil du jour ; ne pas déclarer invalide une expérience que le registre porte EXPERIMENT_VALID sans retour d'outil du jour.

I2. DISPENSE DE NOVELTY-CHECK DÉCLARÉE. Le quota de recherche web est épuisé (6 échecs Tavily consécutifs, 197 et tours 1–5 de 198 ; ch. 8 : « Novelty-check sourcé — NON SATISFAIT »). Aucune source [SOURCE_LUE]/[CLAIM_SUPPORTE] n'est disponible. Toute affirmation sur la littérature s'écrit [HYPOTHESE] ; retenter `chercher_web` une fois et consigner l'échec s'il persiste. Interdiction d'écrire « première mesure », « inédit » ou « nouvelle interaction ».

I3. AUCUNE NOUVELLE EXÉCUTION, AUCUNE CORRECTION DE BANC. La mission travaille EXCLUSIVEMENT sur `lire_resultats(329, par_graine=true)` et `lire_resultats(329, voir_code=true)` (dossier `experiences_labo/dev-20261208-120419-455074/sortie`) et sur les archives. Quota de développement : 0.

I4. DISTINGUER ESTIMATION ET INFÉRENCE. La valeur par graine de `I_s_cellule` EST l'estimation de l'interaction pour cette graine : conclure sur l'**estimation** (moyenne, médiane, signe, dispersion) est légitime. L'incertitude **inter-cellules** n'est pas estimable (une valeur par graine) : elle doit être calculée **inter-graines**. Le verdict s'écrit en DEUX temps séparés — (i) estimation, (ii) inférence (l'IC exclut-il zéro ?) — jamais fusionnés en une phrase.

I5. STATISTIQUE D'INCERTITUDE INTER-GRAINES, REPRODUCTIBLE. Publier pour `I_s_cellule` ET `I_s_new_cellule` : moyenne, médiane, IQR, min, max, nombre de graines positives sur 16, ET un **IC bootstrap à 95 %** sur les graines avec **nombre de rééchantillonnages ET graine de bootstrap explicitement publiés** (un IC non seedé n'est pas reproductible et ne sera pas accepté). Comparer moyenne incluse / exclue des ≤3 graines extrêmes. Signaler que `I_s_new_cellule` est de signe mixte (10 positives / 6 négatives, fait 198).

I6. RAPPORT CONJOINT RÉTENTION + ACQUISITION (O4), AVEC VERDICT DE GAIN NET. Conclure sur le couple ; un gain de rétention payé en acquisition n'est PAS un gain. Relire `new_mse` dans les 4 cellules (le filtre `valeurs_a` renvoie parfois un tableau VIDE : ne jamais en conclure une absence — resserrer par témoin) et dire ce que sa direction implique pour le verdict.

I7. TÉMOIN `figee` COMME CONTRÔLE DE NON-TAUTOLOGIE. Relire `figee` par graine et vérifier qu'il se distingue du principal par la valeur (329 : −0,007431 à −0,791586). Le rapport dit si le témoin valide le banc ou seulement le rend non tautologique.

I8. BUDGET D'ÉTAT CITÉ, PAS RECALCULÉ. Reprendre `budget_etat_si` (17 si si=1, 0 sinon) et `budget_etat_rejeu` (56 si rejeu=1, 0 sinon) tels que publiés par 324/329 ; dire en une phrase si l'appariement suffit à parler d'interaction à budget égal.

I9. RÉCONCILIATION DE LA SYNTHÈSE. Le ch. 5 (« NON MESURÉE ») et le ch. 7 (« VIVANTE ; FAUX POSITIF ») se contredisent. Trancher : le ch. 5 décrit 324 (défaut de point de calcul documenté), le ch. 7 décrit 329 (dérivées calculées par graine depuis les 4 primaires — vérifié dans le code exécuté). Proposer la formulation réconciliée et la consigner pour mise à jour. Interdiction de présenter la dispersion inter-graines comme un effet inter-cellules.

I10. STATUTS ET CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. `EXPERIMENT_VALID` seul est citable comme fait ; citer dossier et SHA256 du manifeste quand un chiffre est rapporté ; un tableau vide après filtrage ne certifie ni présence ni absence. Le fil composition rejeu×SI est **DÉCLARÉ CLOS** à l'issue, quel que soit le résultat : (a) RÉTENTION ROBUSTE si l'IC bootstrap à 95 % de la moyenne de `I_s_cellule` exclut zéro ET ≥10/16 graines positives ; (b) NON ROBUSTE si l'IC contient zéro ou si l'effet est porté par ≤3 graines ; (c) GAIN NET seulement si `I_s_new_cellule` ne contredit pas le signe de `I_s_cellule` sur ≥10/16 graines ; (d) sinon la composition est inscrite **NON MESURÉE**. Dans tous les cas le fil est clos ; réouverture seulement avec un banc dont la dérivée est calculée par cellule, contrôle d'identité par graine, variance inter-graines/inter-cellules séparées, ET novelty-check satisfait.

### Hors périmètre

Toute exécution d'expérience ou soumission de développement (quota 0) ; correction de banc ; composition KV×rejeu (montage 325/326 défectueux par construction, à reconstruire séparément) ; revendication de nouveauté externe ; nouvelle hypothèse.

### Ce que vous avez à faire

1. Lire SYNTHESE-TECHNIQUE.md **intégralement** (ch. 5 et ch. 7) et SYNTHESE-BANALISEE.md, puis `inventaire_experiences`.
2. `lire_resultats(329, voir_code=true)` pour confirmer le point de calcul des dérivées, puis `lire_resultats(329, par_graine=true)` sur `I_s_cellule`, `I_s_new_cellule`, `old_mse_brut`, `new_mse`, `diff_simple`, témoins `principal` et `figee` (128 lignes ; resserrer par témoin si tronqué).
3. Vérifier à la main, sur ≥2 graines, que `I_s_cellule` égale la double différence des 4 primaires de la graine.
4. Publier la statistique inter-graines avec IC bootstrap reproductible (I5) et le verdict de gain net en deux temps (I4, I6).
5. Réconcilier ch. 5 / ch. 7 (I9) et écrire le verdict de clôture selon I10, avec statuts de validité, dossier et SHA256 du manifeste.

### Contraintes

Quota de développement : **0** pour cette session de décision — aucune soumission. Hypothèse : aucune nouvelle. Le rapport final contient le livrable fermé et la décision P1.
