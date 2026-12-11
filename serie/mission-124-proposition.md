# Mission 124 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : La chaîne d'attestation et de lecture du laboratoire est-elle métamorphiquement invariante — deux encodages du même calcul donnent-ils les mêmes valeurs brutes, et tout échec de lecture est-il signalé explicitement, jamais silencieux ?

**Invariants** :
- **I1.** Objet = la chaîne d'attestation/lecture SEULE : (i) vérificateur de contrat à nom EXACT de métrique (R129), (ii) fenêtre de lecture 8000 car. (R125), (iii) plafond d'exécutions (R127), (iv) registre dont le champ de validité embarque son motif. Aucun entraînement de réseau n'est requis.
- **I2.** Chaque relation métamorphique (MR) est jugée contre un **témoin négatif obligatoire** : un calcul volontairement différent doit être DÉTECTÉ. Témoin négatif non détecté ⇒ **NON_TESTÉE**, jamais verte.
- **I3.** AMENDEMENT A : seules MR1a (identité des valeurs brutes sous deux encodages) et MR3 (re-ancrage, graine indépendante du nommage, R118) sont des métriques du banc. MR1b (message d'échec diagnostique) et MR2 (troncature signalée) se tranchent par **double lecture indépendante des retours d'outil**, consignée — JAMAIS en colonne de `metrics.json`.
- **I4.** AMENDEMENT B : le statut de validité de 124 est émis par l'objet étudié ⇒ **le statut seul ne prouve rien**. Preuve = valeurs brutes par graine + message d'échec, lues indépendamment. Critères décisifs en colonnes (R126), code < 8000 car. (R125), variables et témoins en argparse réellement lus.
- **I5.** **NOUVEAU — anti-revendication** : la méthode (testing métamorphique, MT pour implémentations ML) est ÉTABLIE en littérature ([CLAIM_SUPPORTE] arXiv:2002.12543 ; PMC3082144) et **ne peut pas être revendiquée comme nouveauté**. Toute affirmation de nouveauté doit porter sur l'objet précis (chaîne d'attestation d'agent, circularité du statut) et être adossée à un novelty-check exécuté en tâche 1.
- **I6.** DECISION P1 sur sa propre ligne, format exact SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT — justification. Pièce fermée, marqueurs uniques.

**Hors périmètre** : entraînement de réseaux, dose/collapse (fil clos), nouvelle hypothèse hors registre, dépenses externes.

**Ce que vous avez à faire** : 1) **Novelty-check d'abord** : chercher l'antécédent SPÉCIFIQUE (vérificateur à nom exact de métrique, fenêtre de lecture bornée, registre auto-attesté, circularité statut/objet) ; si un antécédent exact existe, recadrer sur les conditions, jamais sur le sens. 2) Lire l'instrument réel : `verifier_fait_interface(plafond_executions)` et `(quota_soumissions)` AVANT d'écrire le contrat ; `decrire_experience`, jamais depuis un nom. 3) Contrat 10 points, **une seule** variable `mr` à 3 valeurs (plan ≤ 7 exécutions) : MR1a (noms plats vs composés : identité des valeurs brutes), MR3 (1 vs 2 témoins, graine fixée indépendamment du nommage), témoin négatif par MR avec `eps = 3 × ecart_inter_graines` **mesuré dans le run** (ε nul ⇒ NON_TESTÉE consignée). 4) `soumettre_developpement`, puis `lire_resultats` par **appel dédié nommant une à une** les colonnes décisives (R129) et `par_graine=true`. 5) MR1b et MR2 : double lecture consignée ; un seul lecteur ⇒ NON_TESTÉE. 6) Rendre P1.

**Contraintes** : quota de développement 3 soumissions maximum ; plafond 10 exécutions par contrat (1 principale + 1 par témoin + 1 par valeur contrastée, doublons retirés) — viser ≤ 7. Toute métrique identique sur toutes les valeurs contrastées exige une explication mécanique, pas une conclusion. Toute valeur d'ordre de grandeur surprenant doit être signalée comme suspecte, jamais citée comme acquise. Aucune affirmation de nouveauté sans source citée.
