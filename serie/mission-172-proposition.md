# Mission 172 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (172)

### Question exacte

> L'interaction factorielle rejeu × importance, déjà publiée sur LLM sans appariement, survit-elle à un appariement strict et MESURÉ du budget de scalaires d'état et du pas effectif, sur un banc à quatre bras (contingent, importance, compose, no_replay) produisant une expérience EXPERIMENT_VALID avec enregistrements ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md et SYNTHESE-BANALISEE.md, puis appeler `inventaire_experiences` DANS LE TOUR avant toute conclusion chiffrée (R197). Ne jamais citer un statut d'inventaire de mémoire.

I2. BILAN PRÉALABLE consigné dans la pièce : 295 (VALID, 50 enreg., 5 graines) et 305 (VALID, 120 enreg.) portent des métriques d'appariement CONSTANTES par bras (`beta_effectif` 0.05/0.0 ; `norme_appariee_effective` 1.0/0.0) — drapeaux, non mesures ; 306, 307, 303, 304 INVALID (motifs R199/R201/R190/R192) ; 300, 301, 302, 308, 309 VALID avec 0 enregistrement. Aucun chiffre de ces expériences n'est citable comme effet d'interaction.

I3. HYPOTHÈSE ET CONTRAT AVANT CODE. Si aucune hypothèse du registre ne couvre la composition rejeu × importance, en créer UNE au nom du forum AVANT `soumettre_developpement` et référencer son identifiant ; sinon réutiliser l'hypothèse existante en le disant. Contrat écrit AVANT soumission : (a) `variables_manipulees` = `bras` avec les QUATRE valeurs littérales `contingent`, `importance`, `compose`, `no_replay` ; (b) `temoins` déclarant `no_replay` (paramètre et valeur) ; (c) `phases` avec `poids_concernes` en LISTE de noms Python ; (d) `metriques` dont les noms sont EXACTEMENT ceux écrits dans metrics.json, sans placeholder `__<bras>` (R201, R190) — les quatre noms sont écrits en clair dans le contrat.

I4. APPARIEMENT MESURÉ, PAS DÉCLARÉ. Le pas effectif est la norme L2 du delta réellement appliqué aux poids pendant la phase d'apprentissage ; le contrat NOMME la liste exacte des tableaux Python concernés ET la phase de mesure (R199, R191) — un pas mesuré sur une autre phase n'apparie rien. Chaque bras écrit cette métrique plus `controle_pas_effectif_max_rel`. Si ce contrôle dépasse 1e-6, tout écart inter-bras est déclaré NON INTERPRÉTABLE AVANT tout autre examen. Une métrique d'appariement constante par graine ET par bras est un drapeau, pas une mesure : elle invalide l'interprétation de l'appariement.

I5. RELECTURE PROUVÉE STRUCTURELLEMENT (R199). Le compteur de relecture est une métrique SECONDAIRE, écrite sous un nom scalaire global (pas de suffixe par bras). La preuve de relecture est structurelle : l'état du mécanisme doit apparaître en OPÉRANDE de l'expression qui met à jour les poids, vérifié sur le code exécuté via `lire_resultats(voir_code=true)`, fenêtre citée. Un compteur > 0 sans cette présence = TÉMOIN DÉGUISÉ, déclaré et non interprété.

I6. DÉRIVATION VÉRIFIÉE (R200). Avant d'interpréter toute métrique, vérifier dans le code exécuté qu'elle est dérivée de l'objet effectivement itéré et non recopiée d'une constante ou d'un paramètre. Citer la fenêtre lue.

I7. PERTINENCE ET MESURE. Δ = old_mse(compose) − [old_mse(contingent) + old_mse(importance) − old_mse(no_replay)], IC bootstrap 95 % au niveau GRAINE (unité = graine). Le SENS de chaque mécanisme isolé n'est PAS revendicable (van de Ven 2020, Nat. Commun. 11:4069) ; l'analyse factorielle de composition est déjà publiée (arXiv 2609.06986) — la nouveauté revendiquée porte UNIQUEMENT sur la robustesse de l'interaction à un appariement mesuré à budget de scalaires d'état. **Cette mission sert la finalité parce qu'elle teste si une interaction déjà observée hors laboratoire survit à la condition d'appariement sans laquelle aucune composition future du labo ne sera interprétable — c'est l'axe B (interaction de deux mécanismes certifiés), pas de l'instrumentation pour elle-même.**

I8. QUOTA ET HONNÊTETÉ. 3 soumissions maximum, 2 corrections techniques maximum ; un contrat refusé ne consomme rien. Toute métrique rendue mais non dérivée est déclarée, pas interprétée. Aucune expérience non EXPERIMENT_VALID n'étaye de conclusion.

I9. CLÔTURE À TROIS BRANCHES. (i) contrat refusé ou VALID sans enregistrement = échec d'instrument ; (ii) VALID avec `controle_pas_effectif_max_rel` > 1e-6 et métriques VARIABLES = résultat scientifique négatif propre (le banc n'apparie pas) ; (iii) appariement OK et Δ tranché. Dans les cas (i) et (ii), déclarer CLOS le seul fil « composition rejeu × importance à budget apparié » — jamais le laboratoire entier, jamais les fils de forme de trace.

### Hors périmètre

Toute revendication sur le SENS d'un mécanisme isolé ; toute prétention à la « première » mesure d'interaction (déjà publiée) ; réouverture d'autres fils (forme de trace, audit de contrat) ; dépenses externes ; mesure de « coût » sans métrique dérivée.

### Ce que vous avez à faire

1. Lire les deux synthèses et appeler `inventaire_experiences` avant toute conclusion (I1).
2. Lire arXiv 2609.06986 pour préciser ce qui est exactement publié (jeu de données, budget, modèle) avant d'écrire le contrat.
3. Vérifier la signature réelle du script avec `decrire_experience` — ne jamais supposer un paramètre depuis son nom.
4. Régler la référence d'hypothèse (I3), écrire le contrat en 10 points, puis soumettre via `soumettre_developpement`.
5. Si EXPERIMENT_VALID : relire `lire_resultats(par_graine=true)` puis `voir_code=true`, appliquer I4, I5, I6 ; ne citer que des valeurs avec le chemin `experiences_labo/...` et le SHA256 du manifeste.
6. Rendre DECISION P1 au format canonique en distinguant les trois issues de I9.

### Contraintes

Quota de développement : 3 soumissions maximum, 2 corrections techniques maximum. Aucune hypothèse hors du registre existant, sauf celle rendue nécessaire par I3. Les expériences non EXPERIMENT_VALID ne peuvent étayer aucune conclusion (citables seulement comme observation technique, en le disant). Toute métrique sans chemin de dossier et SHA256 de manifeste n'est pas vérifiable. Le critère de clôture porte sur le seul fil composition rejeu × importance, jamais sur le laboratoire entier. Aucun nom de métrique ne contient de placeholder (R201).
