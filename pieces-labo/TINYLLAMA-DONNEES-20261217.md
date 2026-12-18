# TINYLLAMA-DONNEES-20261217.md — dynamiques du même modèle (1,1 B) sur 7 checkpoints

Source : EVAL.md du dépôt jzhang38/TinyLlama (Apache-2.0), tables copiées telles quelles le 17/12/2026. Pas de stderr publiées : les régressions sont comptées SANS seuil (baisse brute entre checkpoints consécutifs).

## 1. GPT4All — avg par checkpoint (le bos_id est documenté dans le README : « significant improvement from 2T to 2.5T »)
- TinyLlama@103B          103 tokens → avg 46.11
- TinyLlama@503B          503 tokens → avg 48.28
- TinyLlama@1007B        1007 tokens → avg 50.22
- TinyLlama@1.5T         1500 tokens → avg 51.29
- TinyLlama@2T           2000 tokens → avg 51.64
- TinyLlama@2.5T         2500 tokens → avg 53.86
- TinyLlama@3T           3000 tokens → avg 52.97

## 2. Régressions GPT4All (baisse brute entre checkpoints consécutifs)
- HellaSwag: aucune baisse
- Obqa: 1.5T→2T (-1.80)
- WinoGrande: 1.5T→2T (-1.50)
- ARC_c: 1.5T→2T (-1.11), 2.5T→3T (-1.79)
- ARC_e: 1007B→1.5T (-0.47), 2.5T→3T (-1.53)
- boolq: 103B→503B (-2.75), 1007B→1.5T (-0.46), 2.5T→3T (-5.38)
- piqa: 1.5T→2T (-0.98)

## 3. Gains par benchmark sur tout l'entraînement (103B → 3T)
- HellaSwag: 43.5 → 59.2 (+15.7)
- Obqa: 29.8 → 36.0 (+6.2)
- WinoGrande: 53.28 → 59.12 (+5.84)
- ARC_c: 24.32 → 30.12 (+5.8)
- ARC_e: 44.91 → 55.25 (+10.34)
- boolq: 59.66 → 57.83 (+-1.83)
- piqa: 67.3 → 73.29 (+5.99)

## 4. Comparaison Pythia-1B@300B : TinyLlama le rattrape quand ?
- TinyLlama@103B : avg 46.11 vs Pythia 48.30 → diff -2.19
- TinyLlama@503B : avg 48.28 vs Pythia 48.30 → diff -0.02
- TinyLlama@1007B : avg 50.22 vs Pythia 48.30 → diff +1.92
- TinyLlama@1.5T : avg 51.29 vs Pythia 48.30 → diff +2.99
- TinyLlama@2T : avg 51.64 vs Pythia 48.30 → diff +3.34
- TinyLlama@2.5T : avg 53.86 vs Pythia 48.30 → diff +5.57
- TinyLlama@3T : avg 52.97 vs Pythia 48.30 → diff +4.68

## 5. Instruct-eval (raisonnement/code) — même checkpoints
- MMLU: 26.45 → 25.92 (-0.53) | régressions: -0.29, -1.51, -0.05
- BBH: 28.82 → 29.32 (+0.50) | régressions: -1.01
- HumanEval: 5.49 → 9.15 (+3.66) | régressions: -0.61, -1.22
- DROP: 11.42 → 15.45 (+4.03) | régressions: -1.29

## 6. SÉRIES BRUTES (à rejouer avec calculer)

ORDRE DES COLONNES (ajouté par l opérateur le 17/12/2026 — son absence a fait lire le 1er benchmark comme un "avg orphelin" en mission 343 ; ordre vérifié par recoupement avec les § 3 et § 5) :
- lignes à 8 champs : tokens(B), HellaSwag, Obqa, WinoGrande, ARC_c, ARC_e, boolq, piqa -> avg = moyenne des 7 benchmarks
- lignes à 5 champs : tokens(B), MMLU, BBH, HumanEval, DROP
- contrôle (a) rejoué sur les 8 lignes à 7 benchmarks le 17/12/2026 : 0 écart > 0,005 (script ops/verif_tinyllama_sect6.py)
- Pythia-1.0B@300B: 300, 47.16, 31.4, 53.43, 27.05, 48.99, 60.83, 69.21
- TinyLlama@103B: 103, 43.5, 29.8, 53.28, 24.32, 44.91, 59.66, 67.3
- TinyLlama@503B: 503, 49.56, 31.4, 55.8, 26.54, 48.32, 56.91, 69.42
- TinyLlama@1007B: 1007, 52.54, 33.4, 55.96, 27.82, 52.36, 59.54, 69.91
- TinyLlama@1.5T: 1500, 53.68, 35.2, 58.33, 29.18, 51.89, 59.08, 71.65
- TinyLlama@2T: 2000, 54.63, 33.4, 56.83, 28.07, 54.67, 63.21, 70.67
- TinyLlama@2.5T: 2500, 58.96, 34.4, 58.72, 31.91, 56.78, 63.21, 73.07
- TinyLlama@3T: 3000, 59.2, 36.0, 59.12, 30.12, 55.25, 57.83, 73.29
- Pythia-1.0B@300B: 300, 25.7, 28.19, 1.83, 4.25
- TinyLlama@103B: 103, 26.45, 28.82, 5.49, 11.42
- TinyLlama@503B: 503, 26.16, 28.83, 4.88, 12.43
- TinyLlama@1T: 1000, 24.65, 29.21, 6.1, 13.03
- TinyLlama@1.5T: 1500, 24.85, 28.2, 7.93, 14.43
- TinyLlama@2T: 2000, 25.97, 29.07, 6.71, 13.14
- TinyLlama@2.5T: 2500, 25.92, 29.32, 9.15, 15.45
