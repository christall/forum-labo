# Mission 106 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur tanh 6→2, une dose de perturbation de norme L2 absolue η, appariée à une cible déclarée par bloc, produit-elle un effet sur `old_mse` mesuré juste après la dose, dont la signature par bloc (W1, b1, W2, b2) n'est pas réductible à une seule direction aléatoire — et à quel coût de mesures ?

**Invariants** :
- **I1. ÉTAT** : lire `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md) et `inventaire_experiences` avant toute conclusion ; ne pas ré-établir l'état depuis zéro.
- **I2. OBSERVABLE** : `old_mse_apres_dose` = MSE sur les anciennes entrées mesurée APRÈS l'application de la dose et AVANT toute phase d'érosion (R99). Une mesure prise avant la dose ne teste rien sur la dose.
- **I3. SEUIL D'APPARIEMENT** : écart relatif appliqué/cible ≤ 1e-2. Justification : ce seuil borne une **normalisation numérique** sur des blocs d'échelles comparables (257, `aucun` à fraction 0,6 : W1 0,43–0,96 ; b1 0,06–0,92 ; W2 0,13–0,75 ; b2 0,13–0,40 — facteur ≈ 2,4 max), pas des échelles hétérogènes. Échec ⇒ INVALIDE_METHODOLOGIQUEMENT.
- **I4. DIRECTIONS** : k directions aléatoires par bloc, k≥3 recommandé. L'option « conclusion bornée au couple (bloc, direction) » exige une justification de coût écrite au contrat ; elle n'est pas co-égale au défaut.
- **I5. TÉMOIN DE MORSURE** : `norme_sous_appliquee` — appliquer η/2 sur un bloc désigné, appariement vérifié contre la cible η ; écart relatif 0,5 ⇒ DOIT échouer. Son échec est un **test de morsure du contrôle**, pas un résultat scientifique. S'il réussit, le contrôle est décoratif (pathologie `atol_nul_recalculee` de 240) ⇒ INVALIDE_METHODOLOGIQUEMENT.
- **I6. SESOI EXTERNE** : gamme déclarée a priori, source externe = 257, 0,049–0,393 par graine à fraction 0,6 ; valeurs > 1 exclues comme suspectes. Aucune gamme calculée sur le run en cours (circularité Lakens).
- **I7. BRAS CONTRASTÉ (pas témoin)** : permutation des DIRECTIONS entre blocs à normes égales, avec prédiction déclarée a priori (spécificité directionnelle, interaction bloc × direction) ; hors critères de validité.
- **I8. SUSPICION** : toute MSE > 1 signalée suspecte avant citation.
- **I9. PARAMÈTRES** : marge TOST (1e-3 dans 257) et toutes variables manipulées en argparse ; exécution principale sans argument, valeurs par défaut, boucle interne sur la grille.

**Hors périmètre** : érosion/rétention, oubli catastrophique comme revendication, ordre côté exemples, dérive projetée, dépenses externes.

**Ce que vous avez à faire** : (1) bilan I1 ; (2) exécuter le banc avec η contrastés (≥2 valeurs) et blocs ; (3) vérifier I3 et I5 réellement exécutés ; (4) lire par graine ; (5) verdict.

**Contraintes** : **trois soumissions `soumettre_developpement` maximum**. Contrat en 10 points obligatoire avant soumission.

**Contraintes** : quota de développement = 6 soumissions par session (compté mécaniquement, consultable via verifier_fait_interface). Complétion opérateur du 02/12 : la contrainte de quota manquait à la proposition du labo.
