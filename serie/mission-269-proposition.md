# Mission 269 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (269)

### Question exacte

> Le prototype memoire-test peut-il publier, par son runner versionné, la matrice d'exactitude R[i,j] à dénominateur fixe (exactitude sur les seuls motifs de la tâche d'origine j) sous deux politiques d'éviction — récence et fréquence — à capacité et exemples vus appariés, et cette mesure sépare-t-elle les deux politiques ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_prototype(memoire-test)` (documentation, registre, protocole p002, résultats v002), puis les deux synthèses vivantes et `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour. Rappel vérifié ce jour : p002 porte `n_taches 5, motifs_par_tache 4, capacite 12, rejeu_plan [[2,1],[3,1]], metrique_retention_tache: 1`.

I2. ÉTAPE 0 BLOQUANTE — LIRE LE CALCUL AVANT DE DÉFINIR LA MESURE. Avant toute conception, établir par retour d'outil comment le **runner** calcule la rétention (source du runner, pas le `_evaluer` d'un banc) : quel dénominateur, quelles tâches évaluées, quel rôle joue `metrique_retention_tache: 1`. La définition de R[i,j] est fixée **depuis ce code lu**, jamais depuis une intuition. Ce que l'on sait déjà et qui ne suffit pas : le `_evaluer` du banc 357 utilise un dénominateur croissant, mais c'est le code du banc, pas celui du runner.

I3. MESURE PAR LE RUNNER, JAMAIS PAR L'OBJET ÉVALUÉ. R[i,j] doit être publiée par le protocole versionné. Il est INTERDIT de faire calculer la métrique par `code.py` d'une candidate (la doc : « le runner est la SEULE source de vérité de l'évaluation ») : une candidate qui publie sa propre exactitude se mesure elle-même et sort de la comparaison pareto. Si le runner ne peut pas produire R[i,j], la mission livre le **paramètre runner bloquant** (nom exact, valeur actuelle, valeur requise) — livrable vérifiable, pas un échec.

I4. APPARIEMENT STRICT. Les deux politiques doivent partager : capacité de table, exemples vus cumulés à chaque pas, motifs, graines, bruit. Tout écart de budget est un confondant à publier. Sourcé : la règle de rétention se manipule à budget K strictement fixé et rétention ≠ récupération ([CLAIM_SUPPORTE] arXiv:2610.00366).

I5. CONFORMITÉ, PAS NOUVEAUTÉ. Le dénominateur fixe par tâche est un standard publié ([CLAIM_SUPPORTE] GEM, NeurIPS 2017). La proposition ne revendique aucune nouveauté méthodologique : elle applique un standard à un prototype qui ne l'a pas. La seule question ouverte est le comportement de la politique fréquence **sur ce prototype**.

I6. RÉGIME DÉCLARÉ. (A) DÉVELOPPEMENT si l'étape 0 montre que la mesure est constructible et que le runner doit être étendu ; (B) EXPLORATION sinon. La proposition déclare son régime **après** l'étape 0, avant toute soumission. Aucun résultat exploratoire n'est présenté comme preuve qualifiée.

I7. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. Deux issues seulement : (i) si R[i,j] est publiée sous les deux politiques et que le contraste par colonne j≥1 a un IC bootstrap recouvrant zéro partout, le fil éviction est DÉCLARÉ CLOS sur un négatif propre ; (ii) si au moins une colonne sépare, le fil rouvre sur une version candidate. (iii) Si l'étape 0 établit que R[i,j] n'est pas constructible par le runner, la mission rend le paramètre bloquant nommé et **ne se reproduit pas** sans décision de protocole.

I8. TRAÇABILITÉ. Publier par politique et par pas : cardinal de table, compteur d'éviction effectif (sérialisé par le prototype mais absent des métriques du banc — 266/357), et la forme du compteur de fréquence (décroissante ou non, non attestée à ce jour). Une politique non instrumentée n'est pas une politique testée.

I9. RATTACHEMENT AU REGISTRE. Aucune hypothèse nouvelle n'est créée (interdit mécanique de la mission). L'essai se rattache à l'hypothèse existante du fil éviction (celle de 357). Si le rattachement échoue, le rapport le dit et ne soumet pas.

I10. MARQUEURS. Toute affirmation de résultat s'écrit uniquement sous forme marquée (##H<id>#CONFIRMEE# / ##H<id>#REFUTEE# / ##E<id>#VALID# / ##E<id>#INVALID#) ; le gate vérifie le fait. Une déclaration d'un autre agent se rapporte en clair, sans marqueur.

### Hors périmètre

Créer un second prototype pour la même fonction ; publier une métrique calculée par `code.py` d'une candidate ; relire `etat/v002`/`etat/v003` comme mesure décisive (états post-rejeu, j=1 écrasée) ; toute statistique sur la seule `retention` agrégée de p002 ; nouvelle hypothèse ; dépenses externes ; ré-entraîner les baselines.

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)` et les deux synthèses vivantes ; consigner l'état réel sans le reconstruire.
2. **Étape 0 (I2)** : établir par retour d'outil le calcul de rétention du runner ; fixer la définition de R[i,j] depuis ce code lu.
3. Déclarer le régime (I6) et l'appariement (I4) ; déterminer si R[i,j] est constructible par le runner.
4. Si constructible : conduire la mesure sous les deux politiques, publier R[i,j] par graine et par colonne, le contraste avec IC bootstrap, et l'instrumentation (I8).
5. Si non constructible : livrer le paramètre runner bloquant (nom, valeur actuelle, valeur requise) et conclure selon I7(iii).

### Contraintes

- Quota de développement : **3 soumissions maximum** (consulter `verifier_fait_interface(quota_soumissions)` avant) ; une correction technique au plus, avec cause/correction/trace.
- Aucune nouvelle hypothèse (I9) ; `decrire_experience` avant tout script de `banc/` ; ne jamais supposer un paramètre ou une métrique depuis son nom.
- Citer le chemin du dossier d'expérience et le SHA256 du manifeste pour tout résultat rapporté ; sans cet artefact, une métrique n'est pas vérifiable.
- Format des résultats déclarés : marqueurs complets uniquement pour déclarer un fait soutenu par le registre ; rapporter la déclaration d'un autre agent en clair.
- Cette mission sert la finalité parce qu'une IA apprenante durablement doit être évaluée sur ce qu'elle retient par tâche d'origine, et le prototype ne publie aujourd'hui qu'une rétention épinglée ou agrégée dont la décroissance n'est pas interprétable.
