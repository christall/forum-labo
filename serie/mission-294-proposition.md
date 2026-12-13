# Mission 294 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (294)

### Question exacte

> Une version candidate de `memoire-test` publiant une rétention à dénominateur FIXE par tâche produit-elle une version pareto-améliorante vs v007 sous p002, et l'écart départage-t-il « artefact d'ensemble croissant » et « oubli réel » ?

### Invariants

I1. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE. (a) Lire `lire_prototype('memoire-test')` et résumer en une phrase ce que la doc dit de la rétention et du plafond du 1-PPV. (b) Lire le code de référence accessible (`historique/v007/code.py`) pour établir **comment** la rétention de la candidate sera calculée : sur quel ensemble, croissant ou fixe, à quel moment. (c) `chercher_web` + `proposer_ressource` sur la question testée et écrire le verdict en **distinguant deux niveaux** : la **convention de mesure** (rétention par tâche sur l'ensemble de test de la tâche, matrice R_{i,j}) est **déjà établie** par la littérature — au moins une [SOURCE_LUE] avec son contenu résumé en une phrase ; l'**effet du changement d'instrument sur ce prototype plafonné** est **ouvert**. Si un agent conclut « déjà établi » sans distinguer ces deux niveaux, il annule la mission par erreur : la mission porte sur le second niveau seulement.

I2. ANTI-RE-MESURAGE ET ANTI-BRIQUE-ISOLÉE. La mission ne re-mesure aucun contraste déjà tranché (politique d'écriture close par v013 ; fil instrumentation clos). Elle produit **une nouvelle version candidate** (le code change) via `soumettre_candidature` ; une variante de banc ou de paramètres sans modification de `code.py` n'est pas recevable.

I3. LECTURE/DOCUMENTATION DU RUNNER. `verifier_fait_interface('ou_sont_les_scripts')` puis tentative de lecture du runner p002 pour établir si `motifs_par_tache`, `capacite`, `bruit_bits`, `dim` sont lus depuis le JSON ou codés en dur. Si le runner n'est pas lisible par les agents, la mission **le documente comme ignorance explicite** (ce n'est pas un échec) et poursuit : la rétention à dénominateur fixe est calculée **dans `code.py`** comme métrique interne, sans réécrire le runner ni le protocole.

I4. MESURE ET CONTRÔLES. Par graine [0,1,2], publier : (a) les métriques du **runner** (comparables à v007) ; (b) la rétention **interne à dénominateur fixe**, avec l'**identité de l'ensemble évalué** déclarée (graine, bruit, nombre de motifs) — sans quoi l'écart à v007 est un écart entre deux instruments (défaut type R295) ; (c) acquisition et généralisation. Contrôles obligatoires : (i) **round-trip** `etat_depuis(etat_vers(p))` vérifié avant toute mesure ; (ii) **témoin** : mêmes mesures sur v007 non modifiée, pour établir que l'écart n'est pas un artefact de banc ; (iii) **contrôle de plafond** : si l'état vierge atteint 1.0 sur la tâche cible, la mesure est déclarée non interprétable et ne fonde aucun verdict. **La rétention interne (b) est une OBSERVATION, jamais un support de promotion** : le verdict pareto repose sur les seules métriques du runner (a), conformément à la doc (« le runner est la SEULE source de vérité »).

I5. RÉGIME ET VERDICT. Régime **A (développement)**, pas C : pas de contrat de qualification, mais la règle de promotion mécanique du prototype s'applique (gain ≥ seuil relatif sur au moins une métrique, aucune dégradation au-delà du seuil ailleurs). Le verdict doit **départager explicitement** deux issues pour la décroissance observée : (i) artefact de dénominateur (rétention fixe ≈ constante alors que la rétention du runner décroît) ; (ii) oubli réel (rétention fixe décroît aussi). Une rétention fixe **plus haute** n'est **pas** une preuve d'absence d'oubli. Si la candidate n'est pas pareto-améliorante, c'est un **verdict négatif propre** et le fil est clos, non prolongé.

I6. PÉRIMÈTRE DÉCLARÉ ET CLÔTURE. La mission **déclare** qu'elle ne lève pas le plafond d'acquisition (problème distinct : tâches trop faciles, que la doc prescrit de durcir) et que sa clôture **ne vaut pas verdict sur le transfert**. Le fil est clos si : (a) candidate non améliorante ; (b) rétention interne non implémentable dans `code.py` sans toucher runner/protocole ; (c) contrôle de plafond non interprétable. Dans ces cas, publier le verdict et ne pas reproposer sans argument sourcé nouveau.

### Hors périmètre

Exécution de banc hors runner, nouveau protocole p003, modification du runner, fil « transfert à levier calibré » (non lancé : ni levier ni paramètre prouvés disponibles), nouvelle hypothèse hors cycle, dépenses externes.

### Ce que vous avez à faire

1. Étudier (I1) : lire le prototype, lire le calcul de rétention dans `historique/v007/code.py`, chercher_web + proposer_ressource, écrire le verdict d'antériorité en deux niveaux (convention établie / effet ouvert).
2. Documenter la lisibilité du runner (I3) — ignorance explicite acceptée.
3. Soumettre **une** `soumettre_candidature('memoire-test', ...)` implémentant une rétention interne à dénominateur fixe, interface canonique conservée.
4. Évaluer via le runner p002 (graines [0,1,2]) et publier (a)(b)(c) avec les trois contrôles et l'identité de l'ensemble.
5. Rendre le verdict I5 (artefact vs oubli réel) et, si pareto-améliorante sur les métriques du runner, demander la promotion avec motif.

### Contraintes

- Quota de développement : 1 `soumettre_candidature` (et au plus 1 `soumettre_developpement` pour un banc de contrôle, avec contrat en 10 points). Le nombre réel est affiché par le système ; ne pas le présumer.
- Aucune hypothèse nouvelle hors cycle ; aucune modification du runner ni du protocole p002.
- Toute affirmation de résultat s'écrit uniquement sous forme marquée (`##V<id>#EVALUEE#`, `##E<id>#VALID#`/`INVALID`, `##H<id>#CONFIRMEE#`/`REFUTEE#`) et seulement si le registre la soutient ; une affirmation non marquée n'est pas opposable.
- Cette mission sert la finalité parce qu'elle rend interprétable la métrique de conservation sur laquelle reposera toute mesure d'apprentissage tirant parti du passé (AMBITION.md §7) ; sans dénominateur déclaré, deux explications restent confondues et aucune ambition d'IA apprenante durable ne peut s'appuyer dessus.
