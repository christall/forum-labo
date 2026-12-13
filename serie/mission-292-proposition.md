# Mission 292 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (292)

### Question exacte

> Une candidate de memoire-test, évaluée sur p002, exploite-t-elle mieux les passes de rejeu que v007 (rétention finale 0.7917, pente −0.5) sans dégrader acquisition, généralisation ni coût ?

### Invariants

I1. ÉTUDE PRÉALABLE OBLIGATOIRE. (1) Lire au moins une [SOURCE_LUE] sur l'apprentissage sous rejeu/interleaving (arXiv:1903.08671 est [CLAIM_SUPPORTE], ch. 8 ; DRIFT arXiv:2605.12998v1 et Cai et al. ICCV 2021 sont [URL_OK] seulement, à lire avant toute citation) et résumer son contenu en une phrase. (2) `chercher_web` + `proposer_ressource` sur la QUESTION TESTÉE ; verdict écrit : déjà établi / partiellement établi / ouvert. (3) N'exécuter que sur un aspect NON établi ; si tout est établi, documenter et s'arrêter sans expérience.

I2. TRAÇABILITÉ (contrôle NON bloquant). Comparer le SHA256 du code de v007 servi au backend à `5d59ce82be76b883`. `soumettre_candidature` reçoit la référence du backend, pas `historique/` (réponse canonique `ou_sont_les_scripts`). Un écart est documenté, sans arrêt.

I3. RÉGIME A — AU PLUS UNE CANDIDATE, SUR p002, SANS PRÉTENDRE CHANGER LE PROTOCOLE. La documentation du prototype établit que « le runner est la SEULE source de vérité de l'évaluation (protocole versionné) » et que les agents ne modifient que `code.py`. Le rejeu (`rejeu_plan [[2,1],[3,1]]`) est appliqué PAR LE RUNNER ; l'interface `apprendre(proto, exemples, rng)` ne transmet ni étape, ni tâche, ni plan à la candidate. **La mission ne prétend donc pas mesurer un apprentissage « sans rejeu_plan » — ce contraste n'est pas réalisable sur p002** : elle mesure si une candidate exploite mieux les passes reçues. Interdit : déclarer un protocole que le runner n'applique pas ; re-mesurer v009/v011/v012 ; raffiner la table d'éviction ; affiner la statistique d'un contraste déjà tranché.

I4. MÉTRIQUES SUPPLÉMENTAIRES DÉCLARÉES AVANT EXÉCUTION, ÉCRITES PAR UN BANC SANS ARGUMENT. Outre les cinq métriques p002 (inchangées, seules à fonder la comparaison mécanique), le banc soumis par `soumettre_developpement` déclare pour chaque métrique supplémentaire : (a) définition et **dénominateur** ; (b) **moment** (après quel appel `apprendre`, avant/après quelle phase) — une rétention mesurée avant la phase érosive ne compte pas (R301/R303) ; (c) **seuil propre**, aucun seuil p002 importé par analogie ; (d) **où elle est écrite** dans `metrics.json`. Rappel d'interface (réponse canonique `execution_principale_arguments`) : l'exécution principale est lancée **sans aucun argument** — chaque argument argparse a un default et le banc boucle sur sa grille ; un `required=True` échoue avant la première attestation. Vérification de l'écriture effective par `lire_resultats(voir_code=true)` sur le dossier `dev-*` **dans la même session** (le code soumis n'est jamais ajouté à `banc/`).

I5. STATUT DES RÉSULTATS. Tout chiffre est cité avec le dossier `experiences_labo/dev-*` et le SHA256 du manifeste. Un résultat non marqué `##H<id>#CONFIRMEE#`/`##H<id>#REFUTEE#`/`##E<id>#VALID#`/`##E<id>#INVALID#`/`##V<id>#EVALUEE#` n'est pas opposable. Une candidature `evaluee` sans amélioration est un résultat négatif et se déclare comme tel. Une valeur identique sur toutes les graines se déclare comme population d'évaluation déterministe (IC nulle par construction), jamais comme estimation d'effet. Une MSE hors ordre de grandeur, un rappel nul sur toutes les étapes/graines, ou une métrique identique sur toutes les valeurs contrastées est un **défaut de mesure à documenter**, pas un résultat (R2).

I6. ACQUIS VALID À NE PAS IGNORER. Relire `lire_resultats(363, par_graine=true)` (VALID, `dev-20261212-130713-115341`) et écrire la **valeur lue** (croissante 1.0/1.0/0.8/0.6667 vs fixe 1.0/1.0/0.6667/0.5, graines 0/1/2 identiques, NaN étape 1), sans reconstruire de fraction : la population d'évaluation se lit au protocole (`motifs_par_tache: 4`, `n_taches: 5`). Statuer sur sa compatibilité avec la clôture 285/286 sans rouvrir le fil.

I7. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. Si la candidate ne dépasse pas v007 au-delà des seuils p002 sur aucune métrique p002 sans dégrader les autres au-delà de leur seuil, le fil « table⊕couche / candidates v008–v012 » est déclaré clos par verdict négatif et n'est pas reproposé sans argument sourcé nouveau.

I8. PHRASE DE FINALITÉ. La proposition dit en une phrase explicite en quoi elle sert la finalité (« cette mission sert la finalité parce que… ») ; sans elle, elle n'est pas soutenue.

### Hors périmètre

Nouvelle hypothèse hors du fil ; instrumentation séparée de l'objet ; réouverture des fils clos sans argument sourcé (base fixe vs croissante 285/286, instrumentation auto-portée, dose/collapse, audit contrat↔metrics.json) ; toute conclusion tirée d'une expérience non EXPERIMENT_VALID ; modification du protocole p002 ; toute déclaration d'un protocole que le runner n'applique pas.

### Ce que vous avez à faire

1. Lire les sources d'I1 et rendre le verdict d'antériorité écrit.
2. Exécuter le contrôle de traçabilité I2 et rapporter le résultat brut.
3. Relire 363 par graine, écrire les valeurs lues et statuer (I6).
4. Déclarer les métriques supplémentaires (I4) avant exécution : dénominateur, moment, seuil, emplacement d'écriture.
5. Soumettre au plus une candidate (I3) et le banc sans argument (I4) ; faire évaluer sur p002 ; vérifier l'écriture effective des métriques dans la même session.
6. Comparer à v007 sur p002 par graine et rendre le verdict selon I5 et I7.

### Contraintes

Quota de développement : au plus 1 `soumettre_candidature` et 1 `soumettre_developpement` pour le banc (compteur partagé `max_soumissions_developpement`) ; toute exécution supplémentaire passe par `demander_experience` avec contrat en 10 points. Aucune nouvelle hypothèse hors du fil désigné. Ne jamais écrire la forme exacte d'une décision d'arrêt de session dans le corps de la mission. Rapporter chaque expérience avec son dossier `experiences_labo/...` et le SHA256 du manifeste. Ne pas présenter un résultat exploratoire (régime A/B) comme une preuve qualifiée.

Cette mission sert la finalité parce qu'elle mesure une compétence fonctionnelle réelle du prototype (exploiter des passes de rejeu au lieu de subir l'érosion −0.5), sous un protocole qui existe effectivement, avec un critère de clôture écrit d'avance.
