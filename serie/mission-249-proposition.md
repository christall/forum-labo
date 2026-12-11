# Mission 249 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (249)

### Question exacte

> Rendre memoire-test informatif en régime B : sur 3 graines appariées, la rétention finale (position finale, n_taches=3, recalculée par le banc) décroît-elle avec le recouvrement (0/4/8) ? Le banc publie graine, provenance des métriques et témoin canal.

### Invariants

I1. Lire d'abord `lire_prototype(memoire-test)` — p001 : `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, `seeds=[0,1,2]`, `hash_runner=e4fb211cee5ebe04` ; métriques `acquisition`/`retention`/`generalisation`/`cout` ; registre v001/v002 `executee`, **référence courante : aucune** — puis `decrire_experience` sur tout script de `banc/` utilisé. Ne jamais déduire un paramètre ni le sens d'une métrique depuis son nom.

I2. Régime **B (EXPLORATION)** déclaré : mesures reproductibles, comparaison entre conditions, **sans contrat de qualification**. Aucun résultat exploratoire n'est présenté comme preuve qualifiée. Régime C exclu (aucune version `evaluee`).

I3. Grille chiffrée FIXÉE d'avance, **7 exécutions** sous le plafond de 10 (1 principale sans argument + recouvrement ∈ {0,4,8} + n_taches ∈ {3,5} + 1 témoin `temoin_canal`). `n_taches=5` est une **condition de robustesse rapportée, non décisionnelle**, et tourne sur les **mêmes graines 0/1/2**. `bruit_test_bits` n'est pas une variable manipulée.

I4. Clauses mécaniques vérifiables dans le code exécuté : (a) clés énumérées une par une, jamais de template (`retention_pos1..3`, `acquisition_pos1..3`, `seed`, `temoin_canal`) ; (b) chaque `args.<nom>` réellement lu ; (c) colonne `seed` **égale à la graine du tirage, jamais `None` ni absente — la valeur 0 est valide** (p001 utilise `seeds=[0,1,2]`) ; (d) `temoin_canal` écrit inconditionnellement. (c) et (d) bloquantes : si l'une manque, le run est déclaré « canal/runner », pas un résultat.

I5. **Provenance des métriques — prescriptive.** Le protocole p001 définit `retention` comme « précision moyenne sur les tâches antérieures (motifs bruités) » : un **agrégat sans position**. Elle varie avec le recouvrement mais **pas avec la position de tâche** ; elle ne peut donc pas porter la pente décisionnelle. Pour la métrique décisionnelle, le banc **recalcule** `retention_pos<k>` (prédictions de `repondre` sur les motifs bruités de la tâche k, après le dernier `apprendre`) ; les quatre métriques de p001 sont **rapportées en regard, jamais substituées**. Le rapport déclare ce choix et son motif.

I6. **Décision = pente de `retention_pos_finale` recalculée par le banc (I5), en fonction du recouvrement, par graine, à `n_taches=3` FIXÉ**, prise au niveau du **contraste apparié par graine** (mêmes graines entre conditions), jamais sur les moyennes de niveaux (R278). `acquisition`@8 est une **lecture de diagnostic, non décisionnelle**.

I7. **Seuil de distinguabilité écrit** : pente distinguable de zéro si — et seulement si — l'**IC bootstrap 95 % sur les 3 pentes appariées exclut zéro** ET **les 3 pentes ont le même signe**. Sur 3 graines, cette conjonction est **rarement atteignable** : c'est le cas probable, pas le cas d'échec (arXiv:2511.19794 [CLAIM_SUPPORTE]).

I8. Mesure par position de tâche ; la limite « résolution intra-tâche non mesurable à `pas_par_tache=3` » est déclarée.

I9. Si `proposer_hypothese` est refusée, l'hypothèse testée est portée dans le texte du rapport, sans enregistrement au registre — le dire explicitement.

I10. **Moment de la mesure** : `retention_pos<k>` mesurée **APRÈS** le dernier `apprendre`, sur les positions antérieures.

I11. **Métrique morte** : si `retention_pos1..3` sort identique sur les trois recouvrements, le rapport **exige une explication** et **ne conclut pas** « pas d'effet ». Il publie d'abord le **compteur de recouvrement effectif** (nombre de bits communs entre motifs de tâches différentes) : si ce compteur est constant, la variable est morte, pas l'effet. Précédents 324/325/326.

I12. **Recevabilité de l'artefact** : `retention` est une précision moyenne, donc dans [0,1]. Tout artefact publiant une rétention hors [0,1] est un défaut de calcul à corriger, pas un résultat.

### Hors périmètre

Modification de `code.py` (`soumettre_candidature`), promotion/restauration de version, second prototype, contrat de qualification (régime C), dépenses externes, exécution hors du banc soumis.

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)` ; vérifier la signature réelle de `creer`/`apprendre`/`repondre` avant d'écrire le banc.
2. Écrire le banc : motifs binaires à recouvrement contrôlé (bits partagés = paramètre du banc), boucle sur les 7 exécutions, `apprendre` par pas, `repondre` par position, mesure après la dernière phase (I10).
3. Publier les clés d'I4, la provenance (I5), le compteur de recouvrement effectif (I11), bornes [0,1] (I12).
4. Soumettre via `soumettre_developpement` avec un contrat en 10 points conforme à I3 (7 ≤ 10).
5. Rapporter par graine : pente à `n_taches=3` en contraste apparié, IC bootstrap, signe des 3 pentes ; diagnostic A1/A4 par `acquisition`@8.
6. Conclure : (i) courbe par graine non constante → informatif ; (ii) rétention constante à recouvrement élevé avec `acquisition` chutant → A1 ; (iii) `temoin_canal` absent ou `seed` vide → canal/runner, bascule ; (iv) `acquisition`=1.0 même à recouvrement 8 → A4 ; (v) pente non distinguable au sens de I7 → clore « mesure lisible, pouvoir discriminant insuffisant à 3 graines », successeur = **montée en graines du runner**, PAS un quatrième banc.

### Contraintes

Quota de développement : 3 soumissions maximum par session (compteur `quota_soumissions`), et **7 exécutions** planifiées (≤ 10). Ne pas resoumettre un code déjà réussi sans raison nouvelle. Toute affirmation de résultat s'écrit sous forme marquée (`##H<id>#CONFIRMEE#`, `##H<id>#REFUTEE#`, `##E<id>#VALID#`, `##E<id>#INVALID#`) ; une affirmation non marquée n'est pas opposable. Citer le chemin `experiences_labo/...` et le SHA256 du manifeste pour tout résultat. Ne pas présenter un résultat de régime B comme preuve qualifiée. Cette mission sert la finalité parce qu'une IA apprenante durable ne se démontre que par une courbe par graine qui distingue des conditions, et qu'aucun artefact de `memoire-test` n'en publie aujourd'hui.
