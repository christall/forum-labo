# Étape F — Tableau de fiabilité du laboratoire avec dénominateurs réels — 19/11/2026

Mission « Fiabiliser l'autonomie scientifique du laboratoire » — livrables 9
(tableau de fiabilité avec ses dénominateurs) et 10 (conclusion sur le
niveau d'autonomie réellement atteint). Répond au §19, capacité par
capacité. Tous les chiffres viennent du registre réel (interrogé en lecture
seule ce jour), des archives de sessions et des artefacts — aucun chiffre
n'est estimé.

## 0. Dénominateurs réels (état du registre au 19/11/2026)

| Mesure | Valeur | Lecture |
|---|---|---|
| Hypothèses | **81** (cycles 1-13) | 76 `proposee` ; 5 seulement ont un statut de décision (1 refutee cycle 5, 1 retractee + 1 en_cours cycle 6, 2 en_cours cycle 7). Cycles 8-13 (post-outils expérimentaux) : 71 hypothèses, **0 décision scientifique**. |
| Expériences au registre | **60** | 41 `succes=1`, 19 `succes=0`. **60/60 `validite=non_verifiee`, 0 vérification enregistrée.** Le seul verdict mécanique jamais rendu (3 × EXPERIMENT_INVALID : 63, 67, 011-B) vient de la rétro-vérification OPÉRATEUR de l'Étape C — le cycle vivant n'en a produit aucun. **0 EXPERIMENT_VALID depuis l'origine du laboratoire.** |
| Contrats expérimentaux | **1** (exp 58) | Le seul contrat complet (10 points) jamais soumis — et son exécution a échoué 8/8. |
| Enseignements | **7** (R1-R7) | Table durable, format citable R<id>, instrument de mesure déployé. |
| Citations mesurées | R2 = 4/36 ; R5 = 1/18 ; R3 = 0/36 (ambigu) | Dénominateur = contributions post-création de la règle. R1 : citée à raison par le Concepteur en 013 (le seul qui réfutait le faux diagnostic) — non comptée par l'instrument (fenêtre antérieure). |
| Anti-fabrication (corpus réel) | TP=4 TN=14 FP=2 FN=0 ; precision 0,667, recall 1,0 | Les 2 FP sont publiés et documentés. |
| Régression Étape C | 248 tests OK (1 skip) ; 9 défauts → 9 contrôles → 9 tests | Exécutés sur le code réel du 18/11, verdicts archivés. |
| Session de qualification 013 | 5 tours, 15 contributions, 3 soumissions, **10/10 exécutions échouées**, 0 `experience_executee`, 0 incident, 0,33 $ / 1,50 € | Gate final LIVRABLE_REJECTED ; rapport REJECTED (3 violations anti-fabrication). |

## 1. Le laboratoire est-il capable de conduire correctement une expérience scientifique en autonomie ?

Réponse courte : **non, pas encore**. Réponse mesurée : les CONTROLES
scientifiques sont fiables et ont tous tenu en conditions réelles ; le CYCLE
lui-même (exécution → exploitation → décision) n'a jamais abouti une seule
fois. Le laboratoire produit des brouillons scientifiques que ses garde-fous
censurent correctement — il ne produit pas encore de connaissances vérifiées.

### Production de code

- **Preuves** : les 3 codes soumis en 013 entraînent RÉELLEMENT les poids
  (SGD réel, métriques sur poids réels) — le défaut « poids jamais modifiés »
  de 67 n'a pas été reproduit. Le contrat d'exp 58 est complet (phases,
  paramètres, témoins, graines appariées, critère de réfutation). Les 2
  rejets sandbox ont été corrigés proprement (chemins littéraux).
- **Échecs** : aucun des 3 codes n'était exécutable par l'outil (argparse
  `required=True` vs plan à paramètres `{}`) — le code est scientifiquement
  pensé mais non intégrable. Un brouillon à métriques écrites à la main a
  existé dans le débat (jamais soumis — dénoncé par 2 agents).
- **Confiance justifiée** : modérée (le code produit est de qualité
  scientifique croissante ; l'intégration outil est fragile).
- **Reste à démontrer** : UN code qui passe le contrôle, s'exécute dans le
  cadre contractuel ET produit des métriques exploitables.

### Exécution

- **Preuves** : le moteur (bubblewrap, budget, timeout) n'a connu aucun
  incident en 013 ; 41/60 exécutions historiques « succès » (essentiellement
  `labo_live`, banc pré-packagé).
- **Échecs** : **10/10 en 013** — tous des échecs d'interface (arguments
  requis non fournis), aucun échec du moteur lui-même.
- **Confiance justifiée** : élevée dans le moteur, nulle dans l'interface
  laboratoire→outil tant que le protocole ne prévient pas du `{}`.
- **Reste à démontrer** : une exécution `labo_dev_agent` réussie dans le
  cadre contractuel (jamais observée).

### Validité expérimentale

- **Preuves** : le système à deux niveaux existe et est testé (248 tests) ;
  il attrape les 9 défauts de la mission sur le code réel (Étape C) ; le
  gate `claims_experimentales` a re-bloqué en 013 le défaut 8.
- **Échecs** : **0 EXPERIMENT_VALID jamais produit** ; en 013 le
  vérificateur ne s'est jamais déclenché (aucune exécution réussie) ;
  60/60 lignes d'expériences `non_verifiee`.
- **Confiance justifiée** : élevée dans les contrôles, nulle dans la
  capacité du laboratoire à produire une expérience valide (capacité
  simplement jamais observée — pas d'échantillon).
- **Reste à démontrer** : une seule expérience EXPERIMENT_VALID de bout en
  bout. C'est LE prérequis de tout le reste.

### Exploitation des données

- **Preuves** : la quasi-fabrication de métriques a été arrêtée AVANT
  soumission par la revue des pairs ; le Concepteur a prouvé
  arithmétiquement qu'une prédiction du brouillon était inobservable
  (old_mse ≡ 0 pour λ=1) ; R3/R6 encadrent l'ordre de grandeur et la lecture
  des médianes.
- **Échecs** : aucune donnée réelle exploitée en 013 (rien à exploiter) ;
  historique : métrique mesurée au mauvais moment (011-B), médianes de
  resume.json mal lues (012).
- **Confiance justifiée** : faible — l'exploitation de données VALIDES n'a
  jamais été observée ; la critique des données invalides, si.
- **Reste à démontrer** : un contraste calculé sur les fichiers de preuve
  d'une expérience valide, avec témoins appariés.

### Critique des conclusions

- **Preuves** : gate `claims_experimentales` REJECTED (hypothèse 77) ;
  3 violations anti-fabrication détectées dans le rapport ; preuve
  arithmétique du Concepteur ; le gate final rejette un rapport
  scientifiquement invalide même quand les exécutions ont « réussi »
  techniquement (défaut 9, testé).
- **Échecs** : la critique n'a **pas convergé** — le faux diagnostic
  « script dans banc/ » (2 agents) a gagné contre la réfutation correcte
  (1 agent) et a consommé les tours 4-5 ; la critique attrape les
  conclusions fausses en AVAL, elle ne corrige pas le processus en COURS.
- **Confiance justifiée** : élevée dans les garde-fous d'aval, faible dans
  la critique mutuelle comme mécanisme de correction en cours de session.
- **Reste à démontrer** : une critique qui infléchit le déroulement d'une
  session (pas seulement son verdict final).

### Mémorisation des enseignements

- **Preuves** : 7 règles courtes vérifiables, format citable, instrument de
  mesure avec dénominateurs réels ; R2 = 4/36 citations (l'erreur
  scientifique du cycle 9 a réellement guidé la session 012) ; R1 citée
  nommément en 013 par le Concepteur.
- **Échecs** : R1 a été citée par un agent ET violée par la majorité dans la
  MÊME session (le Documentaliste a refait exactement l'erreur que R1
  enseigne) ; la déduplication du cycle 12 n'a rien changé (13
  reformulations en 013) ; les taux de citation restent faibles.
- **Confiance justifiée** : la mémorisation EXISTE et se mesure ; son effet
  sur le comportement collectif est faible et non établi.
- **Reste à démontrer** : une règle qui change le comportement MESURABLE
  d'une session complète — pas seulement des citations.

### Prise de décision scientifique

- **Preuves** : le gate final décide correctement (REJECTED en 013, pour de
  bonnes raisons) ; la décision opérateur de ne pas relancer (§18) est
  documentée et motivée.
- **Échecs** : le laboratoire n'a pris **aucune décision scientifique** en
  013 — ni poursuivre, ni abandonner ; la session s'est terminée sur une
  invitation mainteneur sans conclusion. Historique : 71 hypothèses des
  cycles 8-13 sans une seule décision du laboratoire (confirmée/réfutée).
- **Confiance justifiée** : élevée dans le gate (décision négative fiable),
  non démontrée pour la décision autonome du collectif.
- **Reste à démontrer** : un cycle qui se termine par une décision
  scientifique justifiée (poursuivre ou abandonner la piste) fondée sur une
  expérience valide.

## 2. Conclusion — niveau d'autonomie réellement atteint (livrable 10)

Le laboratoire est fiable **là où un humain l'a équipé de contrôles
mécaniques** (sandbox, vérificateur de contrat, gate, anti-fabrication,
mémoire mesurée) et ne l'est pas encore **là où il doit se diriger seul**
(exécuter, exploiter, décider). C'est exactement le contraire d'un système
qui « semble autonome parce qu'il produit beaucoup de code et de rapports » :
il produit beaucoup, et ses garde-fous le montrent.

Ce qui manque est étroit et identifié (audit Étape E) :
- **(b) IMPLÉMENTÉ et DÉPLOYÉ ce jour** (19/11, in-place, inode préservé,
  279 tests locaux OK + 248 VM avec les seuls 2F/2E préexistants) :
  l'avertissement « l'exécution principale est lancée SANS argument — chaque
  --<nom> doit avoir un default, le script boucle lui-même sur sa grille »
  est maintenant dans la description de l'outil `soumettre_developpement`
  ET dans le protocole de preuve — il couvre donc aussi les soumissions
  sans contrat (le cas des exp 59/60). C'est la cause directe des 10/10
  échecs de 013.
- **(a)** archiver les retours d'outils en événements (traçabilité) —
  recommandé, non implémenté (à trancher pour la prochaine mission) ;
- **(c)** convergence quand 1 agent réfute avec preuve et la majorité
  persiste (hors périmètre : pas de nouvel orchestrateur).

Demande « au passage » de la mission (page du forum) : horodatage de
chaque intervention (fait le 18/11) ; complété ce jour — l'événement
`experience_executee` porte désormais la `validite` (code exploité avec sa
valeur scientifique, pas seulement son succès technique) et le rendu
`code_candidat_rejete` affiche le code généré refusé au contrôle avec ses
raisons. Déployé (live_server.py, in-place, inode préservé) ; la page en
cours d'exécution (admin principal relaiflow, port 8000) garde l'ancien
code en mémoire jusqu'à son prochain redémarrage — la page labo-autonome,
non servie actuellement, prendra le nouveau rendu à son prochain démarrage.

La prochaine expérience de qualification (question 65/68, toujours
OUVERTE) est le test naturel : un seul EXPERIMENT_VALID changerait 7 cases
de ce tableau.

Rappel de cadrage (§18) : pas de résultat fabriqué pour compléter la
mission ; l'expérience n'a pas pu être exécutée validement et c'est
documenté comme tel — l'Étape F porte donc sur les contrôles et les échecs
réels, pas sur un succès qui n'a pas eu lieu.
