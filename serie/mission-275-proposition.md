# Mission 275 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Le prototype memoire-test peut-il améliorer la rétention de la tâche répétée (retention_tache_suivie) en RÉPARTISSANT sa capacité 12 par tâche plutôt qu'en changeant la politique d'éviction, à budget total constant et mesuré après le rejeu ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_prototype("memoire-test")` (référence **v002**, registre append-only, protocole **p002** lu au runner) et `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro. Dernier point d'état connu : v003/v004/v005 `evaluee`, aucune promue, référence v002. La doc PROTOTYPE.md est PÉRIMÉE (dit « 16 bits, 3 tâches ») : seule le protocole p002 lu au runner fait foi.

I2. NOVELTY-CHECK DÉJÀ FAIT (ne pas le refaire) : le levier visé — allocation de capacité PAR TÂCHE sous budget total borné, distincte de la politique d'éviction — est documenté par CORE (arXiv:2402.01348, [CLAIM_SUPPORTE] : « adaptive quantity allocation … replay buffer allocation for each task »). Statut honnête : **une seule œuvre** appuie ce claim (deux états de la même publication) ; la mission ne doit pas présenter cela comme deux travaux indépendants. Ce qui n'est PAS établi : si ce levier fonctionne sur des motifs binaires à table de paires sous p002 (5 tâches, capacité 12, bruit 2 bits) — c'est précisément ce que la mission teste.

I3. RÉGIME (A) DÉVELOPPEMENT DÉCLARÉ. Pas de contrat en 10 points, pas de statistique : la candidate v006 est comparée à la référence v002 par les **deltas mécaniques du runner** sur p002 inchangé (mêmes seeds [0,1,2], même rejeu_plan [[2,1],[3,1]], même capacité totale 12). Le runner ne calcule ni IC ni test : écrire « apparié aux mêmes graines » sans cette réserve serait un abus de vocabulaire statistique. Un delta du runner n'est pas un résultat scientifique opposable ; aucune conclusion de la mission ne se marque en résultat d'hypothèse ou d'expérience.

I4. LA CANDIDATE (soumettre_candidature, interface canonique creer/apprendre/repondre/etat_vers/etat_depuis conservée) : réserve dédiée à la tâche 1 (celle que le rejeu_plan répète aux étapes 2-3), le reste de la capacité partagé entre les autres tâches, **somme effective des capacités = 12** — une réserve qui porterait le total à 13 est un confondant de budget et invalide l'attribution à la répartition. La candidate doit **écrire dans les métriques la capacité totale effective** et **attester la phase** de mesure de `retention_tache_suivie` (mesurée APRÈS les phases de rejeu 2 et 3 ; sur v002 l'intra-version montre rts −1.00, donc la métrique bouge à ce moment-là — bon signe, à re-vérifier dans le code exécuté). Métriques primaires seules : `acquisition` et `retention_tache_suivie`. **Ne pas conclure** sur `cout` (sens contradictoire, R270) ni sur `retention` (artefact de formule, R266) ; `generalisation` est rapportée sans être décisionnelle.

I5. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE, NON DISCRET : si `retention_tache_suivie(v006) < 0.75 + 2/12` mesurée post-rejeu **OU** `acquisition(v006) < 0.98`, alors l'axe « répartition de capacité par tâche » est clos **NÉGATIF PROPRE** et le verrou nommé est la **capacité TOTALE** (p003, capacité 16), pas la répartition. Si le gain est porté par une seule graine sur trois, le dire et ne pas conclure à un gain robuste. Si `retention_tache_suivie(v006) ≥ 0.75 + 2/12` avec `acquisition ≥ 0.98` sur les trois graines, l'axe est **positif exploratoire** (régime A) et une qualification en régime C (contrat, témoins, statistique) devient le successeur.

I6. ANOMALIES À SIGNALER COMME TELLES, PAS COMME RÉSULTATS : toute précision hors [0,1] ; `cout` non entier ; capacité effective ≠ 12 ; mesure de rts prise avant le rejeu. Une valeur d'ordre de grandeur surprenant se signale comme suspecte.

I7. FINALITÉ (I5 du programme) : **cette mission sert la finalité parce que** retenir une compétence sous une ressource mémoire bornée est une compétence fonctionnelle du prototype apprenant (AMBITION.md), et non de l'instrumentation — elle mesure une capacité du prototype, pas la qualité d'un instrument.

### Hors périmètre

Nouvelle hypothèse (interdiction mécanique), contrat en 10 points, statistique inférentielle, toute conclusion sur `cout` ou `retention`, modification du protocole p002 (capacité totale, seeds, rejeu_plan, tâches), création d'un second prototype, correction des bancs certifiés de l'étape 1.

### Ce que vous avez à faire

1. `lire_prototype("memoire-test")` : confirmer référence v002, protocole p002 réel, registre append-only. `inventaire_experiences` : vérifier qu'aucune expérience ne manipule déjà une capacité par tâche.
2. `soumettre_candidature("memoire-test", …)` : réserve dédiée à la tâche 1, somme des capacités = 12, métriques `capacite_totale_effective` et attestation de phase de mesure de rts post-rejeu.
3. Relire le résultat du runner : deltas vs v002, **valeurs par graine** pour `acquisition` et `retention_tache_suivie`.
4. Vérifier dans le code exécuté (pas dans la prose) les trois contrôles : rts mesurée après rejeu 2-3 ; somme des capacités = 12 ; pas d'anomalie d'ordre de grandeur. Un contrôle non attesté rend la comparaison non interprétable — le dire.
5. Appliquer le critère de clôture I5 et écrire la suite (p003 capacité 16 si NÉGATIF PROPRE).

### Contraintes

Quota de développement : les soumissions de candidature comptent sur le même compteur que `soumettre_developpement` (vérifier avec `verifier_fait_interface(quota_soumissions)` avant de soumettre) ; une seule candidate, pas de re-soumission du même code sans raison nouvelle. Régime (A) : aucune exigence de contrat ni de statistique, mais **aucun résultat exploratoire ne se présente comme une preuve qualifiée**. Format des résultats déclarés : toute affirmation de résultat sur une hypothèse ou une expérience s'écrit uniquement sous forme marquée — `##H<id>#CONFIRMEE#` ou `##H<id>#REFUTEE#`, `##E<id>#VALID#` ou `##E<id>#INVALID#` — le gate vérifie le fait au registre et rejette un marqueur sans preuve ; une affirmation non marquée n'est pas opposable. Écrire les identifiants d'exemple avec `<id>` littéral, jamais un vrai numéro. Rapporter la déclaration d'un autre agent se fait en clair, sans marqueur.
