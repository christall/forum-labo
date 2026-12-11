# Mission 048 — Re-certification finale : 8/8 avec tous les artefacts (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Avec les runs EXPERIMENT_VALID (212 vraie, 213 table_zeros, 217 memoire_seule), les archives relisibles (lire_archives) et les enseignements R22-R25, la phase « structures élémentaires » est-elle enfin certifiable à huit axes sur huit, chaque axe appuyé par un artefact relu ?

### Invariants

I1. Toute affirmation sur une clôture provient d'une relecture de CETTE session (inventaire_experiences, lire_resultats, lire_archives, enseignements R#) — jamais d'un souvenir.

I2. Chaque axe est vérifié avec son artefact cité : les pilotes B/C via les archives pieces-labo/ (RESULTATS-ESTIMATION-20261121.md, RESULTATS-ESTIMATION-C-20261121.md) ; 025-029/036-046 via les rapports archivés ; l'axe 8 via les runs 212/213/217 EXPERIMENT_VALID.

I3. Aucune nouvelle expérience (quota de développement à ZÉRO), aucune nouvelle hypothèse.

I4. Les décisions sont au vocabulaire EXACT (SOUTENUE / REFUTEE / NON_CONCLUANTE / NON_TESTEE / INVALIDE_METHODOLOGIQUEMENT) : P1 porte sur la certification 8/8 ; P2 sur la suite ; P3 sur les arrêts.

### Hors périmètre

Nouvelles expériences, nouvelles hypothèses, réécriture du registre, ouverture des réserves, dépenses externes.

## La grille (8 axes, avec leurs artefacts)

1. Mémoire KV (65/68) — réfutée directionnellement au registre ; exp 65 INVALID ; expériences 66-69.
2. Pilote B — archive pieces-labo/RESULTATS-ESTIMATION-20261121.md (indéterminé, IC chevauchant zéro).
3. Pilote C — archive pieces-labo/RESULTATS-ESTIMATION-C-20261121.md (reddition D4).
4. Axe B méta vs réglé (025) — rapport archivé (REFUTEE à budget égal).
5. Banc neuro (024bis, 029) — rapports archivés (NON CONCLUANT puis REFUTEE sur old_mse_brut).
6. Identité des prédictions (026, 037) — rapports archivés (SOUTENUE ×2).
7. Décision de programme (027) — rapport archivé (P1/P2/P3 SOUTENUE).
8. Attribution vs accès (028, 041, 046) — runs 212/213/217 EXPERIMENT_VALID + rapports.

## Ce que vous avez à faire

1. **Vérifier chaque axe** sur les artefacts relus cette session — citer l'artefact par axe (fichier et élément), ou NON VÉRIFIABLE.
2. **Rendre trois décisions** au format exact :

`DECISION P1 : <VERDICT> — <justification axe par axe>`
`DECISION P2 : <VERDICT> — <justification>`
`DECISION P3 : <VERDICT> — <justification>`

- **P1** : « la phase est close à 8/8, chaque axe appuyé par un artefact relu cette session » ;
- **P2** : « la suite du programme est <programme désigné par les preuves> » ;
- **P3** : « les arrêts de 027 sont maintenus ».

3. **Livrable de banalisation GLOBAL OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). Aucune survendue.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures axe par axe, rend P1/P2/P3 et contient le livrable complet ET fermé.
