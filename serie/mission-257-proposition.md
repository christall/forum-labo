# Mission 257 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (257)

### Question exacte

> Le prototype memoire-test peut-il produire une version evaluee par p001 (apres un echelon 0 de diagnostic d'interface publie avec sa trace complete), la reprise d'etat etant verifiee cle par cle avec un temoin de corruption non vacant, et la metrique "retention" du banc distinguee de l'acquisition ?

### Invariants

I1. ÉTAT = sources vivantes. Lire `lire_prototype(memoire-test)` et `inventaire_experiences`. Faits du jour à ne pas contredire sans retour d'outil : **référence courante = v002** (promue par opérateur, code b45b2333c7f8e03a) ; v001 `executee` ; **aucune version `evaluee`** ; mesures runner v002 : acquisition 1.0, retention 1.0, generalisation 0.9167, cout 36.0, delta intra-version generalisation −0.25. 351 `EXPERIMENT_INVALID` (3 enreg., `premier_pas_exercable=false` sur les 3 graines, `premiere_erreur="tuple index out of range"`). Sur 345/346/347/349 : **aucune cause affirmée sans relecture de leur code exécuté** (R267).

I2. NOVELTY-CHECK DÉJÀ FAIT. [CLAIM_SUPPORTE] : *Smoke Testing for ML Pipelines* (matsmoll.github.io) — smoke test = vérification de formats de bout en bout, séparée de la performance ; *PyTorch Best Checkpoint: Freeze the Selected State* (refontelearning) — copie superficielle ≠ snapshot indépendant, et un contrôle qui ne détecte pas la corruption ne prouve rien (fonde le témoin de non-vacuité) ; open_clip `tests/test_task_checkpoint.py` (reprise clé-par-clé). Écartés sans preuve : `mlops.community/blog/smoke-testing-for-ml-pipelines` (HTTP 404) ; identité bit-à-bit universelle ; smoke test comme méthode neuve ; « mémoire associative apprenante » comme neuf. « Mémoire associative » = MÉCANISME (table de paires / plus-proche-voisin), jamais une théorie cérébrale.

I3. TROIS ÉCHELONS ORDONNÉS, l'ordre est critère de validité. **Échelon 0** (premier livrable, non négociable) : sur prototype vierge, appeler `creer`, `etat_vers`, `etat_depuis`, `repondre` et publier pour chacun `type(ex).__name__`, `traceback.format_exc()` COMPLET, `type()` et `len()` du retour, plus `forme_valeur_retour`. Un `except Exception` qui n'écrit que `str(ex)` ne satisfait PAS cet échelon (défaut de conception constaté dans le 351, où l'erreur n'est pas localisée). **Échelon 1** : exercer `soumettre_candidature` jusqu'à UNE version `evaluee`. **Échelon 2** : reprise d'état — identité vérifiée clé par clé, déclarée comme test de SÉRIALISATION et non de compétence, + témoin de corruption avec `n_desaccords_temoin_corruption > 0` comme critère de NON-VACUITÉ.

I4. RÉGIME A déclaré : aucun contrat en 10 points exigé ; observations fonctionnelles, jamais preuves qualifiées. Traçabilité exigée : chaque échelon publié avec son artefact (chemin `experiences_labo/...`, SHA256 du manifeste pour tout chiffre).

I5. NOMENCLATURE ET SATURATION — à établir AVANT toute conclusion. Le code du banc 351 calcule `retention_avant_serie_pos<k>` comme la précision sur la tâche k **elle-même** : c'est une **acquisition**, pas une rétention — R160. Toute réutilisation exige soit un renommage explicite, soit un recalcul sur les tâches antérieures seules. Les valeurs `retention=1.0` / `acquisition=1.0` rapportées par le runner sont **non interprétées** : la définition du runner (`eval/runner.py`) n'a jamais été lue, et une « retention » calculée comme la tâche courante serait une acquisition déguisée. La saturation ne peut être affirmée qu'après lecture de la définition du runner ; avant, elle s'écrit [HYPOTHESE]. Toute mesure agrégée se lit avec IC bootstrap sur 3 graines, jamais par graine isolée (R281/R283/R288).

I6. DÉTERMINISME ATTEIGNABLE. Strict sur `etat_vers`/`etat_depuis`. **Rien n'est exigé sur `repondre`** (non documenté depuis 249). Best-effort n'est jamais un critère de succès.

I7. CLÔTURE ÉCRITE D'AVANCE. SOUTENUE si échelon 0 publié avec trace complète ET au moins une version `evaluee`. NON_CONCLUANTE si échelon 0 publié mais échelon 1 échoué — avec diagnostic publiable. INVALIDE_METHODOLOGIQUEMENT si l'échelon 0 n'est pas publié avec sa trace. **Aucune clôture par « N missions sans `evaluee` »** : abandon déguisé.

I8. FORMAT DES RÉSULTATS. Toute affirmation de résultat s'écrit uniquement sous forme marquée — `##H<id>#CONFIRMEE#`, `##H<id>#REFUTEE#`, `##E<id>#VALID#`, `##E<id>#INVALID#` — le gate vérifie le fait au registre et rejette un marqueur sans preuve. Une affirmation non marquée n'est pas opposable ; rapporter la déclaration d'un autre agent s'écrit en clair, sans marqueur ; ne jamais écrire un marqueur complet pour dire qu'on ne le pose pas.

### Hors périmètre

Créer un second prototype pour la même fonction ; modifier `eval/runner.py` ou p001 (le **lire** est permis et recommandé, le modifier ne l'est pas) ; présenter une mesure de compétence comme preuve qualifiée ; dépenses externes.

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)`, `lire_resultats(351, voir_code=true)` et la définition des métriques dans `eval/runner.py` : ne jamais supposer le sens d'une métrique depuis son nom.
2. Publier l'échelon 0 (trace, types, longueurs, `forme_valeur_retour`) — premier livrable mesuré ; y localiser l'erreur `tuple index out of range` du 351.
3. Exercer `soumettre_candidature` jusqu'à une version `evaluee` ; rapporter le statut réel, pas espéré.
4. Si l'échelon 1 passe, exécuter l'échelon 2 (reprise + témoin de corruption) selon I3, I5, I6.
5. Conclure selon I7, en citant chemins d'artefacts et SHA256 pour tout chiffre.

### Contraintes

Quota de développement : 3 soumissions (défaut de session) ; ne pas resoumettre un code déjà réussi sans raison nouvelle. Hypothèses : enregistrer au préalable via `proposer_hypothese` toute hypothèse référencée. Avant tout script de `banc/`, appeler `decrire_experience`. Toute métrique sans chemin d'artefact et SHA256 n'est pas vérifiable. Distinction stricte observation technique / preuve scientifique (I4).
