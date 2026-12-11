# Dossier de preuves — étape 1 « structures élémentaires »

Généré mécaniquement le 2026-11-23 (registre + grille + journal).

## Expériences EXPERIMENT_VALID (registre)

- exp 66 (hypothèse 65, 2026-11-20 08:20:04)
- exp 67 (hypothèse 65, 2026-11-20 08:32:20)
- exp 68 (hypothèse 65, 2026-11-20 08:41:11)
- exp 69 (hypothèse 65, 2026-11-20 09:06:40)
- exp 70 (hypothèse 135, 2026-11-20 22:23:27)
- exp 72 (hypothèse 137, 2026-11-20 22:41:08)
- exp 73 (hypothèse 150, 2026-11-20 23:07:03)
- exp 74 (hypothèse 151, 2026-11-20 23:14:49)
- exp 75 (hypothèse 152, 2026-11-20 23:24:03)
- exp 79 (hypothèse 162, 2026-11-21 05:51:35)
- exp 80 (hypothèse 163, 2026-11-21 06:01:32)
- exp 81 (hypothèse 163, 2026-11-21 06:11:51)
- exp 112 (hypothèse 175, 2026-11-23 09:30:43)
- exp 113 (hypothèse 175, 2026-11-23 09:30:53)
- exp 212 (hypothèse 137, 2026-11-23 15:17:15)
- exp 213 (hypothèse 137, 2026-11-23 15:20:07)
- exp 217 (hypothèse 137, 2026-11-23 15:58:25)
- exp 219 (hypothèse 137, 2026-11-23 16:22:02)

## Les 8 axes et leurs artefacts

- clos — Mémoire KV (hypothèses 65/68) : clause directionnelle REFUTEE au registre (20/11) ; expérience 65 INVALID (poids jamais modifiés) — formulation précisée le 23/11 après la relecture du labo en 030
- clos — Pilote B (projecteurs/gels) : B_o−B_u indéterminé (−0,027, IC chevauchant zéro)
- clos — Pilote C (loi de mise à jour) : avantage spécifique abandonné (reddition D4)
- clos — Axe B : méta-gradient vs réglé (025) : REFUTEE à budget égal
- clos — Banc neuro : assemblage vs composants (024bis, 029) : 024bis NON CONCLUANT (métrique confondue) ; 029 REFUTEE sur old_mse_brut : l'assemblage ne dépasse pas ses composants
- clos — Identité des prédictions sous fusion (026) : SOUTENUE : l'identité dépend du contenu de la table
- clos — Décision de programme (027) : P1/P2/P3 SOUTENUE : phase close, priorité désignée, arrêts désignés
- clos — Attribution vs accès mémoire (axe A, fil désigné prioritaire par 027) : 4/4 sous-étapes closes — axe certifié par le labo (051)
    - clos — Le contenu agit à présence égale (vraie vs table_zeros) : 028 P1 SOUTENUE
    - clos — Le contraste pré/post-fusion est RECEVABLE (runs EXPERIMENT_VALID sous contrat) : 041 P1 SOUTENUE (runs 212/213)
    - clos — Le témoin informatif sur λ (memoire_seule λ=1) est VALID : run 217 EXPERIMENT_VALID (validité MÉCANIQUE, 046) — avec la réserve de 050 : l'interprétation « bornage du contenu » repose sur une métrique POST-fusion ; la créditer comme preuve de RÉTENTION exigerait old_mse_brut (0,318045, pré-fusion)
    - clos — L'axe 8 est certifié par un artefact relu : 051 P1 SOUTENUE — certification rendue par le labo sur le dossier relu et croisé (24/11/2026)

## Lignes DECISION des missions (extraits mécaniques)

- 015-A : P1 SOUTENUE ; P2 SOUTENUE ; P3 REFUTEE ; P4 SOUTENUE ; P5 SOUTENUE
- 015-A : P1 SOUTENUE ; P2 SOUTENUE ; P4 SOUTENUE
- 015-B : P1 SOUTENUE ; P2 SOUTENUE ; P3 REFUTEE ; P4 REFUTEE ; P5 SOUTENUE
- 020 : P1 REFUTEE
- 022 : P1 SOUTENUE
- 023 : P1 SOUTENUE
- 024bis : P1 SOUTENUE
- 025 : P1 REFUTEE
- 026 : P1 SOUTENUE
- 027 : P1 SOUTENUE ; P2 SOUTENUE ; P3 SOUTENUE
- 028 : P1 SOUTENUE
- 029 : P1 REFUTEE
- 030 : P2 SOUTENUE ; P3 SOUTENUE
- 030bis : P2 SOUTENUE
- 031 : P1 SOUTENUE ; P2 SOUTENUE
- 032 : P1 REFUTEE ; P2 SOUTENUE
- 033 : P2 SOUTENUE ; P3 SOUTENUE
- 034 : P1 SOUTENUE
- 035 : P2 SOUTENUE ; P3 SOUTENUE
- 037 : P1 SOUTENUE
- 041 : P1 SOUTENUE
- 047 : P2 SOUTENUE ; P3 SOUTENUE
- 048 : P1 REFUTEE ; P2 SOUTENUE ; P3 SOUTENUE
- 049 : P1 REFUTEE ; P2 SOUTENUE ; P3 SOUTENUE
- 050 : P1 SOUTENUE ; P2 SOUTENUE ; P3 SOUTENUE
- 051 : P1 SOUTENUE ; P2 SOUTENUE ; P3 SOUTENUE

## Compteurs

- Sessions : 61 ; coût cumulé : 24.3213 USD.
- Grille pondérée : 96.9% (axe 8 à 3/4).
