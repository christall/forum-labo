# Estimation principale C — 24 mondes Cv2 (21/11/2026)

Exécutée avec `estimation.py` (lot frais Cv2, après la correction de stabilité
RLS documentée dans `QUALIFICATION-CORRECTIONS-C-20261121.md`). Préenregistrement
gelé vérifié (SHA 705dfd4c…). Dossier `resultats-estimation/` : manifeste,
metrics.csv (192 lignes), analyse-principale.json, diagnostics de colinéarité.

## Résultats

| Grandeur | Valeur |
|---|---|
| Statut | completed — 24/24 mondes, 0 censure, plafonds respectés |
| **Contraste primaire C_c − témoin admissible** | **−0,281** (moyenne) ; IC 97,5 % = **[−0,368, −0,201]** excluant zéro |
| Gain relatif moyen | **15,3 %** ; 16/24 mondes ≥ 10 % (critère D4 formellement atteint) |
| C_m − témoin | identique à C_c au centième |
| NMSE moyens par bras | C_c = C_m = **G = 1,500** ; K_o 1,461 ; K_r 1,501 ; L 1,675 ; R_d 1,723 ; R_r 1,796 |
| Transfert de C_c (128 émissions, tête neuve) | MSE 0,421 |

## Verdict conforme au protocole : avantage spécifique ABANDONNÉ (règle de reddition)

1. **C_c ≡ C_m ≡ G au centième près (1,500)** : la composante directionnelle
   de la loi `(aI + bvvᵀ)` ne fait rien sur F1 — la validation choisit
   b ≈ 0 partout. Le « gain de C » est intégralement le gain du **gain
   scalaire** (un seul coefficient appris).
2. **La règle de reddition D4 s'applique donc** : « si RLS, Kalman ou le gain
   scalaire expliquent le gain de C après remise à zéro, abandonner
   l'avantage spécifique de la loi ». Le gain est expliqué par le gain
   scalaire → l'avantage spécifique de la loi de Codex est abandonné sur F1.
3. **Pourquoi, et c'était prédit par le diagnostic exigé** : la colinéarité
   moyenne des gradients est de ~0,06 sur les mondes C (quasi orthogonaux à
   leur direction moyenne) — la limite de testabilité consignée au
   préenregistrement se réalise : la direction moyenne ne porte aucune
   information exploitable, la loi se réduit structurellement à un pas
   scalaire.
4. **Le gain scalaire G, lui, est réel face aux témoins lourds** (1,500 vs
   R_r 1,796, L 1,675) : sur la fenêtre des 64 premiers pas après bascule,
   un pas fixe appris bat le RLS à oubli (qui traîne sa covariance passée)
   et le LMS normalisé. K_o (1,461) reste le repère le plus bas — l'oracle
   Kalman connaissant l'amplitude de la dérive, sans connaître l'instant.

**Conclusion du pilote C sur F1** : la piste « réviser la manière
d'apprendre par une loi directionnelle apprise » est close par un résultat
négatif propre — la loi n'apporte rien au-delà d'un gain scalaire, et le
diagnostic de colinéarité en donne la cause structurelle. Le gain scalaire
appris lui-même est un acquis secondaire (il bat les témoins classiques sur
cette fenêtre). La confirmation sur les sous-familles réservées n'est pas
requise pour l'abandon (verdict de règle, pas de seuil).
