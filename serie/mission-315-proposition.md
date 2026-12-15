# Mission 315 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Ce banc T0, à graine fixée et budget de tokens compté (tokens_vus publiés), reproduit-il ses courbes d'apprentissage pas-à-pas entre deux processus séparés au niveau déclaré, et produit-il sur copie/Dyck/mod-p une baseline au-dessus d'un plancher écrit avant exécution ?

(271 caractères, citation `>` isolée sur sa propre ligne.)

### Invariants

I1. **Antériorité et étude préalable (obligatoire, avant toute expérience)** : (1) lire nanoGPT (`model.py` : licence, dépendances, config, `GPTConfig`) — `proposer_ressource` `lu=true`, `soumettre_fiche` si claim ; le chiffre « ≈124 M param. par défaut » est une **piste de recherche**, à vérifier par lecture avant d'être écrit comme fait ; (2) `chercher_web` + `proposer_ressource` sur la **question testée** (reproductibilité pas-à-pas d'un entraînement à graine fixée sur CPU) avec verdict écrit (déjà établi / partiellement établi / ouvert) ; (3) n'exécuter l'expérience que sur l'aspect NON établi ; si tout est établi, documenter et s'arrêter sans expérience.

I2. **Configuration écrite, pas un nom** : n_layer, n_head, n_embd, block_size, vocab **et décompte de paramètres calculé par le script et publié dans `metrics.json`** (jamais recopié à la main dans le rapport), dans [0,3 ; 1] M.

I3. **Reproductibilité au niveau déclaré** : même version de torch (nommée), même image de VM (nommée), `torch.set_num_threads(1)`, CPU, deux processus séparés. `use_deterministic_algorithms(True)` = garde-fou, pas garantie (doc PyTorch `[CLAIM_SUPPORTE]`). Le protocole publie `max|Δ|` mesuré sur la **courbe pas-à-pas** (vecteur de losses par pas, pas un scalaire final) et, si possible, sur les prédictions par exemple.

I4. **Calibration → seuil → comparaison, avec décision et rapport d'échelle** : la calibration est un **couple de deux processus à graine X** (`max|Δ|_X` observé) ; le seuil toléré est écrit après calibration, avant les runs de comparaison ; les runs de comparaison sont un **couple de deux processus à graine Y ≠ X** ; le seuil n'est pas révisé. **Comparaison réussie si `max|Δ|_Y ≤ seuil` ; sinon le protocole publie l'écart mesuré et déclare le test de reproductibilité ÉCHOUÉ.** Le protocole publie aussi le **rapport `max|Δ|_Y / σ_inter-graines`** (σ = écart-type inter-graines de la loss). **Le protocole versionné fixe AVANT exécution le nombre de graines du modèle pour σ (≥3) ; si ce nombre n'est pas atteint dans le budget de la phase 0, le rapport n'est pas publié et le test (ii) est déclaré NON INTERPRÉTABLE — ce qui est un résultat, pas un échec silencieux.** Si σ est sous un **plancher numérique déclaré** dans le protocole (par ex. 1e-6), le rapport est publié comme non calculable et ne déclenche pas la clause d'inutilisabilité ; au-dessus de ce plancher, un rapport ≫ 1 déclare la reproductibilité **inutilisable comme instrument de comparaison**, quel que soit le verdict « réussi ».

I5. **Attestation par phase, objet nommé** : `hash` du tenseur de données générées ; `hash` des poids initiaux ; `max|Δ|` des logits au premier pas ; `max|Δ|` de la courbe de loss pas-à-pas ; `max|Δ|` des métriques d'évaluation.

I6. **`tokens_vus` par bras et par graine, incrémenté par l'optimiseur** (jamais dérivé de `n_pas × batch × seq_len`) et publié dans `metrics.json` ; **condition appariée PAR TEST** : pour le test (i) (même bras, deux processus) l'égalité est une vérification de boucle ; pour le test (ii) (baseline vs modèle) l'écart ≤1 % est la condition d'interprétabilité.

I7. **Un plancher unique retenu, écrit AVANT exécution**, nommé par tâche (copie → fréquence marginale ; Dyck → pile observable ; mod-p → conditionnel au préfixe) ; l'autre publié en information, pas critère. **Sur Dyck, le protocole déclare explicitement laquelle des deux baselines est utilisée (tirage aléatoire ou pile observable) ; si c'est la pile observable, elle est nommée « baseline structurée », pas « ordre aléatoire ».**

I8. **Baseline ≥3 graines, dispersion publiée** (moyenne ± écart ou bootstrap). La baseline dépasse le plancher si la **borne basse** de son intervalle de graines est > plancher. **Arbitrage d'acceptation T0 : borne basse > plancher sur AU MOINS UNE des trois tâches ; les deux autres publiées avec leur intervalle, sans conclusion.**

I9. **Deux tests séparés** : (i) reproductibilité = deux processus, même graine, **même bras** ; (ii) baseline vs modèle = graines appariées ou non, **à déclarer**. Ce qui n'est PAS apparié (pas, taille de modèle, taille de lot, stockage annexe) est écrit noir sur blanc.

I10. **Régime A** (développement) : aucun marqueur H/E posable ; « consolidation / révision / désapprendre » exclus du protocole T0 ; **Porte 1 (Fable 5.2, superviseur) = condition de lancement** (§4 du programme). Le seuil calibré n'est valable que pour la version de torch et l'image de VM nommées ; tout changement invalide le seuil et exige recalibration.

### Hors périmètre

Exécution d'expérience hors du banc T0 ; soumettre_developpement sur un autre banc ; nouvelle hypothèse ; dépenses externes ; toute mesure de compétence fonctionnelle avancée (acquisition, rétention, généralisation) — T0 est le banc, pas la mesure.

### Ce que vous avez à faire

Construire `banc-t0/` : petit Transformer décodeur (style nanoGPT, licence MIT, ~0,3–1 M paramètres, contexte 64–128, CPU, torch CPU déjà installé) entraîné de zéro ; tâches synthétiques graduables (copie, Dyck/parenthèses équilibrées, arithmétique modulaire) ; protocole versionné (dimensions, pas, graines, métriques) ; baseline « ordre aléatoire » reproduite et publiée avec dispersion ; coût mesuré en tokens/exemples ; appliquer I1–I10 ; livrable = `banc-t0/` + rapport T0. Critère d'acceptation : même graine → mêmes courbes (au niveau déclaré, `max|Δ|` publié, décision I4 écrite) ; la baseline dépasse le hasard de façon nette sur au moins une tâche (borne basse > plancher, I8).

### Contraintes

Quota de développement : selon la session d'exécution. Hypothèses : aucune nouvelle. Régime A : aucun marqueur H/E. Porte 1 (Fable 5.2, superviseur) condition de lancement. Version torch et image VM nommées dans le protocole.
