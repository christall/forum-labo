# Mission006 — Importance par connexion, premier essai avec exécution réelle

## Intention
Première session du thème `labo-autonome` (jumeau de `recherche-ia`, qui reste
l'organisation manuelle de référence pour comparaison). Même horizon de recherche
(unités et organisations neuronales, apprentissage/raisonnement général, aucune
architecture présupposée) et même lignée scientifique que les cycles 1-5 — mais
vous disposez maintenant d'outils d'exécution réelle (voir « Accès » ci-dessous).

## MODÈLE CANONIQUE
### Question exacte
> Une information par connexion apporte-t-elle une meilleure préservation qu'une
> simple modulation par activité ou déplacement, à acquisition nouvelle comparable ?
### Invariants
I1. Les codes et cibles des essais sont imposés ; aucune représentation ni autonomie
    générale n'est apprise.
I2. Toute règle d'importance ou de protection doit déclarer le signe de convention
    qu'elle utilise AVANT tout calcul — l'ambiguïté de signe du cycle 5 (forum005) ne
    doit pas se répéter sans contrôle explicite.
I3. Un hyperparamètre (eta, seuil, taux) ne change pas sans justification écrite ;
    partir de eta=0.05 (valeur du banc commun), le changer est un changement de
    protocole, pas un réglage libre.
I4. Un facteur aléatoire uniforme n'est pas, par défaut, de même distribution qu'un
    facteur appris — toute comparaison entre les deux doit le démontrer, pas le
    supposer.
I5. Les conclusions distinguent données calculées, propriété analytique, hypothèse et
    protocole non exécuté.
### Hors périmètre
- Catalogues d'outils, revendications de découverte cérébrale ou d'intelligence
  générale, exécution du « grand plan SI-correct » refusé au cycle 5 tel quel.

## Accès — NOUVEAU par rapport aux cycles 1-5 : exécution réelle disponible
Vous disposez de deux outils réels, pas d'une simulation :
- `demander_experience` : relance un script déjà relu dans `banc/` (ex.
  `plasticite.py`, `protection_apprise.py`, `interference_partage.py`,
  `audit_importance.py`) avec de nouveaux paramètres déclarés. Isolé (réseau coupé,
  ressources bornées), résultat et manifeste SHA256 renvoyés directement.
- `soumettre_developpement` : demande du code NEUF à un agent de développement
  externe. Ce code passe par un contrôle mécanique (imports autorisés, écriture
  bornée à son dossier) puis le même bac à sable avant toute exécution — vous
  recevez le résultat, jamais un code à exécuter vous-même.
Règles pour cette première session réelle : n'utilisez ces outils que pour une
question précise, décidée collectivement au tour 2, pas en exploration libre. Un
essai refusé par le contrôle mécanique ou qui échoue à l'exécution n'est PAS un
échec de la mission — c'est une information à analyser comme telle. Ne prétendez
jamais avoir exécuté quelque chose que vous n'avez pas réellement demandé via ces
outils, et ne recopiez pas un résultat d'outil en l'attribuant à une « lecture »
des données — c'est une exécution, pas une inspection.

## Rappels méthodologiques du cycle 5 (analyse locale du forum005, à ne pas répéter)
Avant tout essai basé sur l'importance d'une connexion : le signe de la mise à jour
(gradient de perte vs direction de descente) est ambigu tant qu'il n'est pas
explicité — vérifiez-le avec `demander_experience` sur `audit_importance.py` avant
de construire une règle dessus. Un facteur uniforme aléatoire renouvelé à chaque pas
n'est pas équivalent à un facteur fixe permuté. Un témoin à spectre conservé exige
une transformation appropriée (ex. conjugaison orthogonale), pas une modification
indépendante des coordonnées.

## Trois tours
Tour1 : chacun propose une interprétation de la question ou un essai décisif,
en précisant s'il nécessite `demander_experience` (script existant + nouveaux
paramètres) ou `soumettre_developpement` (code neuf) — pas d'appel d'outil au
tour 1, seulement la proposition.
Tour2 : le forum choisit AU PLUS un essai à exécuter réellement (via l'outil
approprié), avec son signe de convention explicite et son budget d'information
déclaré. Discuter le résultat obtenu.
Tour3 : bilan du Critique — fiable/plausible/invalide/recalcul requis, ce que
l'essai réel a montré ou non montré, budget et coût réels (modèles + outil de dev),
une question suivante. Le Critique n'est pas autorité finale ; ses affirmations
doivent être testables.

Réponses ≤450 mots, FIN_CONTRIBUTION. Dernier Critique ≤650 mots. Le coordinateur
local vérifie le résultat réel après coup — ce n'est pas une confirmation
automatique de validité scientifique.
