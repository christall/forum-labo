# SYNTHESE-TECHNIQUE — état après mission 197 (tour 7, Critique)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (travaux des missions antérieures, cf. archives).
Propriétés testées et résultats : conservation d'état par fusion KV — VALIDÉ (expériences antérieures, registre) ; composition KV×rejeu — NON TESTÉE (priorité 1 conditionnelle, observation O6).

## Chapitre 2 — linéaires des pilotes B/C
Structure et fonctionnement : réseaux linéaires des pilotes B et C, protocoles d'oubli catastrophique séquentiel.
Propriétés testées et résultats : oubli catastrophique sous entraînement séquentiel — VALIDÉ (pilotes B/C, archives) ; protection par rejeu contingent seul — VALIDÉ (228, 294) ; importance paramétrique type SI seule — VALIDÉ (295) mais NON INTERPRÉTABLE.

## Chapitre 3 — LIF 64
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats : propriétés de la couche LIF isolée — résultats consignés dans les archives ; aucune composition testée à ce jour — NON TESTÉE.

## Chapitre 4 — bancs historiques recherche-ia
Structure et fonctionnement : bancs historiques de la série recherche-ia (grilles factorielles, témoins).
Propriétés testées et résultats : fil dose/collapse — RÉFUTÉ comme voie (clôture restreinte à W1, W2 non testé, décision 272) ; fil audit contrat↔metrics.json — CLOS (quatre missions, 284/286/287/289 VALID, 285/288 INVALID).

## Chapitre 5 — composition rejeu contingent × importance paramétrique (SI), P=17
Structure et fonctionnement : réseau tanh 6→2→1 (P=17 : W1(6,2), b1(2), W2(2,1), b2(1)), MSE, SGD manuel lr=0.05, phase A = 200 pas sur le domaine A, ancrage des poids si si=1, phase B = 200 pas sur le domaine B avec rejeu contingent (mini-batch de 8 tiré dans A) si rejeu=1 et pénalité SI (Omega = somme des grad² + xi, lmb=0.5) si si=1, puis phase neutre de mesure (old_mse_brut sur A, new_mse sur B). Grille 2×2 (rejeu × si) × 16 graines.
Propriétés testées et résultats :
- Métrique d'interaction I_s (double différence des old_mse_brut) dans 324 — MORTE : identique sur les 4 cellules à graine fixée alors que les primaires varient (60/64 lignes lues). INVALIDE comme mesure d'interaction.
- Métrique d'interaction recalculée DANS la boucle cellule (327) — MORTE à nouveau : deux formules distinctes (I_s_cellule, I_s_new_cellule) également constantes ×4 cellules à graine fixée, primaires vivantes (seed 0 : old_mse_brut = 0.769/0.295/0.172/0.230). Le placement temporel de la mesure est donc réfuté comme cause unique.
- Témoin de régression 'figee' dans 327 — NON EXÉCUTÉ (0 témoin à l'inventaire) : le contrat déclarait deux témoins, l'exécution principale n'a lancé que le default 'principal'. 327 ne peut donc pas départager placement vs formule.
- Contrôle de vivacité à deux niveaux (328, EXPERIMENT_VALID) — INVALIDE_METHODOLOGIQUEMENT pour l'objectif visé : le code exécuté écrit toutes les métriques (old_mse_brut, new_mse, diff_simple, diff_simple_si, I_s_cellule, I_s_new_cellule, vivacite_controle) dans les lignes par graine, mais metrics.json n'expose que les champs d'identité (temoin_nom, seed, temoin). Le témoin 'figee' est bien exécuté (80 lignes temoin=1), mais la formule du témoin est écrite en dur comme identité nulle : I_s_cellule = (x−x)−(x−x) = 0, donc le témoin ne reproduit PAS la faute de 324 et ne peut pas discriminer. Aucune métrique de résultat n'est relisible : 328 ne peut étayer aucune conclusion sur la vivacité de la dérivée.
- Interaction rejeu × SI — NON MESURÉE à ce jour : aucune métrique d'interaction vivante n'a été publiée dans un artefact relisible.
