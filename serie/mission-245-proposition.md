# Mission 245 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (245)

### Question exacte

> Le prototype memoire-test, appelé par l'interface canonique depuis un banc (régime B, exploration), produit-il une mesure fonctionnelle réelle par position de tâche, ou le canal d'évaluation est-il lui-même défaillant ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire d'abord `lire_prototype("memoire-test")` (référence courante, versions, protocole p001) et `inventaire_experiences` (345, 346, 347 sont EXPERIMENT_INVALID — aucune ne peut étayer un résultat). Ne pas ré-établir l'état depuis zéro.

I2. CANAL HONNÊTE. Le runner p001 est la seule source de vérité et un banc de `soumettre_developpement` ne l'appelle pas : il importe le code du prototype et génère ses propres données. Toute métrique calculée par le banc est nommée distinctement de la métrique du protocole (jamais `generalisation`, `acquisition`, `retention` nus). Aucune métrique non mesurable dans le canal (joint, identité de motifs du runner, origine de données du plafond) n'est déclarée au contrat.

I3. VERROU NOMINAL. Les noms de métriques sont énumérés UN PAR UN au contrat, en clair, sans gabarit `<k>`, `<m>` ni barre oblique. Le script publie une fois, hors enregistrement : `banc_appel_effectif`, `n_fonctions_canoniques_trouvees`, `parametres_lus` (liste des `args.*` réellement consommés), `canal_defaillant`, `source_cout`. Par enregistrement : `graine_attestee` et les métriques de I4. RÈGLE DE PRÉSENCE (jamais d'égalité d'ensembles — `_labo` ajoute ses propres clés) : les métriques de I4 **plus** `graine_attestee` sont présentes **au moins** dans chaque enregistrement ; toute clé **déclarée en `metriques` du contrat** et absente des artefacts rend l'expérience INVALIDE. La sur-inclusion est permise, l'omission est sanctionnée.

I4. MOMENTS, NOMS LITTÉRAUX ET PROVENANCE DE `cout`. Noms énumérés : `acquisition_pos1`, `acquisition_pos2`, `acquisition_pos3`, `retention_pos1`, `retention_pos2`, `precision_test_bruit2_pos1`, `precision_test_bruit2_pos2`, `precision_test_bruit2_pos3`, `precision_test_bruit4_pos1`, `precision_test_bruit4_pos2`, `precision_test_bruit4_pos3`, `cout`. `acquisition_pos1/2/3` est mesurée immédiatement après l'apprentissage de la tâche correspondante. `retention_pos1/2` et les six `precision_test_*` sont mesurées dans la passe finale, après la dernière tâche. Le bruit de test est appliqué au moment de `repondre()`, jamais à la constitution des exemples d'apprentissage. `cout` est publié dans la passe finale et sa provenance est déclarée dans `source_cout` : soit « lue via `etat_vers` », soit « recomptée par le banc en comptant les exemples passés à `apprendre` ». Un `cout` sans provenance déclarée est un chiffre sans référent.

I5. GRAINE ACTIVE. `_labo.graine(g)` est appelé et `graine_attestee` est publié par enregistrement. Trois graines : 0, 1, 2.

I6. RÉGIME (B) EXPLORATION. Pas de contrat de qualification au sens du régime C, pas de statistique inférentielle (aucun IC, aucun p sur 3 graines), aucune conclusion de supériorité.

I7. ORDRE DE GRANDEUR DE `cout`. `cout` est un ENTIER d'exemples vus cumulés, jamais une précision ni une erreur ; une valeur hors de l'ordre de `n_taches × motifs_par_tache × pas_par_tache × (1 + rejeu)` est publiée mais signalée SUSPECTE, pas citée comme résultat.

I8. CLÔTURE ÉCRITE D'AVANCE, DEUX CAS SÉPARÉS. (i) `n_fonctions_canoniques_trouvees == 0`, ou exception / sortie de forme inattendue dans `repondre()` (`canal_defaillant = true`) ⇒ NON TESTÉE, fil clos, sans quatrième tentative. (ii) Si les deux bruits saturent tous deux à 1.0 sur 3/3 graines ⇒ résultat PUBLIÉ : « p001 trop facile, constat sur le banc de données », conforme à la limite déclarée du protocole ; ce n'est PAS un constat sur le prototype, et durcir le protocole est hors périmètre. (iii) Si les deux bruits sont indiscernables SANS saturation ⇒ constat sur le prototype, publié comme tel.

### Hors périmètre

Modifier le runner p001 ou le protocole versionné ; `soumettre_candidature` ; tout protocole joint ou plafond attribué à p001 ; toute conclusion de supériorité sur une baseline ; toute dépense externe.

### Ce que vous avez à faire

1. Lire `lire_prototype("memoire-test")` et `inventaire_experiences` : l'état réel, pas un souvenir.
2. Écrire un banc qui importe le code du prototype par l'interface canonique (`creer`, `apprendre`, `repondre`, `etat_vers`, `etat_depuis`) ; `importlib` interdit ; chercher le module et publier ce qui a été trouvé, sans rien présumer. NOTE MÉCANIQUE : le script produit par `soumettre_developpement` s'exécute UNE FOIS depuis son dossier `dev-*` et n'est JAMAIS ajouté à `banc/` — ne pas le chercher ensuite via `decrire_experience`, ce tour serait perdu.
3. Publier AVANT toute mesure `banc_appel_effectif`, `n_fonctions_canoniques_trouvees`, `parametres_lus`, `source_cout` (chaque argument argparse avec un `default`, exécution principale sans argument, boucle interne sur la grille ; `required=True` fait échouer avant la première attestation).
4. Pour chaque graine 0, 1, 2 : écrire `graine_attestee`, mesurer `acquisition_pos1`, puis `acquisition_pos2`, puis `acquisition_pos3` aux moments de I4, puis la passe finale publiant `retention_pos1`, `retention_pos2`, les six `precision_test_*` et `cout`.
5. Déclarer le moment de chaque métrique via `_labo.phase(...)` et appliquer le bruit de test à `repondre()`.
6. Conclure en régime B : ce qui est observé, ce qui sature, ce qui reste ouvert ; appliquer I8 cas (i)/(ii)/(iii) et dire si le fil se clôt.

### Contraintes

Quota de développement : une soumission maximum. Aucune nouvelle hypothèse (rattachement à une hypothèse existante du registre). Contrat en 10 points obligatoire avant `soumettre_developpement`, avec les noms de métriques énumérés en clair et les quatre champs `criteres_*` sous forme de LISTES de chaînes (confirmé ce jour par `verifier_fait_interface("schema_contrat")`). Les résultats se déclarent uniquement sous forme marquée (`##E<id>#VALID#` / `##E<id>#INVALID#`) ; une affirmation non marquée n'est pas opposable. Une valeur d'ordre de grandeur surprenant est signalée suspecte, pas citée comme résultat.
