# Mission 263 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (263)

### Question exacte

> Sous p002 (capacité 12), les clés distinctes écrites avant la première ré-écriture franchissent-elles la table ? Si non, quel p003 versionné le fait, et une éviction hybride réduit-elle alors le BWT intra-run (convention déclarée) de memoire-test vs v002 ?

(256 caractères, comptés par outil `calculer` — borne 400, marge 144.)

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_prototype(memoire-test)` et `lire_archives(SYNTHESE-BANALISEE.md)` avant toute décision ; ne pas ré-établir l'état depuis zéro.

I2. NOVELTY-CHECK SOURCÉ. Sources lues : (a) §4.5 de « An Appraisal of Incremental Learning Methods » ⇒ le BWT se calcule sur la matrice `R_i,j` (performance sur `t_j` après apprentissage de `t_i`) : **par tâche et par étape**, jamais un delta d'agrégat ; (b) arXiv:2611.04309 ⇒ la **convention de signe** du BWT varie et doit être déclarée ; (c) « Recency Is Near-Optimal for LLM Prefix Caches » ⇒ sous pression de capacité la récence est proche de l'optimum ⇒ l'éviction par fréquence seule n'est pas soutenue, l'hybride est une **hypothèse interne** ; (d) définition du transfert arrière ⇒ le **sens** de l'effet est tranché, seule la **pression de sélection** reste ouverte.

I3. ÉCHELON 0 AVANT TOUTE CANDIDATE, DÉPENDANCE CONDITIONNELLE DÉCLARÉE. Sous p002 **inchangé**, publier la trace : nombre de **clés distinctes** avant la première ré-écriture, `n_evictions` par étape, réutilisation des clés entre tâches. Aucun paramètre p003 n'est fixé avant ce retour. **Le volet « p003 + candidate » (étapes 3-5) n'est exécuté que si l'échelon 0 rend « non »** ; s'il rend « oui », la mission publie la trace comme acquis et rend **NON_TESTEE sur le volet éviction** sans consommer de candidate. Si les champs ne remontent pas ⇒ NON_TESTEE sur toute la mission.

I4. p003 APRÈS L'ÉCHELON 0, PAR L'OPÉRATEUR. p003 est un fichier de protocole du runner : son écriture relève de l'opérateur. La mission publie le **calcul** qui justifie le paramètre et **constate** le hash publié ; si p003 n'est pas disponible, NON_TESTEE, sans bricolage de `os.environ`.

I5. UNE SEULE COMPÉTENCE ET GARDE-FOU D'USAGE. Le BWT intra-run, convention fixée (`BWT = perf_finale − perf_à_la_fin_de_son_apprentissage`, négatif = oubli ; « réduire » = rendre moins négatif), publié en **matrice par tâche et par étape**, **recalculée depuis les niveaux par étape** — jamais par soustraction de deltas publiés (la convention des deltas du runner n'est pas établie : un delta de −1.0000 sur une métrique bornée [0,1] est dégénéré en relatif et implique 1.75 en absolu). Si un niveau manque, publier le manque, ne pas le reconstruire.

I6. CRITÈRES DE VALIDITÉ, PAS OBJECTIFS. (a) état après `apprendre` ≠ état vierge, sinon *non observable* ; (b) niveaux de précision hors [0,1] = artefact ; (c) `n_evictions` incrémenté dans la boucle d'écriture et lu **après** l'appel, phase `entrainement`, jamais pareto ; `BWT` calculé **après** la phase d'apprentissage de l'étape — mesure prise avant la phase qu'elle qualifie = **INVALIDE** ; (d) aucun critère de plafonnement sur `retention_tache_suivie` (niveau 0.75 + delta 0.3333 > 1 : échelles non identifiées).

I7. MONO-FACTEUR CONTRÔLÉ. La candidate est **diffée** contre `historique/v002/code.py` : une seule zone modifiée (score d'éviction). Toute autre différence ⇒ **non interprétable**, même si la rétention s'améliore.

I8. ANTI-ENTONNOIR ET CLÔTURE. Le fil « politique d'éviction sous p002 inchangé » est **clos** (257, 259, 261). Critères écrits d'avance : (i) si les clés distinctes ne croissent pas avec les tâches, fil clos **NON TESTABLE par construction du nommage des clés** ; (ii) si `n_evictions` reste 0 sous p003 aux étapes où la prédiction le requiert, fil clos **NON TESTABLE sur ce prototype** ; (iii) pas d'affinage supplémentaire dans les deux cas.

### Hors périmètre

Nouvelle hypothèse (interdiction mécanique), dépenses externes, modification de p002 en place, second prototype pour la même fonction, comparaison de plusieurs capacités dans la même mission, écriture de p003 par un agent, audit de la convention des deltas du runner (piste séparée).

### Ce que vous avez à faire

1. Lire le prototype et la synthèse ; reprendre l'état.
2. **Échelon 0 sous p002** : publier clés distinctes avant la ré-écriture, `n_evictions` par étape, réutilisation des clés. Si les champs ne remontent pas ⇒ NON_TESTEE. **Si les clés distinctes franchissent déjà la table, publier la trace et rendre NON_TESTEE sur le volet éviction — les étapes 3 à 5 ne sont pas exécutées.**
3. *[Seulement si l'échelon 0 rend « non »]* Publier le calcul du paramètre p003 qui franchit la table avant la ré-écriture, puis constater le hash de p003 publié par l'opérateur.
4. *[Même condition]* `soumettre_candidature` d'une v005 mono-facteur (score d'éviction hybride), diff contrôlé contre v002.
5. *[Même condition]* Publier la matrice BWT par tâche et par étape, recalculée depuis les niveaux, avec la convention de signe.
6. Rendre le verdict P1 au format imposé.

### Contraintes

Quota de développement : 3 soumissions maximum ; `soumettre_candidature` consomme le même compteur. Toute affirmation de résultat sur une hypothèse ou une expérience s'écrit UNIQUEMENT sous forme marquée — `##H<id>#CONFIRMEE#` / `##H<id>#REFUTEE#`, `##E<id>#VALID#` / `##E<id>#INVALID#` — le gate rejette un marqueur sans preuve ; une affirmation non marquée n'est pas opposable. Régime B déclaré : aucun résultat exploratoire n'est présenté comme preuve qualifiée. Cette mission sert la finalité parce qu'elle mesure si le prototype apprend **durablement** au fil des étapes (BWT intra-run, matrice par tâche) sous une pression de sélection **réellement établie** — l'ambition de l'axe B ; et si la pression n'existe pas, elle le mesure au lieu de le supposer.
