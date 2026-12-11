# Mission 073ter — EXÉCUTER le banc quatre bras (format vérifié) et RENDRE les décisions (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le banc_quatre_bras.py (format double vérifié) exécuté par demander_experience produit-il un EXPERIMENT_VALID, old_mse_brut sépare-t-il no_replay de contingent sur graines appariées 1000-1004, et non_contingent diffère-t-il du contingent ?

### Invariants

I1. ÉTAT VÉRIFIÉ PAR L'OPÉRATEUR LE 25/11 (après 073 et 073bis) : (a) la fusion des ajouts dans demander_experience est corrigée ; (b) le banc écrit désormais le format double canonique (enregistrements dans « conditions » + colonnes racine — celui des expériences 66-69) : le motif INVALID de 224 (« métriques absentes des artefacts ») venait de la liste nue, le vérificateur ne lit que les clés racine d'un dict ; (c) une exécution de bout en bout avec un contrat 10 points complet a produit EXPERIMENT_VALID (smoke opérateur, ligne retirée du registre) ; (d) le manifeste d'ajouts documente maintenant les 5 métriques et 4 limitations du banc — lire decrire_experience avant le contrat. Ne pas ré-établir ces faits.

I2. MINUTAGE : tours 1-2 = decrire_experience(banc_quatre_bras.py) puis contrat 10 points — variables_manipulees = [bras] seul ; témoins = gele / no_replay / contingent / non_contingent ; graines 1000-1004 appariées ; hypothèse 195 par id ; métriques déclarées = old_mse_brut, new_mse_brut, conv_phase1, beta_effectif ; CHAQUE prédiction falsifiable cite une métrique déclarée (contrôle mécanique) ; tours 2-4 = APPEL demander_experience — l'exécution est l'objectif ; tours 4-8 = lire_resultats(par_graine=true) puis décisions.

I3. VIGILANCE DE CONTRASTE : comparer les bras PAR GRAINE avant toute décision. Deux bras bit-identiques sur toutes les graines est un RÉSULTAT (bras sans effet), pas un bruit. Précision de lecture pour P3 : non_contingent est ANTI-contingent (cibles négatées, signe opposé) — P3 conclut sur l'effet d'une direction opposée, pas d'un contenu neutre ; après phase 1 le gradient contingent est quasi nul et l'anti-contingent proche de 2y(1-o²) : les normes diffèrent (R61), l'écrire dans la pièce. Limite connue à mentionner si elle borne une conclusion : les 8 exemplaires de chaque tâche sont identiques (rejeu = direction constante par tâche).

I4. DÉCISIONS OBLIGATOIRES : format EXACT « DECISION P1 : VERDICT — justification » sur sa propre ligne, jamais en gras. Un verdict NON_CONCLUANTE ou INVALIDE_METHODOLOGIQUEMENT fondé sur un retour d'outil du jour est une décision COMPLÈTE — ne JAMAIS laisser P1/P2/P3 sans décision (défaut de la 073bis). Pièce FERMÉE produite dans tous les cas, même à verdict négatif. Aucune hypothèse nouvelle (195 seule, interdiction mécanique) ; claims uniquement sur EXPERIMENT_VALID.

### Hors périmètre

soumettre_developpement, nouvelles hypothèses, correction des bancs certifiés de l'étape 1, dépenses externes.

## Ce que vous avez à faire

1. **decrire_experience(banc_quatre_bras.py)** — confirmer la signature et les métriques documentées.
2. **Contrat 10 points** puis **APPELER demander_experience** (témoins sur --bras, hypothèse 195) — sans relecture supplémentaire entre le contrat et l'appel.
3. **lire_resultats(par_graine=true)** sur le dossier renvoyé — comparer les bras graine par graine, à a=0 ET à a=0.5.
4. **DECISION P1** (présence : old_mse_brut(contingent) < old_mse_brut(no_replay) sur ≥ 4/5 graines appariées) ; **P2** (coût : new_mse_brut(contingent) vs no_replay) ; **P3** (contenu : non_contingent vs contingent) — TOUJOURS les trois, au format exact, quel que soit le statut de l'exécution.
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide).

## Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. Claims : uniquement sur EXPERIMENT_VALID. Le rapport final contient le livrable complet ET fermé, ET les trois décisions P1/P2/P3.
