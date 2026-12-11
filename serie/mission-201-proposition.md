# Mission 201 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## Proposition de mission suivante (201)

### Question exacte

> La composition KV × rejeu sur banc 2×2 (kv × rejeu ∈ {0,1}², 16 graines), table KV mise à jour en P1, non gelée en P2, sans oracle `yA` dans la cellule principale, témoin déclaré au contrat, produit-elle une interaction reproduite à la main par graine, rapportée en rétention (`old_mse_brut`) ET en acquisition (`new_mse`) ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences`, avant toute mesure ; ne pas ré-établir depuis zéro. Signaler tout écart entre le statut du registre et celui des synthèses (incohérence récurrente 323/327/328/329).

I2. NOVELTY-CHECK, DEUX VOLETS. (a) `chercher_web` puis `proposer_ressource` sur KV×rejeu ; n'utiliser que les ressources `lu=true`. (b) Si le quota web est épuisé, novelty-check **archives** via `lire_archives` : une mission antérieure a-t-elle consigné une lecture sur KV×rejeu ? Si non, consigner le **fait négatif** « aucune source lue sur KV×rejeu dans les archives » comme résultat vérifiable. Aucune affirmation sur la littérature sans [SOURCE_LUE]/[CLAIM_SUPPORTE] ; aucune formule « la littérature n'a pas mesuré X ». Si une source lue établit déjà rejeu×consolidation (risque SYNERgy 2022, O1), recadrer sur ce qui reste ouvert (coût d'état, granularité, interaction avec une mémoire KV externe), jamais sur le seul sens de l'effet.

I3. BANC 2×2 × 16 GRAINES, GRILLE GRAVÉE : `kv ∈ {0,1}` × `rejeu ∈ {0,1}`, 16 graines appariées, contrat en 10 points. Table KV mise à jour en P1, **non gelée en P2**. Gel et injection d'oracle sont **deux défauts distincts**, traités séparément et documentés dans le contrat.

I4. AUCUNE INJECTION D'ORACLE DANS LA CELLULE PRINCIPALE : `yA` n'entre jamais dans la prédiction de la cellule principale (`old_mse_brut` ne doit contenir aucun terme `λ·yA`). Le budget d'état suit une **formule de comptage gravée dans le contrat avant exécution**, appliquée identiquement aux deux côtés du contraste (O8).

I5. **TÉMOIN DÉCLARÉ AU CONTRAT — CONDITION D'ACCEPTATION.** Au moins un témoin nommé, avec `parametre` et `valeur`, doit figurer dans le champ `temoins` du contrat et être **effectivement exécuté** (attesté dans l'évidence). Motif : 323, 324 et 325 sont EXPERIMENT_VALID avec `témoins : —` (inventaire du jour) alors qu'ils publient des dérivées — aucune de leurs dérivées n'est classable au sens de R215. Une expérience sans témoin déclaré et exécuté ne peut pas fonder l'acceptation de la 201.

I6. DÉRIVÉE PAR CELLULE (R217) **ET IDENTITÉ ARITHMÉTIQUE PAR GRAINE COMME CRITÈRE D'ACCEPTATION** : la double différence est calculée dans la boucle cellule à partir des quatre primaires courantes ; pour au moins une graine, la valeur publiée est recalculée à la main depuis les quatre primaires et recopiée dans la pièce. Si l'identité ne se reproduit pas, l'expérience est déclarée INVALIDE_METHODOLOGIQUEMENT, pas « interaction nulle ».

I7. TEST DE VIE À TROIS ÉTATS (R215) : VIVANTE/VALEUR PUBLIÉE, MORTE/ZÉRO DÉCLARÉ, NON MESURÉE/ABSENTE. Une dérivée constante ×4 cellules à graine fixée n'est **ni** preuve de mort **ni** preuve de vie : seule l'identité arithmétique d'I6 tranche.

I8. DOUBLE LECTURE (O4) : rétention (`old_mse_brut`) ET acquisition (`new_mse`) rapportées ensemble ; un gain de rétention payé en acquisition n'est pas un gain. Vocabulaire : **activité persistante ≠ apprentissage**.

I9. MARGE D'ÉQUIVALENCE (O2) gravée dans le contrat **avant** exécution : un intervalle contenant zéro signifie « absence de preuve de différence », jamais « équivalence ».

I10. CRITÈRE DE CLÔTURE écrit d'avance : fil clos si dérivée MORTE ou si le facteur KV est inerte sur les primaires — dans les deux cas **résultat négatif propre sur l'INSTRUMENT**, jamais publié comme « interaction nulle » sur l'hypothèse de composition. La composition rejeu×SI reste **OUVERTE dans la matrice** (O6) : KV×rejeu change l'ordre, pas le statut.

### Hors périmètre

Exécution hors quota de la mission 201, nouvelle hypothèse hors registre, dépenses externes, modification implicite du modèle canonique, toute affirmation sur la littérature sans source lue.

### Ce que vous avez à faire

1. Lire l'état vivant (synthèses + inventaire) et signaler les incohérences de statut.
2. Novelty-check à deux volets ; consigner l'issue, positive ou négative.
3. Concevoir le banc 2×2 KV×rejeu sur la grille gravée : table non gelée en P2, aucune injection d'oracle en cellule principale, **au moins un témoin déclaré et exécuté**, formule de budget gravée, dérivée calculée par cellule.
4. Exécuter (contrat 10 points, 16 graines) puis reproduire à la main l'identité arithmétique sur une graine (critère d'acceptation, I6).
5. Appliquer I5, I7, I9 et I10.

### Contraintes

Quota de développement : 1 soumission (banc nouveau), consommée dans la session 201. Hypothèses : aucune nouvelle hors registre. Le rapport contient le livrable complet ET fermé, ET la décision P1 au format exact.
