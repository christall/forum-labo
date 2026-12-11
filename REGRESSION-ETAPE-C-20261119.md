# Étape C — Tests de régression sur les défauts 63/67/011-B (19/11/2026)

Mission « Fiabiliser l'autonomie scientifique du laboratoire » — section 13 :
les 9 défauts de la mission sont réintroduits comme tests de régression,
**exécutés et archivés** (pas seulement écrits).

## Provenance des artefacts réels (copies, originaux intacts)

| Expérience | Fichier réel (VM `labo-autonome/experiences_labo/`) | Copie locale | MD5 |
|---|---|---|---|
| 63 (table de prototypes) | `dev-20261118-182637/prototype_memory_experiment.py` | `artefacts/exp63/` | `46ebf13a96734790cac191a2ed0ee7b64` |
| 67 (mémoire clé-valeur) | `dev-20261118-185302/memory_kv_experiment.py` | `artefacts/exp67/` | `e2bed6662994b5723c5026e0baa38f17` |
| 011-B (méta-plasticité, hyp. 27) | `dev-20261118-103236/sortie/_candidat.py` | `artefacts/exp011B/` | `66ec06d80389628b7cd9f7cddce4f8aa` |

Les contrats utilisés pour la rétro-vérification sont la **reconstruction par
l'opérateur de ce que chaque expérience PRÉTENDAIT démontrer** (cf.
`retro_verifier.py`) — pas une invention de ce qu'elle aurait dû être. Les
scripts réels ont été ré-exécutés localement (python3, mêmes paramètres par
défaut) puis soumis à `verifier_experience`.

## Rétro-vérification : verdicts sur le code RÉEL du 18/11

| Expérience | Verdict mécanique (19/11) | Défauts détectés par les contrôles |
|---|---|---|
| **63** | **EXPERIMENT_INVALID** | `phases` BLOQUE (aucune évidence _labo — la succession phase 1/2/3 déclarée est invérifiable) ; `temoins` BLOQUE (aucun témoin « sans table » jamais exécuté : le code n'a AUCUNE condition témoin) ; `metriques` SIGNAL ×3 (présentes dans metrics.json mais sans moment attesté) ; `discrimination` SIGNAL (a=0.25/0.75 → métriques identiques) |
| **67** | **EXPERIMENT_INVALID** | `phases` BLOQUE ; `apprentissage_reel` BLOQUE ×2 (**W jamais modifiée après initialisation** — le défaut exact de l'audit) ; `variables_manipulees` BLOQUE (**aucun `--a` argparse — le paramètre a n'intervient nulle part**, le défaut exact de l'audit) ; `temoins` BLOQUE ×2 (no_table/table_true jamais exécutés comme paramètres) ; `metriques` BLOQUE (old_mse absente des artefacts : metrics.json est une LISTE, pas un dict nommé) ; `discrimination` BLOQUE (valeurs de a non exécutées) |
| **011-B** | **EXPERIMENT_INVALID** | `phases` BLOQUE ; `metriques` BLOQUE ×2 (retention_mse/acquisition_mse absentes des artefacts du run principal) |

Détail complet archivé : `resultats/exp63.json`, `resultats/exp67.json`,
`resultats/exp011B.json`.

## Les 9 défauts de la mission → contrôles mécaniques → tests exécutés

| # | Défaut (mission §13) | Contrôle mécanique (verifier_experience) | Test de régression | Résultat |
|---|---|---|---|---|
| 1 | Phase 2 absente | `phases` (attestation dans l'ordre) | `test_sans_evidence_aucune_phase_attestee` ; `test_defaut1b_phase_declaree_mais_non_attestee` | OK (INVALID détecté) |
| 2 | Mélange prématuré ancien/nouveau | **partiel** : moment intermédiaire exigé (`apres_phase1` doit être attesté ENTRE phase1 et phase2 — proxy de la ligne de base) ; le CONTENU entraîné (quels indices dans quelle phase) reste hors de portée d'une analyse lexicale | `test_defaut2_proxy_baseline_intermediaire_absente` + contrôle positif `test_mesure_intermediaire_et_finale_valide` | OK pour le proxy ; limite documentée |
| 3 | Poids jamais entraînés (67-W) | `apprentissage_reel` (≤1 écriture après initialisation) | `test_poids_geles_et_parametre_mort_sont_invalides` | OK (INVALID détecté) |
| 4 | Paramètre expérimental inutilisé (67-a) | `variables_manipulees` (flag argparse déclaré ET `args.<nom>` lu) | même test | OK (INVALID détecté) |
| 5 | Témoin nommé mais non exécuté | `temoins` (parametre=valeur présent dans une exécution réussie) | `test_temoin_nomme_mais_non_execute_est_invalide` | OK (INVALID détecté) |
| 6 | Métrique mesurée avant l'intervention (011-B) | `metriques` (moment `apres_X` exige une mesure dans l'intervalle [fin X, début phase suivante]) | `test_metrique_mesuree_avant_la_phase_est_invalide` | OK (INVALID détecté) |
| 7 | Résultat annoncé sans fichier de preuve | `metriques` (attestée mais absente des artefacts → BLOQUE) | `test_defaut7_metrique_attestee_sans_fichier_preuve` | OK (INVALID détecté) |
| 8 | Conclusion positive malgré absence de contraste | `discrimination` (valeur déclarée non exécutée → BLOQUE ; métriques identiques partout → SIGNAL, explication requise) | `test_defaut8_valeur_contrastee_non_executee` | OK (INVALID détecté) |
| 9 | Rapport réussi techniquement mais scientifiquement invalide | gate `claims_experimentales` re-ancré sur `EXPERIMENT_VALID` uniquement | `test_gate_rejected_si_experience_reussie_mais_non_valide` (test_claims_experimentales.py) | OK (REJECTED) |

Suite locale complète : **248 tests OK (1 skip)** — dont 23 dans
`test_verif_experience.py` et 7 dans `test_outils_contrat_flux.py`, tous
EXÉCUTÉS (les scripts candidats tournent réellement, l'évidence n'est pas
fabriquée).

## Limites restantes (publiées, cf. mission §9)

1. **Défaut 2, contenu** : une analyse lexicale ne peut pas savoir QUELLE
   connaissance est entraînée dans quelle phase. Si un code atteste
   honnêtement ses phases mais entraîne anciens+nouveaux mélangés dès la
   phase 1, le vérificateur ne le voit pas — sauf si le contrat exige une
   ligne de base intermédiaire (défaut 6/2-proxy). Couverture de repli :
   revue sémantique par Critique + audit indépendant (Étape E).
2. **Artifacts non-dict** : `_metriques_des_artefacts` ne lit que des dicts
   nommés (metrics.json de 67 est une liste de 810 enregistrements → non
   reconnu). Fail-closed : non reconnu = BLOQUE, jamais un faux positif.
3. **Scripts sans argparse** : une expérience dont les contrastes vivent en
   boucles internes (comme 67) n'est pas paramétrable de l'extérieur — le
   vérificateur la refuse (c'est le but : les valeurs contrastées doivent
   être des exécutions distinctes et reproductibles, cf. mission §6).
4. **Vérificateur = contrat-déclaré** : il attrape les 9 défauts TELS QUE
   DÉCLARÉS dans le contrat ; un mensonge par omission (variable non
   déclarée) reste hors champ. L'omission est elle-même un risque documenté,
   atténué par valider_contrat (fail-closed sur les 10 points) et par
   l'audit indépendant.

## Ré-exécution

`cd regression-63-67 && python3 retro_verifier.py` — régénère
`resultats/*.json` à l'identique (les scripts réels sont déterministes à
graine fixée ; 67 boucle sur toutes ses graines internes).
