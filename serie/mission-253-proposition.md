# Mission 253 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (253)

### Question exacte

> Sous p001 (memoire-test), l'unité d'échangeabilité du contraste de rétention (graine de RNG vs motif) est-elle tranchable par argument explicite, et le contraste recalculé sous cette unité rend-il une décision à p exacte sur la rétention de profondeur 1 ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, `inventaire_experiences`, `lire_prototype(memoire-test)`. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. NOVELTY-CHECK AU SERVICE DE LA FINALITÉ. Pour chaque finaliste, `chercher_web` + `proposer_ressource`. Deux sources [SOURCE_LUE] ou [CLAIM_SUPPORTE] minimum. Un mécanisme déjà connu reste utilisable ; ce qui est interdit est de reproposer un fil déjà tranché sans tester ce qui n'est pas établi.

I3. LE LIVRABLE PRINCIPAL est la proposition 254, complète et autonome, encadrée par les marqueurs exacts `<!-- DEBUT PROPOSITION -->` et `<!-- FIN PROPOSITION -->`, chacun une seule fois, seul sur sa ligne, sections en titres `###`, invariants écrits « I1. … ». La question exacte est une citation `>` sur sa propre ligne, ≤ 400 caractères, comptée avant soumission.

I4. DÉCISION P1 sur sa propre ligne, jamais en gras, au format exact « DECISION P1 : <un seul de SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT> — justification ». Pièce fermée produite dans tous les cas.

I5. PERTINENCE. Le bilan évalue le fil contre AMBITION.md (pieces-labo/). La proposition déclare en une phrase explicite en quoi elle sert la finalité. La progression s'apprécie par les compétences fonctionnelles du prototype, jamais par le nombre d'expériences.

I6. DEUX LIVRABLES TECHNIQUES, DANS CET ORDRE. (1) Un ARGUMENT ÉCRIT d'échangeabilité : préciser ce qui est tiré indépendamment (graines, motifs, recouvrement) et sous quelle hypothèse nulle les signes des différences appariées sont échangeables ; conclure par l'unité retenue et la justifier. (2) Le RECALCUL du contraste rec 8 − rec 0 sous cette unité, avec p exacte et IC, en réutilisant les données déjà obtenues si elles sont relisibles, sans nouvelle exécution si possible.

I7. MESURE DE PROFONDEUR. Poursuivre la rétention de la tâche la plus ANCIENNE (profondeur 1) séparément de pos2 ; ne jamais agréger pos1 et pos2 en une seule métrique décisionnelle sans publier les deux séparément en regard.

I8. EXTENSION DE GRAINES DÉCLARÉE AVANT EXÉCUTION. Si p001 ne permet pas la puissance voulue (3 graines), toute extension (`seeds`, `bruit_test_bits`) est déclarée AVANT l'exécution, avec sa trace dans metrics.json. Sans cela, le rattachement à p001 est clos par défaut d'instrument (précédent 247).

I9. TRAÇABILITÉ. Toute métrique décisionnelle est nommée d'après le banc qui la produit (jamais `retention_agregee_p001` pour un banc qui n'est pas p001) ; toute prévision a priori est calculée, jamais héritée (R274).

I10. FORMAT DES RÉSULTATS. Toute affirmation de résultat s'écrit sous forme marquée (`##H<id>#CONFIRMEE#`, `##H<id>#REFUTEE#`, `##E<id>#VALID#`, `##E<id>#INVALID#`) ; un marqueur sans fait au registre est rejeté. Une observation non validée se cite en clair, explicitement comme telle.

I11. RÉGIME DÉCLARÉ. La proposition 254 déclare son régime : A (développement), B (exploration) ou C (qualification). Les exigences du régime C ne s'appliquent pas aux régimes A/B ; un résultat exploratoire n'est jamais présenté comme preuve qualifiée.

I12. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. La proposition 254 écrit, avant exécution, les issues qui ferment le fil (décision rendue sous l'unité retenue, ou clôture par défaut d'instrument), et s'y tient.

### Hors périmètre

Exécution d'expérience lourde sans contrat ; `soumettre_developpement` sans nécessité nouvelle ; création d'un second prototype pour la même fonction ; nouvelle hypothèse hors cycle ; dépenses externes ; toute revendication de « preuve qualifiée » en régime B.

### Ce que vous avez à faire

1. Lire les sources vivantes (I1) et le registre du prototype ; ne pas reconstruire l'état de mémoire.
2. Produire l'ARGUMENT D'ÉCHANGEABILITÉ écrit (I6.1) : c'est le livrable de raisonnement principal, et il doit être vérifiable par un tiers sans relire nos échanges.
3. Recalculer le contraste sous l'unité retenue (I6.2), en publiant séparément profondeur 1 et profondeur 2 (I7), et en déclarant toute extension de graines avant exécution (I8).
4. Conclure sur le critère de clôture (I12) : le fil est clos ou il continue, et la raison est écrite.
5. Écrire la proposition 254 complète, autonome, au format canonique, avec sa phrase de finalité (I5).

### Contraintes

Quota de développement : 3 soumissions maximum pour cette session ; toute soumission au-delà d'une correction technique déclarée est refusée. Hypothèses : au plus une nouvelle hypothèse, enregistrée par `proposer_hypothese` avant toute exécution qui s'y rattache. Aucun résultat de régime B n'est présenté comme preuve. Les résultats déclarés respectent I10 ; un marqueur sans preuve au registre est rejeté par le gate. Le rapport final contient le livrable complet et fermé ET la décision P1.
