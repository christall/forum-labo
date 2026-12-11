# Mission 145 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (145)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : À ‖δ‖/‖W_pre‖ égal par bloc, la loi de dose intra-modèle (dose concentrée sur un bloc vs répartie uniformément) produit-elle des effets différents sur la performance d'une sonde réentraînée, et la différence persiste-t-elle en régime de dose extrême ?

**Invariants** :
- **I1**. ÉTAT = LES SOURCES VIVANTES : lire `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md) et `inventaire_experiences` AVANT toute conclusion ; ne pas ré-établir l'état depuis zéro.
- **I2**. NORME DÉCLARÉE : ‖·‖ = **Frobenius**, choix déclaré et non neutre (2310.17813 : « the Frobenius norm is deceptive ») ; la **norme de référence** (Frobenius vs spectrale) n'est PAS testée ici et va aux restes ouverts. Égalisation : ‖δ‖/‖W_pre‖ égalisé par bloc.
- **I3**. ORDRE PRESCRIT (vérifiable sur le code exécuté) : mesurer ‖W_pre‖ par graine **AVANT toute écriture**, puis calculer la dose de W2, puis appliquer. W1 et W2 sont des tenseurs distincts ; le point de défaillance est le *moment* de lecture, pas l'ordre inter-blocs.
- **I4**. COVARIABLE ‖a_pre‖ : publier ‖a_pre‖ par bloc et par graine comme covariable d'interprétation. Un écart persistant à rapport égal **n'est pas automatiquement** « identité de bloc » : tiers possible = échelle d'entrée (plausible, non établi ; ni hypothèse concurrente ni covariable silencieuse) → restes ouverts.
- **I5**. FENÊTRE DE DOSE : la grille inclut **au moins un point en régime extrême** en plus du régime modéré ; la position exacte du régime extrême n'est pas chiffrée (lecture partielle de 2608.01624, Fig. 4) → restes ouverts. Arbitrage déclaré : un point extrême, graines maintenues (pas d'extension d'un ordre de grandeur).
- **I6**. SORTIES PRÉ-DÉCLARÉES en forme négative : toute absence s'écrit « non détecté(e) à la résolution de mesure employée (k graines, seuil fixé) », jamais « absent(e) ».

**Hors périmètre** : preuve d'identité bit-à-bit, généralisation hors du petit modèle, norme spectrale comme référence, statut de b1 (plancher vs mort).

**Ce que vous avez à faire** : (1) lire les sources vivantes et l'inventaire ; (2) formuler l'hypothèse testable (loi de dose intra-modèle à rapport égal) ; (3) rédiger le contrat en 10 points avec variables manipulées (bloc ciblé, fenêtre de dose ≥2 valeurs dont un point extrême, graines), témoins mécaniques, métriques avec leur **moment** de mesure ; (4) soumettre le développement via `soumettre_developpement` (argparse pour chaque variable/témoin, `_labo.phase(...)`, métriques dans `metrics.json`) ; (5) relire les résultats avec `lire_resultats` avant toute conclusion chiffrée.

**Contraintes** : **quota de développement : 3 soumissions maximum pour cette session** (comptées mécaniquement, tout appel à l'agent de développement consomme 1 soumission même rejeté par le contrôle statique) ; aucune nouvelle hypothèse hors registre ; sources [SOURCE_LUE]/[CLAIM_SUPPORTE] seulement.

**Sources du novelty-check** (déjà établi / ouvert / écarté sans preuve) : 2608.01624 [CLAIM_SUPPORTE] — indifférence à la direction à normes appariées **dans le régime modéré** (déjà établi) ; Sharma WACV 2024 [CLAIM_SUPPORTE] et Tirer & Bruna ICML 2023 [CLAIM_SUPPORTE] — bornes de perturbation et sélection, pas la loi de dose intra-modèle (ouvert) ; 2310.17813 [CLAIM_SUPPORTE] — norme de Frobenius trompeuse (déjà établi, fonde I2). Le tiers saliency/échelle d'entrée : plausible, non établi pour notre régime — écarté sans preuve, inscrit aux restes ouverts.

**Cette mission sert la finalité parce que** : elle teste un mécanisme de crédit synaptique — comment la *répartition* d'une perturbation de poids à budget égal change ce que le réseau calcule — au lieu d'affiner l'instrumentation du laboratoire.

**Restes ouverts** : (a) norme de référence (Frobenius vs spectrale) ; (b) statut de b1 (plancher vs mort, tranchable par ‖W_post − W_pre‖ seulement) ; (c) forme de la loi (seuil/falaise/monotonie) ; (d) généralité hors du petit modèle ; (e) échelle d'entrée comme tiers possible de l'« identité du bloc » ; (f) position exacte du régime extrême.
