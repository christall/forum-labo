# SYNTHESE-TECHNIQUE — état après mission 201 (session LIVRABLE_OK)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (travaux des missions antérieures, cf. archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (expériences antérieures, registre).
- Composition KV×rejeu — NON TESTÉE sur ce montage précis ; le banc dédié 330 (chapitre 9) est INVALIDE_METHODOLOGIQUEMENT et ne tranche rien (voir chapitres 6 et 9).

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
- Incertitude de I_s — NON CALCULÉE à ce jour : une seule valeur par graine (double différence 2×2), donc seule une incertitude INTER-GRAINES (bootstrap) est estimable ; aucun bootstrap exécuté en 198, 199, 200 ni 201 (quota de développement 0 en 200 ; en 201 la soumission unique a été consacrée au banc KV×rejeu).
- Effet net de SI en composition — INDÉTERMINÉ puis REFUSÉ (199) : la rétention est estimée favorable et unanime (16/16 positives), mais l'acquisition est de signe mixte (10+/6−) et le contrôle d'acquisition est ABSENT du banc par conception ; O4 exclut de qualifier cela de gain.
- VERDICT DE CLÔTURE du fil composition rejeu×SI (199, selon I10, écrit d'avance) — **NON MESURÉE** au sens strict d'I10 : critère (a) non satisfait (IC bootstrap non exécuté), critère (b) non tranché (les 16 valeurs sont positives mais l'inférence n'est pas établie), critère (c) non satisfait (I_s_new_cellule contredit le signe de I_s_cellule sur 6/16 graines > 3). Le fil est **DÉCLARÉ CLOS** ; réouverture conditionnée à : dérivée calculée par cellule, contrôle d'identité sur 16/16 graines, témoin modifiant AUSSI I_s_new_cellule, variance inter-graines/inter-cellules séparées, IC bootstrap exécuté et seedé, novelty-check satisfait.
- Pseudo-IC « de main » (199) — INVALIDE_METHODOLOGIQUEMENT : deux intervalles identiques calculés hors outil ne sont pas une convergence indépendante et ne satisfont pas I5 (nombre de rééchantillonnages et graine de bootstrap non publiés ni exécutés).
- Statistique inter-graines de I_s_cellule (199, 16 graines lues) — estimation publiée : 16/16 strictement positives, min 0.043655 (seed 12), max 0.802720 (seed 8), moyenne 0.4066 (lecture du jour ; 0.3876 en 198) ; IQR et médiane NON CERTIFIÉS dans la fenêtre relue. Écartement par le SIGNE (13/13 positives hors s6/s8/s10) — retenu de préférence à un seuil d'« extrême » non formalisé a priori.
- Appariement déclaré du banc 329 (199) — NON DÉMONTRÉ : 56 exemples de rejeu contre 17 paramètres SI, unités hétérogènes ; l'appariement est déclaré, pas démontré. Parler d'« interaction à budget égal » reste donc conditionnel à une analyse d'appariement explicite.
- Statut d'axe de la composition 1 — CLOS, verdict inchangé en 200 et en 201 : aucune expérience relue en 201 sur ce fil ; les chiffres de 198/199 restent les seuls citables.

## Chapitre 6 — composition KV × rejeu (325, 326, puis 330)
Structure et fonctionnement : banc KV × rejeu (expériences 325 et 326, EXPERIMENT_VALID, mission 193) ; table KV alimentée en phase 1, gelée en phase 2 ; métriques post-fusion. La mission 201 a produit un troisième banc (330) destiné à lever le gel de P2 et à mesurer la composition en rétention et en acquisition ; son statut est INVALIDE_METHODOLOGIQUEMENT (voir chapitre 9).
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ : les MSE primaires varient avec le rejeu mais sont strictement identiques entre kv=0 et kv=1 à rejeu et graine fixés ⇒ aucun effet mesurable de KV.
- old_mse_fusion de 325 comme mesure de rétention — INVALIDE_METHODOLOGIQUEMENT : vaut (1−λ)·y_net + λ·yA avec lam=0.5 si kv, keys=uA, values=yA posés AVANT la phase 1 ⇒ injection d'oracle de A, pas une interaction de mécanismes ; new_mse_fusion pénalisé par construction.
- I_s_fusion (325) et I_s_brut (326) — MORTES : constantes entre cellules (326 : I_s_brut = 0.000037 principal / 0.006142 kv_exacte dans les quatre cellules), cause identifiée = table KV gelée en phase 2.
- Trois affirmations de la mission 194 réfutées par le code — RÉFUTÉES : « K/V jamais mis à jour » (faux, mise à jour en P1, gel en P2) ; « 326 résout O8 » (faux, budget_ecart compare des budgets hétérogènes) ; « seuil absolu de vie gravé a priori » (écarté comme non calibré).
- Composition KV × rejeu sur 325/326 — NON TRANCHÉE : aucune de ces deux expériences ne mesure la composition (dérivées mortes, facteur KV inerte sur les primaires).
- Acquisition sous 330 (banc 201, 16 graines, lecture par graine, 60/80 lignes) — DÉGRADÉE PAR CHAQUE FACTEUR SÉPARÉMENT, de façon homogène : sur les 16 paires kv0rej0/kv1rej0 aucune inversion, `new_mse` dégradée 16/16 (seed 0 : 0.023389 → 0.4676 ; seed 14 : 0.0430 → 1.7046) ; sur les 16 paires kv0rej0/kv0rej1 également 16/16 dégradées (seed 0 : 0.023389 → 0.270015 ; seed 8 : 0.034071 → 0.892556). Trois fenêtres indépendantes (Concepteur t5, Critique t5, Documentaliste t6) publient les mêmes paires — réserve : 60/80 lignes lues.
- Conséquence O4 sur 330 — AUCUN BÉNÉFICE NET REVENDICABLE : puisque l'acquisition est dégradée par chaque facteur séparément et de façon homogène, même une interaction vivante en rétention ne pourrait pas être qualifiée de gain (I8 : un gain de rétention payé en acquisition n'est pas un gain).
- Composition KV × rejeu après la mission 201 — TOUJOURS OUVERTE (I10) : 330 est INVALIDE_METHODOLOGIQUEMENT, le verdict invalide une preuve, il ne prouve pas l'absence d'effet KV×rejeu. Preuve manquante : un banc séparant les trois mécanismes confondus de 330.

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
- Réexamen de 324 et 327 sous la grille « dérivée par graine répétée » — NON TESTÉ (proposé en 197, non revérifié en 200 ni 201).

## Chapitre 8 — banc 330 : composition KV × rejeu, table non gelée en P2 (mission 201)
Structure et fonctionnement : banc 2×2 kv × rejeu, 16 graines appariées, dossier experiences_labo/dev-20261208-132629-342042, exécuté en mission 201 sous contrat 10 points. Objectif : mesurer la composition KV×rejeu avec table KV mise à jour en P1 et NON gelée en P2, sans terme d'oracle `yA` dans la cellule principale, avec au moins un témoin déclaré au contrat, dérivée (double différence) calculée dans la boucle cellule, et identité arithmétique par graine comme critère d'acceptation (I6). Lecture : 60/80 lignes par graine.
Propriétés testées et résultats :
- Statut de l'expérience 330 — INVALIDE_METHODOLOGIQUEMENT (décision P1 finale, rendue par la Critique) : la session conclut sur un instrument non conforme, sans aucune expérience valide relue (liste relue = []).
- Témoin déclaré au contrat et effectivement exécuté (I5) — NON SATISFAIT : le registre porte `témoins : —` et `lire_resultats` ne rend aucun témoin ; le fait de code « témoin écrit dans `lignes` » est exact mais l'inférence d'acceptation est fausse. Requalifié : témoin « non déclaré au contrat ET illisible » (formulation Critique retenue). Deux lectures du fait d'inventaire restent non départagées : vérificateur aveugle à un témoin `kv=2` hors grille, ou témoin non « exécuté » au sens du contrat.
- Identité arithmétique par graine comme critère d'acceptation (I6) — NON ÉTABLIE comme certifiant la mesure : l'identité est reproduite sur un artefact, pas sur une variation inter-cellules ; réserve de périmètre maintenue, non tranchée.
- Facteur `kv` — NON IDENTIFIÉ (non-conformité d'identification) : le code fait un append de slots, ni gel ni gradient ; « la table est écrite deux fois, ni gelée ni mise à jour » n'est PAS une violation prouvée d'I3 (affirmation retirée par son auteur). Trois mécanismes restent confondus dans 330.
- Métriques primaires de 330 (`old_mse_brut`, `new_mse`) — VIVANTES et discriminantes : `new_mse` dégradée 16/16 par chacun des deux facteurs pris séparément (voir chapitre 6) ; `old_mse_brut` varie par cellule.
- Métrique dérivée d'interaction de 330 — NON PUBLIÉE / NON RENDUE : `_labo.serie('derivations')` n'est pas appelé ⇒ la dérivée n'est pas exposée dans l'évidence ; aucune valeur d'interaction n'est citable.
- Contrôle d'ordre de grandeur de `new_mse` — PLAUSIBLE, NON BORNÉ : valeurs jusqu'à ~1.70 pour des cibles de variance ~1 ; aucune borne n'est gravée au contrat, le contrôle relève du jugement, pas d'un critère inscrit.
- Moment de mesure de `old_mse_brut` — CONFORME : le code la mesure APRÈS P2 (fait lu) ; la mise en garde de la Critique t6 est LEVÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ (Documentaliste t8, repris par Critique t8 et Concepteur t8) : même fichier, même fenêtre ⇒ un seul raisonnement répété ; la confiance vient du déterminisme du code, pas du nombre d'agents.
- « Le report de la soumission est une impossibilité » — RÉFUTÉ : 5 soumissions restaient disponibles (quota 1/6) ; le report est un choix défendable, non une impossibilité. Désaccord Critique/Concepteur consigné, non masqué.
- Conclusion autorisée sur la composition KV×rejeu — AUCUNE : l'échec est un résultat négatif propre sur l'INSTRUMENT (I10), jamais publié comme « interaction nulle » sur l'hypothèse de composition. La composition rejeu×SI reste OUVERTE dans la matrice (O6) ; KV×rejeu change l'ordre, pas le statut.
- Conditions d'acceptabilité d'une 202 (posées, NON TESTÉES) — alternatives à tester, pas résultats : séparer `gamma` ; ne pas réécrire la table post-P2 ; rendre `budget_kv` variable selon `kv` ; rendre le témoin lisible et déclaré au contrat ; appeler `_labo.serie('derivations')`.

## Chapitre 9 — couverture des preuves et statuts
Structure et fonctionnement : inventaire de re-lecturabilité des artefacts EXPERIMENT_VALID via les outils du forum.
Propriétés testées et résultats :
- Expériences valides relues en 201 — AUCUNE (liste relue = []) : la session conclut sur un instrument non conforme, sans validation par relecture indépendante d'une expérience valide.
- Expériences valides non relues ni écartées (201) — 83 expériences (66, 67, 68, 69, 70, 72, 73, 74, 75, 79, 80, 81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237, 238, 239, 240, 241, 243, 244, 247, 249, 250, 251, 255, 257, 260, 261, 262, 264, 265, 266, 268, 270, 271, 272, 273, 274, 276, 277, 278, 280, 281, 282, 283, 284, 286, 287, 289, 291, 292, 294, 295, 296, 297, 300, 301, 302, 305, 308, 309, 310, 311, 312, 313, 319, 320, 323, 324, 325, 326, 327, 328, 329) — NON RELUES.
- Statut périmé signalé (201) — expérience 330 déclarée invalide par le Concepteur (×7), la Critique (×7) et le Documentaliste (×6) alors que le registre la porte EXPERIMENT_VALID ; INCOHÉRENCE DE STATUT consignée, récurrente depuis 198 (323, 327, 328, 329, 330).
- Novelty-check sourcé (I2) — NON SATISFAIT : quota web épuisé (incident Tavily au tour 1, 14e session consécutive) ; 0 recherche aboutie, 0 ressource proposée, aucune ressource `lu=true`. Le fait NÉGATIF est consigné comme résultat vérifiable : aucune source lue sur KV×rejeu dans les archives. Toute affirmation sur la littérature reste [HYPOTHESE] ; le risque O1 (SYNERgy 2022, rejeu×consolidation) reste non levé et ne s'applique qu'à la théorie, pas à la mesure instrumentale.
- Abandon de la lecture « métaphore cérébrale » (201) — ACTÉ : aucune métrique de 330 ne mesure un processus cérébral ; « mémoire KV » et « rejeu » sont des étiquettes d'implémentation.
- Inférence vérifiée (201) — l'acquisition est dégradée par chaque facteur séparément, de façon homogène sur les 16 graines ; aucun bénéfice net ne peut être revendiqué (I8), même si l'interaction était vivante. Résolution : trois fenêtres (Documentaliste t6, Critique t5, Concepteur t5) publient les mêmes paires, réserve 60/80 lignes.
- Réconciliation ch. 6 / ch. 8 (201) — TRANCHÉE : 325/326 mesurent un banc à table gelée et dérivées mortes ; 330 lève le gel mais reste INVALIDE_METHODOLOGIQUEMENT (témoin non déclaré/lisible, facteur `kv` non identifié, dérivée non rendue). Aucune des trois expériences ne tranche la composition.
- Proposition 201 (exécution) — P1 = INVALIDE_METHODIQUEMENT dans sa version finale (24 décisions : 4 NON_CONCLUANTE puis 20 INVALIDE_METHODOLOGIQUEMENT) ; FINAL_STATUS = LIVRABLE_OK ; DRIFT_NONE ; 67 appels, 0.5475 USD ; 1 soumission consommée (quota 1/6).
- Limites du garde (201) — modèle canonique construit en mode dégradé (CANONICAL_MODEL_INVALID au démarrage : 6 acteurs bruités retirés) ⇒ garde peu puissant, violations subtiles possibles ; couverture des preuves N_A au gate (mission dispensée d'exigence de preuve expérimentale).
