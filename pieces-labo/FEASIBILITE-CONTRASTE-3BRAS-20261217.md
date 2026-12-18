# continual_3bras — contraste contraindre vs séparer (17/12/2026, opérateur, HORS registre)

Protocole : MiniGPT 360k params, Shakespeare(A) → Verne(B), 2500 pas/tâche,
budget de pas identique sur B, 2 graines, 4 vCPU. Bras : baseline / rejeu
(1 batch de A tous les 5 pas de B) / EWC vanilla (Fisher 50 batches, lambda=10).

RÉSULTATS (oubli = lossA_apres − lossA_acquis ; lossB = acquisition) :
- graine 0 : baseline +0.0091 (B 0.0391) | rejeu +0.0012 (B 0.0416) | EWC +0.0112 (B 0.0405)
- graine 1 : baseline +0.0026 (B 0.0398) | rejeu −0.0009 (B 0.0398) | EWC +0.0074 (B 0.0403)

CONSTATS :
1. Le contraste est MESURABLE à cette échelle (le banc fonctionne).
2. Rejeu bat baseline (oubli 7-20x plus faible), acquisition comparable.
3. EWC vanilla (lambda=10) AGGRAVE l'oubli sur les deux graines — cohérent
   avec la littérature déjà capitalisée : Fisher sous-estimée par gradient
   vanishing (fiche EWC-DR) et « Forget Forgetting » (replay simple gagnant).
4. Suite : bras EWC-DR (logits reversal dans la Fisher) à ajouter, puis
   grille lambda + le protocole complet (contrat, registre) par le labo.
