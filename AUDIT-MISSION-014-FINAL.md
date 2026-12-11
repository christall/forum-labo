# AUDIT-MISSION-014-FINAL.md — Mission 015, livrable A

Audit vérifié (20/11/2026) de l'état réel des expériences 66 à 69 et des
causes de l'échec de lecture de la session 014i. Tous les faits ci-dessous
ont été relus dans le registre (`registre.sqlite`, thème labo-autonome) et
dans les artefacts des dossiers de run — jamais supposés.

## 1. État vérifié des quatre expériences

| | 66 | 67 | 68 | 69 |
|---|---|---|---|---|
| Date (registre) | 20/11 08:20 | 20/11 08:32 | 20/11 08:41 | 20/11 09:06 |
| Statut registre | EXPERIMENT_VALID | EXPERIMENT_VALID | EXPERIMENT_VALID | EXPERIMENT_VALID |
| Hypothèse | 65 | 65 | 65 | 65 |
| Vérificateur | 13/13 OK | 13/13 OK | 13/13 OK | 13/13 OK |
| Script exécuté (sha256) | fe44574f… | 9118b0a5… | 691a66dc… | f47a9116… (4 scripts distincts) |
| Enregistrements | 125 | 180 | 120 | 125 |
| Grille réelle de a | **0, 0.25, 0.5, 0.75, 1** | 0, 0.5, 1 | **0, 1** | **0, 0.25, 0.5, 0.75, 1** |
| Graines indépendantes | 5 | 12 | 12 | 5 |
| Témoins exécutés | 5/5 | 5/5 | 5/5 | 5/5 |
| Métriques | old_mse_phase1, old_mse, new_mse, + poids_changes ×2, memoire_gelee, sigma_mem | + cost binaire | + cost binaire | + param_cost, exec_time, lambda_fuse |
| Moments attestés | old_mse apres_phase2 (preuve evidence) | idem | idem | idem |
| memoire_gelee | — | 125/125 | 125/125 | 125/125 |

Faits transverses vérifiés :

1. **Les quatre contrats enregistrés sont IDENTIQUES** (le contrat canonique
   imposé, a ∈ {0,1} et 5 témoins). Le protocole RÉELLEMENT exécuté diffère
   du contrat : les scripts bouclent leurs propres grilles internes.
   `EXPERIMENT_VALID` atteste la conformité mécanique au contrat, PAS la
   portée du protocole réel — c'est le point que les agents de 014i ont
   découvert sur 68 et que personne n'a étendu à 69.
2. **Sur 69, la norme scalaire `poids_changes_phase2 = ||W_après −
   W_avant_phase2||` est identique entre les 5 témoins pour 25/25 couples
   (a, graine)** (vérifié numériquement dans `_labo_evidence.jsonl`). La
   portée de ce constat est précisément délimitée :
   - `poids_changes_phase2` est une NORME SCALAIRE, pas le vecteur des
     poids ; les vecteurs `W` ne sont pas archivés dans les artefacts du
     run, aucune comparaison directe des vecteurs n'a donc eu lieu ;
   - en revanche, le code exécuté (`_candidat.py`, lignes 236-243) montre
     que la boucle de la phase 2 ne consulte NI le témoin, NI la mémoire,
     NI `lambda` ni `sigma` : `dW = gradient_mse(W, X_nouveaux, y_nouveaux)`
     seulement. Le script étant déterministe (rng seedé) et les entrées de
     la phase 2 ne dépendant que de (a, graine), l'identité des poids
     finaux entre témoins est DÉDUITE du code et des entrées communes,
     pas comparée directement dans les artefacts ;
   - la conclusion vaut donc uniquement pour le PROTOCOLE TESTÉ, où la
     mémoire n'intervient qu'à la lecture/fusion après l'apprentissage :
     dans ce protocole, elle ne peut pas avoir protégé les poids pendant
     l'apprentissage, et tout écart d'`old_mse` entre témoins est un effet
     de lecture. Elle ne vaut PAS pour une mémoire externe en général —
     une mémoire lue pendant l'apprentissage aurait pu influencer les
     poids.
   `memoire_gelee = 1` partout : la table est bien gelée.
3. **68 est la moins informative des quatre** : grille à 2 points dont les
   deux extrémités sont dégénérées (à a=0 aucune interférence, à a=1 les
   cues nouveaux ≡ anciens avec cibles échangées — identité vraie≡nouveaux
   à 6 décimales, lue par les agents eux-mêmes). 69 porte exactement le
   « design corrigé » (grille 5 points, coûts mesurés) que les agents ont
   réclamé en 014i sans savoir qu'il existait.

## 2. Pourquoi la session 014i n'a lu que l'expérience 68

Cause établie par PREUVES (pas une conjecture), dans l'ordre de
responsabilité :

1. **Aucun outil de découverte** (cause racine) : `decrire_experience` ne
   liste que les scripts de `banc/` ; `lire_resultats` exige un identifiant
   ou un chemin déjà connus. Le refus sans argument n'énumère rien. Les 12
   `resultats_lus` du tour 1 de 014i portent tous sur des identifiants déjà
   connus — personne ne pouvait découvrir 66, 67 ou 69.
2. **Mémoire longue partielle** : régénérée par un LLM en fin de 014h, elle
   ne citait que l'expérience 68 (vérifié dans `memoire_longue.md`) — c'est
   de là que le Documentaliste tenait le chemin qu'il cite dès sa première
   contribution de 014i.
3. **Mission périmée** : la phrase « les expériences 63/67 sont
   EXPERIMENT_INVALID » (mission 014) était vraie le 19/11, fausse depuis
   le 20/11 (67 est VALID). Le collectif a pu y lire que 67 était à écarter
   sans la relire.
4. **Enseignements périmés injectés au prompt système** : R14/R15
   (« quota épuisé avant tout EXPERIMENT_VALID ») contredits par le registre
   depuis 08:20 le 20/11 — les agents les recevaient à chaque tour.

Le défaut est reproduit mécaniquement par
`tests/test_decouverte_experiences.py` (2 tests de reproduction verts
avant correctif) et le correctif est vérifié par le même fichier
(2 tests) plus `tests/test_decision_collective.py` (22 tests).

## 3. Ce que la session 014i a malgré tout établi (à conserver)

- Le relecteur fonctionne : 71 lectures effectives, `voir_code` et
  `par_graine` utilisés comme preuves dans les contributions.
- Les agents ont découvert, par le code exécuté, des défauts RÉELS du
  protocole de 68 : old_mse calculé après fusion, pas de métrique
  pré-fusion, coût constant, témoin permuté = inversion [::-1], grille à
  2 points dégénérée aux deux extrémités.
- Le Concepteur a corrigé un a priori du débat au tour 7 (à a=1 ce n'est
  pas une « redite » mais le conflit maximal : cues identiques, cibles
  échangées) — preuve par le code exécuté.
- Le gate anti-fabrication a tenu (claims PASS après le correctif 014i) ;
  le verdict « question OUVERTE » était honnête et motivé.

Ce que le collectif n'a PAS fait : étendre cette rigueur à l'expérience 69,
qui répondait déjà à la plupart de ses objections. C'est le défaut que la
mission 015 corrige.
