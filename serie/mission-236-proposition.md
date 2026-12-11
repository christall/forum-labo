# Mission 236 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (236)

### Question exacte

> La première version fonctionnelle de `memoire-test`, sous p002 (moment déclaré, un seul axe de durcissement, 32 graines a priori), conserve-t-elle la rétention des tâches 1–2 tout en acquérant la tâche 3, et sa courbe intra-version progresse-t-elle entre étapes ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_prototype("memoire-test")` (référence courante : aucune ; registre append-only vide ; p001 sans phase ni champ de moment ; `seeds: [0,1,2]`) puis SYNTHESE-TECHNIQUE chapitre 12 (« p002 gelé — NON ATTEINT »). Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. GELER p002 PAR LA MATIÈRE, PAS PAR LA DÉCLARATION. Chaque clause du fichier p002 est adossée à un fait lu ou à une mesure produite dans la session. Une clause sans matière est déclarée « non arrêtée », jamais gelée (R268 : une réserve dans le rapport ne protège rien, seul le texte du contrat protège).

I3. TRIPLET (NOM, MOMENT, DÉPENDANCE ATTENDUE) ET CONTRÔLE DE NON-ÉGALITÉ. Pour chaque métrique décisive, le contrat déclare le moment (après quelle phase, sur quelles tâches) et la dépendance attendue au facteur manipulé. Si une métrique décisive est bit-identique entre bras, elle est DÉCLARÉE NON IDENTIFIANTE et ne porte aucune conclusion, ni dans un sens ni dans l'autre. Fait de référence : sur 344 (EXPERIMENT_VALID, `dev-20261209-095949-915430/sortie`), `mse_A_apres_A` = 0.030841 et `mse_C_pas1` = 41.377157 identiques entre `rejeu_apparie` et `sans_rejeu` graine 0, alors que `retention_A_apres_3` = 33.680822 vs 36.212129.

I4. PAS DE COURSE AU PLAFOND. `kv_table` est un TÉMOIN DE PLAFOND, pas un concurrent à battre : la décision porte sur `retention` ABSOLUE des positions 1–2 et sur la pente intra-version, jamais sur un classement relatif contre une table exacte par construction sur motifs bien séparés (PROTOTYPE.md, « limites connues »).

I5. UN SEUL AXE DE DURCISSEMENT. p002 durcit p001 sur le SEUL bruit de test (axe déjà présent dans `generalisation`) et conserve `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, pour que la comparaison v0↔v1 reste lisible (R279 : énumérer les facteurs et cocher ce que chaque bras déplace réellement).

I6. GRAINES FIXÉES A PRIORI. `seeds` = 32 graines fixées AVANT l'exécution, appariées entre bras ; la dispersion est publiée comme diagnostic a posteriori, jamais comme pré-enregistrement (R273/R274). Le passage de 3 à 32 graines est un changement de protocole déclaré, pas un ajustement sur dispersion observée.

I7. MÉTRIQUES D'ARTEFACT NOMMÉES. Chaque métrique décisive est nommée au contrat et effectivement écrite dans `metrics.json` ; un compteur interne n'est pas une mesure (R276). Le chemin du dossier d'expérience et le SHA256 du manifeste sont rapportés avec tout chiffre.

I8. PERTINENCE. La proposition déclare en une phrase en quoi elle sert la finalité ; la progression s'apprécie par la courbe d'apprentissage intra-version et le verdict pareto de p001, jamais par le nombre d'expériences.

### Hors périmètre

Rouvrir KV×rejeu, rejeu×SI, masque, dose/collapse, granularité (fils clos) ; créer un second prototype pour la même fonction ; toute dépense externe ; toute hypothèse nouvelle (interdite mécaniquement).

### Ce que vous avez à faire

1. Lire `lire_prototype("memoire-test")` et confirmer par retour d'outil que le registre est vide.
2. Rédiger p002 en clauses datées : moment de chaque métrique, découpage écrit des tâches, définition formelle de `retention` (ABSOLUE, tranchée en 232), agrégation non linéaire, témoin d'identification sur positions 1–2 (jamais sur la position 3 — R277), axe unique de durcissement, 32 graines a priori, liste des métriques d'artefact nommées. Chaque clause porte sa source ou son fait ; celles sans matière sont marquées « non arrêtée ».
3. Soumettre UNE candidate (`soumettre_candidature`) : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis`.
4. Exécuter la comparaison appariée vs `kv_table` (témoin de plafond) et `mlp` sur les mêmes 32 graines ; appliquer AVANT toute conclusion le contrôle de non-égalité (I3).
5. Rendre le verdict pareto de p001 (acquisition / retention / generalisation / cout) et écrire la courbe d'apprentissage intra-version.
6. Consigner la dispersion comme diagnostic a posteriori et rapporter chemin de dossier + SHA256 du manifeste.

### Contraintes

Quota de développement : les soumissions consommées sont celles du quota de session (3 par défaut, consultable via `verifier_fait_interface(quota_soumissions)`) — aucune soumission sans contrat rempli, et le même compteur sert `soumettre_candidature` et `soumettre_developpement`. Aucune hypothèse nouvelle. Aucune expérience du cycle 235 n'est reprise comme preuve. Un chiffre sans chemin de dossier et SHA256 du manifeste n'est pas vérifiable et ne fonde aucune conclusion. 344 est citable uniquement comme fait lu de non-identifiance de deux métriques, jamais comme comparaison de bras. Aucune référence bibliographique n'est citée comme fait : les sources du novelty-check sont des pistes [URL_OK] non lues.
