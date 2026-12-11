# Conclusion C8 — anomalie d'acquisition à a=0 (20/11/2026)

## Portée exacte

Cette conclusion porte UNIQUEMENT sur la configuration de l'expérience 67 à
**a=0** et **λ=0,5** (réseau linéaire 4→2, deux phases de 200 epochs, lr=0.01,
12 graines, mémoire « vraie » gelée, σ_mem=0.1). Les trois évaluations
utilisent **les mêmes poids finaux**, les mêmes exemples et les mêmes cibles.

## Faits établis (reproduction exacte)

- Le calcul reproduit les pertes historiques de l'expérience 67 sur les
  12 graines : `|L_z − new_mse(sans_memoire)|` et
  `|L_fus − new_mse(vraie)|` = **0.000e+00** graine par graine.
- **La lecture mémoire vaut zéro sur les nouveaux exemples évalués** :
  la norme maximale des vecteurs `m` lus est 0.00e+00 sur les 12 graines
  (le seuil numérique du noyau, somme des poids ≤ 1e-12, s'applique :
  les cues nouveaux sont orthogonaux aux clés anciennes).
- La fusion et la sortie atténuée ont donc **la même perte** :
  `C_lecture` médiane = 0.0, IC95 [0.0, 0.0] → « dans la marge » (ε=0.01).
- **L'atténuation augmente la MSE médiane de 0,03790** :
  `C_attenuation` médiane = 0.03790, IC95 [0.03734, 0.03863] →
  « au-delà de la marge (+) » (ε=0.01) — c'est la **hausse de l'erreur sur
  les nouveaux exemples à l'évaluation** produite par le facteur de fusion
  (1−λ)=0,5 à cible inchangée, sans aucune lecture.

## Constat

L'anomalie d'acquisition de 67 à a=0 (≈ 15×) est entièrement expliquée par
le facteur de fusion, et non par une fuite du noyau — dans ce protocole, la
lecture est exactement nulle sur les exemples évalués. Aucune attribution
au-delà des deux contrastes mesurés n'est affirmée.

## Reproductibilité

Commande : `python3 c8_evaluation.py --graines 12 --sortie c8_resultats.json`
dans ce dossier. Références : `exp67_candidat.py` (code réellement exécuté)
et `exp67_metrics.json` (artefacts), copies des originaux VM
`experiences_labo/dev-20261120-082114/sortie/`.
