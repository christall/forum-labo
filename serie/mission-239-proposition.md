# Mission 239 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> La candidate de `memoire-test` à table bornée (éviction LRU, `capacite` lue et attestée, contraste 4 vs ≥12 paires apparié par graine) produit-elle une entrée `evaluee` et une matrice par graine publiée, puis une rétention plus basse à capacité 4 qu'à capacité haute ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire d'abord `lire_prototype(memoire-test)` (registre : `v001 executee`, code `73354cbc42ed1d3c`, **référence courante : aucune** ; p001 : 4 métriques `acquisition`/`retention`/`generalisation`/`cout`, `dim 16`, `n_taches 3`, `motifs_par_tache 4`, `bruit_bits 2`, `pas_par_tache 3`, `seeds [0,1,2]`, `hash_runner e4fb211cee5ebe04`) puis `verifier_fait_interface(quota_soumissions)`. Ne pas ré-établir l'état depuis zéro.

I2. CANAL UNIQUE. Le runner est la SEULE source de vérité ; l'agent ne modifie que `code.py` via `soumettre_candidature` (interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis`). Aucune métrique ne peut être écrite par la candidate : ne pas tenter d'instrumenter le runner. Le quota est **par session** (0 en session de désignation ; cette mission dispose du sien).

I3. HYPOTHÈSE DE RATTACHEMENT. Enregistrer l'hypothèse de rattachement **425** avant toute candidature (identifiant à vérifier par outil ; si introuvable, en créer une et le dire).

I4. MODIFICATION SPÉCIFIÉE, CONTRASTÉE, APPARIÉE. La candidate modifie `code.py` : table de paires à capacité bornée + éviction LRU, paramètre `capacite` **réellement lu**. Deux valeurs : **4 paires** (une tâche) et **≥ 12 paires** (3 tâches × 4 motifs) — deux régimes, jamais deux points voisins (une petite capacité proche du total est interdite : régime où toutes les politiques d'éviction coïncident). Contraste **apparié par graine** (R278). Une seule valeur = expérience invalide.

I5. DÉFINITIONS SOURCÉES. `retention` = précision moyenne sur les tâches **antérieures**, **non définie à la tâche 1** (structure matricielle R(i,j), CLEAR NeurIPS 2021) : un nombre publié là est **conventionnel**, jamais une mesure d'érosion. `retention` mesure l'**accessibilité** après éviction ; l'oubli irréversible n'est **pas** testé par p001 (aucun test contrefactuel de restauration) — le verdict doit le déclarer. MDES calculé **après** exécution depuis la variance observée ; « puissance atteinte » est un terme interdit (CASRAI).

I6. VIVACITÉ DU FACTEUR (condition nécessaire avant tout verdict « inerte »). Trois attestations exigées : (i) `capacite` apparaît comme argument **lu et utilisé** dans le code réellement exécuté (`lire_resultats(voir_code=true)`) ; (ii) à `capacite`=4, le nombre de paires **distinctes restaurables** après la tâche 3 est **≤ 4**, vérifié via `etat_vers` et rapporté comme **fait de code**, jamais comme métrique de protocole ; (iii) auto-contrôle licite : la candidate lève une exception explicite si aucune éviction n'a lieu sur une graine. (ii) et (iii) ne sont pas redondants : (ii) constate l'état, (iii) constate que le chemin d'éviction a été exécuté. Sans I6 établi, « métriques identiques » = **NON TESTÉ**, jamais « inerte ».

I7. PLAUSIBILITÉ DES VALEURS. `cout` = exemples vus cumulés, direction **min** : une candidate qui ne consomme rien obtient 0 et « gagne ». Exiger `cout > 0`, **strictement croissant** avec les pas, et du même ordre de grandeur que `n_taches × motifs_par_tache × pas_par_tache` (≥ 36) ; toute valeur d'un ordre de grandeur aberrant est **signalée comme implausible** avant conclusion. `acquisition` non constante entre graines ; `retention` absente avant la tâche 2.

I8. CRITÈRE DE SOUTIEN, NON COMPARATIF. (i) entrée au statut `evaluee` ; (ii) matrice de performance par graine publiée ; (iii) I6 et I7 satisfaits ; (iv) `retention`(capacité 4) < `retention`(capacité ≥12) sur la même graine. **Le contraste (iv) n'est évaluable QUE sur les graines où (i)-(iii) sont satisfaits, et le nombre de graines effectivement comparables doit être publié** : un contraste calculé sur une graine unique ne vaut pas appariement et donne NON_CONCLUANTE. La comparaison aux baselines (`mlp`, `rejeu`, `kv_table` ≈ v0) est **rapportée, jamais décisionnelle** : aucun seuil pré-enregistré ne dit ce qui compte comme « au niveau ».

I9. CLÔTURE ÉCRITE D'AVANCE (anti-entonnoir). Trois missions sur ce sous-fil : celle-ci est la dernière. Le sous-fil « faire tourner le prototype » se déclare **clos** si : échec au runner (motif brut publié ⇒ NON_CONCLUANTE, sous-fil bloqué au niveau runner) ; ou matrice par graine absente ⇒ **fait sur le protocole** (p001 à résolution insuffisante), clos ; ou I6 établi et métriques identiques entre capacités ⇒ facteur inerte **en régime testé**, clos. Pas de quatrième affinage.

### Hors périmètre

Modification du runner ou du protocole p001 ; création d'un second prototype ; promotion de version ; dépenses externes ; nouvelle hypothèse hors rattachement 425 ; comparaison décisionnelle aux baselines ; prétendre mesurer l'oubli irréversible.

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)` et `verifier_fait_interface(quota_soumissions)`.
2. Enregistrer/confirmer l'hypothèse de rattachement 425.
3. Soumettre **une** candidate via `soumettre_candidature` : table bornée + éviction LRU, `capacite` lue, valeurs 4 et ≥12, appariées par graine.
4. Vérifier I6 sur le code réellement exécuté (`voir_code=true`) et sur `etat_vers` ; consigner l'auto-contrôle.
5. Relire les résultats **par graine** ; publier la matrice tâche × tâche si le runner l'écrit, sinon enregistrer l'absence comme **fait sur le protocole**.
6. Vérifier I7 (plausibilité de `cout`, vivacité des autres métriques) puis le contraste apparié en publiant le **nombre de graines comparables** ; calculer le MDES **après** exécution.
7. Rendre un verdict et appliquer la clôture (I9).

### Contraintes

Quota de développement de cette mission : 1 soumission (`soumettre_candidature`), pas davantage ; quota **par session**. Aucune modification du runner. Un échec au runner doit publier le **motif brut** et donner NON_CONCLUANTE, jamais « invalide par construction ». Ne jamais conclure sur une métrique non relue par graine ; ne jamais prononcer « inerte » sans I6 établi ; ne jamais lire `cout = 0` comme une performance ; ne jamais évaluer le contraste sur moins de graines que celles déclarées comparables.
