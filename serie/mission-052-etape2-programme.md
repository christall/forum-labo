# Mission 052 — Étape 2 : désignation du programme et de la question successeur (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> L'étape 1 est close (051 SOUTENUE, 8/8). Sur la base de l'inventaire complet des acquis (synthèse technique en 4 chapitres, dossier de preuves, registre), quel programme l'étape 2 doit-elle suivre, et quelle question la mission 053 doit-elle tester en premier ?

### Invariants

I1. Toute affirmation provient d'une relecture de CETTE session : lire_archives (SYNTHESE-TECHNIQUE.md, DOSSIER-PREUVES.md, CATALOGUE-STRUCTURES-NEURONALES.md copié dans pieces-labo), inventaire_experiences, lire_resultats — jamais d'un souvenir.

I2. Le programme est DÉSIGNÉ PAR LES PREUVES, pas par préférence : chaque élément retenu est justifié par un acquis CITÉ (verdict enregistré, expérience VALID, fiche du catalogue) ET par la lacune exacte qu'il comble. Une préférence sans artefact ne compte pas.

I3. Candidats désignés par l'opérateur — un menu, pas une obligation ; le labo peut désigner autre chose s'il le justifie par les preuves :
(a) A2 — organisation acquise : le câblage hérité aide-t-il un réseau NEUF à apprendre (protocole du catalogue, jamais exécuté : effacer l'activité, effacer les poids, effacer les deux) ;
(b) systèmes à deux vitesses : le rejeu transfère-t-il la protection DANS les poids, là où la lecture KV a échoué (036/050 : elle protège la sortie, pas les poids ; le rejeu de P06 protégeait, lui, l'association) ;
(c) la réfutation 029 sous taille croissante : le null « l'assemblage ne dépasse pas ses composants » tient-il quand l'assemblage grandit (la taille comme variable contrôlée) ;
(d) mécanismes de la mémoire organique (consolidation synaptique en cascade, oubli actif, reconsolidation) — avec novelty-check contre la littérature neurosciences, pas seulement ML.

I4. La question successeur (053) est TESTABLE au standard du labo : petite échelle, témoin par composant, métrique PRÉ-fusion pour toute conclusion de rétention, contrats de dix points, réfutable en une seule mission.

I5. Aucune nouvelle expérience (quota de développement à ZÉRO), aucune nouvelle hypothèse : 052 est une session de décision.

### Hors périmètre

Nouvelles expériences, nouvelles hypothèses, dépenses externes, réécriture du registre.

## Ce que vous avez à faire

1. **Lister les archives** (lire_archives sans argument), puis relire la synthèse technique COMPLÈTE (les quatre chapitres, propriété par propriété), le dossier de preuves, et les fiches du catalogue utiles à la justification.
2. **Croiser 2-3 contrôles** : inventaire_experiences, un rapport archivé, un run VALID.
3. **Rendre trois décisions** au format exact :

`DECISION P1 : <VERDICT> — le programme de l'étape 2 est <...> ; justifié par <acquis cités> ; lacune comblée <...>`

`DECISION P2 : <VERDICT> — la question de la mission 053 est <...> ; échelle, témoins et métrique indiqués`

`DECISION P3 : <VERDICT> — les règles de méthode de l'étape 1 sont maintenues et intégrées à la proposition (métrique pré-fusion, témoins non dégénérés, contrats 10 points)`

4. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide).
5. **DANS la pièce, après le livrable** : la proposition de la mission suivante — une section dont le TITRE contient « Proposition de mission suivante » suivi de l'identifiant 053 entre parenthèses, et dont le contenu commence par le bloc canonique de mission au format EXACT exigé par l'enchaîneur (un en-tête de niveau 2 intitulé « MODÈLE CANONIQUE DE LA MISSION »). Format COMPACT exigé (celui des propositions validées 040-051) : labels en gras, AUCUN titre markdown interne, longueur 500 à 6000 caractères :

**Question exacte** : « … »

**Invariants** : I1. … I2. … (dont la règle de métrique pré-fusion si la question porte sur la rétention)

**Ce que vous avez à faire** : (1) … (2) … (n) rendre `DECISION P1` (et P2/P3 si la mission le demande)

**Contraintes** : quota de développement <N>, hypothèses permises ou interdites, citation artefact + identifiant obligatoire, contrat en 10 points avant toute soumission.

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures, rend P1/P2/P3 et contient le livrable complet ET fermé, suivi de la proposition 053 dans la pièce.
