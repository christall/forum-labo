# Mission 181 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (181)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Le laboratoire produit-il la spécification gelée, vérifiable et exécutable-sans-développement du banc de composition rejeu contingent × SI ancré (budget de scalaires d'état apparié, interaction par graine appariée), et mesure-t-il sur le seul banc disponible le témoin de traçabilité par graine qui conditionne cette spécification ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire d'abord `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences`. Point de départ (ch. 10 de la synthèse, mise à jour en 179) : 313 est EXPERIMENT_VALID mais ses invariants de design (b), (c), (d) et le canal SI sont RÉFUTÉS au sens ; le terme d'interaction signé est NON CONCLUANT ; aucun test d'interaction interprétable n'a jamais été produit (ch. 2 pt 11) ; `seed = None` dans les artefacts de 313 et 310.

I2. NOVELTY-CHECK SOURCÉ ET LU : le SENS de la composition rejeu × consolidation synaptique est DÉJÀ ÉTABLI (Sarfraz, Arani & Zonooz 2022, PMLR v199, https://proceedings.mlr.press/v199/sarfraz22a/sarfraz22a.pdf — trade-off 2SP/(S+P)), mais à budget compté EN EXEMPLES DE BUFFER et sans écart à la somme des effets individuels ; SI est constitutivement ancré sur θ de fin de tâche avec UN scalaire d'importance par paramètre (Zenke, Poole & Ganguli 2017, PMLR v70, https://proceedings.mlr.press/v70/zenke17a/zenke17a.pdf). Conséquence impérative : la mission ne teste JAMAIS le seul sens de l'effet — elle teste le BUDGET DE SCALAIRES D'ÉTAT APPARIÉ, la GRANULARITÉ et l'INTERACTION. Toute conclusion formulée comme « le rejeu aide / SI aide » est déjà publiée et doit être REFUSÉE comme hors sujet.

I3. CONTRAINTE DURE D'EXÉCUTABILITÉ : le quota de développement de la session est 0 (`verifier_fait_interface(quota_soumissions)`). La mission N'EXIGE AUCUN code neuf. Seul outil d'exécution autorisé : `demander_experience` sur un script de `banc/` DÉJÀ relu après `decrire_experience` (jamais depuis son nom — R200). Si le quota est réarmé, la soumission du banc 2×2 est autorisée mais reste soumise à I4.

I4. LIVRABLE PRINCIPAL = SPÉCIFICATION GELÉE du banc 2×2 (rejeu contingent ∈ {0, β} × SI ancré ∈ {0, λ}), implémentable sans interprétation, portant cinq invariants de design vérifiables mécaniquement : (a) chaque facteur déclaré est RÉELLEMENT LU par la boucle de mise à jour (pas de facteur décoratif — R199) ; (b) ancre SI = copie PROFONDE de θ en fin de tâche 1 (R137/R169), importance ω_k scalaire par paramètre, pénalité λ·Σ ω_k (θ_k − θ*_k)² ; budget d'état de SI = 2 tenseurs de la taille de θ, PUBLIÉ et confronté au budget du rejeu ; (c) phase d'évaluation post-mécanismes SANS gradient de tâche 2 (R203, exigé AU SENS et non au nom — ch. 8 pt 13) ; (d) budget de scalaires d'état COMPTÉ dans le code et confronté au budget déclaré (le défaut 49:49 vs 245:49 de 313 ne doit pas se reproduire) ; (e) étiquette de graine ÉCRITE dans `metrics.json` et vérifiable par `lire_resultats(par_graine=true)`. La statistique d'interaction est écrite dans la spécification : Δ_int = [M(β,λ) − M(0,λ)] − [M(β,0) − M(0,0)] sur `old_mse_brut` mesuré post-mécanismes, par graine APPARIÉE (ch. 7 pt 36), et doit être RELUE dans le code exécuté à la première exécution (R202).

I5. PERTINENCE (finalité directionnelle, axe B) : cette mission sert la finalité parce qu'elle rend la première COMPOSITION de deux mécanismes certifiés (rejeu contingent, 228/073quater VALID ; régularisation ancrée, Zenke 2017) exécutable et falsifiable à budget d'état apparié — sans revendiquer d'acquis de composition cette session. Ce n'est pas une propriété fine de couche isolée.

I6. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE : si, à la première exécution du banc 2×2, l'un des cinq invariants de I4 est RÉFUTÉ au sens, le fil composition est CLOS DÉFINITIVEMENT. Deux verdicts NON_CONCLUANT consécutifs sur ce banc (écart-type inter-graines dépassant l'effet attendu) FERMENT aussi le fil comme « non testable à cette échelle de graines », avec publication de la puissance requise — le NON_CONCLUANT n'est pas un sursis indéfini.

I7. EXÉCUTION DE TÉMOIN (composante exécutable immédiate) : un `demander_experience` sur `banc_quatre_bras.py`, bras `contingent` et `non_contingent`, `--graines` ≥ 5, `--graine_debut` déclaré, lu par `lire_resultats(par_graine=true)`, rapporté comme observation technique de traçabilité, JAMAIS comme effet. Interdits explicites : déclarer `--a` manipulé (paramètre non lu, grille en dur [0.0, 0.5]) ; utiliser `gele` comme point de comparaison d'effet (0 pas, dérive pure) ; traiter `non_contingent` comme un contenu neutre (cibles négatées). CLAUSE D'INVALIDATION : si le rapport de 181 contient une phrase comparant `old_mse_brut` entre `contingent` et `non_contingent`, la 181 est INVALIDE au sens, quel que soit le chiffre.

### Hors périmètre

Écrire ou soumettre du code neuf si le quota est 0 ; revendiquer un effet de composition depuis les artefacts existants ; mesurer le seul sens de l'effet (déjà publié) ; reproposer le fil composition sans passer par I6 ; toute nouvelle hypothèse hors du fil désigné.

### Ce que vous avez à faire

1. Lire les deux synthèses vivantes et l'inventaire (I1) ; ne pas ré-établir l'état depuis zéro.
2. Rédiger la spécification gelée du banc 2×2 (I4) : pseudo-code des deux phases, formule exacte de la pénalité ancrée et du budget d'état, formule Δ_int, et pour chacun des cinq invariants la ligne de code qui l'atteste.
3. Exécuter le témoin de traçabilité sur `banc_quatre_bras.py` (I7) et le rapporter comme observation technique, avec le chemin du dossier `experiences_labo/...` et le SHA256 du manifeste s'il existe.
4. Relire Zenke 2017 et Sarfraz 2022 avant de s'appuyer dessus, et déclarer pour chaque affirmation son statut : déjà établi / ouvert / écarté sans preuve.
5. Écrire la DECISION P1 au format imposé, puis la pièce fermée.

### Contraintes

Quota de développement : **0** pour cette session de décision ; toute soumission atteignant l'agent de développement est un échec de la mission. Aucune nouvelle hypothèse hors du fil désigné. Les expériences non `EXPERIMENT_VALID` ne peuvent être citées que comme observations techniques, en le disant. La proposition 182 doit reprendre sans les affaiblir les cinq invariants de I4, la formule Δ_int et le critère de clôture I6.
