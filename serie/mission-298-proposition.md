# Mission 298 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (298)

### Question exacte

> À budget d'opérations d'écriture ET de passes apparié, une écriture par gradient (perte de reconstruction) surpasse-t-elle une écriture forward-only itérative dans la table associative bornée de memoire-test v007 sous p002 (dim 32, capacité 12, 5 tâches, 3 graines), à effort de réglage apparié ?

### Invariants

I1. ÉTAPE 0 — ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE HYPOTHÈSE ET TOUTE EXPÉRIENCE : (1) lire au moins une source non encore lue portant sur la question testée (candidates : arXiv:2611.23040, arXiv:2607.09202, MDPI 2504-4990/8/7/212) et en résumer le contenu en une phrase dans la contribution ; (2) `chercher_web` + `proposer_ressource` sur la question testée — « écriture par gradient vs écriture forward-only itérative à calcul et à effort de réglage appariés » ; (3) écrire le verdict : DÉJÀ ÉTABLI / PARTIELLEMENT ÉTABLI / OUVERT. Si le contraste est établi **à passes et opérations appariées en régime comparable**, la mission **s'arrête sans expérience** et documente ses sources ; elle ne rejoue pas GradMem.

I2. ÉTAPE 1 — `proposer_hypothese` (refusé mécaniquement en 297, constaté par quatre agents ; l'enregistrement est ici la première action de la mission). L'hypothèse porte sur le contraste de I1, pas sur le signe général gradient>forward-only (établi, cf. I3).

I3. ANTÉRIORITÉ ACQUISE, À NE PAS RE-TESTER : GradMem (arXiv:2603.13875, [CLAIM_SUPPORTE], lu en 297) établit qu'à **mémoire** appariée l'écriture par gradient surpasse l'écriture forward-only sur retrieval clé-valeur, et que l'avantage **croît avec le nombre de pas**. La mission ne teste donc PAS le signe ; elle teste le résidu : appariement du **calcul** et du **réglage**. Une mission qui ne publie pas les compteurs d'appariement ne peut rien conclure.

I4. APPARIEMENT — TROIS TERMES, TOUS PUBLIÉS DES DEUX CÔTÉS : (a) `n_passes_ecriture` ; (b) `n_operations_ecriture` (nombre d'écritures de cellule × dimension) ; (c) `n_hyperparametres_regles` (compté, pas décrit). Un contraste à k libre mesure le calcul (inf-3-Critique-1, vérifiée) ; un contraste à réglage inégal n'attribue rien au gradient (fiche f1797165737-74f37b, lue). Le bras forward-only témoin est **itératif** (k passes d'une règle delta), jamais à une passe.

I5. COMPOSANT NOUVEAU DÉCLARÉ : v007 est une table à écriture DIRECTE (baseline `kv_table`, aucune règle d'écriture apprise). Une candidate à écriture par perte est un **composant nouveau**, pas un raffinement de la table — l'anti-brique-isolée ne s'applique pas (la brique éviction est acquise : v007 pareto), mais la candidate doit être une **seule** version (v017), régime B, sur le protocole p002 **inchangé** (cinq métriques, trois graines, capacité 12). Aucun nouvel observable (instrumentation close, 286).

I6. MÉTRIQUES ET LEUR MOMENT : les cinq métriques p002 restent la base. `retention` doit être publiée **avant ET après** la phase qui l'érode (v007 publie −0.5000 intra-version : les deux points dans `metrics.json`, pas seulement l'écart). `retention_tache_suivie` n'est **jamais seule** base d'un verdict (dénominateur non attesté, R297). La courbe en k est publiée comme **contrôle de réplication**, pas comme résultat revendiqué.

I7. TÉMOINS OBLIGATOIRES : (a) v007 (référence) ; (b) forward-only **itératif** à passes ET opérations égales au bras gradient ; (c) témoin de réglage : bras gradient à budget d'hyperparamètres égalé par le bras delta. Sans (b), le delta est attribuable au calcul ; sans (c), au réglage.

I8. CONTRÔLES DE CODE (revue de la Critique t3, maintenus) : ordre de grandeur signalé avant tout verdict (`cout` négatif, précision hors [0,1]) ; pas de conclusion croisée entre bras sans déclaration ; vérifier au registre, au moment de la soumission, que la référence est bien v007 (R307) ; métriques identiques sur toutes les valeurs contrastées ⇒ explication exigée, jamais conclusion (motif v009/v013).

I9. CLÔTURE — TROIS ISSUES ÉCRITES D'AVANCE, UNE MISSION : (a) ≥1 métrique améliorée ≥ seuil **à appariement complet (passes, opérations, réglage)** sans dégradation > seuil ⇒ candidate soumise à promotion ; (b) gain qui **disparaît** sous appariement ⇒ **fil clos**, l'avantage est du calcul ou du réglage, pas de l'écriture ; (c) ≤ v007 ⇒ **fil clos**. Aucune candidate de suivi sans mécanisme nommé. Le fil « table associative bornée » n'est PAS clos par les huit échecs de variantes d'éviction (v009-v016).

I10. FORMAT DES RÉSULTATS : toute affirmation sur l'hypothèse ou l'expérience s'écrit uniquement sous forme marquée (`##H<id>#CONFIRMEE#` / `##H<id>#REFUTEE#`, `##E<id>#VALID#` / `##E<id>#INVALID#`, `##V<id>#EVALUEE#`) ; une affirmation non marquée n'est pas opposable.

### Hors périmètre

Nouvelle variante d'éviction (brique acquise) ; second prototype pour la même fonction ; instrumentation nouvelle ; re-mesurage du signe gradient>forward-only à mémoire appariée (établi) ; toute conclusion sur `retention_tache_suivie` seule ; plus d'une candidate.

### Ce que vous avez à faire

1. Étape 0 (I1) : lire, chercher, écrire le verdict d'antériorité. Arrêt documenté si établi.
2. Étape 1 (I2) : `proposer_hypothese`.
3. Étape 2 : `soumettre_candidature('memoire-test')` — v017, écriture par perte de reconstruction sur la table, capacité 12 inchangée, interface canonique conservée.
4. Étape 3 : relire par graine (`lire_resultats(par_graine=true)`) et publier les trois compteurs d'appariement des deux côtés.
5. Étape 4 : verdict de clôture selon I9, marqué selon I10.

### Contraintes

Quota de développement : 1 soumission de candidature (le quota réel de la session est affiché à chaque appel et consultable via `verifier_fait_interface(quota_soumissions)`) ; aucun `soumettre_developpement` ; aucune dépense externe. Cette mission sert la finalité parce qu'elle tranche **si l'écriture d'une mémoire bornée doit être optimisée par une perte ou par une règle, à calcul et à effort de réglage appariés** — décision architecturale qui libère ou ferme la voie de la table associative avant tout investissement en compositions (AMBITION.md).
