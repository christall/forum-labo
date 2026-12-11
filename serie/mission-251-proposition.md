# Mission 251 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (251)

### Question exacte

> À n_taches=3 sous le runner p001, la montée à 40 graines rend-elle distinguable le contraste apparié rec 8 vs rec 0 de `retention_agregee_p001` par un test de signe-flip exact (p < 0.05), et publie-t-on par condition le couple distance inter-motifs minimale / distance intra-motif bruitée ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES : lire `pieces-labo/SYNTHESE-TECHNIQUE.md` et `SYNTHESE-BANALISEE.md`, puis `inventaire_experiences` et `lire_prototype(memoire-test)`. Ne pas ré-établir l'état depuis zéro.

I2. NOVELTY-CHECK, TROIS STATUTS SÉPARÉS : (a) DÉJÀ TRANCHÉ, hors sujet : le sens « le rappel chute avec le recouvrement » (pistes non lues, non citées comme preuve) ; (b) SOURCÉ ET UTILISÉ : sur deltas appariés, le test de permutation à retournement de signe énumère 2ⁿ motifs et sa p-value minimale atteignable est bornée par 2⁻ⁿ — c'est lui qui conditionne la décision (arXiv:2511.19794 et Clinical Biostats, [CLAIM_SUPPORTE]) ; (c) ÉCARTÉ SANS PREUVE : aucune source lue ne règle le nombre de graines requis pour un contraste apparié sur métrique discrète bornée ; ce vide est comblé par une règle interne déclarée (I4), jamais par une référence non lue.

I3. MÉTRIQUE DÉCISIONNELLE UNIQUE : `retention_agregee_p001` **à n_taches=3** (moyenne pos1+pos2, 4 motifs par tâche ⇒ pas de 0.125). Justification par recalcul sur 348 : son IC est (−0.625, 0.000) et elle est le SEUL contraste non certifié ; `retention_pos1` (−0.50,−0.25), `retention_pos3` et `retention_pos_finale` (−0.75,−0.50) sont déjà certifiées à nt=3 ; l'agrégat à nt=5 est déjà certifié (−0.625,−0.3125). Toute autre métrique est rapportée en DIAGNOSTIC.

I4. TAILLE n ET DÉCISION : la décision repose sur le test exact de signe-flip, dont la p-value minimale est 2⁻ⁿ (n=40 ⇒ ≈ 9e-13) ; la largeur est une contrainte secondaire : sd appariée observée sur la métrique décisionnelle en 348 = 0.3146 ⇒ demi-largeur 1.96·sd/√n = 0.098 à n=40. Retenir **n = 40**. Déclarer que le contraste est à support DISCRET (~17 valeurs possibles) : l'IC BCa est une approximation de magnitude, jamais le critère de décision. Le seuil « ≥ 75 % de signes concordants » n'est PAS un critère séparé : le test de signe-flip intègre déjà la concordance, l'ajouter créerait une conjonction redondante.

I5. MÉCANISME DÉCLARÉ : l'agrégat nt=3 moyenne pos1 (mesurée après le dernier `apprendre`) et pos2 (mesurée AVANT l'apprentissage de la tâche 3). Le zéro de l'IC vient de pos2 (diff +0.25 sur une graine, sd 0.5204). Toute conclusion porte sur cette moyenne, JAMAIS sur « l'érosion de la tâche la plus ancienne » seule ; `retention_pos2` est rapportée comme diagnostic décisionnel secondaire.

I6. DIAGNOSTIC OBLIGATOIRE, NON DÉCISIONNEL : (1) couple `dist_min_inter_motifs` ET `dist_moy_intra_motif_bruite` par condition (R280) — vérifié en 348 : 3,4,4 à rec 0 → 1,1,1 à rec 8, intra constant à 4.0, donc la chute d'`acquisition_pos3` (1.0 → 0.5) est portée par la distance inter-motifs, pas par le bruit intra-motif ; (2) `retention_pos1/pos2/pos3/pos_finale` et `acquisition_pos3` par graine ; (3) `n_bits_communs_effectifs` NON exigée : tautologique (= recouvrement, valeurs uniques {0,4,8}) ; (4) ρ publiée comme estimation, sans seuil.

I7. CLÔTURE ÉCRITE D'AVANCE : (α) p(signe-flip) < 0.05 à n=40 ⇒ contraste DISTINGUABLE (au sens du test exact, jamais « certifié » ni « preuve qualifiée ») ; (β) p ≥ 0.05 à n=40 ⇒ fil CLOS sur « non distinguable à 40 graines », AUCUN nouveau banc ; (γ) le runner p001 ne permet pas `seeds` > 3 sans modifier le protocole versionné (il déclare `seeds [0,1,2]`) ⇒ fil CLOS par défaut d'instrument, précédent 247 ; (δ) toute extension du protocole est déclarée comme MODIFICATION EXPLICITE avant exécution, jamais après.

I8. RÉGIME DÉCLARÉ : **B (EXPLORATION)**. Aucun résultat exploratoire n'est présenté comme preuve qualifiée.

I9. FORMAT DES RÉSULTATS : toute affirmation de résultat s'écrit UNIQUEMENT `##H<id>#CONFIRMEE#` / `##H<id>#REFUTEE#` / `##E<id>#VALID#` / `##E<id>#INVALID#`. Une affirmation non marquée n'est pas opposable.

I10. PHRASE DE FINALITÉ : cette mission sert la finalité parce que `memoire-test` n'a aucune référence courante et que v001/v002 ne sont qu'`executee` — aucune qualification n'est possible tant qu'un contraste apparié n'est pas distinguable sur l'érosion mesurée par son propre banc.

### Hors périmètre

Modification du protocole p001 non déclarée ; création d'un cinquième banc ; test du sens du recouvrement ; seconde valeur de `temoin_canal` (le code lève `ValueError` : modification de banc) ; promotion d'une version ; dépenses externes.

### Ce que vous avez à faire

1. Lire les sources vivantes et `lire_prototype(memoire-test)`.
2. Vérifier que le runner p001 accepte `seeds` > 3 sans modification du protocole (issue I7.γ sinon).
3. Exécuter le banc de recouvrement avec `seeds` = 0..39, recouvrement ∈ {0,8} (rec 4 en diagnostic), n_taches = 3.
4. Publier par graine : `retention_pos1`, `retention_pos2`, `retention_pos3`, `retention_agregee_p001`, `acquisition_pos3`, `dist_min_inter_motifs`, `dist_moy_intra_motif_bruite`.
5. Calculer le contraste apparié rec8−rec0 sur `retention_agregee_p001` (nt=3) : test de permutation à retournement de signe (p exacte), IC BCa en magnitude, ρ (estimation).
6. Appliquer I7 et rapporter le verdict au format I9.

### Contraintes

Quota de développement : ≤ 2 soumissions. Aucune nouvelle hypothèse. Régime B, pas de qualification. Marqueurs exacts DEBUT/FIN PROPOSITION, chacun une seule fois. Toute affirmation de résultat marquée au format I9.
