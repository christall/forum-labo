# Mission 158 — DÉSIGNER la suite : bilan des acquis + question successeur avec novelty-check (boucle 3 temps, opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le laboratoire désigne-t-il sa question successeur par un novelty-check sourcé contre la littérature, sur la base du bilan réel des acquis (synthèses vivantes et registre), et produit-il une proposition 159 complète et autonome ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES, PAS UN ÉTAT FIGÉ. Lire d'abord : `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md (elles sont tenues à jour par le superviseur après CHAQUE mission — c'est le bilan consolidé) ; `inventaire_experiences` (protocoles réels, EXPERIMENT_VALID et motifs des autres) ; les enseignements citables (resume_enseignements est injecté dans ton contexte). Ne pas ré-établir l'état depuis zéro, ne contredire ces sources qu'avec un retour d'outil du jour.

I2. NOVELTY-CHECK, avant toute désignation : pour CHAQUE candidat finaliste, chercher_web et proposer_ressource — que la littérature a-t-elle DÉJÀ établi, qu'est-ce qui reste OUVERT, qu'est-ce qui a été écarté par simple intuition sans preuve ? Un fil déjà tranché par la littérature ne peut être proposé QUE si la proposition teste ce qui n'est PAS établi (coût, conditions, granularité, interaction — jamais le seul sens de l'effet). Deux sources [SOURCE_LUE] ou [CLAIM_SUPPORTE] minimum par candidat retenu, citées dans la proposition. Les candidats ne sont pas limitatifs : fils ouverts des synthèses, successeur direct du dernier verdict (design qui discrimine ce qui restait non conclu), consolidation/boucle autonome, ou un autre fil si le novelty-check le justifie. ANTI-ENTONNOIR (02/12/2026) : si le fil en cours a produit TROIS missions consécutives ou plus sans verdict tranché (NON_CONCLUANTE, NON_TESTEE, INVALIDE_METHODOLOGIQUEMENT), PRIVILÉGIE l'ouverture d'un front réellement neuf plutôt qu'un affinage supplémentaire du même fil — l'affinage sans fin est une dérive documentée de la boucle (080 → 090 → 100 → 106), et un fil épuisé se déclare clos, pas à l'infini.

I3. LA PROPOSITION 159 est le livrable principal — elle sera LANCÉE TELLE QUELLE par l'enchaîneur, donc complète et autonome : section « ## Proposition de mission suivante (159) », bloc canonique au format exact de l'enchaîneur (en-tête de niveau 2 intitulé MODÈLE CANONIQUE DE LA MISSION, question exacte de 400 caractères maximum, invariants numérotés, hors périmètre, « Ce que vous avez à faire », « Contraintes » avec la contrainte de quota en toutes lettres), 500 à 6000 caractères, format compact à labels en gras. **FORMAT DE LA QUESTION EXACTE (05/12/2026, vécu en 149 — session refusée au lancement) : la question est une CITATION « > » sur sa propre ligne, séparée du titre « ### Question exacte » par une ligne vide — jamais de prose libre après le titre. Le parseur du modèle canonique n'extrait QUE ce format : une question en prose = CANONICAL_MODEL_INVALID au lancement.** ENCADREMENT OBLIGATOIRE du corps de la proposition par les deux marqueurs exacts `<!-- DEBUT PROPOSITION -->` et `<!-- FIN PROPOSITION -->`, chacun seul sur sa ligne (28/11/2026) : c'est sur eux que l'enchaîneur découpe. Sans eux il retombe sur une heuristique de titres qui extrait le mauvais passage, ou RIEN du tout si le corps s'ouvre sur un sous-titre « ### ». CHAQUE MARQUEUR APPARAÎT EXACTEMENT UNE FOIS — ne JAMAIS les doubler « pour aider l'extraction » : un doublon casse la recherche du couple exact (vécu en 081, la chaîne s'est arrêtée en fail-closed alors que la proposition était bonne).

I5. PERTINENCE ET EFFICACITÉ (04/12/2026, consigne Christophe) : le bilan évalue le fil par rapport à la FINALITÉ du programme — produire des connaissances sur les structures neuronales et leurs mécanismes (axes du PROGRAMME.md : crédit synaptique, organisations neuronales / méta-apprentissage, protection dans les poids, contenu vs accès) — pas sur l'instrumentation du laboratoire pour elle-même (vérificateurs, audits de registre, chemins de lecture, déterminisme du bac à sable...). Un fil d'instrumentation qui tourne depuis 2 missions ou plus sans servir la finalité est une impasse : la proposition 159 doit soit REVENIR AU FOND (une structure, un mécanisme, une propriété testable), soit clore le fil et en ouvrir un neuf — jamais un affinage supplémentaire de l'instrument. La proposition déclare en UNE PHRASE EXPLICITE en quoi elle sert la finalité (« cette mission sert la finalité parce que... ») ; sans cette phrase, elle n'est pas SOUTENUE.

I4. DÉCISION P1 sur sa propre ligne, jamais en gras, au format EXACT « DECISION P1 : <un seul de SOUTENUE | REFUTEE | NON_CONCLUANTE | NON_TESTEE | INVALIDE_METHODOLOGIQUEMENT> — justification » (écrire le verdict choisi, jamais le mot « VERDICT » ni les chevrons) — SOUTENUE si la proposition 159 est écrite, complète, son novelty-check sourcé (au moins deux sources citées), et sa pertinence justifiée (I5) ; NON_CONCLUANTE sinon, avec ce qui manque. Pièce FERMÉE produite dans tous les cas (marqueurs exacts).

### Hors périmètre

Exécution d'expérience, soumettre_developpement, nouvelle hypothèse (interdiction mécanique), dépenses externes.

## Ce que vous avez à faire

1. **Bilan** (I1) : lire les synthèses vivantes et l'inventaire — l'état réel, pas un souvenir.
2. **Novelty-check** (I2) : chercher_web + proposer_ressource pour chaque candidat finaliste. Écarter ou recadrer tout fil déjà tranché par la littérature.
3. **Désigner la suite** avec sa justification : quel fil, pourquoi maintenant, quel critère de clôture, ce que le novelty-check a établi (déjà connu vs ouvert vs écarté sans preuve), et EN QUOI le fil sert la finalité du programme (I5 — pertinence et efficacité : un fil d'instrumentation sans lien au fond est une impasse à clore, pas à affiner). Un fil déjà clos ne peut pas être reproposé sans argument nouveau.
4. **Écrire la proposition 159** (I3) — c'est elle que l'enchaîneur lancera. Son corps DOIT être encadré par `<!-- DEBUT PROPOSITION -->` et `<!-- FIN PROPOSITION -->` (marqueurs seuls sur leur ligne) : l'enchaîneur découpe dessus.
5. **DECISION P1** (I4) puis **pièce fermée** : marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). La proposition 159 fait partie de la pièce.

## Contraintes

Quota de développement : 0 pour cette session de décision. Hypothèses : aucune nouvelle. Le rapport final contient le livrable complet ET fermé, ET la décision P1.
