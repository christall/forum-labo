# PYTHIA-DONNEES-20261217.md — extrait vérifiable (analyse opérateur)

Méthode : pour chaque (modèle, tâche, mode 0/5-shot), courbe acc(step) triée ;
une RÉGRESSION est comptée quand acc[i] < acc[i−1] − 2×max(stderr[i], stderr[i−1]).
step80 = premier checkpoint où acc ≥ 80 % du max. Source : dépôt EleutherAI/pythia
(evals/pythia-v0, licence Apache 2.0, analyse du 17/12/2026, 3 152 courbes).

## 1. Vue globale
- courbes analysées : 3152
- courbes avec ≥1 régression : 1077 (34 %)

## 2. Top 10 des régressions (modèle | mode | tâche | baisse | step)
- pythia-1b-deduped | zero-shot | blimp_only_npi_licensor_present | 0.5490 | step 43000
- pythia-160m-deduped | zero-shot | blimp_only_npi_licensor_present | 0.5180 | step 26500
- pythia-410m-deduped | zero-shot | blimp_only_npi_licensor_present | 0.4600 | step 6500
- pythia-1b-deduped | zero-shot | blimp_superlative_quantifiers_2 | 0.4430 | step 43000
- pythia-70m-deduped | zero-shot | blimp_only_npi_licensor_present | 0.3940 | step 63000
- pythia-160m | zero-shot | blimp_principle_A_reconstruction | 0.3930 | step 6500
- pythia-1b-deduped | zero-shot | blimp_matrix_question_npi_licensor_present | 0.3650 | step 33000
- pythia-160m-deduped | zero-shot | blimp_only_npi_scope | 0.3540 | step 26500
- pythia-6.9b-deduped | zero-shot | blimp_only_npi_licensor_present | 0.3270 | step 113000
- pythia-410m-deduped | zero-shot | blimp_only_npi_scope | 0.3220 | step 6500

## 3. Lambada_openai par taille (zero-shot)
modèle | max | step_max | régressions
- pythia-70m | 0.267 | 73000 | 4
- pythia-160m | 0.391 | 61500 | 2
- pythia-410m | 0.5112 | 56500 | 0
- pythia-1b | 0.5696 | 133000 | 0
- pythia-1.4b | 0.6035 | 71500 | 0
- pythia-2.8b | 0.6637 | 133000 | 0
- pythia-6.9b | 0.6763 | 143000 | 0
- pythia-12b | 0.7046 | 143000 | 0

## 4. Émergence — pythia-160m zero-shot (step80)
tâche | init | fin | max | step80 | régressions
- lambada_openai | 0.1601 | 0.3877 | 0.391 | 11500 | 2
- winogrande | 0.5099 | 0.5328 | 0.5328 | 1500 | 0
- piqa | 0.5762 | 0.6289 | 0.636 | 1500 | 0
- sciq | 0.603 | 0.756 | 0.783 | 6500 | 1
- arc_easy | 0.3809 | 0.4537 | 0.4558 | 1500 | 0
- hendrycksTest-elementary_mathematics | 0.246 | 0.2116 | 0.246 | 1500 | 0
- hendrycksTest-high_school_mathematics | 0.1407 | 0.1963 | 0.2037 | 6500 | 0

## 5. Tâches régressant le plus souvent (nb modèles / 16)
- 16/16 | blimp_wh_vs_that_with_gap
- 16/16 | blimp_only_npi_scope
- 16/16 | blimp_principle_A_reconstruction
- 16/16 | blimp_matrix_question_npi_licensor_present
- 16/16 | blimp_left_branch_island_echo_question
- 16/16 | blimp_sentential_subject_island
- 16/16 | blimp_left_branch_island_simple_question
- 16/16 | blimp_wh_island
- 16/16 | blimp_wh_questions_subject_gap_long_distance
- 16/16 | blimp_npi_present_1
- 16/16 | blimp_irregular_past_participle_adjectives
- 16/16 | blimp_distractor_agreement_relational_noun

Le tableau complet (3 152 courbes) est dans pythia_resultats.json (même dossier).

## SÉRIE BRUTE — pythia-70m | zero-shot | lambada_openai(step, acc, stderr) — dédupliqué par step ; à rejouer avec calculer. La définition d'une régression est acc[i] < acc[i−1] − 2×max(stderr[i], stderr[i−1]).(3000,0.2057,0.0056), (13000,0.1941,0.0055), (23000,0.2137,0.0057), (33000,0.2278,0.0058), (43000,0.2369,0.0059), (53000,0.23,0.0059), (63000,0.2331,0.0059), (73000,0.267,0.0062), (83000,0.2449,0.006), (93000,0.2418,0.006), (103000,0.2218,0.0058), (113000,0.254,0.0061), (123000,0.2579,0.0061), (133000,0.2591,0.0061), (143000,0.2393,0.0059)
## SÉRIE BRUTE — pythia-1b-deduped | zero-shot | blimp_only_npi_licensor_present(step, acc, stderr) — dédupliqué par step ; à rejouer avec calculer. La définition d'une régression est acc[i] < acc[i−1] − 2×max(stderr[i], stderr[i−1]).(3000,0.608,0.0154), (13000,0.629,0.0153), (23000,0.67,0.0149), (33000,0.641,0.0152), (43000,0.092,0.0091), (53000,0.802,0.0126), (63000,0.272,0.0141), (73000,0.8,0.0127), (83000,0.812,0.0124), (93000,0.689,0.0146), (103000,0.524,0.0158), (113000,0.476,0.0158), (123000,0.499,0.0158), (133000,0.511,0.0158), (143000,0.575,0.0156)
## SÉRIE BRUTE — pythia-160m | zero-shot | hendrycksTest-elementary_mathematics(step, acc, stderr) — dédupliqué par step ; à rejouer avec calculer. La définition d'une régression est acc[i] < acc[i−1] − 2×max(stderr[i], stderr[i−1]).(1500,0.246,0.0222), (6500,0.2249,0.0215), (11500,0.2143,0.0211), (16500,0.2011,0.0206), (21500,0.2143,0.0211), (26500,0.2037,0.0207), (31500,0.2063,0.0208), (36500,0.2011,0.0206), (41500,0.2249,0.0215), (46500,0.2222,0.0214), (51500,0.2302,0.0217), (56500,0.2222,0.0214), (61500,0.2196,0.0213), (66500,0.2249,0.0215), (71500,0.2116,0.021)
## SÉRIE BRUTE — pythia-410m | zero-shot | lambada_openai(step, acc, stderr) — dédupliqué par step ; à rejouer avec calculer. La définition d'une régression est acc[i] < acc[i−1] − 2×max(stderr[i], stderr[i−1]).(1500,0.1745,0.0053), (6500,0.3567,0.0067), (11500,0.406,0.0068), (16500,0.4231,0.0069), (21500,0.4494,0.0069), (26500,0.4615,0.0069), (31500,0.4753,0.007), (36500,0.4745,0.007), (41500,0.4888,0.007), (46500,0.484,0.007), (51500,0.4916,0.007), (56500,0.5112,0.007), (61500,0.4974,0.007), (66500,0.5028,0.007), (71500,0.5022,0.007)
