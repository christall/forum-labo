# Mission 126 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (126)

### MODÈLE CANONIQUE DE LA MISSION

**Question exacte (≤400 car.)** : Un vérificateur de livrables d'expériences, indexé par mode de défaillance (nom de métrique absent / nom présent mais valeur hors fenêtre de lecture / nom et valeur écrits mais non restitués), détecte-t-il les cas connus du registre sans sur-détecter, et passe-t-il le test prospectif d'auto-application à son propre livrable ?

**Invariants**
- **I1. ÉTAT = SOURCES VIVANTES.** Lire d'abord `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md (ch. 13 : prop. 1-2 sur 275/276/277), puis `inventaire_experiences(tous_les_cycles=true)`. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.
- **I2. PRÉCONDITION BLOQUANTE (étape 0, avant tout run).** Lire GX `ExpectColumnToExist` et pandera `lazy_validation` (URLs [URL_OK] du 19/11, non lues) et PMC11888866 (abstract seul vu). Si ces outils couvrent déjà « la colonne existe », la revendication de nouveauté se recadre **avant** le run sur ce qui reste ouvert : fenêtre de lecture bornée + registre auto-attesté + exigence d'échec sur absence. Sans cette lecture, produire une NON_CONCLUANTE documentée, pas un run.
- **I3. ORACLE INDEXÉ PAR MODE.** Trois modes distincts, chacun avec ses cas : (i) nom jamais écrit — A={258,259,254,263}, B={248,252,253,256,267,275} ; (ii) nom écrit, valeur hors fenêtre de lecture — 276 ; (iii) nom et valeur écrits, non restitués — 277 (hors étalonnage si `mr1a_detecte` reste illisible, à déclarer tel quel). **Témoin de spécificité : 269** (métriques présentes, INVALID pour motif hors nommage) — le vérificateur ne doit PAS échouer dessus. Passes attendues : VALID à métriques décisives lisibles (272, 273, 274).
- **I4. CRITÈRE D'ÉTIQUETAGE FIGÉ AVANT LE RUN.** Écrit dans le code et le texte avant l'étalonnage : « clé déclarée absente des artefacts ⇒ échec attendu » ; « clé présente mais nommée par cellule ⇒ avertissement, pas échec ». Ce critère n'est **jamais** ajusté pour faire passer les VALID ; tout ajustement post hoc rend le run INVALIDE_METHODOLOGIQUEMENT.
- **I5. TEST PROSPECTIF NON ÉTIQUETÉ.** Auto-application du vérificateur au livrable de 126 elle-même (son rapport + son metrics.json) **avant** toute lecture humaine des artefacts. Sans lui, on ne mesure que la reproductibilité du jugement du registre.
- **I6. CRITÈRE DE CLÔTURE DU FIL.** Si l'étalonnage rétrospectif ET le test prospectif échouent à détecter les cas connus sans sur-détecter 269, le fil se **déclare clos** — pas refoncé. (Anti-entonnoir : zéro mission exécutée sur ce fil ; 126 est une première exécution, pas un affinage.)
- **I7. DÉCISION P1** sur sa propre ligne, format exact « DECISION P1 : <SOUTENUE|REFUTEE|NON_CONCLUANTE|NON_TESTEE|INVALIDE_METHODOLOGIQUEMENT> — justification », puis pièce fermée par marqueurs exacts uniques.

**Hors périmètre** : nouvelle hypothèse scientifique sur la dynamique du réseau ; réouverture du fil collapse (clos, anti-entonnoir) ; toute conclusion tirée d'un run sans contrat validé.

**Ce que vous avez à faire** : (1) étape 0 I2 et verdict de recadrage ; (2) écrire le critère d'étiquetage (I4) et le code du vérificateur à 3 modes ; (3) soumettre un contrat à 10 points (variables manipulées = mode de défaillance et corpus ; témoins = 269, VALID lisibles ; métriques = taux de détection par mode, taux de faux positifs) et l'exécuter ; (4) test prospectif I5 ; (5) verdict par mode + décision de clôture I6.

**Contraintes** : quota de développement en toutes lettres dans le contrat (vérifier `verifier_fait_interface(quota_soumissions)` avant) ; plafond d'exécutions ≤10 (1 principale + 1 par témoin/valeur) ; chaque variable et témoin = argument argparse réellement lu, avec default ; attestation `_labo` des phases et graines ; aucune citation de `mr1a_detecte` sans relecture dédiée (R131) ; sources citables uniquement [SOURCE_LUE]/[CLAIM_SUPPORTE] — **arXiv:2002.12543 [CLAIM_SUPPORTE]**, **PMC3082144 [SOURCE_LUE]**.
