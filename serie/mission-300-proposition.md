# Mission 300 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (300)

### Question exacte

> Les artefacts réels de la référence v007 de memoire-test (états dans etat/v007/, jeux d'évaluation par tâche, granularité réelle de la matrice R) permettent-ils de reconstruire R hors runner, et sinon, que manque-t-il précisément ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_prototype('memoire-test')` (référence v007, registre append-only, protocole p002), `inventaire_experiences`, et `lire_archives` sur SYNTHESE-TECHNIQUE.md. Le segment 292-298 est déclaré DÉRIVE par la mission 299 : ne pas prolonger le fil « nouvelles candidates d'éviction/écriture », ne re-soumettre aucune candidate v017-like, et ne PAS écrire de banc ni de nouveau protocole.

I2. ANTÉRIORITÉ ET ÉTUDE PRÉALABLE, AVANT TOUTE CONCLUSION. (1) Lire au moins une [SOURCE_LUE] et en résumer le contenu en une phrase : fiche f1797159020-f1ae4b (matrice R[i,j], ACC, BWT, FWT ; conditions (b)(c) — conserver les jeux d'évaluation par tâche, tâches évaluables séparément ; limite (c) — une moyenne masque la structure). (2) Verdict d'antériorité écrit : la MÉTHODE « matrice R par étape » est DÉJÀ ÉTABLIE (GEM NeurIPS 2017 ; pyCLAD v0.2.0 ; srvCodes continual-learning-benchmark MIT — trois [CLAIM_SUPPORTE]) ; est OUVERTE son APPLICATION à notre artefact (limite (d) de f1797165746-8561cb). (3) Ne PAS tester « écriture par gradient vs forward-only » : établi (GradMem) — v017 non reproposable. (4) Le contraste « R vs delta scalaire » n'est PAS une question expérimentale : une moyenne perd l'information par construction. La question ouverte est diagnostique (quelle perte, à quelle étape), pas comparative. (5) La fiche f1797158888-650071 (rejeu) ne peut pas être invoquée comme appui de la question testée (limite (h) : aucune comparaison à budget de réglage égal).

I3. CONTRÔLE D'ACCESSIBILITÉ EXÉCUTÉ ET PUBLIÉ D'ABORD — C'EST LE CŒUR DE LA MISSION. Publier, avec les retours d'outil à l'appui et sans les supposer : (a) le contenu réel de `etat/v007/` — nombre de fichiers, noms, et si possible les clés de chaque état ; (b) la liste des jeux d'évaluation conservés par tâche (existent-ils ? combien d'exemples par tâche ?) ; (c) la GRANULARITÉ RÉELLE de R selon le runner : combien de lignes, une par tâche ou une par pas d'apprentissage. Point de vigilance documenté : la référence affiche « étapes : 5 » alors que `n_taches × pas_par_tache = 15` — ne PAS présumer laquelle s'applique ; la publier. Aucune conclusion ne peut s'appuyer sur une forme de R postulée.

I4. VERDICT DANS TROIS ISSUES FERMÉES, ÉCRITES D'AVANCE. (a) Au moins une ligne de R par tâche antérieure ET jeux d'évaluation présents ⇒ la mission PUBLIE R pour v007 (par graine, dénominateurs exacts) et le fil est CLOS par ce fait. (b) Un seul état (final) par version ⇒ R n'a qu'une ligne : la mission documente précisément ce manque et CLÔT le fil par négatif propre. (c) Jeux d'évaluation par tâche absents ⇒ même clôture, en citant la condition (b) de f1797159020-f1ae4b comme manque précis. Dans (b) et (c), la mission RECOMMANDE — sans l'exécuter — la modification du runner nécessaire à une mission 301. Un négatif propre est un résultat ; ne pas le prolonger.

I5. NE FINANCER NI BANC, NI PROTOCOLE, NI CANDIDATE. Un banc d'oubli sans rejeu exigerait un protocole p003 qui vit dans le RUNNER (`lire_prototype` : protocole JSON versionné, `hash_runner d9a3dc34c264f576`) et le ré-entraînement de versions sous p003 : c'est du développement de runner, hors du périmètre d'une mission de diagnostic et contraire au quota 0. Si I4(b)/(c) conclut que c'est nécessaire, la mission l'ÉCRIT comme recommandation, elle ne le fait pas.

I6. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. La mission est CLOSE dès qu'elle a publié l'inventaire I3 et rendu l'un des verdicts I4(a)/(b)/(c), avec preuve d'outil pour chaque affirmation. Elle n'est pas close par une nouvelle expérience, ni par une nouvelle version du prototype, ni par une nouvelle hypothèse.

I7. PERTINENCE (I5 de la mission) : cette mission sert la finalité parce qu'un agent apprenant durablement se prouve par ce qu'il retient, et que le laboratoire ne sait aujourd'hui ni si la perte de son prototype est mesurable ni ce qui manque pour la mesurer — elle transforme quatre missions d'instrumentation sans verdict en un fait vérifiable, préalable indispensable à toute mesure de compétence.

I8. FORMAT DES RÉSULTATS : toute affirmation de résultat s'écrit uniquement sous forme marquée — `##H<id>#CONFIRMEE#` / `##H<id>#REFUTEE#`, `##E<id>#VALID#` / `##E<id>#INVALID#`, `##V<id>#EVALUEE#` — le gate vérifie le fait au registre. Une affirmation non marquée n'est pas opposable. Ne jamais écrire un marqueur complet pour dire qu'on ne le pose pas. La présente mission ne teste aucune hypothèse : elle publie un inventaire et ne pose donc aucun marqueur d'hypothèse.

### Hors périmètre

Toute candidate du prototype (v018+), tout nouveau protocole (p003), tout banc d'oubli, toute promotion/restauration de version, toute expérience sur bancs historiques (329-344), dépenses externes, toute nouvelle hypothèse.

### Ce que vous avez à faire

1. Lire les sources vivantes (I1) et rendre le verdict d'antériorité écrit (I2).
2. Exécuter et PUBLIER le contrôle d'accessibilité I3 : contenu réel de `etat/v007/` (nombre de fichiers, noms, clés), jeux d'évaluation par tâche, granularité réelle de R — sans la présumer.
3. Rendre le verdict I4(a), (b) ou (c) avec preuve d'outil ; si (a), publier R par graine avec dénominateurs exacts ; sinon, publier l'inventaire précis de ce qui manque et la recommandation pour la mission 301.
4. Déclarer le fil CLOS selon I6, en clair et sourcé.
5. Pièce fermée + DECISION P1.

### Contraintes

Quota de développement : 0 (aucune soumission, aucun banc, aucune candidate, aucune hypothèse). Toute affirmation factuelle est accompagnée du retour d'outil ou du chemin d'artefact qui la soutient. Ne jamais présumer la forme de R : la publier. Citer la validité (`EXPERIMENT_VALID` / `EXPERIMENT_INVALID` / `EXECUTED_UNVALIDATED`) de toute expérience citée ; seul `EXPERIMENT_VALID` peut être cité comme fait scientifique.
