# Mission 241 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (241)

### Question exacte

> Le protocole p002-v0 du runner, exécuté sur le prototype memoire-test via repondre() sans modifier code.py, publie-t-il une matrice graine × capacité dont le contraste apparié dépasse sa dispersion, témoin d'identité réussi et saturation publiée ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, `lire_prototype("memoire-test")`, `inventaire_experiences`. État connu (240) : p001 `hash_runner e4fb211cee5ebe04`, 4 métriques scalaires, `seeds [0,1,2]`, dim 16, 3 tâches × 4 motifs, bruit 2 bits, 3 pas ; v001/v002 `executee`, aucune `evaluee`, référence courante aucune ; cycle 425 vide. Ne pas ré-établir l'état par souvenir.

I2. NOVELTY-CHECK DÉJÀ FAIT (240) — NE PAS LE REFAIRE. ACQUIS sourcés : (a) la matrice R[i,j] et son protocole sont un standard publié (Lopez-Paz & Ranzato, NeurIPS 2017 : R[i,j] = performance sur la tâche j mesurée APRÈS apprentissage de la tâche i ; Chaudhry et al. arXiv:1902.10486 ; MDPI Equal-Byte Non-Inferiority). (b) αc = 0,138 (Hopfield, motifs aléatoires) est un repère d'échelle, PAS une prédiction. OUVERT : notre implémentation, notre régime p/N, notre résolution. Toute affirmation de résultat s'écrit uniquement sous forme marquée `##H<id>#CONFIRMEE#`, `##H<id>#REFUTEE#`, `##E<id>#VALID#`, `##E<id>#INVALID#` (`<id>` littéral dans les exemples) ; un marqueur sans preuve au registre est rejeté.

I3. LE RUNNER EST LA SEULE SOURCE DE VÉRITÉ (doc du prototype). p002-v0 est une NOUVELLE VERSION DU PROTOCOLE du runner, pas un banc parallèle : la matrice est calculée exclusivement à partir des sorties `repondre(proto, entree)` du prototype, `code.py` non modifié. Une matrice fabriquée depuis un générateur de motifs propre au script est un ÉCHEC DE CONTRAT, même si le script a importé et appelé le prototype.

I4. NATURE DU FACTEUR `capacite`, ÉCRITE AVANT EXÉCUTION. `capacite` doit modifier le NOMBRE DE MOTIFS STOCKÉS (donc p/N réel, publié par cellule) — jamais une étiquette d'indexation ni un simple renommage. Une ligne de sortie par (graine, capacite, tâche_source, tâche_cible, repetition) ; `repetition ∈ {1,2}` est OBLIGATOIRE, sinon le témoin d'identité est invérifiable après coup.

I5. TÉMOINS — ATTENTES ÉCRITES. (i) Identité : même cellule (graine, capacite) exécutée deux fois (`repetition` 1 et 2) → matrice BIT-IDENTIQUE ; si échec, déclarer « instrument non reproductible » et s'arrêter là. (ii) Permutation : échanger l'étiquette `capacite` entre deux cellules sans changer les données → la matrice doit être IDENTIQUE à celle de la cellule source ; sinon le banc lit l'étiquette autrement que par les données et la comparaison est invalide. Aucun écart n'est interprétable avant (i) réussi.

I6. CRITÈRE QUANTITATIF APPARIÉ + DIAGNOSTIC DE SATURATION. Discriminer signifie : contraste APPARIÉ PAR GRAINE entre les deux niveaux de capacité, avec écart-type de la différence et intervalle de confiance publiés. « Non bit-identique » n'est PAS recevable. Publier en plus le TAUX DE CELLULES à 1,0 et à 0,0 : la doc du prototype déclare la tâche triviale sur motifs bien séparés, donc un contraste nul peut venir d'un PLAFOND et non d'une inertie du facteur. Nombre de graines = variable du contrat : ≥ 8, ou 3 avec clause de non-conclusion écrite d'avance.

I7. MOMENTS EN POSITION ORDINALE. Chaque métrique est datée par sa POSITION dans la séquence des phases (« après la phase N »), jamais « à la fin » — le moment est constitutif de la métrique (Lopez-Paz & Ranzato). Pour `retention`, publier les DEUX moments (avant et après la phase d'éviction) si le code le permet. ATTENTION : cette mission ne peut PAS trancher le moment de `retention` par un test d'hypothèse (toute nouvelle hypothèse est interdite) — elle publie, elle ne conclut pas causalement.

I8. CLÔTURE ÉCRITE D'AVANCE. (a) Matrice publiée + témoin d'identité réussi + contraste apparié dépassant sa dispersion → p002-v0 DISCRIMINANT, la mission suivante peut être une candidate. (b) Témoin d'identité échoué → « instrument non reproductible », une seule correction technique, pas de conclusion. (c) Contraste nul avec saturation élevée (I6) → « plafond de tâche », PAS « facteur inerte » : le fil est clos sur fait d'instrument et la mission suivante doit durcir la tâche. (d) Sinon → « résolution insuffisante », fil clos, pas de quatrième affinage.

### Hors périmètre

Modification de `code.py` ; `soumettre_candidature` ; promotion/restauration de version ; nouveau banc sur P=17 ; réouverture des fils clos (audit contrat↔metrics.json, SI, KV×rejeu, dose/collapse) ; toute nouvelle hypothèse ; dépenses externes.

### Ce que vous avez à faire

1. Lire les sources vivantes (I1) et confirmer l'état réel.
2. GELER dans le texte soumis, avant tout développement : noms exacts des métriques, position ordinale de chacune, nature du facteur `capacite` (I4), graines, grille de capacite, p/N par cellule.
3. Soumettre UNE version du protocole du runner via `soumettre_developpement`, contrat en 10 points, qui exécute le prototype via `repondre()` (I3), écrit une ligne par (graine, capacite, tâche_source, tâche_cible, repetition), exécute les deux témoins (I5), publie le contraste apparié, sa dispersion et le taux de saturation (I6).
4. Relire `lire_resultats(par_graine=true)` et vérifier la grille complète ET le témoin d'identité AVANT toute lecture d'écart.
5. Appliquer I8 et rendre la décision au format exact.

### Contraintes

Quota de développement : au plus 2 soumissions via `soumettre_developpement`, comptées par le système (le quota réel restant est affiché dans chaque réponse et consultable via `verifier_fait_interface(quota_soumissions)`) ; 0 via `soumettre_candidature`. Aucune nouvelle hypothèse ne peut être proposée : toute mesure est publiée comme observation de protocole. Le rapport final contient le livrable complet et fermé et la décision au format « DECISION P1 : <un seul de SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT> — justification ». Toute affirmation de résultat s'écrit sous forme marquée (`##H<id>#CONFIRMEE#`, `##E<id>#VALID#`, etc.) ; une affirmation non marquée n'est pas opposable. Citer le chemin du dossier (`experiences_labo/...`) et le SHA256 du manifeste pour tout résultat rapporté.
