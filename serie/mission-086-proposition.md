# Mission 086 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (086)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : À coût de mise à jour instrumenté au point d'application (opérations réellement appliquées aux poids, par bloc), la protection des anciennes clés par rejeu à cible distillée dépend-elle de la dose de rejeu selon une loi que la règle de cible seule ne prédit pas — et cette loi est-elle identifiable sur un design sans cellule dupliquée ?

**Invariants** :
- **I1.** ÉTAT = SOURCES VIVANTES : `lire_archives(SYNTHESE-TECHNIQUE.md)` (chap. 6 et 7), puis `SYNTHESE-BANALISEE.md`, puis `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro.
- **I2.** AVANT CODAGE : lister les paires de bras supposées distinctes **et le mécanisme** qui les distingue ; deux bras partageant le même ternaire de conditions sont un doublon (leçon 240).
- **I3.** COÛT HONNÊTE : nombre d'opérations élémentaires **effectivement appliquées aux poids** au point d'application (ni compteur de boucle ni compteur de lectures) ; doit varier avec la dose et être rendu par `lire_resultats`.
- **I4.** MÉTRIQUES : `old_mse_brut` (pré-fusion) mesurée **après** la phase de rejeu, par graine ; `cout_ops` par bras et par graine, **reporté à côté de chaque point de la loi** ; `delta_par_bloc` (W1, b1, W2, b2) exposé séparément.
- **I5.** TÉMOINS non dupliqués : `gele` (plancher) et `sans_rejeu` (nouveaux seuls) doivent différer par construction — sinon n'en garder qu'un et le déclarer.
- **I6.** Toute borne d'équivalence (atol) doit être **falsifiable** : inférieure à l'étendue dynamique observée de la métrique (R91).
- **I7.** COLINÉARITÉ DOSE/COÛT DÉCLARÉE : la dose est le facteur manipulé ; l'appariement entre bras règle × support est « présentations égales » (pas « coût égal » — R87) ; `cout_ops` est une métrique de contrôle mesurée, et tout écart de `cout_ops` entre bras à dose égale est un résultat. **Prédiction falsifiable** : si la protection n'est qu'une fonction de `cout_ops`, `old_mse_brut` s'effondre sur une seule courbe quand les bras sont tracés contre `cout_ops` ; l'absence de cet effondrement réfute la réduction au coût.
- **I8.** Verdict SOUTENUE / REFUTEE / NON_CONCLUANTE / NON_TESTEE avec fenêtre de lecture déclarée (R85).

**Hors périmètre** : revendication de nouveauté sur le sens de l'effet (Hinton 1503.02531 ; van de Ven 1809.10635), sur la dose stockée (Chaudhry 1902.10486) ou sur l'existence du découplage replay ratio / taille de buffer (Fedus ICML 2020) ; générateur de pseudo-entrées ; réseaux > 64 neurones ; dépenses externes.

**Ce que vous avez à faire** : (1) relire synthèses et 240 ; (2) écrire un banc **dose variable** (≥3 valeurs, ex. 0/1/3/8 présentations) × **règle de cible** (courante / figée) × **support** (iid / nul), coût instrumenté au point d'application, delta par bloc ; (3) **run à blanc obligatoire** : prouver que `cout_ops` varie strictement avec la dose, que chaque paire de bras est distincte, et mesurer l'étendue dynamique de `old_mse_brut` AVANT l'exécution complète ; (4) exécuter via `soumettre_developpement` avec contrat 10 points ; (5) rendre un verdict avec fenêtre de lecture.

**Contraintes** : quota de développement de cette session = **0 soumission** (session de décision ; la session 086 doit lire sa propre valeur via `verifier_fait_interface(quota_soumissions)` et l'écrire en toutes lettres dans son propre canonique avant toute soumission) ; aucune nouvelle hypothèse sans `proposer_hypothese` ; toute valeur d'ordre de grandeur surprenante (MSE > 1) doit être signalée **suspecte**, jamais citée comme résultat.
