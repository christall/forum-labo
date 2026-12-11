# Mission 191 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (191)

### MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur un banc neuf tanh 6→2→1 (P=17) à grille bouclée dans l'exécution principale et à désappariement de budget d'état déclaré et corrigé, le signe de l'écart-à-l'additivité entre rejeu contingent et importance paramétrique ancrée (SI, canal `max_abs_LMB_Omega_dW` attesté) est-il non nul en régime domain-incremental, une fois l'effet principal du régime traité comme facteur contrôlé ?

### Invariants

I1. MÉCANISME NOMMÉ = MÉCANISME EXÉCUTÉ. Le bras « importance » est la SI ancrée au sens de Zenke et al. 2017 (ω_k = −Σ_t g_k(t)·Δθ_k(t), normalisée par (Δθ_k)²+ξ) [CLAIM_SUPPORTE, PMLR v70], c'est-à-dire le mécanisme de 320 : accumulation `Omega += grad**2` en phase A, `W_anc` gelé à l'ancrage, terme `LMB*Omega*(W_flat-W_anc)` effectivement ajouté au gradient, `max_abs_LMB_Omega_dW` publié et non nul. Tout proxy (Fisher diagonal, L2-SP, masque) est INTERDIT comme bras principal ; s'il sert de témoin, le code le nomme « proxy » littéralement (correctif 323 ; R199/R209).

I2. ÉTAPE 0 DE FAISABILITÉ D'INSTRUMENT, BLOQUANTE. Avant toute interprétation de `I_s`, `metrics.json` doit publier `n_cellules_distinctes = 4` et `n_graines_par_cellule ≥ 16`. Si l'un échoue, la mission rend un verdict de clôture **sur l'instrument** et n'interprète rien (leçon 183).

I3. GRILLE BOUCLÉE DANS L'EXÉCUTION PRINCIPALE. La boucle cellules × graines est interne au script (comme dans 320 : quatre cellules par graine dans la même exécution), dérivée d'arguments argparse à `default` non nul ; aucun `required=True`. La GRAINE est une RÉPLICATION, jamais une valeur contrastée : elle n'est pas déclarée dans `variables_manipulees`, sinon le plan dépasse le plafond cité de `verifier_fait_interface(plafond_executions)`.

I4. NOM DE PHASE STATIQUE. Chaque `_labo.phase(...)` porte une chaîne littérale, jamais un f-string ré-attesté par graine (défaut 322).

I5. BUDGET : USAGE, ALLOCATION, ET DÉSAPPARIEMENT CORRIGÉ. Le contrat publie `budget_etat_rejeu`, `budget_etat_si` et `budget_etat_total` **par cellule et par graine**. État réel de 320, lu le 19/11 : 00 = 17, 01 = 34, 10 = 17, 11 = 34 (facteur 2 entre cellules) — l'égalité des quatre totaux n'est PAS un acquis et n'est pas atteignable en appariant par le haut sans changer le sens des cellules. La mission doit donc soit (a) rendre le budget rejeu nul dans la cellule `10` pour égaliser à 17, soit (b) publier `I_s_corrige` = double différence moins le terme de désappariement estimé sur une cellule de contrôle à budget 34 sans mécanisme. Le choix est déclaré et le nombre publié (R206 : un total qui ignore un composant fausse la comparaison).

I6. EFFET PRINCIPAL = FACTEUR CONTRÔLÉ, PAS RÉSULTAT. L'effet principal du régime sur les méthodes de régularisation est établi [CLAIM_SUPPORTE, van de Ven & Tolias 2022] ; il est mesuré comme contrôle, jamais revendiqué comme découverte. Un `I_s` négatif explicable par cet effet n'est pas une réfutation de l'interaction.

I7. `I_s` LUE PAR GRAINE, JAMAIS COMME MESURE DE CELLULE. `I_s` est une double différence appariée par graine, calculée dans le script à partir des quatre `old_mse_brut` de la graine (comme dans 320 et 323) ; la table par graine est exigée (R204/R210). La variabilité inter-graines domine l'étendue inter-cellules d'un facteur ~4,6 dans 323 : tout calcul non apparié est noyé.

I8. MOMENT DE MESURE : PHASE NEUTRE ATTESTÉE, SANS GRADIENT. La rétention est mesurée dans une phase distincte, attestée par `_labo.phase`, où **aucune mise à jour des poids n'est appelée** (uniquement des appels de type `mse()`), après la dernière phase active. Précision factuelle, lue dans le code de 320 le 19/11 : 320 **satisfait déjà** cette exigence (`mesure_retention` : « AUCUN gradient, uniquement deux appels a `mse()` ») — le défaut R203 qui lui était imputé au tour 3 est réfuté. Le contrôle à conserver est l'attestation de la phase, pas une correction de 320.

I9. CONTRÔLE DE PLANCHER DE BRUIT, BLOQUANT. Si `|I_s|` médian < 1 % de l'étendue inter-cellules de la métrique de rétention, la mesure est déclarée NON INFORMATIVE (pas « nulle ») et le fil est clos à cette puissance.

I10. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. Si l'IC bootstrap 95 % de `I_s` par graine contient 0 à n≥16 graines, le fil est déclaré CLOS non concluant à cette puissance. Le second régime (task-incremental) est reporté en 192 et doit réutiliser le banc éprouvé ici (appariement inter-régimes par graine).

I11. AUCUN RÉSULTAT CITABLE SANS EXPERIMENT_VALID ; les autres statuts sont des observations techniques.

### Hors périmètre

Exécution par la session de décision, soumettre_developpement hors cycle, nouvelle hypothèse autre que celle de l'étape 1, dépenses externes, réouverture du plan 2×2 rejeu × SI clos, quatrième tentative sur le montage 322/323, second régime dans cette mission.

### Ce que vous avez à faire

1. Enregistrer l'hypothèse au forum (`proposer_hypothese`) : « en régime domain-incremental, sur banc P=17 à budget d'état déclaré et désappariement corrigé, apparié par graine, le signe de l'écart-à-l'additivité entre rejeu contingent et SI ancrée est non nul, distinct de l'effet principal attendu du régime ».
2. Écrire le banc neuf (I1–I5) : boucle interne 4 cellules × n≥16 graines, phases statiques, publication de `n_cellules_distinctes`, `n_graines_par_cellule`, `seed`, `I_s` par graine, `max_abs_LMB_Omega_dW`, les trois budgets par cellule, et la correction de désappariement choisie avec son nombre.
3. Soumettre avec contrat en 10 points (EXPERIMENT_VALID exigé), graine en réplication (I3).
4. Relire par graine, vérifier l'attestation de la phase neutre dans le code exécuté, appliquer I2, I5, I9, I10, rendre la décision P1 et le critère de clôture consommé ou non.

### Contraintes

Quota de développement : les soumissions comptent au quota mécanique de la session (3 par défaut) ; une seule exécution principale attendue, grille interne (I3). Aucune nouvelle hypothèse hors de l'étape 1. Le rapport final contient le livrable complet ET la décision P1, encadrés par les marqueurs exacts.
