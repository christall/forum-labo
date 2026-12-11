# Mission 183 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (183)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> À budget de scalaires d'état apparié par construction et vérifié sur l'état alloué, l'écart à l'additivité entre rejeu contingent et Synaptic Intelligence ancrée est-il mesurable et non nul sur `old_mse` mesuré en phase de mesure sans gradient de tâche, sur banc contrôlé à quatre cellules réellement sélectionnées et témoin `gele` exécutant l'acquisition T2 ?

### Invariants

I1. LES QUATRE CELLULES SONT SÉLECTIONNÉES PAR LA BOUCLE DE MISE À JOUR, PAS PAR ARGPARSE. Plan `--rejeu {0,1}` × `--si {0,1}` ; chaque valeur doit être lue à l'intérieur de la fonction qui met à jour les poids (ch. 10 pts 2 et 15). Le contrat déclare quatre `phases` et, pour chacune, les `poids_concernes` en liste de noms Python exacts.

I2. BUDGET DE SCALAIRES D'ÉTAT FIXÉ, MESURÉ ET APPARIÉ. Rejeu : buffer de `k` paires (entrée, cible) ⇒ `k·(d+1)` scalaires, `k` **fixé dans le contrat** (pas déduit après coup). SI : un scalaire d'importance par paramètre ⇒ `P` scalaires ([CLAIM_SUPPORTE] Zenke 2017). Le contrat publie `budget_etat_rejeu`, `budget_etat_si`, `budget_etat_total` et le vérificateur exige l'égalité **mesurée** (`len(buffer)` × largeur contre `P`), pas l'égalité déclarée (défaut de 313, ch. 10 pt 17).

I3. SI AU SENS ZENKE : ANCRE PROFONDE ET PÉNALITÉ QUADRATIQUE. `W_anc` est une **copie profonde** des poids en fin de tâche A (R176) ; terme ajouté au gradient : `LMB * Omega * (W - W_anc)`, `Omega` accumulé en ligne pendant la tâche A. Une régularisation répulsive sans ancre n'est pas SI et invalide la cellule `si=1` (ch. 10 pt 20).

I4. LA RÉTENTION EST MESURÉE APRÈS UNE PHASE SANS AUCUN GRADIENT DE TÂCHE, ET LA FENÊTRE EST DÉCLARÉE. La phase `mesure_retention` n'exécute **aucun** pas sur `X_B`/`y_B` ni sur `X_A`/`y_A` ; elle ne fait que des passes avant sur `n_eval` exemples de A, `n_eval` publié au contrat. Le vérificateur contrôle qu'aucun appel de gradient n'y figure (R203 au sens, ch. 10 pt 4).

I5. STATISTIQUE D'INTERACTION PAR GRAINE, BORNE PAR GRAINE, SIGNE CONVENTIONNÉ. `I_s = (old_11 − old_01) − (old_10 − old_00)` calculé **par graine** sur graines appariées (mêmes initialisations, mêmes tirages d'exemples entre cellules). Convention déclarée : `old_mse` est une erreur ⇒ `I_s > 0` = dégradation synergique, `I_s < 0` = protection synergique. On publie `I_s` (liste de `n_graines` valeurs), `I_s_moyenne`, `I_s_sd`, `I_s_t_stat`, `I_s_borne_par_graine`. Pas de borne unique (hétéroscédasticité mesurée dans 295, ch. 7 pt 36 ; [CLAIM_SUPPORTE] PMC5006374).

I6. LE TÉMOIN `gele` EXÉCUTE L'ACQUISITION T2 ET EST DÉCLARÉ AU REGISTRE. La cellule `rejeu=0, si=0` exécute les **mêmes** pas de tâche B (même nombre, même LR) sans rejeu ni SI — sinon elle n'est pas une cellule comparable d'un plan 2×2 (ch. 2 pt 9 ; [CLAIM_SUPPORTE] PMC5006374). Elle apparaît dans `temoins` du contrat ET dans l'inventaire du cycle.

I7. AUCUN RÉSULTAT N'EST CITABLE SANS `EXPERIMENT_VALID`. Si le contrat n'est pas vérifié mécaniquement, la session rend `NON_CONCLUANTE` et le fil est déclaré **clos pour défaut d'instrument** — pas de cinquième tentative sur le même montage.

### Hors périmètre

Tester le SENS de l'effet (tranché par la littérature) ; comparer à van de Ven 2020 à grande échelle ; toute instrumentation nouvelle sans lien à l'interaction ; modification de `banc_quatre_bras.py` (script neuf hors `banc/`) ; plus de 3 soumissions de développement.

### Ce que vous avez à faire

1. Écrire un script neuf (hors `banc/`) : deux réseaux tanh 6→2→1 identiques, tâche A puis tâche B, quatre cellules `rejeu × si`, graines 0..7, `k`, `LMB` et `n_eval` fixés et publiés.
2. Attester par `_labo.phase(...)` chacune des phases, y compris `mesure_retention` sans gradient.
3. Publier les métriques d'I2 et d'I5 dans `metrics.json`, plus `old_mse_brut` et `new_mse_brut` par cellule et par graine.
4. Soumettre UNE fois, relire `lire_resultats(..., par_graine=true)` et `voir_code=true` avant toute interprétation ; vérifier la formule de `I_s` dans le code exécuté (R202).
5. Rendre une décision sur l'axe B : `I_s` non nul et borne par graine franche ⇒ interaction établie sur ce banc ; sinon ⇒ interaction non établie à ce budget, fil clos.

### Contraintes

Quota de développement : au plus 3 soumissions (1 principale + témoins + valeurs contrastées, plafond mécanique 10 exécutions). Hypothèses : une seule, enregistrée via `proposer_hypothese` avant toute soumission. Aucune conclusion tirée d'une expérience non `EXPERIMENT_VALID`. Cite le chemin du dossier d'expérience pour tout chiffre rapporté.
