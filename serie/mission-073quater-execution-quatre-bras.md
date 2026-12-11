# Mission 073quater — EXÉCUTER le banc quatre bras (forme de contrat vérifiée) et RENDRE les décisions (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc_quatre_bras.py (format double vérifié) exécuté par demander_experience avec la forme de contrat exacte produit-il un EXPERIMENT_VALID, old_mse_brut sépare-t-il no_replay de contingent sur graines appariées 1000-1004, et non_contingent diffère-t-il du contingent ?

### Invariants

I1. ÉTAT VÉRIFIÉ PAR L'OPÉRATEUR LE 25/11 (après 073/073bis/073ter) : (a) la fusion des ajouts dans demander_experience est corrigée ; (b) le banc écrit le format double canonique (conditions + colonnes racine) — le motif INVALID de 224 venait de la liste nue ; (c) deux exécutions de bout en bout avec contrats 10 points complets ont produit EXPERIMENT_VALID (smokes opérateur, lignes retirées du registre) ; (d) le motif INVALID de 226 venait d'un `poids_concernes` écrit EN PROSE — chaque caractère est traité comme un nom de poids ; (e) le manifeste d'ajouts documente les 5 métriques et 4 limitations. Ne pas ré-établir ces faits.

I2. MINUTAGE ET FORME DE CONTRAT : tours 1-2 = decrire_experience(banc_quatre_bras.py) puis contrat 10 points avec les formes EXACTES suivantes — phases : phase1 et phase2 avec `poids_concernes` = LISTE ["W", "b"] (jamais une chaîne de prose), evaluation avec liste vide [] ; variables_manipulees = [bras] seul ; témoins = gele / no_replay / contingent / non_contingent ; graines 1000-1004 appariées ; hypothèse 195 par id ; métriques déclarées = old_mse_brut, new_mse_brut, conv_phase1, beta_effectif ; CHAQUE prédiction falsifiable cite une métrique déclarée ; tours 2-4 = APPEL demander_experience — l'exécution est l'objectif ; tours 4-8 = lire_resultats(par_graine=true) puis décisions.

I3. VIGILANCE DE CONTRASTE : comparer les bras PAR GRAINE avant toute décision. Conduire P1 sur a=0 D'ABORD (à a=0.5, no_replay sature près du plafond ~4 : le contraste de présence y est confondu — constat de la 073ter) ; gele est le plancher de référence (0 pas en phase 2). Deux bras bit-identiques sur toutes les graines est un RÉSULTAT (bras sans effet), pas un bruit. Pour P3 : non_contingent est ANTI-contingent (cibles négatées) — P3 conclut sur l'effet d'une direction opposée, pas d'un contenu neutre ; les normes diffèrent (R61), l'écrire dans la pièce. Limite connue à mentionner si elle borne une conclusion : les 8 exemplaires de chaque tâche sont identiques.

I4. DÉCISIONS OBLIGATOIRES : format EXACT « DECISION P1 : VERDICT — justification » sur sa propre ligne, jamais en gras. Un verdict NON_CONCLUANTE ou INVALIDE_METHODOLOGIQUEMENT fondé sur un retour d'outil du jour est une décision COMPLÈTE — ne JAMAIS laisser P1/P2/P3 sans décision. Pièce FERMÉE produite dans tous les cas. Aucune hypothèse nouvelle (195 seule, interdiction mécanique) ; claims uniquement sur EXPERIMENT_VALID.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **decrire_experience(banc_quatre_bras.py)** — confirmer la signature et les métriques documentées.
2. **Contrat 10 points** (formes exactes de I2) puis **APPELER demander_experience** (témoins sur --bras, hypothèse 195) — sans relecture supplémentaire entre le contrat et l'appel.
3. **lire_resultats(par_graine=true)** sur le dossier renvoyé — comparer les bras graine par graine, à a=0 ET à a=0.5.
4. **DECISION P1** (présence : old_mse_brut(contingent) < old_mse_brut(no_replay) sur ≥ 4/5 graines appariées, conduit sur a=0 d'abord, gele en plancher) ; **P2** (coût : new_mse_brut(contingent) vs no_replay) ; **P3** (contenu : non_contingent vs contingent) — TOUJOURS les trois, au format exact, quel que soit le statut de l'exécution.
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide).

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. Claims : uniquement sur EXPERIMENT_VALID. Le rapport final contient le livrable complet ET fermé, ET les trois décisions P1/P2/P3.
