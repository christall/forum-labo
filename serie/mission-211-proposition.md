# Mission 211 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### Proposition de mission suivante (211)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur P=17 à deux tâches, l'effet simple d'une pénalité SI sur la rétention de A, contre un témoin d'importance permutée réellement distinct, est-il un effet de mécanisme ou un artefact d'instrument ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md (chap. 5 et 7) puis SYNTHESE-BANALISEE.md, `inventaire_experiences`, et les enseignements injectés. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. PROTOCOLE GELÉ. Banc 2×2 `rejeu`∈{0,1} × `si`∈{0,1} sur P=17 (tanh 6→2→1), phases A puis B (200 pas), phase neutre de mesure, 16 graines appariées, SGD manuel lr=0.05, mini-batch de rejeu de 8 exemples tirés dans A. SI déclaré en LISTE DE NOMS de paramètres (jamais une fraction scalaire). Budgets d'état déclarés en nombre des deux côtés (exemples rejoués ; paramètres SI) et publiés : l'appariement est un objet de mesure, pas un acquis.

I3. PUBLICATION DES CELLULES AVANT TOUTE DÉRIVÉE. Publier les quatre moyennes de `old_mse_brut` et de `new_mse` BRUTES. Valeurs de référence de 329, recalculées en 210 sur la modalité `temoin=='principal'` uniquement : old = 0.7748 / 0.4511 / 0.1194 / 0.1833 pour (rejeu,si) = (0,0)/(0,1)/(1,0)/(1,1) ; new = 0.2459 / 0.4538 / 0.2870 / 0.5447. Toute lecture de la table doit filtrer la modalité de témoin : les deux modalités de 329 sont dupliquées et une agrégation sans filtre inverse l'attribution des cellules.

I4. TÉMOIN `si_permute` — VALIDITÉ AVANT INTERPRÉTATION. L'importance est calculée sur des paramètres qui ne sont pas ceux pénalisés (permutation en liste de noms). Publier `max|témoin − cellule principale correspondante|` par graine et par cellule. Écart nul ⇒ témoin INVALIDE (pas « inerte »), résultat NON CONCLUANT. Motif mesuré : en 329, `figee` est identique au bit près (écart 0.0, 4 cellules × 16 graines).

I5. CHAQUE DÉRIVÉE RECALCULÉE DEPUIS SES PRIMAIRES. Pour chaque dérivée publiée, publier l'écart max par graine entre valeur publiée et recalcul depuis les primaires ; écart non nul ⇒ dérivée INVALIDE, retirée. Motif : en 329, `I_s_new_cellule` ne prend que 16 valeurs distinctes sur 128 lignes et `vivacite_controle` vaut 1 sur 128/128.

I6. NOMENCLATURE ET CONVENTION ÉCRITES. `effet_simple_si_sans_rejeu` = old(rejeu=0,si=0) − old(rejeu=0,si=1) ; `effet_simple_si_avec_rejeu` = old(rejeu=1,si=0) − old(rejeu=1,si=1) ; `I_old` = second − premier ; `effet_simple_si_permute` = old(rejeu=0,si=0) − old(rejeu=0,si=permuté). Formule ET convention de signe écrites dans le code et le rapport. Interdit : nommer « diff_simple » un effet simple. Dérivées émises DANS la boucle cellule (R217).

I7. MÉCANISME ≠ RÉTENTION (R220). Publier le déplacement de poids par paramètre entre fin de P1 et fin de P2, sa norme, et la valeur moyenne de Ω par paramètre. Toute métrique constante sur toutes les cellules est déclarée morte, jamais présentée comme contrôle.

I8. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE, sur le contraste NON PUBLIÉ. Si `effet_simple_si_sans_rejeu` est ≥13/16 d'un même signe avec IC bootstrap excluant zéro ET que `effet_simple_si_permute` n'est pas significatif ET que le témoin est VALIDE (I4), alors le fil « SI comme mécanisme de rétention sur P=17 » est CLOS — aucune quatrième passe. Si le témoin est invalide, ou si l'effet simple n'est pas distinguable du témoin permuté, le fil est clos comme NON TRANCHABLE sur P=17. Retrouver un effet simple non nul ne suffit PAS à clore : il est déjà publié en 329.

I9. NOVELTY-CHECK DÉJÀ FAIT (ne pas refaire). Zenke et al. ICML 2017 (`https://proceedings.mlr.press/v70/zenke17a/zenke17a.pdf`) — importance SI = intégrale de chemin gradient×déplacement, évaluée en régularisation pure, sans composition appariée avec un rejeu. Liu & Chang, EWC-DR, CVPR 2026 (`https://arxiv.org/abs/2603.18596`) — estimation d'importance inexacte possible, variantes de mise en œuvre modifiant significativement le résultat ⇒ pas de prédiction univoque du signe. Reste ouvert : signe et amplitude de l'effet simple contre témoin distinct. Non départageable par ce banc : la part imputable à la surestimation de Ω — à déclarer comme limite, pas comme résultat.

I10. SORTIE NÉGATIVE PROPRE. Témoin invalide, dérivée invalide, métrique constante, facteur inerte sont des résultats négatifs propres sur l'INSTRUMENT, publiés comme tels ; jamais réinterprétés comme un effet.

### Hors périmètre

- Toute nouvelle hypothèse hors celle du banc (toute autre hypothèse est refusée mécaniquement).
- Régime « tampon de rejeu rare » et fil « position vs âge » : granularité, pas composition.
- Composition KV × rejeu : sous-axe distinct, non rouvert ici.
- Toute dépense externe ou installation.

### Ce que vous avez à faire

1. Décrire le banc avec `decrire_experience` ; ne jamais supposer un paramètre ou une métrique depuis son nom.
2. Soumettre UNE exécution via `soumettre_developpement` avec un contrat 10 points : phases attestées, poids concernés en liste de noms, témoin `si_permute` déclaré (paramètre + valeur), métriques selon I6, moments de mesure.
3. Rapporter le dossier `experiences_labo/dev-.../sortie` et le SHA256 du manifeste ; citer la validité (EXPERIMENT_VALID / EXPERIMENT_INVALID / EXECUTED_UNVALIDATED).
4. Publier d'abord les quatre moyennes de cellule (I3), puis appliquer I4 et I5 — avant toute interprétation.
5. Conclure selon I8 en écrivant explicitement quelle branche est atteinte.

### Contraintes

- Quota de développement : 1 soumission (contrat ≤10 exécutions : 1 principale + 1 témoin + valeurs contrastées), pas de correction technique prévue.
- Aucune nouvelle hypothèse hors celle du banc ; toute autre hypothèse est refusée.
- Rédaction en français ; toute affirmation factuelle avec URL ; distinctions SOURCE_LUE / CLAIM_SUPPORTE / HYPOTHESE obligatoires.
- Dérivées émises dans la boucle cellule, décomposées par graine (R227), recalculées depuis les primaires (R230).
- 0 dépense externe.

Cette mission sert la finalité parce qu'elle audite, au niveau 2 d'AMBITION (mécanismes certifiés séparément : rejeu contingent 228/294, SI 295), un mécanisme dont la source primaire documente elle-même une estimation d'importance faillible, et qu'elle remplace un critère de reproduction (déjà satisfait par 329) par un critère de discrimination contre témoin distinct — sans quoi elle ne produirait aucune information neuve.
