# CORRECTIFS-DECISION-COLLECTIVE.md — Mission 015, livrable B

Corrections déployées le 20/11/2026, avec leurs tests et leurs
non-régressions. Toutes config-gated (clés de `config.yaml` du thème
labo-autonome) : recherche-ia et les autres thèmes gardent leur
comportement, y compris le vocabulaire éditorial du gate.

## C1 — Inventaire expérimental (§3.1)

- `registre.lister_experiences(con, cycle=None, limite=50)` : inventaire
  brut du registre (dicts construits depuis `cursor.description` — la
  connexion ne pose pas de row_factory et les autres appelants indexent par
  position).
- `forum.outil_inventaire_experiences` : colonnes imposées par la mission
  (id | statut | hyp | protocole | grille | graines | témoins | métriques |
  code | résultats), protocole RÉEL lu dans les artefacts
  (`_protocole_reel` — metrics.json, jamais le contrat), invalides listées
  avec leur motif (`_motif_invalidite`).
- **Piège corrigé avant déploiement** : le filtrage par cycle de session
  cachait les 4 expériences VALID (rattachées à l'hypothèse 65 du cycle 12) —
  l'outil aurait reproduit l'aveuglement de 014i. Défaut : TOUS les cycles ;
  le filtre se demande explicitement.
- Gating : `inventaire_experiences: true`.

## C2 — Couverture des preuves (§3.2)

- `model_canonique.verifier_couverture_preuves(...)` (pur, zéro I/O) :
  (1) couverture = lecture RÉELLE, prouvée par les événements de relecture,
  pas par la citation d'un identifiant ; (2) une expérience peut être
  écartée si le texte le dit ET donne une raison (marqueurs d'écartement +
  de raison) ; (3) statut périmé détecté : « l'expérience N est invalide »
  quand le registre dit VALID (le garde « expérience N/M » de 014i est
  conservé — la paire d'hypothèses 65/68 n'est pas une citation).
- Composant de gate `couverture_preuves` : REJECTED si une décision est
  rendue en ignorant une expérience VALID non relue ni écartée avec motif ;
  HOLD sans décision rendue ; PASS sinon.
- Câblage forum.py : `experiences_lues` tracé par `lire_resultats`
  (`_noter_lecture`), y compris quand la lecture se fait PAR CHEMIN
  (résolution de l'identifiant via le registre) ; calcul au moment du gate.
- Gating : `couverture_preuves: true`.

## C3 — Décisions scientifiques et fin du « SUPPORTE attendu » (§4.1/§4.2)

- `DECISIONS_SCIENTIFIQUES` = SOUTENUE / REFUTEE / NON_CONCLUANTE /
  NON_TESTEE / INVALIDE_METHODOLOGIQUEMENT ; format imposé
  « DECISION P<n> : <verdict> — justification » ; la dernière décision par
  proposition compte, l'historique reste visible.
- `extraire_decisions_scientifiques(...)` + composant `decision_scientifique`
  : une décision par proposition exigée (HOLD sinon), verdicts distincts par
  proposition (le but du §4.1), jamais de conversion d'une incertitude en
  soutien.
- **Correction de `factual_validation` au bon niveau** : en mode
  scientifique (la mission déclare ses propositions sous
  `integrite_modele.gate.propositions`), le composant devient « une décision
  est-elle rendue pour chaque proposition ? » — plus « un verdict SUPPORTE
  a-t-il été émis ? ». Une réfutation étayée passe (testé explicitement) ;
  une incertitude reste une décision recevable, jamais un soutien. En mode
  éditorial (Relaiflow : aucune proposition), comportement inchangé :
  SUPPORTE/NE_SUPPORTE_PAS gardent leur sens, NE_SUPPORTE_PAS bloque.

## C4 — États et résolution des inférences (§4.3)

- `STATUTS_INFERENCE` étendu : INFERENCE_RETIREE, INFERENCE_REMPLACEE.
- `model_canonique.resoudre_inference` fail closed : raison obligatoire ;
  preuve contradictoire exigée pour `refutee` ; identifiant de remplacement
  exigé pour `remplacee`. `etat_inference` : ouverte / verifiee / refutee /
  retiree / remplacee.
- Outil `resoudre_inference` (gating `resoudre_inference: true`) : une
  inférence résolue cesse de bloquer le gate MAIS reste au rapport avec
  son état, sa raison, ses preuves et son éventuel remplacement — une
  erreur corrigée ne bloque plus, une objection décisive ne peut pas être
  escamotée.

## C5 — Synthèse de réconciliation (§4.3)

- `synthese_reconciliation` (gating `synthese_reconciliation: true`) :
  générée APRÈS le gate (elle cite ses verdicts sans pouvoir les
  contredire), à partir des éléments structurés (décisions, couverture,
  états d'inférence) : ce qui est établi, ce qui a été abandonné et
  pourquoi, ce qui reste ouvert, les limites. Rendue au rapport en section
  « Synthèse de réconciliation », avec les sections « Décisions
  scientifiques par proposition » et « Couverture des preuves ».

## Tests et non-régressions

- `tests/test_decouverte_experiences.py` (4) : 2 de reproduction du défaut
  014i + 2 du correctif C1 (registre reconstruit avec 4 VALID dont 68
  pauvre et 69 complète).
- `tests/test_decision_collective.py` (22) : scénario 014i refusé (lecture
  de 68 seule), revue des 4 acceptée, citation ≠ lecture, écartement avec /
  sans motif, statut périmé (et non-régression de la paire 65/68), les 5
  verdicts recevables, réfutation étayée acceptée par le gate, incertitude
  jamais convertie en soutien, mode éditorial inchangé, résolution
  d'inférence dans les deux sens.
- Suites complètes : **336 tests locaux OK (1 skip)** ; sur la VM :
  26 tests des deux nouvelles suites OK + inventaire vérifié contre le
  registre RÉEL (66-69 visibles avec leurs grilles).

## Déploiement

- VM : backups `*.avant-mission015-20261120`, écriture in-place (inodes
  263841 / 262174 / 273878 × 5 hardlinks préservés), sha256 croisés
  local/VM, py_compile VM OK. Config : `config.yaml.avant-mission015A-20261120`.
- `config.yaml` labo-autonome : tours 5, `max_soumissions_developpement: 0`
  (revue sans nouvelle expérience), flags C1/C2/C4/C5 activés, bloc
  `integrite_modele.gate.propositions: [P1..P5]` + libellés.
- Mission injectée : `mission-015-A.md` (local ; VM via la config) — écrite
  SANS la conclusion de l'opérateur (vérifié : aucune valeur ni aucun
  verdict n'y figure ; la question est « que peut-on établir, réfuter ou
  laisser indéterminé… »).

## Non fait (nécessite l'accord de Christophe — §7/§10)

- Lancement de la session de revue 015-A (payante : budget estimé ≈ 0,50 $
  pour 5 tours, cf. coûts réels mesurés : 014g = 0,2725 $ / 67 appels,
  014h = 0,2898 $ / 66, 014i = 0,4855 $ / 104 — attribution par fenêtre
  de session, le piège du décalage d'archive étant contourné).
- Rédaction des livrables C/D/E (dépendent de la session ; sinon marqués
  « préparée, non exécutée »).
- Aucune modification du registre (65/68 restent `refutee`, inchangées).
- Aucun commit ni push.
