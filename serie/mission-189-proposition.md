# Mission 189 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (189)

### Question exacte

> Un banc à phases attestées par noms littéraux, implémentant une importance dont la source de Ω est déclarée (SI au sens de Zenke 2017 ou proxy nommé) et une ancre L2-SP, produit-il une rétention mesurée après une phase neutre, non dégénérée (`retenue_definie`=1) et bornée sur les quatre cellules, à n ≥ 16 graines ?

### Invariants

I0. MÉCANISME NOMMÉ = MÉCANISME CODÉ. Le contrat nomme chaque mécanisme tel qu'implémenté ; le code exécuté doit contenir le terme correspondant (L2-SP : `λ·(W−W_A)` ; importance : `λ·Ω·(W−W_A)`). Un mécanisme annoncé mais non implémenté, ou implémenté sous un autre nom, ⇒ INVALIDE_METHODOLOGIQUEMENT (défaut mesuré dans 322 : « rejeu » annoncé, L2-SP codé).

I1. PHASES ATTESTÉES, NOMS LITTÉRAUX. Chaque phase réelle est attestée par `_labo.phase('<nom>')` avec une chaîne **littérale** (jamais f-string, jamais interpolée par cellule), dans l'ordre du contrat, poids concernés en listes de noms. Aucune phase attestée ⇒ INVALIDE (motif exact de 321 et 322, où `_labo.phase` est appelé mais avec un nom interpolé répété par graine).

I2. BUDGET EXPLICABLE PAR UNE FORMULE. Chaque colonne `budget_etat_X` est justifiée au contrat par une formule de comptage écrite ; ses valeurs doivent coïncider avec la formule sur toutes cellules et graines. Une composante de base comptée partout est nommée `budget_etat_base`, jamais fondue dans un budget de mécanisme (R206 ; défaut de 322 : `17 + rejeu + si` = 17 sur c00).

I3. SOURCE DE Ω DÉCLARÉE — SI, PROXY OU NON-SI. Le contrat nomme la perte sur laquelle Ω est accumulé, l'échantillon utilisé, et le **signe attendu** de l'accumulation, avec renvoi explicite à Zenke et al. 2017 (Ω ≥ 0 = accroissement de perte). Le script écrit `min_omega` et `max_omega` par cellule et par graine. `min_omega < 0` ⇒ INVALIDE (défaut de 322 : `inc=-g*g`, Ω décroissant, `max_abs_omega`=`inf`/10⁸⁰ sur c01/c11). **Un Ω décroissant n'est PAS SI, même après correction de signe** : il doit être déclaré « non-SI » et aucune conclusion ne peut alors être attribuée à SI. Un Ω accumulé sur la tâche en cours doit être déclaré « proxy ».

I4. MÉTRIQUES DÉRIVÉES RÉELLEMENT CALCULÉES ET ÉCRITES. `I_s` est calculé après la boucle et écrit par `_labo.metrique('I_s', …)` **dans la boucle d'écriture**, par cellule et par graine, avec `I_s_definie` (0/1). Une valeur littérale `None`/`nan` dans `metrics.json` ⇒ INVALIDE (R200 ; défaut de 322 : `"I_s": None` dans `rows`, **aucun** `_labo.metrique("I_s", …)` dans le code).

I5. MOMENT DES MESURES. `old_mse_brut` mesurée après une phase où aucun mécanisme composé n'agit (R203) ; le contrat nomme cette phase.

I6. TÉMOIN EXÉCUTÉ. Un témoin sans mécanisme figure au contrat **et** exécute ses pas ; témoin nommé non exécuté ⇒ INVALIDE (motif exact de 317).

I7. GRILLE PILOTÉE PAR LES PARAMÈTRES. Chaque variable manipulée est un argument argparse réellement lu dans la boucle ; grille codée en dur alors que l'argument est déclaré ⇒ INVALIDE (classe 175 ; défaut de 322 : `for rejeu in [0,1]` avec `--rejeu` déclaré).

I8. PUISSANCE ET BORNE. n ≥ 16 graines partagées entre les quatre cellules, colonne `seed` publiée ; toute conclusion porte la dispersion inter-graines observée.

I9. HORS REVENDICATION DE PRINCIPE. Ni la nouveauté du plan factoriel (arXiv 2609.06986), ni une prédiction analytique de l'interaction (arXiv 2607.09202, 2606.18024), ni le sens de l'interaction L2-SP × importance ne sont revendiqués : la mission établit qu'une mesure non dégénérée existe.

I10. BILAN PRÉALABLE OBLIGATOIRE. Avant de conclure, le verdict cite ce que les expériences `EXPERIMENT_VALID` 319 et 320 établissent et ce qu'elles n'établissent pas ; une clôture qui laisse deux VALID non exploités n'est pas une clôture.

I11. SCÉNARIO DÉCLARÉ. Le contrat nomme le scénario d'évaluation (task-, domain-, class-incremental) et le justifie ; non déclaré ⇒ INVALIDE (van de Ven & Tolias 2019).

I12. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE, DANS LES DEUX SENS. Si I0, I1, I3, I4 ou I6 échoue, le front « interaction L2-SP × importance sur banc 4 cellules » est clos définitivement, sans nouvelle tentative sur ce montage. Si le banc passe, la mission suivante est une **composition** de mécanismes certifiés, pas un affinage supplémentaire du banc.

### Hors périmètre

Réutilisation de 317–322 comme preuve scientifique ; nouvelle hypothèse sur le sens du compromis rétention/plasticité (établi, ch. 8 pt 10) ; métriques constantes par construction (`mem_access_ops`, `ops_rule`) ; toute prédiction analytique comme référence ; dépenses externes.

### Ce que vous avez à faire

1. Lire `inventaire_experiences` et `lire_archives(SYNTHESE-TECHNIQUE.md)` ch. 1, 2 et 10 ; consigner ce que 319/320 (VALID) établissent (I10).
2. Écrire le banc : `_labo.phase` à noms littéraux, argparse lu dans la boucle, Ω de source déclarée (perte, échantillon, signe, renvoi Zenke 2017), ancre L2-SP nommée L2-SP.
3. Déclarer au contrat : formule de chaque colonne de budget, perte et échantillon de Ω, `min_omega`/`max_omega`, `I_s` + `I_s_definie`, `old_mse_brut`, `new_mse_brut`, `retenue_definie`, `seed`, `cellule_id`, scénario.
4. Soumettre une seule fois ; relire `lire_resultats(par_graine=true)` **et** `voir_code=true` avant toute conclusion.
5. Rendre un verdict explicite contre I12, en distinguant « mesure non dégénérée obtenue » de « effet mesuré ».

### Contraintes

Quota de développement : une seule soumission, au plus une correction technique. Aucune conclusion sans statut `EXPERIMENT_VALID`. Des métriques identiques sur toutes les valeurs contrastées exigent une explication mécanique, jamais une conclusion de soutien ou de réfutation.

*Cette mission sert la finalité parce que l'axe B exige des compositions de mécanismes certifiés dont l'interaction est mesurable : le code exécuté de 322 montre qu'un Ω décroissant (qui n'est pas SI), une métrique `I_s` écrite `None` sans `_labo.metrique`, un budget de base non attribué et des phases à noms interpolés détruisent deux cellules sur quatre — sans ces réparations, aucune composition ultérieure ne produira de chiffre interprétable.*
