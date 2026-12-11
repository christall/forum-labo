"""registre.py — mémoire scientifique du labo (hypothèses/expériences/
décisions, statut révisable), distincte de memoire.json (qui reste un
journal de sessions). sqlite3 — stdlib, déjà vérifié disponible.

Le backfill des cycles 1-5 de recherche-ia est volontairement GROSSIER :
les 5 cycles ne forment pas un graphe hypothèse→expérience→décision propre
(les campagnes banc/ et les cycles forum se chevauchent, pas de
correspondance 1:1) — plutôt que de fabriquer une précision qui n'existe
pas dans les sources, le backfill enregistre ce qui est vérifiable
(fichiers, citations exactes, comptages documentés dans README.md/
analyse-*.md) et laisse le résumé de décision en texte libre, écrit après
lecture réelle des 5 analyses, pas extrait par une regex fragile sur une
prose qui change de forme à chaque cycle."""

import json
import re
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS hypotheses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cycle INTEGER NOT NULL,
    enonce TEXT NOT NULL,
    mission_fichier TEXT,
    statut TEXT NOT NULL DEFAULT 'proposee',
    origine_code TEXT,              -- 'valide' | 'nouveau' | NULL (discussion seule)
    origine_decision TEXT,          -- qui a formulé l'hypothèse (cf. ORIGINES_DECISION_VALIDES)
    cree_le TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS statut_historique (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hypothese_id INTEGER NOT NULL REFERENCES hypotheses(id),
    ancien_statut TEXT,
    nouveau_statut TEXT NOT NULL,
    raison TEXT,
    date TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS experiences (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hypothese_id INTEGER REFERENCES hypotheses(id),
    campagne TEXT,
    script TEXT,
    parametres TEXT,                -- JSON
    dossier_resultat TEXT,
    sha256_manifeste TEXT,
    resume TEXT,
    succes INTEGER,
    contrat TEXT,                   -- JSON : contrat expérimental en 10 points (cf. sandbox_experience.ContratExperience)
    validite TEXT NOT NULL DEFAULT 'non_verifiee',  -- cf. VALIDITES_EXPERIENCE
    verification TEXT,              -- JSON : verdict mécanique détaillé du vérificateur Niveau 2
    cree_le TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS sessions_forum (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cycle INTEGER NOT NULL,
    mission_fichier TEXT,
    rapport_fichier TEXT,
    analyse_fichier TEXT,
    resume_decision TEXT NOT NULL,
    cree_le TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS enseignements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    categorie TEXT NOT NULL,        -- cf. CATEGORIES_ENSEIGNEMENT_VALIDES
    enonce TEXT NOT NULL,
    provenance TEXT,                -- cycle/hypothese/experience d'origine (texte libre, citable)
    niveau_validation TEXT NOT NULL DEFAULT 'observation_isolee',  -- cf. NIVEAUX_VALIDATION_VALIDES
    circonstances TEXT,             -- quand cet enseignement s'applique (texte libre)
    origine_decision TEXT,          -- 'forum' | 'operateur_claude' | ... (même sens que hypotheses)
    cycle INTEGER,
    regle_courte TEXT,              -- règle distillée, courte et VÉRIFIABLE (19/11/2026, mission §)
    cree_le TEXT NOT NULL DEFAULT (datetime('now'))
);
"""

CATEGORIES_ENSEIGNEMENT_VALIDES = {
    "erreur_technique", "erreur_scientifique", "methode_efficace",
    "methode_inefficace", "controle_utile", "amelioration_procedure"}
NIVEAUX_VALIDATION_VALIDES = {
    "observation_isolee", "confirme_plusieurs_fois", "contredit_depuis"}

STATUTS_VALIDES = {"proposee", "en_cours", "confirmee", "refutee", "retractee"}

# Statuts d'expérience à DEUX niveaux (19/11/2026, mission « Fiabiliser
# l'autonomie scientifique ») : le niveau 1 technique (succes = exit code 0)
# ne déclenche JAMAIS le niveau 2 (validité expérimentale) — la vérification
# mécanique de sandbox_experience.verifier_experience est la seule voie vers
# EXPERIMENT_VALID. Mapping des statuts demandés par la mission :
# EXECUTION_FAILED = succes=0 (dérivable, pas stocké ici) ;
# EXECUTED_UNVALIDATED = exécuté sans contrat/vérification, rien ne peut
# s'appuyer dessus ; EXPERIMENT_INVALID = vérifié, défaut bloquant trouvé ;
# EXPERIMENT_VALID = vérifié, aucun défaut bloquant (des signaux non bloquants
# peuvent rester dans verification). RESULT_INCONCLUSIVE/SUPPORTED/
# NOT_SUPPORTED restent des statuts d'HYPOTHÈSE (en_cours/confirmee/refutee).
VALIDITES_EXPERIENCE = {
    "non_verifiee", "EXECUTED_UNVALIDATED", "EXPERIMENT_INVALID", "EXPERIMENT_VALID"}

# Qui a formulé l'hypothèse — ajouté le 18/11/2026 après la découverte que les
# missions 007-A/007-B (cycle 7) avaient été injectées directement par un
# agent externe (Codex), via ses propres scripts appelant registre.py sans
# passer par les outils forum.py : rien ne distinguait jusqu'ici une décision
# du forum lui-même d'une décision prise par l'opérateur humain/IA qui orchestre
# la session. "forum" reste réservé à une hypothèse proposée par les AGENTS du
# forum eux-mêmes via un outil dédié (aucune ligne à ce jour — cf.
# outil_proposer_hypothese, pas encore livré) : aujourd'hui, même les cycles
# 1-6 sont des décisions d'opérateur, pas du forum. "indetermine" couvre les
# cas où l'origine n'a pas pu être reconstituée avec certitude (ne jamais
# deviner — mieux vaut un flag explicite qu'une attribution fausse).
ORIGINES_DECISION_VALIDES = {
    "forum", "operateur_claude", "operateur_codex", "historique", "indetermine"}


def connecter(chemin_db):
    con = sqlite3.connect(chemin_db)
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA)
    colonnes = {r[1] for r in con.execute("PRAGMA table_info(hypotheses)")}
    if "origine_decision" not in colonnes:
        con.execute("ALTER TABLE hypotheses ADD COLUMN origine_decision TEXT")
    # 19/11/2026 — statuts à deux niveaux (validité expérimentale distincte
    # du succes technique) : les registres existants migrent sans perdre une
    # ligne ; les anciennes expériences restent 'non_verifiee' (honnête :
    # leur validité n'a jamais été vérifiée mécaniquement).
    colonnes_exp = {r[1] for r in con.execute("PRAGMA table_info(experiences)")}
    if "validite" not in colonnes_exp:
        con.execute("ALTER TABLE experiences ADD COLUMN validite TEXT NOT NULL DEFAULT 'non_verifiee'")
    if "verification" not in colonnes_exp:
        con.execute("ALTER TABLE experiences ADD COLUMN verification TEXT")
    if "contrat" not in colonnes_exp:
        con.execute("ALTER TABLE experiences ADD COLUMN contrat TEXT")
    # 19/11/2026 — règles courtes vérifiables (mission « Fiabiliser l'autonomie
    # scientifique », §16 : améliorer la mémoire méthodologique existante plutôt
    # que la reconstruire). NULL pour les anciens enseignements tant qu'un
    # distillat n'a pas été écrit et vérifié — le résumé retombe sur enonce.
    colonnes_ens = {r[1] for r in con.execute("PRAGMA table_info(enseignements)")}
    if "regle_courte" not in colonnes_ens:
        con.execute("ALTER TABLE enseignements ADD COLUMN regle_courte TEXT")
    con.commit()
    return con


def enregistrer_hypothese(con, cycle, enonce, mission_fichier=None,
                           statut="proposee", origine_code=None,
                           origine_decision=None):
    if statut not in STATUTS_VALIDES:
        raise ValueError(f"statut invalide : {statut!r}")
    if origine_decision is not None and origine_decision not in ORIGINES_DECISION_VALIDES:
        raise ValueError(f"origine_decision invalide : {origine_decision!r}")
    cur = con.execute(
        "INSERT INTO hypotheses (cycle, enonce, mission_fichier, statut, origine_code, origine_decision) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (cycle, enonce, mission_fichier, statut, origine_code, origine_decision))
    con.execute(
        "INSERT INTO statut_historique (hypothese_id, ancien_statut, nouveau_statut, raison) "
        "VALUES (?, NULL, ?, 'création')", (cur.lastrowid, statut))
    con.commit()
    return cur.lastrowid


def changer_statut(con, hypothese_id, nouveau_statut, raison):
    """Jamais un écrasement silencieux — l'ancien statut est conservé dans
    statut_historique. Une hypothèse 'confirmee' peut repasser 'refutee'
    si un cycle ultérieur la contredit (cf. mission du 17/11, point 5)."""
    if nouveau_statut not in STATUTS_VALIDES:
        raise ValueError(f"statut invalide : {nouveau_statut!r}")
    ancien = con.execute("SELECT statut FROM hypotheses WHERE id = ?",
                        (hypothese_id,)).fetchone()
    if ancien is None:
        raise KeyError(f"hypothèse {hypothese_id} inconnue")
    con.execute("UPDATE hypotheses SET statut = ? WHERE id = ?",
               (nouveau_statut, hypothese_id))
    con.execute(
        "INSERT INTO statut_historique (hypothese_id, ancien_statut, nouveau_statut, raison) "
        "VALUES (?, ?, ?, ?)", (hypothese_id, ancien[0], nouveau_statut, raison))
    con.commit()


def hypotheses_avec_experience_reussie(con, cycle=None):
    """Ensemble des id d'hypothèses ayant au moins une experiences.succes=1.
    ATTENTION (19/11/2026) : succes=1 ne signifie QUE « le script est sorti
    avec le code 0 » (niveau 1 technique) — cela ne dit RIEN de la validité
    scientifique. Le gate anti-fabrication utilise désormais
    hypotheses_avec_experience_valide ; cette fonction reste pour la
    compatibilité et les tests du niveau 1."""
    if cycle is None:
        lignes = con.execute(
            "SELECT DISTINCT hypothese_id FROM experiences WHERE succes = 1")
    else:
        lignes = con.execute(
            "SELECT DISTINCT e.hypothese_id FROM experiences e "
            "JOIN hypotheses h ON h.id = e.hypothese_id "
            "WHERE e.succes = 1 AND h.cycle = ?", (cycle,))
    return {r[0] for r in lignes}


def hypotheses_avec_experience_valide(con, cycle=None):
    """Ensemble des id d'hypothèses ayant au moins une expérience
    EXPERIMENT_VALID (19/11/2026, statuts à deux niveaux) — SEULE base
    factuelle acceptable pour verifier_claims_experimentales : une expérience
    techniquement réussie mais jamais vérifiée (ou vérifiée invalide) ne peut
    étayer aucune affirmation de résultat. cycle=None : tous cycles."""
    if cycle is None:
        lignes = con.execute(
            "SELECT DISTINCT hypothese_id FROM experiences WHERE validite = 'EXPERIMENT_VALID'")
    else:
        lignes = con.execute(
            "SELECT DISTINCT e.hypothese_id FROM experiences e "
            "JOIN hypotheses h ON h.id = e.hypothese_id "
            "WHERE e.validite = 'EXPERIMENT_VALID' AND h.cycle = ?", (cycle,))
    return {r[0] for r in lignes}


def experiences_valides(con, cycle=None):
    """Ensemble des ids d'expériences EXPERIMENT_VALID (19/11/2026) — pendant
    de hypotheses_avec_experience_valide pour les citations d'EXPÉRIENCES
    (« l'expérience 63 montre… »), qui référencent un numéro d'expérience,
    pas un numéro d'hypothèse. Même règle : seule une expérience vérifiée
    valide contre son contrat peut étayer une affirmation de résultat."""
    if cycle is None:
        lignes = con.execute(
            "SELECT DISTINCT id FROM experiences WHERE validite = 'EXPERIMENT_VALID'")
    else:
        lignes = con.execute(
            "SELECT DISTINCT e.id FROM experiences e "
            "JOIN hypotheses h ON h.id = e.hypothese_id "
            "WHERE e.validite = 'EXPERIMENT_VALID' AND h.cycle = ?", (cycle,))
    return {r[0] for r in lignes}


def enregistrer_experience(con, hypothese_id, campagne, script=None, parametres=None,
                            dossier_resultat=None, sha256_manifeste=None,
                            resume=None, succes=None, contrat=None,
                            validite=None, verification=None):
    if validite is not None and validite not in VALIDITES_EXPERIENCE:
        raise ValueError(f"validite invalide : {validite!r} "
                         f"(accepté : {sorted(VALIDITES_EXPERIENCE)})")
    cur = con.execute(
        "INSERT INTO experiences (hypothese_id, campagne, script, parametres, "
        "dossier_resultat, sha256_manifeste, resume, succes, contrat, validite, "
        "verification) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
        (hypothese_id, campagne, script,
         json.dumps(parametres or {}, ensure_ascii=False),
         dossier_resultat, sha256_manifeste, resume,
         None if succes is None else int(succes),
         json.dumps(contrat, ensure_ascii=False) if contrat else None,
         validite or "non_verifiee",
         json.dumps(verification, ensure_ascii=False) if verification else None))
    con.commit()
    # 20/11/2026 (correctif 014i) : l'id de l'expérience est RENVOYÉ pour que
    # soumettre_developpement puisse l'afficher dans sa réponse — les agents
    # de 014h tour 1 ont perdu un tour à chercher le dossier par SHA au lieu
    # de relire directement via lire_resultats(experience_id=...).
    return cur.lastrowid


def _where_experiences(cycle, hypotheses):
    """Clause WHERE + paramètres communs à lister/compter (mission 017) : le
    périmètre est soit le cycle demandé, soit la liste d'hypothèses que la
    mission déclare — jamais le cycle de session par défaut (piège 015-A)."""
    clauses, params = [], []
    if cycle is not None:
        clauses.append("h.cycle = ?")
        params.append(cycle)
    if hypotheses:
        clauses.append("e.hypothese_id IN (%s)" % ",".join("?" * len(hypotheses)))
        params.extend(int(h) for h in hypotheses)
    return clauses, params


def lister_experiences(con, cycle=None, limite=50, hypotheses=None):
    """Inventaire BRUT des expériences, du plus récent au plus ancien
    (mission 015 §3.1, mission 017 : filtre par hypothèses déclarées).
    Renvoie des dicts tels quels — l'enrichissement par les artefacts réels
    (grille, graines, témoins) se fait côté appelant, qui seul connaît
    l'emplacement des dossiers de résultats.

    Pourquoi cette fonction existe (20/11/2026) : aucun outil ne permettait
    aux agents de DÉCOUVRIR les expériences du registre — `decrire_experience`
    ne liste que les scripts de `banc/` et `lire_resultats` exige un
    identifiant connu d'avance. En session 014i, le collectif a donc débattu
    huit tours sur la seule expérience que sa mémoire longue citait (68, la
    moins informative des quatre disponibles), sans jamais voir 66, 67 ni 69.
    `cycle` filtre sur le cycle des hypothèses liées (None = tous) ;
    `hypotheses` restreint aux hypothèses déclarées (périmètre de mission)."""
    clauses, params = _where_experiences(cycle, hypotheses)
    joins = " JOIN hypotheses h ON h.id = e.hypothese_id" if (cycle is not None or hypotheses) else ""
    where = (" WHERE " + " AND ".join(clauses)) if clauses else ""
    cur = con.execute(
        f"SELECT e.* FROM experiences e{joins}{where} "
        f"ORDER BY e.id DESC LIMIT ?", params + [int(limite)])
    # `connecter()` ne pose PAS de row_factory (d'autres appelants indexent par
    # position) : les dicts sont construits depuis cursor.description, sans
    # changer le comportement global de la connexion.
    colonnes = [d[0] for d in cur.description]
    return [dict(zip(colonnes, ligne)) for ligne in cur.fetchall()]


def compter_experiences(con, cycle=None, hypotheses=None):
    """Nombre TOTAL d'expériences du périmètre (mission 017 §1) : sert à
    vérifier l'EXHAUSTIVITÉ d'une liste — une limite d'affichage ne garantit
    rien, seule la comparaison liste/total permet d'attester qu'aucune
    expérience pertinente n'est hors liste (sinon le contrôle de couverture
    doit rendre HOLD, jamais PASS)."""
    clauses, params = _where_experiences(cycle, hypotheses)
    joins = " JOIN hypotheses h ON h.id = e.hypothese_id" if (cycle is not None or hypotheses) else ""
    where = (" WHERE " + " AND ".join(clauses)) if clauses else ""
    return con.execute(
        f"SELECT COUNT(*) FROM experiences e{joins}{where}", params).fetchone()[0]


def enregistrer_enseignement(con, categorie, enonce, provenance=None,
                             niveau_validation="observation_isolee",
                             circonstances=None, origine_decision=None, cycle=None,
                             regle_courte=None):
    """Mémoire méthodologique durable (18/11/2026, demande de Christophe) —
    distincte de memoire_longue.md (résumé narratif régénéré par un LLM à
    chaque session) : ici, un enseignement a une catégorie contrôlée, une
    provenance citable et un niveau de validation explicite, comme une
    hypothèse. Append-only en v1 (pas de révision — si un enseignement est
    contredit, enregistrer un NOUVEL enseignement niveau_validation=
    'contredit_depuis' qui le référence dans son propre texte, plutôt que
    réécrire l'ancien : jamais un écrasement silencieux, même principe que
    changer_statut pour les hypothèses).

    regle_courte (19/11/2026) : distillat en UNE phrase, courte et vérifiable
    (une action + un critère observable), injectable dans le system_prompt ;
    l'enonce reste la trace longue et citable."""
    if categorie not in CATEGORIES_ENSEIGNEMENT_VALIDES:
        raise ValueError(f"categorie invalide : {categorie!r}")
    if niveau_validation not in NIVEAUX_VALIDATION_VALIDES:
        raise ValueError(f"niveau_validation invalide : {niveau_validation!r}")
    cur = con.execute(
        "INSERT INTO enseignements (categorie, enonce, provenance, niveau_validation, "
        "circonstances, origine_decision, cycle, regle_courte) VALUES (?,?,?,?,?,?,?,?)",
        (categorie, enonce, provenance, niveau_validation, circonstances,
         origine_decision, cycle, regle_courte))
    con.commit()
    return cur.lastrowid


def lister_enseignements(con, categorie=None, niveau_validation=None):
    requete = ("SELECT id, categorie, enonce, provenance, niveau_validation, "
               "circonstances, cycle, regle_courte FROM enseignements")
    conditions, params = [], []
    if categorie is not None:
        conditions.append("categorie = ?")
        params.append(categorie)
    if niveau_validation is not None:
        conditions.append("niveau_validation = ?")
        params.append(niveau_validation)
    if conditions:
        requete += " WHERE " + " AND ".join(conditions)
    requete += " ORDER BY id"
    return con.execute(requete, params).fetchall()


def fixer_regle_courte(con, enseignement_id, regle_courte):
    """Distille une règle courte vérifiable pour un enseignement existant
    (19/11/2026). Refuse l'écrasement silencieux : si une règle est déjà
    fixée, il faut d'abord la lire et décider — cohérent avec l'append-only
    du reste de la table."""
    ligne = con.execute("SELECT regle_courte FROM enseignements WHERE id = ?",
                        (enseignement_id,)).fetchone()
    if ligne is None:
        raise KeyError(f"enseignement {enseignement_id} inconnu")
    if ligne[0] is not None:
        raise ValueError(
            f"enseignement {enseignement_id} a déjà une regle_courte : "
            f"{ligne[0]!r} — pas d'écrasement silencieux")
    con.execute("UPDATE enseignements SET regle_courte = ? WHERE id = ?",
                (regle_courte, enseignement_id))
    con.commit()


def enregistrer_session_forum(con, cycle, resume_decision, mission_fichier=None,
                               rapport_fichier=None, analyse_fichier=None):
    con.execute(
        "INSERT INTO sessions_forum (cycle, mission_fichier, rapport_fichier, "
        "analyse_fichier, resume_decision) VALUES (?,?,?,?,?)",
        (cycle, mission_fichier, rapport_fichier, analyse_fichier, resume_decision))
    con.commit()


def lister_hypotheses(con, statut=None):
    if statut:
        return con.execute("SELECT * FROM hypotheses WHERE statut = ? ORDER BY cycle",
                          (statut,)).fetchall()
    return con.execute("SELECT * FROM hypotheses ORDER BY cycle").fetchall()


# ---------------------------------------------------------------------------
# Backfill des cycles 1-5 de recherche-ia — voir note en tête de fichier sur
# le choix délibéré de grain grossier plutôt qu'une extraction automatique
# non fiable.
# ---------------------------------------------------------------------------

_QUESTION_EXACTE = re.compile(
    r"### Question exacte\s*\n>\s*(.+?)(?:\n###|\n##|\Z)", re.DOTALL)

# Résumés écrits après lecture réelle de chaque analyse-00N.md (pas une
# extraction automatique — la prose des 5 fichiers n'a pas de forme commune
# fiable pour une regex, cf. note en tête de fichier).
_RESUMES_ANALYSES = {
    1: ("HOLD. Exploration utile, cadrage partiellement atteint, aucune "
        "hypothèse validée, aucune expérience exécutée dans ce cycle."),
    2: ("HOLD (pas de verdict factuel final). Expérience proposée sur les "
        "réponses temporelles de deux réseaux récurrents après impulsion ; "
        "aucune simulation neuronale exécutée PAR LE FORUM dans ce cycle "
        "(le banc local 001 est une action séparée de l'équipe locale)."),
    3: ("HOLD (verdict factuel absent + 2 inférences non résolues). "
        "Discussion jugée partiellement utile mais bilan scientifiquement "
        "peu fiable : sur-attention aux durées d'impulsion, limites déjà "
        "connues reformulées en « découvertes », agents n'ayant pas lu les "
        "données ni exécuté de code."),
    4: ("HOLD (procédural, pas une évaluation scientifique). Direction "
        "« protéger les anciens paramètres » jugée testable mais sans "
        "nouveauté démontrée : la liste des paramètres à protéger est "
        "fournie par l'expérimentateur, aucun choix autonome du système."),
    5: ("HOLD. Audit du signe du gradient (banc/audit_importance.py) : "
        "ambiguïté de convention de signe, eta changé de 0.05 à 0.25 sans "
        "justification, plusieurs autres défauts méthodologiques. Décision "
        "explicite : NE PAS exécuter le grand plan « SI-correct » du "
        "rapport tel quel — distinguer réplication fidèle d'une méthode "
        "publiée vs nouvelle heuristique explicitement nommée comme telle."),
}

# Campagnes banc/ — comptages repris de README.md (source structurée,
# vérifiée), pas d'une analyse automatique du code des scripts.
_CAMPAGNES = [
    dict(campagne="banc_local_001", script="banc.py",
         resume="640 trajectoires (20 graines × 4 conditions × 2 amplitudes × 2 sites × 2 modèles), régime contractant, traces transitoires.",
         succes=True),
    dict(campagne="campagne_001", script="sequences.py+analyser_sonde.py+geometrie.py+regimes.py+plasticite.py",
         resume="Extensions campagne 001 : 7344 trajectoires au total (impulsions, ordre, sonde, géométrie, régimes) + étalon de plasticité. Aucune découverte générale ni propriété biologique validée (README).",
         succes=True),
    dict(campagne="campagne_002", script="interference.py+interference_partage.py",
         resume="206 assertions de contrôle (interference.py) + 139 contrôles sans clipping (interference_partage.py). Aucun apprentissage autonome revendiqué.",
         succes=True),
    dict(campagne="campagne_003", script="protection_apprise.py",
         resume="364 conditions (identité + 12 bases orthogonales, 4 recouvrements, 7 protections), 387 assertions + contrôles de rang. Diagnostic bruité séparé : seuil 1e-8 retient 4 directions, aucune conclusion sur système appris sous bruit.",
         succes=True),
]


def backfill_recherche_ia(con, chemin_recherche_ia):
    """Peuple le registre depuis les cycles 1-5 déjà joués. Idempotent au
    niveau fichier (ne revérifie pas les doublons — à lancer une seule fois
    sur un registre neuf)."""
    chemin = Path(chemin_recherche_ia)
    ids_hypotheses = {}

    for cycle in range(1, 6):
        mission_f = chemin / f"mission-{cycle:03d}.md"
        rapport_f = chemin / f"rapport-{cycle:03d}.md"
        analyse_f = chemin / f"analyse-{cycle:03d}.md"
        texte_mission = mission_f.read_text(encoding="utf-8") if mission_f.exists() else ""

        m = _QUESTION_EXACTE.search(texte_mission)
        if m:
            enonce = " ".join(m.group(1).split())
        else:
            # cycle 001 : pas de bloc MODÈLE CANONIQUE (antérieur à cette
            # convention) — on retombe sur le titre, explicitement marqué.
            premiere_ligne = texte_mission.splitlines()[0] if texte_mission else f"Cycle {cycle}"
            enonce = f"[pré-Model-Guardian, pas de Question exacte structurée] {premiere_ligne.lstrip('# ')}"

        # Toutes les analyses lues se concluent par HOLD ou un rejet
        # explicite — aucune hypothèse de ces 5 cycles n'est 'confirmee'.
        statut = "refutee" if cycle == 5 else "proposee"
        hid = enregistrer_hypothese(con, cycle, enonce,
                                    mission_fichier=mission_f.name if mission_f.exists() else None,
                                    statut=statut, origine_decision="historique")
        ids_hypotheses[cycle] = hid

        enregistrer_session_forum(
            con, cycle, _RESUMES_ANALYSES.get(cycle, "(analyse non résumée)"),
            mission_fichier=mission_f.name if mission_f.exists() else None,
            rapport_fichier=rapport_f.name if rapport_f.exists() else None,
            analyse_fichier=analyse_f.name if analyse_f.exists() else None)

    # Campagnes banc/ rattachées à l'hypothèse du cycle le plus proche dans
    # la chronologie README.md (banc_local_001/campagne_001 → cycles 2-3,
    # campagne_002 → cycle 3-4, campagne_003 → cycle 4-5) — rattachement
    # approximatif signalé comme tel, pas une correspondance 1:1 prouvée.
    rattachement = {"banc_local_001": 2, "campagne_001": 3, "campagne_002": 4, "campagne_003": 5}
    for c in _CAMPAGNES:
        hid = ids_hypotheses.get(rattachement.get(c["campagne"]))
        enregistrer_experience(con, hid, c["campagne"], script=c["script"],
                               resume=c["resume"] + " [rattachement au cycle approximatif]",
                               succes=c["succes"])

    return ids_hypotheses
