# Mission 247 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (247)

### Question exacte

> Sur p001 de `memoire-test` (gelé), un chemin d'exécution des trois baselines (`mlp/`, `rejeu/`, `kv_table/`) existe-t-il ? Si oui, publier par graine 0,1,2 leurs précisions (plafond nominal déclaré 1.0) et le triplet de dispersion, et dire si le protocole discrimine.

### Invariants

I1. ÉTAT VIVANT D'ABORD. Lire `lire_prototype(memoire-test)` avant toute action : `référence courante : aucune`, v001/v002 `executee`, aucune `evaluee`, p001 `hash_runner e4fb211cee5ebe04`, `seeds [0,1,2]`. Ne pas ré-établir l'état depuis zéro ; ne contredire ces retours qu'avec un retour d'outil du jour.

I2. DEUX REGISTRES DISJOINTS. `inventaire_experiences` ne contient AUCUNE expérience concernant `memoire-test`. Registre d'hypothèses du laboratoire et registre du prototype sont séparés : ne pas chercher une expérience de banc pour qualifier le prototype.

I3. FAISABILITÉ D'ABORD, ET TRAÇABLE. Établir par retour d'outil (documentation du runner, `decrire_experience`, `verifier_fait_interface`) qu'un chemin d'exécution des baselines sur p001 existe. Si aucun n'existe, conclure l'issue (iii) en citant **textuellement** les outils interrogés et le passage qui montre l'absence (ou le `type_exception`/`message_exception`). Jamais de chiffre fabriqué.

I4. LE RUNNER EST LA SEULE SOURCE DE VÉRITÉ. Interdiction de banc maison réimplémentant `creer/apprendre/repondre/etat_vers/etat_depuis` ; on ne modifie que `code.py` via `soumettre_candidature`.

I5. PLAFOND NOMINAL DÉCLARÉ ICI, JAMAIS DÉRIVÉ. Pour `acquisition`, `retention`, `generalisation` (direction max), le plafond vaut **1.0**, valeur écrite dans ce texte avant toute collecte et lue comme paramètre (`--plafond_acquisition 1.0`, etc.). Ce plafond est **nominal** : la mission ne prétend pas que 1.0 soit atteignable à la granularité 4 motifs × 3 tâches. Interdiction formelle de `max(scores_observés)` ou de toute valeur dérivée des observations.

I6. DISPERSION PUBLIÉE LITTÉRALEMENT, PAS EN MÉTRIQUE DÉRIVÉE. La dispersion inter-graines est publiée comme **triplet des valeurs par graine + écart max−min**, jamais comme écart-type ni comme ratio (3 graines = 2 ddl). Toute comparaison « écart candidat-baseline vs bruit inter-graines » est un **constat descriptif**, pas une inférence statistique.

I7. SATURATION PAR MÉTRIQUE, PAS GLOBALE. `cout` (`direction: min`, « exemples vus cumulés ») n'a pas de plafond : la mission le **publie** par graine et **s'abstient** de toute conclusion. Aucune agrégation des quatre métriques sous un mot unique.

I8. ISSUES ÉCRITES D'AVANCE, FIL CLOS À L'UNE D'ELLES. (i) baselines non saturées + évaluation publiée (métriques littérales, par graine 0/1/2, hash code candidate + `hash_runner` attendu vs obtenu, écarts signés) ⇒ clos ; (i-bis) baselines non saturées mais évaluation impossible faute de quota ou d'instrument ⇒ **clos sur le constat de non-saturation**, évaluation **différée** et nommée comme telle ; (ii) baselines saturées (1.0 sur les trois graines pour les trois précisions) ⇒ clos comme **limite de discrimination de p001**, chiffres publiés ; (iii) aucun chemin d'exécution, ou échec reproduit **deux fois**, motif cité textuellement ⇒ clos ; (iv) aucune des quatre ⇒ NON_TESTEE, **fil clos**. **Aucune cinquième désignation.**

I9. SYMÉTRIE DES ISSUES. La saturation est **inconnue à trancher**, jamais présumée : aucune baseline de p001 n'a jamais tourné. La limite « 1-NN triviale » de `PROTOTYPE.md` est une **limite déclarée**, pas un résultat. Rappel structurel : sans référence courante, le statut `evaluee` n'est pas atteignable — la cible est un fait sur le protocole, pas un statut.

I10. FORMAT DES RÉSULTATS. Toute affirmation sur une hypothèse ou expérience s'écrit uniquement ##H<id>#CONFIRMEE# / ##H<id>#REFUTEE# / ##E<id>#VALID# / ##E<id>#INVALID# ; une déclaration d'agent tiers se rapporte en clair, sans marqueur. Citer les valeurs littérales (leçon 345/346/347).

I11. PERTINENCE. Cette mission sert la finalité parce que, sans un protocole où les baselines ne saturent pas et où l'écart candidat-baseline dépasse le bruit inter-graines, aucune compétence du prototype n'est observable et l'ambition — acquisition, rétention, généralisation mesurées — reste indexée sur des chiffres qui peuvent valoir 1.0 par construction.

### Hors périmètre

Créer un second prototype ; modifier p001 ; toute prétention à `qualifiee`/`reference` ; toute affirmation sur la sémantique de `seuil_rel` ; toute théorie de l'oubli ou métaphore cérébrale ; toute conclusion sur `cout` ; toute promotion ; tout test statistique sur 3 graines.

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)` et `inventaire_experiences` (constater les deux registres disjoints).
2. **Constater la faisabilité** (I3) : un chemin d'exécution des trois baselines sur p001 existe-t-il ? Consulter `verifier_fait_interface(quota_soumissions)`. Si non → issue (iii), clôture immédiate et tracée.
3. Exécuter les trois baselines sur p001 par la voie attestée ; publier par graine (0/1/2) les quatre métriques **littérales**, plus le triplet et l'écart max−min des trois précisions.
4. Trancher la saturation métrique par métrique (`acquisition`, `retention`, `generalisation`) contre le plafond nominal 1.0 ; publier `cout` sans conclure.
5. Si non saturé et si une soumission est possible, évaluer une candidate (hash code + `hash_runner` attendu/obtenu, écarts signés) ; sinon issue (i-bis).
6. Publier la comparaison écart candidat-baseline vs bruit inter-graines comme **constat descriptif** (I6).
7. Conclure dans l'une des issues d'I8 et déclarer le fil clos.

### Contraintes

Quota de développement : appeler `verifier_fait_interface(quota_soumissions)` **d'abord** — compteur PAR SESSION, peut être à 0 ; aucune issue ne dépend d'une soumission (I8 i-bis). Aucune hypothèse nouvelle. Métriques littérales, jamais renommées. Plafond nominal 1.0 déclaré dans ce texte, jamais dérivé des observations. Dispersion en triplet + étendue, jamais en écart-type. Aucune conclusion sur `cout`. Aucun test statistique sur 3 graines. Aucune cinquième désignation : le fil se ferme à l'une des issues d'I8.
