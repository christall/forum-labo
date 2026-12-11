# Mission 153 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (153)

### Question exacte

> Sur un banc scalaire à budget d'état compté, la forme temporelle de l'état intermédiaire (exponentielle vs cascade multi-états à capacité égale, déclencheur identique) change-t-elle la rétention mesurée dans la queue de la trace (délais ≥ 1–3 τ), à acquisition de tâche 2 appariée ?

**Invariants**
1. **Formes par équations, jamais par étiquette** : chaque bras défini par ses équations au contrat ; « trace », « cascade », « CET » ne sont que des commentaires (homonymie documentée : CET 2506.14598 = cascades biochimiques ; Fusi 2005 = consolidation).
2. **Budget d'état compté des deux côtés** : `n_scalaires_etat__<bras>` déclaré et émis ; « capacité » signifie exactement *nombre de scalaires d'état*, ni plus ni moins.
3. **Scalaires factices déclarés** (correction B, Critique t7) : pour le bras apparié, chaque scalaire d'état est déclaré « mis à jour » ou « jamais mis à jour » au contrat, et une métrique d'attestation (`scalaire_vivant__<i>`) est émise ; un scalaire jamais lu invalide toute conclusion d'équivalence.
4. **Déclencheur identique et attesté** entre bras ; la trace doit être effectivement lue dans la mise à jour (métrique d'attestation).
5. **Fenêtre de discrimination fixée AVANT exécution** : métriques de trace échantillonnées au moins à 1 τ et 3 τ ; une comparaison à t ≪ τ est triviale par construction.
6. **« Rétention » = métrique d'apprentissage** (correction A) : la variable dépendante est la performance sur la tâche 1 mesurée **après** la phase qui pourrait éroder la trace. Les métriques de trace aux délais 1–3 τ sont des **médiateurs d'état**, jamais la rétention ; aucune métrique d'état n'est citée comme rétention.
7. **Appariement d'acquisition de tâche 2 déclaré comme métrique** (correction C, R178) : `acquisition_t2__<bras>` émis ; un écart de rétention n'est interprétable que si l'acquisition est appariée à un seuil pré-déclaré.
8. **Seuil d'indistinguabilité pré-déclaré** : graines (k ≥ 5), métrique, seuil numérique, écrits au contrat avant exécution ; si les trois bras donnent des métriques identiques, une explication mécanique est exigée avant toute conclusion d'équivalence.
9. **Comparaison par graine**, appariée, unité = graine.
10. **Relire Shouval & Kirkwood 2025** (DOI 10.1016/j.conb.2025.102978) avant d'affirmer l'ouverture du fil ; si l'intégral contient une comparaison appariée de formes, recadrer la revendication sur ce qui reste ouvert (granularité, coût, interaction).

**Hors périmètre** : fil importance (clos, motif R178/R179) ; instrumentation ; Singh & Sutton 1996 (non lue) ; toute revendication sur le SENS du découplage trace/déclencheur (établi hors labo).

**Ce que vous avez à faire** : (1) lire les synthèses vivantes et l'inventaire ; (2) relire Shouval & Kirkwood 2025 ; (3) `proposer_hypothese` puis rédiger le contrat 10 points embarquant les invariants 1–9 ; (4) `soumettre_developpement` (code nouveau, `_labo` importé, argparse pour chaque bras/valeur/témoin, attestations de phases) ; (5) conclure sur les seules expériences EXPERIMENT_VALID, avec le seuil pré-déclaré.

**Contraintes** : quota de développement selon la configuration de session ; chaque variable manipulée et chaque témoin doit être un argument argparse réellement lu ; ne pas conclure si les trois bras donnent des métriques identiques sans explication mécanique (paramètre mort / sous le seuil / équivalence réelle).
