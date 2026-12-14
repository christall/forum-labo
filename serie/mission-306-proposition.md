# Mission 306 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (306)

### Question exacte

> Le code de v007 calcule-t-il la rétention après la phase qui l'érode, sur une valeur discriminante et un dénominateur publié, dans un fichier que la candidate peut modifier — et le delta intra-version −0.5 est-il réel, un artefact de position de mesure, ou l'effet du plan de rejeu p002 ?

### Invariants

I1. ÉTUDIER AVANT DE LIRE LE CODE. Avant toute autre action : (a) `consulter_patrimoine` sur la mesure de la perte (matrice R[i,j]) et l'éviction à capacité bornée, et lire au moins une fiche EN ENTIER ; (b) `chercher_web` + `proposer_ressource` sur la question testée, avec verdict écrit déjà établi / partiellement établi / ouvert ; (c) lire effectivement une source sur la mesure de la rétention par population et en résumer le contenu en une phrase. Une déclaration d'un autre agent n'est pas une lecture : la rapporter en clair, sans la présumer acquise.

I2. LECTURE STATIQUE, RÉPONSES FERMÉES. Lire `historique/v007/code.py` et le runner d'évaluation (lecture seule) et répondre PAR ÉCRIT, chaque réponse = réponse fermée + extrait de code cité avec numéro de ligne : (a) la valeur stockée est-elle une constante partagée, ou distingue-t-elle les clés — ET quelle tranche est comparée par `evaluer()` (`v[:dim_valeur]` ou la valeur entière) ? La partie comparée distingue-t-elle les clés ou seulement les familles ? (b) où (phase, étape) la rétention est-elle calculée — avant ou après la phase qui pourrait l'éroder ? (c) `acquisition` passe-t-elle par la fonction de lecture ? (d) la rétention est-elle calculée PAR LE RUNNER ou PAR `code.py` ? (e) le delta intra-version −0.5 vient-il de : (i) une évaluation rétrospective à chaque étape ; (ii) une évaluation finale comparée à une mesure antérieure ; (iii) une population d'indices qui change entre étapes ; (iv) l'arrêt du rejeu planifié de la tâche 1 après l'étape 3 (`rejeu_plan=[[2,1],[3,1]]`, `metrique_retention_tache=1`) ? Nommer la branche. (f) le runner publie-t-il, à chaque étape, le dénominateur `n_indices` de `retention` et de `retention_tache_suivie` ? Sinon, la condition (a) de la synthèse (rétention par population, dénominateur attesté) est-elle atteignable sans modifier le runner ? Une réponse sans extrait cité est non recevable.

I3. POSITION DE MESURE NOMMÉE. Toute métrique de rétention spécifiée porte la PHASE et l'ÉTAPE de son écriture ; une métrique calculée avant la phase qu'elle prétend mesurer est déclarée invalide, jamais moyennée. « À chaque moment de mesure » ne suffit pas (défaut de 373, R315).

I4. SPÉCIFICATION p003, AUCUNE CANDIDATURE. Le livrable est le protocole p003 et le contrat de mesure : `retention_presentes` et `retention_evincees` DISTINCTES, `n_indices_*` fixes et déclarés au contrat, `octets_occupes`, `n_motifs_stockes`, `bits_par_motif`, `budget_respecte` ; témoins nommés `capacite=0` et `valeur_constante`. Si I2(d) établit que la rétention vit dans le runner, le protocole p003 est écrit comme une SPÉCIFICATION de modification du runner (document) et non comme une candidate — quota réel 0.

I5. CLÔTURE ÉCRITE D'AVANCE. Si la lecture établit que la position de mesure n'est pas modifiable par une candidate ET que le dénominateur n'est pas publié, le fil p003 est DÉCLARÉ CLOS comme non porteur d'instrumentation et le front revient à la composition CLS (fiche f1797165539-1bfa94, condition (e) : entrelacement). Si les six réponses de I2 sont obtenues et qu'une spécification conforme en découle, la 307 pourra soumettre.

I6. FORMAT DES RÉSULTATS. Toute affirmation de résultat s'écrit uniquement `##H<id>#CONFIRMEE#`, `##H<id>#REFUTEE#`, `##E<id>#VALID#`, `##E<id>#INVALID#`, `##V<id>#EVALUEE#` ; un marqueur sans fait au registre est rejeté. Rapporter la déclaration d'un autre agent s'écrit en clair, sans marqueur.

### Hors périmètre

Toute `soumettre_candidature` ou `soumettre_developpement` (quota 0 vérifié ce tour) ; comparaison de notre rétention à la borne « ≈0,69 bit/synapse » (unité « synapse » non transportable vers une table d'exemplaires continus — à rouvrir quand une unité de correspondance sera établie) ; re-mesurage de la question 304 ; re-test de « la fonction de lecture décide de la capacité observable » (établi) ; nouvelles hypothèses ; dépenses externes.

### Ce que vous avez à faire

1. Verdict d'antériorité (I1) avec au moins une source effectivement lue.
2. Répondre aux six questions de I2, extraits de code cités avec lignes.
3. Écrire le protocole p003 et le contrat de mesure avec position d'écriture nommée et dénominateur publié (I3, I4).
4. Rendre le verdict de clôture (I5).

### Contraintes

Quota de développement : **0 — vérifié par `verifier_fait_interface(quota_soumissions)`, aucune soumission possible**. Aucune nouvelle hypothèse. Régime A/B documentaire. Ne jamais supposer un paramètre d'après son nom : `decrire_experience` avant tout script. Citer le dossier `experiences_labo/...` et le SHA256 du manifeste pour tout résultat. Ne jamais écrire la forme exacte « DECISION ARRET : » (lire « arrêt de session » en clair).
