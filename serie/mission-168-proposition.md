# Mission 168 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (168)

### MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Un banc à deux tâches peut-il être rendu mécaniquement interprétable — gradient d'importance relu dans la boucle de mise à jour, budget de scalaires d'état dérivé de la structure effectivement itérée et rendu des deux côtés, état de la normalisation de rejeu déclaré et attesté, témoin nommé et exécuté à métriques de suffixe distinct — de sorte que tout écart ultérieur entre rejeu contingent et importance paramétrique soit attribuable au mécanisme et non à l'instrument ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES : lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences` DANS LE MÊME TOUR que toute affirmation de statut (R197). Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. L'OBJET EST L'INSTRUMENT, PAS L'EFFET. Aucune conclusion sur le sens ou la taille de l'interaction rejeu × importance n'est recevable : la puissance n'est pas établie. Le livrable est un banc dont la validité se lit dans le code exécuté.

I3. SEPT CONTRÔLES DE VALIDITÉ, inscrits au contrat et attestés dans le code : (1) toute métrique de rétention/`old_mse` est mesurée APRÈS la phase érosive et après la mise à jour des poids (R191) ; (2) le gradient d'importance est RELU dans la boucle de mise à jour des poids, pas seulement alloué/compté (R199) — le code montre la ligne de lecture ; (3) état de la normalisation du pas de rejeu, trois cas exclusifs : (i) normalisation appliquée ⇒ norme mesurée AU MOMENT de l'application de chaque pas et AGRÉGÉE sur la phase (moyenne ou max) ; (ii) normalisation non appliquée ⇒ métrique booléenne `normalisation_appliquee__<bras>` = faux et AUCUNE norme rendue ; (iii) une norme rendue sans être lue dans la mise à jour des poids ⇒ ÉCHEC de certification ; (4) le témoin `gele` a sa phase 2 neutralisée À PAS ÉGAUX, sinon il est invalide ; (5) `alerte_ordre_grandeur` est LUE par le vérificateur et porte sur un ordre de grandeur RELATIF (MSE comparée à la variance des cibles du même bras ou à `new_mse_brut` du témoin) — jamais un seuil absolu ; (6) chaque argument argparse déclaré est réellement lu, aucun `required=True` ; (7) tout bras de mécanisme exige au moins un témoin nommé, exécuté, dont les métriques portent un SUFFIXE DE BRAS DISTINCT dans `metrics.json` — vérifié dans l'artefact, pas au registre.

I4. BUDGET D'ÉTAT DÉRIVÉ DE LA STRUCTURE ITÉRÉE : `n_scalaires_etat__<bras>` est calculé à partir de l'objet effectivement itéré pendant la phase (longueur de la liste de rejeu, `len(table)`, nombre de scalaires de la matrice relue), JAMAIS d'une formule sur des constantes du module ; le code montre la ligne de calcul. Nom LITTÉRAL (précédent 299 : nom générique = INVALID). L'appariement rejeu ↔ importance est vérifié par ce comptage, pas supposé.

I5. NOVELTY-CHECK DÉJÀ FAIT (mission 167), à ne pas refaire : le principe de SI en ligne est établi (Zenke 2017, PMLR v70) ; l'écart entre méthodes dépend du budget mémoire (van de Ven & Tolias 2019, arXiv:1904.07734). Aucun de ces résultats n'est revendicable comme neuf ; aucun ne fournit un appariement en scalaires d'état des deux côtés avec gradient relu.

I6. CRITÈRE DE CLÔTURE, non tautologique (R188) : le banc est CERTIFIÉ si les sept contrôles sont attestés mécaniquement dans le code exécuté et l'artefact, et `n_scalaires_etat` égal entre les deux bras à mécanisme ; NON CERTIFIÉ sinon, avec le contrôle fautif nommé — c'est un résultat recevable. Critère de puissance distinct : si la variance inter-graines du témoin rend l'intervalle sur différences appariées structurellement incapable d'exclure zéro pour un effet plausible, le verdict est NON_CONCLUANTE POUR CAUSE DE PUISSANCE, jamais « effet nul ».

I7. HYPOTHÈSE DU REGISTRE : relire le statut de l'hypothèse 345 par `inventaire_experiences` AVANT soumission. Si elle est non tranchée, la référencer ; si elle est tranchée, `proposer_hypothese` est autorisé dans cette mission et la nouvelle hypothèse est référencée explicitement. Aucun `rattachement_hors_cycle`.

I8. PERTINENCE (I5 du programme) : cette mission sert la finalité parce qu'un banc où le gradient du mécanisme est prouvé relu et le budget d'état apparié est la condition d'existence de tout assemblage rejeu × importance, rejeu × plasticité ou rejeu × trace ; sans lui, aucune interaction mesurée n'est attribuable au mécanisme.

I9. ISSUE CONNUE, À NE PAS MASQUER : si l'appariement en scalaires d'état est arithmétique a priori (SI à 2 scalaires/poids par construction), le banc se réduit à un contrôle de comptage et I4 perd sa valeur discriminante. La mission le déclare dans son verdict au lieu de conclure à un succès vide.

### Hors périmètre

Conclure sur le sens ou la taille de l'interaction ; ajouter une structure neuronale nouvelle ; toute hypothèse géométrique (« petit réseau ⇒ intelligence ») ; dépenses externes ; reprise de bancs certifiés de l'étape 1.

### Ce que vous avez à faire

1. Lire les synthèses vivantes et l'inventaire (I1) et citer la fenêtre lue.
2. Écrire le contrat en 10 points AVANT `soumettre_developpement`, y inscrivant les sept contrôles (I3) et `n_scalaires_etat` des deux côtés (I4) ; relire le statut de 345 (I7).
3. Développer le banc : bras `contingent`, `importance`, `compose`, témoins `no_replay` et `gele` à pas égaux ; argparse sans `required=True` ; `import _labo` avec attestation des phases, métriques et graines.
4. Relire le code généré AVANT d'interpréter : moment de chaque métrique, relecture effective du gradient d'importance, état de la normalisation, compteur dérivé de la structure itérée, noms littéraux.
5. Rendre le verdict de certification, contrôle par contrôle, nommer le contrôle fautif s'il y en a un, et statuer sur I9.

### Contraintes

Quota de développement : 3 soumissions maximum dans la session (plafond du forum), chacune précédée de son contrat ; un contrat invalide ne consomme rien. Aucune conclusion d'effet. Maximum 450 mots par contribution. Termine par FIN_CONTRIBUTION.
