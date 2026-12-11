# Mission 177 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (177)

### Question exacte

> Un contrôle automatique exécuté à l'émission d'un artefact d'expérience — zéro uniforme sur une métrique de MSE, égalité exacte entre bras à ≥3 graines, `seed` absent par ligne, pas effectif nul — détecte-t-il les deux signatures défaillantes réellement observées dans les artefacts 309 et 310, sans rejeter un artefact sain construit comme témoin ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md et SYNTHESE-BANALISEE.md, puis `inventaire_experiences` DANS LE MÊME TOUR que toute citation de statut (R197). Rappel du bilan à reprendre sans le ré-établir : chapitre 14 pt 5 déclare le fil composition rejeu × importance CLOS ; 309 (dev-20261207-103739-932588) et 310 (dev-20261207-111528-495102) sont EXPERIMENT_VALID mais « 0 enreg. » à l'inventaire, avec `seed=None`, `new_mse_importance` = `new_mse_no_replay` = 0.000000 et `pas_effectif` nul sur 8 lignes. Aucune de ces valeurs n'est un effet.

I2. FRONT NEUF, FIL CLOS NON ROUVERT. La mission ne construit AUCUN banc à quatre bras de composition rejeu × importance et ne mesure AUCUNE interaction de mécanismes. Elle teste un instrument de détection. Toute tentative de mesurer l'interaction est hors périmètre et rend la session NON_CONCLUANTE.

I3. MATÉRIAU = RÉPLIQUES MINIMALES, PAS LES ARTEFACTS D'ORIGINE. Le banc construit lui-même, en mémoire, de petits jeux de lignes de métriques : (a) deux « cibles » reproduisant les signatures exactes de 309/310 (`new_mse` nulle sur 8 lignes ; `old_mse` identique entre deux bras sur 8 lignes ; `seed` absent ; `pas_effectif` nul) ; (b) un « témoin sain » où les quatre signatures sont ABSENTES et où les métriques varient normalement sur ≥8 graines. Le contrôle est jugé sur ces deux populations, jamais sur une relecture manuelle.

I4. CONTRÔLE SPÉCIFIÉ AVANT EXÉCUTION. Chaque règle est déclarée en paramètre argparse avec un seuil numérique : `seuil_zero_uniforme` (nombre de lignes à valeur identique), `seuil_egalite_bras` (nombre de graines d'égalité exacte), `exiger_seed` (booléen), `seuil_pas_effectif_nul`. Le contrôle rend, par règle, le nombre de détections et la liste des noms de métriques incriminées.

I5. MÉTRIQUES DE L'INSTRUMENT (pas de l'effet). `detections_cible__<regle>`, `detections_temoin__<regle>` (faux positifs), `cible_detectee_globale` (booléen : ≥1 règle déclenche sur chaque cible), `temoin_rejete_global` (booléen). Chacune est écrite par ligne avec `seed` et `replicate_id`, et relue par graine avant tout agrégat (R194).

I6. UNITÉ D'ANALYSE = LA RÉPLIQUE. ≥8 répliques par population, chacune avec une `seed` écrite par ligne. Intervalles (si rapportés) par bootstrap SUR LES RÉPLIQUES, jamais sur les lignes de métriques (R109/116 : pseudo-réplication).

I7. PRÉDICTIONS FALSIFIABLES. (P1) `cible_detectee_globale` = vrai pour les deux cibles. (P2) `temoin_rejete_global` = faux. (P3) Chaque règle est nécessaire : une variante du contrôle où la règle est désactivée (`--desactiver <regle>`) rend au moins une cible non détectée — sinon la règle est déclarée non nécessaire et consignée comme telle.

I8. CRITÈRES DE VALIDITÉ (conditions, pas résultats). Le code exécuté montre que chaque métrique du contrôle est DÉRIVÉE des lignes effectivement itérées (R200) ; les paramètres argparse sont réellement LUS (vérification dans le code exécuté, R189) ; `seed` et `replicate_id` présents par ligne ; une attente `_labo.phase(...)` par phase.

I9. CRITÈRES DE SOUTIEN / RÉFUTATION / OUVERTURE. SOUTIEN : P1 et P2 vrais sur ≥8 répliques, et P3 vérifiée pour au moins deux règles. RÉFUTATION : une cible non détectée sur ≥3 répliques, ou le témoin rejeté sur ≥3 répliques. OUVERTURE : détection instable entre répliques (P1 vrai sur certaines seulement). Aucun de ces verdicts ne dépend d'un intervalle contenant zéro (O2).

I10. NOVELTY-CHECK ET STATUT DES SOURCES. La pièce cite au moins deux sources [SOURCE_LUE]/[CLAIM_SUPPORTE] avec leur statut écrit : Zenke 2017 (PMLR v70, terme additif de SI), van de Ven 2020 (Nat. Commun. 11:4069, classement conditionnel), Sarfraz 2022 (arXiv:2206.04016), CompCL (arXiv:2609.06986). Une ressource [URL_OK] non lue est citée comme piste, jamais comme preuve (alphaxiv 2405.16922 et ceur-ws Vol-4162 ne sont pas probants ; huggingface.co/papers/2405.16922 = URL_INVALIDE 404).

I11. LIVRABLE ET CLÔTURE. La pièce contient la décision P1 au format canonique. Si I7 P1 ou P2 échoue, la session déclare le front « contrôle de plausibilité d'artefact » CLOS DÉFINITIVEMENT et la proposition 178 porte sur un front neuf avec novelty-check sourcé — pas un deuxième affinage du même contrôle.

### Hors périmètre

Toute mesure d'interaction entre mécanismes (fil composition clos, ch. 14 pt 5) ; construction d'un banc `no_replay/contingent/importance/compose` ; modification des bancs certifiés de l'étape 1 ; toute revendication sur le sens d'un effet comparatif (déjà publié et conditionnel) ; toute conclusion tirée d'un IC contenant zéro ; dépenses externes.

### Ce que vous avez à faire

1. Lire les synthèses vivantes et l'inventaire (I1) ; reprendre l'état de 309/310 sans le ré-établir.
2. Construire le banc de contrôle : deux cibles répliquant les signatures de 309/310, un témoin sain, ≥8 répliques par population, `seed` et `replicate_id` par ligne (I3, I6).
3. Exposer chaque règle et son seuil en argument argparse avec default, et LIRE réellement ces paramètres dans le corps du code (I4, I8).
4. Écrire les métriques de l'instrument aux noms exacts d'I5, par ligne, puis les relire PAR GRAINE avant tout agrégat.
5. Exécuter la variante `--desactiver <regle>` pour chaque règle afin de vérifier sa nécessité (I7 P3).
6. Rendre la décision P1 selon I9 ; si P1 ou P2 échoue, déclarer le front clos et écrire la proposition 178.

### Contraintes

Quota de développement : au plus 2 soumissions, la seconde uniquement comme correction technique documentée (cause/correction/trace). Aucune nouvelle hypothèse : rattacher l'exécution à une hypothèse déjà enregistrée du registre (celle du cycle courant portant sur l'instrumentation), la création d'hypothèse étant mécaniquement interdite en 176. Citer tout résultat avec le chemin du dossier d'expérience ; un résultat sans artefact relisible n'est pas vérifiable. Un statut EXPERIMENT_VALID n'est pas une licence d'interprétation : il certifie la conformité au contrat, jamais la plausibilité des valeurs écrites.
