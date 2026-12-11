# Mission 185 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (185)

### Question exacte

> Sur un banc NEUF à boucle 2×2 interne (une seule exécution, quatre cellules, `seed` et `cellule_id` publiées ensemble) reproduisant l'architecture de 320 (tanh 6→2→1, P = 17), à n = 16 graines : quelles valeurs et quelles bornes de puissance obtient-on pour `I_s` (rétention) et `I_s_plasticite`, à budget de scalaires compté et publié, et le canal SI y est-il attesté vivant ET relu dans la boucle de poids ?

### Invariants

I1. BANC NEUF — 320 N'EST PAS UN PLAN 2×2. Fait établi par la source vivante (SYNTHESE-TECHNIQUE ch. 2 pt 25 ; ch. 10 pt 11) : chaque exécution du cycle 183 ne couvre qu'UNE cellule ⇒ aucun artefact de 183 ne porte de plan lisible. Réutiliser de 320 : architecture (tanh 6→2→1, P = 17), tâche A/B, placement de `mesure_retention` sans gradient de tâche, définitions de métriques. **Ne réutiliser aucun artefact de 183 comme s'il portait quatre cellules.** Écrire le banc avec `for rejeu in [0,1]: for si in [0,1]:` et un identifiant de phase distinct par cellule (`_labo.phase(f"c{rejeu}{si}_acquisition_A")`, etc.), sans réaffecter `args.*` dans la boucle.

I2. STATUT ÉPISTÉMIQUE DÉCLARÉ. La mission produit une **borne de puissance** sur le compromis rétention/plasticité de SI à P = 17. Elle ne revendique ni le sens de l'effet (établi à grande échelle en littérature), ni la transférabilité de ce sens à P = 17 (non testée). Tout texte affirmant « le sens n'était pas connu » ou « la réplication est concluante » hors du résultat mesuré est hors contrat.

I3. DEUX RÉPONSES DÉCLARÉES ET PUBLIÉES. `I_s` = (old_11 − old_10) − (old_01 − old_00) et `I_s_plasticite` = (new_11 − new_10) − (new_01 − new_00), **nommées dans les `metriques` du contrat** et écrites dans `metrics.json` (leçon ch. 10 pt 7 : calculée mais non déclarée ⇒ jamais écrite). Les quatre `old_mse_brut` et les quatre `new_mse_brut` publiés (R204).

I4. APPARIEMENT PAR GRAINE — EXIGENCE, PAS CONSTAT. `seed` publiée ; les quatre cellules d'une même graine partagent le tirage d'initialisation, propagé explicitement. `I_s` calculée graine par graine, jamais sur des moyennes ; erreur-type = celle des `I_s` appariées. Rien de tel n'existe dans 320 : un run sans `seed` dans les quatre cellules est INVALIDE_METHODOLOGIQUEMENT.

I5. TÉMOIN DÉCLARÉ AU REGISTRE. La cellule 00 (`rejeu=0, si=0`) est déclarée témoin avec ses valeurs attendues et exécute réellement l'acquisition de la tâche 2 (défauts `temoins : —` de 319/320 ; ch. 7 pt 3).

I6. RÉTENTION CONFORME R203. `old_mse_brut` mesuré après une phase sans gradient de tâche 2 et sans action d'aucun mécanisme.

I7. BUDGETS PUBLIÉS, CONFOND ANNULÉ DANS LE CONTRASTE. `budget_etat_rejeu`, `budget_etat_si`, `budget_etat_total` écrits pour les quatre cellules ; total = 17 en 00 et 10, 34 en 01 et 11 ⇒ confond annulé dans la double différence. Interdiction d'affirmer une direction tirée du budget, et d'écrire qu'un bras « a un avantage de budget ». La généralisation à budget total égal est déclarée hors de portée.

I8. CANAL SI VIVANT **ET** RELU — CONDITION DE VALIDITÉ. (a) `max_abs_LMB_Omega_dW` (boucle B, ch. 2 pt 28) `> 0` dans toutes les graines SI=1, `= 0` en SI=0. **N'utiliser ni `max_LMB_Omega`** (identique par construction, ch. 2 pt 27) **ni une vivacité mesurée au mauvais moment** (ch. 10 pt 8). (b) Relecture de l'importance dans la boucle de mise à jour vérifiée par `lire_resultats(..., voir_code=true)` sur le code exécuté (R199/R200). Échec de (a) ou (b) ⇒ INVALIDE_METHODOLOGIQUEMENT.

I9. PUISSANCE ÉCRITE D'AVANCE. n = 16 ; moyenne, sd, erreur-type par graine. Référence : à n = 8, sd ≈ 0,6–0,8 pour une moyenne du même ordre, signe instable, une graine portant la moyenne (ch. 2 pt 30) ⇒ à n = 16, ET ≈ 0,15–0,20 : le résultat attendu est une **borne**. Un `I_s` non distinguable de zéro est un résultat publiable.

I10. AUCUN RÉSULTAT CITABLE SANS `EXPERIMENT_VALID`. Aucun chiffre de 317/318 cité ; aucun chiffre de 319/320 cité comme effet (au plus comme fait de publication).

I11. CLÔTURE DÉFINITIVE ÉCRITE D'AVANCE. Si les quatre cellules ne sont pas dans **un seul** artefact avec `seed`, ou si `I_s`/`I_s_plasticite` ne sont pas lisibles par graine appariée, ou si I8 échoue, **ou si à n = 16 l'IC de `I_s` contient zéro avec borne supérieure inférieure à l'écart cherché** ⇒ le fil composition rejeu × SI est **clos définitivement** (quatrième échec : 179–181 écarté, 183 clos, 184 constate la même cause), et la mission suivante ouvre un front neuf. Aucune dérogation.

### Hors périmètre

Nouveaux mécanismes (ni OGD, ni cascade multi-états), benchmarks externes, dépenses externes, modification des bancs certifiés, réutilisation d'un artefact du cycle 183 comme plan 2×2, tout recalcul de `I_s` sur des moyennes non appariées.

### Ce que vous avez à faire

1. `proposer_hypothese` avant tout développement.
2. `decrire_experience` sur tout script de `banc/` réutilisé ; ne supposer aucun paramètre depuis son nom. Ne pas réutiliser `banc_quatre_bras.py` (pas de bras `si`, `--a` non lu).
3. Soumettre avec contrat complet (10 points) : `cellule_id`, `seed`, `old_mse_brut`, `new_mse_brut`, `I_s`, `I_s_plasticite`, `budget_etat_rejeu`, `budget_etat_si`, `budget_etat_total`, `max_abs_LMB_Omega_dW` dans `metriques` ; cellule 00 en témoin.
4. Relire `lire_resultats(..., par_graine=true)` : vérifier **64 lignes** (4 cellules × 16 graines) dans **un seul** artefact, la présence de `seed`, `I_s`, `I_s_plasticite` et des huit `*_mse_brut` ; tout recalcul cite ses quatre valeurs d'entrée (R204).
5. Vérifier I8(b) par `lire_resultats(..., voir_code=true)`.
6. Rapporter dossier et SHA256 du manifeste ; statuer VALID/INVALID avant toute interprétation.
7. Écrire `I_s`, `I_s_plasticite`, leurs ET et la borne de puissance, puis la décision P1 au format canonique.

### Contraintes

Quota de développement : 1 soumission principale + au plus 2 corrections techniques. Aucune nouvelle hypothèse hors celle de l'étape 1. Citer chaque résultat avec sa validité (`EXPERIMENT_VALID` seul citable comme fait). Proposition 500–9500 caractères, titres `###`, question en citation `>`.
