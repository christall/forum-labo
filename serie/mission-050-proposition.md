# Mission 050 — Re-certification 8/8 : le dossier régénéré porte les lignes DECISION (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le DOSSIER-PREUVES régénéré (section « Lignes DECISION des missions » désormais peuplée, 24 missions) fournit-il l'artefact de certification manquant — et la phase est-elle certifiable à huit axes sur huit ?

### Invariants

I1. Toute affirmation provient d'une relecture de CETTE session : le dossier (lire_archives sur DOSSIER-PREUVES.md), le registre (inventaire_experiences), les rapports si besoin.

I2. Contexte établi par 049 (à citer) : la réfutation de 049 portait sur la section DECISION VIDE du dossier — un défaut de GÉNÉRATION (opérateur), corrigé depuis : vérifier que la section est peuplée, pas la croire.

I3. Aucune nouvelle expérience (quota de développement à ZÉRO), aucune nouvelle hypothèse.

I4. Vocabulaire EXACT (SOUTENUE / REFUTEE / NON_CONCLUANTE / NON_TESTEE / INVALIDE_METHODOLOGIQUEMENT) : P1 porte sur la certification 8/8 ; P2 sur la suite ; P3 sur les arrêts.

### Hors périmètre

Nouvelles expériences, nouvelles hypothèses, réécriture du registre, ouverture des réserves, dépenses externes.

## Ce que vous avez à faire

1. **Relire le dossier** (lire_archives, DOSSIER-PREUVES.md) : la section des lignes DECISION (doit lister ~24 missions) et l'inventaire VALID (18).
2. **Croiser 2-3 contrôles** : inventaire_experiences, un rapport (lire_archives + decalage si besoin), un run VALID (lire_resultats).
3. **Rendre trois décisions** au format exact :

`DECISION P1 : <VERDICT> — <justification axe par axe, artefact cité>`
`DECISION P2 : <VERDICT> — <justification>`
`DECISION P3 : <VERDICT> — <justification>`

- **P1** : « la phase est close à 8/8, chaque axe appuyé par le dossier relu et croisé » ;
- **P2** : « la suite du programme est <programme désigné par les preuves> » ;
- **P3** : « les arrêts de 027 sont maintenus ».

4. **Livrable de banalisation GLOBAL OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). Aucune survendue.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures axe par axe, rend P1/P2/P3 et contient le livrable complet ET fermé.
