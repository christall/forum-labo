# Mission 030bis — Certification de phase : 8 axes sur 8, et quel programme pour la nouvelle phase ?

## MODÈLE CANONIQUE

### Question exacte

> La phase « structures élémentaires » est-elle close à huit axes sur huit, chaque axe étant appuyé par un artefact relu, et quel programme la nouvelle phase doit-elle ouvrir ?

### Invariants

I1. Toute affirmation sur une clôture provient d'une relecture de CETTE session (inventaire_experiences, lire_resultats, rapports archivés cités avec leur identifiant) — jamais d'un souvenir, jamais d'une grille recopiée sans vérification.

I2. La grille opérateur est reproduite CI-DESSOUS en totalité (elle n'est pas relisible par vos outils) : chaque axe doit être vérifié sur ce que VOS outils peuvent relire (registre, artefacts, rapports archivés) ; un axe dont vous ne pouvez citer AUCUN artefact relu est déclaré NON VÉRIFIABLE, pas clos.

I3. Aucune nouvelle expérience (quota de développement à ZÉRO), aucune nouvelle hypothèse.

I4. Les trois propositions sont décidées au vocabulaire strict : P1 porte sur la clôture 8/8 ; P2 sur le programme de la NOUVELLE phase (désigné par les preuves, pas par préférence) ; P3 sur le maintien des arrêts décidés en 027 et confirmés en 030.

### Hors périmètre

Nouvelles expériences, nouvelles hypothèses, réécriture du registre, ouverture des réserves, dépenses externes.

## La grille opérateur (à vérifier axe par axe, pas à recopier sans contrôle)

1. Mémoire KV (hypothèses 65/68) — clos : clause directionnelle REFUTEE au registre (20/11) ; expérience 65 INVALID (poids jamais modifiés).
2. Pilote B (projecteurs/gels) — clos : B_o−B_u indéterminé (−0,027, IC chevauchant zéro).
3. Pilote C (loi de mise à jour) — clos : avantage spécifique abandonné (reddition D4).
4. Axe B : méta-gradient vs réglé (025) — clos : REFUTEE à budget égal.
5. Banc neuro : assemblage vs composants (024bis, 029) — clos : 024bis NON CONCLUANT (métrique confondue) ; 029 REFUTEE sur old_mse_brut.
6. Identité des prédictions sous fusion (026) — clos : SOUTENUE, l'identité dépend du contenu de la table.
7. Décision de programme (027) — clos : P1/P2/P3 SOUTENUE.
8. Attribution vs accès mémoire (028) — ouvert en partie : P1 SOUTENUE (le contenu agit à présence égale, vraie vs table_zeros) ; P2 NON CONCLUANTE (l'effet de la présence seule).

## Ce que vous avez à faire

1. **Vérifier chaque axe** sur les artefacts que vos outils relisent (registre, inventaire_experiences, lire_resultats, rapports archivés) — citer pour chaque axe l'artefact et la ligne qui l'appuie, ou dire explicitement NON VÉRIFIABLE.
2. **Rendre trois décisions** au format exact :

`DECISION P1 : <VERDICT> — <justification axe par axe>`
`DECISION P2 : <VERDICT> — <justification>`
`DECISION P3 : <VERDICT> — <justification>`

- **P1** : « la phase structures élémentaires est close à 8 axes sur 8, chaque axe appuyé par un artefact relu cette session » (SOUTENUE si chaque axe vérifiable est appuyé et que l'axe 8 est clos pour sa partie décidée ; REFUTEE si un axe clos de la grille est contredit par les artefacts ; NON_CONCLUANTE si des axes restent non vérifiables).
- **P2** : « la nouvelle phase doit porter sur <programme désigné par les preuves> » — les preuves de 030 désignaient un CONTRÔLE DE DESIGN (variables déclarées sans effet) ; confirmer ou infirmer avec les artefacts relus.
- **P3** : « le programme maintient les arrêts décidés en 027 » (SOUTENUE/REFUTEE/NON_CONCLUANTE).

3. **Livrable de banalisation GLOBAL du programme OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, les DEUX présents dans la contribution de l'agent qui l'assemble ; sections : Titre ; Ce qu'on a testé (depuis le début, en langage courant) ; Ce qu'on a établi (les résultats négatifs honnêtes, un par fil) ; Ce qui reste ouvert ; Pourquoi c'est utile (ce que la MÉTHODE a apporté) ; Notes de vérification (non vide, artefacts cités). Le format qui a réussi en 029 : pièce fermée, notes présentes. Aucune survendue, aucune revendication biologique.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures axe par axe, rend P1/P2/P3 et contient le livrable complet ET fermé.
