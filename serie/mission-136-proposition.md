# Mission 136 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (136)

**MODÈLE CANONIQUE DE LA MISSION**

**Question exacte** : Sur les artefacts EXPERIMENT_VALID du registre, un banc d'audit détecte-t-il par égalité profonde de valeur les écarts contrat↔metrics.json, un témoin injecté (contrat altéré) étant détecté, et les désaccords naturels registre↔artefact étant recensés sans exigence de prévalence ?

**Invariants** :
1. ÉTAT = SOURCES VIVANTES : lire les synthèses vivantes et `inventaire_experiences` avant toute conception ; réutiliser les acquis R151–R158, ne pas les redécouvrir.
2. JUGEMENT PAR VALEUR : conformité = égalité profonde `dict == dict` après `json.loads` entre contrat relu et metrics.json relu (R158) ; distinguer « relu par l'outil » et « calculé par le banc » (R152) ; `noms_absents_du_rendu` ne capte que les défauts, jamais les excès (R154/R155).
3. TÉMOIN INJECTÉ COMME VARIABLE : le bras `--alteration` prend au moins deux valeurs contrastées (`temoin`, `injectee`) ; sous `injectee`, une valeur d'une métrique déclarée est modifiée dans le contrat et la NON-détection falsifie le banc ; les désaccords naturels sont rapportés sans exigence de prévalence.
4. VALIDITÉ : seul EXPERIMENT_VALID est citable ; le rapport cite le dossier de run et les métriques par bras avec leur moment de calcul.

**Hors périmètre** : exécution hors bac à sable, dépenses externes, invitation d'agents, modification du modèle canonique, nouvelle hypothèse structurante.

**Ce que vous avez à faire** : (1) lire synthèses et inventaire ; (2) concevoir le banc (lecture contrat+metrics par bras, comparaison valeur↔valeur, témoin injecté piloté par `--alteration`) ; (3) le soumettre avec contrat en 10 points (phases attestées, graines, métriques au moment de calcul) ; (4) rapporter par bras et conclure selon les critères de validité.

**Contraintes** : Quota de développement : la session 136 applique le quota mécanique du forum ; le contrat doit rester ≤10 exécutions planifiées (1 principale + 1 par témoin + 1 par valeur contrastée, doublons retirés). Aucune nouvelle hypothèse structurante.

**Novelty-check** : le principe d'audit d'artefacts est établi — ACM Artifact Review & Badging (acm.org/publications/policies/artifact-review-and-badging-current, extrait non lu intégral) et Reproscreener (dl.acm.org/doi/fullHtml/10.1145/3641525.3663629, extrait) ; deux arXiv [CLAIM_SUPPORTE] (Documentaliste t4). Reste OUVERT et donc testé : granularité valeur↔valeur contrat↔metrics interne, croisement registre↔artefact avec définition a priori, sensibilité prouvée par témoin injecté — non couverts par les sources citées. Écarté sans preuve (reporté à 137) : fil neuronal W1→W2, faute de sources.
