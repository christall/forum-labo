# Mission 209 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### Proposition de mission suivante (209)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur le banc P=17 à deux phases, avec table KV non initialisée en oracle et budget d'état déclaré des deux côtés, l'interaction mémoire KV fusionnée × rejeu contingent sur la rétention de A est-elle non nulle, et de quel signe ?

### Invariants

I1. AVANT toute exécution, appeler `proposer_hypothese` pour enregistrer l'hypothèse d'interaction KV × rejeu sur la rétention de A ; sans identifiant d'hypothèse, aucune expérience ne compte.

I2. BANC MINIMAL, 2×2 : `kv ∈ {0,1}` × `rejeu ∈ {0,1}`, 16 graines appariées, deux phases (A puis B) sur le même réseau, phase neutre de mesure. AUCUNE phase neutre supplémentaire, AUCUN troisième budget, AUCUN facteur d'ordre ni de similarité, AUCUN contrôle de similarité. Toute extension est hors périmètre.

I3. CONTRAT 10 POINTS ÉCRIT AVANT LE DÉVELOPPEMENT, déclarant : (a) le **témoin** et son nom exact dans `temoins` de l'inventaire (leçon 330 : écrit dans `lignes` ≠ exécuté au sens du contrat) ; (b) **le mécanisme KV nommé** — quelle écriture de table, quelle lecture, gradient à travers la fusion ou non (défaut de 330 : « append de slots, ni gel ni gradient », trois mécanismes confondus) ; (c) **les valeurs initiales de la table KV publiées** (vide / zéros / autre) — l'oracle de 325 peut être reproduit par une initialisation à y_A sans l'appeler ; (d) la **table KV effectivement mise à jour en phase 2** (défaut de 326 : table gelée) ; (e) le **budget d'état des deux côtés** (exemples conservés ET scalaires d'état) ; l'état (a) « nul par construction » est à DÉCLARER, jamais à omettre ; (f) la **ligne de code où `I_kr` est calculée** (boucle graine, R217).

I4. MÉTRIQUES PRIMAIRES SEULES, PAR GRAINE : `old_mse_A_postB` et `new_mse_B`. La dérivée `I_kr` (double différence sur les primaires des quatre cellules, calculée DANS la boucle graine) doit satisfaire **DEUX contrôles distincts**, tous deux obligatoires : (i) **arithmétique** — publier `max|I_kr − recalcul|` depuis les primaires publiées ; (ii) **interaction** — publier `max|I_kr + effet_simple|` par graine (R219 : dans 331, `max|I_new + effet_simple| = 0` exactement, 16/16, et `I_new` n'était qu'une réécriture). Un écart non nul au (i), un écart NUL au (ii), ou `I_kr` identique entre graines ⇒ métrique déclarée morte, verdict NON CONCLUANTE. Le calcul doit être **constaté dans le code exécuté** (`lire_resultats(voir_code=true)`), pas seulement déclaré.

I5. SEUIL FIXÉ D'AVANCE, jamais ajusté, UN SEUL contraste : ≥13/16 graines de même signe sur `I_kr` ET IC bootstrap excluant zéro ⇒ SOUTENUE (avec le signe) ; ≤11/16 ⇒ NON SOUTENUE, fil clos ; 12/16 ou IC contenant zéro ⇒ NON CONCLUANTE. Aucun test secondaire, aucune métrique de substitution.

I6. PUISSANCE AVANT CONCLUSION : publier la dispersion inter-graines de `I_kr` et la comparer à `|I_kr|` mesuré ; si la dispersion l'excède ⇒ NON CONCLUANTE **pour cause de puissance**, motif distinct de « mécanisme absent ». Aucune sd n'est déclarée a priori ; borne de référence : sd(old) ≈ 0.912 (332).

I7. NOVELTY-CHECK À SENS DOUBLE, cité dans le rapport : un claim **favorable** (198/199, résultat interne EXPERIMENT_VALID : interaction rejeu × SI positive en rétention 16/16, signe mixte en acquisition) et un claim **opposé** (Rouleau et al., NeurIPS 2018, `papers.neurips.cc/paper/8327` : à tampon suffisant, la performance est insensible à la structure des tâches précédentes) ; dire lequel des deux régimes ce banc exerce. arXiv:2502.03350 (l'erreur dépend des composantes de la matrice de similarité) est le motif écrit d'exclusion du fil « position ».

I8. AUCUNE conclusion au-delà de ce que I5 autorise : ni loi générale de composition, ni mécanisme cérébral par métaphore ; résultat **conditionnel** au régime et au budget publiés. Aucune inférence sur un troisième mécanisme.

### Hors périmètre

Modifier les bancs certifiés 324–332 ; rouvrir rejeu × SI (clos en 199) ; le fil « position dans la séquence » (non séparable de la similarité à tâches fixées) ; masque (gel total, R220) ; signe de la perturbation des poids (facteur isolé sans composition, hors I5) ; nouvelle propriété d'une couche isolée ; plus de deux phases ; plus de deux facteurs ; modèles de grande taille ; dépenses externes.

### Ce que vous avez à faire

1. Enregistrer l'hypothèse (`proposer_hypothese`), puis `decrire_experience` avant tout choix de script.
2. Écrire le contrat 10 points (I3) en y énonçant les cinq défauts à ne pas répéter (témoin non déclaré 330, oracle 325, table gelée 326, mécanisme KV non nommé 330, budget d'état omis) et la ligne de calcul de `I_kr`.
3. Soumettre **une seule fois** le développement du banc 2×2, 16 graines, deux phases.
4. Relire **par graine** (`lire_resultats`, `par_graine=true`) : primaires, `I_kr`, IC bootstrap ; contrôles mécaniques AVANT tout verdict — témoin présent dans `temoins`, mécanisme KV nommé et constaté dans le code exécuté (`voir_code`), valeurs initiales de la table publiées, table modifiée en phase 2, budget d'état lu des deux côtés, `I_kr` calculée dans la boucle graine, **les deux contrôles de I4**.
5. Appliquer I5–I8 sans les bouger ; rapporter dossier d'expérience et SHA256 du manifeste ; écrire DECISION P1 au format exact puis la pièce fermée.

### Contraintes

Quota de développement : **1 soumission** (plus au plus 2 corrections techniques documentées). Aucune nouvelle hypothèse hors I1. Le rapport final contient le livrable complet ET fermé, ET la décision P1. Toute métrique citée sans dossier et SHA256 n'est pas vérifiable.
