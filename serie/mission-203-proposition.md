# Mission 203 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (203)

### Question exacte

> Dans le code exécuté de 329, diff_simple est-elle une simple différence de deux cellules de old_mse_brut, ou un double différence sur les cellules (rejeu, si), et 329 publie-t-elle une dérivée d'interaction sous un autre nom ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro.

I2. NOVELTY-CHECK AVEC DÉROGATION NOMMÉE. `chercher_web` et `proposer_ressource` sur (i) interaction rejeu × régularisation paramétrique, (ii) dérivation d'un contraste factoriel en plan 2×2 apparié. Deux sources [SOURCE_LUE] ou [CLAIM_SUPPORTE] minimum. Si le quota web est épuisé (état depuis la mission 200), consigner le FAIT NÉGATIF comme résultat vérifiable, marquer toute affirmation bibliographique [HYPOTHESE], et écrire dans la décision P1 « SOUTENUE sous dérogation I2 documentée » — jamais SOUTENUE sans mention. La dette est rejouée EN PRIORITÉ par la première session disposant d'un accès web.

I3. AUCUN ENTRAÎNEMENT, AUCUN NOUVEAU BANC, AUCUNE SOUMISSION REQUISE. Sources uniques : `experiences_labo/dev-20261208-120419-455074/sortie/metrics.json` (expérience 329, EXPERIMENT_VALID, 128 enregistrements, 16 graines) et le code exécuté de 329 lu par `lire_resultats(329, voir_code=true)`.

I4. NOMS RÉELS AVANT TOUTE INTERPRÉTATION (R213). La lecture par graine non filtrée de 329 rend exactement trois colonnes : `old_mse_brut`, `new_mse`, `diff_simple`. `I_s_cellule` et `I_s_new_cellule` NE SONT PAS des clés de l'artefact ; toute valeur citée sous ces noms est un RECALCUL, jamais un publié — l'étiquette est obligatoire. Quatrième état à graver : une dérivée peut être PRÉSENTE SOUS UN AUTRE NOM (ici `diff_simple`) — ni « publiée sous le nom attendu », ni « absente », ni « non établie ».

I5. FAIT À EXPLIQUER, ÉTABLI PAR OUTIL : `diff_simple` est IDENTIQUE entre les quatre cellules `(rejeu, si)` à graine fixée — seed 0 = 0.596437 ×4, seed 8 = 1.092977 ×4, seed 9 = 0.215286 ×4, seed 12 = 0.386772 ×4 — alors que ses entrées déclarées varient d'une cellule à l'autre. Formule candidate à tester explicitement : `diff_simple = old_mse_brut[rejeu=0, si=0] − old_mse_brut[rejeu=1, si=0]`. Si le code confirme cette formule (ou toute formule sans terme croisé), la conclusion est acquise sans lecture supplémentaire.

I6. ÉTAPE UNIQUE, SANS QUOTA, PAR LECTURE SEULE. Par `lire_resultats(329, voir_code=true)`, établir avec numéros de ligne cités : (a) la formule exacte qui produit `diff_simple` et les variables qu'elle consomme ; (b) si ces variables sont celles écrites dans `metrics.json` ; (c) à quel moment elle est calculée relativement aux phases ; (d) si une dérivée croisée `(old[0,0]−old[1,0])−(old[0,1]−old[1,1])` est calculée quelque part dans le code, sous quelque nom que ce soit. Une paraphrase sans numéro de ligne n'est pas un constat.

I7. AUCUNE STATISTIQUE. Aucun IC, aucun bootstrap : la dérivée d'interaction dont l'IC aurait un sens n'a pas été identifiée. Un IC sur `diff_simple` serait un IC sur une constante de graine et ne mesurerait rien de la composition.

I8. CLAUSE DE NON-RÉGRESSION. La conclusion autorisée est, au plus, « 329 publie `diff_simple` qui ne dépend pas des cellules ; aucune dérivée d'interaction n'est publiée sous le nom attendu » — jamais « l'effet rejeu×SI est nul », jamais « I_s est faux » (cette métrique n'existe pas), jamais « 329 est invalide » tant que le code n'a pas été lu.

I9. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. Le fil rejeu × SI est CLOS dans trois cas sur quatre, sur la seule lecture du code : (a) `diff_simple` est une simple différence de primaires, ou une constante de graine sans terme croisé ⇒ « 329 ne publie aucune interaction rejeu×si », fil clos ; (b) une dérivée croisée existe mais est mal nommée ou mal agrégée (calculée ou émise hors de la boucle cellule, cf. R217) ⇒ « 329 est INVALIDE_METHODOLOGIQUEMENT sur sa dérivée », fil clos ; (c) aucune dérivée croisée n'est calculée et le code est cohérent avec le nom publié ⇒ fil clos sur constat de conception ; (d) le code est illisible ou absent du dossier ⇒ NON_TESTEE, fil NON clos, UNE seule session d'audit supplémentaire autorisée.

I10. QUOTA : ZÉRO soumission de développement. Si `verifier_fait_interface(quota_soumissions)` répond « Reste 0 », la mission reste entièrement exécutable (I6 est en lecture seule) ; un quota nul ne peut jamais fonder un verdict INVALIDE ni NON_TESTEE.

### Hors périmètre

Ré-entraînement, nouveau banc 2×2, modification de 329 ou de son code, nouvelle hypothèse (interdiction mécanique), correction de bancs, dépenses externes, relance du fil KV×rejeu, tout bootstrap ou IC.

### Ce que vous avez à faire

1. Lire les synthèses vivantes et l'inventaire (I1).
2. Novelty-check (I2) ; consigner le fait négatif et sa dérogation si le quota web est épuisé.
3. `lire_resultats(329, par_graine=true)` sans filtre de métriques : relever les NOMS RÉELS des colonnes (I4) et vérifier la constance de `diff_simple` par graine (I5).
4. `lire_resultats(329, voir_code=true)` : établir I6 avec numéros de ligne cités.
5. Rendre la décision P1 selon I9, en citant le dossier `experiences_labo/dev-20261208-120419-455074` et le SHA256 du manifeste.

### Contraintes

Quota de développement : **0 soumission** — la mission est entièrement en lecture seule ; 0 nouvelle hypothèse ; aucune dépense externe ; aucun ré-entraînement. Toute métrique citée sans chemin de dossier et SHA256 de manifeste n'est pas vérifiable ; toute valeur doit être étiquetée « publiée sous le nom X », « recalculée » ou « présente sous un autre nom ». Ne jamais citer `I_s_cellule` ou `I_s_new_cellule` comme publiées : ces clés n'existent pas dans l'artefact de 329.
