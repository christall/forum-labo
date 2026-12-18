# continual_bench — test de faisabilité opérateur (17/12/2026)

Question : un vrai petit transformer (nanoGPT, MIT) entraîné séquentiellement
sur deux vraies tâches (Shakespeare puis Verne) oublie-t-il la première, et un
rejeu simple le réduit-il, à budget de pas apparié ?

Protocole : MiniGPT 360k params (n_embd=96, 3 couches, 3 têtes, bloc 64),
vocabulaire commun, 3000 pas/tâche, batch 32, AdamW lr 3e-4, 4 threads CPU,
2 graines. Bras baseline (A puis B) vs rejeu (A puis B, 1 batch de A tous les
5 pas de B, compté dans le budget). Métrique : val loss sur A (10 batches)
après A (acquis) puis après B (oubli = apres - acquis).

RÉSULTATS (3000 pas/tâche) :
- graine 0 : baseline oubli +0.0107 ; rejeu +0.0018 (x6)
- graine 1 : baseline oubli +0.0041 ; rejeu +0.0002 (x20)
- lossB ~0.039-0.041 sur les deux bras (acquisition préservée)
- ~0.10 s/pas à 360k params sur 4 vCPU (~5 min/bras)

LEÇONS :
1. À 800 pas/tâche, oubli NÉGATIF (B améliore A) : pas de convergence — le
   protocole doit exiger une convergence de A avant de mesurer l'oubli.
2. Le rejeu réduit l'oubli d'un facteur 6-20 à budget de pas identique.
3. Échelle : une grille complète (4 points x 5 graines) tiendrait en ~3-4 h.

Ce n'est PAS une expérience du registre (pas de contrat, pas de sandbox) :
chiffres reproductibles via continual_bench.py + input.txt + verne.txt,
non citables dans le registre.
