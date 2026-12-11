# Mission 234 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (234)

### Question exacte

> Le laboratoire peut-il geler un protocole p002 du prototype memoire-test qui rende la compétence attribuable à l'apprentissage propre (moment de mesure déclaré et justifié, métrique de transfert, coût requalifié), et documenter par retour d'outil ce que p001 ne mesurait pas ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_prototype("memoire-test")` (protocole p001, PROTOTYPE.md, registre append-only — aujourd'hui vide, référence courante aucune) et `lire_archives` sur SYNTHESE-TECHNIQUE.md (ch. 12 : 0 composition tranchée sur 94 EXPERIMENT_VALID ; ch. 13 : p001 est l'objet qualifié, `retention` est une mesure absolue). Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. NOVELTY-CHECK AU SERVICE DE LA FINALITÉ. Le protocole p002 est un protocole **documenté**, pas une invention : la littérature établit déjà la règle de promotion Pareto bi-critère, la séparation absolu/gain (stateful − stateless), la pré-inscription avant holdout, et — source lue en 233 — le fait que le moment de mesure est une variable de protocole qui change le résultat (De Lange et al., arXiv:2205.13452). Utiliser ces acquis est RECEVABLE : ce qui reste ouvert et nôtre est de savoir si les quatre noms de p001 mesurent ce qu'ils déclarent. Ne citer comme preuve que des sources [SOURCE_LUE] ou [CLAIM_SUPPORTE] ; la piste arXiv 2607.07847 reste [URL_OK] non lue et ne peut PAS étayer une affirmation.

I3. DISTINGUER LES NIVEAUX DE PREUVE DANS TOUT LE LIVRABLE. Chaque affirmation est étiquetée : FAIT de protocole (lisible dans p001), HYPOTHÈSE sur le runner (non lu), ou piste non lue. Le défaut de mesure est établi **au niveau du protocole** (aucun delta, aucun champ de moment, `cout` = compteur) ; il n'est **pas** établi au niveau du runner. Ne jamais écrire que `eval/runner.py` fait ou ne fait pas quelque chose sans retour d'outil.

I4. LE LIVRABLE EST UN TEXTE GELÉ, SATISFIABLE À QUOTA 0. La clôture de la mission 234 est : p002 **gelé** (contenu complet, versionné) + lecture du runner documentée par retour d'outil. L'écart mesuré entre baselines (`kv_table` vs `rejeu` sous p001) est un **bonus conditionnel**, jamais une condition, avec clause de repli écrite : si aucun mode « baselines seules » n'existe, publier le retour d'outil qui l'établit et clore. Une réserve orale ne protège rien (R268) : seule la clause dans le texte protège.

I5. CONTENU OBLIGATOIRE DE p002 (chaque point est une clause du protocole, pas une préférence) : (a) moment exact de chaque métrique relativement aux phases, **choisi et justifié** entre mesure post-tâche et mesure par itération (le moment change le résultat, De Lange 2022 ; défaut déjà exécuté au labo : ch. 6, exp. 335, `retention_pos3` = 0 sur 32/32 avec un seul appel de mesure) ; (b) au moins une métrique de **transfert/gain** (stateful − stateless ou BWT), faute de quoi la finalité est inatteignable par construction ; (c) `cout` requalifié explicitement — compteur d'exemples présentés OU travail de gradient effectif, avec le nom qui dit lequel (R276) ; (d) `generalisation` requalifié : soit « robustesse au bruit sur graine de test distincte » (nom honnête pour un second tirage du même bruit), soit une vraie distribution nouvelle — trancher, ne pas garder un nom qui survend ; (e) témoin d'identification **par graine sur les colonnes de phase**, jamais un compteur interne (R277 ; exp. 344 : `n_pas_qui_modifient_W` = `n_pas_comptes` = 200 alors que le facteur était inerte) ; (f) dispersion attendue publiée **a posteriori** comme diagnostic, jamais comme pré-enregistrement inventé (R274).

I6. CE QUE LA 234 N'EST PAS. Ce n'est pas produire v001 sur p001 (référence saturée : PROTOTYPE.md, « plus proche voisin trivial sur motifs bien séparés »), ni durcir p001 (plomberie), ni affiner une composition P=17 (fil clos, ch. 12), ni créer un second prototype pour la même fonction. Elle écrit explicitement qu'elle retient `memoire-test` comme banc d'essai du cycle de vie ET du protocole de mesure, dont les clauses seront reprises par le protocole du premier vrai prototype (le registre est vide : aucun autre objet n'existe).

I7. ANTI-RÉPÉTITION. Ne pas resoumettre un code déjà exécuté avec succès : `soumettre_developpement` exécute une seule fois et n'installe rien dans `banc/`. Toute soumission doit porter un motif nouveau et documenté.

### Hors périmètre

Exécution d'expérience non déclarée dans le contrat, nouvelle hypothèse (interdiction mécanique en 233 ; en 234 elle doit être enregistrée par `proposer_hypothese` au nom du forum AVANT toute expérience), dépenses externes, création d'un second prototype pour la même fonction, durcissement des tâches de p001.

### Ce que vous avez à faire

1. Lire l'état vivant : `lire_prototype("memoire-test")` intégralement, `lire_archives` sur SYNTHESE-TECHNIQUE.md (ch. 12 et 13).
2. Établir, sans le supposer, ce que p001 mesure réellement : relever les quatre noms, l'absence de delta, l'absence de champ de moment, la nature de `cout`. Étiqueter chaque constat FAIT de protocole / HYPOTHÈSE de runner.
3. Tenter une mesure : déterminer par retour d'outil si les baselines peuvent être évaluées sans candidate. Si oui, publier l'écart `kv_table` vs `rejeu` sous p001 (par graine). Si non, publier le retour d'outil qui l'établit et passer à 4 — c'est la clause de repli, elle clôt aussi bien que la mesure.
4. Rédiger et **geler** p002 avec les six clauses de I5, chacune écrite comme clause vérifiable.
5. Publier le dossier d'expérience (`experiences_labo/...` et SHA256 du manifeste) si une mesure a eu lieu, avec sa validité (`EXPERIMENT_VALID` / `EXECUTED_UNVALIDATED`).

### Contraintes

Quota de développement : celui de la session 234 (remis à zéro à son départ, valeur inconnue à la désignation) — le livrable de clôture doit être atteignable même à quota 0 ; toute soumission consomme 1 quel que soit son sort ultérieur ; corrections techniques plafonnées à 2. Aucune nouvelle hypothèse sans `proposer_hypothese` préalable au nom du forum. Citer tout résultat avec le chemin du dossier d'expérience et le SHA256 du manifeste, et avec sa validité : `EXPERIMENT_VALID` seul est citable comme fait scientifique ; `EXECUTED_UNVALIDATED` ou `non_verifiee` ne sont citables que comme observation technique. Ne citer comme preuve aucune source non lue.
