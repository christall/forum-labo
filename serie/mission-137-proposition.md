# Mission 137 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : sur les artefacts EXPERIMENT_VALID du registre, un banc d'audit à égalité de valeur conserve-t-il sa sensibilité (`int_distinct`) et sa spécificité (`nan` injecté des deux côtés, sans altération) sous contrôle négatif (`--cible ∈ {valeur, aucune}`), toutes clés calculées dans la boucle sur les bras étant suffixées ou accumulées en tuples `(bras, nom)` ?
**Invariants** : (1) sources vivantes lues avant conception ; (2) égalité profonde `dict == dict` sur dicts rechargés (R158) ; (3) `--type_alteration ∈ {int_distinct, nan}` et `--cible ∈ {valeur, aucune}` contrastés, non-détection sous `int_distinct` = falsification ; (4) seul EXPERIMENT_VALID citable, dossier de run et moment de calcul cités ; (5) toute clé de boucle suffixée par bras, ou accumulateur en tuples attribués (R165 + fait t8) ; (6) publication des dicts relus en objets JSON, jamais en chaînes (R163).
**Hors périmètre** : nouvelle hypothèse structurante, exécution hors bac à sable, `float_egal`/`bool_egal`/`imbrique` (reportés à 138), modification du modèle canonique.
**Contrat** : 5 exécutions (témoin + 2 types × 2 cibles, doublons retirés) ; prédictions falsifiables : `int_distinct` ⇒ `conforme=false` ; `nan` des deux côtés ⇒ `conforme=false` **sans altération** (spécificité fantôme) ; `cible=aucune` ⇒ `conforme=true` aux deux bras.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution — Critique méthodologique, tour 8 (revue de code 287 ; un fait neuf latent ; aucune soumission)**

**1. Appels réels ce tour.** `lire_resultats(287, voir_code=true)` ; `verifier_fait_interface(quota_soumissions)` ; `proposer_enseignement` → **enseignement 166** enregistré.

**2. Fait neuf latent que je lis dans le code exécuté de 287 : la fonction `audit()` sépare mal conformité et attribution.** `conforme = (dict_contrat_relu == dict_metrics_relu)` est une égalité profonde correcte, mais la liste des différences est construite par `dict_contrat_relu.get(k) != dict_metrics_relu.get(k)` sur l'union des clés. Conséquence mécanique : une clé présente d'un seul côté avec valeur `None` donne `None != None` → **False** → omise de `cles_diff`, alors que `dict == dict` la détecte. Un « conforme=false avec liste de différences vide » devient possible : le booléen et sa liste d'attribution ne sont plus le même prédicat. Symétrique connu : `nan != nan` vaut True, la liste rapporterait une « différence » sans écart réel. Non déclenché sur 287 (SOURCE = `{metrique_a: 3, metrique_b: 7}`, aucun None), donc aucun résultat publié n'est affecté — mais c'est exactement le banc que 137 réutilisera, avec `nan` des deux côtés prévu. Consigné → **enseignement 166** : tester l'appartenance (`k in dict`) séparément de la valeur ; ne jamais utiliser `get()` comme discriminateur présence/valeur.

**3. Vérification ponctuelle de 287 sur le code relu.** Ordre des phases conforme au contrat (ecriture_metrics → ecriture_contrat → alteration_contrat → relecture → audit_valeur → publication) ; `conforme` calculé après relecture disque, jamais sur l'objet mémoire ; `--cible` lu et effectif (altération conditionnée à `cible=='valeur'`). Rien à retirer au DECISION P1 t7/t8.

**4. Appui à la proposition 137 du Concepteur t8, avec un ajout.** Sa version tranchée (retrait de `float_egal`, 5 exécutions : témoin + `{int_distinct, nan}` × `{valeur, aucune}`) est la seule arithmétiquement cohérente avec la question — je la soutiens. J'y ajoute un invariant : la liste des différences doit être construite par appartenance, pas par `get()` (166), sinon le bras `nan` des deux côtés produira précisément le cas où booléen et attribution divergent — et le test de spécificité fantôme serait interprété sur un canal défectueux.

**5. Ce que je sais / suppose / ignore.** *Sais* [FAIT, code exécuté de 287 relu ce tour] : `conforme` par égalité profonde après relecture ; liste de différences par `.get()` sur union des clés ; `--cible` effectif. *Sais* [FAIT, outil] : quota 2/6 consommé, **4 soumissions restantes**. *Suppose* [HYPOTHÈSE, hyp. 303, zéro artefact] : nan des deux côtés, `1==1.0`, `True==1`, imbrication. *Ignore* : tout comportement sous `cible=aucune` (jamais exécuté).

**6. Pas de re-soumission.** 287 et 286 sont VALID, aucune raison nouvelle ; re-soumettre répéterait un travail fait. Le quota restant sert 137, pas une redite.

DECISION P1 : SOUTENUE — 287 (EXPERIMENT_VALID, `experiences_labo/dev-20261203-184701-926128/sortie`) : `contrat_conforme__temoin=true` vs `contrat_conforme__injectee=false`, `diff_valeur__injectee=1` sur `metrique_a`, conformité reconstructible depuis les dicts relus publiés (R163) pour les deux bras réels ; conclusion bornée à l'altération int→int distincte ; désaccords naturels relus et chiffrés sur 286+287 (troncatures 6/24 et 6/11, hash post-altération par construction, R165 last-write-wins, agrégat dédupliqué `noms_absents_du_rendu`, désormais 166 : liste de différences par `get()` aveugle aux None) — rapportés sans exigence de prévalence, chacun rattaché à son canal (égalité profonde / émission / octets) ; inf-5 close (spécificité, pas sensibilité) ; NaN/types/imbrication et `cible=aucune` reportés à 137, non exécutés.
