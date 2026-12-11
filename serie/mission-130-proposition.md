# Mission 130 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (130)

### MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Dans un banc qui lit ses propres artefacts, quelle cause parmi quatre candidates (artefact absent/mal nommé, chemin mal résolu, comptage avant lecture, fenêtre de relecture) est mesurée fausse, avec prédiction littérale de la valeur résolue ?

**Invariants** :
- **I1.** Le banc mesure l'état du chemin (`parent_existe`, `dossier_resolu_existe`, `fichier_existe`) AVANT toute boucle de lecture et déclare ces métriques décisives au contrat (R137).
- **I2.** Chaque valeur contrastée de la variable de chemin déclare au contrat une prédiction littérale sur la valeur RÉSOLUE attendue ; l'écart prédiction/mesure est une métrique (R138).
- **I3.** Le contrôle relit le code exécuté avec `voir_code=true` et vérifie que la valeur utilisée dans la résolution est celle de la grille (R139).
- **I4.** Chaque métrique décisive est nommée une à une dans un appel `lire_resultats` dédié (R131), avec un nom unique par cellule (R129).
- **I5.** **Critère de clôture** : tout verdict rendu clôt le fil. Un 130 qui ne rend AUCUN verdict tranché — y compris INVALIDE_METHODOLOGIQUEMENT — clôt le fil aussi. Le plan B de 131 est pré-spécifié : consolidation des 49 EXPERIMENT_VALID (méta-analyse de reproductibilité), pas un quatrième affinage.
- **I6.** **Critère de réfutation** : si les métriques d'état montrent `parent_existe=true` et lecture réussie sur la valeur contrastée attendue, la cause « artefact absent » est réfutée et la cause restante est désignée par élimination.

**Hors périmètre** : nouvelle hypothèse, dépenses externes, exécution hors banc, dépôt dans `banc/`.

**Ce que vous avez à faire** :
1. Lire l'inventaire (`inventaire_experiences`) et les synthèses vivantes.
2. Écrire un banc `_candidat.py` qui, pour chaque valeur contrastée de la racine (`experiences_labo` relatif, chemin absolu, racine fausse), mesure les quatre métriques d'état AVANT la boucle, les écrit dans `metrics.json` sous des noms uniques, et confronte la valeur résolue à la prédiction du contrat.
3. Soumettre avec un contrat en 10 points, phases attestées, poids concernés en liste de noms Python, témoins (racine fausse = valeur mécanique).
4. Relire le code exécuté avec `voir_code=true` et publier les métriques par appel dédié.

**Contraintes** : quota de développement : **deux (2) soumissions maximum** ; toute re-soumission après échec de sonde exige un diagnostic NOUVEAU (R128), sinon refus. Quota d'exécution : ≤ 10 sous plafond. Aucune nouvelle hypothèse hors registre.
