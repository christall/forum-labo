# SYNTHESE-TECHNIQUE — état après mission 200 (session LIVRABLE_OK)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (travaux des missions antérieures, cf. archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (expériences antérieures, registre).
- Composition KV×rejeu — NON TESTÉE (priorité 1 conditionnelle, observation O6) ; banc 325/326 exécuté en 193 mais aucune composition tranchée (voir chapitre 6).

## Chapitre 2 — linéaires des pilotes B/C
Structure et fonctionnement : réseaux linéaires des pilotes B et C, protocoles d'oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique sous entraînement séquentiel — VALIDÉ (pilotes B/C, archives).
- Protection par rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique type SI seule — VALIDÉ (295) mais NON INTERPRÉTABLE.

## Chapitre 3 — LIF 64
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Propriétés de la couche LIF isolée — résultats consignés dans les archives.
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs historiques recherche-ia
Structure et fonctionnement : bancs historiques de la série recherche-ia (grilles factorielles, témoins).
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (clôture restreinte à W1, W2 non testé, décision 272).
- Fil audit contrat↔metrics.json — CLOS (quatre missions, 284/286/287/289 VALID, 285/288 INVALID).

## Chapitre 5 — composition rejeu contingent × importance paramétrique (SI), P=17
Structure et fonctionnement : réseau tanh 6→2→1 (P=17 : W1(6,2), b1(2), W2(2,1), b2(1)), MSE, SGD manuel lr=0.05, phase A = 200 pas sur le domaine A, ancrage des poids si si=1, phase B = 200 pas sur le domaine B avec rejeu contingent (mini-batch de 8 tiré dans A) si rejeu=1 et pénalité SI (Omega = somme des grad² + xi, lmb=0.5) si si=1, puis phase neutre de mesure (old_mse_brut sur A, new_mse sur B). Grille 2×2 (rejeu × si) × 16 graines.
Propriétés testées et résultats :
- Métrique d'interaction I_s (double différence des old_mse_brut) dans 324 — MORTE : identique sur les 4 cellules à graine fixée alors que les primaires varient (60/64 lignes lues) ; INVALIDE comme mesure d'interaction (R210/R211).
- Métrique d'interaction recalculée DANS la boucle cellule (327) — MORTE à nouveau : deux formules distinctes (I_s_cellule, I_s_new_cellule) également constantes ×4 cellules à graine fixée, primaires vivantes (seed 0 : old_mse_brut = 0.769/0.295/0.172/0.230). Le placement temporel de la mesure est donc réfuté comme cause unique.
- Témoin de régression 'figee' dans 327 — NON EXÉCUTÉ (0 témoin à l'inventaire) : 327 ne peut pas départager placement vs formule.
- Contrôle de vivacité à deux niveaux (328, EXPERIMENT_VALID) — INVALIDE_METHODOLOGIQUEMENT pour l'objectif visé : metrics.json n'expose que les champs d'identité (temoin_nom, seed, temoin) ; le témoin 'figee' est exécuté (80 lignes temoin=1) mais sa formule est écrite en dur comme identité nulle ((x−x)−(x−x) = 0) ⇒ il ne reproduit pas la faute de 324 et ne discrimine rien. 328 ne peut étayer aucune conclusion sur la vivacité de la dérivée.
- Métriques PRIMAIRES de 324 (old_mse_brut, new_mse) — VIVANTES et discriminantes : varient avec les deux facteurs à graine fixée (seed 0 : 0.7687/0.2953/0.1723/0.2301 ; seed 8 : 1.1593/0.4126/0.0664/0.2142) — acquis 196, confirmé en 197.
- Mécanisme SI — ACTIF sur les primaires, de signe contextuel : améliore old_mse_brut à rejeu=0 (seed 0 : 0.7687 → 0.2953) et le dégrade à rejeu=1 (0.1723 → 0.2301) — acquis 196, confirmé en 197.
- Budgets d'état de 324 — VIVANTS : budget_etat_si = 17 si si=1 / 0 sinon, budget_etat_rejeu = 56 si rejeu=1 / 0 sinon, constants sur seeds 0–15 ⇒ contraste à budget apparié possible (acquis 196).
- Point de calcul de I_s dans 324 — LOCALISÉ (197) : la boucle principale itère for seed → for rejeu_val → for si_val ; les primaires old_mse_brut/new_mse sont émises DANS la boucle cellule via _labo.metrique, tandis que liste_I_s / liste_I_s_corrige sont accumulées HORS de la boucle cellule, au niveau graine. L'identité de I_s entre les 4 cellules à graine fixée ne peut donc pas résulter d'une double différence sur primaires distinctes ⇒ défaut d'implémentation / de point de calcul, PAS un résultat d'interaction nulle (code exécuté _candidat.py, fenêtre 8000–11768, réserve : ligne de formule au-delà de la fenêtre).
- I_s_corrige dans 324 — IDENTIQUE à I_s sur les 60 lignes lues (aucune correction effective) ; decal_term ≡ 0 ⇒ I5 non satisfait.
- Interaction rejeu × SI en RÉTENTION (relue en 198 sur 329) — ESTIMÉE, signe stable, magnitude variable : I_s_cellule positive sur les 16 graines du témoin principal (0.043655 seed 12 → 0.802720 seed 8, facteur ~18) ; moyenne inter-graines +0.3876.
- Interaction rejeu × SI en ACQUISITION (relue en 198 sur 329) — HÉTÉROGÈNE : I_s_new_cellule change de SIGNE entre graines (10 positives / 6 négatives sur 16 : −0.126507 seed 0 … +0.224213 seed 6) ; moyenne +0.0498.
- Conclusion d'axe autorisée par ces deux faits (198) — « interaction CONDITIONNELLE au régime d'acquisition », jamais « interaction positive » (O4 : rétention et acquisition doivent être lues ensemble).
- Incertitude de I_s — NON CALCULÉE à ce jour : une seule valeur par graine (double différence 2×2), donc seule une incertitude INTER-GRAINES (bootstrap) est estimable ; aucun bootstrap exécuté en 198, 199 ni 200 (quota de développement 0, invariant I3).
- Effet net de SI en composition — INDÉTERMINÉ puis REFUSÉ (199) : la rétention est estimée favorable et unanime (16/16 positives), mais l'acquisition est de signe mixte (10+/6−) et le contrôle d'acquisition est ABSENT du banc par conception ; O4 exclut de qualifier cela de gain.
- VERDICT DE CLÔTURE du fil composition rejeu×SI (199, selon I10, écrit d'avance) — **NON MESURÉE** au sens strict d'I10 : critère (a) non satisfait (IC bootstrap non exécuté), critère (b) non tranché (les 16 valeurs sont positives mais l'inférence n'est pas établie), critère (c) non satisfait (I_s_new_cellule contredit le signe de I_s_cellule sur 6/16 graines > 3). Le fil est **DÉCLARÉ CLOS** ; réouverture conditionnée à : dérivée calculée par cellule, contrôle d'identité sur 16/16 graines, témoin modifiant AUSSI I_s_new_cellule, variance inter-graines/inter-cellules séparées, IC bootstrap exécuté et seedé, novelty-check satisfait.
- Pseudo-IC « de main » (199) — INVALIDE_METHODOLOGIQUEMENT : deux intervalles identiques calculés hors outil ne sont pas une convergence indépendante et ne satisfont pas I5 (nombre de rééchantillonnages et graine de bootstrap non publiés ni exécutés).
- Statistique inter-graines de I_s_cellule (199, 16 graines lues) — estimation publiée : 16/16 strictement positives, min 0.043655 (seed 12), max 0.802720 (seed 8), moyenne 0.4066 (lecture du jour ; 0.3876 en 198) ; IQR et médiane NON CERTIFIÉS dans la fenêtre relue. Écartement par le SIGNE (13/13 positives hors s6/s8/s10) — retenu de préférence à un seuil d'« extrême » non formalisé a priori.
- Appariement déclaré du banc 329 (199) — NON DÉMONTRÉ : 56 exemples de rejeu contre 17 paramètres SI, unités hétérogènes ; l'appariement est déclaré, pas démontré. Parler d'« interaction à budget égal » reste donc conditionnel à une analyse d'appariement explicite.
- Statut d'axe de la composition 1 en 200 — CLOS, verdict inchangé : aucune expérience relue en 200 (0 expérience valide relue), donc aucun fait nouveau sur la composition ; les chiffres de 198/199 restent les seuls citables.

## Chapitre 6 — composition KV × rejeu (325, 326)
Structure et fonctionnement : banc KV × rejeu (expériences 325 et 326, EXPERIMENT_VALID, mission 193) ; table KV alimentée en phase 1, gelée en phase 2 ; métriques post-fusion.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ : les MSE primaires varient avec le rejeu mais sont strictement identiques entre kv=0 et kv=1 à rejeu et graine fixés ⇒ aucun effet mesurable de KV.
- old_mse_fusion de 325 comme mesure de rétention — INVALIDE_METHODOLOGIQUEMENT : vaut (1−λ)·y_net + λ·yA avec lam=0.5 si kv, keys=uA, values=yA posés AVANT la phase 1 ⇒ injection d'oracle de A, pas une interaction de mécanismes ; new_mse_fusion pénalisé par construction.
- I_s_fusion (325) et I_s_brut (326) — MORTES : constantes entre cellules (326 : I_s_brut = 0.000037 principal / 0.006142 kv_exacte dans les quatre cellules), cause identifiée = table KV gelée en phase 2.
- Trois affirmations de la mission 194 réfutées par le code — RÉFUTÉES : « K/V jamais mis à jour » (faux, mise à jour en P1, gel en P2) ; « 326 résout O8 » (faux, budget_ecart compare des budgets hétérogènes) ; « seuil absolu de vie gravé a priori » (écarté comme non calibré).
- Composition KV × rejeu — NON TRANCHÉE à ce jour (priorité 1 par bascule du 08/12 ; condition de priorité remplie par la clôture du fil rejeu×SI en 199, mais aucune mesure de composition n'a été produite ; aucune relance en 200, session de désignation sans exécution).

## Chapitre 7 — banc 329 (contrôle de formule de la double différence)
Structure et fonctionnement : banc de contrôle exécuté en mission 197 (expérience 329, EXPERIMENT_VALID, dossier experiences_labo/dev-20261208-120419-455074) relisant la dérivation de la double différence sur 4 cellules rejeu × si, 16 graines, témoins 'principal' et 'figee' ; code exécuté _candidat.py (8798 car.) calculant les dérivées DANS la boucle graine, APRÈS les 4 cellules, à partir des primaires de ces 4 cellules. Boucles for rejeu in (0,1): for si in (0,1) avec old[(rejeu,si)] affecté juste après la mesure ⇒ indexation = ordre d'exécution (vérifié 199).
Propriétés testées et résultats :
- Double différence de 329 — VIVANTE et CORRECTE : le code exécuté contient la formule standard (old(0,0)−old(1,0))−(old(0,1)−old(1,1)) ; la vérification arithmétique sur les données relues reproduit exactement les valeurs publiées (seed 0 : 0.531231 ; seed 12 : 0.043654).
- Identité dérivée↔arithmétique par cellule (contrôle demandé en 198) — DÉJÀ SATISFAITE par 329 : seed 0, (0.768723 − 0.172286) − (0.295267 − 0.230061) = 0.531231 = valeur publiée ; aucune nouvelle exécution n'est nécessaire pour l'établir.
- Reproduction à la main sur les primaires (199) — 15/16 graines reproduites ; ÉCHEC sur seed 8 : 0.891763 recalculé à la main contre 0.802720 publié ⇒ ANOMALIE D'ARTEFACT NON RÉSOLUE (cause non lue : code au-delà de la fenêtre 8000/8798 ou particularité de la graine 8). Les chiffres publiés de seed 8 (maximum et étendue) sont donc conditionnels à cette valeur.
- I_s_cellule de 329 varie entre graines d'un facteur ~18 — VIVANTE ; la « constance ×4 cellules » est la répétition attendue d'une dérivée calculée par graine, PAS une métrique morte. Le diagnostic R211/R212 appliqué à 329 est un FAUX POSITIF.
- Primaires de 329 — VIVANTES : old_mse_brut = 0.768723 / 0.295267 / 0.172286 / 0.230061 à seed 0 (variation ×4 cellules) ; new_mse = 0.121232 / 0.400180 / 0.327848 / 0.480289 à seed 0 — vivante par cellule également.
- diff_simple de 329 — VIVANTE et CORRECTE : 0.596437 = 0.768723 − 0.172286 ; varie d'un facteur ~6 entre graines.
- Témoin 'figee' de 329 — DISCRIMANT (non tautologique) mais NON VALIDANT : 16/16 valeurs négatives (−0.007431 à seed 0 … −0.791586 à seed 14), primaires partagées avec le principal, dérivée distincte. Fait de code établi (199, _candidat.py) : figee réintroduit la faute de point de calcul de 324 (old[(1,1)] réutilisé à la place de old[(0,0)]) ⇒ sa discrimination est programmée par construction ; il démontre que le point de calcul est causalement décisif, il ne valide pas le banc.
- Contrôle d'acquisition dans 329 — ABSENT par conception : figee ne branche pas I_s_new_cellule (documenté dans le code exécuté, 199) ⇒ défaut de conception, non accident ; la composition ne peut donc pas recevoir de verdict de gain net.
- Diagnostic « le défaut est dans la formule de double différence » (Critique t7–t8, étendu par le Concepteur t8 à 329) — RÉFUTÉ et retiré par son auteur.
- Diagnostic « défaut de placement ou d'absence de variance des primaires » — RÉFUTÉ (primaires vivantes ×4 cellules, diff_simple vivante) ; en 198 la variante « corriger le placement pour publier une dérivée variable ×4 cellules » est RÉFUTÉE : une double différence 2×2 n'a qu'une valeur par graine, l'exigence violerait l'arithmétique.
- Critère de réfutation « le témoin figee n'est pas discriminant car diff_simple ne diffère pas du principal » — RÉFUTÉ et retiré par son auteur.
- Critère de clôture « étendue inter-cellules de I_s non nulle » (proposé t1/t2 de 198) — RÉFUTÉ (198) : il déclarerait MORT un banc correct et ferait clore le fil rejeu×SI sur un critère arithmétiquement invalide. Le critère falsifiable correct est l'identité dérivée↔arithmétique par graine (satisfaite) + la variance inter-graines (présente : 0.0437–0.8027).
- Pré-enregistrement de valeurs attendues puis ré-exécution du même banc comme « prédiction falsifiable » — RÉFUTÉ (198) : ce serait un test de reproductibilité de code, pas une mesure d'interaction (anti-entonnoir I2).
- « L'IC bootstrap est structurellement hors d'atteinte » (199) — CONTESTÉ et REFORMULÉ : le quota technique est à 6/6 et un script de ~20 lignes sur metrics.json archivé suffirait ; l'absence d'IC est une décision de cadrage sous I3, PAS une impossibilité technique. proposer_changement_modele n'a pas été invoqué.
- new_mse(si=1) > new_mse(si=0) à rejeu fixé comme preuve d'interaction (199) — ÉCARTÉ : effet marginal de SI, ni substituable ni additionnable à l'interaction.
- Réexamen de 324 et 327 sous la grille « dérivée par graine répétée » — NON TESTÉ (proposé en 197, non revérifié en 200).

## Chapitre 8 — couverture des preuves et statuts
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum.
Propriétés testées et résultats :
- Expériences valides relues en 200 — AUCUNE (0 expérience relue ; la session est une désignation pure, quota de développement 0, sans exécution).
- Expériences valides non relues ni écartées (200) — 83 expériences (66, 67, 68, 69, 70, 72, 73, 74, 75, 79, 80, 81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237, 238, 239, 240, 241, 243, 244, 247, 249, 250, 251, 255, 257, 260, 261, 262, 264, 265, 266, 268, 270, 271, 272, 273, 274, 276, 277, 278, 280, 281, 282, 283, 284, 286, 287, 289, 291, 292, 294, 295, 296, 297, 300, 301, 302, 305, 308, 309, 310, 311, 312, 313, 319, 320, 323, 324, 325, 326, 327, 328, 329) — NON RELUES. Le compte passe de 82 à 83 : 329 y est désormais incluse (relue en 199, non reprise en 200).
- Statuts périmés signalés (200) — 329 déclarée invalide par le Concepteur puis deux fois par la Critique alors que le registre la porte EXPERIMENT_VALID ; INCOHÉRENCE DE STATUT consignée (récurrente depuis 198 : 323, 327, 328, 329).
- SHA256 du manifeste de 329 — NON RELU (199, non repris en 200) : la traçabilité du dossier dev-20261208-120419-455074 est incomplète au sens d'I10 ; les chiffres rapportés restent citables avec dossier, mais sans empreinte vérifiée.
- Novelty-check sourcé — NON SATISFAIT : 11e session consécutive de quota web épuisé (12 échecs Tavily consignés, tours 1 à 4 de 200 : Documentaliste ×2 t1, puis Concepteur/Critique t1, Documentaliste/Concepteur/Critique t2, Documentaliste/Concepteur t3, Documentaliste/Concepteur/Critique t4) ; 0 recherche web aboutie, 0 ressource lue dans la session. Deux références seulement atteignent [URL_OK] (SYNERgy arXiv:2206.04016 ; van de Ven 2020 Nature Communications 11:4069) et restent lu=false — non citables comme preuve. Toute affirmation sur la littérature reste [HYPOTHESE].
- Réconciliation ch. 5 / ch. 7 (199, maintenue) — TRANCHÉE : le ch. 5 décrit 324 (défaut de point de calcul documenté, dérivée morte) ; le ch. 7 décrit 329 (dérivées calculées par graine depuis les 4 primaires, vérifié dans le code exécuté). Formulation retenue : « l'interaction rejeu×SI est ESTIMÉE par 329 (rétention positive 16/16 ; acquisition de signe mixte), elle n'est pas INFÉRÉE ; le défaut de 324 était un défaut d'instrument, non un résultat d'interaction nulle ». La dispersion inter-graines n'est jamais présentée comme un effet inter-cellules.
- Proposition 200 (désignation de la suite) — P1 = NON_CONCLUANTE (12 décisions, la dernière rendue par la Critique) ; FINAL_STATUS = LIVRABLE_OK ; DRIFT_NONE ; 12 contrôles MODEL_OK. Motif du NON_CONCLUANTE : la proposition 201 est produite mais son novelty-check n'est pas sourcé (échec Tavily) ⇒ I2 non satisfait. C'est un résultat négatif propre sur l'instrument de novelty-check, pas une dissimulation.
- Couverture des preuves — N_A au gate (la mission dispense d'exigence de preuve expérimentale), mais la couverture réelle reste dégradée : 83 expériences valides non relues.
- Observations externes en 200 — O1 « partielle » (SYNERgy reste lu=false, exigence de fond intégrée à I2 de la proposition 201 : recadrage sur coût d'état/granularité/interaction KV, jamais le seul sens de l'effet) ; O2, O4, O6, O8 « integree » (marge d'équivalence gravée avant exécution ; rétention et acquisition rapportées ensemble ; composition rejeu×SI ouverte dans la matrice, clos comme fil de mission seulement ; aucune injection d'oracle et formule de budget d'état gravée avant exécution). O5 et O7 non examinées.
