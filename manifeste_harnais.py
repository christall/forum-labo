"""manifeste_harnais.py — vérité vérifiée sur le CODE DU HARNAIS lui-même
(forum.py, model_canonique.py, enchainer_serie.py…), pour les outils
`decrire_harnais`/`lire_code_harnais` du thème `audit` (ajouté le
27/11/2026 : chaque bug réel trouvé la nuit du 26-27/11 — extraction de
proposition qui saisit le mauvais passage, troncature par
max_tokens_reponse, gate_propositions mal réglé, faux positif de
claims_experimentales — a été trouvé par l'opérateur en lisant le code et
en rejouant des fonctions réelles, jamais par le labo scientifique qui n'a
aucun outil pour ça). Même division du travail que `manifeste_banc.py`,
jamais une interprétation libre d'un modèle en session :

1. `extraire_signature_fonctions()` — MÉCANIQUE, recalculée à chaque appel
   depuis le code source actuel (ast.parse). Généralisation de
   `manifeste_banc.extraire_signature_argparse()` aux fonctions de module
   ordinaires (pas seulement argparse) : nom, paramètres positionnels et
   leurs défauts, première ligne de docstring.
2. `MANIFESTE` — écrit à la main après lecture complète de chaque fichier
   (objectif, fonctions clés avec leur comportement RÉEL — pas supposé —,
   limitations/pièges déjà trouvés, cités avec leur numéro de ligne
   vérifié) — ce que l'analyse statique seule ne peut pas extraire (le
   SENS d'une fonction, pas sa seule signature).

Aucun fichier listé ici n'est éditable par les outils du thème `audit` :
lecture et vérification mécanique seulement (py_compile, tests, rejeu
d'une fonction réelle) — jamais d'écriture sur le harnais lui-même. Les
correctifs restent une décision humaine (Christophe/Claude), comme pour
tout le reste de ce projet.
"""

import ast
import json
import pathlib


def extraire_signature_fonctions(code):
    """Signatures RÉELLES des fonctions de module (def de premier niveau),
    par analyse statique du code source actuel — jamais une supposition.
    Renvoie {} si le code ne parse pas. Pour chaque fonction : paramètres
    positionnels (avec leurs défauts si littéraux simples) et la première
    ligne de la docstring si présente."""
    try:
        arbre = ast.parse(code)
    except SyntaxError:
        return {}
    fonctions = {}
    for noeud in arbre.body:
        if not isinstance(noeud, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        args = noeud.args
        noms_params = [a.arg for a in args.args]
        defauts = {}
        decalage = len(noms_params) - len(args.defaults)
        for i, d in enumerate(args.defaults):
            valeur = getattr(d, "value", None) if isinstance(d, ast.Constant) else "<expr>"
            defauts[noms_params[decalage + i]] = valeur
        docstring = ast.get_docstring(noeud) or ""
        fonctions[noeud.name] = {
            "ligne": noeud.lineno,
            "parametres": noms_params,
            "defauts": defauts,
            "docstring_premiere_ligne": docstring.splitlines()[0] if docstring else None,
        }
    return fonctions


# ---------------------------------------------------------------------------
# Manifeste écrit à la main — chaque fichier relu par Claude le 26-27/11/2026
# (dans le cadre même du diagnostic qui a motivé ce thème), limitations
# citées avec leur numéro de ligne vérifié CETTE session. À mettre à jour
# manuellement si un fichier change de comportement (pas auto-régénéré).
# ---------------------------------------------------------------------------

MANIFESTE = {
    "forum.py": {
        "theme_specifique": False,
        "objectif": (
            "Boucle principale du forum multi-agents : tours de dialogue, "
            "appel des modèles (appeler_modele/appel_chat_sdk), Model "
            "Guardian (model_canonique), gate final, rapport. Déclare les "
            "outils exposés aux agents (OUTILS, OUTILS_EXPERIMENTAUX) et "
            "leurs handlers outil_*."
        ),
        "fonctions_cles": {
            "OUTILS (variable, ligne 508)": "Liste des specs d'outils TOUJOURS actifs, quel que soit le thème.",
            "OUTILS_EXPERIMENTAUX (variable, ligne 597)": "Liste additionnelle, ajoutée SEULEMENT si config.yaml a forum.outils_experimentaux: true (vérifié ligne ~3461). Chaque handler outil_* re-vérifie ce flag lui-même en plus (fail-closed par fonction, ex. lignes 1755/1778/1847).",
            "appel_chat_sdk (ligne 912)": "Appel HTTP réel à un fournisseur (base_url/modele_id/messages/outils/temperature/max_tokens) — c'est max_tokens qui a causé la troncature de la nuit du 26-27/11 quand le plafond config forum.max_tokens_reponse (3200) était trop juste pour qu'un agent boucle proposition+décision+fermeture dans le même appel.",
            "appeler_modele (ligne 1001)": "Point d'entrée agent->fournisseur, gère la chaîne de connecteurs (bascule sur échec).",
            "outil_soumettre_developpement (~ligne 1543)": "Transmet fichiers_contexte=[] EN DUR à l'agent de dev OpenCode (limitation connue depuis le 19/11/2026, jamais corrigée) — l'agent de dev n'a jamais l'énoncé de l'hypothèse ni le contrat.",
        },
        "limitations_connues": [
            "Un plafond `max_tokens_reponse` trop juste tronque le DERNIER appel d'un agent en plein milieu, souvent juste avant la ligne DECISION ou les marqueurs de fermeture de pièce — vécu 3 fois de suite (074, 075×2) avant correction le 27/11 (3200 -> 6000 pour labo-autonome).",
            "`fichiers_contexte=[]` dur dans soumettre_developpement (19/11/2026) : tout agent de dev lancé par cette voie travaille à l'aveugle sur le contexte réel — hors scope du thème audit v1 (cf. plan).",
        ],
        "dependances": ["httpx", "openai (SDK)", "python-dotenv", "model_canonique", "registre", "sandbox_experience"],
    },
    "model_canonique.py": {
        "theme_specifique": False,
        "objectif": (
            "Model Guardian : construction/validation du modèle canonique "
            "d'une mission, détection de dérive, composants du gate final "
            "(dont l'anti-fabrication claims_experimentales)."
        ),
        "fonctions_cles": {
            "verifier_claims_experimentales (ligne 1895)": "Anti-fabrication : détecte une hypothèse présentée comme confirmée/réfutée/démontrée sans EXPERIMENT_VALID au registre. Fenêtre de proximité _FENETRE_PROXIMITE_CLAIM=120 caractères (ligne ~1892) autour de chaque numéro d'hypothèse (_RE_HYPOTHESE_ID, ligne ~1884) ; verbes déclencheurs _RE_VERBE_CLAIM_RESULTAT = confirme/refute/demontre UNIQUEMENT (ligne ~1856) — PAS valide/soutient/prouve/montre, qui appartiennent à _RE_VERBE_EXPERIENCE_RESULTAT (citations d'EXPÉRIENCE, pas d'hypothèse).",
            "construire_modele / defauts_modele": "Parse le bloc MODÈLE CANONIQUE d'une mission — tolère source=degrade (0 invariant) si degrade_autorise, c'est le régime NORMAL des propositions mono-question du labo (vérifié contre mission-072/053/046-proposition.md, toutes en degrade).",
        },
        "limitations_connues": [
            "5 faux positifs documentés de verifier_claims_experimentales à ce jour (18-19/11 ×3, 26-27/11 ×1-2) : la fenêtre de 120 caractères ne distingue pas l'attachement grammatical — un verbe de résultat et un numéro d'hypothèse peuvent cohabiter dans la fenêtre sans que l'un porte sur l'autre (ex. « hypothèse 199 ... références du verrou confirmées » — confirmées se rattache à verrou, pas à 199). 0 vraie fabrication détectée à ce jour.",
            "PIÈGE DE VÉRIFICATION : ne jamais rejouer ces regex contre un RAPPORT COMPLET — la section ## FINAL_GATE du rapport DÉCRIT elle-même la violation trouvée et se re-déclenche donc toute seule si on ne l'exclut pas. Rejouer contre les CONTRIBUTIONS seules.",
        ],
        "dependances": ["re", "unicodedata (normaliser)"],
    },
    "sandbox_experience.py": {
        "theme_specifique": False,
        "objectif": (
            "Bac à sable bwrap pour l'exécution de code (banc/ existant via "
            "demander_experience, code neuf via soumettre_developpement) + "
            "contrat de validité expérimentale à 2 niveaux (succès technique "
            "vs EXPERIMENT_VALID)."
        ),
        "fonctions_cles": {
            "IMPORTS_AUTORISES": "Allowlist stricte des imports Python acceptés dans le code soumis (numpy, torch, _labo, os restreint...).",
            "OS_APPELS_INTERDITS": "os.system/popen/spawn*/exec*/fork/kill TOUJOURS refusés, quel que soit le contexte — c'est la frontière de sécurité qui empêcherait une auto-installation d'outils par un agent, par construction.",
            "verifier_experience": "Contrôle mécanique Niveau 2 (phases attestées, poids réellement réécrits, témoins exécutés...) — EXPERIMENT_VALID/INVALID.",
        },
        "limitations_connues": [
            "Le bac à sable monte /usr et /etc en LECTURE SEULE — aucune installation de paquet n'y est possible, même si l'allowlist d'imports l'autorisait (elle ne l'autorise pas).",
            "Mémoire par défaut 1024 Mo (relevée le 19/11/2026 pour torch — sous ce plafond, un import torch meurt en MemoryError).",
        ],
        "dependances": ["bwrap (binaire système)", "ast"],
    },
    "registre.py": {
        "theme_specifique": False,
        "objectif": "Mémoire scientifique SQLite (hypothèses, expériences, enseignements, statuts révisables).",
        "fonctions_cles": {},
        "limitations_connues": [
            "Colonnes contrat/validite/verification sur experiences : migration non-destructive, les lignes antérieures au 19/11/2026 restent validite='non_verifiee' même avec succes=1 — ne prouvent rien par elles-mêmes.",
        ],
        "dependances": ["sqlite3"],
    },
    "dev_agents_opencode.py": {
        "theme_specifique": False,
        "objectif": "Adaptateur AgentDev vers le CLI opencode (soumettre_developpement).",
        "fonctions_cles": {},
        "limitations_connues": [
            "opencode peut finir son travail (step_finish) sans jamais rendre la main — la conclusion se décide sur la PRODUCTION réelle (un .py écrit hors _labo.py), pas sur le code de sortie du process (corrigé le 19/11/2026, 3 pièges successifs documentés).",
        ],
        "dependances": ["opencode (CLI externe)"],
    },
    "live_server.py": {
        "theme_specifique": False,
        "objectif": "Page de débat (SSE), rendu markdown serveur pour les pages dossier (page_dossier), CSS des deux pages.",
        "fonctions_cles": {
            "page_dossier (ligne ~787)": "Page autonome pour les dossiers vivants (synthèses/preuves) — son <style> ne stylait PAS <strong> avant le 26/11/2026 (corrigé : font-weight 600 + couleur, même traitement que les titres).",
            "_markdown_vers_html (ligne ~726)": "Rendu markdown minimal côté serveur (titres, tableaux, gras, code) utilisé par page_dossier.",
        },
        "limitations_connues": [
            "PAGE_HTML (page de débat principale) a sa propre feuille de style séparée de page_dossier — un correctif CSS doit être appliqué aux deux si le défaut existe dans les deux.",
        ],
        "dependances": [],
    },
    "admin.py": {
        "theme_specifique": False,
        "objectif": "Serveur HTTP (routes /, /admin, /dossier, /rapport, /stop-serie), authentification par token, gestion multi-thèmes.",
        "fonctions_cles": {
            "_traiter_dossier": "GET /dossier?type=synthese|banalise|preuves — PUBLIC (aucune authentification), sert via live_server.page_dossier.",
        },
        "limitations_connues": [
            "admin.py IMPORTE live_server (BusLive/page_html) : contrairement à forum.py, un changement de live_server.py ou admin.py lui-même exige un REDÉMARRAGE du process (tmux forum-admin) pour être visible — jamais pkill, toujours tmux kill-session puis relance propre.",
        ],
        "dependances": ["live_server"],
    },
    "manifeste_banc.py": {
        "theme_specifique": False,
        "objectif": "Catalogue à la main des scripts d'expérience de banc/ (le pendant de ce fichier, côté science).",
        "fonctions_cles": {},
        "limitations_connues": [],
        "dependances": [],
    },
    "serie/enchainer_serie.py": {
        "theme_specifique": True,
        "themes_connus": ["labo-autonome"],
        "objectif": (
            "Enchaîneur de missions en série (mode surveillé --une-seule ou "
            "mode ouvert avec extraction automatique de la proposition "
            "suivante). PROPRE à labo-autonome — n'existe dans AUCUN autre "
            "thème (vérifié le 27/11/2026 : absent de forum/essai/mesia/"
            "recherche-ia)."
        ),
        "fonctions_cles": {
            "extraire_proposition (ligne ~245)": "Extrait la section « ## Proposition de mission suivante (<id>) » d'un rapport. BUG RÉEL TROUVÉ le 27/11/2026 : l'heuristique (préférer la DERNIÈRE occurrence dont les 7000 car. suivants contiennent 'quota') peut saisir une CITATION de la mission elle-même ou d'un agent qui rappelle les règles de format (qui contient aussi 'quota'), pas la vraie livraison — vérifié en rejouant la fonction contre rapport_075_2026-11-26T17-46-37.md : a renvoyé 629 car. de citation de I3/I4 au lieu de la vraie proposition de 3390 car. Non corrigé (pas de fix sûr identifié sans corpus de cas, cf. leçon claims_experimentales).",
            "valider_proposition_mechanique (ligne ~280)": "Valide forme (longueur 500-6000, mot 'quota', parse model_canonique) — ne vérifie JAMAIS que c'est le BON passage, seulement que CE QUI A ÉTÉ EXTRAIT a la bonne forme. Ne peut donc pas rattraper le bug ci-dessus.",
            "main (ligne ~368)": "--une-seule retourne AVANT tout calcul de budget/arrêt/extraction (vérifié dans le code) — aucune proposition n'est jamais écrite automatiquement en mode surveillé. --premiere <id> permet de reprendre sur une proposition déjà écrite à la main.",
            "lancer_mission (ligne ~133)": "Lit mission-<id>-proposition.md si présent, sinon le fichier par défaut de la série ; écrit point-reprise.json après chaque mission.",
        },
        "limitations_connues": [
            "Le gabarit d'écriture automatique d'une proposition (recherché aux 2 sites d'écriture du fichier) est : « # Mission <id> — PROPOSITION DU LABO (mode ouvert)\\n\\n## MODÈLE CANONIQUE DE LA MISSION\\n\\n» + corps extrait + \"\\n\" — toute reconstruction manuelle doit suivre EXACTEMENT ce gabarit.",
            "etat-serie.json peut rester à statut 'en_cours' avec un pid_forum déjà mort après une pause --une-seule réussie — ne jamais s'y fier seul, croiser avec tmux ls / pgrep.",
            "reglages_ouvert.gate_propositions doit correspondre au nombre RÉEL de sous-questions (P1/P2/P3) de la proposition injectée — un mismatch (ex. 3 attendues, 1 fournie) condamne systématiquement le gate à HOLD sur les sous-questions jamais définies (vécu et corrigé le 27/11/2026).",
        ],
        "dependances": ["model_canonique", "yaml"],
    },
}


def charger_ajouts(chemin):
    """Registre d'AJOUTS pour un futur fichier harnais pas encore relu à la
    main — même mécanisme que manifeste_banc.charger_ajouts."""
    if chemin is None:
        return {}
    try:
        donnees = json.loads(pathlib.Path(chemin).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return donnees if isinstance(donnees, dict) else {}


def decrire(nom_fichier, code_source, chemin_ajouts=None):
    """Combine le manifeste écrit à la main avec la signature de fonctions
    extraite EN DIRECT du code source fourni (toujours synchronisée)."""
    entree = MANIFESTE.get(nom_fichier) or charger_ajouts(chemin_ajouts).get(nom_fichier)
    if entree is None:
        return {"disponible": False,
                "raison_indisponible": "fichier non répertorié dans le manifeste — "
                                       "à faire relire avant tout usage par decrire_harnais"}
    resultat = dict(entree)
    resultat["fonctions_reelles_extraites_du_code"] = extraire_signature_fonctions(code_source)
    return resultat


def fichiers_disponibles(chemin_ajouts=None):
    """Allowlist : UNIQUE source de vérité pour les noms de fichiers que
    lire_code_harnais/decrire_harnais sont autorisés à servir."""
    ajouts = charger_ajouts(chemin_ajouts)
    return sorted(set(MANIFESTE) | set(ajouts))
