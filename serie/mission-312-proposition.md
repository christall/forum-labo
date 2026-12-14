# Mission 312 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (312)

### Question exacte

> Une candidate v018 du prototype memoire-test (éviction hybride fréquence+récence, cascade de persistance) réduit-elle l'érosion intra-version de rétention de la référence v007 (−0.5 sous p002) sans dégrader acquisition, généralisation ni coût sur le protocole p002 ?

### Invariants

I1. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE CANDIDATURE. (a) Lire au moins une [SOURCE_LUE] et en résumer le contenu en une phrase ; point de départ imposé : le patrimoine fiche f1797165547-8e2593 distingue deux régimes de réponse à l'interférence (contrainte vs séparation), de coûts non comparables, et note qu'aucune source lue ne les compare à budget égal. (b) Faire `chercher_web` + `proposer_ressource` sur la QUESTION TESTÉE (« éviction hybride fréquence+récence vs récence seule sur une mémoire associative bornée, effet sur l'érosion de rétention intra-séquence ») et écrire le verdict : déjà établi / partiellement établi / ouvert. Ne pas re-chercher « approximate-key caching » ni « reuse distance » : antériorité déjà établie en 311 (Finamore, Roberts, Gallo & Rossi, INFOCOM 2022, arXiv:2112.06671 ; Ding & Zhong TR741). (c) N'exécuter que sur l'aspect non établi : l'effet de l'hybridation sur NOTRE érosion intra-version p002.

I2. ORDRE TEMPOREL PUBLIÉ. Toute métrique de rétention est calculée APRÈS la phase susceptible de la dégrader ; le banc publie la séquence (écriture cible → insertions interposées → requête → mesure). Une rétention mesurée avant la phase qui l'érode ne teste rien (leçon 304) et invalide la ligne.

I3. DÉNOMINATEUR EFFECTIF PUBLIÉ. Chaque étape publie n_indices_retention, n_cles_presentes, n_cles_evincees ; une étape dont le dénominateur effectif moyen est < 8 sur 12 est NON INFORMATIVE et ne porte aucun verdict (leçon 375).

I4. CRITÈRE PRINCIPAL = ÉROSION INTRA-VERSION SOUS p002. La métrique cible est le delta 1re→dernière étape de `retention` et `retention_tache_suivie`, comparé à celui de v007 (−0.5 / −0.5, lire_prototype). Une candidate est retenue si l'érosion est réduite d'au moins 0.2 en valeur absolue ET si acquisition, generalisation et cout ne sont pas dégradés au-delà de leur seuil p002 (0.02 / 0.02 / 10 %).

I5. NE PAS COMPARER ENTRE PROTOCOLES. v003 (retention_tache_suivie 1.0, acquisition 0.6) est ANTÉRIEURE à p002 : elle peut être citée comme motivation historique, jamais comme point de comparaison d'un delta. Toute comparaison chiffrée se fait sous p002, entre v018 et v007.

I6. TÉMOINS RÉELLEMENT DISCRIMINANTS. (a) Témoin capacité = 0 : rétention nulle partout ; s'il produit des compteurs identiques au bras normal, il est déclaré témoin de câblage et retiré (R319/R321). (b) Témoin « récence seule » = comportement v007 : il doit reproduire l'érosion −0.5 ; s'il ne la reproduit pas, le runner n'est pas celui de p002 et aucune comparaison n'est valide.

I7. AUCUN POIDS DÉCLARÉ APPRIS S'IL N'EST ÉCRIT. Le code doit réellement modifier l'état qu'il déclare (motif des INVALID 378/380) ; le banc publie un compteur de modifications par composant de l'état.

I8. GRAINE IDENTIFIABLE. Chaque ligne porte une graine explicite non nulle ; seed = None invalide le raisonnement graine par graine (leçon 377).

I9. RÉGIME DÉCLARÉ : DÉVELOPPEMENT (A). Pas de contrat de qualification en 10 points ; tests fonctionnels et comparaison mécanique vs v007 sous p002. Aucun résultat n'est présenté comme preuve qualifiée.

I10. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. Si v018 réduit l'érosion de ≥ 0.2 sans dégradation (I4), la promotion est demandée par la règle pareto et le fil « stabilité/plasticité du prototype » continue sur cette base. Si l'érosion n'est pas réduite, le fil est CLOS par négatif propre et le prochain pas est un composant nouveau (régime par séparation, fiche f1797165529-d181f1), pas un affinage de l'éviction.

I11. BANC DE CARACTÉRISATION CONDITIONNEL, HORS PÉRIMÈTRE DE CETTE MISSION. La courbe rétention × distance de pile reste une piste de caractérisation, à n'ouvrir que si v018 échoue ET qu'un doute subsiste sur la loi de perte ; elle n'est pas exécutée ici.

### Hors périmètre

Exécution dans cette mission de désignation ; création d'un second prototype ; re-mesure de 370–380 ; nouvelle hypothèse au registre ; dépenses externes ; comparaison chiffrée v003↔v007.

### Ce que vous avez à faire

1. Étude préalable (I1) : lire la fiche patrimoine de départ, chercher la question testée, écrire le verdict d'antériorité.
2. Lire `lire_prototype(memoire-test)` et `decrire_experience` avant toute candidature ; publier le protocole p002 réellement utilisé.
3. Soumettre la candidate v018 (éviction hybride fréquence+récence / cascade de persistance) via `soumettre_candidature`, en conservant l'interface canonique creer/apprendre/repondre/etat_vers/etat_depuis.
4. Publier l'érosion intra-version et les métriques finales de v018 vs v007, avec chemin du dossier de run et SHA256 du manifeste ; rendre le verdict de clôture I10 explicitement.

### Contraintes

Quota de développement : 2 soumissions au maximum, aucune reprise non déclarée. Toute affirmation de résultat s'écrit sous forme marquée (##H<id>#CONFIRMEE#, ##E<id>#VALID#, ##V<id>#EVALUEE#) ; une métrique sans chemin de dossier d'expérience et sans SHA256 du manifeste n'est pas vérifiable. Un témoin nommé et non exécuté rend l'expérience INVALID. Le banc ne doit pas déclarer comme « appris » un poids qu'il n'écrit jamais (motif des INVALID 378/380).
