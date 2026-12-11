# Mission 073bis — EXÉCUTER le banc quatre bras (interface corrigée) et trancher le contraste (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc_quatre_bras.py (restauré 071, non_contingent corrigé) exécuté par demander_experience produit-il un EXPERIMENT_VALID, old_mse_brut sépare-t-il no_replay de contingent sur graines appariées 1000-1004, et non_contingent diffère-t-il du contingent ?

### Invariants

I1. ÉTAT VÉRIFIÉ PAR L'OPÉRATEUR LE 25/11 (après 073, ne pas le ré-établir) : la contradiction d'interface documentée en 073 (decrire listait le banc, demander le refusait) est CORRIGÉE — demander_experience fusionne désormais le manifeste d'ajouts du thème, vérifié par une exécution réelle de l'outil sur ce banc. Le banc a été RESTAURÉ en version 071 (11:24) car la réécriture de 073 confondait β et a (contraste mort à a=0) et enveloppait metrics.json — l'ancienne réécriture est archivée dans banc/archives/. L'opérateur a appliqué UN correctif : non_contingent utilise les cibles NÉGATÉES (le reversed() d'avant était un no-op sur cibles identiques). Le banc s'exécute par l'outil, atteste phase1/phase2/evaluation et émet old_mse_brut, new_mse_brut, conv_phase1, beta_effectif ; grille interne a ∈ {0.0, 0.5} (--a n'est pas à déclarer) ; --out transmis par le harnais.

I2. MINUTAGE : tours 1-2 = decrire_experience(banc_quatre_bras.py) puis contrat 10 points (variables_manipulees = [bras] seul ; témoins = gele / no_replay / contingent / non_contingent ; graines 1000-1004 appariées ; hypothèse 195 référencée par id) ; tours 2-4 = APPEL demander_experience — l'exécution est l'objectif de la session ; tours 4-8 = lire_resultats(par_graine=true) puis décisions.

I3. VIGILANCE DE CONTRASTE : comparer les bras PAR GRAINE avant toute décision. Deux bras bit-identiques sur toutes les graines est un RÉSULTAT (bras sans effet), pas un bruit. Si un bras de contenu est un no-op : le corriger par UN SEUL corriger_banc puis ré-exécuter. Limite connue de ce banc, à mentionner dans la pièce si elle borne une conclusion : les 8 exemplaires de chaque tâche sont identiques (le rejeu est une direction constante par tâche).

I4. Décisions au format EXACT « DECISION P1 : VERDICT — justification » sur sa propre ligne, jamais en gras ; pièce FERMÉE ; aucune hypothèse nouvelle (195 seule, interdiction mécanique) ; claims uniquement sur EXPERIMENT_VALID.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **decrire_experience(banc_quatre_bras.py)** — confirmer la signature courante (--a, --graines, --graine_debut, --bras défaut « tous », --out).
2. **Contrat 10 points** puis **APPELER demander_experience** (témoins sur --bras, hypothèse 195) — sans relecture supplémentaire entre le contrat et l'appel.
3. **lire_resultats(par_graine=true)** sur le dossier renvoyé — comparer les bras graine par graine, à a=0 ET à a=0.5.
4. **DECISION P1** (présence : old_mse_brut(contingent) < old_mse_brut(no_replay) sur ≥ 4/5 graines appariées) ; **P2** (coût : new_mse_brut(contingent) vs no_replay) ; **P3** (contenu : non_contingent vs contingent).
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide).

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. Claims : uniquement sur EXPERIMENT_VALID. Le rapport final contient le livrable complet ET fermé.
