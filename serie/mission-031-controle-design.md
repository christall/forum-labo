# Mission 031 — Contrôle de design : quelles variables déclarées n'ont aucun effet démontrable, et quels correctifs ?

## MODÈLE CANONIQUE

### Question exacte

> Sur les artefacts archivés du laboratoire, quelles variables déclarées dans les scripts et exécutions n'ont aucun effet démontrable, et quels correctifs précis faut-il appliquer aux bancs ?

### Invariants

I1. Chaque variable incriminée est appuyée par un artefact relu CETTE session (lire_resultats avec par_graine ou voir_code, ou série) — jamais par un souvenir, jamais par une supposition.

I2. Le critère d'« effet démontrable » est strict : une variable a un effet si l'artefact montre des valeurs qui VARIENT avec elle à graine appariée (ou, pour un paramètre de code, que le code la LIT réellement — voir_code). Une variable dont le code ne lit pas la valeur, ou dont la variation ne change rien aux métriques, est incriminée avec la preuve.

I3. Les candidats signalés par 030 (à vérifier, pas à croire) : sigma_mem sans effet ; old_mse_phase1 constant ; poids_lecture jamais modifié (expérience 141) ; les passes 114-140 (27 EXECUTED_UNVALIDATED à bras unique). D'autres variables mortes peuvent exister : les chercher.

I4. Aucune nouvelle expérience (quota de développement à ZÉRO), aucune nouvelle hypothèse : c'est un audit en lecture seule.

I5. Le livrable est la LISTE DE CORRECTIFS : pour chaque variable morte, le correctif précis (supprimer la variable, la faire lire par le code, ajouter la métrique qui la rend testable) — l'OPÉRATEUR appliquera, pas vous.

### Hors périmètre

Nouvelles expériences, nouvelles hypothèses, modification de code, réécriture du registre, dépenses externes.

## Ce que vous avez à faire

1. **Inventorier** (`inventaire_experiences`) et **relire** les artefacts candidats : 141 (voir_code + par_graine), quelques passes de 114-140, et les bancs durci/neuro via leurs exécutions archivées.
2. **Établir la liste des variables mortes**, chacune avec : la variable, l'artefact qui la déclare, la preuve relue qu'elle n'a pas d'effet (valeurs identiques à graine appariée, ou code qui ne la lit pas).
3. **Rendre les décisions** au format exact :

`DECISION P1 : <VERDICT> — <la liste établie, variable par variable avec la preuve>`
`DECISION P2 : <VERDICT> — <la liste des correctifs précis, un par variable morte>`

- P1 : « les variables déclarées sans effet démontrable sont <liste> » — SOUTENUE si la liste est établie avec preuves ; REFUTEE si les candidats se révèlent actifs ; NON_CONCLUANTE si les artefacts ne permettent pas de trancher.
- P2 : « les correctifs précis à appliquer aux bancs sont <liste> » — SOUTENUE/REFUTEE/NON_CONCLUANTE.

4. **Livrable de banalisation OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, les DEUX présents ; sections : Titre ; Ce qu'on a testé (en langage courant : « les réglages que les expériences déclarent servent-ils vraiment à quelque chose ? ») ; Ce qu'on a établi (la liste des variables mortes et pourquoi ça compte) ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide, artefacts cités). Aucune survendue.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures, rend P1 et P2 et contient le livrable complet ET fermé.
