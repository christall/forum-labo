# Mission 078 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (078)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Le rejeu à entrées i.i.d. (pseudorehearsal) et l'attraction vers une cible nulle sont-ils deux mécanismes distincts de protection contre l'oubli catastrophique, à volume de présentations apparié et couverture de mise à jour contrôlée ?

**Invariants** :
- **I1.** Base factuelle : exp 234 et 235 sont les seules EXPERIMENT_VALID du fil (vérifié par inventaire du 30/11) ; le « contenu nul » de 076 est une attraction cible-nulle (entrée `zeros_like`, cibles zéros, aucun tirage aléatoire), pas du pseudorehearsal — constat de lecture de code.
- **I2.** Novelty-check fait en 077 : face pseudorehearsal documentée (Robins 1995) ; face attraction-cible-nulle : **aucune source trouvée** après recherche dédiée — absence d'émergence, non preuve d'inexistence ; trou assumé.
- **I3.** Appariement : phase d'acquisition identique pour tous les bras ; compte de présentations de rejeu identique **entre les bras qui rejouent** (`pseudorehearsal`, `cible_nulle`) ; `gele` et `no_replay` sans rejeu, par définition de témoin. Couverture = fraction de paramètres ayant reçu **au moins une mise à jour non nulle pendant** la phase de rejeu (masque accumulé par OU logique sur les pas de mise à jour), mesurée et déclarée par bras avant toute comparaison.
- **I4.** Bande de bruit : [min, max] inter-graines du bras `gele`, **calculée avant** lecture des bras expérimentaux ; plancher explicite, jamais arbitre unique. Contraste principal : apparié par graine `cible_nulle` vs `no_replay`.
- **I5.** Aucune métrique de rétention calculée avant l'étape qui pourrait l'altérer : mesure après la phase de rejeu du bras concerné.
- **I6.** Sourçage et limites : (a) Robins 1995 [SOURCE_LUE en 077] pour « feeds itself random inputs » ; le support d'échantillonnage des entrées est un choix non sourcé, à déclarer. (b) attraction cible-nulle : aucune source trouvée ; French 1999 existe (DOI 10.1016/S1364-6613(99)01294-2) — existence seulement, contenu non lu, ne pas le citer pour un contenu.

**Hors périmètre** : nouvelles hypothèses au-delà de celle désignée ; conclusions sur σ ou sur l'organisation acquise (fils A2/σ non exécutés) ; géométrie ou taille de réseau comme variable.

**Ce que vous avez à faire** : (1) lire Robins 1995 (support d'échantillonnage) et French 1999 (cadrage de la face « cible nulle ») ; (2) écrire un banc à quatre bras — `gele`, `no_replay`, `pseudorehearsal` (entrées i.i.d.), `cible_nulle` (entrée nulle, cible nulle) — acquisition identique, rejeu apparié entre bras qui rejouent, graines appariées ; (3) mesurer la couverture de mise à jour par bras (masque OU sur les pas), puis la rétention sur clés stockées et non stockées ; (4) rapporter la bande `gele` avant les contrastes.

**Contraintes** : quota de développement limité à 3 soumissions pour la session ; aucune nouvelle hypothèse hors celle désignée ; ne pas conclure un soutien ou une réfutation sur des métriques identiques entre bras sans expliquer le paramètre réellement lu.
