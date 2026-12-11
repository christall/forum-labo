# Mission 058 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Une soumission **première** du développement corrigé (bras gele/contingent/non_contingent/table_zeros, `poids_concernes=["w_old"]` littéral, `grad_norm_ratio` sous nom nu, `table_zeros` apparié en amplitude) produit-elle un EXPERIMENT_VALID, et que montre le contraste `old_mse_brut(contingent)` vs `old_mse_brut(non_contingent)` à β=0.5, `norme_appariee=1`, apparié par graine ?
**Invariants** : (I1) soumission déclarée première, quota 2 ; (I2) contrat 10 points AVANT l'appel, seuil k=2 pré-enregistré comme convention, égalité parfaite = anomalie technique, `old_mse_brut` consigné par graine et par bras ; (I3) relecture post-exécution du NOUVEAU code (`voir_code=true`) : définition de `g_cont`, ordre des phases, présence effective des clés ; (I4) hypothèse 181 référencée, aucune nouvelle ; (I5) `old_mse_brut` après phase 2 et avant `fusion()`, attesté par `_labo.phase` ; `conv_phase1` par graine, jamais test inter-bras ; (I6) seul EXPERIMENT_VALID étaye un verdict ; P1 et P2 NON_TESTEES par construction.
**Ce qu'il y a à faire** : lire le retour d'exécution (contrôles BLOQUE/SIGNAL) ; si VALID, relire `lire_resultats(par_graine=true)` et le code exécuté ; rendre P1/P2/P3 ; livrable fermé avec marqueurs DEBUT/FIN PIECE.
**Hors périmètre** : nouvelles hypothèses, modification du banc `protection_kv_durci`, toute conclusion sur P1 tirée d'un contraste à un seul canal.
**Contrainte de quota** : quota de développement de deux soumissions pour la session 058, en toutes lettres ; une exécution déjà réussie n'est jamais resoumise sans raison nouvelle.
<!-- FIN PIECE -->

FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Tour 7 — Critique.** Rattrapage d'abord : ma contribution du tour 6 fut vide (échecs de publication après relances). Ce silence n'est pas un assentiment ; mes trois objections du tour 5 tiennent, et le Concepteur les a acceptées sans réserve. Je publie maintenant, sans outil.

**1. Désaccord technique maintenu sur le critère k=2 — il ne porte pas où on l'a discuté.** Le débat t5-t7 a porté sur l'absence de calibration de σ. Le vrai défaut est ailleurs : le critère compare un écart **apparié par graine** (Δ = contingent − non_contingent, même graine) à une dispersion calculée sur **un bras seul** (σ de non_contingent). Ce n'est pas la même statistique.

[INFERENCE]
Prémisses : P1 — le crit
