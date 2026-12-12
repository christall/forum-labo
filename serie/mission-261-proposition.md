# Mission 261 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (261)

### Question exacte

> Mesurer n_evictions par étape et par graine sur memoire-test entraîné sous p002 : le compteur suit-il l'éviction, et la reprise d'état le restitue-t-elle sans écart ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` (SYNTHESE-TECHNIQUE.md, SYNTHESE-BANALISEE.md), `inventaire_experiences`, `lire_prototype("memoire-test")`. Ne pas ré-établir l'état depuis zéro.

I2. NOVELTY-CHECK SOURCÉ, PORTÉE PRÉCISE. Deux sources lues et enregistrées en [CLAIM_SUPPORTE] : Fusi, Drew & Abbott 2005 (Neuron 45(4):599-611) et Benna & Fusi 2016 (Nat. Neurosci. 19(12):1697-1706, DOI 10.1038/nn.4401). Ces deux références sont **déjà citées par PROTOTYPE.md** (section v003) : la session les a **lues**, elle ne les a pas découvertes. Ce que la littérature **établit** : l'existence du compromis stabilité/plasticité et le principe d'un état à plusieurs niveaux de plasticité. Ce qu'elle **n'établit pas** : la forme concrète de ce compromis sous capacité 12 / 5 tâches / 3 pas, ni la fidélité d'un compteur d'éviction à travers la sérialisation d'état. La mission teste ce qui n'est pas établi (I2 régime b), pas le sens d'un effet tranché.

I3. FAITS ACQUIS À NE PAS RE-MESURER. (a) `lire_resultats(354, par_graine=true)` établit : `etat_vers` rend 3 clés, `n_evictions` scalaire (`len_n_evictions = 1`), `desaccord_n_evictions = 0` sur 16 lignes — **mais `seed = None` sur les 16, donc aucun appariement par graine n'est lisible sur 354**. De plus `desaccord = 0` vaut **aussi dans la cellule où l'état est volontairement corrompu** : ce contrôle ne prouve pas la reprise réelle, il prouve l'insensibilité à une corruption qui ne touche peut-être pas la clé. (b) **L'exercice de la branche d'éviction est ACQUIS INDIRECTEMENT, et CONDITIONNEL à I4** : changer la règle (LRU v002 → fréquence v003) déplace les métriques du protocole (`retention_tache_suivie` 0.75 → 1.0, `acquisition` 1.0 → 0.6) ; une branche non exercée ne produirait pas ce déplacement. La mission ne re-teste pas l'exercice ; elle teste la **valeur du compteur**.

I4. CONTRÔLE DE TRACABILITÉ AVANT TOUTE CONCLUSION SUR LE DELTA v003. `lire_prototype` publie `retention_tache_suivie` v002 = 0.75, delta v003 = +0.3333, et la prose de PROTOTYPE.md publie la valeur finale **1.0**. Or `1.0 − 0.75 = 0.25 ≠ 0.3333` : la lecture **additive simple est exclue**, mais deux lectures restent ouvertes — delta **relatif** (0.75 × 1.3333 = 1.0) ou delta calculé **contre une autre base**. La mission lit `resultats-p002.json` de v003 et **déclare la convention** avant tout usage du delta. Ce n'est PAS une incohérence établie (le chiffre 1.0833 est un produit de calcul, jamais une valeur du registre) : c'est une convention à vérifier. Si I4 n'est pas résolu, I3b reste conditionnel et aucune comparaison de versions n'est conduite.

I5. RÉGIME DÉCLARÉ : **A (développement)**, une seule soumission. Le banc soumis doit : (i) `import code_proto` (chemin validé par 354) ; (ii) entraîner sur la grille p002 réelle (capacité 12, 5 tâches × 4 motifs, 3 pas, rejeu [[2,1],[3,1]], graines [0,1,2]) ; (iii) publier `n_evictions` **par étape et par graine**, avec `seed` **réellement renseigné** (354 ne le fait pas : I3a) ; (iv) publier `n_evictions` **avant et après** `etat_vers`/`etat_depuis` ; (v) ne modifier aucune des cinq métriques de p002.

I6. PERTINENCE. Cette mission sert la finalité parce que le prototype a un déclin intra-version non attribué (v002 : retention −0.5000, retention_tache_suivie −1.0000) et que v004≡v002 (deltas tous ±0.0000) ne peut être attribué ni à un mécanisme inerte, ni à une branche non exercée, ni au code illisible (259) : sans cette attribution, aucune version candidate suivante n'est jugeable.

I7. MÉTRIQUES ET MOMENTS. `n_evictions_etape` (après chaque `apprendre`, par étape, par graine) ; `n_evictions_reprise` (après `etat_depuis`, par graine) ; `desaccord_evictions` = `n_evictions_reprise − n_evictions_final`. Une mesure prise avant l'étape qui l'altère ne teste rien : les trois moments sont déclarés.

I8. CRITÈRE DE CLÔTURE NOMMÉ. Le fil est **clos par constat** si `n_evictions_etape` est non constant ET non nul sur au moins une graine. Il est **clos par défaut d'instrument** (jamais « d'attestation ») si `n_evictions_etape` reste nul sur les trois graines alors que 20 motifs > capacité 12 : cela prouve que le **compteur** ne suit pas la branche, pas que la branche n'agit pas (I3b l'a établie par un autre mécanisme). Jamais par `etape_courante`.

I9. FORMAT DES RÉSULTATS : `##H<id>#CONFIRMEE#` / `##H<id>#REFUTEE#` / `##E<id>#VALID#` / `##E<id>#INVALID#`, `<id>` littéral dans les consignes. Un marqueur sans fait au registre est rejeté. Une métrique identique sur toutes les valeurs contrastées exige une explication, jamais une conclusion automatique.

I10. CLAUSE QUOTA. Si `verifier_fait_interface(quota_soumissions)` renvoie 0 au lancement, la mission rend NON_TESTEE avec les constats I3 comme livrable, sans soumettre.

### Hors périmètre

Création d'un second prototype pour la même fonction ; modification des cinq métriques de p002 ; re-mesurage du contenu de `etat_vers` (acquis I3a) ; re-test de l'exercice de la branche (acquis I3b) ; toute nouvelle hypothèse hors attribution du déclin.

### Ce que vous avez à faire

1. Lire les sources vivantes (I1).
2. Exécuter le contrôle de traçabilité I4 sur `resultats-p002.json` de v003 et déclarer la convention du delta.
3. Vérifier la clause quota (I10) avant toute soumission.
4. Soumettre le banc décrit en I5 (une soumission), avec contrat en 10 points.
5. Publier les trois métriques et leurs moments (I7), par graine avec `seed` renseigné.
6. Déclarer le critère de clôture nommé (I8) et rendre la décision au format I9.

### Contraintes

Quota de développement : **1 soumission** (plus les témoins déclarés au contrat). Aucune nouvelle hypothèse hors attribution du déclin. Toute affirmation de résultat porte le marqueur du format I9 ; une affirmation non marquée n'est pas opposable.
