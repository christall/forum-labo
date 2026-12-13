# Mission 287 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (287)

### Question exacte

> Ajouter à la table de motifs de v007 une couche linéaire à apprentissage en ligne (gradient par exemple, sans frontière de tâche), combinée par priorité à la table, améliore-t-elle la rétention p002 (0.7917) ou la rétention de la tâche répétée (0.875) d'au moins le seuil du protocole ?

### Invariants

I1. ÉTAT = sources vivantes : lire `SYNTHESE-TECHNIQUE.md` (ch. 8-9) et `lire_prototype('memoire-test')` avant toute action. Le protocole p002 y publie ses valeurs de référence (retention 0.7917, retention_tache_suivie 0.875, acquisition 1.0, generalisation 1.0, cout 84.0) et ses seuils (`seuil_rel` 0.02 ; `cout` 0.1) : les citer, ne pas les redécouvrir.

I2. Étude préalable obligatoire AVANT toute candidature : (1) au moins une [SOURCE_LUE] sur l'apprentissage en ligne sans frontière de tâche, résumée en une phrase ; (2) `chercher_web` + `proposer_ressource` sur la question testée, verdict écrit (déjà établi / partiellement établi / ouvert) ; (3) n'exécuter que sur un aspect NON établi. La piste HackerNoon (ensemble de test accumulé) est [URL_OK] seulement — la lire avant de la citer.

I3. RÉGIME A (développement) : le livrable est une VERSION CANDIDATE (`soumettre_candidature`), pas un banc. Interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` conservée ; la table de motifs de v007 est CONSERVÉE (le composant s'ajoute).

I4. Règle de combinaison ÉCRITE, non déléguée : la couche linéaire (poids `W`, biais `b`, mise à jour par gradient à chaque exemple, sans frontière de tâche) ne produit la réponse QUE si la table ne trouve aucun motif à distance de Hamming ≤ `bruit_bits` ; sinon la table tranche. La candidate documente cette règle et son paramétrage.

I5. Témoin OBLIGATOIRE nommé : comparaison à v007 sur p002, graines [0,1,2]. Seuils du protocole appliqués tels quels : `seuil_rel` 0.02 pour acquisition, retention, retention_tache_suivie, generalisation ; 0.1 pour cout. Un delta sous le seuil n'est PAS une amélioration.

I6. CIBLE MÉTRIQUE DÉCLARÉE : `generalisation` valant déjà 1.0 chez v007, la candidate est jugée prioritairement sur `retention` et `retention_tache_suivie`. Si elle ne bouge aucune des deux au-delà du seuil, le verdict est écrit comme tel — pas de reformulation a posteriori de la métrique.

I7. Fil instrumentation CLOS : aucune re-mesure du biais de dénominateur, aucune modification de la formule de `rts`, aucune réouverture du témoin de 363 (échoué, valeurs publiées : 0.6667 / 1.0 sur les 3 graines).

### Hors périmètre

Exécution de banc hors candidature ; modification de la table d'éviction (brique acquise, v007 pareto) ; nouvelle hypothèse ; promotion automatique ; dépenses externes ; toute re-mesure du dénominateur.

### Ce que vous avez à faire

1. Lire les sources vivantes, le prototype et les seuils p002 (I1).
2. Conduire l'étude préalable et écrire le verdict d'antériorité (I2).
3. Soumettre UNE candidate avec la couche en ligne et la règle de combinaison écrite (I3-I4).
4. Comparer à v007 sur p002 avec les seuils du protocole, sur les métriques cibles déclarées (I5-I6).
5. Rendre une décision P1 explicite au format imposé.

### Contraintes

Quota de développement : 2 soumissions maximum (candidate + correction technique), 0 nouvelle hypothèse. La référence v007 n'est pas modifiée. Toute affirmation de résultat s'écrit sous forme marquée (`##V<id>#EVALUEE#` après retour du runner, jamais en prévision ; `##E<id>#VALID#`/`INVALID#`) ; une métrique sans chemin de dossier et SHA256 du manifeste n'est pas vérifiable. Cette mission sert la finalité parce qu'elle introduit un composant dont les paramètres évoluent avec l'expérience (acquisition, pas seulement mémorisation) et mesure une compétence fonctionnelle sur une métrique non saturée, en clôturant un fil d'instrumentation qui n'a produit aucune compétence depuis 275.
