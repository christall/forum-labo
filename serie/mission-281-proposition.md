# Mission 281 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (281)

### Question exacte

> Une candidate de memoire-test dont le rappel est la règle de Hopfield moderne (ξ_new = X·softmax(β·Xᵀ·ξ)) domine-t-elle v007 en essais appariés par graine, et le rappel doux est-il réellement exercé (β et entropie d'attention publiés) ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, `lire_prototype('memoire-test')` et `inventaire_experiences` avant toute décision. Référence v007 : `final` acq 1.0, gen 1.0, retention 0.7917, retention_tache_suivie 0.875, cout 84.0 ; **pente intra-version v007 : retention −0.5000, retention_tache_suivie −0.5000**. Ne contredire ces lectures qu'avec un retour d'outil du jour.

I2. NOVELTY-CHECK, SOURCÉ SUR L'ARTICLE, PAS SUR UN DÉPÔT. Mécanisme appuyé par `[CLAIM_SUPPORTE]` sur le texte de Ramsauer et al. (ICLR 2021), section A.1.3, équation (28) : `ξ_new = X·softmax(β·Xᵀ·ξ)`, l'état restant dans le simplexe des motifs stockés. La **licence** de `ml-jku/hopfield-layers` n'est pas établie (recherches du jour : README, blog, `setup.py` v1.0.2 — aucun fichier LICENSE ; seuls les dépôts frères `hopular`, `hopfield-boosting`, `Hopfields.jl` sont documentés MIT) : **le dépôt n'est donc pas utilisé** et la candidate RÉ-IMPLÉMENTE l'équation publiée, sans dépendance externe. La source ne prédit pas le résultat sous p002 : le novelty-check porte sur les conditions, pas sur le sens de l'effet.

I3. RÉGIME DÉCLARÉ : **(B) EXPLORATION**. Comparaison v008 vs v007 par le runner, sans contrat de qualification en 10 points. Le verdict est « compétence observée / non observée » — **jamais une preuve** ; aucun chiffre non qualifié n'est présenté comme fait scientifique.

I4. DÉCISION P1 sur sa propre ligne, au format exact « DECISION P1 : <un seul de SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT> — justification ».

I5. PERTINENCE. Cette mission sert la finalité parce qu'elle substitue à une mémoire externe discrète plafonnée (table 1-NN, capacité 12) un rappel par superposition différentiable, et parce qu'elle attaque le défaut le plus proche de l'ambition — la pente intra-version NÉGATIVE de v007 (la référence oublie au fil des étapes). Anti-brique-isolée : aucune politique d'éviction n'est recevable. Anti-re-mesurage : la cible n'est pas « dépasser 0.875 » (déjà atteint par v003/v005/v006 au prix de l'acquisition) mais **dominer v007** ; aucune re-mesure hors runner (358/359 INVALID) n'est recevable.

I6. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE, AVEC LE SORT DE L'ÉCHEC. Close dès que la candidate est évaluée par le runner et les métriques publiées par graine, ou dès qu'elle échoue à l'exécution (motif consigné). **Toute non-domination, ET tout échec du contrôle de non-dégénérescence, est un résultat négatif propre qui CLÔT le fil Hopfield : aucune version v009 sur les mêmes graines, aucun affinage.** Sont clos par avance : le fil éviction (v007 référence, vérification opérateur 12/12), le fil instrumentation `rts_denominateur` (275/279), le fil `retention_t1_fixe` hors runner.

### Hors périmètre

Toute politique d'éviction isolée ; toute re-mesure du contraste hors runner ; toute nouvelle hypothèse ; l'exécution d'expériences (la mission soumet une candidature et lit son évaluation) ; les dépenses externes ; toute modification de `eval/runner.py` ou du protocole p002 ; l'installation de `ml-jku/hopfield-layers`.

### Ce que vous avez à faire

1. Reprendre l'état : `lire_prototype('memoire-test')`, synthèses ch.8. **Lire p002 comme source des constantes, jamais PROTOTYPE.md** (écart doc↔protocole constaté : « 16 bits, 3 tâches » vs `dim=32`, `n_taches=5`).
2. Ré-implémenter dans `code.py` la règle lue : motifs stockés `X` (écriture hebbienne additive, capacité 12), rappel `ξ_new = X·softmax(β·Xᵀ·ξ)` à partir de l'entrée bruitée, sans dépendance externe.
3. **Trancher et écrire QUATRE valeurs avant de soumettre** : (i) β, valeur fixée et justifiée (β libre = hyperparamètre, comparaison non attribuable) ; (ii) **capacité conservée à 12** (sinon deux variables changent, R292) ; (iii) **la décision de sortie** — la règle (28) rend un point du simplexe, donc un vecteur réel, alors que le prototype répond sur des motifs binaires : écrire explicitement la binarisation retenue (seuil par composante, composante majoritaire ou argmax sur les motifs), faute de quoi le gain peut venir de la binarisation et non du rappel ; (iv) le nombre d'itérations de rappel.
4. `soumettre_candidature` sur `memoire-test` : interface `creer/apprendre/repondre/etat_vers/etat_depuis` conservée ; `etat_vers` rend un dict `{str: ndarray}` avec round-trip `etat_depuis` obligatoire.
5. **Publier β, l'entropie moyenne des poids d'attention et le champ d'apprentissage intra-version** (delta première→dernière étape) en plus de `final`. Ce sont les contrôles de non-dégénérescence : β→∞ (1-NN) ou β→0 (mélange uniforme) signifient « mécanisme non exercé », pas « domination non observée ».
6. Lire le résultat **par graine** (`lire_resultats`, `par_graine=true`) et comparer **en essais appariés par graine** : delta intra-graine sur les 24 essais, signe du delta par graine. Un seuil « +0.02 » n'est pas résoluble (grain 1/24 ≈ 0.042, le double). Citer le dossier `experiences_labo/...` et le SHA256 du manifeste ; si les métriques sortent en listes, ni `calculer` ni `lire_resultats` agrégé ne les restituent (R298) — le dire, ne pas conclure à une absence.
7. Distinguer théorie, mécanisme et métaphore : l'équivalence Hopfield↔attention est un énoncé mathématique publié, `ξ = X·softmax(β·Xᵀ·ξ)` un mécanisme ; l'assimilation à la mémoire humaine n'est **pas** un appui et n'entre dans aucun argument.

### Contraintes

Quota de développement : **1 candidature** (`soumettre_candidature`), **0 expérience**, **0 nouvelle hypothèse** — vérifier le quota réel via `verifier_fait_interface(quota_soumissions)` avant de soumettre. Toute affirmation de résultat s'écrit UNIQUEMENT sous forme marquée (`##V<id>#EVALUEE#`, `##H<id>#…`, `##E<id>#…`) ; une métrique sans dossier d'expérience et SHA256 du manifeste n'est pas vérifiable. Ne pas écrire la forme exacte d'une décision d'arrêt de session. Ne pas présenter un résultat de régime B comme une preuve.
