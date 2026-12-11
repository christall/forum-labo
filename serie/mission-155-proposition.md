# Mission 155 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (155)

### Question exacte

> À parcimonie et structure de réseau fixées, une synapse à k états internes structurés en cascade diffère-t-elle d'une synapse à k états non structurés, à nombre de paramètres strictement compté, sur la rétention d'une trace une fois acquisition et dépôt appariés entre bras ?

### MODÈLE CANONIQUE DE LA MISSION
**Question exacte** :
> À parcimonie et structure de réseau fixées, une synapse à k états internes structurés en cascade diffère-t-elle d'une synapse à k états non structurés, à nombre de paramètres strictement compté, sur la rétention d'une trace une fois acquisition et dépôt appariés entre bras ?

**Invariants** :
- I1. État = sources vivantes : SYNTHESE-TECHNIQUE.md, SYNTHESE-BANALISEE.md, inventaire_experiences avant toute conclusion.
- I2. Novelty-check sourcé avant désignation (deux [SOURCE_LUE]/[CLAIM_SUPPORTE]) ; un fil déjà tranché n'est testé que sur ses conditions, jamais sur le seul sens de l'effet.
- I3. Corps encadré par les marqueurs exacts DEBUT/FIN PROPOSITION, chacun une seule fois.
- I4. Décision P1 sur sa propre ligne au format exact ; pièce fermée produite.
- I5. Pertinence : cette mission sert la finalité parce qu'elle teste un mécanisme de crédit synaptique — à coût d'états compté et conditions contrôlées, la structure des transitions porte-t-elle une trace ? — axe du PROGRAMME, pas un instrument du labo.
**Invariants de mesure (M)** :
- M1. `structure ∈ {cascade, non_structurée}` et `k ∈ {2,3}` : variables manipulées, argparse, écrites par bras dans metrics.json (jamais de constante en dur — défaut de 297).
- M2. Bras `non_structurée` à même k et même nombre de paramètres (transitions dégénérées) ; sans lui, l'écart ne conclut que sur le nombre d'états.
- M3. `etat_depose_fin_acquisition` mesurée À LA FIN de l'acquisition, AVANT l'interférence ; `acquisition_t2` covariable d'appariement (R178).
- M4. `retention_t1` mesurée APRÈS l'interférence (R180).
- M5. Réponse séparée état persistant / apprentissage ; quantité testée = **différence de logs par graine, log(A) − log(B) = log(A/B)**, définie si A>0 et B>0 — jamais log(A−B).
- M6. Clôture BIDIRECTIONNELLE : IC bootstrap apparié excluant 0 → effet ; contenant 0 avec largeur < **0,10 en log-ratio** (seuil CONVENTIONNEL, sans dérivation sourcée — assumé comme pré-déclaration) → non-écart à cette résolution ; sinon non concluant (puissance). Unidirectionnel interdit.
- M7. Sorties négatives : « non détecté(e) à la résolution k∈{2,3} » (R172) ; re-seed par cellule préservé (R182).
- M8. Appariement EFFECTIF : `|Δ acquisition_t2| < 0,05 × MSE_moyenne` par graine, où **MSE_moyenne = moyenne des acquisition_t2 des deux bras de la paire à (τ, graine) fixé, calculée avant toute exclusion** ; paire exclue et signalée sinon ; conclusion conditionnée ; si le dépôt diffère, l'écart de rétention est **non interprétable séparément du dépôt**.
- M9. Budget VÉRIFIÉ par métrique (R180) : `n_parametres__<bras>` et `n_scalaires_etat__<bras>` émis et contrôlés égaux entre bras à k fixé.
- M10. Domaine du log : log appliqué seulement si toutes les valeurs > 0 ; valeur ≤ 0 déclarée brute, graine exclue du test log et signalée.
- M11. **Parcimonie FIXÉE ET OPÉRANTE** : `parcimonie` en argparse, valeur unique sur toute la grille, émise, ET relecture obligatoire du `_candidat.py` exécuté (`lire_resultats(voir_code=true)`) démontrant qu'elle influence le générateur de patterns avant la première mesure. Paramètre inerte ⇒ conclusion bornée à « parcimonie non opérante », jamais « à parcimonie fixée ».
- M12. **Structure de réseau fixée = définition opérationnelle** : même générateur de patterns, même encodage entrée→états, même protocole d'interférence pour les deux bras ; toute différence est un facteur confondu à déclarer.
- M13. Piste à vérifier, non probante : abstract COSYNE 2007 (labo Kempter, URL connue, PDF **non ouvert**) revendiquerait « transitions sérielles > croisées » ; lecture PDF + recherche de la publication compagnon = première tâche. Ne peut ni fonder ni clore l'OUVERT.
**Hors périmètre** : instrumentation du labo ; reprise du fil trace/déclencheur 151–153 (anti-entonnoir I2) ; dépenses externes.
**Ce que vous avez à faire** : (1) lire l'intégral de **Leibold & Kempter 2007 (PMID 17490993)** et de **Rubin & Fusi 2007 (PMC2525933)** ; Fusi 2005 (PMID 15721245) est un extrait rapporté, non relu — le traiter comme tel ; ouvrir le PDF COSYNE (M13) et chercher la publication compagnon avant de conclure à la vacuité ; (2) rédiger le contrat 10 points (témoins paramètre+valeur, phases dans l'ordre réel avec poids, moments de mesure, seuils M6/M8/M10, définition M12, preuve M11) ; (3) décompter : 1 principale + 4 contrastées + 2 témoins = 7 ≤ 10 ; (4) soumettre via soumettre_developpement ; (5) ne conclure que sur les métriques émises par une expérience EXPERIMENT_VALID ; (6) si M11 s'avère irréalisable sur le code disponible, déclarer la mission NON TESTABLE dans ce régime et le consigner — ne pas maquiller un paramètre inerte.
**Contraintes** : quota de développement de la session en toutes lettres (chaque appel atteignant l'agent de développement compte) ; aucune nouvelle hypothèse hors registre ; verdicts uniquement sur EXPERIMENT_VALID — 298 (INVALID) n'étaye rien.
### Novelty-check (statuts R175)
- **ÉTABLI (sens)** : TD à remplacement non biaisé (Singh & Sutton 1996) ; **des synapses complexes allongent la durée de mémoire sous contrainte de parcimonie limitée** (Rubin & Fusi 2007, [CLAIM_SUPPORTE]).
- **CONTESTÉ** : le nombre optimal d'états n'est pas absolu — il dépend de la parcimonie (Leibold & Kempter 2007, [CLAIM_SUPPORTE]).
- **OUVERT (borné)** : contraste **à k et paramètres comptés dans la synapse, structures appariées, parcimonie opérante, dépôt/acquisition appariés, rétention mesurée après interférence** — absent de nos lectures (absence ≠ vacuité). Non proposé : le seul sens « plus d'états prolonge ».
