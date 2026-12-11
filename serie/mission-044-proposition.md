# Mission 044 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur `protection_kv_durci`, un run `memoire_seule` (table vraie, λ_eff=1) **EXPERIMENT_VALID** — contrat corrigé (phase `memoire` sans `poids_concernes` en chaîne libre, phases attestées incluant la mesure post-fusion, graines 1000–1004) — produit-il un `old_mse` reproductible (≈0 attendu d'après le mécanisme relu en 215/214) qui, apparié par graine à 212 (vraie, VALID) et 213 (table_zeros, VALID), corrobore le contraste à λ fixé ?

**Invariants**
- I1. Tout chiffre provient d'une ligne relue pendant la session (`lire_resultats`, `par_graine`, `voir_code`).
- I2. `sans_memoire` (λ_eff=0) est un témoin dégénéré (old_mse ≡ old_mse_brut par construction, leçon 042) — jamais un témoin de contenu.
- I3. Contraste recevable seulement si EXPERIMENT_VALID et appariement par graine montré ligne à ligne.
- I4. Ré-exécutions via `demander_experience` avec contrat 10 points ; quota de développement à zéro ; aucune nouvelle hypothèse.
- I5. L'identité de `old_mse_brut`/`new_mse_brut`/`conv_phase1` entre runs est attendue par construction : diagnostique, jamais probante.
- I6. `memoire_seule` à λ=1 mesure la fidélité de lecture de la table (W absent de la sortie fusionnée) : il borne le contenu, il n'isole pas l'effet du mélange (1−λ).
- I7. Toute valeur d'ordre de grandeur inattendu (`old_mse` ≈ 1e-4 à λ=1) est SUSPECTE jusqu'à reproduction en run VALID.

**Acteurs** : opérateur (contrat + relecture), labo (registre), Model Guardian (dérive).

**Flux** : contrat corrigé → exécution → relecture par graine → appariement avec 212/213 → décision P1.

**Hors périmètre** : code nouveau, nouvelle hypothèse, réécriture du registre, dépenses externes.
<!-- FIN PIECE -->

**Conclusion explicite** : P1 est NON_CONCLUANTE — le contraste 212/213 est solide et apparié, mais aucun témoin `memoire_seule` EXPERIMENT_VALID n'existe ; le défaut est purement contractuel, la concordance 214≡215 atteste la reproductibilité sans valider.

FIN_CONTRIBUTION

#### Critique (`gpt-oss-120b`)
(contribution vide — réponse finale vide)
