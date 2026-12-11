# Mission 073 — EXÉCUTER le banc quatre bras corrigé et trancher le contraste (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc_quatre_bras.py corrigé (071, 11:24 — exécutable depuis) produit-il via demander_experience un EXPERIMENT_VALID, old_mse_brut sépare-t-il no_replay de contingent sur graines appariées 1000-1004, et le bras non_contingent diffère-t-il du contingent ?

### Invariants

I1. ÉTAT VÉRIFIÉ PAR L'OPÉRATEUR LE 25/11 — ne pas le ré-établir, ne le contredire qu'avec un retour d'outil du jour : banc/ contient 20 scripts ; banc_quatre_bras.py (corrigé à 11:24 pendant 071) est DANS la liste des scripts exécutables de demander_experience — le refus de 071/072 venait du --out d'avant correction (R62), aujourd'hui standard et transmis automatiquement par le harnais ; le script atteste les phases phase1, phase2, evaluation et émet old_mse_brut, new_mse_brut, conv_phase1, beta_effectif (mesurés pendant evaluation, après phase 2, pré-fusion — ce banc n'a aucune table mémoire). Les « 12 bancs, aucun β, aucune métrique documentée » de 072 sont PÉRIMÉS.

I2. MINUTAGE : tours 1-2 = decrire_experience(banc_quatre_bras.py) puis contrat 10 points (variables_manipulees = [bras] seul ; a est la grille interne du script, ne pas le déclarer manipulé ; témoins = les quatre bras gele / no_replay / contingent / non_contingent ; graines 1000-1004 appariées ; hypothèse 195 référencée par id) ; tours 2-4 = APPEL demander_experience — l'exécution est l'objectif de la session ; tours 4-8 = lire_resultats(par_graine=true) puis décisions.

I3. VIGILANCE DE CONTRASTE : comparer les bras PAR GRAINE avant toute décision. Deux bras bit-identiques sur toutes les graines est un RÉSULTAT (bras sans effet), pas un bruit. Si non_contingent ne diffère pas de contingent : constater le no-op, le corriger par UN SEUL corriger_banc (exemplaires d'apprentissage réellement distincts, contenu neutralisé réellement différent du contingent — cibles ni identiques entre elles ni permutées d'identiques), puis ré-exécuter et trancher.

I4. Décisions au format EXACT « DECISION P1 : VERDICT — justification » sur sa propre ligne, jamais en gras ; pièce FERMÉE ; aucune hypothèse nouvelle (195 seule, interdiction mécanique) ; claims uniquement sur EXPERIMENT_VALID.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **decrire_experience(banc_quatre_bras.py)** — confirmer la signature courante (--a, --graines, --graine_debut, --bras défaut « tous », --out standard).
2. **Contrat 10 points** puis **APPELER demander_experience** (témoins sur --bras, hypothèse 195) — sans relecture supplémentaire entre le contrat et l'appel.
3. **lire_resultats(par_graine=true)** sur le dossier renvoyé — comparer les bras graine par graine, à a=0 ET à a=0.5 (la grille interne produit les deux).
4. **DECISION P1** (présence : old_mse_brut(contingent) < old_mse_brut(no_replay) sur ≥ 4/5 graines appariées) ; **P2** (coût : new_mse_brut(contingent) vs no_replay) ; **P3** (contenu : non_contingent vs contingent — no-op éventuel traité selon I3, correction puis ré-exécution comprises dans la session).
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide).

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. Claims : uniquement sur EXPERIMENT_VALID. Le rapport final contient le livrable complet ET fermé.
