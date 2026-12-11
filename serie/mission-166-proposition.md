# Mission 166 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (166)

### Question exacte

> À budget d'état compté en scalaires et rendu ÉGAL entre les bras (rejeu contingent seul, importance paramétrique seule, les deux composés, témoins), l'interaction rejeu × importance produit-elle sur un banc tanh 6→2 à deux tâches un écart de rétention T1 qui n'est pas la somme des effets séparés, à acquisition T2 appariée ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md et SYNTHESE-BANALISEE.md, puis `inventaire_experiences`. Fait établi à ne pas ré-établir : 305 est EXPERIMENT_VALID mais **aucune** métrique `n_scalaires_etat__<bras>` n'existe dans son metrics.json (trois lectures indépendantes : inventaire, `lire_resultats` filtré qui échoue, code exécuté qui appelle pourtant la clé). 295 est VALID mais NON INTERPRÉTABLE (ch. 2 pt 7). 298/299/303/304 sont INVALID (noms `<bras>`/`par forme`, poids jamais modifiés).

I2. NOVELTY-CHECK RÉSIDUEL, avant `proposer_hypothese` : confirmer par `chercher_web` + `proposer_ressource` les deux bornes déjà enregistrées — Sarfraz et al. 2022 (arXiv:2206.04016, [CLAIM_SUPPORTE] : composition publiée, buffer à taille fixe, budget non compté en scalaires d'état des deux côtés) et van de Ven & Tolias (arXiv:1904.07734, [CLAIM_SUPPORTE] : le classement dépend du scénario et du budget) — et chercher explicitement « état de mémoire compté en scalaires des deux côtés ». **Interdit de revendiquer** : « première composition », « rejeu > importance », tout sens d'effet. Revendicable uniquement : l'interaction appariée sur ce banc. Si le novelty-check trouve l'interaction déjà mesurée à budget compté, la mission se déclare NON_TESTEE et **rend la main** (aucun pivot, aucune réplication).

I3. PRÉCONDITION DE VALIDITÉ (R195/R193) : `n_scalaires_etat__<bras>` doit être écrite dans metrics.json pour **chaque** bras, avec un **nom littéral** par bras (jamais `<bras>` : 298/299/303 sont mortes là, R190), et la valeur du bras composé doit être **égale** à celle de chaque bras mono-mécanisme, ou l'écart doit être explicitement déclaré et justifié. Le budget du bras de composition ne peut pas être la somme des deux (défaut mesuré sur 305 : 160 contre 80). Une expérience où cette clé manque est INVALIDE pour la question, quel que soit son statut mécanique.

I4. MOMENTS DE MESURE (R191/R184) : `retention_t1__<bras>` mesurée sur l'état **tel qu'il sort** de la phase T1, **avant** toute mise à jour T2 ; `acquisition_t2__<bras>` mesurée **après** la phase T2. La fonction de mesure ne reconstruit jamais l'état (R187). Une « rétention » lue après une mise à jour T2 ne teste rien.

I5. PERTINENCE (I5 du programme, une phrase à recopier dans le rapport) : cette mission sert la finalité parce qu'elle mesure l'INTERACTION de deux mécanismes certifiés séparément au labo (rejeu contingent 228/294 VALID ; importance 295 VALID mais non interprétable), interaction dont la littérature publie la composition (Sarfraz 2022) mais pas l'appariement en scalaires d'état des deux côtés.

I6. CLÔTURE SUR PRÉCONDITIONS, jamais sur significativité (R188). Deux phrases écrites D'AVANCE (R185) : (i) « précondition de budget échouée : `n_scalaires_etat__<bras>` absente ou non égalisable ⇒ NON_TESTEE, fil importance-vs-rejeu DÉFINITIVEMENT CLOS » ; (ii) « précondition remplie : effet d'interaction mesuré ou borné ». Aucun critère en « IC chevauchant 0 ».

I7. ORDRE DE GRANDEUR : toute MSE de rétention hors de [0, ~5] sur ce banc est un signal d'alarme à signaler avant toute lecture (précédent 240, `atol_nul_recalculee` ≈ 44,8). Si deux bras produisent des valeurs identiques à la décimale sur toutes les graines, exiger l'explication (paramètre mort, re-seed par cellule — R182 ; ou effet nul) avant de conclure quoi que ce soit.

I8. PAS DE DÉPENDANCE À UN BANC DÉJÀ EXÉCUTÉ : le code de 305 n'est pas réutilisable tel quel (budget du bras composé doublé). Un banc nouveau est requis, avec `argparse` et default pour chaque paramètre, exécution principale lancée sans argument, boucle interne sur la grille.

### Hors périmètre

Exécution, `soumettre_developpement`, nouvelle hypothèse hors de celles du cycle, dépenses externes, toute revendication de sens d'effet ou de nouveauté de composition.

### Ce que vous avez à faire

1. Relire les sources vivantes (I1) et confirmer le statut exact des clés `n_scalaires_etat__*` sur 305 par un `lire_resultats` filtré — ne pas se fier à la liste de l'inventaire (R198).
2. Faire le novelty-check résiduel (I2) et enregistrer les deux sources avec `claim`.
3. Formuler l'hypothèse d'interaction par `proposer_hypothese`, puis soumettre le banc avec un contrat en 10 points nommant littéralement chaque métrique par bras.
4. Appliquer I3–I7 dans le contrat ; écrire les deux phrases de clôture (I6) dans le rapport.
5. Rendre P1 sur les préconditions d'abord : si elles échouent, NON_TESTEE et main rendue.

### Contraintes

Quota de développement : celui de la session 166, tel qu'affiché par `verifier_fait_interface(quota_soumissions)` — aucune soumission hors de ce quota. Hypothèses : celles du cycle 166 uniquement, aucune réutilisation d'hypothèse d'un cycle antérieur sans `rattachement_hors_cycle`. Aucune conclusion tirée d'une expérience non EXPERIMENT_VALID ; aucune conclusion sur le budget tirée d'une expérience où `n_scalaires_etat__<bras>` est absente.
