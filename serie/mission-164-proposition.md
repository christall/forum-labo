# Mission 164 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## Proposition de mission suivante (164)


## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur le banc quatre bras étendu (tanh 6→2, deux tâches, cibles ±1), à a=0, le bras `rejeu_kv` (rejeu contingent dans les POIDS + protection KV de la sortie) donne-t-il un `old_mse_brut` pré-fusion inférieur à celui de `kv_seule` — et l'écart `contingent − rejeu_kv` diffère-t-il de l'écart `gele − kv_seule` (interaction) ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md et SYNTHESE-BANALISEE.md, puis `inventaire_experiences(tous_les_cycles=true, limite=100)` dans le MÊME tou (R197). Ne pas ré-établir l'état depuis zéro.

I2. NOVELTY-CHECK = PLANCHER DE CITATION ET BORNE DE REVENDICATION. Deux sources [CLAIM_SUPPORTE] du forum DOIVENT être citées : **Sarfraz, Arani & Zonooz 2022 (CoLLAs, PMLR v199**, https://proceedings.mlr.press/v199/sarfraz22a/sarfraz22a.pdf) — combinaison rejeu + consolidation déjà proposée et évaluée, sans décomposition factorielle à budget compté ; **Kumaran, Hassabis & McClelland 2016 (TiCS 20(7):512-534**, https://pubmed.ncbi.nlm.nih.gov/27315762) — complémentarité théorique, sélection des rejeux ouverte, aucune prédiction quantitative d'interaction. La 164 ne revendique JAMAIS « composer rejeu et protection » ; elle revendique la DÉCOMPOSITION FACTORIELLE APPARIÉE. Elle ne teste ni ne falsifie CLS : elle mesure un MÉCANISME.

I3. COMPOSITION, JAMAIS LE SENS D'UN EFFET ISOLÉ. ÉTABLIS et non re-testés : rejeu contingent < non_contingent sur `old_mse_brut` (228/294) ; KV protège la sortie fusionnée (212/213/217/219/223). **FAIT MESURÉ (228, par graine, a=0) : `contingent` (0,0054–0,0064) est PIRE que `gele` (0,00227)** — le rejeu réduit la dégradation par rapport à `no_replay` (0,030–0,068) mais n'améliore pas la rétention absolue. Donc le comparateur principal est `kv_seule`, pas `contingent`.

I4. POINT DE MESURE ET SES DEUX LIMITES ÉCRITES (R197). Métrique principale = `old_mse_brut` : fiche `banc_quatre_bras.py`, « rétention réelle dans les poids, pré-fusion » ; fiche `protection_kv_durci.py`, « la rétention RÉELLE dans les poids ». **LIMITE 1 (fiche)** : « un `old_mse_brut` < `conv_phase1` ne signifie pas "rétention améliorée" (polarisation possible) » — critère en ÉCART DE MSE, jamais « supériorité de rétention ». **LIMITE 2 (fiche)** : « les 8 exemplaires de chaque tâche sont IDENTIQUES — le rejeu est une direction constante par tâche » : non transposable à un rejeu stochastique. `conv_phase1` = « contrôle de convergence, jamais une mesure de rétention ». Code exécuté relu (`voir_code=true`) avant toute interprétation.

I5. BANC = `banc_quatre_bras.py` ÉTENDU, DEUX BRAS AJOUTÉS, ANCRE DOUBLE. FAITS : bras `gele`/`no_replay`/`contingent`/`non_contingent`, `seed = graine_debut + g`, `--bras` (défaut « tous ») ; VALID = **228** (`experiences_labo/banc_quatre_bras-20261125-174521-372508`) et **294** (`experiences_labo/banc_quatre_bras-20261205-141957-410891`), 40 enreg. ; **295** (VALID, 50 enreg., `experiences_labo/dev-20261205-142816-008282`) ajoute `n_scalaires_etat__gele`. **Ancre** : à `--graine_debut 1000 --graines 5`, `contingent` a=0 doit redonner 0,005380 / 0,006382 / 0,005774 / 0,006298 / 0,006235 et `no_replay` a=0 : 0,030041 / 0,067567 / 0,050879 / 0,058983 / 0,055623. Écart non nul ⇒ RUPTURE D'EXTENSION déclarée, aucun verdict. **Ancre 212/213 REJETÉE** (`conv_phase1` facteur 1,008 sur 228 contre 46 sur 212/217).

I6. PARAMÈTRE `a` NON MANIPULABLE ; a=0 EST LE RÉGIME DE VERDICT. Fiche : « `--a` : non lu par le code, grille codée en dur [0.0, 0.5] (ne pas déclarer a manipulé au contrat) ». **FAITS MESURÉS (228)** : à a=0.5, `contingent` donne old = new bit-à-bit (régime SATURÉ) ; `non_contingent` reste ≈ 3,77–3,81 (plancher de destruction, quasi identique à a=0) ; `no_replay` passe de 0,030–0,068 à 2,66–3,28. **a=0.5 n'est donc PAS un contrôle de saturation uniforme** : deux bras y sont au plancher, un s'effondre. Le décrire ainsi dans le rapport, jamais comme « contrôle de saturation » global.

I7. CONTRÔLE DE NULLITÉ : INTERACTION, PAS PRÉSENCE. (a) **FAIT MESURÉ** : `gele` a `old_mse_brut` = `conv_phase1` par graine sur les deux régimes ; point « sans rien », dénominateur de PROTOCOLE ; `gele` ne fait aucun pas en phase 2 : **hors contraste**, jamais référence d'acquisition. (b) Supprimé : 212/213/217/219 donnent des `old_mse_brut` identiques graine par graine (R188). (c) Contrôle utile = **interaction** : comparer par graine `old_mse_brut(contingent) − old_mse_brut(rejeu_kv)` à `old_mse_brut(gele) − old_mse_brut(kv_seule)` ; écarts indistinguables (IC chevauchant 0) ⇒ « la KV n'interagit pas avec le rejeu sur les poids : composition additive sur voies séparées ».

I8. PRÉCONDITIONS D'INTERPRÉTABILITÉ, DONT L'ÉCHEC EST UN RÉSULTAT PUBLIÉ. (a) `norme_rejeu_mesuree` par graine et par bras actif — **contrôle de NON-NULLITÉ seulement** (le rejeu a bien lieu), jamais preuve d'appariement : β est identique par construction, la norme ne peut varier que par l'état. `norme_appariee_effective` **RETIRÉE** (1.0/0.0 par construction, R188). (b) Non-dégénérescence, PAS appariement d'acquisition : fait (228), `non_contingent` a la plus faible `new_mse_brut` (0,0016–0,0024) tout en détruisant l'ancienne ; exiger `new_mse_brut(b) < old_mse_brut(b)` par graine, bras actifs seulement (`gele` exclu : 1,69–3,81). (c) Budget d'état COMPTÉ en scalaires réellement émis PAR BRAS (le rejeu ajoute un tampon). (d) `kv_seule` et `rejeu_kv` attestent qu'ils modifient réellement leurs poids (leçon 304/293). Deux phrases de clôture écrites d'avance.

I9. BORNES D'ORDRE DE GRANDEUR (R91). (a) a=0 : `contingent` 0,0054–0,0064 ; `no_replay` 0,030–0,068 ; `gele` = `conv_phase1` 0,00227–0,00229 ; `non_contingent` 3,73. (b) a=0.5 : `contingent` 0,0335–0,0382 (old=new) ; `no_replay` 2,66–3,28 ; `non_contingent` 3,77–3,81 ; `gele` 0,00193–0,00195. (c) `new_mse_brut` sous `gele` = 1,69–3,81 : acquisition jamais faite. (d) Banc KV : `old_mse` sous λ=1 vaut 1,000000 par protocole (219).

I10. CRITÈRE : ÉCART DE `old_mse_brut` BRUT + INTERACTION I7(c) ; Δ_add = DIAGNOSTIC (R188). Critère sur la métrique BRUTE (plus bas = mieux), jamais « rétention supérieure » (I4). **Comparaison PRINCIPALE** : `old_mse_brut(rejeu_kv)` vs `old_mse_brut(kv_seule)`, par graine appariée — c'est la seule qui teste si le rejeu ajoute quelque chose à la KV. **Comparaison SECONDAIRE** : vs `contingent` (comparateur défavorable, cf. I3). `r(b) = 1 − old(b)/old(gele)` : affichage seulement, peut être négatif — attendu. Δ_add = r(rejeu_kv) − [1−(1−r₁)(1−r₂)] en diagnostic. **`kv_seule` : cellule SANS ancrage antérieur**, valeurs produites ici. **PUISSANCE** : `--graines ≥ 12`, contraste par graine appariée. **Phrases de clôture** : (i) IC de l'écart principal chevauchant 0 ⇒ « composition NON TESTÉE (puissance insuffisante), pas réfutée » ; (ii) IC de Δ_add chevauchant 0 ⇒ « additivité NON DISTINGUÉE de la synergie » ; (iii) budget d'état non apparié ⇒ « composition NON TESTÉE, pas réfutée ».

I11. MÉTRIQUES DÉCLARÉES = MÉTRIQUES ÉCRITES (R180, R190). Aucun nom à `<bras>` ou `<forme>` : un nom concret par bras. Émis par bras ET par graine : `old_mse_brut`, `new_mse_brut`, `conv_phase1`, `beta_effectif`, `norme_rejeu_mesuree`, `n_scalaires_etat__<nom concret>`, `lambda_utilise`. Séries par exemple archivées (`_labo.serie`). Seul EXPERIMENT_VALID étaye un verdict ; citer `experiences_labo/...` ; 232 = EXECUTED_UNVALIDATED, observation technique seulement.

### Hors périmètre

Nouvelles hypothèses hors registre, réouverture du fil trace/déclencheur (clos au ch. 10), modification du banc certifié `protection_kv_durci.py` sans décision enregistrée, déclaration de `a` comme variable manipulée, test de la théorie CLS elle-même, dépenses externes.

### Ce que vous avez à faire

1. Lire les synthèses vivantes et l'inventaire élargi (I1) ; appeler `decrire_experience("banc_quatre_bras.py")` et `lire_resultats(228, par_graine=true)` dans le même tou ; confirmer l'ancre de I5 et les faits de I3/I6.
2. Enregistrer l'hypothèse via `proposer_hypothese` AVANT toute direction, puis écrire le contrat en 10 points (I4–I11), sans déclarer `a` manipulé et sans `norme_appariee_effective`.
3. Soumettre le développement du banc étendu (quota ci-dessous) ; vérifier la reproduction contre 228 par graine (I5), relire le CODE EXÉCUTÉ (`voir_code=true`) avant toute interprétation, puis relire par graine (R194).
4. Rendre DECISION P1 selon I10 ; les trois phrases de clôture sont écrites avant l'exécution ; citer les deux sources de I2 et les deux limites de I4.

### Contraintes

Quota de développement : 2. Hypothèses : une seule, nouvelle, enregistrée au nom du forum. Cette mission sert la finalité parce qu'elle réalise la PREMIÈRE mesure d'INTERACTION entre deux mécanismes certifiés (rejeu contingent sur les poids × protection KV de la sortie) dans un banc déjà VALID, à budget d'état compté par bras — décomposition factorielle appariée, non la combinaison déjà établie par la littérature (Sarfraz 2022).
