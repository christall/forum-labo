# Mission 039 — Rendre chaque axe vérifiable : les archives sont désormais lisibles

## MODÈLE CANONIQUE

### Question exacte

> Avec l'outil lire_archives (pièces opérateur désormais relisibles), chaque axe de la grille devient-il vérifiable par un artefact relu cette session — et la certification 8/8 est-elle alors atteignable ?

### Invariants

I1. Toute affirmation sur un axe provient d'un artefact relu CETTE session — lire_archives (pièces) OU lire_resultats/inventaire_experiences (expériences) — jamais d'un souvenir.

I2. L'outil lire_archives liste les documents de pieces-labo/ : rapports de clôture des pilotes B et C, et rapports de mission archivés — ce sont des SOURCES CITABLES au même titre que les artefacts d'expérience.

I3. Chaque axe de la grille (1-8) est vérifié un par un : l'artefact relu est CITÉ (fichier et ligne), ou l'axe est déclaré NON VÉRIFIABLE avec la raison exacte.

I4. Aucune nouvelle expérience (quota de développement à ZÉRO), aucune nouvelle hypothèse.

I5. Le livrable est DOUBLE : (1) le tableau de vérifiabilité banalisé ; (2) si la certification n'est pas atteinte, la PROPOSITION DE MISSION SUIVANTE (040) commençant par le bloc exact « ## MODÈLE CANONIQUE DE LA MISSION ».

### Hors périmètre

Nouvelles expériences, nouvelles hypothèses, réécriture du registre, dépenses externes.

## La grille (8 axes)

1. Mémoire KV (65/68) — verdict au registre (refutee directionnelle) ; artefacts : expériences 66-69.
2. Pilote B — archive pieces-labo/ (RESULTATS-ESTIMATION-20261121.md).
3. Pilote C — archive pieces-labo/ (RESULTATS-ESTIMATION-C-20261121.md).
4. Axe B méta vs réglé (025) — rapport de mission archivé.
5. Banc neuro (024bis, 029) — rapport de mission archivé + runs.
6. Identité des prédictions (026, 037) — rapport archivé + séries.
7. Décision de programme (027) — rapport archivé.
8. Attribution vs accès (028, 036) — rapport archivé + runs.

## Ce que vous avez à faire

1. **Lister les archives** (`lire_archives` sans argument).
2. **Relire** les archives pilotes B et C, et les rapports de mission archivés nécessaires aux axes 4-8.
3. **Relire** les artefacts d'expérience manquants (inventaire_experiences, lire_resultats) pour les axes 1 et 8.
4. **Rendre la décision** au format exact :

`DECISION P1 : <VERDICT> — <justification axe par axe, artefacts cités>`

- `SOUTENUE` : chaque axe est désormais appuyé par un artefact relu cette session ;
- `REFUTEE` : un axe est contredit par un artefact relu ;
- `NON_CONCLUANTE` : des axes restent non vérifiables (dire lesquels et pourquoi).

5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, SI P1 n'est PAS SOUTENUE, la section « ## Proposition de mission suivante (040) » commençant par « ## MODÈLE CANONIQUE DE LA MISSION ».

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures axe par axe et contient le livrable complet ET fermé.
