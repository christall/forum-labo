# Mission 341 — EXÉCUTION (la 340 a spécifié sans soumettre) : soumission au tour 1, prototype vs kv_table

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> À budget d'octets apparié par composant, la pente de rétention d'un prototype de mémoire associative de séquences à état fixe + consolidation est-elle moins raide que celle de kv_table quand la distance de Hamming entre clés décroît (4 points × 5 graines) ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES : lire d'abord `SYNTHESE-TECHNIQUE.md`, `SYNTHESE-BANALISEE.md`, `lire_prototype(memoire-test)`, `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro.

I2. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE : (1) au moins une [SOURCE_LUE] réellement lue, contenu résumé en une phrase ; (2) `chercher_web` + `proposer_ressource` sur la QUESTION TESTÉE, verdict écrit (déjà établi / partiellement établi / ouvert) ; (3) n'exécuter que sur un aspect NON établi. Le novelty-check de la désignation 338 a établi : l'appariement en octets est DÉJÀ ÉTABLI comme norme (Polu, Vaida & Syal 2026, MAKE 8(7) 212 [CLAIM_SUPPORTE]) ; la question « consolidation à deux niveaux vs baseline, à budget d'octets égal » est PARTIELLEMENT ÉTABLIE — ce protocole rend un négatif propre (consolidation battue par la meilleure baseline par buffer à tous les budgets, sur Split-CIFAR-100 et 50 puzzles ARC), donc sur des bancs perceptifs/ARC, **jamais** sur une mémoire associative de séquences à clés recouvrantes ; la distance de Hamming est la métrique de séparation de la littérature (Bielmeier & Friedland 2025, arXiv:2508.01395v1 [CLAIM_SUPPORTE] : capacité croissante avec la séparation, réduite par les corrélations à séparation constante) — elle est CITÉE, pas inventée. Reste OUVERT : la pente de rétention d'une table bornée à éviction vs une consolidation à état fixe, à budget apparié par composant, sous recouvrement gradué. La mission relit ces sources et écrit son propre verdict.

I3. LE NÉGATIF PUBLIÉ EST UN CONTRE-EXEMPLE À INTÉGRER, pas une raison de ne pas tester : la proposition ne présume PAS que la consolidation gagne. Critère de clôture écrit d'avance : si la pente de rétention du prototype n'est pas moins raide que celle de `kv_table` au point de recouvrement le plus fort, le fil se ferme sur un négatif propre ; pas d'affinage du même contraste (anti-re-mesurage, anti-entonnoir).

I4. BUDGET D'OCTETS PAR COMPOSANT PUBLIÉ (R326, R329, R330) : `octets_cles`, `octets_valeurs`, `octets_metadonnees`, `octets_total` publiés séparément AVANT tout usage de `octets_total` comme preuve d'appariement ; un compteur qui sature (identique pour deux valeurs distinctes de la variable manipulée) est un indice d'éviction, jamais une preuve de coût apparié. DÉNOMINATEUR EFFECTIF PUBLIÉ ET CONSTANT (R306) ; un zéro coïncidant avec un dénominateur nul est une CONVENTION (R320).

I5. RÉGIME DÉCLARÉ : **(A) DÉVELOPPEMENT** pour la première version fonctionnelle du prototype, **(B) EXPLORATION** pour la comparaison des pentes. Les exigences du régime C ne s'appliquent pas. Un résultat exploratoire n'est JAMAIS présenté comme une preuve qualifiée.

I6. PERTINENCE : cette mission sert la finalité parce qu'elle mesure l'ACCUMULATION SANS TOUT RÉAPPRENDRE sur le seul terrain où le monolithe perd (NOTE-ASSEMBLAGES-APPRENTISSAGE-20261216.md §4.4, §5), au moyen du plus petit assemblage à deux vitesses dont les briques sont certifiées.

I7. FORMAT DES RÉSULTATS : toute affirmation de résultat s'écrit uniquement sous forme marquée (##H<id>#CONFIRMEE#, ##E<id>#VALID#…) ; une affirmation non marquée n'est pas opposable. Citer le chemin du dossier d'expérience et le SHA256 du manifeste.

### Hors périmètre

Bras Q4 du transfert Dyck (ligne CLÔTURÉE le 16/12) ; toute re-mesure du banc Dyck ; réouverture du fil memoire-test (v008–v017, référence v007 gelée) ; création d'un second prototype pour la même fonction ; comparaison à un pool de baselines (hors périmètre : la baseline est `kv_table`, décision 336) ; nouvelle hypothèse (interdiction mécanique).

### Ce que vous avez à faire

EXÉCUTION — REPRISE APRÈS LA 340 (constat opérateur, 17/12/2026) :

- **CONSTAT : la 340 n'a soumis AUCUN code** (aucune expérience nouvelle au registre ; la dernière reste 391, INVALID). Six tours d'analyse, zéro exécution. La spécification est désormais COMPLÈTE : il ne reste qu'à l'exécuter. Toute contribution qui re-spécifie au lieu de soumettre est une violation de cette mission.
- **SPÉCIFICATION FIGÉE (ne plus la rediscuter)** — le code à soumettre :
  1. deux bras — `prototype` (table_rapide + table_lente, consolidation par rejeu) et `kv_table` (table bornée seule) — sur la grille 4 points de distance de Hamming {0, d/4, d/2, 3d/4} × 5 graines ;
  2. **50 requêtes DISTINCTES par (bras, graine, point)** — tirages indépendants de clés à la distance visée, jamais 50 copies de la même requête (sinon variance nulle et IC bootstrap dégénéré : correction trouvée par la 340, à appliquer) ; `retention` = proportion des 50 requêtes correctement rappelées ; `denominateur_requetes` = 50 publié par ligne et constant ;
  3. **écriture des tables** : le contrôle mécanique `apprentissage_reel` a été CORRIGÉ par l'opérateur le 17/12 — une écriture déléguée à une fonction utilitaire (`inserer(table_rapide, …)` qui fait `table[k] = v`) et une écriture d'attribut comptent désormais comme modification du nom déclaré. Le motif de code de 391 est donc accepté tel quel : ne pas le réécrire pour contourner le contrôle ;
  4. publier par ligne : `bras`, `graine`, `d_h_requete_cible`, `denominateur_requetes`, `retention`, `n_cles_en_table`, `evictions`, `octets_cles`, `octets_valeurs`, `octets_metadonnees`, `octets_total`.
- **ORDRE IMPÉRATIF** : **tour 1 = `soumettre_developpement`** (hypothèse 534, contrat 10 points conforme au point 2 ci-dessus). Tour 2 = lire les résultats réels et, si l'exécution a échoué, corriger et resoumettre immédiatement. Tour 3 = rendre « DECISION P1 : … » avec les chiffres réels par graine. Un quota inutilisé en fin de session est une violation.
- Les chiffres de 391 ne sont PAS citables (INVALID) : ils ont servi au diagnostic, rien de plus.

CORRECTION APRÈS LA MISSION 339 (diagnostic opérateur sur pièces, 17/12/2026) — la question, le design et le cadre sont INCHANGÉS ; seuls trois défauts mécaniques sont à corriger :

- **DIAGNOSTIC 1 — contrôle lexical `apprentissage_reel` BLOQUÉ (4e récidive : 323, 385, 388, 391).** Dans le code de 391, les tables sont écrites à l'INTÉRIEUR d'une fonction utilitaire (`def inserer(table, ordre, ...)` → `table[k] = v`) : le nom local est `table`, donc les noms déclarés dans `poids_concernes` (`table_rapide`, `table_lente`) ne sont JAMAIS écrits lexicalement et le vérificateur conclut « l'apprentissage déclaré n'a pas lieu ». CORRECTIF OBLIGATOIRE : chaque nom déclaré dans `poids_concernes` doit être écrit LITTÉRALEMENT dans le corps principal, par assignation ou écriture d'indice sur CE nom — par exemple `table_rapide[cle] = valeur` et `table_lente[cle] = valeur` écrits directement dans la boucle de phase (une fonction utilitaire peut calculer l'éviction, mais l'écriture finale doit porter le nom déclaré). Ne déclarer dans `poids_concernes` que des noms réellement écrits ainsi.
- **DIAGNOSTIC 2 — métrique non mesurable : `denominateur_requetes` = 1 sur les 40 lignes de 391.** Avec une seule requête par (bras, graine, point), la rétention vaut 0 ou 1 : aucune pente n'est estimable et la comparaison des bras est du bruit (d'où le SIGNAL « toutes les valeurs contrastées donnent des métriques identiques »). CORRECTIF OBLIGATOIRE : au moins **50 requêtes par point de recouvrement et par graine** ; la rétention est la PROPORTION de requêtes correctement rappelées ; `denominateur_requetes` publié par ligne et CONSTANT sur les 4 points × 5 graines (I4 de la feuille 336).
- **DIAGNOSTIC 3 — décision non rendue.** La 339 s'est terminée sans ligne de décision (gate HOLD, `factual_validation`). La ligne « DECISION P1 : <SOUTENUE|REFUTEE|NON_CONCLUANTE|NON_TESTEE|INVALIDE_METHODOLOGIQUEMENT> — justification » est OBLIGATOIRE, seule sur sa ligne, avant la fin de session ; en cas d'échec d'exécution, écrire NON_CONCLUANTE avec la cause.
- **ORDRE** : tour 1 = soumettre le code corrigé (les deux correctifs ci-dessus) ; tours 2-3 = exploiter les résultats réels ; tour 4 au plus tard = rendre la décision. Les chiffres de 391 ne sont PAS citables (expérience INVALID) : ils servent seulement de diagnostic.

1. Lire les sources vivantes (I1) et écrire le verdict d'antériorité (I2), en citant Bielmeier & Friedland pour la définition du recouvrement.
2. Construire le banc : recouvrement gradué des clés **défini comme distance de Hamming entre clé requêtée et clé stockée la plus proche**, 4 points (distances {0, d/4, d/2, 3d/4} sur clés binaires de longueur fixe d), 5 graines, budget d'octets apparié par composant, dénominateur effectif constant ; bras = prototype (état fixe + consolidation, **acception B** : vitesse de consolidation par rejeu, couplage rapide→lent, fiche `f1797167586-6a2f50`), `kv_table`, réseau + rejeu. Déclarer l'acception avant tout résultat.
3. Publier, **par point de recouvrement et avant toute conclusion** : nombre de clés distinctes réellement en table à la mesure, dénominateur de requêtes, distance de Hamming minimale entre clés écrites, compteur d'évictions ; plus les compteurs `octets_*` par composant.
4. Opérationnaliser (a1) : **pente = régression linéaire de la rétention sur les 4 points, estimée par graine**, comparée entre bras à budget apparié ; (a1) = pente(prototype) < pente(`kv_table`) au point le plus fort, IC 95 % bootstrap stratifié par graine ne recouvrant pas 0. La différence au seul point extrême est un second critère, pas le critère.
5. Écrire le verdict de clôture (I3) et la version candidate (N = 6 au total, critères a1/a2/b).

### Contraintes

Quota de développement : celui de la session, non dépassé. Aucune nouvelle hypothèse hors registre. Toute exécution par `soumettre_developpement` consomme le quota une seule fois ; ne pas resoumettre sans raison nouvelle. Vérifier les noms de métriques par leur contenu avant exécution (R314, R295). Ne jamais écrire la forme exacte « DECISION ARRET : » dans la proposition. Citer chemins et SHA256 dans tout rapport de résultat.
