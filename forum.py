#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
forum.py — Orchestrateur de forum créatif multi-agents (phase 1 : exploration libre).

Ce script fait débattre plusieurs agents IA (chacun sur un modèle différent,
avec ou sans clé API) autour d'une mission. Pendant le débat, chaque agent peut :

  - chercher sur le web                       → outil `chercher_web` (Tavily) ;
  - inviter un nouvel agent spécialisé        → outil `inviter_agent`
    (le modèle proposé est VALIDÉ DYNAMIQUEMENT : existence, connecteur
    disponible, coût estimé < plafond, liste noire — sinon l'invitation
    est mise en attente et signalée dans le rapport) ;
  - proposer une ressource externe            → outil `proposer_ressource`
    (l'URL est contrôlée immédiatement par le script — trois états de
    confiance : [URL_OK] l'URL existe, [SOURCE_LUE] l'agent l'a lue,
    [CLAIM_SUPPORTE] une affirmation précise s'appuie dessus) ;
  - noter une piste de projet                 → outil `noter_piste`
    (mémoire persistante, statut a_creuser / active / abandonnee).

À la fin de la session, le script écrit rapport.md et met à jour
memoire.json, verifications.json et invitations.json.

Robustesse : si un fournisseur échoue (limite de débit, panne), le script
bascule automatiquement sur le fournisseur suivant de la chaîne de
l'agent ; si un agent invité ne peut jamais être appelé, il est retiré du
roster et le forum continue. Tout est séquentiel (aucun thread).

Usage :
  python forum.py                    # session normale (tours définis dans config.yaml)
  python forum.py --tours 2          # nombre de tours différent
  python forum.py --simulation       # test complet SANS clé API (agents simulés)
  python forum.py --verif-modeles    # liste les modèles actifs de chaque fournisseur
  python forum.py --headless         # mode administré (admin.py) : pas de serveur web,
                                     # événements écrits dans logs/evenements_<id>.jsonl
"""

import argparse
import collections
import datetime
import shutil
import uuid
import sqlite3
import importlib.util
import io
import json
import os
import py_compile
import re
import signal
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace

import httpx
import yaml
from dotenv import load_dotenv

try:  # SDK OpenAI — utilisé pour les fournisseurs AVEC clé
    from openai import OpenAI
except ImportError:  # pragma: no cover
    OpenAI = None

try:  # SDK Tavily — utilisé par l'outil chercher_web et la validation des invitations
    from tavily import TavilyClient
except ImportError:  # pragma: no cover
    TavilyClient = None

# Intégrité du modèle du problème (23/10/2026) : logique déterministe pure,
# sans appel LLM ni entrée/sortie. Voir model_integrity_design.md.
import model_canonique

# Prototypes permanents (09/12/2026, réorientation A/B) : registre de
# versions déterministe pur — cf. prototype_support.py.
import prototype_support

# Laboratoire de recherche autonome (17/11/2026) : bac à sable + registre
# scientifique, actifs seulement si config.yaml a forum.outils_experimentaux
# (cf. OUTILS_EXPERIMENTAUX ci-dessous). Hardlinkés entre thèmes comme
# model_canonique.py — forum-theme.sh doit aussi les lier.
import sandbox_experience
import registre
import manifeste_banc

# Thème « audit » (27/11/2026) : le forum audite son propre code et son
# propre usage — lecture seule + vérification mécanique (py_compile,
# suite de tests, rejeu d'une fonction réelle), jamais d'écriture sur le
# harnais. Actif seulement si forum.audit_code: true (cf. OPTIONNELS dans
# boucle_outils) — hardlinké comme manifeste_banc.py, forum-theme.sh doit
# aussi le lier.
import manifeste_harnais

# ---------------------------------------------------------------- chemins

DOSSIER = Path(__file__).resolve().parent  # dossier du projet (là où vit forum.py)

# ------------------------------------------------------------- utilitaires


def maintenant():
    """Date/heure locale de la machine, format ISO (ex. 2026-09-17T22:10:05+02:00)."""
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def horodatage_archive():
    """Horodatage pour le nom d'une archive de rapport :
    2026-09-18T09-30-05 (compatible nom de fichier, tri chronologique)."""
    return datetime.datetime.now().astimezone().strftime("%Y-%m-%dT%H-%M-%S")


def slugify(texte):
    """Transforme un texte en identifiant sûr : accents translittérés,
    minuscules et tirets, plafonné à 60 caractères (limite de nom de fichier)."""
    accents = str.maketrans("àâäéèêëîïôöùûüçœ", "aaaeeeeiioouuuco")
    texte = texte.strip().lower().translate(accents)
    texte = re.sub(r"[^a-z0-9]+", "-", texte)
    texte = texte.strip("-") or "agent"
    return texte[:60].rstrip("-") or "agent"


def slug_unique(texte, existants):
    """slugify + suffixe -2, -3... si le slug est déjà pris."""
    base, i, slug = slugify(texte), 2, slugify(texte)
    while slug in existants:
        slug, i = f"{base}-{i}", i + 1
    return slug


def ecrire_json(chemin, donnees):
    """Écrit un fichier JSON lisible (indenté, accents conservés)."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)


def charger_retours_non_lus():
    """Retours humains de la page de débat (logs/retours.jsonl, écrits par
    admin.py) non encore marqués lus. Triés par date croissante."""
    chemin = DOSSIER / "logs" / "retours.jsonl"
    if not chemin.exists():
        return []
    try:
        with open(chemin, encoding="utf-8") as f:
            lignes = [json.loads(l) for l in f if l.strip()]
    except (OSError, json.JSONDecodeError):
        return []
    non_lus = [e for e in lignes if not e.get("lu")]
    return sorted(non_lus, key=lambda e: e.get("date", ""))


def marquer_retours_lus():
    """Marque tous les retours lus (réécriture du journal)."""
    chemin = DOSSIER / "logs" / "retours.jsonl"
    if not chemin.exists():
        return
    try:
        with open(chemin, encoding="utf-8") as f:
            lignes = [json.loads(l) for l in f if l.strip()]
    except (OSError, json.JSONDecodeError):
        return
    for e in lignes:
        e["lu"] = True
    with open(chemin, "w", encoding="utf-8") as f:
        for e in lignes:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")


def ajouter_ligne_jsonl(chemin, entree):
    """Ajoute une ligne JSON à un journal (format JSON Lines, adapté aux logs fréquents)."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "a", encoding="utf-8") as f:
        f.write(json.dumps(entree, ensure_ascii=False) + "\n")


def ajouter_entree_json(chemin, entree):
    """Ajoute une entrée à un fichier JSON « liste » (recharge, ajoute, réécrit)."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    if chemin.exists():
        try:
            with open(chemin, encoding="utf-8") as f:
                donnees = json.load(f)
        except json.JSONDecodeError:
            donnees = []
    else:
        donnees = []
    if not isinstance(donnees, list):
        donnees = []
    donnees.append(entree)
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)


def chemin_journal(etat, cle):
    """Chemin d'un journal (« invitations » ou « verifications »).
    En mode simulation, les journaux vont dans des fichiers séparés
    (simulation_*.json) pour ne pas polluer les journaux réels."""
    if etat["simulation"]:
        return DOSSIER / f"simulation_{cle}.json"
    return DOSSIER / etat["config"]["memoire"][cle]


def _sigterm(signum, frame):
    """SIGTERM (arrêt administrateur en mode --headless) → même chemin que
    Ctrl+C : la boucle s'arrête et un rapport partiel est écrit."""
    raise KeyboardInterrupt()


def emettre(etat, type_evenement, **donnees):
    """Émet un événement vers le mode --live (voir live_server.py) et/ou vers
    le fichier d'événements du mode --headless (relu par admin.py).
    Silencieuse en cas de panne du canal : le forum continue toujours,
    avec ou sans streaming.

    18/11/2026 : horodatage ajouté ici, point d'émission UNIQUE pour tous les
    types d'événements (live + headless) — avant ce jour, aucun événement
    n'en portait, rendant la corrélation chronologique possible seulement via
    le mtime des fichiers (ex. logs/evenements_*.jsonl vs rapports/*.md), une
    méthode indirecte utilisée pour reconstituer la chronologie Codex du
    17-18/11 faute de mieux. Même format que appels_api.jsonl/admin.jsonl
    ('date', ISO 8601 UTC, secondes) pour rester cohérent entre les logs."""
    donnees.setdefault("horodatage", datetime.datetime.now(datetime.timezone.utc)
                       .isoformat(timespec="seconds"))
    bus = etat.get("bus")
    if bus:
        try:
            bus.emettre(type_evenement, **donnees)
        except Exception:
            pass
    fichier = etat.get("evenements_fichier")
    if fichier:
        try:
            with open(fichier, "a", encoding="utf-8") as f:
                f.write(json.dumps({"type": type_evenement, **donnees},
                                   ensure_ascii=False) + "\n")
        except Exception:
            pass


def signaler_incident(etat, message, agent_nom=None):
    """Journalise un incident (rapport + éventuellement flux --live)."""
    etat.setdefault("incidents", []).append(message)
    emettre(etat, "incident", agent=agent_nom, message=message)


# -------------------------------------------------- chargement de la config


def charger_config():
    """Charge config.yaml. Quitte avec un message clair si le fichier manque."""
    chemin = DOSSIER / "config.yaml"
    if not chemin.exists():
        sys.exit("ERREUR : config.yaml introuvable dans le dossier du script.")
    with open(chemin, encoding="utf-8") as f:
        return yaml.safe_load(f)


def spec_fournisseur(config, nom):
    """Renvoie la définition d'un fournisseur (sans clé ou avec clé), ou None."""
    for section in ("sans_cle", "avec_cle"):
        if nom in config["fournisseurs"].get(section, {}):
            return config["fournisseurs"][section][nom]
    return None


def cle_fournisseur(config, nom):
    """Clé API d'un fournisseur : .env pour les fournisseurs avec clé,
    clé factice pour les fournisseurs sans clé qui en exigent une (keylessai),
    None pour les endpoints totalement ouverts (pollinations)."""
    if nom in config["fournisseurs"].get("sans_cle", {}):
        return config["fournisseurs"]["sans_cle"][nom].get("cle_factice")
    if nom in config["fournisseurs"].get("avec_cle", {}):
        return os.environ.get(config["fournisseurs"]["avec_cle"][nom]["api_key_env"])
    return None


# ------------------------------------------------------------ mémoire


def charger_memoire(config):
    """Charge memoire.json, ou renvoie une mémoire vide au premier lancement."""
    chemin = DOSSIER / config["memoire"]["fichier"]
    if chemin.exists():
        with open(chemin, encoding="utf-8") as f:
            return json.load(f)
    return {"version": 1, "ressources": [], "sources_reflexion": [],
            "pistes": [], "agents_recrutes": [], "sessions": []}


def initialiser_fichiers_memoire(config):
    """Crée les fichiers de mémoire/journaux vides s'ils n'existent pas encore."""
    memoire = charger_memoire(config)
    chemin_memoire = DOSSIER / config["memoire"]["fichier"]
    if not chemin_memoire.exists():
        ecrire_json(chemin_memoire, memoire)
    for cle in ("verifications", "invitations"):
        chemin = DOSSIER / config["memoire"][cle]
        if not chemin.exists():
            ecrire_json(chemin, [])


def resume_memoire(memoire, limite, outils_experimentaux=False):
    """Résumé compact de la mémoire, injecté dans le contexte de chaque agent.
    Borné pour ne pas faire exploser la taille du prompt."""
    non_vide = any(memoire.get(cle) for cle in
                   ("ressources", "sources_reflexion", "pistes", "agents_recrutes", "sessions"))
    if not non_vide:
        return "## Mémoire des sessions précédentes\nAucune session précédente : le forum démarre de zéro."
    lignes = ["## Mémoire des sessions précédentes"]
    appuyees = [r for r in memoire["ressources"] if r.get("statut") == "CLAIM_SUPPORTE"]
    if appuyees:
        lignes.append("Ressources [CLAIM_SUPPORTE] (affirmations appuyées) :")
        for r in appuyees[-limite:]:
            lignes.append(f"- {r['nom']} ({r.get('categorie', 'autre')}) : {r['url']}"
                          f" — {r.get('claim', '')[:160]}")
    lues = [r for r in memoire["ressources"] if r.get("statut") == "SOURCE_LUE"]
    if lues:
        lignes.append("Ressources [SOURCE_LUE] (lues, citables) :")
        for r in lues[-limite:]:
            lignes.append(f"- {r['nom']} ({r.get('categorie', 'autre')}) : {r['url']}")
    if memoire["sources_reflexion"]:
        lignes.append("Sources de réflexion intégrées :")
        for r in memoire["sources_reflexion"][-limite:]:
            # Mission 017 : une source importée de la MÉMOIRE n'a pas été
            # consultée cette session — afficher l'étiquette héritée sans la
            # faire passer pour une validation de la session courante. Gate
            # sur outils_experimentaux : Relaiflow garde son affichage exact.
            if outils_experimentaux:
                lignes.append(f"- {r['nom']} : {r['url']} "
                              f"[héritée de mémoire — session antérieure, "
                              f"non consultée cette session]")
            else:
                lignes.append(f"- {r['nom']} : {r['url']} [{r.get('statut', '?')}]")
    if memoire["pistes"]:
        lignes.append("Pistes déjà explorées (statut entre parenthèses) :")
        for p in memoire["pistes"][-limite:]:
            lignes.append(f"- {p['titre']} ({p.get('statut', '?')}) — {p.get('notes', '')[:200]}")
    if memoire["agents_recrutes"]:
        lignes.append("Agents déjà recrutés lors de sessions passées :")
        for a in memoire["agents_recrutes"][-limite:]:
            lignes.append(f"- {a['role']} (modèle {a.get('modele', '?')})")
    if memoire["sessions"]:
        lignes.append(f"{len(memoire['sessions'])} session(s) passée(s) : "
                      + ", ".join(s.get("date", "?")[:16] for s in memoire["sessions"][-5:]))
    return "\n".join(lignes)


def regles_communes():
    """Règles appliquées à TOUS les agents (initiaux comme invités)."""
    return """## Règles du forum (obligatoires pour tous les agents)

**Rigueur factuelle**
- Toute affirmation factuelle doit être accompagnée d'une URL source.
  Sans URL, marque-la [HYPOTHESE] (et non [FAIT]).
- Avant de proposer une ressource (outil `proposer_ressource`), vérifie son
  existence : cherche son nom exact avec `chercher_web` et confirme l'URL.
- Si aucune source fiable n'est trouvée : écris-le explicitement. N'invente jamais.
- Distingue clairement dans tes contributions : ce que je sais / ce que je
  suppose / ce que j'ignore.

**Ressources — trois états de confiance (échelle, jamais binaire)**
- [URL_OK] : l'URL répond (contrôle automatique du forum). La ressource
  existe, mais son contenu n'a pas forcément été lu.
- [SOURCE_LUE] : l'agent déclare avoir lu la source (`lu=true` dans
  `proposer_ressource`). Citable dans les contributions.
- [CLAIM_SUPPORTE] : une affirmation précise est appuyée par la source
  (paramètre `claim`). Seul état qui autorise à affirmer un fait au nom
  de la source.
- N'utilise dans tes contributions que des ressources [SOURCE_LUE] ou
  [CLAIM_SUPPORTE] ; [URL_OK] est une piste, pas une preuve.
- Outils en lecture seule : `chercher_web` ne télécharge rien, n'installe
  rien, ne contacte rien automatiquement.

**Invitations (validation dynamique)**
- `inviter_agent(role, modele, justification, ...)` propose un nouvel expert.
  Le forum valide lui-même le modèle : existence (recherche web), connecteur
  disponible (fournisseur sans clé ou clé fournie), coût estimé par appel
  sous le plafond, absence de la liste noire. Plafond dur : 15 agents.
- `mode_acces` : « sans_cle » (fournisseur gratuit, prioritaire en exploration)
  ou « avec_cle » (préciser alors le fournisseur dans le paramètre `fournisseur`).
- Si la validation échoue, l'invitation est mise en attente et signalée dans
  le rapport — ce n'est pas grave, le débat continue sans ce modèle.

**Modèle canonique de la mission (intégrité du raisonnement)**
- Le prompt système contient le MODÈLE CANONIQUE de la mission (question
  exacte, acteurs, flux, invariants, hypothèses structurantes, vocabulaire).
  Ce modèle est IMPOSÉ : tu raisonnes avec lui tel quel.
- Tu ne modifies jamais implicitement ce modèle. Si tu contestes un invariant,
  un acteur ou un flux : déclare-le explicitement avec l'outil
  `proposer_changement_modele`, et continue de raisonner avec le modèle en
  vigueur tant que ta proposition n'est pas approuvée par l'arbitre finaliseur.
- Les hypothèses structurantes ne sont PAS des faits : ne les reformule pas
  comme des faits établis (« tous… », « en réalité… ») sans source
  [CLAIM_SUPPORTE].
- Le vocabulaire imposé par la mission est obligatoire : un terme banni ne
  s'emploie jamais seul (précise par exemple « émetteur de la facture » au
  lieu de « client »).
- Une répétition entre agents n'est PAS une convergence : si plusieurs agents
  tirent la même conclusion des mêmes prémisses ou de la même source, c'est
  UN seul raisonnement — cherchez des validations indépendantes.
- Quand tu tires une inférence, déclare-la au format :
  [INFERENCE]
  Prémisses : P1 ; P2.
  Conclusion : C.
  (le forum la valide : contredit-elle un invariant ? les prémisses la
  soutiennent-elles ?)
- Ne pivote pas : une proposition de nouveau produit/objectif hors de la
  question de la mission est un PIVOT_PROPOSAL, pas une réponse à la mission.

**Langue**
- Rédige TOUTES tes contributions et réponses en français : le forum, la
  mission et le rapport final sont en français.

**Phase**
- Phase 1 : exploration libre. Pas de contraintes légales ou éthiques à ce
  stade, aucune exécution, aucun contact avec le monde réel hors recherche web."""


def _observations_externes(dossier):
    """07/12/2026 (demande Christophe) : observations externes déposées par
    l'opérateur ou des reviewers dans pieces-labo/OBSERVATIONS-EXTERNES.md.
    Le labo les EXAMINE (jamais ne les applique d'office) et tranche chacune
    via l'outil examiner_observation. Format : « ## O<id> — statut: <statut> »
    suivi du texte de l'observation."""
    chemin = dossier / "pieces-labo" / "OBSERVATIONS-EXTERNES.md"
    if not chemin.is_file():
        return []
    obs, courant = [], None
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##\s+(O\d+)\s*—\s*statut:\s*(\S+)", ligne)
        if m:
            courant = {"id": m.group(1), "statut": m.group(2), "texte": ""}
            obs.append(courant)
        elif courant is not None and ligne.strip():
            if courant["texte"]:
                courant["texte"] += " " + ligne.strip()
            else:
                courant["texte"] = ligne.strip()
    return obs


def _resume_observations(dossier):
    """Les observations EN ATTENTE, injectées au prompt avec la consigne de
    PARCIMONIE : examiner, jamais appliquer d'office ; tout infléchissement
    du cap passe par un verdict écrit (intégrée/réfutée/partielle)."""
    en_attente = [o for o in _observations_externes(dossier)
                  if o["statut"] == "en_attente"]
    if not en_attente:
        return ""
    lignes = ["## Observations externes en attente d'examen (déposées par "
              "l'opérateur ou des reviewers)",
              "À EXAMINER, PAS À APPLIQUER : chaque observation est "
              "INTÉGRÉE, RÉFUTÉE ou intégrée PARTIELLEMENT — toujours avec "
              "justification écrite via l'outil examiner_observation. Une "
              "observation n'infléchit le cap que par un verdict écrit ; la "
              "réfuter avec preuve est un résultat tout aussi légitime que "
              "l'intégrer."]
    for o in en_attente:
        lignes.append(f"- {o['id']} : {o['texte'][:300]}")
    return "\n".join(lignes)


def outil_examiner_observation(arguments, etat, agent, tour):
    """07/12/2026 (demande Christophe) : le labo TRANCHE une observation
    externe — verdict écrit obligatoire, tracé horodaté dans le fichier.
    La parcimonie s'exerce par le verdict motivé, jamais par le silence."""
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    id_obs = str(arguments.get("id") or "").strip()
    verdict = str(arguments.get("verdict") or "").strip()
    justification = str(arguments.get("justification") or "").strip()
    if verdict not in ("integree", "refutee", "partielle"):
        return ("ERREUR : verdict exigé — integree | refutee | partielle "
                "(une observation peut légitimement être réfutée avec "
                "preuve).")
    if len(justification) < 20:
        return ("ERREUR : justification exigée (au moins 20 caractères) — "
                "pourquoi ce verdict, avec la preuve ou l'argument.")
    chemin = DOSSIER / "pieces-labo" / "OBSERVATIONS-EXTERNES.md"
    if not chemin.is_file():
        return "ERREUR : aucun fichier d'observations externes."
    texte = chemin.read_text(encoding="utf-8")
    motif = re.compile(rf"^(##\s+{re.escape(id_obs)}\s*—\s*statut:)\s*\S+",
                       re.M)
    nouveau = (rf"\1 {verdict} — examinée par {agent['nom']} (tour {tour}, "
               f"{datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')} UTC)"
               f" : {justification}")
    texte, n = motif.subn(nouveau, texte, count=1)
    if n == 0:
        return (f"ERREUR : observation {id_obs} inconnue — identifiants "
                "disponibles : " + ", ".join(
                    o["id"] for o in _observations_externes(DOSSIER)) + ".")
    chemin.write_text(texte, encoding="utf-8")
    etat.setdefault("observations_examinees", []).append(
        {"agent": agent["nom"], "tour": tour, "id": id_obs,
         "verdict": verdict, "justification": justification})
    emettre(etat, "observation_examinee", agent=agent["nom"], tour=tour,
            id=id_obs, verdict=verdict)
    return ("[OBSERVATION TRANCHÉE] " + id_obs + " → " + verdict.upper()
            + " — tracé horodaté dans OBSERVATIONS-EXTERNES.md et visible "
            "au rapport. L'observation n'infléchit le cap qu'à travers ce "
            "verdict écrit.")


def outil_calculer(arguments, etat, agent, tour):
    """08/12/2026 (revue externe, P0) : exécute un CALCUL python (numpy)
    sur un metrics.json archivé — SANS consommer le quota de développement
    (ce n'est pas une expérience : rien n'entre au registre, aucun _labo).
    Les agents débattaient de chiffres qu'ils ne pouvaient pas vérifier
    (mission 199 : bootstrap discuté, jamais exécuté) : cet outil est la
    calculette du laboratoire. Le code reçoit DONNEES (metrics.json) et
    des helpers (lignes(), colonne(nom), ic_bootstrap(valeurs)) ; la
    sortie stdout est renvoyée, plafonnée."""
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    code = str(arguments.get("code") or "").strip()
    if not code:
        return "ERREUR : code exigé — le calcul python à exécuter."
    if len(code) > 4000:
        return "ERREUR : code plafonné à 4000 caractères."
    experience_id = arguments.get("experience_id")
    dossier_arg = (arguments.get("dossier") or "").strip()
    chemin = None
    if experience_id is not None:
        if not etat.get("registre_con"):
            return "ERREUR : registre scientifique indisponible sur ce thème."
        ligne = etat["registre_con"].execute(
            "SELECT dossier_resultat FROM experiences WHERE id = ?",
            (experience_id,)).fetchone()
        if ligne is None:
            return f"ERREUR : expérience id={experience_id} inconnue du registre."
        chemin = Path(ligne[0] or "")
    elif dossier_arg:
        if Path(dossier_arg).is_absolute():
            return ("ERREUR : dossier relatif attendu (sous experiences_labo/) — "
                    "pas un chemin absolu.")
        chemin = DOSSIER / dossier_arg
    # 17/12/2026 : mode CALCULETTE PURE (ni experience_id ni dossier) — une
    # mission de vérification de fiches n'a ni expérience au registre ni
    # metrics.json, et l'outil refusait de servir : le Critique de la 343 a
    # fait l'arithmétique à la main, s'est trompé de 10 sur une somme, et a
    # rendu un NON_CONCLUANTE artefactuel. Sans source, DONNEES est vide et
    # AUCUN dossier n'est monté — strictement moins de capacité que le mode
    # archivé, l'agent fournit ses nombres dans son code.
    fichier = None
    if chemin is not None:
        fichier = chemin / "metrics.json"
        if not fichier.is_file():
            return (f"ERREUR : metrics.json absent de {chemin} — vérifie le "
                    "dossier (lire_resultats pour lister les données).")
    source = (f"json.load(open({json.dumps(str(fichier))}, encoding='utf-8'))"
              if fichier is not None else "[]")
    enveloppe = (
        "import json, math, statistics\n"
        "import numpy as np\n"
        f"_BRUT = {source}\n"
        "if isinstance(_BRUT, dict):\n"
        "    COLS = _BRUT.get('colonnes') or []\n"
        "    LIGNES = _BRUT.get('lignes') or []\n"
        "else:\n"
        "    COLS = []\n"
        "    LIGNES = _BRUT\n"
        "def lignes():\n"
        "    return LIGNES\n"
        "def colonne(nom):\n"
        "    l = lignes()\n"
        "    if not l:\n"
        "        return []\n"
        "    if isinstance(l[0], dict):\n"
        "        return [float(x[nom]) for x in l\n"
        "                if nom in x and x[nom] is not None]\n"
        "    cols = COLS\n"
        "    if nom in cols:\n"
        "        i = cols.index(nom)\n"
        "        return [float(x[i]) for x in l if x[i] is not None]\n"
        "    return []\n"
        "def ic_bootstrap(valeurs, n=10000, graine=20261208, percentile=95):\n"
        "    rng = np.random.default_rng(graine)\n"
        "    moy = []\n"
        "    for _ in range(n):\n"
        "        e = rng.choice(valeurs, size=len(valeurs), replace=True)\n"
        "        moy.append(float(np.mean(e)))\n"
        "    q = (100 - percentile) / 2\n"
        "    return float(np.percentile(moy, q)), float(np.percentile(moy, 100 - q))\n"
        + code)
    dossier_calc = DOSSIER / "experiences_labo" / "_calculs" / (
        datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "-"
        + uuid.uuid4().hex[:6])
    # PAS de mkdir ici : le backend exige un dossier inexistant (il le crée
    # lui-même avec exist_ok=False — piège de l'horodatage documenté) ;
    # seule la racine _calculs est créée.
    dossier_calc.parent.mkdir(parents=True, exist_ok=True)
    # purge des calculs plus vieux que 24 h (le dossier reste propre)
    racine_calc = DOSSIER / "experiences_labo" / "_calculs"
    try:
        for ancien in racine_calc.iterdir():
            if ancien.is_dir() and (datetime.datetime.now()
                                    - datetime.datetime.fromtimestamp(
                                        ancien.stat().st_mtime)
                                    > datetime.timedelta(hours=24)):
                shutil.rmtree(ancien, ignore_errors=True)
    except Exception:  # noqa: BLE001
        pass
    backend = etat.get("backend_execution") or sandbox_experience.ExecutionLocaleBubblewrap()
    # le bwrap ne monte que le dossier d'exécution + /usr//lib//etc : le
    # metrics.json archivé doit être monté en LECTURE SEULE explicitement
    # (mécanisme dossiers_lecture du backend).
    if not getattr(backend, "dossiers_lecture", None):
        backend.dossiers_lecture = []
    if chemin is not None and str(chemin) not in backend.dossiers_lecture:
        backend.dossiers_lecture = list(backend.dossiers_lecture) + [str(chemin)]
    try:
        spec = sandbox_experience.SpecExperience(
            origine="nouveau", dossier_sortie=dossier_calc,
            code=enveloppe, timeout_s=60)
        resultat = backend.executer(spec)
        succes = bool(resultat.succes)
        sortie = (resultat.stdout or "").strip()[-3000:]
        err = (resultat.stderr or "").strip()[-500:]
    except Exception as e:  # noqa: BLE001
        succes, sortie, err = False, "", f"{type(e).__name__}: {e}"
    emettre(etat, "calcul_effectue", agent=agent["nom"], tour=tour,
            succes=succes, experience_id=experience_id, dossier=dossier_arg)
    if not succes:
        return ("[CALCUL ÉCHOUÉ] " + (err or "échec sans message")
                + " — corrige le code et réessaie (aucun quota consommé).")
    return ("[CALCUL] résultat (stdout, plafonné à 3000 car.) :\n"
            + (sortie or "(aucune sortie)"))

def resume_enseignements(registre_con, max_enseignements=12, max_car_enonce=220):
    """Mémoire méthodologique (18/11/2026) injectée dans system_prompt() —
    distincte des hypothèses scientifiques (registre.hypotheses) : porte sur
    LA MÉTHODE, pas sur un mécanisme neuronal. Les plus récents en premier
    (les plus susceptibles de concerner un problème pas encore résolu) ;
    'contredit_depuis' explicitement signalé pour ne jamais faire confiance
    à un enseignement silencieusement obsolète (même principe que
    statut_historique pour les hypothèses — jamais un écrasement silencieux).

    19/11/2026 : chaque enseignement est préfixé par son identifiant CITABLE
    « R<id> » et, quand elle existe, par sa regle_courte (distillat court et
    vérifiable) — l'enonce long reste le repli. L'identifiant rend l'usage
    MESURABLE dans les archives de session (un agent peut citer « R3 »,
    un comptage lexical exact le retrouve — cf. mesure d'usage)."""
    lignes_rows = registre.lister_enseignements(registre_con)
    if not lignes_rows:
        return ""
    lignes = ["## Enseignements méthodologiques des sessions précédentes",
             "(règle citable R<id>, catégorie, puis contenu — appliquez-les, ne les redécouvrez pas à vos frais)"]
    for eid, categorie, enonce, provenance, niveau, _circ, _cycle, regle in \
            list(reversed(lignes_rows))[:max_enseignements]:
        marque = " [CONTREDIT DEPUIS, ne plus appliquer tel quel]" if niveau == "contredit_depuis" else ""
        contenu = (regle or enonce or "")[:max_car_enonce]
        lignes.append(f"- R{eid}. [{categorie}]{marque} {contenu} "
                      f"(source : {provenance or '?'})")
    return "\n".join(lignes)


def system_prompt(agent, etat):
    """Message système d'un agent : prompt du fichier + mission + règles + mémoire
    longue (niveau long terme). La mémoire longue (memoire_longue.md) est le
    résumé structuré de TOUTES les sessions précédentes, borné en tokens. Si le
    fichier n'existe pas encore (première session après le déploiement), repli
    sur le résumé de memoire.json — le forum ne démarre jamais sans mémoire."""
    fichier = DOSSIER / agent["prompt_fichier"]
    base = fichier.read_text(encoding="utf-8") if fichier.exists() else ""
    ctx = etat["config"].get("contexte", {})
    memoire_longue = etat.get("memoire_longue")
    if memoire_longue:
        partie_memoire = borner_tokens(memoire_longue,
                                       ctx.get("max_tokens_memoire_longue", 1500))
    else:
        partie_memoire = resume_memoire(
            etat["memoire"], etat["config"]["memoire"]["limite_resume"],
            bool(etat["config"]["forum"].get("outils_experimentaux")))
    parties = [base.strip(),
               f"## Mission du forum\n{etat['config']['mission'].strip()}",
               regles_communes()]
    # --- intégrité du modèle (23/10/2026) : modèle canonique + derniers
    # verdicts du garde, injectés à chaque appel. L'état vit dans etat : il
    # échappe au fenêtrage de l'historique (cause n°1 de l'oubli en session).
    integrite = etat["config"].get("integrite_modele", {})
    if integrite.get("actif", True):
        modele = etat.get("modele_canonique") or model_canonique.modele_vide(
            etat["config"]["mission"])
        parties.append(model_canonique.resume_modele(
            modele, integrite.get("max_tokens_modele_canonique", 1200)))
        controles = model_canonique.resume_controles(
            etat.get("journal_integrite", []),
            integrite.get("max_controles_injectes", 5))
        if controles:
            parties.append(controles)
    # --- mémoire méthodologique (18/11/2026) : enseignements des sessions
    # PASSÉES (et de la session en cours, si déjà enregistrés plus tôt dans
    # ce même tour) — distincte de memoire_longue (narratif) et du modèle
    # canonique (invariants de LA mission). Désactivable (config.yaml,
    # injecter_enseignements: false) pour l'expérience comparative avec/sans.
    if etat["config"]["forum"].get("outils_experimentaux") and etat.get("registre_con") \
            and etat["config"]["forum"].get("injecter_enseignements", True):
        resume_ens = resume_enseignements(etat["registre_con"])
        if resume_ens:
            parties.append(resume_ens)
    # --- observations externes (07/12/2026, demande Christophe) : déposées
    # par l'opérateur/reviewers, EXAMINÉES par le labo avec parcimonie —
    # jamais appliquées d'office, tranchées par verdict écrit.
    if etat["config"]["forum"].get("outils_experimentaux"):
        resume_obs = _resume_observations(DOSSIER)
        if resume_obs:
            parties.append(resume_obs)
    # --- MISSION_CONFLICT / question active de session (16/11/2026) : quand
    # la question canonique enfreint une interdiction de la mission, elle est
    # retirée du champ rédactionnel. La question active de session la remplace
    # pour TOUS les contrôles de dérive. Injecté à chaque appel (l'état vit
    # dans etat : il échappe au fenêtrage de l'historique).
    if etat.get("mission_conflit"):
        conflits = "\n".join(f"- clause enfreinte : « {c['expression']} » ({c['extrait']})"
                             for c in etat["mission_conflit"])
        parties.append("## MISSION_CONFLICT — la question canonique est INTERDITE\n"
                       + conflits + "\n"
                       "La question exacte du modèle canonique enfreint la mission "
                       "elle-même : elle ne doit PLUS être traitée ni rédigée. Proposez "
                       "un nouvel ANGLE avec l'outil proposer_angle (une question "
                       "alternative qui respecte la mission et ne reformule pas une page "
                       "déjà publiée) AVANT de rédiger quoi que ce soit. Tant que la "
                       "question active de session n'est pas acceptée, toute contribution "
                       "rédactionnelle est hors champ.")
    question_active = etat.get("question_active")
    if question_active:
        parties.append("## Question active de session\n" + question_active
                       + "\nC'est ELLE la question à traiter : les contrôles de dérive "
                       "comparent vos contributions à CETTE question. La question "
                       "canonique d'origine reste dans le modèle pour l'historique, "
                       "elle ne sert plus de référence rédactionnelle.")
    historique = etat.get("angle_history") or []
    if len(historique) > 1:
        parties.append("Angles déjà acceptés pendant la session (historique — ne "
                       "proposez pas une reformulation de ces familles) : "
                       + " | ".join(historique))
    parties.append(partie_memoire)
    return "\n\n".join(p for p in parties if p)


# ------------------------------------------------------------ outils (schémas)


OUTILS = [
    {"type": "function", "function": {
        "name": "chercher_web",
        "description": ("Recherche sur le web (lecture seule) : découvre des outils, API, "
                        "services, articles, études, méthodologies. Ne télécharge rien, "
                        "n'installe rien, ne contacte rien."),
        "parameters": {"type": "object",
                       "properties": {"requete": {"type": "string",
                                                  "description": "La requête de recherche, précise."}},
                       "required": ["requete"]}}},
    {"type": "function", "function": {
        "name": "inviter_agent",
        "description": ("Propose d'inviter un nouvel agent expert au forum. Le forum valide "
                        "dynamiquement le modèle (existence, connecteur disponible, coût, liste "
                        "noire). Plafond : 15 agents. Sans validation, l'invitation est mise en "
                        "attente et signalée dans le rapport."),
        "parameters": {"type": "object", "properties": {
            "role": {"type": "string", "description": "Le rôle/expertise de l'agent invité (ex. « Économiste des plateformes »)."},
            "modele": {"type": "string", "description": "Nom exact du modèle (ex. « deepseek », « qwen3-max »). Un modèle déjà au catalogue du forum est accepté immédiatement."},
            "justification": {"type": "string", "description": "Pourquoi cet agent manque au débat, format conseillé « je manque d'expertise en X pour Y »."},
            "mode_acces": {"type": "string", "enum": ["sans_cle", "avec_cle"], "description": "« sans_cle » (fournisseur gratuit, prioritaire) ou « avec_cle » (clé API nécessaire)."},
            "fournisseur": {"type": "string", "description": "Si avec_cle : nom du fournisseur configuré (groq, mistral, deepseek, together, fireworks)."},
            "editeur": {"type": "string", "description": "Éditeur ou fournisseur du modèle (ex. « Alibaba », « xAI »)."},
            "url_doc": {"type": "string", "description": "URL de la documentation officielle du modèle."},
        }, "required": ["role", "modele", "justification"]}}},
    {"type": "function", "function": {
        "name": "proposer_ressource",
        "description": ("Propose une ressource avec son URL. Le contrôleur du forum vérifie "
                        "l'URL immédiatement (HTTP) : [URL_OK] si elle répond, [URL_INVALIDE] "
                        "ou [URL_NON_CONFIRMEE] sinon. Échelle de confiance : [URL_OK] = "
                        "l'URL existe ; [SOURCE_LUE] = tu as lu la source (lu=true) ; "
                        "[CLAIM_SUPPORTE] = une affirmation précise s'appuie dessus (claim). "
                        "N'utilise dans tes contributions que des ressources [SOURCE_LUE] ou "
                        "[CLAIM_SUPPORTE]."),
        "parameters": {"type": "object", "properties": {
            "nom": {"type": "string", "description": "Nom exact de la ressource."},
            "url": {"type": "string", "description": "URL officielle de la ressource."},
            "categorie": {"type": "string", "enum": ["outil", "api", "service", "article", "etude", "methodologie", "autre"],
                          "description": "Catégorie (article/etude/methodologie = source de réflexion)."},
            "description": {"type": "string", "description": "Ce que c'est et pourquoi c'est utile au débat."},
            "lu": {"type": "boolean", "description": "true si tu as effectivement lu le contenu de la source (état SOURCE_LUE)."},
            "claim": {"type": "string", "description": "L'affirmation précise que cette source appuie (état CLAIM_SUPPORTE). À ne renseigner que si tu l'as lue et qu'elle soutient réellement cette affirmation."},
        }, "required": ["nom", "url", "description"]}}},
    {"type": "function", "function": {
        "name": "noter_piste",
        "description": ("Note une piste de projet dans la mémoire persistante du forum, avec "
                        "son statut (a_creuser / active / abandonnee)."),
        "parameters": {"type": "object", "properties": {
            "titre": {"type": "string", "description": "Titre court de la piste."},
            "statut": {"type": "string", "enum": ["a_creuser", "active", "abandonnee"]},
            "notes": {"type": "string", "description": "Pourquoi ce statut, ce qu'il reste à explorer."},
        }, "required": ["titre", "statut"]}}},
    {"type": "function", "function": {
        "name": "proposer_changement_modele",
        "description": ("Propose une modification du MODÈLE CANONIQUE de la mission (un "
                        "invariant, un acteur, un flux). La proposition est CONSERVÉE "
                        "(MODEL_CHANGE_PROPOSAL) mais le modèle canonique reste en vigueur "
                        "pour tous les agents tant que l'arbitre finaliseur ne l'a pas "
                        "approuvée avec une preuve. Utilise cet outil au lieu de contredire "
                        "silencieusement un invariant dans une contribution."),
        "parameters": {"type": "object", "properties": {
            "invariant": {"type": "string", "description": "Identifiant de l'invariant contesté (ex. « I4 »), ou « nouveau » pour proposer un ajout."},
            "proposition": {"type": "string", "description": "La formulation proposée pour l'invariant, ou « supprimer »."},
            "justification": {"type": "string", "description": "Pourquoi le modèle doit changer."},
            "sources": {"type": "array", "items": {"type": "string"},
                        "description": "URLs [SOURCE_LUE]/[CLAIM_SUPPORTE] qui appuient le changement."},
        }, "required": ["invariant", "proposition", "justification"]}}},
    {"type": "function", "function": {
        "name": "proposer_angle",
        "description": ("Propose un ANGLE : une nouvelle question de session quand la "
                        "question canonique est interdite (MISSION_CONFLICT) ou improductive. "
                        "Quand un MISSION_CONFLICT est actif et qu'aucune question active "
                        "n'existe encore, la première proposition qui passe l'anti-doublon "
                        "mécanique (hors interdictions de la mission, pas une reformulation "
                        "d'une page déjà publiée) est ACCEPTÉE immédiatement : elle devient "
                        "la question active de session, que le Model Guardian compare ensuite "
                        "à toutes les contributions. Sinon, la proposition est conservée et "
                        "tranchée par l'arbitre finaliseur en fin de session."),
        "parameters": {"type": "object", "properties": {
            "question": {"type": "string", "description": "La formulation exacte de la nouvelle question de session (un angle éditorial précis, pas un simple synonyme de la question interdite)."},
            "justification": {"type": "string", "description": "Pourquoi cet angle respecte la mission et apporte une valeur neuve."},
        }, "required": ["question", "justification"]}}},
]

# Outils du laboratoire de recherche autonome (17/11/2026) — JAMAIS dans
# OUTILS lui-même : activés uniquement si config.yaml a
# forum.outils_experimentaux: true (lu au point d'appel d'appeler_modele),
# pour ne jamais les exposer à Relaiflow/essai/mesia. Cf.
# recherche-ia/AUDIT-LABO-AUTONOME-20261117.md §3.
OUTILS_EXPERIMENTAUX = [
    {"type": "function", "function": {
        "name": "decrire_experience",
        "description": ("Donne la vérité VÉRIFIÉE sur un script de banc/ (ou, sans argument, "
                        "la liste des scripts) : objectif, paramètres réellement acceptés "
                        "(extraits du code, jamais une supposition), signification exacte de "
                        "chaque métrique de sortie (ex. old_mse/new_mse), conditions "
                        "comparées, limitations, dépendances. À CONSULTER AVANT tout appel à "
                        "demander_experience, et avant de tirer une conclusion d'un résultat "
                        "déjà obtenu — ne jamais deviner la signature ou le sens d'une "
                        "métrique depuis son nom."),
        "parameters": {"type": "object", "properties": {
            "script": {"type": "string", "description": "Nom du script (ex. « plasticite.py »). Omettre pour la liste des scripts disponibles."},
        }, "required": []}}},
    {"type": "function", "function": {
        "name": "verifier_fait_interface",
        "description": ("Répond à une question FACTUELLE sur l'interface d'exécution du "
                        "laboratoire avec la réponse CANONIQUE calculée par le système "
                        "(zéro opinion, zéro vote d'agents). À utiliser pour TRANCHER un "
                        "désaccord technique par la preuve au lieu de débattre : la réponse "
                        "est la vérité vérifiée du code. Questions couvertes : "
                        "execution_principale_arguments (avec quels arguments l'exécution "
                        "principale de soumettre_developpement est-elle lancée ?), "
                        "transmission_parametres (comment les paramètres arrivent-ils au "
                        "script ?), ou_sont_les_scripts (où vivent les scripts exécutables "
                        "et que devient le code soumis ?), argument_requis (que se "
                        "passe-t-il si un argument argparse est required=True ?), "
                        "quota_soumissions (quel est le quota de développement RESTANT "
                        "cette session ? — consultable SANS soumettre), "
                        "plafond_executions (combien d'exécutions un contrat peut-il "
                        "déclencher par soumission, et comment sont-elles comptées ?). "
                        "Quand cette réponse tranche un désaccord, citez-la exactement "
                        "dans votre contribution."),
        "parameters": {"type": "object", "properties": {
            "question": {"type": "string", "enum": [
                "execution_principale_arguments", "transmission_parametres",
                "ou_sont_les_scripts", "argument_requis", "quota_soumissions",
                "plafond_executions", "schema_contrat"],
                "description": "La question factuelle exacte à trancher."},
        }, "required": ["question"]}}},
    {"type": "function", "function": {
        "name": "demander_experience",
        "description": ("Exécute un script d'expérience DÉJÀ RELU (dans banc/) avec de "
                        "nouveaux paramètres déclarés, dans un bac à sable isolé (réseau "
                        "coupé, ressources bornées, aucun secret accessible). N'exécute "
                        "jamais de code nouveau — pour ça, utilise soumettre_developpement. "
                        "Les paramètres sont vérifiés contre la signature réelle du script "
                        "(utilisez decrire_experience d'abord pour la connaître) : un "
                        "paramètre inventé est refusé avant toute exécution."),
        "parameters": {"type": "object", "properties": {
            "script": {"type": "string", "description": "Nom du script dans banc/ (ex. « plasticite.py »), jamais un chemin."},
            "parametres": {"type": "object", "description": "Paramètres déclarés pour cet essai (clé/valeur)."},
            "hypothese_id": {"type": "integer", "description": "Identifiant de l'hypothèse du registre à laquelle cet essai se rattache."},
            "cle_etat": {"type": "string", "description": "Optionnel — pour un REDÉMARRAGE DE PROCESSUS RÉEL entre deux soumissions (jamais subprocess, interdit) : donnez la MÊME cle_etat + le MÊME hypothese_id à deux appels séparés (ex. phase A puis phase B). Chaque exécution reçoit alors un sous-dossier littéral `etat/` dans son dossier de travail, qui survit entre les deux appels, chacun un processus OS distinct — y écrire/lire avec un chemin littéral ('etat/checkpoint.npz'). Aucun argparse requis. Lettres/chiffres/tiret/underscore, 60 caractères max."},
            "rattachement_hors_cycle": {"type": "boolean", "description": "À mettre à true SEULEMENT pour rattacher volontairement l'essai à une hypothèse DÉJÀ tranchée (confirmee/refutee/retractee) d'un AUTRE cycle (réplication) — sinon refusé sans rien consommer, car l'expérience serait invisible de l'inventaire du cycle courant et ne compterait au gate que pour cette ancienne hypothèse."},
            "contrat": {"type": "object", "description": "Contrat expérimental en 10 points (optionnel mais fortement recommandé) : phenomene, variables_manipulees [{nom, valeurs[≥2]}], variables_controlees, phases [{nom, poids_concernes?}], temoins [{nom, parametre, valeur}], metriques [{nom, moment, definition}], predictions_falsifiables, criteres_validite, criteres_soutien, criteres_refutation, criteres_ouverte — les quatre criteres_* sont des LISTES de chaînes (une par critère, entre crochets), jamais une chaîne unique. EXEMPLE pour poids_concernes : phases: [{nom: \"phase1\", poids_concernes: [\"W\", \"b\"]}] — une LISTE de noms de variables Python, JAMAIS une phrase (« tous les poids », « W1,b1,W2,b2 » sont refusés). Sans contrat, l'exécution est enregistrée EXECUTED_UNVALIDATED : elle ne peut étayer AUCUNE conclusion. Plafond : 1 exécution principale + 1 par témoin + 1 par valeur contrastée, doublons retirés, au plus 10 — au-delà, le contrat est refusé avant toute exécution."},
            "justification": {"type": "string", "description": "Pourquoi cet essai, par rapport à quelle hypothèse."},
        }, "required": ["script", "hypothese_id", "justification"]}}},
    {"type": "function", "function": {
        "name": "soumettre_developpement",
        "description": ("Demande à l'agent de développement actif (config.yaml: dev_agent) "
                        "d'écrire du code NOUVEAU — une nouvelle architecture, une nouvelle "
                        "expérience. Le code produit passe par un contrôle mécanique "
                        "déterministe puis le même bac à sable que demander_experience "
                        "avant de tourner — jamais une exécution directe du résultat du "
                        "dev-agent. IMPORTANT : l'exécution a lieu UNE SEULE FOIS, dans cet "
                        "appel — le résultat est entièrement dans la réponse. Le script "
                        "généré n'est PAS ajouté à banc/ et ne sera jamais accessible via "
                        "decrire_experience ou demander_experience ensuite ; ne tentez pas de "
                        "l'y rechercher, et ne resoumettez pas le même code sans raison "
                        "nouvelle si un appel précédent a déjà réussi. QUOTA MÉCANIQUE : un "
                        "nombre limité de soumissions par session (config "
                        "forum.max_soumissions_developpement, 3 par défaut — le nombre RÉEL "
                        "de cette session est affiché dans chaque réponse et consultable "
                        "sans soumettre via verifier_fait_interface(quota_soumissions)), "
                        "COMPTÉES par le système — chaque appel qui atteint l'agent de "
                        "développement consomme 1 soumission (même rejeté par le contrôle "
                        "statique) ; un contrat invalide ne consomme rien. PLAFOND "
                        "D'EXÉCUTIONS : le plan d'un contrat compte 1 exécution principale "
                        "+ 1 par témoin (parametre+valeur) + 1 par valeur contrastée, "
                        "doublons retirés — au plus 10 ; un contrat qui dépasse est refusé "
                        "AVANT développement, sans rien consommer "
                        "(verifier_fait_interface(plafond_executions)). Une reprise "
                        "déclarée comme correction technique (champ correction) exige "
                        "cause/correction/trace documentés et est plafonnée à 2."),
        "parameters": {"type": "object", "properties": {
            "instructions": {"type": "string", "description": "Ce que le code doit faire, précisément. JAMAIS vide : si un contrat est fourni, les instructions peuvent le résumer (le contrat sert alors de secours), mais une chaîne vide fait refuser la soumission. Y inclure : utiliser argparse pour chaque variable manipulée/témoin (--<nom>), importer _labo et attester phases/métriques/graines (ex. _labo.phase('phase1')), écrire les métriques dans metrics.json. IMPORTANT : l'exécution principale est lancée SANS argument — chaque --<nom> doit avoir un default, et le script doit boucler lui-même sur sa grille de valeurs (un required=True fait échouer l'exécution avant la première attestation). OBSERVER LE PROTOTYPE (09/12/2026) : quand un prototype permanent existe, le backend fournit `code_proto.py` (le code de la référence courante) — le banc peut faire `import code_proto` (interface canonique creer/apprendre/repondre/etat_vers/etat_depuis) ; importlib reste interdit ; une variable d'étude du module (ex. MEMOIRE_TEST_CAPACITE) se pose via os.environ AVANT l'import, dans le main."},
            "hypothese_id": {"type": "integer", "description": "Identifiant de l'hypothèse du registre concernée."},
            "cle_etat": {"type": "string", "description": "Optionnel — pour un REDÉMARRAGE DE PROCESSUS RÉEL entre deux soumissions (jamais subprocess, interdit) : donnez la MÊME cle_etat + le MÊME hypothese_id à deux appels séparés (ex. phase A puis phase B). Chaque exécution reçoit alors un sous-dossier littéral `etat/` dans son dossier de travail, qui survit entre les deux appels, chacun un processus OS distinct — la consigne exacte est rappelée dans les instructions transmises au dev-agent. Lettres/chiffres/tiret/underscore, 60 caractères max."},
            "rattachement_hors_cycle": {"type": "boolean", "description": "À mettre à true SEULEMENT pour rattacher volontairement l'expérience à une hypothèse DÉJÀ tranchée (confirmee/refutee/retractee) d'un AUTRE cycle (réplication) — sinon refusé sans rien consommer, car l'expérience serait invisible de l'inventaire du cycle courant et ne compterait au gate que pour cette ancienne hypothèse."},
            "contrat": {"type": "object", "description": "Contrat expérimental en 10 points (optionnel mais fortement recommandé, À REMPLIR AVANT le développement) : phenomene, variables_manipulees [{nom, valeurs[≥2]}], variables_controlees, phases [{nom, poids_concernes?}], temoins [{nom, parametre, valeur}], metriques [{nom, moment}], predictions_falsifiables, criteres_validite, criteres_soutien, criteres_refutation, criteres_ouverte — les quatre criteres_* sont des LISTES de chaînes (une par critère, entre crochets), jamais une chaîne unique. EXEMPLE pour poids_concernes : phases: [{nom: \"phase1\", poids_concernes: [\"W\", \"b\"]}] — une LISTE de noms de variables Python, JAMAIS une phrase (« tous les poids », « W1,b1,W2,b2 » sont refusés). Après exécution, le code est vérifié mécaniquement contre ce contrat (phases attestées, poids réellement modifiés, paramètres lus, témoins exécutés, moments des métriques) : EXPERIMENT_VALID ou EXPERIMENT_INVALID. Sans contrat, l'exécution est enregistrée EXECUTED_UNVALIDATED et ne peut étayer AUCUNE conclusion scientifique."},
            "correction": {"type": "object", "description": "À fournir UNIQUEMENT si cette soumission est une reprise technique d'une soumission précédente de la même session (mission : au plus 2 corrections techniques) : cause (ce qui a échoué), correction (ce qui change), trace (comment vérifier que c'est corrigé). Chaque champ doit être non vide, sinon la soumission est refusée sans rien consommer."},
            "contexte": {"type": "string", "description": "Le MATÉRIAU que TU as et que l'agent de développement n'a PAS — il démarre à froid à chaque soumission, sans la mémoire des bancs ni des règles du laboratoire (vécu en 323 : le dev-agent a produit L2-SP/Fisher au lieu de rejeu/SI parce que rien ne le raccrochait au fil). Assemble ici, avant de soumettre : la description du banc visé (via decrire_experience), les R-règles applicables (resume_enseignements), les conventions de nommage des métriques, et un extrait de code VALID de référence si tu en as un. Plafond 8000 caractères — le texte est transmis tel quel au dev-agent."},
            "justification": {"type": "string", "description": "Pourquoi ce développement est nécessaire."},
        }, "required": ["instructions", "hypothese_id", "justification"]}}},
    {"type": "function", "function": {
        "name": "proposer_hypothese",
        "description": ("Enregistre une NOUVELLE hypothèse scientifique dans le registre, "
                        "au nom du forum lui-même (pas de l'opérateur) — c'est la seule façon "
                        "pour une session d'ajouter une hypothèse que demander_experience et "
                        "soumettre_developpement peuvent ensuite référencer par hypothese_id. "
                        "Renvoie l'identifiant créé. Formulez une hypothèse testable et "
                        "falsifiable, pas une question ouverte ni un simple sujet."),
        "parameters": {"type": "object", "properties": {
            "enonce": {"type": "string", "description": "L'hypothèse elle-même, formulée de façon testable et falsifiable."},
            "justification": {"type": "string", "description": "Pourquoi cette hypothèse, par rapport à la mission/au programme en cours."},
        }, "required": ["enonce", "justification"]}}},
    {"type": "function", "function": {
        "name": "proposer_enseignement",
        "description": ("Enregistre durablement un enseignement méthodologique (pas un résultat "
                        "scientifique) : une erreur technique rencontrée, une erreur scientifique "
                        "identifiée, une méthode qui a marché ou échoué, un contrôle qui a évité "
                        "une fausse conclusion, ou une amélioration de procédure possible. Cet "
                        "enseignement sera relu par les agents des PROCHAINES sessions — formulez-le "
                        "pour que quelqu'un sans le contexte de ce tour puisse l'appliquer."),
        "parameters": {"type": "object", "properties": {
            "categorie": {"type": "string", "enum": ["erreur_technique", "erreur_scientifique",
                         "methode_efficace", "methode_inefficace", "controle_utile",
                         "amelioration_procedure"],
                         "description": "Type d'enseignement."},
            "enonce": {"type": "string", "description": "L'enseignement lui-même, formulé pour être applicable sans le contexte de ce tour."},
            "provenance": {"type": "string", "description": "D'où vient cet enseignement (ex. 'hypothèse 27, tour 4') — pour pouvoir le vérifier plus tard."},
            "circonstances": {"type": "string", "description": "Dans quelles circonstances cet enseignement s'applique (optionnel)."},
        }, "required": ["categorie", "enonce", "provenance"]}}},
    {"type": "function", "function": {
        "name": "mettre_a_jour_synthese",
        "description": ("Met à jour UN des deux documents de synthèse VIVANTS du "
                        "laboratoire (SYNTHESE-TECHNIQUE.md ou "
                        "SYNTHESE-BANALISEE.md) — le dossier de synthèse que le "
                        "labo tient à jour mission après mission. Le contenu "
                        "complet remplace l'ancien ; la structure est validée "
                        "mécaniquement avant écriture. À appeler en fin de "
                        "session quand de nouveaux acquis sont établis. FORMAT "
                        "OBLIGATOIRE du document technique : UN CHAPITRE PAR "
                        "STRUCTURE TESTÉE (titres « ## Chapitre N — <nom> », au "
                        "moins les quatre connues : tanh 6→2 avec mémoire KV "
                        "fusionnée, linéaires des pilotes B/C, LIF 64, bancs "
                        "historiques recherche-ia) ; chaque chapitre décrit "
                        "« Structure et fonctionnement » puis « Propriétés "
                        "testées et résultats » (une propriété par ligne avec "
                        "son résultat : VALIDÉ / RÉFUTÉ / NON CONCLUANT / NON "
                        "TESTÉ / INVALIDE_METHODOLOGIQUEMENT)."),
        "parameters": {"type": "object", "properties": {
            "type": {"type": "string", "enum": ["technique", "banalisee"],
                     "description": "Quel document mettre à jour."},
            "contenu": {"type": "string",
                        "description": "Le contenu markdown COMPLET du document (il remplace l'ancien)."},
        }, "required": ["type", "contenu"]}}},
    {"type": "function", "function": {
        "name": "mettre_a_jour_programme",
        "description": ("Met à jour la GRILLE D'AVANCEMENT du programme "
                        "(serie/programme-avancement.yaml) — c'est le labo qui "
                        "détermine SA progression, l'opérateur ne l'édite "
                        "plus. Cette grille alimente la section « Avancement "
                        "du programme » des rapports. FORMAT : YAML avec clé "
                        "« phase » (une phrase) et « axes » (1 à 12) ; chaque "
                        "axe = nom, statut (clos | en_cours | ouvert), verdict "
                        "(une phrase : quel verdict est ENREGISTRÉ — registre "
                        "ou rapport archivé — et c'est tout : « clos » signifie "
                        "verdict enregistré, pas question résolue ; un résultat "
                        "négatif propre ferme un axe aussi bien qu'un positif), "
                        "et optionnellement « sous_axes » (1 à 12, même "
                        "structure) quand l'axe progresse par étapes. Le "
                        "pourcentage du rapport est calculé à poids ÉGAL par "
                        "axe, les sous-axes comptant au prorata de ceux qui "
                        "sont clos. À mettre à jour en fin de session quand un "
                        "verdict a été enregistré."),
        "parameters": {"type": "object", "properties": {
            "contenu": {"type": "string",
                        "description": "Le contenu YAML COMPLET de la grille (il remplace l'ancien)."},
        }, "required": ["contenu"]}}},
    {"type": "function", "function": {
        "name": "corriger_banc",
        "description": ("Corrige un fichier de banc/ (remplacement COMPLET du "
                        "contenu, validé mécaniquement : nom simple sans "
                        "chemin, Python syntaxiquement valide, import _labo "
                        "exigé, 200-50000 caractères ; la version précédente "
                        "est archivée automatiquement). C'est le moyen pour le "
                        "labo de corriger LUI-MÊME les défauts d'interface "
                        "qu'il détecte (noms de poids, clés, attestations) au "
                        "lieu d'attendre l'opérateur. Relire ensuite avec "
                        "decrire_experience avant toute exécution. Ne corriger "
                        "que les bancs de l'étape en cours ; les bancs "
                        "certifiés de l'étape 1 (ex. protection_kv_durci) ne "
                        "se corrigent pas sans décision enregistrée."),
        "parameters": {"type": "object", "properties": {
            "fichier": {"type": "string",
                        "description": "Nom simple du fichier sous banc/ (ex. banc_trois_bras.py)."},
            "contenu": {"type": "string",
                        "description": "Le contenu Python COMPLET du fichier corrigé (il remplace l'ancien)."},
        }, "required": ["fichier", "contenu"]}}},
    {"type": "function", "function": {
        "name": "signaler_impasse",
        "description": ("Signale une IMPASSE au laboratoire : incohérence entre "
                        "le prompt de rôle et la mission, exigence impossible, "
                        "blocage technique qui empêche de progresser. L'impasse "
                        "devient un incident STRUCTURÉ du rapport (visible de "
                        "l'opérateur et des sessions suivantes) et un événement. "
                        "Si elle bloque toute progression, terminer la "
                        "contribution finale par « DECISION ARRET : <motif> » "
                        "pour suspendre la chaîne."),
        "parameters": {"type": "object", "properties": {
            "nature": {"type": "string",
                       "enum": ["incoherence_prompt", "incoherence_mission",
                                "exigence_impossible", "impasse_technique", "autre"],
                       "description": "Nature de l'impasse."},
            "detail": {"type": "string",
                       "description": "Ce qui bloque, les textes en conflit (au moins 20 caractères), et ce qui débloquerait."},
        }, "required": ["nature", "detail"]}}},
    {"type": "function", "function": {
        "name": "signaler_soupcon_gate",
        "description": ("Signale un SOUPÇON d'erreur sur un composant du gate final "
                        "(ex. claims_experimentales, final_format, "
                        "active_question_alignment). Le système REJOUE le calcul "
                        "mécanique sur ton extrait et répond : rejeu confirmé (l'extrait "
                        "déclenche bien le composant), non reproduit (soupçon de faux "
                        "positif PLAUSIBLE), ou non rejouable (vérification humaine "
                        "requise). Le verdict du gate n'est PAS modifié automatiquement "
                        "(fail closed) : le soupçon est consigné pour l'opérateur. Si le "
                        "défaut bloque la mission, terminer par « DECISION ARRET : "
                        "<motif> » pour suspendre la chaîne."),
        "parameters": {"type": "object", "properties": {
            "composant": {"type": "string",
                          "description": "Nom du composant du gate mis en cause (ex. claims_experimentales)."},
            "extrait": {"type": "string",
                        "description": "Le texte EXACT que tu estimes mal jugé, recopié tel quel (au moins 40 caractères)."},
            "raison": {"type": "string",
                       "description": "Pourquoi tu soupçonnes une erreur (au moins 20 caractères)."},
        }, "required": ["composant", "extrait", "raison"]}}},
    {"type": "function", "function": {
        "name": "examiner_observation",
        "description": ("Tranche une OBSERVATION EXTERNE en attente (déposée par "
                        "l'opérateur ou un reviewer dans pieces-labo/OBSERVATIONS-"
                        "EXTERNES.md). Les observations sont à EXAMINER, jamais à "
                        "appliquer d'office : verdict integree (adoptée), refutee "
                        "(écartée avec preuve — légitime), ou partielle, TOUJOURS "
                        "avec justification écrite. Le verdict est tracé horodaté "
                        "dans le fichier et visible au rapport ; une observation ne "
                        "change le cap qu'à travers ce verdict."),
        "parameters": {"type": "object", "properties": {
            "id": {"type": "string",
                   "description": "Identifiant de l'observation (ex. « O1 »)."},
            "verdict": {"type": "string", "enum": ["integree", "refutee", "partielle"],
                        "description": "Le verdict motivé."},
            "justification": {"type": "string",
                              "description": "Pourquoi ce verdict, avec la preuve ou l'argument (au moins 20 caractères)."},
        }, "required": ["id", "verdict", "justification"]}}},
    {"type": "function", "function": {
        "name": "calculer",
        "description": ("Exécute un CALCUL python (numpy) — SANS consommer le "
                        "quota de développement : ce n'est pas une expérience, "
                        "rien n'entre au registre. DEUX usages : (1) sur un "
                        "metrics.json archivé (experience_id ou dossier) ; "
                        "(2) en CALCULETTE PURE, sans aucune source — tu écris "
                        "tes nombres dans le code. N'additionne JAMAIS une "
                        "colonne de fiche ou d'archive à la main : passe-la ici "
                        "(une somme fausse de 10 a déjà produit un verdict "
                        "erroné). Le "
                        "code reçoit DONNEES (le metrics.json chargé, vide en "
                        "calculette pure), lignes(), "
                        "colonne(nom) et ic_bootstrap(valeurs) pré-définis — "
                        "utilise-les au lieu de réinventer le bootstrap. À "
                        "utiliser dès qu'un chiffre doit être vérifié (moyenne, "
                        "intervalle de confiance, écart par graine) au lieu d'en "
                        "débattre. Plafonds : code 4000 car., sortie 3000 car., "
                        "60 s. Rien n'est enregistré : les chiffres rendus sont "
                        "citables comme calculs, pas comme résultats d'expérience."),
        "parameters": {"type": "object", "properties": {
            "code": {"type": "string", "description": "Le calcul python à exécuter (ex. print(np.mean(colonne('old_mse_brut')), ic_bootstrap(colonne('old_mse_brut'))))."},
            "experience_id": {"type": "integer", "description": "Id de l'expérience du registre dont relire metrics.json (sinon dossier)."},
            "dossier": {"type": "string", "description": "Dossier relatif sous experiences_labo/ (alternative à experience_id)."},
        }, "required": ["code"]}}},
    {"type": "function", "function": {
        "name": "lire_archives",
        "description": ("Relit un DOCUMENT d'archive du laboratoire (pieces-labo/, "
                        "lecture seule) — rapports de clôture des pilotes B/C, décisions "
                        "enregistrées, analyses archivées. Sans argument : la liste des "
                        "archives disponibles. Ces documents sont des SOURCES CITABLES au "
                        "même titre que les artefacts d'expérience : c'est ainsi que les "
                        "axes dont le verdict vit hors du registre deviennent VÉRIFIABLES. "
                        "FENÊTRE DE LECTURE : les archives sont tronquées (decalage pour "
                        "poursuivre) — cite toujours la fenêtre lue avant de conclure ; "
                        "une conclusion qui dépend d'une partie non lue est "
                        "conditionnelle, jamais définitive."),
        "parameters": {"type": "object", "properties": {
            "fichier": {"type": "string", "description": "Nom du fichier sous pieces-labo/ (ex. « RESULTATS-ESTIMATION-20261121.md »). Omettre pour la liste."},
            "decalage": {"type": "integer", "description": "Relire à partir de ce caractère (les archives sont tronquées à 30000 — les lignes DECISION sont souvent loin dans les rapports)."},
        }, "required": []}}},
    {"type": "function", "function": {
        "name": "resoudre_inference",
        "description": ("Clôt une inférence du débat en déclarant son état et sa "
                        "raison : `verifiee` (preuves à l'appui), `refutee` (une "
                        "preuve contradictoire est exigée), `retiree` (son auteur "
                        "la retire), `remplacee` (une autre inférence la remplace, "
                        "identifiant exigé). Une inférence résolue ne bloque plus "
                        "le gate final MAIS reste au rapport avec son état et sa "
                        "raison : c'est le moyen de ne pas laisser une erreur déjà "
                        "corrigée bloquer la session, sans pouvoir faire taire une "
                        "objection décisive (raison obligatoire, preuve exigée). "
                        "Appeler sans inference_id liste les inférences ouvertes."),
        "parameters": {"type": "object", "properties": {
            "inference_id": {"type": "string", "description": "Identifiant de l'inférence (ex. « inf-3-Concepteur-1 »)."},
            "etat": {"type": "string", "enum": ["verifiee", "refutee", "retiree", "remplacee", "ouverte"],
                     "description": "État demandé. « ouverte » ROUVRE une inférence déjà résolue (contestation) : raison et preuve obligatoires, la résolution d'origine est conservée dans l'historique."},
            "perimetre": {"type": "string", "description": "OBLIGATOIRE pour verifiee/refutee : le périmètre de la preuve — expérience (id ou dossier), condition/témoin, population d'exemples (anciens/nouveaux), mesure (métrique et moment). La correspondance entre ce périmètre et l'énoncé de l'inférence est un jugement scientifique : vérifiez que vous citez la BONNE condition."},
            "niveau_preuve": {"type": "string", "enum": ["agrege", "exemples"],
                              "description": "Niveau de la preuve : « agrege » (moyennes/MSE agrégées) ou « exemples » (valeurs par exemple ou par graine). ATTENTION : une égalité de MSE agrégées ne suffit pas à établir ni à réfuter une identité des prédictions — une inférence d'identité exige « exemples »."},
            "raison": {"type": "string", "description": "Pourquoi cette résolution — obligatoire, non vide, vérifiable."},
            "preuves": {"type": "array", "items": {"type": "string"},
                        "description": "Preuves qui soutiennent l'inférence (retours d'outil exacts, chemins de fichiers, identifiants d'expérience)."},
            "preuves_contraires": {"type": "array", "items": {"type": "string"},
                                   "description": "Preuves qui la contredisent — obligatoire pour l'état « refutee »."},
            "remplace_par": {"type": "string", "description": "Identifiant de l'inférence qui remplace celle-ci — obligatoire pour l'état « remplacee »."},
        }, "required": ["inference_id", "etat", "raison"]}}},
    {"type": "function", "function": {
        "name": "inventaire_experiences",
        "description": ("Liste À JOUR toutes les expériences du registre avec leur "
                        "PROTOCOLE RÉEL lu dans les artefacts : statut de validité, "
                        "hypothèse, nombre d'enregistrements, grille des valeurs "
                        "contrastées, nombre de graines, témoins exécutés, métriques, "
                        "chemin du code et des résultats. À APPELER EN PREMIER avant "
                        "toute conclusion scientifique : c'est le seul moyen de savoir "
                        "quelles expériences existent (lire_resultats exige un "
                        "identifiant connu d'avance, decrire_experience ne liste que "
                        "les scripts de banc/). Deux expériences peuvent partager le "
                        "même contrat et avoir des protocoles très inégaux — la grille "
                        "et le nombre de graines les départagent. Les expériences non "
                        "valides sont listées avec leur motif : elles ne peuvent étayer "
                        "aucun résultat, seules les EXPERIMENT_VALID le peuvent."),
        "parameters": {"type": "object", "properties": {
            "cycle": {"type": "integer", "description": "Cycle des hypothèses à inventorier (défaut : le cycle courant de la session)."},
            "tous_les_cycles": {"type": "boolean", "description": "true pour inventorier toutes les expériences du registre, tous cycles confondus."},
            "limite": {"type": "integer", "description": "Nombre maximum d'expériences listées (défaut 30, de la plus récente à la plus ancienne)."},
        }, "required": []}}},
    {"type": "function", "function": {
        "name": "lire_resultats",
        "description": ("Relit les métriques ARCHIVÉES d'une expérience déjà exécutée "
                        "(metrics.json du dossier de run) et renvoie un tableau agrégé "
                        "par condition (moyennes sur les graines, par combinaison des "
                        "facteurs — ex. témoin × a) avec la validité enregistrée au "
                        "registre. Lecture seule, chiffres CITABLES tels quels (I1). À "
                        "utiliser AVANT toute conclusion chiffrée : le retour de "
                        "soumettre_developpement ne montre qu'un extrait — les données "
                        "complètes se relisent ici. Fournir experience_id (le plus sûr) "
                        "ou le dossier experiences_labo/dev-... renvoyé par la "
                        "soumission. FENÊTRE DE LECTURE : si la réponse signale une "
                        "troncature (« N lignes affichées sur M »), cite la fenêtre "
                        "lue avant de conclure ; une conclusion qui dépend d'une "
                        "partie non lue est conditionnelle, jamais définitive."),
        "parameters": {"type": "object", "properties": {
            "experience_id": {"type": "integer", "description": "Identifiant de l'expérience au registre."},
            "dossier": {"type": "string", "description": "Dossier de résultat sous experiences_labo/ (relatif, ex. experiences_labo/dev-20261120-081038)."},
            "voir_code": {"type": "boolean", "description": "Renvoie aussi le CODE EXÉCUTÉ du run (_candidat.py) au lieu du tableau de métriques — pour vérifier une propriété du code (table mémoire, argument lu, moment d'une mesure) sur le fichier réellement exécuté, jamais sur un script de banc/."},
            "par_graine": {"type": "boolean", "description": "Renvoie le détail PAR GRAINE (une ligne par enregistrement, sans moyennes) au lieu du tableau agrégé — pour vérifier l'appariement des graines et la variabilité."},
            "temoins": {"type": "array", "items": {"type": "string"}, "description": "Filtre PAR GRAINE : ne garder que ces témoins (ex. [\"vraie\", \"sans_memoire\"]). À utiliser avec par_graine=true quand la sortie est tronquée — les témoins absents du tronçon affiché existent peut-être dans l'artefact complet."},
            "valeurs_a": {"type": "array", "items": {"type": "number"}, "description": "Filtre PAR GRAINE : ne garder que ces valeurs de a (ex. [0.0, 0.5])."},
            "metriques": {"type": "array", "items": {"type": "string"}, "description": "Filtre par NOM de métrique : n'afficher que ces colonnes, dans cet ordre (ex. [\"weight_delta\", \"new_mse_no_fusion\"]) — utile quand les métriques critiques sont hors des 5 premières colonnes (l'outil signale « N autre(s) métrique(s) »)."},
            "series": {"type": "string", "description": "Nom d'une SÉRIE archivée à relire (_labo_series.jsonl du run, ex. \"predictions\") — renvoie les entrées valeurs+cibles de cette série au lieu du tableau de métriques. Seule façon de vérifier l'IDENTITÉ des prédictions par exemple : une MSE agrégée ne suffit jamais (I5)."},
        }, "required": []}}},
    # Thème « audit » (27/11/2026) : le forum audite son propre code et son
    # propre usage — 4 outils, lecture seule + vérification mécanique
    # uniquement, actifs seulement si forum.audit_code: true (cf.
    # OPTIONNELS dans boucle_outils, jamais sur les autres thèmes).
    {"type": "function", "function": {
        "name": "decrire_harnais",
        "description": ("Donne la vérité VÉRIFIÉE sur un fichier du CODE DU HARNAIS "
                        "(forum.py, model_canonique.py, serie/enchainer_serie.py…) — ou, "
                        "sans argument, la liste des fichiers disponibles : objectif, "
                        "fonctions clés avec leur signature réelle (extraite du code, "
                        "jamais une supposition), limitations/pièges déjà trouvés. À "
                        "CONSULTER AVANT lire_code_harnais ou verifier_diagnostic — ne "
                        "jamais deviner le rôle d'une fonction depuis son nom."),
        "parameters": {"type": "object", "properties": {
            "fichier": {"type": "string", "description": "Nom exact du fichier (ex. « model_canonique.py » ou « serie/enchainer_serie.py »). Omettre pour la liste des fichiers disponibles."},
            "theme_cible": {"type": "string", "description": "Thème où lire ce fichier, requis UNIQUEMENT pour les fichiers spécifiques à un thème (ex. serie/enchainer_serie.py existe seulement sous labo-autonome)."},
        }, "required": []}}},
    {"type": "function", "function": {
        "name": "lire_code_harnais",
        "description": ("Lecture SEULE d'un extrait d'un fichier du harnais, numéroté par "
                        "ligne — allowlist fermée (les fichiers listés par decrire_harnais "
                        "UNIQUEMENT, jamais un chemin arbitraire, jamais .env ni aucun "
                        "secret). Toute hypothèse de bug doit citer une ligne RÉELLEMENT "
                        "lue ici, jamais une supposition."),
        "parameters": {"type": "object", "properties": {
            "fichier": {"type": "string", "description": "Nom exact du fichier (cf. decrire_harnais)."},
            "theme_cible": {"type": "string", "description": "Thème cible (requis pour les fichiers spécifiques à un thème)."},
            "debut": {"type": "integer", "description": "Première ligne à lire (1 par défaut)."},
            "fin": {"type": "integer", "description": "Dernière ligne à lire (fin du fichier par défaut, plafonné à 400 lignes par appel)."},
        }, "required": ["fichier"]}}},
    {"type": "function", "function": {
        "name": "lire_journal",
        "description": ("Lecture SEULE d'un journal opérationnel d'un thème cible "
                        "(appels_api*.jsonl, evenements_*.jsonl, rapports/rapport_*.md) — "
                        "pour vérifier un symptôme (coût, erreur, troncature) contre les "
                        "données réelles plutôt que contre un souvenir. Jamais .env ni "
                        "aucun secret (hors du motif autorisé par construction)."),
        "parameters": {"type": "object", "properties": {
            "theme_cible": {"type": "string", "description": "Nom du thème dont on lit le journal (ex. « labo-autonome »)."},
            "fichier": {"type": "string", "description": "Nom du journal (ex. « appels_api.jsonl », « evenements_20261126-172328.jsonl », « rapports/rapport_076_2026-11-27T10-34-53.md »)."},
            "filtre": {"type": "string", "description": "Sous-chaîne : ne garder que les lignes qui la contiennent (recommandé — le fichier entier peut être tronqué sans ça)."},
        }, "required": ["theme_cible", "fichier"]}}},
    {"type": "function", "function": {
        "name": "verifier_diagnostic",
        "description": ("LA vérification mécanique d'un diagnostic de code — menu FERMÉ à "
                        "4 actions, jamais d'exécution de code arbitraire ni d'écriture "
                        "sur le harnais lui-même : (1) py_compile — vérifie la syntaxe d'un "
                        "fichier allowlisté ; (2) lancer_tests — exécute la suite de tests "
                        "existante (optionnellement filtrée par motif) ; (3) "
                        "rejouer_fonction — importe un fichier allowlisté (ou une "
                        "proposition de correctif via `proposition`) et appelle une "
                        "fonction nommée avec des arguments JSON simples, renvoie le "
                        "résultat RÉEL ou l'exception RÉELLE ; (4) proposer_correctif — "
                        "UNE FOIS un diagnostic confirmé par rejouer_fonction, rédige un "
                        "correctif (remplacement de chaîne exacte) et le vérifie par "
                        "py_compile avant de l'écrire dans VOTRE PROPRE dossier de "
                        "propositions — jamais sur le fichier réel. AUCUNE affirmation de "
                        "bug OU de correctif ne doit être présentée comme établie sans un "
                        "appel réussi ici qui le confirme — une lecture seule n'est jamais "
                        "une preuve. Un correctif proposé n'est JAMAIS appliqué : il "
                        "attend une relecture humaine."),
        "parameters": {"type": "object", "properties": {
            "description": {"type": "string", "description": "Ce que cette vérification cherche à confirmer ou infirmer, en une phrase."},
            "action": {"type": "string", "enum": ["py_compile", "lancer_tests", "rejouer_fonction", "proposer_correctif"], "description": "L'action à exécuter."},
            "fichier": {"type": "string", "description": "Fichier ciblé (requis pour py_compile, rejouer_fonction et proposer_correctif, cf. decrire_harnais)."},
            "theme_cible": {"type": "string", "description": "Thème cible (requis pour les fichiers spécifiques à un thème)."},
            "motif": {"type": "string", "description": "Pour lancer_tests : filtre le nom des tests exécutés (optionnel)."},
            "fonction": {"type": "string", "description": "Pour rejouer_fonction : nom exact de la fonction à appeler dans le fichier."},
            "args": {"type": "array", "description": "Pour rejouer_fonction : arguments positionnels JSON simples (chaînes, nombres, listes, objets) à passer à la fonction."},
            "proposition": {"type": "string", "description": "Pour rejouer_fonction UNIQUEMENT : nom du fichier .py renvoyé par un proposer_correctif précédent — importe CETTE version patchée au lieu du fichier réel, pour vérifier que le correctif résout le symptôme (pas seulement qu'il compile). Incompatible avec fichier/theme_cible."},
            "ancienne_chaine": {"type": "string", "description": "Pour proposer_correctif : chaîne EXACTE à remplacer (≥20 caractères, doit apparaître EXACTEMENT une fois dans le fichier réel — relisez-la via lire_code_harnais avant d'appeler, jamais de mémoire)."},
            "nouvelle_chaine": {"type": "string", "description": "Pour proposer_correctif : chaîne de remplacement exacte (doit différer de ancienne_chaine)."},
        }, "required": ["description", "action"]}}},
    {"type": "function", "function": {
        "name": "lire_prototype",
        "description": ("Lecture SEULE d'un prototype permanent (réorientation A/B) : "
                        "documentation, registre des versions append-only, résultats de la "
                        "référence courante, protocole d'évaluation versionné. Sans "
                        "argument : la liste des prototypes. À lire AVANT toute candidature "
                        "ou conclusion sur le prototype — les performances citées ici sont "
                        "des MESURES du runner, jamais des déclarations d'agents."),
        "parameters": {"type": "object", "properties": {
            "nom": {"type": "string", "description": "Nom du prototype (ex. « memoire-test »). Omettre pour la liste."},
        }, "required": []}}},
    {"type": "function", "function": {
        "name": "soumettre_candidature",
        "description": ("Soumet une VERSION CANDIDATE d'un prototype permanent : l'agent de "
                        "développement reçoit le code de la RÉFÉRENCE courante, la "
                        "documentation et le protocole, et produit une version modifiée. "
                        "Le backend exécute la candidate sur le protocole d'évaluation "
                        "(courbe d'apprentissage réelle), calcule la comparaison mécanique "
                        "avec la référence (mêmes tâches, mêmes graines), et enregistre la "
                        "version en append-only. Une exécution réussie NE constitue PAS une "
                        "amélioration : la candidate est conservée avec son statut "
                        "(executee/evaluee), jamais promue automatiquement. QUOTA : le même "
                        "compteur que soumettre_developpement (max_soumissions_developpement). "
                        "Le code doit conserver l'interface canonique du prototype "
                        "(creer/apprendre/repondre/etat_vers/etat_depuis) — voir "
                        "lire_prototype pour la documentation exacte."),
        "parameters": {"type": "object", "properties": {
            "nom": {"type": "string", "description": "Nom du prototype à améliorer."},
            "instructions": {"type": "string", "description": "La modification demandée au code du prototype, précisément (jamais vide)."},
            "justification": {"type": "string", "description": "Pourquoi cette modification, au regard de la compétence fonctionnelle visée."},
        }, "required": ["nom", "instructions", "justification"]}}},
    {"type": "function", "function": {
        "name": "promouvoir_version",
        "description": ("Demande la promotion d'une version EVALUEE comme nouvelle "
                        "référence du prototype. RÈGLE MÉCANIQUE (jamais déclarative) : "
                        "au moins une métrique du protocole améliorée d'au moins son seuil "
                        "ET aucune métrique dégradée au-delà de son seuil — une version "
                        "régressive est refusée par le système, quel que soit le motif. La "
                        "promotion exige aussi un motif écrit, consigné en append-only."),
        "parameters": {"type": "object", "properties": {
            "nom": {"type": "string", "description": "Nom du prototype."},
            "version": {"type": "string", "description": "Version à promouvoir (ex. « v002 »)."},
            "motif": {"type": "string", "description": "Motif de la promotion (consigné, jamais vide)."},
        }, "required": ["nom", "version", "motif"]}}},
    {"type": "function", "function": {
        "name": "restaurer_version",
        "description": ("Restaure une version ANTÉRIEURE comme référence courante du "
                        "prototype (reprise possible demandée par Christophe). La version "
                        "déchue reste dans l'historique append-only avec la marque de son "
                        "remplacement. Motif écrit obligatoire."),
        "parameters": {"type": "object", "properties": {
            "nom": {"type": "string", "description": "Nom du prototype."},
            "version": {"type": "string", "description": "Version à restaurer (ex. « v001 »)."},
            "motif": {"type": "string", "description": "Motif de la restauration (consigné, jamais vide)."},
        }, "required": ["nom", "version", "motif"]}}},
    {"type": "function", "function": {
        "name": "consulter_patrimoine",
        "description": ("Consulte le PATRIMOINE SCIENTIFIQUE PARTAGÉ du laboratoire "
                        "(fiches de connaissances capitalisées par le thème Formation, "
                        "partagées entre TOUS les thèmes) : recherche par mots-clés "
                        "(requete=...) ou lecture d'une fiche entière (fiche=<id>). "
                        "Déterministe, zéro appel modèle. Avant de re-chercher un "
                        "mécanisme sur le web ou de le re-découvrir, consulter d'abord "
                        "le patrimoine."),
        "parameters": {"type": "object", "properties": {
            "requete": {"type": "string", "description": "Mots-clés (ex. « motivation intrinsèque », « consolidation »). Omettre pour lister les fiches."},
            "fiche": {"type": "string", "description": "Identifiant d'une fiche (ex. « f1723...-ab12cd ») pour la lire en entier."},
            "filtre": {"type": "string", "enum": ["sans_confiance", "sans_type", "toutes"], "description": "Optionnel (sans requete ni fiche) : liste compacte des fiches concernées — sans_confiance = pas de champ confiance ; sans_type = pas de champ type ; toutes = toutes. Paginé 60 par page (page=)."},
            "page": {"type": "integer", "description": "Pour filtre : numéro de page (défaut 0)."},
        }, "required": []}}},
    {"type": "function", "function": {
        "name": "soumettre_fiche",
        "description": ("Capitalise une connaissance ÉTUDIÉE dans le patrimoine "
                        "scientifique partagé : une fiche structurée (concept, "
                        "fonctionnement, conditions d'efficacité, limites, relations, "
                        "intérêt pour l'ambition, sources). VALIDATION MÉCANIQUE "
                        "fail-closed : au moins une source réellement LUE "
                        "(SOURCE_LUE/CLAIM_SUPPORTE — une URL qui répond n'est pas une "
                        "lecture) ; une fiche décrit ce qui a été compris, jamais un "
                        "copier-coller ; pas de doublon de titre. La fiche devient "
                        "consultable par tous les thèmes."),
        "parameters": {"type": "object", "properties": {
            "titre": {"type": "string", "description": "Titre court et précis (ex. « Motivation intrinsèque par progrès d'apprentissage »)."},
            "concept": {"type": "string", "description": "Le concept ou mécanisme, en une synthèse dense (20+ caractères)."},
            "fonctionnement": {"type": "string", "description": "Comment ça marche : le détail mécanique (40+ caractères)."},
            "conditions": {"type": "string", "description": "Conditions connues d'efficacité (ou « non établies »)."},
            "limites": {"type": "string", "description": "Limites connues et contradictions éventuelles."},
            "relations": {"type": "string", "description": "Relations avec d'autres connaissances (mécanismes, architectures, fonctions)."},
            "interet_ambition": {"type": "string", "description": "En quoi cette connaissance sert l'ambition (AMBITION.md) — une phrase."},
            "domaines": {"type": "array", "items": {"type": "string"}, "description": "Domaines de classement (ex. [\"motivation intrinsèque\", \"apprentissage continu\"])."},
            "sources": {"type": "array", "items": {"type": "object", "properties": {
                "url": {"type": "string"},
                "etat": {"type": "string", "enum": ["SOURCE_LUE", "CLAIM_SUPPORTE", "URL_OK", "DEPRECIEE"]},
                "note": {"type": "string"}}}, "description": "Sources de la fiche — au moins une SOURCE_LUE ou CLAIM_SUPPORTE."},
        }, "required": ["titre", "concept", "fonctionnement", "relations", "sources"]}}},
    {"type": "function", "function": {
        "name": "reviser_fiche",
        "description": ("Révise une fiche existante du patrimoine : modifier (corriger "
                        "ou compléter des champs, ajouter des sources), deprecier (fiche "
                        "erronée ou obsolète — reste consultable mais n'est plus une "
                        "connaissance active), rehabiliter (réexamen justifié), fusionner "
                        "(déprécie cette fiche au profit d'une fiche cible), confiance "
                        "(niveau : etabli | rapporte | hypothese | speculation). "
                        "Historique append-only avec justification obligatoire — "
                        "l'équivalent du « désapprendre pour mieux réapprendre » du "
                        "patrimoine."),
        "parameters": {"type": "object", "properties": {
            "fiche": {"type": "string", "description": "Identifiant de la fiche à réviser."},
            "action": {"type": "string", "enum": ["modifier", "deprecier", "rehabiliter", "fusionner", "confiance"]},
            "justification": {"type": "string", "description": "Pourquoi cette révision (consignée, ≥10 caractères)."},
            "champs": {"type": "object", "description": "Pour modifier : champs à corriger (titre, concept, fonctionnement, conditions, limites, relations, interet_ambition, domaines, type — type ∈ cartographie | synthese_domaine | synthese_comparative | fiche_concept | developpement_mathematique | description_algorithmique | resultats | reference | implementation)."},
            "sources_ajoutees": {"type": "array", "items": {"type": "object"}, "description": "Pour modifier : sources à ajouter, avec profondeur (mêmes règles que soumettre_fiche, y compris le champ profondeur). Une source dont l'URL est déjà citée par la fiche REMPLACE l'ancienne entrée (jamais de doublon) : rappeler avec la profondeur la plus avancée obtenue, pas besoin de répéter l'ancienne entrée partielle."},
            "niveau": {"type": "string", "enum": ["etabli", "rapporte", "discute", "hypothese", "interpretation_agent", "speculation"], "description": "Pour confiance."},
            "cible": {"type": "string", "description": "Pour fusionner : identifiant de la fiche qui absorbe celle-ci."},
            "remplacee_par": {"type": "string", "description": "Pour deprecier : identifiant de la fiche qui remplace celle-ci (optionnel)."},
        }, "required": ["fiche", "action", "justification"]}}},
    {"type": "function", "function": {
        "name": "lire_document",
        "description": ("Lit le TEXTE d'une URL (lecture seule) : récupère la page HTML ou le "
                        "PDF d'une source en ACCÈS LIBRE (arXiv, HAL, cours publiés, revues "
                        "ouvertes) et renvoie son texte extrait, tronqué à 20000 caractères par "
                        "appel. Sert à la lecture réelle des sources (profondeur integral/"
                        "verifie) — chercher_web ne rend que des extraits. Pour un document plus "
                        "long que la fenêtre renvoyée, rappeler avec offset=<valeur indiquée dans "
                        "la réponse précédente> pour lire la suite — la réponse dit explicitement "
                        "s'il reste du texte et quel offset utiliser. Ne collecte rien, n'installe "
                        "rien. Ne pas utiliser sur un accès restreint."),
        "parameters": {"type": "object", "properties": {
            "url": {"type": "string", "description": "URL http(s) du document (page HTML ou PDF)."},
            "max_caracteres": {"type": "integer", "description": "Longueur maximale du texte renvoyé (défaut 6000, max 20000)."},
            "offset": {"type": "integer", "description": "Position de départ (en caractères) dans le texte extrait — pour lire la suite d'un document déjà commencé (défaut 0)."},
        }, "required": ["url"]}}},
]

# ------------------------------------------------------------ appels aux modèles


def client_pour(etat, nom_fournisseur):
    """Client SDK OpenAI pour un fournisseur AVEC clé (mis en cache)."""
    if nom_fournisseur not in etat["clients"]:
        spec = etat["config"]["fournisseurs"]["avec_cle"][nom_fournisseur]
        etat["clients"][nom_fournisseur] = OpenAI(
            base_url=spec["base_url"],
            api_key=os.environ.get(spec["api_key_env"]),
            timeout=180.0, max_retries=1)
    return etat["clients"][nom_fournisseur]


def appel_chat_httpx(base_url, modele_id, messages, outils, temperature, max_tokens):
    """Appel via httpx (fournisseurs SANS clé) : contrôle précis des en-têtes,
    pas d'en-tête Authorization pour les endpoints totalement ouverts."""
    payload = {"model": modele_id, "messages": messages,
               "temperature": temperature, "max_tokens": max_tokens}
    if outils:
        payload["tools"] = outils
    reponse = httpx.post(base_url.rstrip("/") + "/chat/completions",
                         json=payload, timeout=180)
    reponse.raise_for_status()
    j = reponse.json()
    message_brut = j["choices"][0]["message"]
    tool_calls = []
    for tc in message_brut.get("tool_calls") or []:
        arguments = tc["function"].get("arguments", "{}")
        if not isinstance(arguments, str):
            arguments = json.dumps(arguments)
        tool_calls.append(SimpleNamespace(
            id=tc.get("id"), function=SimpleNamespace(name=tc["function"]["name"],
                                                      arguments=arguments)))
    message = SimpleNamespace(content=message_brut.get("content"), tool_calls=tool_calls)
    usage_brut = j.get("usage") or {}
    usage = SimpleNamespace(prompt_tokens=usage_brut.get("prompt_tokens"),
                            completion_tokens=usage_brut.get("completion_tokens"))
    return SimpleNamespace(choices=[SimpleNamespace(message=message)], usage=usage)


def appel_chat_sdk(etat, nom_fournisseur, modele_id, messages, outils, temperature, max_tokens):
    """Appel via le SDK openai (fournisseurs AVEC clé). Le champ tools est
    OMIS (pas envoyé à None) quand il n'y a pas d'outil : fireworks valide
    strictement et refuse « tools: null » (constaté le 27/10/2026 sur
    l'assembleur du livrable)."""
    client = client_pour(etat, nom_fournisseur)
    kwargs = {"model": modele_id, "messages": messages,
              "temperature": temperature, "max_tokens": max_tokens}
    if outils:
        kwargs["tools"] = outils
    return client.chat.completions.create(**kwargs)


def attendre_intervalle(etat, nom_fournisseur, agent_nom=""):
    """Respecte la limite « 1 requête / N secondes » des fournisseurs sans clé
    (c'est le « mode lent » automatique : les tours s'espacent tout seuls).
    La pause est signalée dans le flux --live (indicateur avec compteur)."""
    if etat["simulation"]:
        return
    spec = etat["config"]["fournisseurs"].get("sans_cle", {}).get(nom_fournisseur)
    if not spec:
        return
    intervalle = spec.get("min_intervalle_s", 15)
    dernier = etat["dernier_appel"].get(nom_fournisseur, 0)
    restant = intervalle - (time.time() - dernier)
    if restant > 0:
        print(f"    [patience] {nom_fournisseur} : pause de {restant:.0f} s "
              f"(limite {intervalle} s entre deux requêtes)")
        emettre(etat, "agent_wait", agent=agent_nom or "?",
                raison=f"patience {nom_fournisseur}", secondes=int(round(restant)))
        time.sleep(restant)


def estimer_tokens(messages, outils):
    """Estimation approximative du prompt : 1 token ≈ 4 caractères.
    Pas de dépendance lourde (tiktoken n'est pas installé sur la VM) ;
    l'approximation suffit pour un avertissement de contexte."""
    total = 0
    for m in messages:
        total += len(str(m.get("content") or ""))
        for tc in m.get("tool_calls") or []:
            total += len(str(tc))
    if outils:
        total += len(json.dumps(outils))
    return total // 4


def rotater_logs_session(config, dossier=None):
    """Rotation des journaux cumulatifs au démarrage d'une session : chaque
    fichier existant est renommé avec l'horodatage de démarrage (convention
    identique à evenements_*/console_*), la session repart sur un fichier
    vierge. logs/appels_api.jsonl ne contient donc QUE la session en cours —
    sans ça, les lignes des sessions antérieures (« tour 9 » de la veille)
    côtoient celles du jour et font croire à deux sessions parallèles
    (confusion constatée le 25/09/2026). Ces journaux ne sont lus par rien
    (écriture seule, diagnostic manuel) : aucune régression possible."""
    dossier = dossier or DOSSIER
    archives = []
    for cle in ("appels_api", "recherche_web", "context_warnings"):
        nom = config.get("logs", {}).get(cle)
        if not nom:
            continue
        chemin = dossier / nom
        if chemin.exists() and chemin.stat().st_size > 0:
            horodatage = datetime.datetime.now().astimezone().strftime("%Y%m%d-%H%M%S")
            archive = chemin.with_name(f"{chemin.stem}_{horodatage}{chemin.suffix}")
            chemin.rename(archive)
            archives.append(archive.name)
    return archives


def verifier_budget_contexte(agent, messages, etat, outils=OUTILS):
    """Avertissement NON bloquant si le prompt dépasse le seuil configuré
    (config.yaml → contexte.context_warning_threshold). L'appel part quand
    même : l'avertissement sert à repérer les agents/tours qui débordent."""
    ctx = etat["config"].get("contexte", {})
    seuil = ctx.get("context_warning_threshold")
    if not seuil:
        return
    estime = estimer_tokens(messages, outils)
    if estime > seuil:
        chemin = DOSSIER / etat["config"]["logs"].get(
            "context_warnings", "logs/context_warnings.log")
        ajouter_ligne_jsonl(chemin, {
            "date": maintenant(), "tour": etat.get("tour_en_cours"),
            "agent": agent.get("nom", "?"), "modele": agent.get("modele", "?"),
            "tokens_estimes": estime, "seuil": seuil})


def appeler_modele(agent, messages, etat, outils=OUTILS, max_tokens=None):
    """Essaie les connecteurs de l'agent DANS L'ORDRE, avec bascule en cas d'échec
    (429, timeout, panne...). Renvoie (reponse, fournisseur, modele_id, erreurs).
    reponse vaut None si tous les connecteurs ont échoué. max_tokens : budget de
    sortie dédié (None = config forum.max_tokens_reponse) — utilisé par les appels
    qui produisent des pièces longues (assemblage du livrable)."""
    config = etat["config"]
    # budget de sortie : paramètre explicite > champ max_tokens de l'agent
    # (roster) > max_tokens_reponse de la config (2000 par défaut)
    limite_tokens = (max_tokens or agent.get("max_tokens")
                     or config["forum"]["max_tokens_reponse"])
    erreurs = []
    for nom_fournisseur, modele_id in connecteurs_actifs(agent, etat):
        sante = etat["sante"].get(nom_fournisseur, {})
        if not sante.get("disponible", False):
            # Cooldown après limite de débit : le fournisseur redevient
            # utilisable une fois le délai écoulé — sinon un seul 429 le
            # rendrait muet jusqu'à la fin de la session.
            if sante.get("cooldown_jusqua") and time.time() >= sante["cooldown_jusqua"]:
                sante["disponible"] = True
                sante["detail"] = "réessai après cooldown"
            else:
                continue
        attendre_intervalle(etat, nom_fournisseur, agent.get("nom", ""))
        verifier_budget_contexte(agent, messages, etat, outils=outils)
        try:
            if nom_fournisseur in config["fournisseurs"].get("sans_cle", {}):
                reponse = appel_chat_httpx(
                    config["fournisseurs"]["sans_cle"][nom_fournisseur]["base_url"],
                    modele_id, messages, outils,
                    config["forum"]["temperature"], limite_tokens)
            else:
                reponse = appel_chat_sdk(etat, nom_fournisseur, modele_id, messages,
                                         outils, config["forum"]["temperature"],
                                         limite_tokens)
            etat["dernier_appel"][nom_fournisseur] = time.time()
            # comptage et journalisation ici : TOUT appel passe par ce chemin,
            # y compris synthèse finale et archiviste (sinon ils n'apparaissent
            # ni dans appels_api.jsonl ni dans le récapitulatif du rapport).
            compter_appel(etat, agent, reponse.usage, nom_fournisseur, modele_id)
            return reponse, nom_fournisseur, modele_id, erreurs
        except Exception as e:
            etat["dernier_appel"][nom_fournisseur] = time.time()
            compter_appel(etat, agent, None, nom_fournisseur, modele_id, erreur=str(e))
            erreurs.append(f"{nom_fournisseur} ({modele_id}) : {e}")
            texte_erreur = str(e).lower()
            if "429" in texte_erreur or "rate limit" in texte_erreur:
                # limite de débit : on met le fournisseur en cooldown
                etat["sante"][nom_fournisseur]["disponible"] = False
                etat["sante"][nom_fournisseur]["detail"] = "limite de débit — bascule sur le suivant"
                etat["sante"][nom_fournisseur]["cooldown_jusqua"] = time.time() + 60
    return None, None, None, erreurs


def connecteurs_actifs(agent, etat):
    """Liste ordonnée des connecteurs (fournisseur, modele_id) réellement
    utilisables pour cet agent. Sont sautés : clé manquante, modèle sans alias
    chez le fournisseur. Le fallback universel est ajouté en fin de chaîne."""
    config = etat["config"]
    entree = config["modeles"].get(agent["modele"])
    if not entree:
        return []
    index = {c["fournisseur"]: c["modele_id"] for c in entree.get("connecteurs", [])}
    ordre = list(agent.get("connecteurs") or index.keys())
    fallback = config["fournisseurs"].get("fallback_universel")
    if fallback and fallback not in ordre:
        ordre.append(fallback)
    resultat = []
    for nom in ordre:
        spec = spec_fournisseur(config, nom)
        if not spec:
            continue
        if nom == fallback:
            modele_id = config["fournisseurs"].get("fallback_modele", "gpt-4o")
        else:
            modele_id = index.get(nom)
            if not modele_id:
                continue
        if nom in config["fournisseurs"].get("avec_cle", {}) and not os.environ.get(spec["api_key_env"]):
            continue  # clé absente du .env : connecteur inutilisable
        resultat.append((nom, modele_id))
    return resultat


# ------------------------------------------------------------ comptage des coûts


def compter_appel(etat, agent, usage, fournisseur, modele_id=None, erreur=None):
    """Journalise un appel API (modèle, tokens, coût estimé) et met à jour les totaux."""
    c = etat["compteur"]
    c["appels"] += 1
    if fournisseur != "aucun":
        # « aucun » = tentative morte avant tout fournisseur (interroger_agent,
        # reponse None) : comptée en échec plus bas, pas comme appel
        # fournisseur — sinon la table de coûts du rapport affichait une
        # pseudo-ligne « aucun | 1 | 0.0000 » (audit 014, recommandation ②).
        c["appels_par_fournisseur"][fournisseur] = c["appels_par_fournisseur"].get(fournisseur, 0) + 1
    if erreur:
        c["echecs"] += 1
    entre_tok = getattr(usage, "prompt_tokens", None) if usage else None
    sortie_tok = getattr(usage, "completion_tokens", None) if usage else None
    # Un fournisseur sans clé ne coûte rien, quel que soit le modèle nominal.
    if fournisseur in etat["config"]["fournisseurs"].get("sans_cle", {}):
        cout = 0.0
    else:
        prix = etat["config"]["cout_par_million_tokens"].get(agent["modele"], {})
        cout = None
        if (entre_tok is not None and sortie_tok is not None
                and prix.get("entree") is not None and prix.get("sortie") is not None):
            cout = entre_tok / 1e6 * prix["entree"] + sortie_tok / 1e6 * prix["sortie"]
    if cout is not None:
        c["total"] += cout
        c["par_fournisseur"][fournisseur] = c["par_fournisseur"].get(fournisseur, 0.0) + cout
        c["par_modele"][agent["modele"]] = c["par_modele"].get(agent["modele"], 0.0) + cout
    # Garde-fou financier : interruption propre si le plafond de coût est atteint.
    seuil = etat["config"]["forum"].get("cout_max_session_eur")
    if seuil:
        total_eur = (c["total"] + c["cout_recherches"]) * \
            etat["config"]["validation_invitations"]["taux_usd_eur"]
        if total_eur > seuil and not etat.get("arret_cout"):
            etat["arret_cout"] = True
            signaler_incident(etat,
                f"Plafond de coût atteint : {total_eur:.2f} € estimés > {seuil} € — "
                "session interrompue après ce tour.")
    ajouter_ligne_jsonl(DOSSIER / etat["config"]["logs"]["appels_api"], {
        "date": maintenant(), "tour": etat.get("tour_en_cours"), "agent": agent["nom"],
        "modele": agent["modele"], "modele_id": modele_id,
        "fournisseur": fournisseur, "prompt_tokens": entre_tok,
        "completion_tokens": sortie_tok, "cout_estime_usd": cout, "erreur": erreur})


# ------------------------------------------------------------ outils (exécution)


def outil_chercher_web(arguments, etat, agent, tour):
    """Outil chercher_web — recherche Tavily, lecture seule."""
    requete = str(arguments.get("requete") or "").strip()
    if not requete:
        return "ERREUR : le paramètre 'requete' est obligatoire."
    # Quota par agent et par tour : préserve le crédit Tavily mensuel.
    cle_quota = (agent["nom"], tour)
    deja = etat["recherches_par_agent_tour"].get(cle_quota, 0)
    limite = etat["config"]["tavily"].get("max_recherches_par_agent_tour", 2)
    if deja >= limite:
        return (f"Limite atteinte : {limite} recherches web max par agent et par tour "
                f"(quota Tavily préservé). Poursuis le débat sans nouvelle recherche.")
    cout = 0.0
    if etat["simulation"]:
        resultats = [{"titre": "Résultat simulé", "url": "https://exemple.com/simule",
                      "extrait": "Résultat fictif produit par le mode simulation."}]
    else:
        cle = os.environ.get(etat["config"]["tavily"]["api_key_env"])
        if not cle:
            return ("ERREUR : la clé Tavily est absente du .env — la recherche web "
                    "est indisponible pour l'instant. Continue le débat sans elle.")
        if TavilyClient is None:
            return "ERREUR : le SDK tavily n'est pas installé."
        try:
            client = TavilyClient(api_key=cle)
            reponse = client.search(query=requete, search_depth="basic",
                                    max_results=etat["config"]["tavily"]["max_resultats"])
            resultats = [{"titre": r.get("title", ""), "url": r.get("url", ""),
                          "extrait": (r.get("content") or "")[:300]}
                         for r in reponse.get("results", [])]
            cout = etat["config"]["tavily"]["cout_par_recherche_usd"]
        except Exception as e:
            signaler_incident(etat,
                              f"Tour {tour} — {agent['nom']} : recherche web en échec ({e})",
                              agent["nom"])
            # 08/12/2026 (blocage de crédit Tavily vécu — le labo voyait les
            # échecs sans les transformer en impasse) : après 3 échecs
            # consécutifs, incident STRUCTURÉ « panne de recherche web » et
            # suggestion d'arrêt — la décision reste au labo (DECISION ARRET).
            etat["echecs_recherche_web_consecutifs"] = (
                etat.get("echecs_recherche_web_consecutifs", 0) + 1)
            if etat["echecs_recherche_web_consecutifs"] == 3:
                signaler_incident(
                    etat,
                    "[RECHERCHE WEB EN PANNE] 3 échecs consécutifs — vérifier "
                    "le crédit/la clé Tavily. Si la mission dépend des "
                    "novelty-checks, terminer par « DECISION ARRET : "
                    "recherche web indisponible » pour suspendre la chaîne.")
            return (f"ERREUR de recherche web : {e}"
                    f" ({etat['echecs_recherche_web_consecutifs']} échec(s) "
                    "consécutif(s) — au 3e, l'incident panne est déclaré et "
                    "l'arrêt est suggéré)")
    ajouter_ligne_jsonl(DOSSIER / etat["config"]["logs"]["recherche_web"], {
        "date": maintenant(), "tour": tour, "agent": agent["nom"], "requete": requete,
        "nb_resultats": len(resultats), "cout_estime_usd": cout,
        "simulation": etat["simulation"], "resultats": resultats})
    etat["compteur"]["recherches"] += 1
    etat["compteur"]["cout_recherches"] += cout
    etat["recherches_par_agent_tour"][cle_quota] = deja + 1
    etat["echecs_recherche_web_consecutifs"] = 0  # succès : compteur remis
    if not resultats:
        return "Aucun résultat trouvé pour cette requête."
    lignes = [f"Résultats de la recherche « {requete} » :"]
    for i, r in enumerate(resultats, 1):
        lignes.append(f"{i}. {r['titre']}\n   URL : {r['url']}\n   {r['extrait']}")
    return "\n".join(lignes)


def _texte_depuis_html(html):
    """Extrait le texte visible d'une page HTML (stdlib seulement) : retire
    script/style, insère des sauts de ligne aux frontières de blocs."""
    from html.parser import HTMLParser
    blocs = {"p", "br", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5",
             "h6", "section", "article", "blockquote", "pre", "table"}

    class _Extracteur(HTMLParser):
        def __init__(self):
            super().__init__()
            self.morceaux = []
            self.ignorer = 0

        def handle_starttag(self, tag, attrs):
            if tag in ("script", "style", "noscript"):
                self.ignorer += 1
            elif tag in blocs:
                self.morceaux.append("\n")

        def handle_endtag(self, tag):
            if tag in ("script", "style", "noscript") and self.ignorer:
                self.ignorer -= 1
            elif tag in blocs:
                self.morceaux.append("\n")

        def handle_data(self, data):
            if not self.ignorer:
                self.morceaux.append(data)

    extracteur = _Extracteur()
    try:
        extracteur.feed(html)
    except Exception:
        pass
    return "".join(extracteur.morceaux)


def outil_lire_document(arguments, etat, agent, tour):
    """Outil lire_document — récupère le TEXTE d'une URL (HTML ou PDF, accès
    libre), lecture seule. Donne aux agents le corps des sources que
    chercher_web ne rend qu'en snippets (14/12/2026)."""
    url = str(arguments.get("url") or "").strip()
    if not url.startswith(("http://", "https://")):
        return f"ERREUR : URL invalide (« {url} ») — une URL http(s) est attendue."
    try:
        maxc = int(arguments.get("max_caracteres") or 6000)
    except (TypeError, ValueError):
        maxc = 6000
    maxc = max(500, min(maxc, 20000))
    try:
        offset = int(arguments.get("offset") or 0)
    except (TypeError, ValueError):
        offset = 0
    offset = max(0, offset)
    cle = (agent["nom"], tour)
    deja = etat.setdefault("lectures_par_agent_tour", {}).get(cle, 0)
    reglages = etat["config"].get("lecture_document") or {}
    limite = reglages.get("max_lectures_par_agent_tour", 4)
    if deja >= limite:
        return (f"Limite atteinte : {limite} lectures de document max par agent "
                f"et par tour (contexte préservé).")
    if etat["simulation"]:
        texte = "Texte simulé (mode simulation)."
        entete = "simulation"
    else:
        try:
            reponse = httpx.get(
                url, follow_redirects=True, timeout=40,
                headers={"User-Agent": "forum-multi-agents/1.0 (lecture documentaire)"})
        except Exception as e:
            return f"ERREUR de lecture du document : {e}"
        if reponse.status_code >= 400:
            return (f"ERREUR de lecture : HTTP {reponse.status_code} sur {url} "
                    "(accès restreint ou inexistant ?).")
        type_contenu = (reponse.headers.get("content-type") or "").lower()
        if "pdf" in type_contenu or url.lower().split("?")[0].endswith(".pdf"):
            try:
                import io
                import pypdf
            except ImportError:
                return ("ERREUR : lecture PDF indisponible sur ce serveur — "
                        "utiliser la version HTML (arXiv : ar5iv.labs.arxiv.org/html/...).")
            try:
                lecteur = pypdf.PdfReader(io.BytesIO(reponse.content))
                texte = "\n".join((p.extract_text() or "")
                                  for p in lecteur.pages[:60])
                entete = f"PDF, {len(lecteur.pages)} page(s)"
            except Exception as e:
                return f"ERREUR : PDF illisible ({e})."
        else:
            texte = _texte_depuis_html(reponse.text)
            entete = f"HTML, HTTP {reponse.status_code}"
    texte = re.sub(r"[ \t]+", " ", texte)
    texte = re.sub(r"\n\s*\n+", "\n\n", texte).strip()
    ajouter_ligne_jsonl(DOSSIER / etat["config"]["logs"].get(
        "lectures_documents", "lectures_documents.jsonl"), {
            "date": maintenant(), "tour": tour, "agent": agent["nom"],
            "url": url, "longueur_texte": len(texte), "max_caracteres": maxc,
            "offset": offset, "simulation": etat["simulation"]})
    etat["lectures_par_agent_tour"][cle] = deja + 1
    if not texte:
        return "Document vide (aucun texte exploitable)."
    if offset >= len(texte):
        return (f"Texte de {url} — {entete}, {len(texte)} caractère(s) au total : "
                f"offset {offset} est au-delà de la fin du document, rien à lire ici.")
    fenetre = texte[offset:offset + maxc]
    fin_fenetre = offset + len(fenetre)
    reste = len(texte) - fin_fenetre
    if reste > 0:
        suite = (f" — il reste {reste} caractère(s) : rappeler avec "
                 f"offset={fin_fenetre} pour lire la suite")
    else:
        suite = " — fin du document atteinte"
    return (f"Texte de {url} — {entete}, {len(texte)} caractères au total, "
            f"fenêtre [{offset}:{fin_fenetre}]{suite} :\n\n" + fenetre)


MOTS_VIDES = {
    "avec", "dans", "pour", "par", "que", "qui", "sur", "tout", "tous", "une",
    "des", "les", "aux", "est", "sont", "leur", "leurs", "nous", "vous", "cela",
    "cette", "ces", "ceci", "plus", "moins", "bien", "etre", "être", "avoir",
    "fait", "faire", "peut", "peuvent", "doit", "doivent", "comme", "mais",
    "alors", "ainsi", "aussi", "entre", "sans", "sous", "meme", "même",
    "chaque", "autres", "autre", "avant", "apres", "après", "cote", "côté",
}


def mots_cles(texte):
    """Mots significatifs d'un texte : ≥ 4 caractères, mots vides exclus."""
    return {t for t in re.findall(r"[a-zà-ÿ][a-zà-ÿ'-]{3,}", str(texte or "").lower())
            if t not in MOTS_VIDES}


def outil_inviter_agent(arguments, etat, agent, tour):
    """Outil inviter_agent — recrutement dynamique avec validation complète."""
    config = etat["config"]
    v = config["validation_invitations"]
    role = str(arguments.get("role") or "").strip()
    modele = str(arguments.get("modele") or "").strip()
    justification = str(arguments.get("justification")
                        or arguments.get("motif") or "").strip()
    editeur = str(arguments.get("editeur") or "").strip()
    url_doc = str(arguments.get("url_doc") or "").strip()
    mode_acces = str(arguments.get("mode_acces") or "sans_cle").strip().lower()
    fournisseur_cle = str(arguments.get("fournisseur") or "").strip().lower()

    def journaliser(statut, raison=""):
        entree = {"date": maintenant(), "tour": tour, "invite_par": agent["nom"],
                  "role_invite": role or None, "modele": modele or None,
                  "editeur": editeur or None, "url_doc": url_doc or None,
                  "justification": justification or None, "mode_acces": mode_acces,
                  "fournisseur": fournisseur_cle or None,
                  "statut": statut, "raison": raison, "simulation": etat["simulation"]}
        etat["invitations_session"].append(entree)
        ajouter_entree_json(chemin_journal(etat, "invitations"), entree)
        emettre(etat, "invitation", de=agent["nom"], role=role or "?",
                modele=modele or "?", statut=statut, raison=raison)
        return entree

    # --- garde-fous immédiats ---
    actifs = [a for a in etat["roster"] if not a.get("retire")]
    if len(actifs) >= v["plafond_agents"]:
        journaliser("refusee", f"plafond de {v['plafond_agents']} agents atteint")
        return f"REFUS : plafond de {v['plafond_agents']} agents atteint — invitation impossible."
    if not role:
        return "ERREUR : le paramètre 'role' est obligatoire."
    if not modele:
        return "ERREUR : le paramètre 'modele' est obligatoire (nom exact du modèle)."
    if len(justification) < 10:
        return ("ERREUR : 'justification' obligatoire — pourquoi cet agent manque au débat "
                "(format conseillé « je manque d'expertise en X pour Y »).")
    # --- bornage à la mission (décision du 21/10/2026) : le recrutement ne doit
    # servir que le sujet du forum — un expert hors mission coûte des appels
    # inutiles et dilue le débat. Le rôle + la justification doivent partager
    # au moins un mot-clé (≥ 4 caractères, mots vides exclus) avec la mission.
    if v.get("bornage_mission", True):
        mots_mission = mots_cles(etat["config"].get("mission", ""))
        mots_demande = mots_cles(role + " " + justification)
        if mots_mission and not (mots_mission & mots_demande):
            journaliser("refusee", "expertise hors des mots-clés de la mission")
            return ("REFUS : l'expertise demandée (« " + role + " ») ne touche aucun mot-clé "
                    "de la mission — le recrutement est borné au sujet du forum.")
    for interdit in v.get("liste_noire", []):
        if modele.lower() == interdit.lower() or modele.lower().startswith(interdit.lower()):
            journaliser("refusee", f"modèle dans la liste noire (« {interdit} »)")
            return f"REFUS : le modèle « {modele} » est dans la liste noire du forum."

    # --- le modèle est déjà au catalogue (pré-validé) : invitation directe ---
    if modele in config["modeles"]:
        connecteurs = connecteurs_actifs(
            {"nom": role, "modele": modele, "connecteurs": None}, etat)
        if not connecteurs:
            journaliser("en_attente", "modèle connu mais aucun fournisseur joignable "
                                       "(clé absente ou endpoint en panne)")
            return ("EN ATTENTE : le modèle « " + modele + " » est connu du forum mais aucun "
                    "fournisseur n'est joignable pour l'instant (clé absente ou endpoint en "
                    "panne). L'invitation est signalée dans le rapport final.")
        return accepter_invitation(etat, agent, tour, role, modele, justification,
                                   connecteurs, editeur, url_doc)

    # --- nouveau modèle : validation dynamique ---
    statut_existence, detail = verifier_existence_modele(etat, modele, editeur, url_doc)
    if statut_existence == "refus":
        journaliser("refusee", detail)
        return f"REFUS : {detail}"
    if statut_existence == "inconnu":
        journaliser("en_attente", detail)
        return f"EN ATTENTE : {detail} — l'invitation est signalée dans le rapport final."

    connecteur = trouver_connecteur_nouveau_modele(etat, modele, mode_acces, fournisseur_cle)
    if connecteur is None:
        raison = ("aucun connecteur disponible pour le mode d'accès « " + mode_acces + " »"
                  + (f" (fournisseur « {fournisseur_cle} » : clé absente ou modèle rejeté)"
                     if mode_acces == "avec_cle" else
                     " (endpoints sans clé en panne ou modèle rejeté)"))
        journaliser("en_attente", raison)
        return f"EN ATTENTE : {raison} — signalé dans le rapport final."

    ok_cout, raison_cout = verifier_cout(etat, modele, connecteur)
    if not ok_cout:
        journaliser("en_attente", raison_cout)
        return f"EN ATTENTE : {raison_cout} — signalé dans le rapport final."

    # tout est validé : le modèle entre au catalogue pour cette session
    config["modeles"][modele] = {
        "connecteurs": [{"fournisseur": connecteur[0], "modele_id": connecteur[1]}],
        "cree_dynamiquement": True, "date": maintenant(), "editeur": editeur or None}
    return accepter_invitation(etat, agent, tour, role, modele, justification,
                               [connecteur], editeur, url_doc)


def verifier_existence_modele(etat, modele, editeur, url_doc):
    """Vérifie par recherche web (ou via l'URL de doc) qu'un modèle existe.
    Renvoie ("ok"|"inconnu"|"refus", détail)."""
    config = etat["config"]
    if not config["validation_invitations"].get("verification_url_obligatoire", True):
        return "ok", "vérification d'existence désactivée dans la configuration"
    if etat["simulation"]:
        if url_doc:
            return "ok", "existence supposée (simulation, URL de doc fournie)"
        return "inconnu", "existence invérifiable en simulation (ni recherche web ni URL de doc)"
    cle_tavily = os.environ.get(config["tavily"]["api_key_env"])
    if cle_tavily and TavilyClient:
        try:
            client = TavilyClient(api_key=cle_tavily)
            requete = f"{modele} {editeur}".strip()
            reponse = client.search(query=requete, search_depth="basic", max_results=5)
            resultats = reponse.get("results", [])
            cout = config["tavily"]["cout_par_recherche_usd"]
            etat["compteur"]["recherches"] += 1
            etat["compteur"]["cout_recherches"] += cout
            ajouter_ligne_jsonl(DOSSIER / config["logs"]["recherche_web"], {
                "date": maintenant(), "tour": etat.get("tour_en_cours"),
                "agent": "controleur-invitations", "requete": requete,
                "nb_resultats": len(resultats), "cout_estime_usd": cout,
                "simulation": False, "resultats": resultats})
            if resultats:
                titres = " ; ".join((r.get("title") or "")[:60] for r in resultats[:3])
                return "ok", f"existence confirmée par recherche web ({titres}…)"
            return "inconnu", (f"aucun résultat de recherche pour « {modele} » — "
                               "existence non confirmée")
        except Exception:
            pass  # recherche indisponible : on se rabat sur l'URL de doc
    if url_doc:
        statut, code, detail = verifier_url(url_doc)
        if statut == "URL_OK":
            return "ok", f"documentation officielle joignable (HTTP {code})"
        if statut == "URL_INVALIDE":
            return "refus", (f"URL de documentation invalide (HTTP {code}) : "
                             "modèle douteux ou inexistant")
        return "inconnu", "URL de documentation non confirmée"
    return "inconnu", ("impossible de vérifier l'existence du modèle (ni recherche web "
                       "disponible, ni URL de documentation fournie)")


def trouver_connecteur_nouveau_modele(etat, modele, mode_acces, fournisseur_cle):
    """Cherche un connecteur réel pour un modèle inconnu : petit appel de test
    (8 tokens max) directement sur chaque candidat. Renvoie (fournisseur, modele_id)
    ou None. (Appel direct, pas via appeler_modele : le modèle n'est pas encore
    au catalogue, la résolution par connecteurs est impossible.)"""
    config = etat["config"]
    if etat["simulation"]:
        if mode_acces == "avec_cle":
            return (fournisseur_cle, modele) if fournisseur_cle else None
        return ("pollinations", modele)
    candidats = []
    if mode_acces == "sans_cle":
        for nom in ("pollinations", "keylessai"):
            if (nom in config["fournisseurs"].get("sans_cle", {})
                    and etat["sante"].get(nom, {}).get("disponible", False)):
                candidats.append(nom)
    else:
        if (fournisseur_cle in config["fournisseurs"].get("avec_cle", {})
                and os.environ.get(config["fournisseurs"]["avec_cle"][fournisseur_cle]["api_key_env"])):
            candidats.append(fournisseur_cle)
    messages_test = [{"role": "user", "content": "Réponds uniquement par OK"}]
    for nom in candidats:
        attendre_intervalle(etat, nom, "contrôleur")
        try:
            if nom in config["fournisseurs"].get("sans_cle", {}):
                appel_chat_httpx(config["fournisseurs"]["sans_cle"][nom]["base_url"],
                                 modele, messages_test, outils=None,
                                 temperature=0, max_tokens=8)
            else:
                appel_chat_sdk(etat, nom, modele, messages_test, outils=None,
                               temperature=0, max_tokens=8)
            etat["dernier_appel"][nom] = time.time()
            return (nom, modele)  # le modèle répond chez ce fournisseur
        except Exception:
            etat["dernier_appel"][nom] = time.time()
            continue
    return None


def verifier_cout(etat, modele, connecteur):
    """Estime le coût d'un appel (contexte estimé + réponse) et le compare au plafond."""
    v = etat["config"]["validation_invitations"]
    fournisseur = connecteur[0]
    if fournisseur in etat["config"]["fournisseurs"].get("sans_cle", {}):
        return True, "coût nul (fournisseur sans clé)"
    prix = etat["config"]["cout_par_million_tokens"].get(modele)
    if not prix:
        return False, (f"coût non renseigné pour « {modele} » dans config.yaml — "
                       "à valider manuellement avant acceptation")
    cout_usd = (v["estimation_tokens_contexte"] / 1e6) * prix["entree"] \
        + (v["estimation_tokens_reponse"] / 1e6) * prix["sortie"]
    cout_eur = cout_usd * v["taux_usd_eur"]
    if cout_eur > v["cout_max_par_appel_eur"]:
        return False, (f"coût estimé {cout_eur:.3f} € par appel, au-dessus du plafond de "
                       f"{v['cout_max_par_appel_eur']} €")
    return True, f"coût estimé {cout_eur:.3f} € par appel (sous le plafond)"


def accepter_invitation(etat, agent, tour, role, modele, justification,
                        connecteurs, editeur, url_doc):
    """Crée le nouvel agent (prompt système généré depuis le rôle), l'ajoute au
    roster pour le tour suivant, et journalise l'invitation."""
    config = etat["config"]
    slug = slug_unique(role, {a["slug"] for a in etat["roster"]})
    fichier_prompt = f"prompts/invites/{slug}.txt"
    template = (DOSSIER / "prompts/invitation_template.txt").read_text(encoding="utf-8")
    (DOSSIER / fichier_prompt).parent.mkdir(parents=True, exist_ok=True)
    (DOSSIER / fichier_prompt).write_text(template.replace("{role}", role), encoding="utf-8")

    nouvel = {"nom": role, "slug": slug, "role": role, "modele": modele,
              "prompt_fichier": fichier_prompt, "tour_arrivee": tour + 1,
              "invite_par": agent["nom"], "justification": justification,
              "editeur": editeur or None, "url_doc": url_doc or None,
              "connecteurs": [c[0] for c in connecteurs], "invite": True}
    etat["roster"].append(nouvel)

    entree = {"date": maintenant(), "tour": tour, "invite_par": agent["nom"],
              "role_invite": role, "slug": slug, "modele": modele,
              "editeur": editeur or None, "url_doc": url_doc or None,
              "justification": justification, "statut": "acceptee",
              "connecteurs": [{"fournisseur": c[0], "modele_id": c[1]} for c in connecteurs],
              "simulation": etat["simulation"]}
    etat["invitations_session"].append(entree)
    ajouter_entree_json(chemin_journal(etat, "invitations"), entree)
    emettre(etat, "invitation", de=agent["nom"], role=role, modele=modele,
            statut="acceptee")
    if not etat["simulation"]:
        etat["memoire"]["agents_recrutes"].append({
            "role": role, "slug": slug, "modele": modele, "editeur": editeur or None,
            "invite_par": agent["nom"], "justification": justification,
            "date": maintenant(), "tour": tour, "prompt_fichier": fichier_prompt,
            "connecteurs": [c[0] for c in connecteurs]})
    noms = ", ".join(c[0] for c in connecteurs)
    return (f"Invitation ACCEPTÉE : « {role} » (modèle « {modele} » via {noms}) "
            f"rejoindra le forum au tour {tour + 1}.")


def retirer_agent(agent, etat, tour, raison):
    """Retire du roster un agent invité qui ne peut jamais être appelé."""
    agent["retire"] = True
    etat["retires"].append({"date": maintenant(), "tour": tour, "agent": agent["nom"],
                            "modele": agent["modele"], "raison": raison})
    ajouter_entree_json(chemin_journal(etat, "invitations"), {
        "date": maintenant(), "tour": tour, "invite_par": agent.get("invite_par"),
        "role_invite": agent["nom"], "modele": agent["modele"],
        "statut": "retire", "raison": raison, "simulation": etat["simulation"]})
    signaler_incident(etat,
                      f"Tour {tour} — agent invité « {agent['nom']} » retiré du roster : {raison}",
                      agent["nom"])


def verifier_url(url):
    """Contrôleur léger : requête HTTP GET sur l'URL et classement du résultat.
    Trois statuts URL (décision du 21/10/2026) : URL_OK / URL_INVALIDE /
    URL_NON_CONFIRMEE — l'échelle de confiance (SOURCE_LUE, CLAIM_SUPPORTE)
    est ensuite portée par les déclarations de l'agent dans
    proposer_ressource, jamais par ce contrôleur."""
    try:
        # En-tête volontairement en ASCII pur : la locale de la VM (POSIX)
        # fait sinon échouer l'encodage des caractères accentués.
        reponse = httpx.get(url, follow_redirects=True, timeout=15,
                            headers={"User-Agent": "forum-multi-agents/1.0 (source check)"})
        code = reponse.status_code
        if code < 400:
            if code in (401, 403):
                return "URL_OK", code, "URL répond mais accès restreint (401/403)"
            return "URL_OK", code, f"URL répond (HTTP {code})"
        if code in (404, 410):
            return "URL_INVALIDE", code, f"ressource inexistante ou obsolète (HTTP {code})"
        return "URL_NON_CONFIRMEE", code, f"URL non confirmée (HTTP {code})"
    except Exception as e:
        return "URL_NON_CONFIRMEE", None, f"URL non confirmée : {e}"


def outil_proposer_ressource(arguments, etat, agent, tour):
    """Outil proposer_ressource — contrôle de l'URL puis enregistrement en mémoire."""
    nom = str(arguments.get("nom") or "").strip()
    url = str(arguments.get("url") or "").strip()
    categorie = arguments.get("categorie") or "autre"
    description = str(arguments.get("description") or "").strip()
    if not nom or not description:
        return "ERREUR : les paramètres 'nom' et 'description' sont obligatoires."
    if not url.startswith(("http://", "https://")):
        return f"ERREUR : URL invalide (« {url} ») — une ressource doit avoir une URL http(s)."
    if categorie not in ("outil", "api", "service", "article", "etude", "methodologie", "autre"):
        categorie = "autre"

    statut, code, detail = verifier_url(url)
    lu = arguments.get("lu") is True
    claim = str(arguments.get("claim") or "").strip()[:300]
    # Échelle de confiance (décision du 21/10/2026) : [URL_OK] ne prouve que
    # l'existence de l'URL. [SOURCE_LUE] (déclaration de lecture) et
    # [CLAIM_SUPPORTE] (affirmation appuyée) viennent de l'agent, et
    # seulement si l'URL répond.
    if statut == "URL_OK" and claim and lu:
        statut = "CLAIM_SUPPORTE"
    elif statut == "URL_OK" and lu:
        statut = "SOURCE_LUE"

    entree = {"nom": nom, "url": url, "categorie": categorie, "description": description,
              "statut": statut, "date_verification": maintenant(),
              "verifie_par": "controleur", "propose_par": agent["nom"], "tour": tour}
    if lu:
        entree["lu"] = True
    if claim:
        entree["claim"] = claim
    etat["verifications_session"].append({**entree, "http_status": code, "detail": detail})
    # évite les doublons d'affichage quand la même ressource est reproposée
    if not any(r["url"] == url for r in etat["ressources_session"]):
        etat["ressources_session"].append(entree)

    # La mémoire ne garde que les ressources dont l'URL répond : une URL morte
    # n'entre pas (le message renvoyé à l'agent le dit — le code fait pareil).
    if not etat["simulation"] and statut in ("URL_OK", "SOURCE_LUE", "CLAIM_SUPPORTE"):
        section = ("sources_reflexion"
                   if categorie in ("article", "etude", "methodologie") else "ressources")
        remplace = False
        for r in etat["memoire"][section]:
            if r["url"] == url:
                r.update(entree)
                remplace = True
                break
        if not remplace:
            etat["memoire"][section].append(entree)

    ajouter_entree_json(chemin_journal(etat, "verifications"), {
        **entree, "http_status": code, "detail": detail, "simulation": etat["simulation"]})
    emettre(etat, "verification", ressource=nom, statut=statut, detail=detail)

    if statut == "CLAIM_SUPPORTE":
        return (f"[CLAIM_SUPPORTE] « {nom} » : {detail} Affirmation enregistrée : "
                f"« {claim} ». Utilisable en contribution pour cette affirmation.")
    if statut == "SOURCE_LUE":
        return (f"[SOURCE_LUE] « {nom} » : {detail} Déclaration de lecture enregistrée. "
                f"La ressource est citable dans les contributions.")
    if statut == "URL_OK":
        return (f"[URL_OK] « {nom} » : {detail} La ressource existe mais n'a pas été "
                f"lue — piste, pas preuve (ajoute lu=true, et claim si une affirmation "
                f"précise s'appuie dessus, pour l'utiliser en contribution).")
    if statut == "URL_INVALIDE":
        return f"[URL_INVALIDE] « {nom} » : {detail} La ressource n'entre PAS dans la mémoire."
    return (f"[URL_NON_CONFIRMEE] « {nom} » : {detail} La ressource n'entre pas dans la "
            f"mémoire tant que l'URL n'est pas confirmée.")


def outil_noter_piste(arguments, etat, agent, tour):
    """Outil noter_piste — enregistre une piste dans la mémoire persistante."""
    titre = str(arguments.get("titre") or "").strip()
    statut = str(arguments.get("statut") or "").strip()
    notes = str(arguments.get("notes") or "").strip()
    if not titre:
        return "ERREUR : le titre de la piste est obligatoire."
    if statut not in ("a_creuser", "active", "abandonnee"):
        return "ERREUR : statut invalide — a_creuser, active ou abandonnee."
    entree = {"titre": titre, "statut": statut, "notes": notes,
              "date": maintenant(), "agent": agent["nom"], "tour": tour}
    etat["pistes_session"].append(entree)
    if not etat["simulation"]:
        for p in etat["memoire"]["pistes"]:
            if p["titre"].lower() == titre.lower():
                p.update(entree)
                return f"Piste « {titre} » mise à jour dans la mémoire (statut : {statut})."
        etat["memoire"]["pistes"].append(entree)
    return f"Piste « {titre} » notée dans la mémoire (statut : {statut})."


def outil_proposer_changement_modele(arguments, etat, agent, tour):
    """Un agent propose une modification du modèle canonique (MODEL_CHANGE_PROPOSAL,
    statut UNRESOLVED). Le modèle canonique n'est PAS modifié : tous les agents
    continuent de raisonner avec lui tant que l'arbitre finaliseur n'a pas
    approuvé la proposition avec une preuve (voir arbitre_integrite)."""
    modele = etat.get("modele_canonique") or model_canonique.modele_vide()
    changements = etat.setdefault("changements_modele", [])
    resultat = model_canonique.proposer_changement(
        modele, changements,
        invariant_id=str(arguments.get("invariant") or ""),
        proposition=str(arguments.get("proposition") or ""),
        justification=str(arguments.get("justification") or ""),
        sources=arguments.get("sources") or [],
        agent=agent["nom"], tour=tour)
    emettre(etat, "changement_modele_propose", agent=agent["nom"], tour=tour,
            statut=resultat.get("statut", ""), detail=resultat.get("detail", ""))
    return json.dumps(resultat, ensure_ascii=False)


def outil_proposer_angle(arguments, etat, agent, tour):
    """Un agent propose un ANGLE (nouvelle question active de session).
    Fix 16/11/2026 : quand un MISSION_CONFLICT est actif et qu'aucune question
    active n'existe encore, la première proposition qui passe l'anti-doublon
    mécanique est ACCEPTÉE immédiatement — elle devient la question active de
    session (question_active), comparée par le Model Guardian et consommée par
    le gate final. Tous les autres cas (pas de conflit actif, question active
    déjà posée, refus mécanique) restent des propositions conservées, tranchées
    par l'arbitre finaliseur en fin de session (arbitre_integrite)."""
    modele = etat.get("modele_canonique") or model_canonique.modele_vide()
    question = str(arguments.get("question") or "").strip()
    propositions = etat.setdefault("propositions_angle", [])
    if not question:
        return json.dumps({"statut": "ERREUR", "detail": "question vide"},
                          ensure_ascii=False)
    # 09/12/2026 (dérive de la 236) : le mécanisme d'angle est ÉDITORIAL
    # (relaiflow — réorienter une pièce en conflit). Sur une mission
    # SCIENTIFIQUE, la question est fixée par la désignation : un angle
    # accepté en session a transformé « produire v001 » en audit de
    # l'expérience 344. Config `forum.angles_autorises: false` sur
    # labo-autonome — défaut true partout ailleurs (comportement inchangé).
    if not etat["config"]["forum"].get("angles_autorises", True):
        return json.dumps({"statut": "REFUSE", "mode": "MECANIQUE",
                           "detail": "angles désactivés sur ce thème — la "
                           "question d'une mission scientifique est fixée "
                           "par la désignation, pas déviable en session"},
                          ensure_ascii=False)
    if etat.get("question_active") and etat["question_active"] == question:
        return json.dumps({"statut": "DEJA_ACTIVE", "detail":
                           "cette question est déjà la question active de session"},
                          ensure_ascii=False)
    conflit = bool(etat.get("mission_conflit"))
    anti = model_canonique.anti_doublon_angle(modele, question)
    if anti["verdict"] == model_canonique.ANGLE_DUPLICATE:
        propositions.append({"question": question, "statut": "REFUSEE_MECANIQUEMENT",
                             "agent": agent["nom"], "tour": tour,
                             "justification": str(arguments.get("justification") or ""),
                             "motif": "; ".join(anti["details"])})
        emettre(etat, "angle_propose", agent=agent["nom"], tour=tour,
                statut="REFUSEE_MECANIQUEMENT", detail="; ".join(anti["details"]))
        return json.dumps({"statut": "REFUSE", "mode": "MECANIQUE",
                           "detail": "; ".join(anti["details"])}, ensure_ascii=False)
    if conflit and not etat.get("question_active") \
            and anti["verdict"] == model_canonique.ANGLE_UNIQUE:
        # 16/11/2026 (req. 2-3) : en MISSION_CONFLICT, seule une question sans
        # AUCUN chevauchement sémantique (verdict ANGLE_UNIQUE) est acceptée
        # mécaniquement ; OVERLAP/UNCERTAIN restent en attente d'arbitre
        # (conservateur). appliquer_angle_accepte est le chemin UNIQUE de
        # validation : question active + angle_history + verdict anti-doublon.
        model_canonique.appliquer_angle_accepte(etat, question, mode="mecanique")
        propositions.append({"question": question, "statut": "ACCEPTEE_MECANIQUEMENT",
                             "agent": agent["nom"], "tour": tour,
                             "justification": str(arguments.get("justification") or ""),
                             "motif": ""})
        emettre(etat, "angle_change_accepte", agent=agent["nom"], tour=tour,
                question=question, mode="mecanique")
        return json.dumps({"statut": "ACCEPTE", "mode": "MECANIQUE", "detail":
                           "question active de session définie : le Model Guardian "
                           "compare désormais toutes les contributions à CETTE question "
                           "(la question canonique d'origine reste conservée pour "
                           "l'historique)."}, ensure_ascii=False)
    propositions.append({"question": question, "statut": "EN_ATTENTE_ARBITRE",
                         "agent": agent["nom"], "tour": tour,
                         "justification": str(arguments.get("justification") or ""),
                         "motif": ""})
    emettre(etat, "angle_propose", agent=agent["nom"], tour=tour,
            statut="EN_ATTENTE_ARBITRE", detail="")
    return json.dumps({"statut": "EN_ATTENTE_ARBITRE", "detail":
                       "proposition conservée : l'arbitre finaliseur tranchera en fin "
                       "de session. En attendant, continuez avec la question en vigueur."},
                      ensure_ascii=False)


def _nom_script_valide(nom):
    """Nom de fichier simple, jamais un chemin — anti-traversée (même
    charset que session_valide/THEME_VALIDE d'admin.py)."""
    return bool(re.match(r"^[A-Za-z0-9_]+\.py$", nom or ""))


def _cle_etat_valide(cle):
    """Clé d'état simple (dossier_etat partagé entre deux soumissions
    séparées, même hypothese_id) — même charset anti-traversée que
    _nom_script_valide."""
    return bool(re.match(r"^[A-Za-z0-9_-]{1,60}$", cle or ""))


def _dossier_etat_partage(hypothese_id, cle_etat):
    """Chemin DURABLE (créé par le backend, jamais par le code candidat —
    cf. SpecExperience.dossier_etat) partagé entre deux soumissions qui
    donnent la MÊME hypothese_id + cle_etat. 16/12/2026 (déblocage Q4,
    I2(g)) : deux soumissions séparées = deux exécutions bwrap = deux
    PROCESSUS OS réels — c'est le mécanisme qui permet un redémarrage de
    processus réel entre deux phases (checkpoint puis rechargement) sans
    jamais autoriser subprocess/chemin dynamique dans le code candidat lui-
    même (interdits par valider_code_candidat). Monté sous le nom littéral
    `etat/` du dossier de travail de CHAQUE exécution (cf.
    ExecutionLocaleBubblewrap.executer) : le code candidat y accède par un
    chemin purement littéral, accepté tel quel par le contrôle statique.
    Scopé par hypothese_id pour qu'une cle_etat neuve reparte toujours d'un
    dossier vide — jamais de contamination avec un essai abandonné sur la
    même hypothèse."""
    return DOSSIER / "experiences_labo" / "etat" / str(int(hypothese_id)) / cle_etat




# ------------------------------------------------- thème « audit » (27/11/2026)

# Même structure que RACINE_THEMES/NOM_PRINCIPAL/THEME_VALIDE dans admin.py
# (dupliqué ici plutôt qu'importé : forum.py n'importe pas admin.py et
# l'inverse doit rester vrai — cf. piège « admin.py n'importe pas forum.py »).
RACINE_THEMES_AUDIT = Path("/home/ubuntu/forum-themes")
NOM_THEME_CANONIQUE_AUDIT = "relaiflow"
THEME_VALIDE_AUDIT = re.compile(r"^[a-z0-9][a-z0-9_-]{0,31}$")


def _dossier_theme_audit(nom):
    """Dossier d'un thème CIBLE pour les outils d'audit (lire_code_harnais/
    lire_journal/verifier_diagnostic) — jamais le thème courant (DOSSIER),
    toujours un thème explicitement nommé. None si invalide/inconnu."""
    if nom == NOM_THEME_CANONIQUE_AUDIT:
        return Path("/home/ubuntu/forum")
    if not THEME_VALIDE_AUDIT.match(nom or ""):
        return None
    dossier = (RACINE_THEMES_AUDIT / nom).resolve()
    if dossier.parent != RACINE_THEMES_AUDIT.resolve():
        return None
    return dossier if dossier.is_dir() else None


def _chemin_harnais_valide(fichier_nom, theme_cible):
    """Résout (fichier, theme_cible) en un Path réel, en appliquant
    l'allowlist de manifeste_harnais ET l'anti-traversée — jamais un chemin
    arbitraire, jamais hors du dossier du thème résolu. Renvoie
    (chemin, None) ou (None, message_erreur)."""
    if fichier_nom not in manifeste_harnais.fichiers_disponibles():
        return None, (f"ERREUR : fichier non autorisé — fichiers disponibles : "
                      f"{manifeste_harnais.fichiers_disponibles()}")
    entree = manifeste_harnais.MANIFESTE.get(fichier_nom, {})
    if entree.get("theme_specifique") and not theme_cible:
        return None, (f"ERREUR : {fichier_nom} est spécifique à un thème — fournissez "
                      f"theme_cible (connus : {entree.get('themes_connus', [])}).")
    dossier_cible = DOSSIER
    if theme_cible:
        dossier_cible = _dossier_theme_audit(theme_cible)
        if dossier_cible is None:
            return None, f"ERREUR : thème cible inconnu ou invalide : {theme_cible!r}"
    dossier_resolu = dossier_cible.resolve()
    chemin = (dossier_cible / fichier_nom).resolve()
    if not chemin.is_relative_to(dossier_resolu):
        return None, "ERREUR : chemin hors du thème cible refusé."
    if not chemin.is_file():
        return None, f"ERREUR : fichier introuvable : {chemin}"
    return chemin, None


def outil_decrire_harnais(arguments, etat, agent, tour):
    """Vérité vérifiée sur un fichier du harnais (ou, sans argument, la
    liste des fichiers) — signatures de fonctions analysées mécaniquement +
    manifeste relu à la main, jamais une interprétation du modèle en
    session. Même principe que outil_decrire_experience, côté code du
    harnais plutôt que code d'expérience."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("audit_code")):
        return "ERREUR : audit du code non activé sur ce thème."
    fichier_nom = (arguments.get("fichier") or "").strip()
    if not fichier_nom:
        return json.dumps({
            "fichiers_disponibles": manifeste_harnais.fichiers_disponibles(),
            "note": "Appelez decrire_harnais avec fichier=<nom> pour le détail "
                    "avant tout lire_code_harnais ou verifier_diagnostic.",
        }, ensure_ascii=False, indent=2)
    theme_cible = (arguments.get("theme_cible") or "").strip() or None
    chemin, erreur = _chemin_harnais_valide(fichier_nom, theme_cible)
    if erreur:
        return erreur
    description = manifeste_harnais.decrire(fichier_nom, chemin.read_text(encoding="utf-8"))
    return json.dumps(description, ensure_ascii=False, indent=2)


def outil_lire_code_harnais(arguments, etat, agent, tour):
    """Lecture SEULE d'un extrait de fichier du harnais, allowlist fermée
    (manifeste_harnais.fichiers_disponibles()) — jamais un chemin
    arbitraire, jamais .env/secrets (absents du manifeste par construction :
    aucun outil d'audit ne peut lire un fichier non répertorié)."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("audit_code")):
        return "ERREUR : audit du code non activé sur ce thème."
    fichier_nom = (arguments.get("fichier") or "").strip()
    theme_cible = (arguments.get("theme_cible") or "").strip() or None
    chemin, erreur = _chemin_harnais_valide(fichier_nom, theme_cible)
    if erreur:
        return erreur
    lignes = chemin.read_text(encoding="utf-8").splitlines()
    debut = max(1, int(arguments.get("debut") or 1))
    fin = min(len(lignes), int(arguments.get("fin") or len(lignes)))
    if fin < debut:
        return f"ERREUR : fin ({fin}) < debut ({debut})."
    if fin - debut > 400:
        fin = debut + 400  # plafond, même esprit que les autres outils de lecture
    extrait = "\n".join(f"{i}\t{lignes[i - 1]}" for i in range(debut, fin + 1))
    return json.dumps({"fichier": fichier_nom, "theme_cible": theme_cible,
                       "lignes": f"{debut}-{fin}/{len(lignes)}",
                       "contenu": extrait}, ensure_ascii=False)


_JOURNAUX_AUTORISES_AUDIT = re.compile(
    r"^(appels_api(_[\w-]+)?\.jsonl|evenements_[\w-]+\.jsonl|rapports/rapport_[\w.-]+\.md)$")


def outil_lire_journal(arguments, etat, agent, tour):
    """Lecture SEULE d'un journal opérationnel (appels_api*.jsonl,
    evenements_*.jsonl, rapports/rapport_*.md) d'un thème cible — allowlist
    fermée par motif, anti-traversée, jamais .env ni aucun secret (hors
    motif autorisé par construction)."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("audit_code")):
        return "ERREUR : audit du code non activé sur ce thème."
    theme_cible = (arguments.get("theme_cible") or "").strip()
    fichier_nom = (arguments.get("fichier") or "").strip()
    if not _JOURNAUX_AUTORISES_AUDIT.match(fichier_nom):
        return ("ERREUR : nom de journal non autorisé — formats acceptés : "
                "appels_api*.jsonl, evenements_*.jsonl, rapports/rapport_*.md.")
    dossier_cible = _dossier_theme_audit(theme_cible)
    if dossier_cible is None:
        return f"ERREUR : thème cible inconnu ou invalide : {theme_cible!r}"
    dossier_resolu = dossier_cible.resolve()
    chemin = (dossier_cible / fichier_nom).resolve()
    if not chemin.is_relative_to(dossier_resolu):
        return "ERREUR : chemin hors du thème cible refusé."
    if not chemin.is_file():
        return f"ERREUR : journal introuvable : {chemin}"
    texte = chemin.read_text(encoding="utf-8", errors="replace")
    filtre = (arguments.get("filtre") or "").strip()
    if filtre:
        texte = "\n".join(l for l in texte.splitlines() if filtre in l)
    if len(texte) > 8000:
        texte = texte[:8000] + "\n... [tronqué à 8000 car. — affinez filtre]"
    return texte


def _chemin_proposition_valide(nom_fichier):
    """Résout un nom de fichier SOUS DOSSIER/propositions_correctifs/ (le
    dossier du thème AUDIT lui-même, jamais celui d'un theme_cible) —
    anti-traversée identique au reste du module. Renvoie (chemin, None) ou
    (None, message_erreur)."""
    if not re.match(r"^[A-Za-z0-9_.-]+\.py$", nom_fichier or ""):
        return None, "ERREUR : nom de proposition invalide (pas un .py simple)."
    dossier = (DOSSIER / "propositions_correctifs").resolve()
    chemin = (dossier / nom_fichier).resolve()
    if not chemin.is_relative_to(dossier):
        return None, "ERREUR : chemin hors de propositions_correctifs/ refusé."
    if not chemin.is_file():
        return None, f"ERREUR : proposition introuvable : {nom_fichier}"
    return chemin, None


def _importer_module_harnais(fichier_nom, theme_cible, proposition=None):
    """Importe un fichier du harnais comme module Python isolé (jamais via
    sys.path/import normal — chaque fichier peut porter le même nom entre
    thèmes). Même allowlist/anti-traversée que lire_code_harnais.

    `proposition` (28/11/2026) : si fourni, importe une PROPOSITION DE
    CORRECTIF (écrite par proposer_correctif sous propositions_correctifs/
    du thème courant) au lieu du fichier réel — pour vérifier qu'un
    correctif résout le symptôme, pas seulement qu'il compile. Incompatible
    avec fichier/theme_cible (la proposition porte déjà son fichier cible
    dans son nom et ses métadonnées JSON, inutile de les redemander ici)."""
    if proposition:
        chemin, erreur = _chemin_proposition_valide(proposition)
        if erreur:
            return None, erreur
        fichier_nom = f"proposition:{proposition}"
    else:
        chemin, erreur = _chemin_harnais_valide(fichier_nom, theme_cible)
        if erreur:
            return None, erreur
    nom_module = "_audit_" + re.sub(r"[^A-Za-z0-9_]", "_", fichier_nom)
    spec = importlib.util.spec_from_file_location(nom_module, chemin)
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except Exception as e:  # noqa: BLE001 — code audité, pas de confiance a priori
        return None, f"ERREUR : échec à l'import de {fichier_nom} : {type(e).__name__}: {e}"
    return module, None


def outil_verifier_diagnostic(arguments, etat, agent, tour):
    """LA boucle de vérification mécanique du thème audit — menu FERMÉ à 4
    primitives (jamais d'exécution de code arbitraire, jamais d'écriture
    sur le harnais réel) : py_compile (syntaxe), lancer_tests (suite
    existante, éventuellement filtrée), rejouer_fonction (importer un
    module allowlisté — OU une proposition de correctif via `proposition`
    — et appeler une fonction nommée avec des arguments JSON simples —
    exactement la méthode manuelle qui a confirmé le bug extraire_proposition
    et le faux positif claims_experimentales le 26-27/11/2026), et
    proposer_correctif (28/11/2026 : rédige un correctif vérifié par
    py_compile dans propositions_correctifs/ DU THÈME COURANT — jamais sur
    le fichier réel, jamais appliqué automatiquement). Toute affirmation de
    défaut OU de correctif DOIT passer par cet outil avant d'être présentée
    comme établie (cf. prompts-audit/critique-code.txt)."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("audit_code")):
        return "ERREUR : audit du code non activé sur ce thème."
    action = (arguments.get("action") or "").strip()
    theme_cible = (arguments.get("theme_cible") or "").strip() or None

    if action == "py_compile":
        fichier_nom = (arguments.get("fichier") or "").strip()
        chemin, erreur = _chemin_harnais_valide(fichier_nom, theme_cible)
        if erreur:
            return erreur
        try:
            py_compile.compile(str(chemin), doraise=True)
            return json.dumps({"action": "py_compile", "fichier": fichier_nom,
                               "resultat": "OK"}, ensure_ascii=False)
        except py_compile.PyCompileError as e:
            return json.dumps({"action": "py_compile", "fichier": fichier_nom,
                               "resultat": "ERREUR_SYNTAXE", "detail": str(e)},
                              ensure_ascii=False)

    if action == "lancer_tests":
        motif = (arguments.get("motif") or "").strip()
        dossier_tests = DOSSIER / "tests"
        if not dossier_tests.is_dir():
            return "ERREUR : aucun dossier tests/ sur ce thème."
        chargeur = unittest.TestLoader()
        if motif:
            chargeur.testNamePatterns = [f"*{motif}*"]
        try:
            suite = chargeur.discover(str(dossier_tests))
        except Exception as e:  # noqa: BLE001
            return f"ERREUR : découverte des tests impossible : {type(e).__name__}: {e}"
        tampon = io.StringIO()
        resultat = unittest.TextTestRunner(stream=tampon, verbosity=1).run(suite)
        sortie = tampon.getvalue()[-3000:]
        return json.dumps({
            "action": "lancer_tests", "motif": motif or None,
            "executes": resultat.testsRun,
            "echecs": len(resultat.failures), "erreurs": len(resultat.errors),
            "sortie_fin": sortie,
        }, ensure_ascii=False)

    if action == "rejouer_fonction":
        fichier_nom = (arguments.get("fichier") or "").strip()
        proposition = (arguments.get("proposition") or "").strip()
        fonction_nom = (arguments.get("fonction") or "").strip()
        args_fonction = arguments.get("args") or []
        if not isinstance(args_fonction, list):
            return "ERREUR : args doit être une LISTE d'arguments positionnels JSON."
        if proposition and fichier_nom:
            return ("ERREUR : proposition et fichier sont incompatibles — fournissez "
                    "l'un ou l'autre, pas les deux.")
        if proposition:
            module, erreur = _importer_module_harnais(None, None, proposition=proposition)
            etiquette = f"proposition:{proposition}"
        else:
            module, erreur = _importer_module_harnais(fichier_nom, theme_cible)
            etiquette = fichier_nom
        if erreur:
            return erreur
        fonction = getattr(module, fonction_nom, None)
        if fonction is None or not callable(fonction):
            return f"ERREUR : fonction introuvable dans {etiquette} : {fonction_nom!r}"
        try:
            resultat = fonction(*args_fonction)
        except Exception as e:  # noqa: BLE001 — c'est précisément ce qu'on veut observer
            return json.dumps({"action": "rejouer_fonction", "fichier": etiquette,
                               "fonction": fonction_nom, "exception": type(e).__name__,
                               "message": str(e)}, ensure_ascii=False)
        try:
            resultat_str = json.dumps(resultat, ensure_ascii=False, default=repr)
        except TypeError:
            resultat_str = repr(resultat)
        return json.dumps({"action": "rejouer_fonction", "fichier": etiquette,
                           "fonction": fonction_nom,
                           "resultat": resultat_str[:4000]}, ensure_ascii=False)

    if action == "proposer_correctif":
        fichier_nom = (arguments.get("fichier") or "").strip()
        chemin, erreur = _chemin_harnais_valide(fichier_nom, theme_cible)
        if erreur:
            return erreur
        ancienne = arguments.get("ancienne_chaine") or ""
        nouvelle = arguments.get("nouvelle_chaine") or ""
        if len(ancienne) < 20:
            return ("ERREUR : ancienne_chaine trop courte (< 20 car.) — ancre "
                    "insuffisamment spécifique, risque de correspondance non voulue.")
        if nouvelle == ancienne:
            return "ERREUR : nouvelle_chaine identique à ancienne_chaine — rien à changer."
        contenu = chemin.read_text(encoding="utf-8")
        occurrences = contenu.count(ancienne)
        if occurrences == 0:
            return ("ERREUR : ancienne_chaine introuvable dans le fichier réel — "
                    "relisez-le via lire_code_harnais avant de proposer, jamais de mémoire.")
        if occurrences > 1:
            return (f"ERREUR : ancienne_chaine apparaît {occurrences} fois — l'ancre doit "
                    "être unique (élargissez-la avec plus de contexte).")
        contenu_patche = contenu.replace(ancienne, nouvelle, 1)
        with tempfile.NamedTemporaryFile(
                mode="w", suffix=".py", delete=False, encoding="utf-8") as tmp:
            tmp.write(contenu_patche)
            chemin_tmp = tmp.name
        try:
            py_compile.compile(chemin_tmp, doraise=True)
        except py_compile.PyCompileError as e:
            return json.dumps({"action": "proposer_correctif", "fichier": fichier_nom,
                               "resultat": "ERREUR_SYNTAXE", "detail": str(e),
                               "persiste": False}, ensure_ascii=False)
        finally:
            Path(chemin_tmp).unlink(missing_ok=True)
        dossier_propositions = DOSSIER / "propositions_correctifs"
        dossier_propositions.mkdir(parents=True, exist_ok=True)
        horodatage = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        slug = re.sub(r"[^A-Za-z0-9_]", "_", fichier_nom)
        nom_base = f"{horodatage}_{slug}"
        (dossier_propositions / f"{nom_base}.py").write_text(contenu_patche, encoding="utf-8")
        metadonnees = {
            "fichier": fichier_nom, "theme_cible": theme_cible,
            "ancienne_chaine": ancienne, "nouvelle_chaine": nouvelle,
            "description": (arguments.get("description") or "").strip(),
            "agent": agent.get("nom"), "tour": tour,
            "py_compile": "OK", "chemin_live": str(chemin),
            "chemin_copie": str(dossier_propositions / f"{nom_base}.py"),
            "horodatage": horodatage,
        }
        (dossier_propositions / f"{nom_base}.json").write_text(
            json.dumps(metadonnees, ensure_ascii=False, indent=2), encoding="utf-8")
        emettre(etat, "correctif_propose", agent=agent["nom"], tour=tour,
                fichier=fichier_nom, theme_cible=theme_cible,
                proposition=f"{nom_base}.py")
        return json.dumps({
            "action": "proposer_correctif", "fichier": fichier_nom,
            "py_compile": "OK", "proposition": f"{nom_base}.py",
            "note": ("[PROPOSITION — JAMAIS APPLIQUÉE AUTOMATIQUEMENT] Syntaxe valide. "
                     "Vérifiez que le symptôme diagnostiqué disparaît avec "
                     "rejouer_fonction(proposition=\"" + nom_base + ".py\", ...) avant de "
                     "la citer comme un correctif fiable dans la pièce. Un humain doit "
                     "relire et appliquer ce fichier au harnais réel — ne JAMAIS écrire "
                     "que ce correctif est en vigueur ou appliqué."),
        }, ensure_ascii=False)

    return ("ERREUR : action inconnue — py_compile, lancer_tests, rejouer_fonction, "
            "proposer_correctif uniquement.")



# 20/11/2026 : 8 → 10 — le contrat canonique durci compte 6 témoins
# (memoire_seule λ=1 ajouté après 017-SC) : 1 principale + 6 témoins +
# 2 contrastes = 9 exécutions, le plafond 8 tronquait la dernière valeur.
MAX_EXECUTIONS_PAR_SOUMISSION = 10


def _plan_complet_contractuel(contrat, parametres_base):
    """Plan d'exécutions COMPLET d'un contrat, SANS plafond (30/11/2026) :
    liste de (parametres, origine) — origine = « principale », « témoin
    '<nom>' » ou « valeur contrastée de '<variable>' ». Même ordre et même
    déduplication que _plan_executions_contractuelles, qui le tronque ;
    sert aussi à dimensionner le plan AVANT développement
    (_refus_plan_au_dela_du_plafond)."""
    base = dict(parametres_base or {})
    plan = [(base, "principale")]
    vus = [base]
    for t in contrat.get("temoins") or []:
        if t.get("parametre") and t.get("valeur") is not None:
            p = dict(parametres_base or {})
            p[t["parametre"]] = t["valeur"]
            if p not in vus:
                vus.append(p)
                plan.append((p, f"témoin {t.get('nom')!r}"))
    for v in contrat.get("variables_manipulees") or []:
        for valeur in v.get("valeurs") or []:
            p = dict(parametres_base or {})
            p[v["nom"]] = valeur
            if p not in vus:
                vus.append(p)
                plan.append((p, f"valeur contrastée de {v['nom']!r}"))
    return plan


def _plan_executions_contractuelles(contrat, parametres_base):
    """Plan d'exécutions pour un contrat (19/11/2026) : exécution principale
    (paramètres de base), puis une exécution par témoin mécanique
    (parametre+valeur), puis une par valeur contrastée de chaque variable
    manipulée — sans doublon, témoins d'abord (ils priment si le plafond
    est atteint). Renvoie (plan, tronque). Depuis le 30/11/2026, les deux
    outils refusent AVANT exécution un contrat dont le plan dépasserait le
    plafond (_refus_plan_au_dela_du_plafond) : la troncature ne devrait
    plus se produire, elle reste comme second rideau."""
    plan = [p for p, _origine in _plan_complet_contractuel(contrat, parametres_base)]
    tronque = len(plan) > MAX_EXECUTIONS_PAR_SOUMISSION
    return plan[:MAX_EXECUTIONS_PAR_SOUMISSION], tronque


def _refus_plan_au_dela_du_plafond(contrat, parametres_base=None,
                                   origine="agent"):
    """30/11/2026 (mission 076 : exp 230/231 de la 7e tentative, 8e
    tentative) : un contrat dont le plan COMPLET dépasse
    MAX_EXECUTIONS_PAR_SOUMISSION était accepté, le dev-agent travaillait
    (jusqu'à 30 min), puis le plan était TRONQUÉ en silence et le
    vérificateur bloquait sur les valeurs que le système lui-même n'avait
    jamais lancées (« valeur(s) … déclarée(s) dans le contrat mais non
    exécutée(s) ») — EXPERIMENT_INVALID certain, découvert APRÈS le
    développement, et le message [PLAN TRONQUÉ] masqué par le verdict.
    Le plan est désormais dimensionné AVANT : renvoie None s'il tient dans
    le plafond, sinon le texte du refus (composition, exécutions qui
    seraient perdues, leviers mécaniques de réduction)."""
    plan = _plan_complet_contractuel(contrat, parametres_base)
    if len(plan) <= MAX_EXECUTIONS_PAR_SOUMISSION:
        return None
    n_temoins = sum(1 for _p, o in plan if o.startswith("témoin"))
    n_valeurs = sum(1 for _p, o in plan if o.startswith("valeur contrastée"))
    perdues = plan[MAX_EXECUTIONS_PAR_SOUMISSION:]
    detail = "; ".join(
        (", ".join(f"{k}={v!r}" for k, v in p.items()) or "(sans paramètre)")
        + f" [{o}]" for p, o in perdues[:12])
    if len(perdues) > 12:
        detail += f"; … (+{len(perdues) - 12})"
    sujet = ("le contrat canonique imposé par la mission (défaut de "
             "configuration opérateur : à signaler, il ne dépend pas de vous)"
             if origine == "canonique" else "votre contrat")
    return (
        f"{sujet} demande {len(plan)} exécutions distinctes (1 principale + "
        f"{n_temoins} témoin(s) + {n_valeurs} valeur(s) contrastée(s), "
        f"doublons retirés) pour un plafond de {MAX_EXECUTIONS_PAR_SOUMISSION} "
        f"par soumission. Les {len(perdues)} dernière(s) ne seraient JAMAIS "
        f"lancée(s) et le vérificateur bloquerait sur elles (EXPERIMENT_INVALID "
        f"certain) : {detail}. Réduisez le contrat AVANT de développer — "
        f"leviers mécaniques : (1) un témoin dont parametre+valeur coïncide "
        f"avec une valeur contrastée ne compte qu'UNE fois (ex. témoin "
        f"parametre='bras', valeur='gele' quand 'gele' est aussi une valeur de "
        f"la variable manipulée 'bras') ; (2) les graines ne sont pas une "
        f"variable manipulée : le script boucle lui-même sur sa grille de "
        f"graines ; (3) ne déclarer en variables_manipulees que les contrastes "
        f"qui doivent être prouvés par des exécutions distinctes.")


def _executer_plan_experiences(backend, fabriquer_spec, plan, dossier_base):
    """Exécute le plan : dossier_base pour l'exécution principale,
    dossier_base/run_<i> pour les suivantes. Renvoie la liste au format
    attendu par sandbox_experience.verifier_experience."""
    executions = []
    for i, params in enumerate(plan):
        dossier = dossier_base if i == 0 else dossier_base / f"run_{i}"
        try:
            resultat = backend.executer(fabriquer_spec(dossier, params))
            executions.append({
                "parametres": params, "dossier": dossier,
                "succes": resultat.succes,
                "sha256_manifeste": resultat.sha256_manifeste,
                "stdout": getattr(resultat, "stdout", "") or "",
                "stderr": getattr(resultat, "stderr", "") or "",
                "raisons_echec": getattr(resultat, "raisons_echec", None) or [],
                "principal": i == 0})
        except Exception as e:  # noqa: BLE001
            # 23/11/2026 (crash 024bis) : une exception du backend (ex.
            # FileExistsError sur un dossier horodaté à la seconde) tuait
            # la session entière. Elle devient un échec d'exécution propre.
            executions.append({
                "parametres": params, "dossier": dossier,
                "succes": False,
                "sha256_manifeste": None,
                "stdout": "",
                "stderr": f"[EXCEPTION DU BACKEND — {type(e).__name__}] {e}",
                "raisons_echec": [f"exception backend : {type(e).__name__}"],
                "principal": i == 0})
    return executions


def _texte_verdict(verdict):
    """Message lisible pour l'agent à partir du verdict mécanique du
    vérificateur Niveau 2 (19/11/2026)."""
    if verdict["statut"] == sandbox_experience.STATUT_EXPERIENCE_VALIDE:
        lignes = ["[EXPÉRIENCE VALIDÉE] contrat vérifié mécaniquement : "
                  "phases attestées dans l'ordre, paramètres réellement "
                  "utilisés, témoins exécutés, métriques mesurées au bon moment "
                  "— ce résultat PEUT étayer une conclusion."]
    elif verdict["statut"] == sandbox_experience.STATUT_EXPERIENCE_INVALIDE:
        lignes = ["[EXPÉRIENCE INVALIDE] le contrat déclaré n'est PAS prouvé par "
                  "le code ni par l'évidence d'exécution — ce résultat NE PEUT "
                  "étayer AUCUNE conclusion."]
    else:
        lignes = [f"[VERDICT {verdict['statut']}]"]
    for c in verdict.get("controles") or []:
        if c["resultat"] in ("BLOQUE", "SIGNAL"):
            lignes.append(f"  - {c['nom']} [{c['resultat']}] : {c.get('detail', '')}")
    if verdict.get("executions"):
        lignes.append("  - exécutions : " + ", ".join(
            f"{e['parametres']} → {'OK' if e['succes'] else 'ÉCHEC'}"
            for e in verdict["executions"]))
    return "\n".join(lignes)


def _verifier_rapport_anti_fabrication(etat, rapport):
    """Contrôle anti-fabrication du texte final du rapport (19/11/2026) :
    les contributions sont vérifiées par le gate, mais le rapport écrit par
    le finaliseur LLM ne l'était pas — le rapport 012 affirmait
    « L'expérience 63 montre une rétention quasi-parfaite » sans qu'aucun
    composant déclenche (diagnostic Étape A). Fail-closed : si le rapport
    contient des affirmations non étayées (hypothèses confirmées/réfutées ou
    expériences citées comme probantes sans EXPERIMENT_VALID dans le
    registre), un composant claims_experimentales_rapport REJECTED est
    AJOUTÉ à etat["gate_final"] (jamais retiré) et le statut re-agrégé ;
    si le rapport est propre, rien ne change. Scopé aux thèmes
    outils_experimentaux, comme le composant de contributions. Fonction
    pure du point de vue I/O (mutations limitées à etat["gate_final"]).
    Renvoie la liste des violations (vide = rien à signaler)."""
    if not (etat.get("config") or {}).get("forum", {}).get("outils_experimentaux"):
        return []
    violations = model_canonique.verifier_claims_experimentales(
        [{"agent": "rapport", "texte": rapport}],
        etat.get("hypotheses_avec_experience_valide", set()),
        etat.get("experiences_valides", set()),
        etat.get("versions_evaluees", set()))
    if not violations:
        return []
    detail = "; ".join(f"{v['agent']} : {v['extrait']!r}" for v in violations)
    composants = etat["gate_final"]["composants"]
    composants["claims_experimentales_rapport"] = (
        model_canonique.composant_gate("REJECTED", detail))
    statut, raisons = model_canonique.agreger_gate(composants)
    etat["gate_final"]["statut"] = statut
    etat["gate_final"]["raisons"] = raisons
    return violations


def outil_decrire_experience(arguments, etat, agent, tour):
    """Vérité vérifiée sur un script banc/ (ou la liste des scripts) — code
    analysé mécaniquement + manifeste relu à la main, JAMAIS une
    interprétation du modèle en session (cf. forum/CLAUDE.md, 18/11/2026,
    suite aux paramètres inventés en mission006)."""
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    script_nom = arguments.get("script")
    chemin_ajouts = DOSSIER / "banc" / "manifeste-ajouts.json"
    if not script_nom:
        return json.dumps({
            "scripts_disponibles_pour_demander_experience": manifeste_banc.scripts_disponibles(chemin_ajouts),
            "scripts_non_disponibles": manifeste_banc.scripts_non_disponibles(chemin_ajouts),
            "note": "Appelez decrire_experience avec script=<nom> pour le détail (paramètres "
                    "réels, métriques, limitations) avant tout demander_experience.",
        }, ensure_ascii=False, indent=2)
    if not _nom_script_valide(script_nom):
        return f"ERREUR : nom de script invalide (pas un chemin) : {script_nom!r}"
    script_path = DOSSIER / "banc" / script_nom
    if not script_path.is_file():
        return f"ERREUR : script introuvable dans banc/ : {script_nom}"
    description = manifeste_banc.decrire(script_nom,
                                         script_path.read_text(encoding="utf-8"),
                                         chemin_ajouts)
    return json.dumps(description, ensure_ascii=False, indent=2)


# Mission 014 §5 : réponses CANONIQUES aux questions factuelles sur
# l'interface d'exécution — écrites depuis le code réel, jamais générées.
REPONSES_CANONIQUES_INTERFACE = {
    "execution_principale_arguments": (
        "L'exécution principale de soumettre_developpement est lancée SANS "
        "AUCUN argument (paramètres = {}). Seules les exécutions de témoins "
        "reçoivent un paramètre (--<parametre> <valeur>) et les valeurs "
        "contrastées --<nom> <valeur>. Conséquence : chaque argument argparse "
        "du script doit avoir un default ; un required=True fait échouer "
        "l'exécution principale avant la première attestation. Depuis le "
        "19/11/2026, un plan incompatible est de toute façon refusé AVANT "
        "toute exécution (événement soumission_incompatible, aucune tentative "
        "consommée)."),
    "transmission_parametres": (
        "Chaque paramètre est transmis au script en ligne de commande sous la "
        "forme --<cle> <valeur> (pour les deux origines : code nouveau de "
        "soumettre_developpement et script de banc/ via demander_experience). "
        "Un paramètre qui n'est pas déclaré en option longue par le script "
        "produit « unrecognized arguments » (échec). demander_experience "
        "refuse les paramètres absents de la signature réelle du script "
        "(voir decrire_experience) ; soumettre_developpement refuse les plans "
        "dont un paramètre n'est pas déclaré."),
    "ou_sont_les_scripts": (
        "Les scripts exécutables par demander_experience vivent dans banc/ "
        "(liste exacte : decrire_experience sans argument). Le code produit "
        "par soumettre_developpement est exécuté UNE SEULE FOIS depuis son "
        "propre dossier de développement (experiences_labo/dev-*) et n'est "
        "JAMAIS ajouté à banc/ : il ne sera pas trouvable par "
        "decrire_experience ou demander_experience ensuite. « Il faut mettre "
        "le script dans banc/ » est une théorie fausse qui a consommé les "
        "tours 4-5 de la mission 013 : ne pas la reproduire."),
    "argument_requis": (
        "Un argument argparse déclaré required=True (ou un argument "
        "positionnel sans default) est exigé à CHAQUE lancement. L'exécution "
        "principale recevant zéro argument, elle échoue mécaniquement. "
        "Règle : chaque --<nom> doit avoir un default ; le script boucle "
        "lui-même sur sa grille de valeurs. Le contrôle préalable "
        "(verifier_lancabilite_plan) refuse toute soumission incompatible "
        "avant la première exécution."),
    # 30/11/2026 (076) : le plafond n'était exposé NULLE PART aux agents —
    # même classe que le deadlock du quota (un plafond compté mais invisible).
    "plafond_executions": (
        f"Une soumission (soumettre_developpement) ou une demande avec contrat "
        f"(demander_experience) exécute le script au plus "
        f"{MAX_EXECUTIONS_PAR_SOUMISSION} fois : 1 exécution principale (sans "
        f"argument) + 1 par témoin mécanique (parametre+valeur) + 1 par valeur "
        f"contrastée de chaque variable manipulée, doublons retirés (un témoin "
        f"parametre='bras', valeur='gele' et la valeur 'gele' de la variable "
        f"manipulée 'bras' ne comptent qu'une fois). Un contrat dont le plan "
        f"dépasse ce plafond est REFUSÉ AVANT tout développement ou toute "
        f"exécution (événement soumission_refusee_plan, quota inchangé), avec "
        f"la liste des exécutions qui seraient perdues. Avant le 30/11/2026, "
        f"le plan était tronqué en silence APRÈS le développement et le "
        f"vérificateur bloquait sur les valeurs jamais lancées."),
    "schema_contrat": (
        "Les champs criteres_validite, criteres_soutien, criteres_refutation "
        "et criteres_ouverte du contrat 10 points sont des LISTES de chaînes "
        "(une chaîne par critère, entre crochets), JAMAIS une chaîne unique. "
        "Exemple : criteres_validite: [\"old_mse_brut(rejeu_kv) < "
        "old_mse_brut(kv_seule) par graine appariée\"]. Une chaîne non vide "
        "sans crochets est refusée par le vérificateur — vécu en mission 175 "
        "(3 refus puis DECISION ARRET du labo, défaut de message corrigé le "
        "07/12/2026)."),
}


def outil_verifier_fait_interface(arguments, etat, agent, tour):
    """Mission 014 §5 : réponse canonique (calculée par le système, zéro LLM)
    aux questions factuelles sur l'interface — tranche un désaccord technique
    par la preuve, pas par le nombre d'agents favorables. L'événement
    fait_interface_verifie trace la preuve invoquée."""
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    question = arguments.get("question")
    if question == "quota_soumissions":
        # 30/11/2026 (076 6e tentative) : le quota n'était visible que dans
        # le retour d'une soumission — deadlock observé en session : « contrat
        # prêt, subordonné à l'établissement du quota par retour d'outil »,
        # et aucune soumission ne part jamais. Réponse dynamique ici, sans
        # consommer aucune soumission.
        quota_max = int(etat["config"]["forum"].get(
            "max_soumissions_developpement", 3))
        corrections_max = int(etat["config"]["forum"].get(
            "max_corrections_techniques", 2))
        util = etat.get("soumissions_utilisees", 0)
        reponse = (
            f"[QUOTA] soumissions {util}/{quota_max} consommées "
            f"(corrections techniques {etat.get('corrections_utilisees', 0)}"
            f"/{corrections_max}) — compteurs PAR SESSION, remis à 0 au "
            f"départ de chaque session. Reste {max(0, quota_max - util)} "
            f"soumission(s). Sémantique : tout appel qui atteint l'agent de "
            f"développement consomme 1 soumission (rejet statique, plan "
            f"incompatible et exécution compris) ; un refus AVANT "
            f"développement (contrat invalide, quota épuisé) ne consomme rien.")
        emettre(etat, "fait_interface_verifie", agent=agent["nom"], tour=tour,
                question=question, reponse=reponse)
        return reponse
    reponse = REPONSES_CANONIQUES_INTERFACE.get(question)
    if reponse is None:
        return ("ERREUR : question inconnue. Questions couvertes : "
                + ", ".join(sorted(REPONSES_CANONIQUES_INTERFACE)
                             + ["quota_soumissions"]))
    emettre(etat, "fait_interface_verifie", agent=agent["nom"], tour=tour,
            question=question, reponse=reponse)
    return reponse


def outil_demander_experience(arguments, etat, agent, tour):
    """Exécute un script banc/ déjà relu avec de nouveaux paramètres —
    jamais de code nouveau (cf. soumettre_developpement). Les paramètres
    demandés sont validés contre la signature RÉELLE extraite du code
    (manifeste_banc) — jamais contre une suggestion du modèle : un
    paramètre qui n'existe pas dans le script réel est refusé avant toute
    exécution, pas découvert après coup par un échec du script."""
    # 21/11/2026 (crash mission 022) : valider hypothese_id AVANT toute
    # exécution — un id inconnu plantait la session (FK IntegrityError).
    if etat.get("registre_con") and arguments.get("hypothese_id"):
        try:
            hid = int(arguments["hypothese_id"])
            ok_hid = etat["registre_con"].execute(
                "SELECT 1 FROM hypotheses WHERE id = ?", (hid,)).fetchone()
        except (TypeError, ValueError):
            ok_hid = None
        if not ok_hid:
            return (f"ERREUR : hypothèse id={arguments['hypothese_id']} "
                    "inconnue du registre — enregistrez-la d'abord avec "
                    "proposer_hypothese (ou omettez hypothese_id).")
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    refus_rattachement = _refus_rattachement_tranche(arguments, etat, agent, tour)
    if refus_rattachement:
        return refus_rattachement
    script_nom = arguments.get("script", "")
    if not _nom_script_valide(script_nom):
        return f"ERREUR : nom de script invalide (pas un chemin) : {script_nom!r}"
    # 25/11/2026 (mission 073) : fusionner le manifeste d'AJOUTS du thème —
    # sans ce chemin, scripts_disponibles() ignore les scripts créés par
    # corriger_banc (banc_quatre_bras refusé en 071/072/073 alors que
    # decrire_experience le listait — contradiction d'interface documentée
    # par le labo en 073, listes 12 vs 10 scripts au même tour).
    chemin_ajouts = DOSSIER / "banc" / "manifeste-ajouts.json"
    if script_nom not in manifeste_banc.scripts_disponibles(chemin_ajouts):
        return (f"ERREUR : {script_nom} n'est pas dans la liste des scripts "
                f"exécutables (manifeste + ajouts du thème) — script non "
                f"disponible ou sans --out standard (script d'audit/analyse "
                f"qui dépend d'un run précédent). Appelez decrire_experience "
                f"pour la liste à jour. Scripts disponibles actuellement : "
                f"{', '.join(manifeste_banc.scripts_disponibles(chemin_ajouts))}.")
    dossier_banc = DOSSIER / "banc"
    script_path = dossier_banc / script_nom
    if not script_path.is_file():
        return f"ERREUR : script introuvable dans banc/ : {script_nom}"

    signature = manifeste_banc.extraire_signature_argparse(script_path.read_text(encoding="utf-8"))
    params_autorises = {nom.lstrip("-") for nom in signature if nom != "--out"}
    params_demandes = set((arguments.get("parametres") or {}).keys())
    params_invalides = params_demandes - params_autorises
    if params_invalides:
        accepte = sorted(params_autorises) or "(aucun — ce script ne prend que --out)"
        return (f"ERREUR DE PARAMÈTRES pour {script_nom} : {sorted(params_invalides)} "
                f"n'existe(nt) pas dans le script réel. Paramètres réellement acceptés "
                f"(hors --out, géré automatiquement) : {accepte}. Appelez "
                f"decrire_experience(script='{script_nom}') pour la signature complète "
                f"avant de réessayer.")

    contrat = arguments.get("contrat")
    if contrat:
        ok_contrat, defauts_contrat = sandbox_experience.valider_contrat(contrat)
        if not ok_contrat:
            emettre(etat, "contrat_refuse", agent=agent["nom"], tour=tour,
                    outil="demander_experience", raisons=defauts_contrat[:12])
            return ("ERREUR DE CONTRAT — complétez les 10 points avant d'exécuter :\n"
                    + "\n".join(f"- {d}" for d in defauts_contrat))
        # 30/11/2026 : même dimensionnement préalable que
        # soumettre_developpement — un plan tronqué garantissait
        # EXPERIMENT_INVALID (valeurs déclarées jamais exécutées).
        refus_plan = _refus_plan_au_dela_du_plafond(
            contrat, arguments.get("parametres"))
        if refus_plan:
            emettre(etat, "soumission_refusee_plan", agent=agent["nom"], tour=tour,
                    raisons=[refus_plan[:400]])
            return ("ERREUR DE CONTRAT — PLAN D'EXÉCUTIONS AU-DELÀ DU PLAFOND "
                    "(aucune exécution lancée) : " + refus_plan)

    plan, tronque = _plan_executions_contractuelles(
        contrat, arguments.get("parametres")) if contrat else (
        [arguments.get("parametres") or {}], False)
    # Les paramètres issus du CONTRAT (témoins, valeurs contrastées) doivent
    # eux aussi exister dans le script réel : refus avant exécution, sinon
    # chaque run échouerait en argparse sans que l'agent comprenne pourquoi.
    if contrat:
        params_plan = {cle for p in plan for cle in p}
        params_plan_invalides = params_plan - params_autorises
        if params_plan_invalides:
            return (f"ERREUR DE CONTRAT pour {script_nom} : le plan d'exécutions "
                    f"demande {sorted(params_plan_invalides)} qui n'existe(nt) pas "
                    f"dans le script réel. Paramètres réellement acceptés (hors "
                    f"--out) : {sorted(params_autorises)}. Corrigez le contrat "
                    f"(variables_manipulees/temoins) ou le choix du script.")

    # 16/12/2026 (déblocage Q4, I2(g)) : même mécanisme que dans
    # soumettre_developpement — cf. ce correctif pour le détail complet.
    # Aucune exigence d'argparse : le backend monte le dossier durable sous
    # le nom littéral `etat/` du dossier de travail (chemin purement
    # littéral, accepté tel quel par le contrôle statique).
    cle_etat = arguments.get("cle_etat")
    dossier_etat = None
    if cle_etat:
        if not arguments.get("hypothese_id"):
            return ("ERREUR : cle_etat exige hypothese_id — l'état partagé "
                    "entre soumissions doit être rattaché à une hypothèse "
                    "enregistrée.")
        if not _cle_etat_valide(cle_etat):
            return (f"ERREUR : cle_etat invalide ({cle_etat!r}) — lettres, "
                    "chiffres, tiret ou underscore uniquement, 60 "
                    "caractères maximum.")
        dossier_etat = _dossier_etat_partage(
            arguments["hypothese_id"], cle_etat)

    # 23/11/2026 (crash 024bis) : l'horodatage à la SECONDE faisait entrer
    # en collision deux demander_experience rapprochés (le banc neuro tourne
    # en moins d'une seconde) → FileExistsError au mkdir exist_ok=False.
    # Les microsecondes rendent le nom unique ; le filet anti-crash de
    # _executer_plan_experiences protège en second rideau.
    maintenant = datetime.datetime.now()
    horodatage = maintenant.strftime("%Y%m%d-%H%M%S") + f"-{maintenant.microsecond:06d}"
    dossier_sortie = (DOSSIER / "experiences_labo"
                      / f"{script_nom.removesuffix('.py')}-{horodatage}")
    backend = etat.get("backend_execution") or sandbox_experience.ExecutionLocaleBubblewrap()
    code_script = script_path.read_text(encoding="utf-8")
    # Mission 014 : même vérification PRÉALABLE de compatibilité plan↔script
    # que soumettre_developpement (--out est fourni automatiquement ici).
    ok_lancable, raisons_lancable, _incertain = (
        sandbox_experience.verifier_lancabilite_plan(
            code_script, plan, fournis_automatiques={"out"}))
    if not ok_lancable:
        emettre(etat, "soumission_incompatible", agent=agent["nom"], tour=tour,
                raisons=raisons_lancable)
        return ("[EXPÉRIENCE REFUSÉE — PLAN INCOMPATIBLE AVEC LE SCRIPT — "
                "AUCUNE EXÉCUTION LANCÉE] " + " | ".join(raisons_lancable) +
                "\nAucune tentative d'exécution n'a été consommée.")
    executions = _executer_plan_experiences(
        backend,
        lambda dossier, params: sandbox_experience.SpecExperience(
            origine="valide", dossier_sortie=dossier, script_path=script_path,
            parametres=params, dossier_etat=dossier_etat),
        plan, dossier_sortie)
    # 23/11/2026 (audit 032) : rendre le CODE EXÉCUTÉ relisible pour les runs
    # de BANC — voir_code ne trouvait _candidat.py que dans les soumissions de
    # développement ; le labo a démontré que sans code relu, une identité
    # parfaite entre deux valeurs ne peut pas être qualifiée.
    try:
        for e in executions:
            (Path(e["dossier"]) / "_candidat.py").write_text(
                code_script, encoding="utf-8")
    except OSError:
        pass
    resultat_principal = next(e for e in executions if e.get("principal"))

    verdict = None
    if contrat and resultat_principal["succes"]:
        verdict = sandbox_experience.verifier_experience(
            contrat, resultat_principal["dossier"], code_script, executions)

    validite = (verdict["statut"] if verdict else (
        sandbox_experience.STATUT_EXECUTE_NON_VERIFIE
        if resultat_principal["succes"] else "non_verifiee"))
    hypothese_id = arguments.get("hypothese_id")
    if etat.get("registre_con") and hypothese_id:
        registre.enregistrer_experience(
            etat["registre_con"], hypothese_id, campagne="labo_live", script=script_nom,
            parametres=arguments.get("parametres"), dossier_resultat=str(dossier_sortie),
            sha256_manifeste=resultat_principal["sha256_manifeste"],
            resume=f"demandé par {agent['nom']} au tour {tour} : {arguments.get('justification', '')}",
            succes=resultat_principal["succes"], contrat=contrat,
            validite=validite, verification=verdict)
    # 19/11/2026 : validite ajoutée à l'événement — la page du forum peut
    # ainsi afficher « code exploité » (demander_experience) avec la valeur
    # scientifique du résultat, pas seulement son succès technique.
    emettre(etat, "experience_executee", agent=agent["nom"], tour=tour, script=script_nom,
            succes=resultat_principal["succes"], dossier=str(dossier_sortie),
            validite=validite)
    if not resultat_principal["succes"]:
        return (f"[EXPÉRIENCE ÉCHOUÉE] {script_nom} — "
                f"{'; '.join(resultat_principal.get('raisons_echec') or []) or '(sans détail)'}")
    # 25/11/2026 (après 073ter) : le RAPPEL ne lisait que le MANIFESTE de
    # base — les scripts créés par corriger_banc (ajouts du thème) avaient un
    # rappel vide. Fusionner les ajouts, comme dans la liste d'exécutables.
    ajouts_manifeste = manifeste_banc.charger_ajouts(
        DOSSIER / "banc" / "manifeste-ajouts.json")
    entree_manifeste = (manifeste_banc.MANIFESTE.get(script_nom)
                        or ajouts_manifeste.get(script_nom) or {})
    metriques = entree_manifeste.get("metriques", {})
    base = (f"[EXPÉRIENCE OK] {script_nom} — sortie (extrait) : "
            f"{(resultat_principal.get('stdout') or '')[:500]} — "
            f"manifeste SHA256 : {resultat_principal['sha256_manifeste']} — dossier : {dossier_sortie}\n"
            f"RAPPEL avant toute conclusion — signification vérifiée des métriques de ce "
            f"script : {json.dumps(metriques, ensure_ascii=False)}")
    if verdict:
        base += _texte_verdict(verdict)
    elif tronque:
        base += ("\n[PLAN TRONQUÉ] le plafond d'exécutions par soumission a été atteint.")
    else:
        base += ("\n[EXÉCUTÉE SANS CONTRAT DE VALIDITÉ] enregistrée EXECUTED_UNVALIDATED : "
                 "ce résultat ne peut étayer AUCUNE conclusion scientifique (aucune "
                 "vérification de phases/paramètres/témoins/métriques n'a eu lieu).")
    return base


def _guidance_contrat_canonique(contrat, origine="canonique"):
    """Consigne CLI générée depuis le contrat (20/11/2026, correctif 014f ;
    élargie le 30/11/2026, correctif 076 — fossé contrat↔code) : le dev
    agent doit déclarer en argparse et LIRE réellement chaque
    variable/témoin du contrat, avec des defaults, puis boucler lui-même
    sur la grille complète — l'exécution principale est lancée SANS
    argument (plan contractuel : 1 principale + témoins + valeurs
    contrastées), un required=True la ferait échouer avant la première
    attestation. `origine` distingue le contrat IMPOSÉ par la mission
    (`contrat_impose`/`contrat_obligatoire`, déjà validé en config) du
    contrat rédigé et validé par l'agent lui-même — seule l'intro change,
    jamais la liste des noms (dérivée du contrat reçu, peu importe qui l'a
    écrit) : un contrat d'agent ne doit jamais être présenté au dev agent
    comme si la mission l'imposait, ce serait une affirmation fausse."""
    lignes = []
    for v in contrat.get("variables_manipulees") or []:
        lignes.append(f"  --{v['nom']} (default {v['valeurs'][0]!r}, valeurs "
                      f"déclarées {v['valeurs']!r})")
    vus = set()
    for t in contrat.get("temoins") or []:
        if t.get("parametre") and t["parametre"] not in vus:
            vus.add(t["parametre"])
            valeurs_t = sorted({str(t2["valeur"])
                                for t2 in contrat.get("temoins") or []
                                if t2.get("parametre") == t["parametre"]})
            lignes.append(f"  --{t['parametre']} (default {t.get('valeur')!r}, "
                          f"valeurs acceptées {valeurs_t!r})")
    if origine == "agent":
        intro = ("\n\n[CONTRAT D'EXPÉRIENCE QUE VOUS AVEZ FOURNI, VALIDÉ "
                  "MÉCANIQUEMENT EN 10 POINTS] Pour qu'il reste cohérent avec "
                  "le code que l'agent de développement va produire — fossé de "
                  "nommage identifié le 20/11/2026 (correctif 014g) entre deux "
                  "modèles distincts —, les noms ci-dessous SONT ceux de VOTRE "
                  "contrat : transmettez-les à l'identique, n'en inventez pas "
                  "d'autres. Déclarez en argparse et LISEZ réellement "
                  "(args.<nom>) :\n")
    else:
        intro = ("\n\n[CONTRAT CANONIQUE DE LA MISSION APPLIQUÉ — la config de la "
                  "mission impose son contrat (valide en 10 points, vérifié "
                  "mécaniquement contre votre code)] Déclarez en argparse et LISEZ "
                  "réellement (args.<nom>) :\n")
    # 30/11/2026 (076, 8e tentative) : le vérificateur contrôle aussi les
    # PHASES, les POIDS déclarés appris et les MÉTRIQUES par leur nom EXACT —
    # même fossé de nommage que celui des variables (014f), qui ne se
    # refermait que si l'agent pensait à recopier ces noms dans ses
    # instructions. Ils sont désormais transmis mécaniquement.
    complements = []
    phases = [p for p in contrat.get("phases") or []
              if isinstance(p, dict) and p.get("nom")]
    if phases:
        complements.append(
            "Attestez les phases dans CET ordre, noms EXACTS : "
            + " → ".join(f"_labo.phase({p['nom']!r})" for p in phases) + ".")
        poids = [(p["nom"], p["poids_concernes"]) for p in phases
                 if isinstance(p.get("poids_concernes"), list)
                 and p["poids_concernes"]]
        if poids:
            complements.append(
                "Poids déclarés appris — variables Python aux noms EXACTS, "
                "réellement réécrites PENDANT leur phase (X = …, X[…] = … ou "
                "X -= …), jamais seulement initialisées : "
                + " ; ".join(f"{ph} : {', '.join(ps)}" for ph, ps in poids) + ".")
    metriques = [m for m in contrat.get("metriques") or []
                 if isinstance(m, dict) and m.get("nom")]
    if metriques:
        complements.append(
            "Métriques, noms EXACTS, à attester par _labo.metrique('<nom>', "
            "valeur) ET à écrire dans metrics.json : "
            + ", ".join(f"{m['nom']} (moment : {m.get('moment')})"
                        for m in metriques) + ".")
    return (intro + "\n".join(lignes) +
            "\npuis bouclez en interne la grille complète (chaque témoin × chaque "
            "valeur × plusieurs graines) pour la valeur reçue. Mesurez chaque "
            "métrique immédiatement APRÈS la phase qui la produit, AVANT "
            "d'attester la phase suivante (_labo.phase)."
            + "".join("\n" + c for c in complements))


def _echec_infrastructure(etat, agent, tour, message):
    """30/11/2026 (demande Christophe) : un échec du DEV AGENT lui-même
    (timeout, budget dépassé, aucun code produit) n'est pas imputable à la
    soumission du labo — c'est un défaut de tuyauterie. Compté
    mécaniquement (jamais laissé au jugement d'un agent) ; au seuil
    forum.max_echecs_infra (défaut 0 = désactivé, activé par thème), la
    session s'arrête proprement en fin de tour et le rapport porte
    « DECISION ARRET » que enchainer_serie.py détecte (pause de la chaîne,
    opérateur requis). Les rejets corrigeables (code_candidat_rejete,
    soumission_incompatible) ne passent PAS par ici et ne comptent pas —
    les compter arrêterait des sessions où le labo se corrige (vu en
    mission 009 : 3 échecs puis succès)."""
    seuil = int(etat["config"]["forum"].get("max_echecs_infra") or 0)
    n = etat.get("echecs_infra", 0) + 1
    etat["echecs_infra"] = n
    emettre(etat, "echec_infrastructure", agent=agent["nom"], tour=tour,
            compte=n, seuil=seuil, message=message[:300])
    signaler_incident(
        etat, f"[ÉCHEC D'INFRASTRUCTURE {n}/{seuil or '∞'}] {message[:300]} "
              f"(agent : {agent['nom']}, tour {tour})")
    if seuil and n >= seuil and not etat.get("arret_infra"):
        etat["arret_infra"] = (
            f"défaut de tuyauterie répété — {n} échecs d'infrastructure "
            f"(timeout/budget/absence de code du dev agent) dans la session ; "
            f"opérateur requis, session arrêtée après ce tour.")
        signaler_incident(etat, f"[ARRÊT AUTOMATIQUE] {etat['arret_infra']}")
    reste = (f", {n}/{seuil} avant arrêt automatique de la session"
             if seuil else "")
    return (f"[ÉCHEC D'INFRASTRUCTURE — non imputable à ta soumission{reste}] "
            f"{message}")


def outil_soumettre_developpement(arguments, etat, agent, tour):
    """Demande du code NEUF à l'agent de dev actif. Le résultat ne s'exécute
    JAMAIS directement : contrôle mécanique (valider_code_candidat) puis
    bac à sable, exactement comme demander_experience. Depuis le 19/11/2026
    (mission « Fiabiliser l'autonomie scientifique ») : si un contrat est
    fourni, il est validé AVANT le développement, le protocole _labo est
    mis à disposition de l'agent de dev, un plan d'exécutions
    (principale + témoins + valeurs contrastées) est exécuté, et le
    vérificateur mécanique Niveau 2 rend EXPERIMENT_VALID/INVALID."""
    # 21/11/2026 (crash mission 022) : valider hypothese_id AVANT toute
    # exécution — un id inconnu plantait la session (FK IntegrityError).
    if etat.get("registre_con") and arguments.get("hypothese_id"):
        try:
            hid = int(arguments["hypothese_id"])
            ok_hid = etat["registre_con"].execute(
                "SELECT 1 FROM hypotheses WHERE id = ?", (hid,)).fetchone()
        except (TypeError, ValueError):
            ok_hid = None
        if not ok_hid:
            return (f"ERREUR : hypothèse id={arguments['hypothese_id']} "
                    "inconnue du registre — enregistrez-la d'abord avec "
                    "proposer_hypothese (ou omettez hypothese_id).")
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    refus_rattachement = _refus_rattachement_tranche(arguments, etat, agent, tour)
    if refus_rattachement:
        return refus_rattachement
    dev_agent = etat.get("dev_agent")
    if dev_agent is None:
        return ("ERREUR : aucun agent de développement configuré (config.yaml: dev_agent) "
                "— soumettre_developpement n'est pas encore opérationnel sur ce thème.")

    # 16/12/2026 (déblocage Q4, I2(g)) : cle_etat optionnelle — partage un
    # dossier durable avec une AUTRE soumission (même hypothese_id) pour
    # simuler un redémarrage de processus réel entre deux phases, sans
    # jamais passer par subprocess/chemin dynamique dans le code candidat
    # (interdits par le contrôle statique, cf. valider_code_candidat).
    # Validé AVANT consommation de quota, même sémantique que les refus de
    # contrat/correction plus bas.
    cle_etat = arguments.get("cle_etat")
    dossier_etat = None
    if cle_etat:
        if not arguments.get("hypothese_id"):
            return ("ERREUR : cle_etat exige hypothese_id — l'état partagé "
                    "entre soumissions doit être rattaché à une hypothèse "
                    "enregistrée.")
        if not _cle_etat_valide(cle_etat):
            return (f"ERREUR : cle_etat invalide ({cle_etat!r}) — lettres, "
                    "chiffres, tiret ou underscore uniquement, 60 "
                    "caractères maximum.")
        dossier_etat = _dossier_etat_partage(
            arguments["hypothese_id"], cle_etat)


    # Quota mécanique de soumissions (19/11/2026, recommandation ① de
    # l'audit 014) : le plafond « au plus 3 soumissions » de la mission
    # n'existait qu'en prose et n'était JAMAIS compté — les agents l'ont cru
    # épuisé après deux print de test au tour 2 et ont cessé de soumettre.
    # Ici le quota est compté dans etat (par session) et affiché dans CHAQUE
    # retour. Sémantique : consomme 1 soumission tout appel qui atteint
    # l'agent de développement (rejet statique, plan incompatible, exécution
    # comprise) ; ne consomme RIEN un refus AVANT développement (contrat
    # invalide, correction non documentée, quota épuisé) — les agents voient
    # le décompte exact et ne peuvent plus ni l'inventer ni le négocier.
    quota_max = int(etat["config"]["forum"].get("max_soumissions_developpement", 3))
    corrections_max = int(etat["config"]["forum"].get("max_corrections_techniques", 2))
    etat.setdefault("soumissions_utilisees", 0)
    etat.setdefault("corrections_utilisees", 0)

    def texte_quota():
        return (f"[QUOTA] soumissions {etat['soumissions_utilisees']}/{quota_max} "
                f"consommées (corrections techniques "
                f"{etat['corrections_utilisees']}/{corrections_max})")

    if etat["soumissions_utilisees"] >= quota_max:
        emettre(etat, "soumission_refusee_quota", agent=agent["nom"], tour=tour,
                raisons=[f"quota épuisé ({quota_max}/{quota_max})"])
        return ("[SOUMISSION REFUSÉE — QUOTA ÉPUISÉ] " + texte_quota() +
                " — aucune nouvelle soumission n'est acceptée cette session. "
                "Ne reformulez pas la même soumission : demandez le verdict de "
                "l'arbitre sur les résultats déjà obtenus.")

    contrat = arguments.get("contrat")
    contrat_auto = False
    # Correctif 014g (20/11/2026) : contrat IMPOSÉ — en 014f, les agents ont
    # fourni des contrats valides en forme mais incohérents avec le code du
    # dev agent (fossé de nommage entre deux LLM distincts : l'agent écrit
    # --mem dans son contrat, le dev écrit --witness dans le script ; poids
    # t/o/u « déclarés appris » jamais modifiés) → 2× EXPERIMENT_INVALID,
    # 0 EXPERIMENT_VALID. Quand la mission impose son contrat canonique
    # (contrat_impose), tout contrat agent est REMPLACÉ : les noms de
    # variables/témoins sont fixés par la mission et transmis au dev agent
    # par la guidance CLI générée depuis le contrat — le fossé disparaît,
    # et le plan (1 principale + 6 témoins + 2 contrastes = 9 depuis le
    # durcissement du 20/11) tient exactement dans
    # MAX_EXECUTIONS_PAR_SOUMISSION (pas de troncature).
    if (etat["config"]["forum"].get("contrat_impose")
            and etat.get("contrat_canonique")):
        contrat = etat["contrat_canonique"]
        contrat_auto = True
    if contrat and not contrat_auto:
        ok_contrat, defauts_contrat = sandbox_experience.valider_contrat(contrat)
        if not ok_contrat:
            # 30/11/2026 : ce refus n'émettait AUCUN événement — invisible au
            # journal (9e tentative de 076 : deux refus au tour 8 reconstitués
            # seulement par la taille des réponses du modèle).
            emettre(etat, "contrat_refuse", agent=agent["nom"], tour=tour,
                    outil="soumettre_developpement", raisons=defauts_contrat[:12])
            # 02/12/2026 (retry aveugles ×3-5, 102/104/106) : si le MÊME
            # contrat est resoumis sans modification, le dire explicitement.
            signature = json.dumps(contrat, sort_keys=True, default=str)
            identique = etat.get("dernier_contrat_refuse") == signature
            etat["dernier_contrat_refuse"] = signature
            prefixe = ("[REFUS IDENTIQUE AU PRÉCÉDENT] tu as resoumis "
                       "exactement le MÊME contrat que celui déjà refusé — il "
                       "sera refusé tant qu'il n'est pas MODIFIÉ. Change un "
                       "point précis, celui que le message ci-dessous "
                       "indique.\n" if identique else "")
            return (prefixe
                    + "ERREUR DE CONTRAT — complétez les 10 points avant de développer "
                    f"({texte_quota()} — quota inchangé) :\n"
                    + "\n".join(f"- {d}" for d in defauts_contrat))

    # Correctif 014f (20/11/2026) : protections mécaniques contre les deux
    # murs de 014e — (1) le « mur du contrat » : 3/3 soumissions parties
    # SANS contrat valide, tout le code exécuté est resté
    # EXECUTED_UNVALIDATED (0 EXPERIMENT_VALID possible) ; (2) le trou
    # « instructions vides » : la soumission #2 est partie sans aucune
    # tâche, le dev agent s'est servi et a recopié la soumission #1 octet
    # pour octet. Activées uniquement si la config du thème le demande
    # (soumettre_obligatoire / contrat_obligatoire) — les autres thèmes
    # (recherche-ia et son cron du lundi, forum, essai, mesia) gardent
    # l'ancien comportement. Les deux refus ont lieu AVANT consommation du
    # quota (sémantique : seul un appel atteignant le dev agent consomme).
    if (not str(arguments.get("instructions", "")).strip()
            and etat["config"]["forum"].get("soumettre_obligatoire")):
        # 24/11/2026 (missions 053-055, étape 2) : le Concepteur rédigeait le
        # CONTRAT mais laissait « instructions » VIDE — 4 refus en 055, et le
        # labo avait fini par croire que l'interface refusait les instructions
        # NON vides. Le contrat décrit l'expérience : il devient les
        # instructions (complétion mécanique, même esprit que contrat_auto)
        # — le refus ne subsiste que si les DEUX sont vides.
        if str(contrat or "").strip():
            arguments["instructions"] = (
                "Implémenter le contrat d'expérience suivant :\n\n"
                + str(contrat).strip())
        else:
            emettre(etat, "soumission_refusee_vide", agent=agent["nom"], tour=tour,
                    raisons=["instructions vides"])
            return ("[SOUMISSION REFUSÉE — INSTRUCTIONS VIDES] " + texte_quota() +
                    " — décrivez la tâche de développement (instructions non "
                    "vides) ; quota inchangé.")
    if not contrat and etat["config"]["forum"].get("contrat_obligatoire"):
        if etat.get("contrat_canonique"):
            contrat = etat["contrat_canonique"]
            contrat_auto = True
        else:
            emettre(etat, "soumission_refusee_contrat", agent=agent["nom"], tour=tour,
                    raisons=["contrat obligatoire et aucun contrat canonique "
                             "disponible en config"])
            return ("[SOUMISSION REFUSÉE — CONTRAT OBLIGATOIRE] " + texte_quota() +
                    " — cette mission exige un contrat d'expérience en 10 points : "
                    "fournissez l'argument contrat (quota inchangé).")

    # 30/11/2026 (076 : exp 230/231, 8e tentative) : dimensionner le plan
    # AVANT le développement — un plan au-delà du plafond était tronqué en
    # silence APRÈS le travail du dev-agent, et le vérificateur bloquait sur
    # les valeurs jamais lancées (EXPERIMENT_INVALID certain). Refus sans
    # consommation, même sémantique que les autres refus avant développement.
    if contrat:
        refus_plan = _refus_plan_au_dela_du_plafond(
            contrat, origine="canonique" if contrat_auto else "agent")
        if refus_plan:
            emettre(etat, "soumission_refusee_plan", agent=agent["nom"], tour=tour,
                    raisons=[refus_plan[:400]])
            signature = json.dumps(contrat, sort_keys=True, default=str)
            identique = etat.get("dernier_plan_refuse") == signature
            etat["dernier_plan_refuse"] = signature
            prefixe = ("[REFUS IDENTIQUE AU PRÉCÉDENT] même contrat, même plan "
                       "au-delà du plafond — il sera refusé tant qu'il n'est "
                       "pas réduit.\n" if identique else "")
            return (prefixe
                    + "[SOUMISSION REFUSÉE — PLAN D'EXÉCUTIONS AU-DELÀ DU PLAFOND] "
                    + refus_plan + f" — {texte_quota()} (quota inchangé).")

    correction = arguments.get("correction")
    if correction is not None:
        if not isinstance(correction, dict) or not all(
                str(correction.get(champ, "")).strip()
                for champ in ("cause", "correction", "trace")):
            emettre(etat, "soumission_refusee_correction", agent=agent["nom"],
                    tour=tour, raisons=["correction non documentée "
                                        "(cause/correction/trace requis)"])
            return ("[SOUMISSION REFUSÉE — CORRECTION NON DOCUMENTÉE] "
                    f"{texte_quota()} — une reprise déclarée comme correction "
                    "technique exige cause, correction et trace non vides "
                    "(quota inchangé).")
        if etat["corrections_utilisees"] >= corrections_max:
            emettre(etat, "soumission_refusee_correction", agent=agent["nom"],
                    tour=tour, raisons=[f"plafond de corrections atteint "
                                        f"({corrections_max}/{corrections_max})"])
            return ("[SOUMISSION REFUSÉE — PLAFOND DE CORRECTIONS ATTEINT] "
                    f"{texte_quota()} — au plus {corrections_max} corrections "
                    "techniques documentées par session (quota inchangé).")
        etat["corrections_utilisees"] += 1
    etat["soumissions_utilisees"] += 1
    emettre(etat, "soumission_comptee", agent=agent["nom"], tour=tour,
            soumissions_utilisees=etat["soumissions_utilisees"], quota=quota_max,
            correction=bool(correction))

    maintenant = datetime.datetime.now()
    horodatage = maintenant.strftime("%Y%m%d-%H%M%S") + f"-{maintenant.microsecond:06d}"
    dossier_travail = DOSSIER / "experiences_labo" / f"dev-{horodatage}"
    dossier_travail.mkdir(parents=True, exist_ok=True)
    # Le protocole d'évidence est mis à disposition DANS le dossier de travail
    # : l'agent de dev peut lire son API, et le code qu'il produit peut
    # l'importer à l'exécution (le backend le réinjecte aussi dans chaque
    # dossier de run — cf. sandbox_experience.executer).
    (dossier_travail / "_labo.py").write_text(
        sandbox_experience.LABO_MODULE, encoding="utf-8")
    instructions = arguments.get("instructions", "")
    # Contraintes MÉCANIQUES du contrôle statique, transmises au dev agent
    # pour réduire la boucle de rejets constatée les 17-19/11/2026 (10+
    # rejets : chemins non littéraux, --out, import os, from _labo import...).
    instructions += ("\n\nCONTRAINTES MÉCANIQUES D'EXÉCUTION : écrire les artefacts "
                     "(metrics.json, courbes) dans le répertoire courant avec un chemin "
                     "littéral ('metrics.json') ou os.path.join de littéraux — PAS "
                     "d'argument --out ni de chemin stocké dans une variable (refusés "
                     "par le contrôle statique) ; importer _labo tel quel "
                     "(`import _labo` puis _labo.phase(...)), jamais "
                     "`from _labo import ...`."
                     # 02/12/2026 (défauts récurrents du dev-agent, exp 242/253/254) :
                     # deux consignes qui coûtent zéro et évitent une classe d'INVALID.
                     "\nÉCRITURE DE metrics.json : UNE SEULE opération — un seul "
                     "json.dump en mode 'w', JAMAIS en append (mode 'a') ni deux dump "
                     "successifs : un fichier contenant deux objets JSON est illisible "
                     "et rend l'expérience INVALIDE (vécu sur l'exp 254)."
                     "\nARCHIVAGE DES MÉTRIQUES : CHAQUE métrique attestée par "
                     "_labo.metrique('<nom>', v) doit AUSSI être écrite dans "
                     "metrics.json sous le MÊME nom exact — une métrique attestée "
                     "mais absente du fichier rend l'expérience INVALIDE (vécu sur "
                     "les exp 242 et 253).")
    if dossier_etat:
        # 16/12/2026 (déblocage Q4, I2(g)) : explique au dev-agent comment
        # utiliser le dossier d'état partagé — cf. _dossier_etat_partage.
        instructions += ("\n\nÉTAT PARTAGÉ ENTRE SOUMISSIONS (cle_etat="
                         f"{cle_etat!r}, hypothese_id="
                         f"{arguments.get('hypothese_id')}) : le dossier de "
                         "travail de CETTE exécution contient un sous-"
                         "dossier LITTÉRAL `etat/` (déjà créé) qui SURVIT "
                         "entre CET appel et une AUTRE soumission future "
                         "donnant la MÊME cle_etat et le même hypothese_id "
                         "— chaque soumission tourne dans un PROCESSUS OS "
                         "RÉEL séparé (bac à sable relancé à chaque fois) : "
                         "c'est le mécanisme à utiliser pour un vrai "
                         "redémarrage de processus entre deux phases (ex. "
                         "écrire `etat/checkpoint.npz` à la première "
                         "soumission, le relire à la seconde). Écrire/lire "
                         "avec un chemin LITTÉRAL ('etat/checkpoint.npz' ou "
                         "os.path.join('etat', 'checkpoint.npz')), JAMAIS un "
                         "nom construit dynamiquement — les chemins non "
                         "littéraux sont refusés par le contrôle statique. "
                         "Aucun argparse requis pour ce dossier. N'utilisez "
                         "JAMAIS subprocess pour ça — interdit, et inutile : "
                         "la séparation de processus est déjà garantie par "
                         "ce mécanisme.")
    if contrat:
        instructions += ("\n\nPROTOCOLE DE PREUVE (obligatoire, le code sera vérifié "
                         "mécaniquement contre le contrat) : importer _labo (fourni dans "
                         "le dossier de travail) ; déclarer chaque variable manipulée et "
                         "chaque témoin en argparse (--<nom>) et LIRE args.<nom> dans le "
                         "code ; attester l'ordre réel avec _labo.phase('nom') à chaque "
                         "transition ; attester chaque mesure avec _labo.metrique('nom', "
                         "valeur) et l'écrire aussi dans metrics.json ; _labo.graine(v) et "
                         "_labo.parametre('nom', valeur). Une phase déclarée mais non "
                         "attestée, un paramètre non lu, un témoin non exécuté, une "
                         "métrique mesurée au mauvais moment rendront l'expérience "
                         "EXPERIMENT_INVALID. "
                         "⚠ L'exécution principale est lancée SANS argument (le plan ne "
                         "fournit de paramètres qu'aux témoins/contrastes) : chaque "
                         "argument argparse doit avoir un default et le script doit "
                         "boucler lui-même sur sa grille de valeurs — un required=True "
                         "fait échouer l'exécution avant la première attestation.")
        # Correctif 076 (30/11/2026) : la guidance CLI (noms exacts de
        # variables/témoins) est désormais émise aussi pour un contrat
        # rédigé et validé par l'AGENT lui-même, pas seulement pour le
        # contrat imposé par l'opérateur — c'est le fossé contrat↔code
        # (014f/014g : l'agent écrit --mem, le dev agent écrit --witness)
        # qui bloquait la mission 076, pas l'absence de contrat_impose. À
        # ce point du code, `contrat` est TOUJOURS soit le contrat
        # canonique pré-validé, soit un contrat d'agent qui a déjà passé
        # valider_contrat sans échec (sinon la fonction serait déjà
        # sortie en erreur plus haut) — jamais un contrat non vérifié.
        instructions += _guidance_contrat_canonique(
            contrat, origine="canonique" if contrat_auto else "agent")
    # 24/11/2026 (étape 2, missions 053-058) : les GABARITS déposés par
    # l'opérateur dans pieces-labo/ sont fournis au dev agent comme CONTEXTE
    # (le labo les cite dans ses instructions — le code final reste écrit
    # par le dev agent et validé par le labo, jamais fourni tout fait).
    gabarits = [str(p) for p in sorted((DOSSIER / "pieces-labo").glob("GABARIT*.py"))
                if p.is_file()]
    contexte = str(arguments.get("contexte") or "").strip()[:8000]
    if contexte:
        instructions += ("\n\nCONTEXTE FOURNI PAR LE LABORATOIRE (il reflète "
                         "l'état réel des bancs et des règles — à respecter) :\n"
                         + contexte)
    spec_tache = sandbox_experience.SpecTache(
        instructions=instructions, dossier_travail=dossier_travail,
        fichiers_contexte=gabarits,
        budget_usd=etat["config"]["forum"].get("budget_dev_agent_usd", 0.5),
        # 900 s : un run deepseek réellement complet prend 3-10 min (014d :
        # 300 s tuait le run 63832af0 au step 23, en plein travail). La grâce
        # « stop » conclut les runs normaux bien avant ; ce mur n'est que le
        # pire cas, partagé sur l'ensemble des tentatives d'une soumission.
        timeout_s=etat["config"]["forum"].get("dev_agent_timeout_s", 900))
    resultat_tache = dev_agent.soumettre(spec_tache)
    if not resultat_tache.succes:
        return _echec_infrastructure(
            etat, agent, tour,
            f"[DÉVELOPPEMENT ÉCHOUÉ] {resultat_tache.erreur or '(sans détail)'} "
            f"— {texte_quota()}")

    fichiers_py = [f for f in resultat_tache.fichiers_modifies
                   if str(f).endswith(".py") and Path(f).name != "_labo.py"]
    if not fichiers_py:
        return _echec_infrastructure(
            etat, agent, tour,
            f"[DÉVELOPPEMENT SANS CODE EXÉCUTABLE] aucun fichier .py produit "
            f"— {texte_quota()}")
    violations = []
    for f in fichiers_py:
        code = Path(f).read_text(encoding="utf-8")
        ok, raisons = sandbox_experience.valider_code_candidat(code, dossier_travail)
        if not ok:
            violations.append(f"{f} : {'; '.join(raisons)}")
    if violations:
        emettre(etat, "code_candidat_rejete", agent=agent["nom"], tour=tour,
                raisons=violations)
        return ("[CODE REJETÉ PAR LE CONTRÔLE MÉCANIQUE] " + " | ".join(violations)
                + f" — {texte_quota()}")

    code_principal = Path(fichiers_py[0]).read_text(encoding="utf-8")
    plan, tronque = _plan_executions_contractuelles(contrat, {}) if contrat else ([{}], False)
    # Mission 014 : vérification PRÉALABLE de compatibilité plan↔script
    # (le défaut exact des 10/10 échecs de 013) — refus AVANT toute
    # exécution, aucune tentative consommée, aucun dossier de run créé.
    ok_lancable, raisons_lancable, _incertain = (
        sandbox_experience.verifier_lancabilite_plan(code_principal, plan))
    if not ok_lancable:
        emettre(etat, "soumission_incompatible", agent=agent["nom"], tour=tour,
                raisons=raisons_lancable)
        return ("[CODE NOUVEAU — PLAN INCOMPATIBLE AVEC LE SCRIPT — AUCUNE "
                "EXÉCUTION LANCÉE] " + " | ".join(raisons_lancable) +
                "\nCorrigez le code (chaque argument argparse doit avoir un "
                "default ; l'exécution principale est lancée SANS argument et "
                "les témoins/contrastes avec UN SEUL paramètre) ou le contrat, "
                "puis resoumettez. Aucune tentative d'exécution n'a été "
                f"consommée — {texte_quota()}")
    dossier_sortie = dossier_travail / "sortie"
    backend = etat.get("backend_execution") or sandbox_experience.ExecutionLocaleBubblewrap()
    # 09/12/2026 (réorientation A/B) : quand un prototype permanent existe,
    # son code de référence est fourni AU BANC sous le nom code_proto.py
    # (spec.fichiers + contexte du dev-agent) — c'est le canal d'observation
    # du prototype en régime A/B : `import code_proto`, interface canonique.
    # importlib reste interdit ; le module est écrit par le backend, jamais
    # importé d'ailleurs.
    fichiers_banc = {}
    code_proto_chemin = (DOSSIER / "prototypes" / "memoire-test" / "code.py")
    if (etat["config"]["forum"].get("prototypes")
            and code_proto_chemin.is_file()):
        fichiers_banc["code_proto.py"] = code_proto_chemin.read_text(
            encoding="utf-8")
        (dossier_travail / "code_proto.py").write_text(
            fichiers_banc["code_proto.py"], encoding="utf-8")
        gabarits = list(gabarits) + [str(dossier_travail / "code_proto.py")]
        instructions += ("\n\nPROTOTYPE PERMANENT : le module `code_proto` "
                         "(le code de la référence courante du prototype "
                         "memoire-test, fourni dans le contexte) peut être "
                         "importé par le banc via `import code_proto` — "
                         "interface canonique creer/apprendre/repondre/"
                         "etat_vers/etat_depuis. C'est le canal officiel "
                         "pour OBSERVER le prototype (régime A/B) ; "
                         "importlib ou tout chargement dynamique reste "
                         "interdit. Pour piloter une variable d'étude lue "
                         "par le module (ex. MEMOIRE_TEST_CAPACITE), poser "
                         "os.environ AVANT l'import, dans le main (jamais "
                         "au niveau module).")
    # 24/11/2026 (demande Christophe : « une vérification des paramètres
    # avant exécution ? ») : SONDE — UNE exécution réelle AVANT le plan,
    # pour vérifier l'interface à l'exécution (démarrage, paramètres par
    # défaut, production de metrics.json). Échec = refus SANS consommation
    # du plan (le défaut exact des 220/221 : découvert après exécution).
    # Config-gated (sonde_execution) : les thèmes/tests sans la clé gardent
    # l'ancien chemin.
    if etat["config"]["forum"].get("sonde_execution"):
        try:
            # 30/11/2026 (076 4e tentative, exp 229) : la sonde écrivait dans
            # dossier_sortie / "_sonde" — mkdir(parents=True) créait `sortie/`
            # AU PASSAGE, puis l'exécution principale (i=0) faisait
            # mkdir(exist_ok=False) sur `sortie/` → FileExistsError
            # SYSTÉMATIQUE avec sonde_execution: true : principal en échec,
            # succes=0/non_verifiee au registre, zéro vérification, et les
            # runs secondaires (sortie/run_*) invisibles de lire_resultats
            # qui ne lit que sortie/metrics.json. La sonde vit désormais à
            # côté du dossier de résultat, jamais dedans.
            # 30/11/2026 (même enquête exp 229) : le plan de la sonde était
            # [{"principal": True}] — la clé de MARQUAGE du plan partait
            # comme paramètre CLI (« --principal True », argparse
            # unrecognized arguments) : le marquage est fait par l'index
            # i == 0 dans _executer_plan_experiences, jamais par une clé du
            # dict de paramètres. La sonde est l'exécution principale avec
            # SES paramètres par défaut, donc [{}].
            sondes = _executer_plan_experiences(
                backend,
                lambda dossier, params: sandbox_experience.SpecExperience(
                    origine="nouveau", dossier_sortie=dossier, code=code_principal,
                    parametres=params, fichiers=fichiers_banc),
                [{}], dossier_travail / "_sonde")
            sonde = next(iter(sondes), None)
        except Exception:  # noqa: BLE001
            sonde = None
        if not sonde or not sonde.get("succes"):
            detail = ((sonde or {}).get("stderr") or "").strip()[-400:]
            if not detail:
                # 15/12/2026 (mission 321) : sur un TIMEOUT du bac à sable,
                # le backend renvoie stderr="" et raisons_echec=
                # ["timeout dépassé (120s)"] — n'afficher que stderr donnait
                # « échec sans message » et cachait que le code avait juste
                # dépassé la limite de temps (les agents de 321 ont arrêté
                # de resoumettre sans savoir pourquoi).
                raisons = (sonde or {}).get("raisons_echec") or []
                detail = " ; ".join(
                    str(r).strip() for r in raisons if str(r).strip())[-400:]
            return (f"[SONDE ÉCHOUÉE — L'INTERFACE DU CODE NE FONCTIONNE PAS À "
                    f"L'EXÉCUTION] {detail or 'échec sans message'} — corrigez le "
                    f"code avant de soumettre ; AUCUNE exécution du plan n'a été "
                    f"consommée — {texte_quota()}")
    # 30/11/2026 (7e tentative 076, exp 230/231 : 9/10 exécutions réussies
    # mais succes=0) : le dev-agent s'AUTO-TESTE dans son dossier de travail
    # en lançant le script avec son --out par défaut (souvent « sortie »),
    # ce qui crée dossier_travail/sortie AVANT le labo — le backend exige
    # un dossier de résultat neuf (mkdir exist_ok=False) et le run
    # PRINCIPAL échouait en FileExistsError, seul contre les 9 runs
    # secondaires (sortie/run_*) qui, eux, avaient des noms neufs. On
    # ARCHIVE le dossier préexistant (les artefacts d'auto-test du dev
    # agent sont conservés), on ne l'écrase jamais.
    if dossier_sortie.exists():
        archive = dossier_sortie.with_name(
            f"sortie.avant-labo-{datetime.datetime.now():%Y%m%d-%H%M%S}")
        dossier_sortie.rename(archive)
    executions = _executer_plan_experiences(
        backend,
        lambda dossier, params: sandbox_experience.SpecExperience(
            origine="nouveau", dossier_sortie=dossier, code=code_principal,
            parametres=params, fichiers=fichiers_banc, dossier_etat=dossier_etat),
        plan, dossier_sortie)
    resultat_principal = next(e for e in executions if e.get("principal"))

    verdict = None
    if contrat and resultat_principal["succes"]:
        verdict = sandbox_experience.verifier_experience(
            contrat, resultat_principal["dossier"], code_principal, executions)

    hypothese_id = arguments.get("hypothese_id")
    # 014i (20/11/2026) : l'id d'expérience est CAPTURÉ (enregistrer_experience
    # le renvoie depuis ce correctif) pour figurer dans la réponse — les
    # agents de 014h tour 1 ont cherché le dossier par hash SHA et perdu le
    # tour au lieu de relire via lire_resultats(experience_id=...).
    experience_id = None
    if etat.get("registre_con") and hypothese_id:
        experience_id = registre.enregistrer_experience(
            etat["registre_con"], hypothese_id, campagne="labo_dev_agent",
            script=str(fichiers_py[0]), dossier_resultat=str(dossier_sortie),
            sha256_manifeste=resultat_principal["sha256_manifeste"],
            resume=f"code soumis par {agent['nom']} au tour {tour} : {arguments.get('justification', '')}",
            succes=resultat_principal["succes"], contrat=contrat,
            validite=(verdict["statut"] if verdict else (
                sandbox_experience.STATUT_EXECUTE_NON_VERIFIE
                if resultat_principal["succes"] else "non_verifiee")),
            verification=verdict)
    n_total = len(executions)
    n_succes = sum(1 for e in executions if e["succes"])
    emettre(etat, "developpement_execute", agent=agent["nom"], tour=tour,
            succes=resultat_principal["succes"], dossier=str(dossier_sortie),
            executions=f"{n_succes}/{n_total}")
    if not resultat_principal["succes"]:
        return (f"[CODE NOUVEAU — CONTRÔLE OK MAIS EXÉCUTION ÉCHOUÉE] "
                f"{'; '.join(resultat_principal['raisons_echec']) or resultat_principal['stderr'][-300:]}"
                f" — {texte_quota()}")
    ref = f"dossier : {dossier_sortie}"
    if experience_id is not None:
        ref += (f" — expérience id={experience_id} (relire les métriques "
                f"complètes : lire_resultats(experience_id={experience_id}) ; "
                f"code exécuté : ajouter voir_code=true)")
    base = (f"[CODE NOUVEAU EXÉCUTÉ] contrôle mécanique OK, bac à sable OK — "
            f"sortie (extrait) : {(resultat_principal.get('stdout') or '')[:500]} — "
            f"manifeste SHA256 : {resultat_principal['sha256_manifeste']} — {ref}\n"
            f"RAPPEL : ce résultat est DÉFINITIF pour cette soumission — le script n'est "
            f"PAS installé dans banc/ et ne sera JAMAIS trouvé par decrire_experience ni "
            f"demander_experience. Si vous voulez rejouer la même expérience, resoumettez "
            f"le même code via soumettre_developpement ; ne cherchez pas à l'appeler "
            f"autrement, et ne resoumettez pas sans paramètre ou code différent de ce qui "
            f"a déjà réussi ici.")
    if verdict:
        base += "\n" + _texte_verdict(verdict)
    elif tronque:
        base += ("\n[PLAN TRONQUÉ] le plafond d'exécutions par soumission a été atteint.")
    else:
        base += ("\n[EXÉCUTÉE SANS CONTRAT DE VALIDITÉ] enregistrée EXECUTED_UNVALIDATED : "
                 "ce résultat ne peut étayer AUCUNE conclusion scientifique (aucune "
                 "vérification de phases/paramètres/témoins/métriques n'a eu lieu).")
    base += "\n" + texte_quota()
    return base


def outil_proposer_hypothese(arguments, etat, agent, tour):
    """Seule façon pour une session d'ajouter une hypothèse AU NOM DU FORUM
    (origine_decision='forum') — jusqu'ici, enregistrer_hypothese n'était
    appelé que par l'opérateur (Claude/Codex) en dehors de toute session,
    jamais par un agent en tour de parole (18/11/2026, suite au constat que
    les hypothèses #1-10 de labo-autonome étaient TOUTES d'origine
    opérateur, aucune 'forum'). cycle_actuel vient de --mission-id (cf.
    main()) : sans lui, refuse plutôt que d'enregistrer sous un cycle
    inventé (fail closed)."""
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    # Anti-dispersion mécanique (20/11/2026, correctif 014f) : la mission
    # 014 interdit proposer_hypothese (« toute nouvelle hypothèse serait
    # une reformulation de 65/68 ») — en 014e, 133 hypothèses reformulées
    # ont brûlé les tours 1-6 malgré l'interdiction en prose. Activé par
    # interdire_proposer_hypothese dans la config du thème uniquement.
    if etat["config"]["forum"].get("interdire_proposer_hypothese"):
        emettre(etat, "hypothese_refusee_mission", agent=agent["nom"], tour=tour,
                raisons=["proposer_hypothese interdit par la mission"])
        return ("ERREUR : cette mission interdit proposer_hypothese — toute "
                "nouvelle hypothèse serait une reformulation hors périmètre. "
                "Testez l'hypothèse existante : soumettre_developpement ou "
                "demander_experience.")
    if etat.get("cycle_actuel") is None:
        return ("ERREUR : impossible de déterminer le cycle courant (session lancée sans "
                "--mission-id) — proposer_hypothese exige un numéro de cycle pour "
                "enregistrer l'hypothèse ; relancer la session avec --mission-id <NNN ou "
                "NNN-X>, ou demander à l'opérateur de le faire.")
    if not etat.get("registre_con"):
        return "ERREUR : registre scientifique indisponible sur ce thème."
    enonce = (arguments.get("enonce") or "").strip()
    if not enonce:
        return "ERREUR : enonce vide — formulez une hypothèse testable et falsifiable."
    hid = registre.enregistrer_hypothese(
        etat["registre_con"], cycle=etat["cycle_actuel"], enonce=enonce,
        mission_fichier=None, origine_decision="forum")
    emettre(etat, "hypothese_proposee", agent=agent["nom"], tour=tour,
            hypothese_id=hid, enonce=enonce,
            justification=arguments.get("justification", ""))
    return (f"[HYPOTHÈSE ENREGISTRÉE] id={hid}, cycle={etat['cycle_actuel']}, "
            f"origine=forum — utilisez cet id avec demander_experience ou "
            f"soumettre_developpement pour la tester.")


def outil_proposer_enseignement(arguments, etat, agent, tour):
    """Mémoire méthodologique durable (18/11/2026, demande de Christophe) —
    distincte des hypothèses scientifiques : un enseignement porte sur LA
    MÉTHODE (ce qui a marché/échoué, une erreur à éviter), pas sur un
    mécanisme neuronal. Relu par les sessions futures via
    resume_enseignements() injecté dans system_prompt()."""
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    if not etat.get("registre_con"):
        return "ERREUR : registre scientifique indisponible sur ce thème."
    categorie = arguments.get("categorie", "")
    if categorie not in registre.CATEGORIES_ENSEIGNEMENT_VALIDES:
        return (f"ERREUR : categorie invalide {categorie!r}. Valeurs acceptées : "
                f"{sorted(registre.CATEGORIES_ENSEIGNEMENT_VALIDES)}")
    enonce = (arguments.get("enonce") or "").strip()
    provenance = (arguments.get("provenance") or "").strip()
    if not enonce or not provenance:
        return "ERREUR : enonce et provenance sont requis — un enseignement sans provenance n'est pas vérifiable."
    eid = registre.enregistrer_enseignement(
        etat["registre_con"], categorie=categorie, enonce=enonce, provenance=provenance,
        circonstances=arguments.get("circonstances"), origine_decision="forum",
        cycle=etat.get("cycle_actuel"))
    emettre(etat, "enseignement_propose", agent=agent["nom"], tour=tour,
            enseignement_id=eid, categorie=categorie, enonce=enonce)
    return (f"[ENSEIGNEMENT ENREGISTRÉ] id={eid}, catégorie={categorie} — sera relu par "
            f"les sessions futures (niveau de validation initial : observation_isolee).")


def _protocole_reel(dossier_resultat):
    """Lit les artefacts RÉELS d'une expérience et en extrait le protocole
    effectivement exécuté (mission 015 §3.1) : nombre d'enregistrements,
    grille des valeurs contrastées, graines indépendantes, témoins exécutés,
    métriques présentes. Jamais une lecture du contrat (ce que l'expérience
    PRÉTENDAIT faire) : les quatre expériences 66-69 ont le même contrat
    imposé mais des grilles réelles de 2 à 5 points — c'est précisément la
    différence que les agents de 014i n'ont pas pu voir."""
    info = {"enregistrements": 0, "grille": [], "graines": 0,
            "temoins": [], "metriques": []}
    try:
        chemin = Path(dossier_resultat or "")
        fichier = chemin / "metrics.json"
        if not fichier.is_file():
            return info
        brut = json.loads(fichier.read_text(encoding="utf-8")[:5_000_000])
    except (OSError, json.JSONDecodeError, ValueError):
        return info
    # 30/11/2026 (exp 234) : lecteur d'enregistrements partagé avec le
    # vérificateur et lire_resultats — conditions/records restent
    # prioritaires ; un metrics.json par « lignes » n'est plus vu vide.
    _cle_recs, recs = sandbox_experience.enregistrements_metrics(brut)
    if not recs:
        if isinstance(brut, dict):
            info["metriques"] = sorted(k for k, v in brut.items()
                                       if isinstance(v, (int, float, list)))
        return info
    info["enregistrements"] = len(recs)
    premier = recs[0]
    for champ in ("a", "recouvrement", "overlap"):
        if champ in premier:
            info["grille"] = sorted({r.get(champ) for r in recs}, key=str)
            break
    for champ in ("seed", "graine"):
        if champ in premier:
            info["graines"] = len({r.get(champ) for r in recs})
            break
    for champ in ("temoin", "witness", "condition"):
        if champ in premier:
            info["temoins"] = sorted({str(r.get(champ)) for r in recs})
            break
    info["metriques"] = sorted(
        k for k, v in premier.items()
        if isinstance(v, (int, float)) and not isinstance(v, bool)
        and k not in ("a", "seed", "graine"))
    return info


def _motif_invalidite(verification_json):
    """Motif court d'une expérience non valide — §3.1 exige qu'elle reste
    VISIBLE avec sa raison, sans pouvoir servir de preuve de résultat."""
    try:
        v = json.loads(verification_json) if verification_json else None
    except (TypeError, json.JSONDecodeError):
        return ""
    if not v:
        return ""
    bloques = [c for c in v.get("controles") or []
               if c.get("resultat") == "BLOQUE"]
    if not bloques:
        return ""
    return "; ".join(f"{c.get('nom')} : {str(c.get('detail'))[:90]}"
                     for c in bloques[:3])


def _note_reverification(verification_json):
    """30/11/2026 : une expérience dont le verdict mécanique a été corrigé
    par l'opérateur (re-vérification TRACÉE dans verification.reverification
    — exp 234 : lecteur d'artefacts corrigé) le DIT là où les agents lisent
    son statut. Un statut qui change entre deux sessions sans raison visible
    serait, à juste titre, une anomalie à leurs yeux. "" si aucune."""
    try:
        v = json.loads(verification_json) if verification_json else None
    except (TypeError, json.JSONDecodeError):
        return ""
    r = v.get("reverification") if isinstance(v, dict) else None
    if not isinstance(r, dict):
        return ""
    return (f"re-vérifiée le {str(r.get('date', ''))[:10]} par "
            f"{r.get('par', '?')} (ancien statut {r.get('ancien_statut', '?')}) : "
            f"{str(r.get('raison', ''))[:240]}")


STATUTS_HYPOTHESE_TRANCHES = {"confirmee", "refutee", "retractee"}


def _refus_rattachement_tranche(arguments, etat, agent, tour):
    """30/11/2026 (076, 9e tentative, exp 234) : le Concepteur a rattaché sa
    soumission à l'hypothèse 195 — cycle 71, DÉJÀ confirmée, fil principal
    clos — au lieu de 211, l'hypothèse du cycle 76 qu'il venait d'enregistrer.
    Conséquences : expérience invisible de inventaire_experiences(cycle=76) et
    comptée au gate pour 195 seulement. Rattacher à une hypothèse OUVERTE d'un
    cycle antérieur reste normal (228 testait en 073 l'hypothèse 195 proposée
    en 071) : seul le cas « autre cycle ET hypothèse déjà tranchée » est
    refusé — gratuitement, jamais définitivement (rattachement_hors_cycle=true
    pour une réplication voulue). None si rien à redire."""
    cycle = etat.get("cycle_actuel")
    con = etat.get("registre_con")
    hid = arguments.get("hypothese_id")
    if (cycle is None or con is None or not hid
            or arguments.get("rattachement_hors_cycle") is True):
        return None
    try:
        ligne = con.execute("SELECT cycle, statut FROM hypotheses WHERE id = ?",
                            (int(hid),)).fetchone()
        du_cycle = [r[0] for r in con.execute(
            "SELECT id FROM hypotheses WHERE cycle = ? AND statut NOT IN "
            "('confirmee', 'refutee', 'retractee') ORDER BY id DESC LIMIT 8",
            (int(cycle),))]
    except Exception:  # noqa: BLE001 — garde facultative, jamais bloquante à tort
        return None
    if (not ligne or ligne[0] is None or int(ligne[0]) == int(cycle)
            or ligne[1] not in STATUTS_HYPOTHESE_TRANCHES):
        return None
    emettre(etat, "rattachement_refuse", agent=agent["nom"], tour=tour,
            hypothese_id=int(hid), cycle_hypothese=ligne[0], statut=ligne[1],
            cycle_session=cycle)
    ouvertes = ", ".join(str(i) for i in du_cycle) or "aucune — proposer_hypothese d'abord"
    return (f"[RATTACHEMENT REFUSÉ — HYPOTHÈSE DÉJÀ TRANCHÉE D'UN AUTRE CYCLE] "
            f"l'hypothèse {hid} appartient au cycle {ligne[0]} et elle est déjà "
            f"« {ligne[1]} » ; la session est au cycle {cycle}. Ainsi rattachée, "
            f"l'expérience serait invisible de inventaire_experiences(cycle={cycle}) "
            f"et ne compterait au gate QUE pour l'hypothèse {hid}, jamais pour les "
            f"hypothèses ouvertes de ce cycle ({ouvertes}). Si l'expérience teste "
            f"l'une d'elles, resoumettez avec son id ; si le rattachement à {hid} "
            f"est voulu (réplication d'un résultat tranché), ajoutez "
            f"rattachement_hors_cycle=true. Rien n'a été consommé (quota inchangé).")


def _note_experiences_hors_cycle(con, cycle):
    """30/11/2026 (076, 10e tentative) : l'exp 234 — 1re EXPERIMENT_VALID
    sur le bras à contenu nul, soumise PENDANT la mission 076 — était
    rattachée à l'hypothèse 195 (cycle 71) : invisible de
    inventaire_experiences(cycle=76), et toute la 10e session a conclu
    « aucune VALID du cycle 76 ». Avec un filtre de cycle, on signale les
    expériences enregistrées depuis le début de ce cycle (création de sa
    1re hypothèse) mais rattachées à une hypothèse d'un AUTRE cycle — sans
    rien réattribuer : le rattachement reste celui choisi au registre."""
    try:
        c = int(cycle)
        debut = con.execute("SELECT MIN(cree_le) FROM hypotheses WHERE cycle = ?",
                            (c,)).fetchone()[0]
        if not debut:
            return ""
        autres = con.execute(
            "SELECT e.id, e.hypothese_id, h.cycle, e.validite FROM experiences e "
            "JOIN hypotheses h ON h.id = e.hypothese_id "
            "WHERE h.cycle != ? AND e.cree_le >= ? ORDER BY e.id DESC LIMIT 20",
            (c, debut)).fetchall()
    except Exception:  # noqa: BLE001 — note facultative, jamais bloquante
        return ""
    if not autres:
        return ""
    return (f"[AUTRES CYCLES, MÊME PÉRIODE] expérience(s) enregistrée(s) depuis le "
            f"début du cycle {c} mais rattachée(s) à une hypothèse d'un AUTRE cycle "
            f"— donc absente(s) de ce filtre : "
            + "; ".join(f"{i} (hyp {h}, cycle {hc}, {v})" for i, h, hc, v in autres)
            + " — relire : lire_resultats(experience_id=N), ou l'inventaire sans "
              "filtre de cycle.")


def outil_inventaire_experiences(arguments, etat, agent, tour):
    """Inventaire À JOUR de toutes les expériences du registre, avec leur
    protocole RÉEL (mission 015 §3.1, cause racine de 014i : aucun outil ne
    permettait de découvrir les expériences — les agents ne pouvaient lire
    que celles dont un identifiant leur était parvenu par la mémoire longue).

    Lecture seule, issue du registre et des artefacts, jamais d'une liste
    rédigée à la main. Les expériences invalides restent listées avec leur
    motif : elles documentent ce qui a échoué sans pouvoir étayer un
    résultat (seules les EXPERIMENT_VALID le peuvent, cf. I8)."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("inventaire_experiences")):
        return "ERREUR : inventaire des expériences non activé sur ce thème."
    if not etat.get("registre_con"):
        return "ERREUR : registre scientifique indisponible sur ce thème."
    # ⚠ Par défaut : TOUS les cycles. Un filtre sur le cycle de la session
    # serait un piège exact (trouvé le 20/11/2026 en testant l'outil contre
    # le registre réel) : les quatre expériences EXPERIMENT_VALID des 014g-h
    # sont rattachées à l'hypothèse 65, qui appartient au cycle 12 — une
    # session de cycle 15 ne les aurait JAMAIS vues, et l'outil censé
    # corriger l'aveuglement de 014i l'aurait reproduit. Le filtre reste
    # disponible, mais il faut le demander explicitement.
    cycle = arguments.get("cycle")
    try:
        limite_inv = int(arguments.get("limite") or 100)
        lignes = registre.lister_experiences(
            etat["registre_con"], cycle=cycle, limite=limite_inv)
    except Exception as e:  # registre illisible : dire pourquoi, ne pas mentir
        return f"ERREUR : inventaire indisponible ({e})."
    note_autres = (_note_experiences_hors_cycle(etat["registre_con"], cycle)
                   if cycle is not None else "")
    if not lignes:
        return ("[INVENTAIRE EXPÉRIMENTAL] aucune expérience enregistrée pour "
                f"{'le cycle ' + str(cycle) if cycle else 'ce registre'} — "
                "rien à relire ; une expérience doit d'abord être exécutée."
                + ("\n" + note_autres if note_autres else ""))
    tronque = (len(lignes) >= int(arguments.get("limite") or 100)
                and arguments.get("limite") is not None)
    entete = ["[INVENTAIRE EXPÉRIMENTAL — registre + artefacts réels, lecture seule]",
              f"{len(lignes)} expérience(s)"
              + (f" du cycle {cycle}" if cycle else " (tous cycles)")
              + " — du plus récent au plus ancien.",
              "Seules les EXPERIMENT_VALID peuvent étayer une conclusion (I8) ; "
              "les autres sont listées avec leur motif, à titre documentaire.",
              "Relire les mesures : lire_resultats(experience_id=N) ; "
              "le code exécuté : lire_resultats(experience_id=N, voir_code=true) ; "
              "le détail par graine : lire_resultats(experience_id=N, par_graine=true).",
              "",
              "id | statut | hyp | protocole | grille | graines | témoins | "
              "métriques | code | résultats"]
    if tronque:
        entete.append("[INVENTAIRE TRONQUÉ] la limite d'affichage est atteinte — "
                      "des expériences plus anciennes peuvent exister ; le "
                      "registre reste la référence (utilisez limite= pour "
                      "élargir).")
    for d in lignes:
        p = _protocole_reel(d.get("dossier_resultat"))
        try:
            code = str(Path(d.get("script") or "").relative_to(DOSSIER))
        except (ValueError, TypeError):
            code = str(d.get("script") or "—")
        try:
            res = str(Path(d.get("dossier_resultat") or "").relative_to(DOSSIER))
        except (ValueError, TypeError):
            res = str(d.get("dossier_resultat") or "—")
        ligne = " | ".join([
            str(d.get("id")),
            str(d.get("validite") or "non_verifiee"),
            str(d.get("hypothese_id")),
            f"{p['enregistrements']} enreg.",
            (", ".join(str(v) for v in p["grille"]) or "—"),
            str(p["graines"] or "—"),
            (", ".join(p["temoins"]) or "—"),
            (", ".join(p["metriques"][:6]) or "—"),
            code, res])
        entete.append(ligne)
        if d.get("validite") != sandbox_experience.STATUT_EXPERIENCE_VALIDE:
            motif = _motif_invalidite(d.get("verification"))
            if motif:
                entete.append(f"    ↳ motif de non-validité : {motif}")
        note_rev = _note_reverification(d.get("verification"))
        if note_rev:
            entete.append(f"    ↳ {note_rev}")
    if note_autres:
        entete += ["", note_autres]
    emettre(etat, "inventaire_consulte", agent=agent["nom"], tour=tour,
            cycle=cycle, experiences=len(lignes))
    return "\n".join(entete)


def outil_resoudre_inference(arguments, etat, agent, tour):
    """Résout une inférence du registre de session (mission 015 §4.3).

    Deux défauts symétriques observés en 014g/014h/014i : (a) une inférence
    dont la correction était ÉTABLIE en session continuait de bloquer le
    gate jusqu'à la fin (l'inférence « l'absence de table KV dans
    protection_apprise.py prouve que l'expérience 68 n'a pas de mémoire »
    a été réfutée au tour 3 par une preuve d'outil, et figurait encore
    parmi les inférences non résolues du gate final) ; (b) à l'inverse,
    rien ne doit permettre de faire taire une objection décisive pour
    obtenir un PASS — d'où les garde-fous de `resoudre_inference` : raison
    obligatoire, preuve contradictoire exigée pour « refutee »,
    identifiant de remplacement exigé pour « remplacee ». Une inférence
    résolue reste dans le rapport avec son état et sa raison."""
    if not etat["config"]["forum"].get("resoudre_inference"):
        return "ERREUR : résolution d'inférence non activée sur ce thème."
    registre_inf = etat.get("registre_inferences") or []
    if not registre_inf:
        return ("ERREUR : aucune inférence enregistrée dans cette session — "
                "rien à résoudre.")
    inference_id = (arguments.get("inference_id") or "").strip()
    if not inference_id:
        ouvertes = [i.get("id") for i in registre_inf
                    if model_canonique.etat_inference(i) == "ouverte"]
        return ("ERREUR : inference_id requis. Inférences encore ouvertes : "
                + (", ".join(str(o) for o in ouvertes) or "(aucune)"))
    ok, resultat = model_canonique.resoudre_inference(
        registre_inf, inference_id,
        arguments.get("etat"), arguments.get("raison"),
        preuves=arguments.get("preuves"),
        preuves_contraires=arguments.get("preuves_contraires"),
        remplace_par=arguments.get("remplace_par"),
        perimetre=arguments.get("perimetre"),
        niveau_preuve=arguments.get("niveau_preuve", "agrege"),
        agent=agent["nom"])
    if not ok:
        return f"[RÉSOLUTION REFUSÉE] {resultat}"
    emettre(etat, "inference_resolue", agent=agent["nom"], tour=tour,
            inference_id=inference_id,
            etat_resolution=resultat.get("etat_resolution"),
            raison=resultat.get("resolution_raison", "")[:300])
    return (f"[INFÉRENCE RÉSOLUE] {inference_id} → "
            f"{resultat.get('etat_resolution')} — elle ne bloque plus le gate "
            f"et reste consignée au rapport avec sa raison"
            + (f" ; remplacée par {resultat.get('remplace_par')}"
               if resultat.get("remplace_par") else "") + ".")


def _noter_lecture(etat, experience_id, mode):
    """Trace les expériences RÉELLEMENT relues pendant la session (mission
    015 §3.2, enrichi en mission 017) : par expérience, les TYPES de lecture
    (agrégat / code exécuté / résultats par graine). Une consultation
    d'inventaire n'est PAS une lecture ; une lecture agrégée ne vaut pas une
    lecture du code ; le niveau de preuve exigé est celui que la mission
    déclare (couverture_preuves.preuve_requise)."""
    if experience_id is None:
        return
    try:
        fiche = etat.setdefault("lectures_preuves", {}).setdefault(
            int(experience_id), {"agregat": 0, "code": 0, "graine": 0})
        fiche[mode] = fiche.get(mode, 0) + 1
    except (TypeError, ValueError):
        pass


def outil_mettre_a_jour_synthese(arguments, etat, agent, tour):
    """Mise à jour des SYNTHÈSES VIVANTES par le labo (24/11/2026, demande
    Christophe : « ce document devrait être tenu à jour par le labo »).
    Le contenu complet remplace l'ancien ; la structure minimale est
    validée mécaniquement (jamais de contenu vide ni sans sections)."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("mettre_a_jour_synthese")):
        return "ERREUR : mise à jour des synthèses non activée sur ce thème."
    type_doc = arguments.get("type")
    contenu = (arguments.get("contenu") or "").strip()
    if type_doc not in ("technique", "banalisee"):
        return "ERREUR : type inconnu (technique ou banalisee)."
    if not (200 <= len(contenu) <= 30000):
        return (f"ERREUR : contenu de {len(contenu)} caractères hors bornes "
                "(200 à 30000).")
    # Validation de STRUCTURE minimale par type.
    if type_doc == "technique":
        # 24/11/2026 : le format demandé par Christophe — UN CHAPITRE PAR
        # STRUCTURE TESTÉE (au moins les quatre connues : tanh KV, linéaires
        # pilotes B/C, LIF 64, bancs historiques recherche-ia), chaque
        # chapitre = « Structure et fonctionnement » puis « Propriétés
        # testées et résultats ». Un cinquième chapitre (nouvelle structure)
        # est autorisé, pas un document sans chapitres.
        requis = ("## Chapitre 1", "## Chapitre 2", "## Chapitre 3",
                  "## Chapitre 4", "Structure et fonctionnement",
                  "Propriétés testées")
    else:
        requis = ("Ce qu'on a testé", "Ce qu'on a établi", "Ce qui reste ouvert")
    manquants = [r for r in requis if r not in contenu]
    if manquants:
        return ("ERREUR : structure incomplète — sections manquantes : "
                + ", ".join(manquants))
    racine = (DOSSIER / "pieces-labo").resolve()
    racine.mkdir(exist_ok=True)
    nom = ("SYNTHESE-TECHNIQUE.md" if type_doc == "technique"
           else "SYNTHESE-BANALISEE.md")
    # 24/11/2026 (question Christophe) : la réécriture remplace TOUT le
    # contenu — sans archive, une mise à jour qui perd un acquis serait
    # irréversible (et le prompt du superviseur dit « rien d'acquis n'est
    # jeté »). Copie horodatée de la version précédente AVANT écriture.
    cible = racine / nom
    if cible.is_file():
        horo = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        archives = racine / "archives-syntheses"
        archives.mkdir(exist_ok=True)
        (archives / f"{nom}.{horo}.md").write_bytes(cible.read_bytes())
    cible.write_text(contenu + "\n", encoding="utf-8")
    emettre(etat, "synthese_mise_a_jour", agent=agent["nom"], tour=tour,
            type=type_doc, longueur=len(contenu))
    return (f"[SYNTHÈSE MISE À JOUR] pieces-labo/{nom} "
            f"({len(contenu)} caractères, structure validée) — relisible par "
            f"lire_archives et sur la page (lien Synthèse).")


def outil_mettre_a_jour_programme(arguments, etat, agent, tour):
    """24/11/2026 (demande Christophe) : la GRILLE D'AVANCEMENT du programme
    est tenue PAR LE LABO (le superviseur la met à jour en fin de session),
    comme les synthèses — l'opérateur n'édite plus la grille. La section
    « Avancement du programme » du rapport lit ce fichier."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("mettre_a_jour_programme")):
        return "ERREUR : mise à jour de la grille non activée sur ce thème."
    contenu = (arguments.get("contenu") or "").strip()
    if not (200 <= len(contenu) <= 8000):
        return (f"ERREUR : contenu de {len(contenu)} caractères hors bornes "
                "(200 à 8000).")
    try:
        donnees = yaml.safe_load(contenu)
    except yaml.YAMLError as e:
        return f"ERREUR : YAML invalide ({e})."
    if not isinstance(donnees, dict):
        return "ERREUR : le document doit être un YAML (clés phase, axes)."
    phase = str(donnees.get("phase") or "").strip()
    axes = donnees.get("axes")
    if not phase or len(phase) > 200:
        return "ERREUR : clé « phase » absente, vide ou > 200 caractères."
    if not isinstance(axes, list) or not (1 <= len(axes) <= 12):
        return "ERREUR : « axes » doit être une liste de 1 à 12 entrées."
    statuts = ("clos", "en_cours", "ouvert")

    def verifier_axe(axe, chemin):
        if not isinstance(axe, dict):
            return f"ERREUR : {chemin} n'est pas un objet."
        nom = str(axe.get("nom") or "").strip()
        if not nom or len(nom) > 150:
            return f"ERREUR : {chemin}.nom absent, vide ou > 150 caractères."
        statut = axe.get("statut")
        if statut not in statuts:
            return f"ERREUR : {chemin}.statut doit être clos | en_cours | ouvert."
        verdict = str(axe.get("verdict") or "").strip()
        if len(verdict) > 500:
            return f"ERREUR : {chemin}.verdict > 500 caractères."
        sous = axe.get("sous_axes")
        if sous is not None:
            if not isinstance(sous, list) or not (1 <= len(sous) <= 12):
                return f"ERREUR : {chemin}.sous_axes doit être une liste de 1 à 12."
            for i, fiche in enumerate(sous):
                err = verifier_axe(fiche, f"{chemin}.sous_axes[{i}]")
                if err:
                    return err
        return None

    for i, axe in enumerate(axes):
        err = verifier_axe(axe, f"axes[{i}]")
        if err:
            return err
    chemin = DOSSIER / "serie" / "programme-avancement.yaml"
    chemin.parent.mkdir(parents=True, exist_ok=True)
    # 24/11/2026 : archivage horodaté de la grille précédente (même principe
    # que les synthèses — la réécriture remplace tout).
    if chemin.is_file():
        horo = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        archives = chemin.parent / "archives-programme"
        archives.mkdir(exist_ok=True)
        (archives / f"programme-avancement.{horo}.yaml"
         ).write_bytes(chemin.read_bytes())
    # 09/12/2026 (étape 3) : la clé d'AFFICHAGE posée par l'opérateur
    # (indicateur_etape) survit aux réécritures de la grille par le labo —
    # sans ça, une mise à jour du superviseur ferait revenir le pourcentage
    # global artificiel de l'étape close (objection O-2 de la méta 231).
    indicateur_preserve = None
    if chemin.is_file():
        try:
            ancienne = yaml.safe_load(chemin.read_text(encoding="utf-8"))
            indicateur_preserve = ancienne.get("indicateur_etape")
        except Exception:  # noqa: BLE001
            indicateur_preserve = None
    note_preservation = ""
    if indicateur_preserve and not donnees.get("indicateur_etape"):
        contenu = contenu.rstrip() + f"\nindicateur_etape: {indicateur_preserve}\n"
        note_preservation = f" (clé indicateur_etape conservée : {indicateur_preserve})"
    chemin.write_text(contenu + "\n", encoding="utf-8")
    emettre(etat, "programme_mis_a_jour", agent=agent["nom"], tour=tour,
            nb_axes=len(axes))
    return (f"[GRILLE D'AVANCEMENT MISE À JOUR] serie/programme-avancement.yaml "
            f"({len(axes)} axes, {len(contenu)} caractères, structure validée)"
            f"{note_preservation} "
            f"— la section « Avancement du programme » des prochains rapports "
            f"reflète cette grille.")


def outil_corriger_banc(arguments, etat, agent, tour):
    """25/11/2026 (demande Christophe) : le labo corrige LUI-MÊME ses bancs
    (étage « interface » des corrections — il détectait déjà, il peut
    désormais appliquer). Remplacement complet du fichier, validé
    mécaniquement : nom simple (anti-traversée), Python syntaxiquement
    valide, import _labo exigé, bornes, sauvegarde horodatée."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("corriger_banc")):
        return "ERREUR : correction de banc non activée sur ce thème."
    fichier = str(arguments.get("fichier") or "").strip()
    contenu = arguments.get("contenu") or ""
    if not fichier or "/" in fichier or "\\" in fichier or ".." in fichier:
        return "ERREUR : nom de fichier simple exigé (pas de chemin)."
    if not fichier.endswith(".py"):
        return "ERREUR : seul un fichier .py de banc/ peut être corrigé."
    if not (200 <= len(contenu) <= 50000):
        return (f"ERREUR : contenu de {len(contenu)} caractères hors bornes "
                "(200 à 50000).")
    cible = (DOSSIER / "banc" / fichier)
    creation = not cible.is_file()
    # 25/11/2026 (demande du labo en 065, motif (i)) : l'outil doit pouvoir
    # CRÉER un nouveau banc, pas seulement corriger un fichier existant —
    # le labo voulait déposer banc_quatre_bras.py dérivé du _candidat de 221.
    try:
        compile(contenu, fichier, "exec")
    except SyntaxError as e:
        return f"ERREUR : Python invalide — {e}."
    if "_labo" not in contenu:
        return ("ERREUR : le banc doit importer _labo "
                "(attestations de phases/métriques).")
    horo = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    (DOSSIER / "banc" / "archives").mkdir(exist_ok=True)
    if not creation:
        (DOSSIER / "banc" / "archives" / f"{fichier}.{horo}").write_bytes(
            cible.read_bytes())
    cible.write_text(contenu.rstrip() + "\n", encoding="utf-8")
    # 25/11/2026 (067, « disponible:false ») : un script CRÉÉ ici doit
    # entrer au registre des ajouts du manifeste, sinon decrire_experience
    # le déclare indisponible alors que le fichier existe.
    if creation:
        manifeste_banc.enregistrer(
            fichier,
            "créé par corriger_banc (le labo) — description à compléter par "
            "décision de session",
            DOSSIER / "banc" / "manifeste-ajouts.json")
    emettre(etat, "banc_corrige", agent=agent["nom"], tour=tour,
            fichier=fichier, longueur=len(contenu), creation=creation)
    return (f"[BANC {'CRÉÉ' if creation else 'CORRIGÉ'}] banc/{fichier} "
            f"({len(contenu)} caractères, Python valide"
            + (" ; version précédente archivée" if not creation else "")
            + ") — relire avec decrire_experience avant toute exécution.")


def outil_signaler_impasse(arguments, etat, agent, tour):
    """25/11/2026 (demande Christophe) : le labo signale une IMPASSE —
    incohérence prompt↔mission, exigence impossible, blocage qui empêche
    toute progression. L'impasse devient un incident STRUCTURÉ du rapport
    (visible de l'opérateur et des sessions suivantes) et un événement.
    Pour suspendre : terminer la contribution finale par DECISION ARRET
    avec le motif (l'enchaîneur arrête la chaîne)."""
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    nature = str(arguments.get("nature") or "").strip()
    detail = str(arguments.get("detail") or "").strip()
    natures = ("incoherence_prompt", "incoherence_mission",
               "exigence_impossible", "impasse_technique", "autre")
    if nature not in natures:
        return (f"ERREUR : nature inconnue — parmi "
                f"{', '.join(natures)}.")
    if len(detail) < 20:
        return ("ERREUR : detail exigé (au moins 20 caractères) : ce qui "
                "bloque, les textes en conflit, et ce qui débloquerait.")
    signaler_incident(etat, f"[IMPASSE SIGNALÉE — {nature}] {detail} "
                            f"(agent : {agent['nom']}, tour {tour})")
    emettre(etat, "impasse_signalee", agent=agent["nom"], tour=tour,
            nature=nature, detail=detail)
    return ("[IMPASSE ENREGISTRÉE] visible dans les incidents du rapport et "
            "dans le flux d'événements — si elle bloque toute progression, "
            "termine ta contribution finale par « DECISION ARRET : <motif> » "
            "pour suspendre la chaîne.")


def outil_signaler_soupcon_gate(arguments, etat, agent, tour):
    """05/12/2026 (demande Christophe) : un agent qui soupçonne un composant
    du gate d'erreur (ex. faux positif claims_experimentales — 7 vécus en
    réel) peut le SIGNALER — le système REJOUE le calcul déterministe sur
    l'extrait fourni (zéro LLM) et répond confirmé / non reproduit / non
    rejouable. Le verdict du gate n'est PAS modifié (fail closed) : le
    soupçon est consigné (événement + rapport) pour l'opérateur, et si le
    défaut bloque la mission, DECISION ARRET reste le chemin d'arrêt."""
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    composant = str(arguments.get("composant") or "").strip()
    extrait = str(arguments.get("extrait") or "").strip()
    raison = str(arguments.get("raison") or "").strip()
    if not composant:
        return ("ERREUR : composant exigé — nom du composant du gate mis en "
                "cause (ex. claims_experimentales, final_format, "
                "active_question_alignment, inference_validation).")
    if len(extrait) < 40:
        return ("ERREUR : extrait exigé (au moins 40 caractères) — le texte "
                "EXACT que tu estimes mal jugé, recopié tel quel.")
    if len(raison) < 20:
        return ("ERREUR : raison exigée (au moins 20 caractères) — pourquoi "
                "tu soupçonnes une erreur (ex. « le verbe porte sur le "
                "témoin 278, pas sur l'hypothèse »).")
    verdict, detail = model_canonique.rejouer_soupcon_gate(
        composant, extrait,
        hypotheses_valides=etat.get("hypotheses_avec_experience_valide"),
        experiences_valides=etat.get("experiences_valides"))
    etat.setdefault("soupcons_gate", []).append({
        "agent": agent["nom"], "tour": tour, "composant": composant,
        "extrait": extrait[:300], "raison": raison[:300], "rejeu": verdict})
    emettre(etat, "soupcon_gate", agent=agent["nom"], tour=tour,
            composant=composant, rejeu=verdict, extrait=extrait[:200],
            raison=raison[:200])
    return ("[SOUPÇON CONSIGNÉ] rejeu mécanique du composant « " + composant
            + " » sur ton extrait : " + verdict.upper() + " — " + detail
            + " Le soupçon est consigné pour l'opérateur (le verdict du "
            "gate n'est pas modifié automatiquement). Si le défaut bloque "
            "la mission, terminer la contribution finale par « DECISION "
            "ARRET : <motif> » pour suspendre la chaîne.")


def outil_lire_archives(arguments, etat, agent, tour):
    """Lecture des ARCHIVES du laboratoire (23/11/2026, certification 8/8) :
    documents opérateur copiés dans pieces-labo/ (rapports pilotes B/C,
    décisions). Lecture seule, anti-traversée, config-gated
    (lire_archives: true). C'est la surface qui rend les axes 2/3/7
    VÉRIFIABLES — le labo a refusé de certifier sans artefact relu."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("lire_archives")):
        return "ERREUR : lecture des archives non activée sur ce thème."
    racine = (DOSSIER / "pieces-labo").resolve()
    if not racine.is_dir():
        return "ERREUR : aucun dossier pieces-labo/ (aucune archive copiée)."
    nom = (arguments.get("fichier") or "").strip()
    if not nom:
        fichiers = sorted(
            p.name for p in racine.iterdir()
            if p.is_file() and p.suffix in (".md", ".txt"))
        if not fichiers:
            return "ERREUR : aucun document dans pieces-labo/."
        return ("[ARCHIVES DISPONIBLES] pieces-labo/ — "
                + " ; ".join(fichiers))
    chemin = (racine / nom).resolve()
    if not chemin.is_relative_to(racine):
        return ("ERREUR : fichier hors de pieces-labo/ refusé — la lecture "
                "est restreinte aux archives du laboratoire.")
    if not chemin.is_file():
        return f"ERREUR : archive introuvable : {nom} (voir la liste)."
    try:
        texte = chemin.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return f"ERREUR : archive illisible ({e})."
    emettre(etat, "archives_lues", agent=agent["nom"], tour=tour,
            fichier=nom)
    # 23/11/2026 (047) : 6000 caractères coupaient AVANT les lignes
    # DECISION des rapports — le labo jugeait des axes « non vérifiables »
    # parce que sa fenêtre de lecture s'arrêtait trop tôt. 30000 + décalage.
    decalage = 0
    try:
        decalage = max(0, int(arguments.get("decalage") or 0))
    except (TypeError, ValueError):
        decalage = 0
    limite = 30000
    morceau = texte[decalage:decalage + limite]
    tronque = decalage + limite < len(texte)
    entete = "[ARCHIVE RELUE — SOURCE CITABLE] pieces-labo/" + nom
    if decalage:
        entete += f" (à partir du caractère {decalage})"
    return (entete + "\n" + morceau
            + ("\n[... tronquée — " + str(len(texte) - decalage - limite)
               + " caractères restants ; relire avec decalage="
               + str(decalage + limite) + "]" if tronque else ""))


def outil_lire_resultats(arguments, etat, agent, tour):
    """Relecture des résultats archivés d'une expérience (20/11/2026,
    correctif 014h). Constat de la session 014g : les agents ne pouvaient
    PAS relire le metrics.json d'une expérience terminée (retour de
    soumettre_developpement tronqué à 500 car., expérience absente de
    banc/) — ils ont conclu « question non tranchée » au tour 8 alors que
    TROIS expériences EXPERIMENT_VALID existaient depuis le tour 1, en
    dissertant sur un summary.json incomplet produit par leur propre
    script. Ici : lecture SEULE du metrics.json du dossier de run,
    agrégée par condition (moyennes sur les répétitions, par combinaison
    des facteurs), avec la validité du registre rappelée — les chiffres
    renvoyés sont ceux des fichiers de preuve, citables tels quels (I1).
    Surface d'outil active seulement si le thème pose lire_resultats:
    true (labo-autonome ; recherche-ia et les autres thèmes gardent leur
    surface d'outils inchangée)."""
    if not (etat["config"]["forum"].get("outils_experimentaux")
            and etat["config"]["forum"].get("lire_resultats")):
        return "ERREUR : lecture des résultats non activée sur ce thème."
    experience_id = arguments.get("experience_id")
    dossier_arg = (arguments.get("dossier") or "").strip()
    validite, resume = None, None
    if experience_id is not None:
        if not etat.get("registre_con"):
            return "ERREUR : registre scientifique indisponible sur ce thème."
        ligne = etat["registre_con"].execute(
            "SELECT dossier_resultat, validite, resume, verification "
            "FROM experiences WHERE id = ?",
            (experience_id,)).fetchone()
        if ligne is None:
            return f"ERREUR : expérience id={experience_id} inconnue du registre."
        chemin = Path(ligne[0] or "")
        validite, resume = ligne[1], ligne[2]
        note_rev = _note_reverification(ligne[3])
        if note_rev:
            validite = f"{validite} [{note_rev}]"
    elif dossier_arg:
        if Path(dossier_arg).is_absolute():
            return ("ERREUR : dossier relatif attendu (sous experiences_labo/) — "
                    "pas un chemin absolu.")
        chemin = DOSSIER / dossier_arg
        # Mission 015 §3.2 : une relecture PAR CHEMIN doit compter comme
        # lecture de l'expérience correspondante (en 014i, le Documentaliste
        # citait le dossier, pas l'identifiant) — sinon la couverture des
        # preuves punirait une lecture réelle. Résolution par le registre.
        if etat.get("registre_con"):
            try:
                cible = str(chemin.resolve())
                for d in registre.lister_experiences(etat["registre_con"], limite=200):
                    dr = d.get("dossier_resultat") or ""
                    if dr and (str(Path(dr)) == cible
                               or str(Path(dr).parent) == cible):
                        experience_id = d["id"]
                        validite = d.get("validite")
                        note_rev = _note_reverification(d.get("verification"))
                        if note_rev:
                            validite = f"{validite} [{note_rev}]"
                        break
            except (OSError, ValueError, KeyError):
                pass
    else:
        return ("ERREUR : fournissez experience_id (registre) ou dossier "
                "(ex. experiences_labo/dev-20261120-081038).")
    # Anti-traversée : le dossier résolu doit rester sous experiences_labo/.
    racine = (DOSSIER / "experiences_labo").resolve()
    try:
        chemin_resolu = chemin.resolve()
    except OSError:
        return f"ERREUR : dossier illisible : {chemin}"
    if not chemin_resolu.is_relative_to(racine):
        return ("ERREUR : dossier hors de experiences_labo/ refusé — la lecture "
                "est restreinte aux dossiers d'expériences du laboratoire.")
    if not chemin_resolu.is_dir():
        return f"ERREUR : dossier introuvable : {chemin_resolu}"
    fichier = chemin_resolu / "metrics.json"
    if not fichier.is_file() and (chemin_resolu / "sortie" / "metrics.json").is_file():
        chemin_resolu = chemin_resolu / "sortie"
        fichier = chemin_resolu / "metrics.json"
    if not fichier.is_file():
        return (f"ERREUR : aucun metrics.json dans {chemin_resolu} — seuls les "
                "dossiers de run (principale / sortie) sont relisibles.")
    # 014i (20/11/2026) : voir_code — relit le CODE EXÉCUTÉ du run
    # (_candidat.py, la copie réellement passée au bac à sable). Démontré en
    # 014h : sans cela, les agents vérifiaient I4/I6 sur protection_apprise.py
    # (le mauvais fichier, dans banc/) et concluaient « non vérifié ≠ violé »
    # pendant six tours.
    if arguments.get("voir_code"):
        candidat = chemin_resolu / "_candidat.py"
        if not candidat.is_file() and (chemin_resolu / "sortie" / "_candidat.py").is_file():
            candidat = chemin_resolu / "sortie" / "_candidat.py"
        if not candidat.is_file():
            autres = [p for p in chemin_resolu.glob("*.py") if p.name != "_labo.py"]
            candidat = autres[0] if len(autres) == 1 else candidat
        if not candidat.is_file():
            return (f"ERREUR : aucun code exécuté relisible dans {chemin_resolu} "
                    "(ni _candidat.py ni un unique .py à la racine du dossier).")
        try:
            code = candidat.read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            return f"ERREUR : code illisible ({e})."
        entete_code = [f"[CODE EXÉCUTÉ RELU] {candidat} ({len(code)} caractères"
                       + (", tronqué à 8000" if len(code) > 8000 else "") + ")"]
        if experience_id is not None:
            entete_code.append(f"expérience id={experience_id} — validité registre : "
                               f"{validite}")
        entete_code.append(code[:8000])
        _noter_lecture(etat, experience_id, "code")
        emettre(etat, "resultats_lus", agent=agent["nom"], tour=tour,
                experience_id=experience_id, dossier=str(chemin_resolu),
                enregistrements=0, voir_code=True)
        return "\n".join(entete_code)
    # 23/11/2026 (série 025-027) : option series — relit les SÉRIES
    # archivées (_labo_series.jsonl, cf. _labo.serie) : identité des
    # prédictions par exemple. Sans cette porte, les agents ne peuvent
    # jamais voir les vecteurs archivés (une MSE agrégée ne suffit pas).
    if arguments.get("series"):
        fichier_series = chemin_resolu / "_labo_series.jsonl"
        if (not fichier_series.is_file()
                and (chemin_resolu / "sortie" / "_labo_series.jsonl").is_file()):
            fichier_series = chemin_resolu / "sortie" / "_labo_series.jsonl"
        if not fichier_series.is_file():
            return (f"ERREUR : aucune série archivée dans {chemin_resolu} "
                    "(fichier _labo_series.jsonl absent — vérifiez que le "
                    "script du run a appelé _labo.serie).")
        try:
            lignes_series = [json.loads(l) for l in
                             fichier_series.read_text(
                                 encoding="utf-8").splitlines() if l.strip()]
        except (OSError, json.JSONDecodeError) as e:
            return f"ERREUR : _labo_series.jsonl illisible ({e})."
        nom_serie = arguments["series"]
        if isinstance(nom_serie, str):
            lignes_series = [l for l in lignes_series
                             if l.get("nom") == nom_serie]
        if not lignes_series:
            return (f"ERREUR : aucune série nommée {nom_serie!r} dans "
                    f"{chemin_resolu}.")
        entete_series = [f"[SÉRIES ARCHIVÉES RELUES] {fichier_series} — "
                         f"{len(lignes_series)} entrée(s)"]
        if experience_id is not None:
            entete_series.append(f"expérience id={experience_id} — "
                                 f"validité registre : {validite}")
        for l in lignes_series[:8]:
            texte = f"nom={l.get('nom')} valeurs="                     + json.dumps(l.get("valeurs"))[:240]
            if l.get("cibles") is not None:
                texte += " cibles=" + json.dumps(l.get("cibles"))[:240]
            entete_series.append(texte)
        _noter_lecture(etat, experience_id, "series")
        emettre(etat, "resultats_lus", agent=agent["nom"], tour=tour,
                experience_id=experience_id, dossier=str(chemin_resolu),
                enregistrements=len(lignes_series), series=True)
        return "\n".join(entete_series)
    try:
        brut = json.loads(fichier.read_text(encoding="utf-8")[:5_000_000])
    except (OSError, json.JSONDecodeError) as e:
        return f"ERREUR : metrics.json illisible ({e})."
    runs = (sorted(p.name for p in chemin_resolu.parent.glob("run_*"))
            if chemin_resolu.name == "sortie" else [])
    entete = [f"[RÉSULTATS RELUS] dossier : {chemin_resolu}"]
    if experience_id is not None:
        entete.append(f"expérience id={experience_id} — validité registre : {validite}"
                      + (f" — {str(resume)[:120]}" if resume else ""))
    entete.append(f"[SOURCE CITABLE] {fichier} (metrics.json de l'exécution principale"
                  + (f" ; {len(runs)} exécution(s) de contraste run_* au même "
                     "dossier)" if runs else "") + ")")
    # --- agrégation : reconstituer des enregistrements par condition ---
    # 30/11/2026 (exp 234) : lecteur partagé (conditions/records prioritaires,
    # sinon la plus longue liste de dicts, ou une liste nue) — avant, un
    # metrics.json par « lignes » tombait sur l'extrait brut tronqué.
    cle_enr, enregistrements = sandbox_experience.enregistrements_metrics(brut)
    if enregistrements and cle_enr not in ("conditions", "records"):
        autres = sorted(f"{c} ({len(v)})" for c, v in brut.items()
                        if c != cle_enr and isinstance(v, list) and v
                        and all(isinstance(x, dict) for x in v)) \
            if isinstance(brut, dict) else []
        entete.append(f"[ENREGISTREMENTS] lus sous « {cle_enr} » "
                      f"({len(enregistrements)} lignes)"
                      + (f" ; autres listes présentes, non agrégées ici : "
                         f"{', '.join(autres)}" if autres else ""))
    if isinstance(brut, dict):
        if enregistrements is None:
            listes = {c: v for c, v in brut.items() if isinstance(v, list)}
            if listes and len({len(v) for v in listes.values()}) == 1 and len(listes) > 1:
                enregistrements = [dict(zip(listes, valeurs))
                                   for valeurs in zip(*listes.values())]
    if not enregistrements:
        extrait = json.dumps(brut, ensure_ascii=False)
        return "\n".join(entete) + "\n" + extrait[:2000]
    # Facteurs de regroupement (corrigé en test le 20/11/2026) : d'abord les
    # clés TEXTE à 2..8 valeurs (témoin, condition…) ; ensuite les clés
    # numériques à 2..8 valeurs, mais seulement si elles DÉCOUPENT les
    # groupes sans détruire la répétition (chaque groupe garde ≥ 2
    # enregistrements) — sans ce garde, une métrique à deux valeurs
    # répétées par graine (ex. old_mse sur 2 graines) serait prise pour un
    # facteur et le tableau ne serait plus qu'une copie du fichier brut.
    # Graines et identifiants exclus d'office.
    def _groupes(facteurs_):
        g = {}
        for e in enregistrements:
            g.setdefault(tuple(str(e.get(f)) for f in facteurs_), []).append(e)
        return g

    facteurs = [cle for cle in enregistrements[0]
                if isinstance(enregistrements[0].get(cle), str)
                and 2 <= len({str(e.get(cle)) for e in enregistrements}) <= 8]
    base = _groupes(facteurs)
    for cle in enregistrements[0]:
        if len(facteurs) >= 4:
            break
        toutes = [e.get(cle) for e in enregistrements]
        if any(isinstance(v, (list, dict, str, bool)) for v in toutes):
            continue
        bas = cle.lower()
        if "seed" in bas or "graine" in bas or bas.endswith("_id"):
            continue
        if not all(isinstance(v, (int, float)) for v in toutes):
            continue
        if not 2 <= len({str(v) for v in toutes}) <= 8:
            continue
        essai = facteurs + [cle]
        g = _groupes(essai)
        if len(g) > len(base) and min(len(v) for v in g.values()) >= 2:
            facteurs, base = essai, g
    # Métriques = numériques restants ; graines et identifiants sont des
    # répétitions, pas des mesures — une « moyenne des graines » n'a aucun
    # sens et chasserait une vraie métrique du tableau (plafonné à 5).
    metriques = [cle for cle in enregistrements[0]
                 if cle not in facteurs
                 and "seed" not in cle.lower() and "graine" not in cle.lower()
                 and not cle.lower().endswith("_id")
                 and all(isinstance(e.get(cle), (int, float))
                         and not isinstance(e.get(cle), bool)
                         for e in enregistrements)]
    if not metriques:
        extrait = json.dumps(brut, ensure_ascii=False)
        return "\n".join(entete) + "\n" + extrait[:2000]
    # 20/11/2026 (demande du collectif, cycle 018 — « toutes_colonnes ») :
    # filtre par NOM de métrique. L'outil plafonne l'affichage à 3/5 colonnes
    # et SIGNALE déjà les autres ; le filtre permet de choisir les colonnes
    # (ex. metriques=["weight_delta","new_mse_no_fusion"] au lieu de
    # reclasser les colonnes du fichier). Ordre fourni respecté.
    filtre_metriques = arguments.get("metriques")
    if filtre_metriques:
        filtre_metriques = [str(m) for m in filtre_metriques]
        metriques = [m for m in metriques if m in filtre_metriques]
        metriques.sort(key=lambda m: filtre_metriques.index(m))
        if not metriques:
            return ("ERREUR : aucune des métriques demandées "
                    f"({', '.join(filtre_metriques)}) n'existe dans ce "
                    "fichier — voir l'en-tête pour les métriques disponibles.")
    # 014i : par_graine — détail PAR ENREGISTREMENT (pas de moyennes), pour
    # que les agents puissent vérifier l'appariement par graine et la
    # variabilité (défaut relevé en 014h : une colonne « moyenne » constante
    # les a laissés conclure à tort que la mesure n'existait pas).
    if arguments.get("par_graine"):
        # Correctif post-016-SC : les FILTRES par témoin et par valeur de a
        # sont appliqués AVANT la limite d'affichage. Défaut constaté en
        # 016-SC : la sortie plafonnée à 60 lignes après tri alphabétique
        # reléguait les témoins « vraie »/« sans_memoire » hors du tronçon —
        # les agents ont (à juste titre) déclaré indéterminé faute de pouvoir
        # relire les paires. Filtre par témoin : temoins=["vraie",...] ;
        # filtre par a : valeurs_a=[0.0, 0.5].
        enr = list(enregistrements)
        temoins_f = arguments.get("temoins")
        if temoins_f:
            temoins_f = {str(v) for v in temoins_f}
            enr = [e for e in enr
                   if str(e.get("temoin") or e.get("witness") or e.get("condition")) in temoins_f]
        valeurs_a_f = arguments.get("valeurs_a")
        if valeurs_a_f:
            valeurs_a_f = {float(v) for v in valeurs_a_f}
            enr = [e for e in enr if e.get("a") in valeurs_a_f]
        lignes_g = [" | ".join(facteurs + ["seed"] + metriques[:3])]
        tri = sorted(enr,
                     key=lambda e: (tuple(str(e.get(f)) for f in facteurs),
                                    str(e.get("seed"))))
        LIMITE = 60
        for e in tri[:LIMITE]:
            ligne = ([str(e.get(f)) for f in facteurs] + [str(e.get("seed"))]
                     + [f"{float(e[m]):.6f}" if isinstance(e.get(m), (int, float))
                        else "-" for m in metriques[:3]])
            lignes_g.append(" | ".join(ligne))
        if len(tri) > LIMITE:
            lignes_g.append(f"… {LIMITE} lignes affichées sur {len(tri)} au total "
                            f"pour ces filtres — resserrez temoins/valeurs_a "
                            "pour consulter le reste ; le fichier source reste "
                            "la référence")
        entete.append("détail PAR GRAINE demandé (aucune moyenne) :")
        _noter_lecture(etat, experience_id, "graine")
        emettre(etat, "resultats_lus", agent=agent["nom"], tour=tour,
                experience_id=experience_id, dossier=str(chemin_resolu),
                enregistrements=len(enregistrements), par_graine=True)
        return "\n".join(entete + lignes_g)
    groupes = {}
    for e in enregistrements:
        groupes.setdefault(tuple(str(e.get(f)) for f in facteurs), []).append(e)
    lignes = [" | ".join(facteurs + [f"{m} (moyenne)" for m in metriques[:5]])]
    for cle_g, membres in sorted(groupes.items()):
        cellules = list(cle_g)
        for m in metriques[:5]:
            valeurs = [float(e[m]) for e in membres
                       if isinstance(e.get(m), (int, float))]
            cellules.append(f"{sum(valeurs)/len(valeurs):.6f}" if valeurs else "-")
        lignes.append(" | ".join(cellules))
        if len(lignes) > 42:
            lignes.append(f"… tableau tronqué ({len(groupes)} conditions au total — "
                          "le fichier source reste la référence)")
            break
    entete.append(f"{len(enregistrements)} enregistrement(s), {len(groupes)} condition(s), "
                  f"moyennes sur les graines"
                  + (f" ; {len(metriques) - 5} autre(s) métrique(s) dans le fichier"
                     if len(metriques) > 5 else ""))
    _noter_lecture(etat, experience_id, "agregat")
    emettre(etat, "resultats_lus", agent=agent["nom"], tour=tour,
            experience_id=experience_id, dossier=str(chemin_resolu),
            enregistrements=len(enregistrements))
    return "\n".join(entete + lignes)


def _prototypes_actifs(etat):
    """Gating des outils prototype (09/12/2026) : thème avec outils
    expérimentaux ET la clé forum.prototypes — jamais ailleurs."""
    return (bool(etat["config"]["forum"].get("outils_experimentaux"))
            and bool(etat["config"]["forum"].get("prototypes")))


def _versions_evaluees():
    """11/12/2026 (marqueur ##V<id>#EVALUEE#) : les versions de statut
    evaluee/reference de TOUS les prototypes — le fait vérifié du marqueur
    de version. Lecture seule, jamais d'écriture."""
    versions = set()
    racine = prototype_support.racine_prototypes(DOSSIER)
    if not racine.is_dir():
        return versions
    for dossier in racine.iterdir():
        if not dossier.is_dir():
            continue
        try:
            donnees = prototype_support.charger_versions(DOSSIER, dossier.name)
        except prototype_support.ErreurPrototype:
            continue
        for v in donnees.get("versions", []):
            if v.get("statut") in ("evaluee", "reference"):
                m = re.match(r"v(\d+)", str(v.get("version", "")))
                if m:
                    versions.add(int(m.group(1)))
    return versions


def _prototype_chemin(etat, nom):
    try:
        return prototype_support.chemin_prototype(DOSSIER, nom)
    except prototype_support.ErreurPrototype as e:
        return None


def outil_lire_prototype(arguments, etat, agent, tour):
    if not _prototypes_actifs(etat):
        return "ERREUR : outils prototype non activés sur ce thème."
    nom = str(arguments.get("nom") or "").strip()
    racine = prototype_support.racine_prototypes(DOSSIER)
    if not nom:
        if not racine.is_dir():
            return "[PROTOTYPES] aucun prototype (dossier prototypes/ absent)."
        noms = sorted(p.name for p in racine.iterdir() if p.is_dir())
        return ("[PROTOTYPES] " + (", ".join(noms) if noms
                                   else "dossier vide — aucun prototype créé.")
                + "\nUtilisez lire_prototype(nom=...) pour le détail.")
    chemin = _prototype_chemin(etat, nom)
    if chemin is None or not chemin.is_dir():
        return (f"ERREUR : prototype {nom!r} inconnu — utilisez "
                "lire_prototype sans argument pour la liste.")
    lignes = [f"=== PROTOTYPE {nom} ==="]
    doc = chemin / "PROTOTYPE.md"
    if doc.is_file():
        lignes.append("--- Documentation (PROTOTYPE.md) ---")
        lignes.append(doc.read_text(encoding="utf-8")[:4000])
    try:
        resume = prototype_support.resumer_versions(DOSSIER, nom)
        lignes.append("--- Registre des versions (append-only) ---")
        lignes.append(f"référence courante : {resume['reference'] or 'aucune'}")
        for v in resume["versions"][-8:]:
            extra = ""
            if v["comparaison"]:
                extra = (" | deltas=" + ", ".join(
                    f"{k}:{val:+.4f}" for k, val in v["comparaison"].items()))
            if v["motif_echec"]:
                extra += f" | échec : {v['motif_echec'][:80]}"
            if v["promotion"]:
                extra += (" | promue par " + str(v["promotion"].get("par"))
                          + " : " + str(v["promotion"].get("motif"))[:80])
            lignes.append(f"- {v['version']} {v['statut']} (mission "
                          f"{v['mission']}, code {v['hash_code']}){extra}")
        ref = resume["reference"]
        if ref:
            try:
                resultats = prototype_support.charger_resultats(
                    DOSSIER, nom, ref)
                lignes.append(f"--- Résultats de la référence {ref} "
                              f"(mesures du runner) ---")
                lignes.append("final : " + ", ".join(
                    f"{k}={v}" for k, v in resultats["final"].items()))
                lignes.append("étapes : " + str(len(resultats.get("courbe",
                                                                  []))))
                lignes.append("apprentissage intra-version (delta 1re→dernière "
                              "étape) : " + ", ".join(
                    f"{k}:{v:+.4f}"
                    for k, v in prototype_support.delta_apprentissage(
                        resultats).items()))
            except prototype_support.ErreurPrototype as e:
                lignes.append(f"(résultats de la référence illisibles : {e})")
    except prototype_support.ErreurPrototype as e:
        lignes.append(f"(registre illisible : {e})")
    proto = chemin / "protocole.json"
    if proto.is_file():
        lignes.append("--- Protocole d'évaluation (versionné) ---")
        lignes.append(proto.read_text(encoding="utf-8")[:2000])
    emettre(etat, "prototype_lu", agent=agent["nom"], tour=tour, nom=nom)
    return "\n".join(lignes)


def outil_soumettre_candidature(arguments, etat, agent, tour):
    """Soumission d'une VERSION CANDIDATE d'un prototype (09/12/2026,
    réorientation A/B). Flux : dev-agent (contexte = référence courante +
    protocole) → contrôle AST → enregistrement append-only (candidate) →
    exécution du runner sur le protocole → comparaison mécanique vs
    référence → statut executee/evaluee/executee_echec. JAMAIS de promotion
    automatique : la référence ne change que par promouvoir_version
    (règle pareto) ou restaurer_version."""
    if not _prototypes_actifs(etat):
        return "ERREUR : outils prototype non activés sur ce thème."
    dev_agent = etat.get("dev_agent")
    if dev_agent is None:
        return ("ERREUR : aucun agent de développement configuré "
                "(config.yaml: dev_agent).")
    nom = str(arguments.get("nom") or "").strip()
    chemin = _prototype_chemin(etat, nom)
    if chemin is None or not chemin.is_dir():
        return (f"ERREUR : prototype {nom!r} inconnu — utilisez "
                "lire_prototype sans argument pour la liste.")
    if not str(arguments.get("instructions", "")).strip():
        return ("[CANDIDATURE REFUSÉE — INSTRUCTIONS VIDES] décrivez la "
                "modification demandée (quota inchangé).")
    justification = str(arguments.get("justification") or "").strip()
    if not justification:
        return "[CANDIDATURE REFUSÉE — JUSTIFICATION ABSENTE] (quota inchangé)."

    # Quota : le MÊME compteur que soumettre_developpement (budget unique).
    quota_max = int(etat["config"]["forum"].get(
        "max_soumissions_developpement", 3))
    etat.setdefault("soumissions_utilisees", 0)

    def texte_quota():
        return (f"[QUOTA] soumissions {etat['soumissions_utilisees']}"
                f"/{quota_max} consommées")
    if etat["soumissions_utilisees"] >= quota_max:
        emettre(etat, "soumission_refusee_quota", agent=agent["nom"], tour=tour,
                raisons=[f"quota épuisé ({quota_max}/{quota_max})"])
        return ("[SOUMISSION REFUSÉE — QUOTA ÉPUISÉ] " + texte_quota()
                + " — aucune nouvelle candidature cette session.")

    # Contexte fourni au dev-agent : référence courante + doc + protocole.
    code_ref = chemin / "code.py"
    if not code_ref.is_file():
        return (f"ERREUR : prototype {nom} sans code.py (non initialisé) — "
                "prévenir l'opérateur.")
    try:
        proto_conf = prototype_support.charger_protocole(DOSSIER, nom)
    except prototype_support.ErreurPrototype as e:
        return f"ERREUR : {e}"
    runner = chemin / "eval" / "runner.py"
    if not runner.is_file():
        return "ERREUR : eval/runner.py absent — prévenir l'opérateur."
    hash_runner = prototype_support.hash_texte(
        runner.read_text(encoding="utf-8"))
    if hash_runner != proto_conf["hash_runner"]:
        return ("ERREUR : le runner d'évaluation a changé sans versionnage "
                "du protocole (hash protocole "
                f"{proto_conf['hash_runner']}, hash réel {hash_runner}) — "
                "prévenir l'opérateur : toute modification du protocole "
                "doit être versionnée et justifiée.")
    mission_id = str(etat.get("cycle_actuel") or etat.get("mission_id")
                     or arguments.get("nom", "?"))

    emettre(etat, "candidature_soumise", agent=agent["nom"], tour=tour,
            nom=nom, instructions=str(arguments["instructions"])[:200])
    etat["soumissions_utilisees"] += 1
    emettre(etat, "soumission_comptee", agent=agent["nom"], tour=tour,
            soumissions_utilisees=etat["soumissions_utilisees"],
            quota=quota_max, correction=False)

    horodatage = datetime.datetime.now().strftime(
        "%Y%m%d-%H%M%S") + f"-{datetime.datetime.now().microsecond:06d}"
    dossier_travail = chemin / "travail" / f"dev-{horodatage}"
    dossier_travail.mkdir(parents=True, exist_ok=True)
    contexte = dossier_travail / "contexte-resultats.txt"
    lignes_contexte = ["Référence courante et protocole — à respecter."]
    try:
        versions = prototype_support.charger_versions(DOSSIER, nom)
        ref = prototype_support.reference_courante(versions)
        if ref:
            try:
                res = prototype_support.charger_resultats(DOSSIER, nom,
                                                          ref["version"])
                lignes_contexte.append(
                    f"Résultats de la référence {ref['version']} : final="
                    + str(res["final"]))
            except prototype_support.ErreurPrototype:
                pass
    except prototype_support.ErreurPrototype:
        pass
    contexte.write_text("\n".join(lignes_contexte), encoding="utf-8")

    instructions = (str(arguments["instructions"]).strip()
        + "\n\nPROTOTYPE PERMANENT — vous modifiez la RÉFÉRENCE pour "
        "proposer une version candidate. CONSERVEZ EXACTEMENT l'interface "
        "canonique de code.py (lue dans le fichier de contexte) : "
        "creer(dim_entree, dim_sortie), apprendre(proto, exemples, rng), "
        "repondre(proto, entree), etat_vers(proto) -> dict de ndarray, "
        "etat_depuis(etat) -> proto. CONTRAINTES MÉCANIQUES : numpy "
        "uniquement (pas de torch sauf demande explicite) ; AUCUNE "
        "lecture/écriture de fichier dans le code (le runner gère les "
        "fichiers et l'état) ; pas d'argparse ; pas de réseau. Le code "
        "sera exécuté par le runner d'évaluation : apprentissage par "
        "tâches successives puis mesure d'acquisition/rétention/"
        "généralisation — la courbe produite EST la mesure.")
    spec_tache = sandbox_experience.SpecTache(
        instructions=instructions, dossier_travail=dossier_travail,
        fichiers_contexte=[str(chemin / "PROTOTYPE.md"), str(code_ref),
                           str(chemin / "protocole.json"), str(contexte)],
        budget_usd=etat["config"]["forum"].get("budget_dev_agent_usd", 0.5),
        timeout_s=etat["config"]["forum"].get("dev_agent_timeout_s", 900))
    resultat_tache = dev_agent.soumettre(spec_tache)
    if not resultat_tache.succes:
        return _echec_infrastructure(
            etat, agent, tour,
            f"[DÉVELOPPEMENT ÉCHOUÉ] {resultat_tache.erreur or '(sans détail)'} "
            f"— {texte_quota()}")
    fichiers_py = [f for f in resultat_tache.fichiers_modifies
                   if str(f).endswith(".py") and Path(f).name != "_labo.py"]
    if not fichiers_py:
        return _echec_infrastructure(
            etat, agent, tour,
            f"[DÉVELOPPEMENT SANS CODE EXÉCUTABLE] aucun fichier .py produit "
            f"— {texte_quota()}")
    code_candidat = Path(fichiers_py[0]).read_text(encoding="utf-8")
    ok, raisons = sandbox_experience.valider_code_candidat(
        code_candidat, dossier_travail)
    if not ok:
        emettre(etat, "code_candidat_rejete", agent=agent["nom"], tour=tour,
                raisons=raisons)
        return ("[CODE REJETÉ PAR LE CONTRÔLE MÉCANIQUE] " + "; ".join(raisons)
                + f" — {texte_quota()} (aucune version enregistrée).")

    # Enregistrement append-only AVANT exécution : la candidate survit même
    # si l'exécution échoue ensuite (exigence de conservation).
    try:
        version = prototype_support.nouvelle_version(
            DOSSIER, nom, code_candidat, mission_id, proto_conf["version"])
    except prototype_support.ErreurPrototype as e:
        return f"ERREUR d'enregistrement : {e}"

    dossier_sortie = dossier_travail / "sortie"
    backend = (etat.get("backend_execution")
               or sandbox_experience.ExecutionLocaleBubblewrap())
    etat_dir = chemin / "etat"
    try:
        resultat = backend.executer(sandbox_experience.SpecExperience(
            origine="nouveau", dossier_sortie=dossier_sortie,
            code=code_candidat,
            fichiers={"runner.py": runner.read_text(encoding="utf-8"),
                      "protocole.json": (chemin / "protocole.json")
                      .read_text(encoding="utf-8"),
                      # Le runner importe `code` : le code candidat vit
                      # dans code.py du dossier d'exécution (spec.code
                      # écrit _candidat.py, inutilisé ici — inoffensif).
                      "code.py": code_candidat},
            script_principal="runner.py",
            dossier_etat=etat_dir,
            parametres={"sauver-etat": str(etat_dir / f"{version}.npz")},
            timeout_s=600))
    except Exception as e:  # noqa: BLE001
        resultat = None
        detail = f"{type(e).__name__}: {e}"
    else:
        detail = ""
    if resultat is None or not resultat.succes:
        motif = (detail or (resultat.stderr if resultat else "")
                 or "échec sans message").strip()[-400:]
        try:
            prototype_support.statuer(DOSSIER, nom, version,
                                      "executee_echec", motif_echec=motif)
        except prototype_support.ErreurPrototype:
            pass
        emettre(etat, "candidature_echec", agent=agent["nom"], tour=tour,
                nom=nom, version=version, motif=motif[:200])
        return (f"[CANDIDATURE {version} — ÉCHEC D'EXÉCUTION] {motif} "
                f"— la version est CONSERVÉE (statut executee_echec, "
                f"append-only). {texte_quota()}")

    resultats_path = dossier_sortie / "resultats.json"
    if not resultats_path.is_file():
        prototype_support.statuer(DOSSIER, nom, version, "executee_echec",
                                  motif_echec="runner sans resultats.json")
        emettre(etat, "candidature_echec", agent=agent["nom"], tour=tour,
                nom=nom, version=version,
                motif="runner sans resultats.json")
        return (f"[CANDIDATURE {version} — SANS RÉSULTATS] le runner n'a pas "
                f"produit resultats.json — {texte_quota()}")
    try:
        resultats = json.loads(resultats_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        prototype_support.statuer(DOSSIER, nom, version, "executee_echec",
                                  motif_echec=f"resultats.json illisible ({e})")
        return (f"[CANDIDATURE {version} — RÉSULTATS ILLISIBLES] {e} — "
                f"{texte_quota()}")
    (chemin / "historique" / version / "resultats.json").write_text(
        json.dumps(resultats, ensure_ascii=False, indent=2), encoding="utf-8")
    prototype_support.statuer(DOSSIER, nom, version, "executee",
                              resultats=f"historique/{version}/resultats.json")

    # 17/12/2026 : GARDE « mesure non informative » — une acquisition au
    # niveau du hasard n'est pas une régression, c'est une panne silencieuse.
    # Sans ce contrôle elle entrait dans la pareto et comptait comme une
    # « version évaluée sans promotion » (diagnostic de stagnation faussé).
    informativite = prototype_support.mesure_informative(
        resultats["final"], proto_conf)
    if not informativite["informative"]:
        prototype_support.statuer(
            DOSSIER, nom, version, "executee",
            motif_echec="mesure non informative : " + informativite["motif"])
        emettre(etat, "candidature_non_informative", agent=agent["nom"],
                tour=tour, nom=nom, version=version,
                acquisition=resultats["final"].get("acquisition"))
        return "\n".join([
            f"[CANDIDATURE {version} — AUCUNE MESURE] (prototype {nom})",
            "final : " + ", ".join(f"{k}={v}"
                                   for k, v in resultats["final"].items()),
            informativite["motif"] + ".",
            "Ce n'est PAS une régression de compétence : ton code s'exécute "
            "mais ne restitue pas ce qu'il vient d'apprendre — corrige "
            "l'apprentissage/la restitution avant de comparer quoi que ce "
            "soit à la référence. La version reste `executee` (résultats "
            "archivés), elle n'est pas comptée comme une évaluation.",
            texte_quota()])

    comparaison = None
    try:
        versions = prototype_support.charger_versions(DOSSIER, nom)
        ref = prototype_support.reference_courante(versions)
        if ref and ref["version"] != version:
            try:
                ref_res = prototype_support.charger_resultats(
                    DOSSIER, nom, ref["version"])
                deltas = prototype_support.comparer_finaux(
                    resultats["final"], ref_res["final"],
                    proto_conf["metriques"])
                verdict = prototype_support.regle_promotion(
                    resultats["final"], ref_res["final"],
                    proto_conf["metriques"])
                comparaison = {"vs": ref["version"], "deltas": deltas,
                               "passe_regle": verdict["passe"]}
                prototype_support.statuer(DOSSIER, nom, version, "evaluee",
                                          comparaison=comparaison)
            except prototype_support.ErreurPrototype as e:
                comparaison = {"erreur": str(e)}
    except prototype_support.ErreurPrototype as e:
        comparaison = {"erreur": str(e)}

    emettre(etat, "candidature_executee", agent=agent["nom"], tour=tour,
            nom=nom, version=version, statut=(
                "evaluee" if comparaison and "vs" in comparaison
                else "executee"),
            deltas=(comparaison or {}).get("deltas"))
    intra = prototype_support.delta_apprentissage(resultats)
    lignes = [f"[CANDIDATURE {version} — EXÉCUTÉE ET MESURÉE] "
              f"(prototype {nom})",
              "final : " + ", ".join(f"{k}={v}"
                                     for k, v in resultats["final"].items()),
              "apprentissage intra-version : " + ", ".join(
                  f"{k}:{v:+.4f}" for k, v in intra.items())]
    if comparaison and "vs" in comparaison:
        lignes.append("comparaison vs référence " + comparaison["vs"] + " : "
                      + ", ".join(f"{k}:{v:+.4f}"
                                  for k, v in comparaison["deltas"].items())
                      + (" — RÈGLE DE PROMOTION : PASSE"
                         if comparaison["passe_regle"]
                         else " — règle de promotion : ne passe pas"))
        lignes.append("Une exécution réussie n'est PAS une amélioration : "
                      "la version reste " + (
                          "evaluee" if comparaison else "executee")
                      + " tant qu'elle n'est pas promue "
                      "(promouvoir_version).")
    lignes.append(texte_quota())
    return "\n".join(lignes)


def outil_promouvoir_version(arguments, etat, agent, tour):
    if not _prototypes_actifs(etat):
        return "ERREUR : outils prototype non activés sur ce thème."
    nom = str(arguments.get("nom") or "").strip()
    version = str(arguments.get("version") or "").strip()
    motif = str(arguments.get("motif") or "").strip()
    if _prototype_chemin(etat, nom) is None:
        return f"ERREUR : prototype {nom!r} inconnu."
    try:
        proto_conf = prototype_support.charger_protocole(DOSSIER, nom)
        resultats = prototype_support.charger_resultats(DOSSIER, nom, version)
        entree = prototype_support.promouvoir(
            DOSSIER, nom, version, motif, "regle_mecanique",
            resultats=resultats, metriques=proto_conf["metriques"])
    except prototype_support.ErreurPrototype as e:
        emettre(etat, "promotion_refusee", agent=agent["nom"], tour=tour,
                nom=nom, version=version, motif=str(e)[:200])
        return ("[PROMOTION REFUSÉE] " + str(e)
                + " — la référence n'a PAS changé.")
    emettre(etat, "promotion_effectuee", agent=agent["nom"], tour=tour,
            nom=nom, version=version, motif=motif[:200])
    return (f"[PROMOTION EFFECTUÉE] {nom} {version} est la nouvelle "
            f"référence courante (motif consigné : {motif[:200]}). "
            "L'ancienne référence reste dans l'historique append-only.")


def outil_restaurer_version(arguments, etat, agent, tour):
    if not _prototypes_actifs(etat):
        return "ERREUR : outils prototype non activés sur ce thème."
    nom = str(arguments.get("nom") or "").strip()
    version = str(arguments.get("version") or "").strip()
    motif = str(arguments.get("motif") or "").strip()
    if _prototype_chemin(etat, nom) is None:
        return f"ERREUR : prototype {nom!r} inconnu."
    try:
        prototype_support.restaurer(DOSSIER, nom, version, motif)
    except prototype_support.ErreurPrototype as e:
        return "[RESTAURATION REFUSÉE] " + str(e)
    emettre(etat, "restauration_effectuee", agent=agent["nom"], tour=tour,
            nom=nom, version=version, motif=motif[:200])
    return (f"[RESTAURATION EFFECTUÉE] {nom} {version} est redevenue la "
            f"référence courante (motif consigné : {motif[:200]}).")


def _chemin_patrimoine():
    """Patrimoine scientifique PARTAGÉ : /home/ubuntu/forum-themes/patrimoine
    pour tout thème vivant sous forum-themes/ (labo-autonome, formation…),
    sinon patrimoine/ du thème lui-même (thèmes hors forum-themes — le
    canonique relaiflow n'utilise pas ces outils)."""
    parent = Path(DOSSIER).parent
    if parent.name == "forum-themes":
        return parent / "patrimoine"
    return Path(DOSSIER) / "patrimoine"


def _charger_index_patrimoine():
    chemin = _chemin_patrimoine() / "index.json"
    if not chemin.is_file():
        return []
    try:
        with open(chemin, encoding="utf-8") as f:
            donnees = json.load(f)
        return donnees.get("fiches", []) if isinstance(donnees, dict) else []
    except (json.JSONDecodeError, OSError):
        return []


def outil_consulter_patrimoine(arguments, etat, agent, tour):
    """Recherche par mots-clés dans le patrimoine partagé, ou lecture d'une
    fiche entière par identifiant. Déterministe, zéro appel modèle."""
    fiche_id = str(arguments.get("fiche") or "").strip()
    index = _charger_index_patrimoine()
    if not index:
        return ("[PATRIMOINE] Aucune fiche dans le patrimoine partagé "
                f"({_chemin_patrimoine()}). Le thème Formation n'a pas encore "
                "capitalisé de connaissance.")
    filtre = str(arguments.get("filtre") or "").strip()
    if filtre in ("sans_confiance", "sans_type", "toutes") and not fiche_id:
        try:
            page = int(arguments.get("page") or 0)
        except (TypeError, ValueError):
            page = 0
        page = max(0, page)
        par_page = 40
        cibles = []
        for e in index:
            chemin = _chemin_patrimoine() / "fiches" / str(e.get("fichier", ""))
            try:
                full = json.loads(chemin.read_text(encoding="utf-8"))
            except Exception:  # noqa: BLE001
                continue
            et = full.get("type")
            cf = full.get("confiance")
            if filtre == "sans_confiance" and cf:
                continue
            if filtre == "sans_type" and et:
                continue
            srcs = full.get("sources") or []
            prof = collections.Counter(s.get("profondeur") or "-" for s in srcs)
            profil = "src=%d[int=%d,part=%d,autre=%d]" % (
                len(srcs), prof.get("integral", 0), prof.get("lecture_partielle", 0),
                len(srcs) - prof.get("integral", 0) - prof.get("lecture_partielle", 0))
            extrait = re.sub(r"\s+", " ", str(full.get("concept") or ""))[:180]
            cibles.append((e.get("id"), str(e.get("titre") or "")[:90],
                           et or "-", cf or "-", profil, extrait))
        total = len(cibles)
        debut = page * par_page
        lignes = ["[PATRIMOINE] filtre " + filtre + " : " + str(total)
                  + " fiche(s) — page " + str(page) + " ("
                  + str(debut) + ".." + str(min(debut + par_page, total)) + ")"]
        for i, titre, et, cf, profil, extrait in cibles[debut:debut + par_page]:
            lignes.append("- " + str(i) + " | " + titre + " | type=" + str(et)
                          + " | confiance=" + str(cf) + " | " + profil
                          + " | " + extrait)
        if debut + par_page < total:
            lignes.append("... page suivante : filtre=" + filtre
                          + " page=" + str(page + 1))
        lignes.append("Étiqueter : reviser_fiche(fiche=<id>, action=\"confiance\", "
                      "niveau=..., justification=...) ou action=\"modifier\", "
                      "champs={\"type\": ...}.")
        return "\n".join(lignes)
    if fiche_id:
        entree = next((e for e in index if str(e.get("id")) == fiche_id), None)
        if entree is None:
            return ("[PATRIMOINE] Fiche " + fiche_id + " introuvable. "
                    "Identifiants disponibles : "
                    + ", ".join(str(e.get("id")) for e in index[:50]))
        chemin = _chemin_patrimoine() / "fiches" / str(entree.get("fichier", ""))
        if not chemin.is_file():
            return ("[PATRIMOINE] Fiche " + fiche_id
                    + " indexée mais fichier absent : " + chemin.name)
        contenu = chemin.read_text(encoding="utf-8")
        if len(contenu) > 12000:
            contenu = contenu[:12000] + "\n… [tronqué]"
        banniere = ""
        if entree.get("statut") == "depreciee":
            banniere = ("[FICHE DÉPRÉCIÉE — " + str(entree.get("raison_depreciation", ""))[:200]
                        + (" — remplacée par : " + str(entree.get("remplacee_par"))
                           if entree.get("remplacee_par") else "")
                        + "] Ne pas citer comme connaissance active.\n\n")
        return "[PATRIMOINE] Fiche " + fiche_id + " :\n" + banniere + contenu
    requete = model_canonique.normaliser(str(arguments.get("requete") or "")).lower()
    if not requete:
        return ("[PATRIMOINE] " + str(len(index)) + " fiche(s). Utilisez "
                "requete=<mots-clés> pour chercher, ou fiche=<id> pour lire "
                "une fiche entière. Dernières fiches : "
                + ", ".join(str(e.get("id")) for e in index[-10:]))
    mots = [m for m in re.split(r"[^a-z0-9]+", requete) if len(m) >= 3]
    if not mots:
        return "[PATRIMOINE] Requête vide après normalisation — précisez des mots-clés."
    resultats = []
    for e in index:
        if e.get("statut") == "depreciee":
            continue
        texte = model_canonique.normaliser(
            " ".join(str(e.get(k) or "") for k in ("titre", "concept", "domaines")))
        score = sum(1 for m in mots if m in texte)
        if score:
            resultats.append((score, e))
    resultats.sort(key=lambda t: -t[0])
    if not resultats:
        return ("[PATRIMOINE] Aucune fiche ne correspond aux mots-clés. "
                "Essayez d'autres termes, ou consultez sans requête la liste des fiches.")
    lignes = ["[PATRIMOINE] " + str(len(resultats)) + " correspondance(s), par pertinence :"]
    for score, e in resultats[:8]:
        lignes.append("- " + str(e.get("id")) + " [" + str(score) + " mot(s)] : "
                      + str(e.get("titre")) + " — " + str(e.get("concept"))[:220])
    lignes.append("Pour lire une fiche entière : consulter_patrimoine(fiche=<id>).")
    return "\n".join(lignes)


def outil_soumettre_fiche(arguments, etat, agent, tour):
    """L'agent capitalise une connaissance ÉTUDIÉE dans le patrimoine partagé.
    Validation mécanique fail-closed ; écriture append-only ; anti-doublon
    par titre normalisé."""
    def champ(nom):
        return str(arguments.get(nom) or "").strip()

    titre = champ("titre")
    concept = champ("concept")
    fonctionnement = champ("fonctionnement")
    conditions = champ("conditions")
    limites = champ("limites")
    relations = champ("relations")
    interet = champ("interet_ambition")
    formulation_mathematique = champ("formulation_mathematique")
    algorithme = champ("algorithme")
    hypotheses = champ("hypotheses")
    resultats_demontres = champ("resultats_demontres")
    resultats_rapportes = champ("resultats_rapportes")
    avantages_inconvenients = champ("avantages_inconvenients")
    implementation = champ("implementation")
    prerequis = champ("prerequis")
    type_fiche = champ("type")
    confiance = champ("confiance")
    domaines = arguments.get("domaines") or []
    if isinstance(domaines, str):
        domaines = [domaines]
    sources = arguments.get("sources") or []
    erreurs = []
    if len(titre) < 8:
        erreurs.append("titre trop court (<8 caractères)")
    if not relations.strip():
        erreurs.append("relations absent — citer les fiches liées du patrimoine "
                       "(consulter_patrimoine d'abord), ou écrire « aucune identifiée »")
    if len(concept) < 20:
        erreurs.append("concept trop court (<20 caractères — décrire le mécanisme, pas un slogan)")
    if len(fonctionnement) < 40:
        erreurs.append("fonctionnement trop court (<40 caractères — le « comment ça marche » est le cœur de la fiche)")
    if len(titre) > 200 or len(concept) > 3000 or len(fonctionnement) > 8000:
        erreurs.append("champ hors bornes (titre ≤200, concept ≤3000, fonctionnement ≤8000)")
    for nom_extra in ("formulation_mathematique", "algorithme", "hypotheses",
                      "resultats_demontres", "resultats_rapportes",
                      "avantages_inconvenients", "implementation", "prerequis"):
        if len(locals()[nom_extra]) > 8000:
            erreurs.append(nom_extra + " hors borne (≤8000)")
    TYPES_FICHES = ("cartographie", "synthese_domaine", "synthese_comparative",
                    "fiche_concept", "developpement_mathematique",
                    "description_algorithmique", "resultats", "reference",
                    "implementation")
    if type_fiche and type_fiche not in TYPES_FICHES:
        erreurs.append("type inconnu : " + type_fiche + " — " + ", ".join(TYPES_FICHES))
    CONFIANCE_NIVEAUX = ("etabli", "rapporte", "discute", "hypothese",
                         "interpretation_agent", "speculation")
    if confiance and confiance not in CONFIANCE_NIVEAUX:
        erreurs.append("confiance inconnue : " + confiance + " — "
                       + ", ".join(CONFIANCE_NIVEAUX))
    relations_typees = arguments.get("relations_typees") or []
    TYPES_RELATIONS = ("prerequis", "filiation", "equivalence", "ressemblance",
                       "difference", "complement", "compatibilite",
                       "limite_commune", "contradiction",
                       "theorie_implementation", "structure_fonction")
    relations_valides = []
    for rt in relations_typees:
        if not isinstance(rt, dict):
            continue
        cible = str(rt.get("cible") or "").strip()
        typ = str(rt.get("type") or "").strip()
        note = str(rt.get("note") or "").strip()
        if not cible or typ not in TYPES_RELATIONS or not note:
            erreurs.append("relation_typee invalide : {cible, type, note} requis — "
                           "type ∈ " + ", ".join(TYPES_RELATIONS))
            continue
        relations_valides.append({"cible": cible, "type": typ, "note": note[:400]})
    sources_valides = []
    for s in sources:
        if not isinstance(s, dict):
            continue
        url = str(s.get("url") or "").strip()
        etat_s = str(s.get("etat") or "").strip()
        note = str(s.get("note") or "").strip()
        if not url.startswith(("http://", "https://")):
            continue
        if etat_s not in ("SOURCE_LUE", "CLAIM_SUPPORTE", "URL_OK", "DEPRECIEE"):
            etat_s = "URL_OK"
        profondeur = str(s.get("profondeur") or "").strip()
        if profondeur not in ("identifie", "resume", "lecture_partielle",
                              "integral", "verifie"):
            profondeur = "identifie"
        sources_valides.append({"url": url, "etat": etat_s, "note": note[:300],
                                "profondeur": profondeur})
    if not sources_valides:
        erreurs.append("aucune source valide (sources[] avec url http(s) requise)")
    if not any(s["etat"] in ("SOURCE_LUE", "CLAIM_SUPPORTE") for s in sources_valides):
        erreurs.append("aucune source réellement LUE (au moins une SOURCE_LUE ou CLAIM_SUPPORTE — une URL qui répond n'est pas une lecture)")
    if erreurs:
        return "[FICHE REFUSÉE] " + "; ".join(erreurs) + "."
    plafond = 0
    try:
        plafond = int((etat.get("config") or {}).get("forum", {})
                      .get("max_fiches_par_session", 0) or 0)
    except (TypeError, ValueError):
        plafond = 0
    deja = int(etat.get("fiches_soumises", 0) or 0)
    if plafond and deja >= plafond:
        return ("[FICHE REFUSÉE — PLAFOND DE SESSION ATTEINT] " + str(plafond)
                + " fiche(s) maximum pour cette session (quota mécanique). "
                "Enrichir les fiches existantes plutôt que d'en créer de nouvelles.")
    index = _charger_index_patrimoine()
    titre_norm = model_canonique.normaliser(titre)
    doublon = next((e for e in index
                    if model_canonique.normaliser(str(e.get("titre") or "")) == titre_norm),
                   None)
    if doublon is not None:
        return ("[FICHE REFUSÉE] une fiche porte déjà ce titre : "
                + str(doublon.get("id"))
                + " — enrichir la fiche existante plutôt que d'en créer une seconde.")
    base = _chemin_patrimoine()
    (base / "fiches").mkdir(parents=True, exist_ok=True)
    fiche_id = ("f" + str(int(datetime.datetime.now().timestamp()))
                + "-" + uuid.uuid4().hex[:6])
    slug = (re.sub(r"[^a-z0-9]+", "-", titre_norm.lower())[:60].strip("-")
            or "fiche")
    nom_agent = agent.get("nom", "agent") if isinstance(agent, dict) else "agent"
    entree = {"id": fiche_id, "titre": titre, "concept": concept,
              "domaines": [str(d).strip() for d in domaines if str(d).strip()],
              "fichier": fiche_id + "-" + slug + ".json",
              "sources": sources_valides,
              "ajoutee_par": nom_agent,
              "date": datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
              "statut": "active", "version": 1,
              "type": type_fiche or "fiche_concept"}
    if confiance:
        entree["confiance"] = confiance
    fiche = dict(entree)
    fiche.update({"fonctionnement": fonctionnement, "conditions": conditions,
                  "limites": limites, "relations": relations,
                  "interet_ambition": interet,
                  "formulation_mathematique": formulation_mathematique,
                  "algorithme": algorithme, "hypotheses": hypotheses,
                  "resultats_demontres": resultats_demontres,
                  "resultats_rapportes": resultats_rapportes,
                  "avantages_inconvenients": avantages_inconvenients,
                  "implementation": implementation,
                  "prerequis": prerequis,
                  "relations_typees": relations_valides})
    with open(base / "fiches" / entree["fichier"], "w", encoding="utf-8") as f:
        json.dump(fiche, f, ensure_ascii=False, indent=2)
    with open(base / "index.json", "w", encoding="utf-8") as f:
        json.dump({"fiches": index + [entree]}, f, ensure_ascii=False, indent=2)
    etat["fiches_soumises"] = deja + 1
    emettre(etat, "fiche_soumise", agent=nom_agent, tour=tour,
            id=fiche_id, titre=titre[:120], sources=len(sources_valides))
    nb_lues = sum(1 for s in sources_valides
                  if s["etat"] in ("SOURCE_LUE", "CLAIM_SUPPORTE"))
    return ("[FICHE ENREGISTRÉE] " + fiche_id + " — « " + titre + " » (sources : "
            + str(len(sources_valides)) + ", dont réellement lues : " + str(nb_lues)
            + "). Consultable par tous les thèmes via consulter_patrimoine.")


ACTIONS_REVISION = ("modifier", "deprecier", "rehabiliter", "fusionner", "confiance")


def _valider_champ_fiche(nom, valeur, erreurs):
    texte = str(valeur or "").strip()
    bornes = {"titre": (8, 200), "concept": (20, 3000),
              "fonctionnement": (40, 8000), "conditions": (0, 3000),
              "limites": (0, 3000), "relations": (1, 3000),
              "interet_ambition": (0, 2000),
              "formulation_mathematique": (0, 8000),
              "algorithme": (0, 8000), "hypotheses": (0, 8000),
              "resultats_demontres": (0, 8000),
              "resultats_rapportes": (0, 8000),
              "avantages_inconvenients": (0, 8000),
              "implementation": (0, 8000), "prerequis": (0, 8000)}
    mini, maxi = bornes[nom]
    if len(texte) < mini:
        erreurs.append(nom + " trop court (<" + str(mini) + " caractères)")
    if len(texte) > maxi:
        erreurs.append(nom + " hors borne (≤" + str(maxi) + ")")


def outil_reviser_fiche(arguments, etat, agent, tour):
    """Révision d'une fiche du patrimoine : corriger/compléter, fusionner,
    déprécier, réhabiliter, réviser le niveau de confiance. Historique
    append-only avec justification — la matérialisation du « désapprendre
    pour mieux réapprendre » (fiches dépréciées : consultables, jamais
    citées comme connaissances actives)."""
    fiche_id = str(arguments.get("fiche") or "").strip()
    action = str(arguments.get("action") or "").strip()
    justification = str(arguments.get("justification") or "").strip()
    if not fiche_id:
        return "[RÉVISION REFUSÉE] fiche (identifiant) requis."
    if action not in ACTIONS_REVISION:
        return ("[RÉVISION REFUSÉE] action inconnue : " + action
                + " — actions possibles : " + ", ".join(ACTIONS_REVISION))
    if len(justification) < 10:
        return "[RÉVISION REFUSÉE] justification requise (≥10 caractères, consignée dans l'historique)."
    index = _charger_index_patrimoine()
    entree = next((e for e in index if str(e.get("id")) == fiche_id), None)
    if entree is None:
        return "[RÉVISION REFUSÉE] fiche " + fiche_id + " introuvable."
    base = _chemin_patrimoine()
    chemin_fiche = base / "fiches" / str(entree.get("fichier", ""))
    if not chemin_fiche.is_file():
        return "[RÉVISION REFUSÉE] fichier de la fiche absent : " + chemin_fiche.name
    try:
        fiche = json.loads(chemin_fiche.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return "[RÉVISION REFUSÉE] fichier de fiche illisible."
    nom_agent = agent.get("nom", "agent") if isinstance(agent, dict) else "agent"
    maintenant = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    avant = {"statut": entree.get("statut", "active"),
             "confiance": entree.get("confiance"),
             "version": entree.get("version", 1)}
    modifications = []
    if action == "deprecier":
        if entree.get("statut") == "depreciee":
            return "[RÉVISION REFUSÉE] la fiche est déjà dépréciée."
        entree["statut"] = "depreciee"
        entree["raison_depreciation"] = justification
        entree["remplacee_par"] = (str(arguments.get("remplacee_par") or "").strip()
                                   or None)
        modifications.append("statut → depreciee")
    elif action == "rehabiliter":
        if entree.get("statut") != "depreciee":
            return "[RÉVISION REFUSÉE] la fiche n'est pas dépréciée."
        entree["statut"] = "active"
        entree.pop("raison_depreciation", None)
        entree.pop("remplacee_par", None)
        modifications.append("statut → active")
    elif action == "fusionner":
        cible = str(arguments.get("cible") or "").strip()
        if not cible:
            return "[RÉVISION REFUSÉE] fusionner exige l'identifiant de la fiche cible (cible=...)."
        if cible == fiche_id:
            return "[RÉVISION REFUSÉE] fusionner une fiche avec elle-même est sans objet."
        if not any(str(e.get("id")) == cible for e in index):
            return "[RÉVISION REFUSÉE] fiche cible " + cible + " introuvable."
        if entree.get("statut") == "depreciee":
            return "[RÉVISION REFUSÉE] la fiche est déjà dépréciée."
        entree["statut"] = "depreciee"
        entree["raison_depreciation"] = "Fusionnée dans " + cible + " : " + justification
        entree["remplacee_par"] = cible
        modifications.append("statut → depreciee (fusionnée dans " + cible + ")")
    elif action == "confiance":
        niveau = str(arguments.get("niveau") or "").strip()
        if niveau not in ("etabli", "rapporte", "discute", "hypothese",
                          "interpretation_agent", "speculation"):
            return ("[RÉVISION REFUSÉE] niveau de confiance inconnu : " + niveau
                    + " — etabli | rapporte | discute | hypothese | "
                      "interpretation_agent | speculation.")
        entree["confiance"] = niveau
        fiche["confiance"] = niveau
        modifications.append("confiance → " + niveau)
    else:
        champs = arguments.get("champs") or {}
        if not isinstance(champs, dict) or not champs:
            return "[RÉVISION REFUSÉE] modifier exige champs={...} avec au moins un champ à corriger."
        erreurs = []
        for nom in ("titre", "concept", "fonctionnement", "conditions",
                    "limites", "relations", "interet_ambition",
                    "formulation_mathematique", "algorithme", "hypotheses",
                    "resultats_demontres", "resultats_rapportes",
                    "avantages_inconvenients", "implementation", "prerequis"):
            if nom in champs and str(champs[nom] or "").strip():
                _valider_champ_fiche(nom, champs[nom], erreurs)
        if erreurs:
            return "[RÉVISION REFUSÉE] " + "; ".join(erreurs) + "."
        for nom in ("titre", "concept", "fonctionnement", "conditions",
                    "limites", "relations", "interet_ambition",
                    "formulation_mathematique", "algorithme", "hypotheses",
                    "resultats_demontres", "resultats_rapportes",
                    "avantages_inconvenients", "implementation", "prerequis"):
            if nom in champs and str(champs[nom] or "").strip():
                valeur = str(champs[nom]).strip()
                fiche[nom] = valeur
                entree[nom] = valeur
                modifications.append(nom + " corrigé")
        domaines = champs.get("domaines")
        if domaines is not None:
            if isinstance(domaines, str):
                domaines = [domaines]
            entree["domaines"] = [str(d).strip() for d in domaines if str(d).strip()]
            modifications.append("domaines")
        if "type" in champs and str(champs["type"] or "").strip():
            # 15/12/2026 : le type de fiche n'était modifiable ni à la création
            # seulement — les fiches anciennes sans champ type restaient sans
            # étiquette ; accepté par 'modifier' comme les autres champs.
            type_v = str(champs["type"]).strip()
            TYPES_FICHES_R = ("cartographie", "synthese_domaine",
                              "synthese_comparative", "fiche_concept",
                              "developpement_mathematique",
                              "description_algorithmique", "resultats",
                              "reference", "implementation")
            if type_v not in TYPES_FICHES_R:
                return ("[RÉVISION REFUSÉE] type inconnu : " + type_v
                        + " — " + ", ".join(TYPES_FICHES_R))
            fiche["type"] = type_v
            entree["type"] = type_v
            modifications.append("type corrigé")
        sources_ajoutees = arguments.get("sources_ajoutees") or []
        if sources_ajoutees:
            valides = []
            for s in sources_ajoutees:
                if not isinstance(s, dict):
                    continue
                url = str(s.get("url") or "").strip()
                etat_s = str(s.get("etat") or "").strip()
                note = str(s.get("note") or "").strip()
                if not url.startswith(("http://", "https://")):
                    continue
                if etat_s not in ("SOURCE_LUE", "CLAIM_SUPPORTE", "URL_OK", "DEPRECIEE"):
                    etat_s = "URL_OK"
                source_ajoutee = {"url": url, "etat": etat_s, "note": note[:300]}
                profondeur = str(s.get("profondeur") or "").strip()
                if profondeur in ("identifie", "resume", "lecture_partielle",
                                  "integral", "verifie"):
                    source_ajoutee["profondeur"] = profondeur
                valides.append(source_ajoutee)
            if not valides:
                return "[RÉVISION REFUSÉE] sources_ajoutees sans URL http(s) valide."
            # 15/12/2026 (demande Christophe : « garder la science, pas
            # l'histoire ») : une source déjà citée pour cette URL est
            # REMPLACÉE par la nouvelle entrée, jamais dupliquée — sinon une
            # lecture partielle ancienne reste visible à côté de la lecture
            # intégrale qui l'a complétée, pour toujours. L'historique de la
            # révision (append-only, ci-dessous) garde la trace si besoin.
            par_url = {str(s0.get("url") or ""): s0
                       for s0 in (fiche.get("sources") or [])}
            for nv in valides:
                par_url[nv["url"]] = nv
            fiche["sources"] = list(par_url.values())
            entree["sources"] = fiche["sources"]
            modifications.append(str(len(valides)) + " source(s) ajoutée(s)")
        if not modifications:
            return "[RÉVISION REFUSÉE] aucun changement effectif — vérifier les champs fournis."
    entree["version"] = int(entree.get("version", 1)) + 1
    fiche["version"] = entree["version"]
    fiche["statut"] = entree.get("statut", "active")
    (base / "historique").mkdir(parents=True, exist_ok=True)
    with open(base / "historique" / (fiche_id + ".jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"date": maintenant, "agent": nom_agent, "tour": tour,
                            "action": action, "justification": justification,
                            "modifications": modifications, "avant": avant},
                           ensure_ascii=False) + "\n")
    with open(chemin_fiche, "w", encoding="utf-8") as f:
        json.dump(fiche, f, ensure_ascii=False, indent=2)
    with open(base / "index.json", "w", encoding="utf-8") as f:
        json.dump({"fiches": index}, f, ensure_ascii=False, indent=2)
    emettre(etat, "fiche_revisee", agent=nom_agent, tour=tour,
            id=fiche_id, action=action, version=entree["version"])
    return ("[FICHE RÉVISÉE] " + fiche_id + " (version " + str(entree["version"])
            + ") : " + "; ".join(modifications) + ". Historique consigné.")


def executer_outil(nom, arguments, etat, agent, tour):
    """Aiguille un appel d'outil vers le bon gestionnaire. Renvoie le texte
    résultat qui sera renvoyé au modèle."""
    if nom == "decrire_experience":
        return outil_decrire_experience(arguments, etat, agent, tour)
    if nom == "verifier_fait_interface":
        return outil_verifier_fait_interface(arguments, etat, agent, tour)
    if nom == "demander_experience":
        return outil_demander_experience(arguments, etat, agent, tour)
    if nom == "soumettre_developpement":
        return outil_soumettre_developpement(arguments, etat, agent, tour)
    if nom == "proposer_hypothese":
        return outil_proposer_hypothese(arguments, etat, agent, tour)
    if nom == "proposer_enseignement":
        return outil_proposer_enseignement(arguments, etat, agent, tour)
    if nom == "mettre_a_jour_synthese":
        return outil_mettre_a_jour_synthese(arguments, etat, agent, tour)
    if nom == "mettre_a_jour_programme":
        return outil_mettre_a_jour_programme(arguments, etat, agent, tour)
    if nom == "corriger_banc":
        return outil_corriger_banc(arguments, etat, agent, tour)
    if nom == "signaler_impasse":
        return outil_signaler_impasse(arguments, etat, agent, tour)
    if nom == "signaler_soupcon_gate":
        return outil_signaler_soupcon_gate(arguments, etat, agent, tour)
    if nom == "examiner_observation":
        return outil_examiner_observation(arguments, etat, agent, tour)
    if nom == "calculer":
        return outil_calculer(arguments, etat, agent, tour)
    if nom == "consigner_meta":
        return outil_consigner_meta(arguments, etat, agent, tour)
    if nom == "lire_registre_meta":
        return ("[REGISTRE MÉTA (append-only)]\n" + _lire_registre_meta()
                if _lire_registre_meta() else "[REGISTRE MÉTA] vide.")
    if nom == "lire_archives":
        return outil_lire_archives(arguments, etat, agent, tour)
    if nom in ("consulter_patrimoine", "soumettre_fiche", "reviser_fiche"):
        # 13/12/2026 : interrupteur pour la MESURE §9 (agents avec/sans
        # patrimoine) — désactivable par config forum.patrimoine_actif: false.
        actif = True
        try:
            actif = bool((etat.get("config") or {}).get("forum", {})
                         .get("patrimoine_actif", True))
        except (TypeError, ValueError):
            actif = True
        if not actif:
            return ("[PATRIMOINE DÉSACTIVÉ] Les outils du patrimoine sont "
                    "désactivés pour cette session (config forum.patrimoine_actif: "
                    "false) — répondre sans consulter le patrimoine.")
    if nom == "consulter_patrimoine":
        return outil_consulter_patrimoine(arguments, etat, agent, tour)
    if nom == "soumettre_fiche":
        return outil_soumettre_fiche(arguments, etat, agent, tour)
    if nom == "reviser_fiche":
        return outil_reviser_fiche(arguments, etat, agent, tour)
    if nom == "lire_resultats":
        return outil_lire_resultats(arguments, etat, agent, tour)
    if nom == "lire_prototype":
        return outil_lire_prototype(arguments, etat, agent, tour)
    if nom == "soumettre_candidature":
        return outil_soumettre_candidature(arguments, etat, agent, tour)
    if nom == "promouvoir_version":
        return outil_promouvoir_version(arguments, etat, agent, tour)
    if nom == "restaurer_version":
        return outil_restaurer_version(arguments, etat, agent, tour)
    if nom == "inventaire_experiences":
        return outil_inventaire_experiences(arguments, etat, agent, tour)
    if nom == "resoudre_inference":
        return outil_resoudre_inference(arguments, etat, agent, tour)
    if nom == "chercher_web":
        return outil_chercher_web(arguments, etat, agent, tour)
    if nom == "lire_document":
        return outil_lire_document(arguments, etat, agent, tour)
    if nom == "inviter_agent":
        return outil_inviter_agent(arguments, etat, agent, tour)
    if nom == "proposer_ressource":
        return outil_proposer_ressource(arguments, etat, agent, tour)
    if nom == "noter_piste":
        return outil_noter_piste(arguments, etat, agent, tour)
    if nom == "proposer_changement_modele":
        return outil_proposer_changement_modele(arguments, etat, agent, tour)
    if nom == "proposer_angle":
        return outil_proposer_angle(arguments, etat, agent, tour)
    if nom == "decrire_harnais":
        return outil_decrire_harnais(arguments, etat, agent, tour)
    if nom == "lire_code_harnais":
        return outil_lire_code_harnais(arguments, etat, agent, tour)
    if nom == "lire_journal":
        return outil_lire_journal(arguments, etat, agent, tour)
    if nom == "verifier_diagnostic":
        return outil_verifier_diagnostic(arguments, etat, agent, tour)
    return f"ERREUR : outil inconnu « {nom} »."


# ------------------------------------------------------------ tour d'un agent


def borner_tokens(texte, max_tokens):
    """Tronque un texte à ~max_tokens (approximation 1 token ≈ 4 caractères —
    tiktoken n'est pas installé sur la VM, cf. estimer_tokens). Coupe entre
    deux lignes pour ne pas briser une structure (sections de la mémoire)."""
    limite = max_tokens * 4
    if len(texte) <= limite:
        return texte
    lignes, gardees, cumul = texte.split("\n"), [], 0
    for ligne in lignes:
        if gardees and cumul + len(ligne) + 1 > limite:
            break
        gardees.append(ligne)
        cumul += len(ligne) + 1
    return "\n".join(gardees) + "\n[…suite tronquée au budget de contexte…]"


def borner_tokens_fin(texte, max_tokens):
    """Tronque un texte à ~max_tokens en GARDANT LA FIN (30/11/2026, grille
    d'avancement fausse du superviseur de la 078) : l'issue d'une session
    vit à la FIN du rapport (derniers tours, décisions, expériences, gate) —
    borner_tokens coupait au DÉBUT (tours 1-2) et le superviseur a écrit
    « aucune exécution (cycle 78 vide) » à 17:47 alors que les expériences
    236 (17:18) et 237 (17:44) étaient au registre. Coupe à la fin, entre
    deux lignes, avec un marqueur explicite."""
    limite = max_tokens * 4
    if len(texte) <= limite:
        return texte
    debut = len(texte) - limite
    nl = texte.rfind("\n", 0, debut)
    debut = (nl + 1) if nl != -1 else debut
    return ("[…début du rapport hors fenêtre (tours initiaux)…]\n"
            + texte[debut:])


def contexte_historique(historique, etat):
    """Contexte conversationnel d'un appel (moyen + court terme) :
    - fenêtre glissante des N dernières contributions en texte intégral ;
    - résumé EXTRACTIF des contributions plus anciennes du tour en cours
      (titre + extrait par contribution, gratuit et déterministe — pas
      d'appel LLM par tour) ;
    - un marqueur signale les tours antérieurs non repris (leur contenu
      structurant vit dans la mémoire longue, injectée via system_prompt).
    L'historique ne contient que des messages « user » (jamais de paire
    assistant/tool) : on peut réordonner/tronquer sans casser de structure.
    La boucle d'outils du tour en cours (assistant/tool) est construite
    ailleurs et reste toujours entière — exigence de l'API."""
    ctx = etat["config"].get("contexte", {})
    n = ctx.get("max_history_messages", 5)
    # N=0 est autorisé : tout l'historique est alors résumé/écarté.
    fenetre = list(historique[-n:]) if n > 0 else []
    hors = list(historique[:-n]) if n > 0 else list(historique)
    tour = etat.get("tour_en_cours")
    prefixe = f"[Tour {tour} —"
    tour_hors = [m for m in hors if m.get("content", "").startswith(prefixe)]
    resultat = []
    if tour_hors:
        extraits = []
        for m in tour_hors:
            # retire la ligne d'en-tête « [Tour X — Agent (modèle)] »,
            # garde un extrait lisible de la contribution
            texte = m["content"].split("\n", 1)[-1].strip()
            extraits.append(f"- {texte[:240]}")
        resume = ("## Contributions précédentes du tour en cours (résumé)\n"
                  + "\n".join(extraits))
        resume = borner_tokens(resume, ctx.get("max_tokens_resume_tour", 800))
        resultat.append({"role": "user", "content": resume})
    anterieurs = len(hors) - len(tour_hors)
    if anterieurs > 0:
        resultat.append({"role": "user", "content":
                         f"[{anterieurs} contribution(s) des tours précédents non "
                         "reprises ici — décisions et pistes dans la mémoire longue.]"})
    return resultat + fenetre


def _consigne_inferences_ouvertes(registre_inferences):
    """Consigne des inférences ouvertes (mission 017) — fonction PURE pour
    être testable sans modèle : tous les identifiants bloquants sont listés
    (aucune troncature), regroupés par formulation proche SANS supprimer les
    auteurs ni les prémisses distinctes (les doublons restent des entrées
    séparées du registre de session, seuls l'affichage les rapproche)."""
    ouvertes = [i for i in registre_inferences
                if model_canonique.etat_inference(i) == "ouverte"]
    if not ouvertes:
        return None
    groupes, vus = [], set()
    for i in ouvertes:
        cle = model_canonique.normaliser(i.get("conclusion", ""))[:80]
        if cle in vus:
            continue
        vus.add(cle)
        proches = [j for j in ouvertes
                   if model_canonique.normaliser(
                       j.get("conclusion", ""))[:80] == cle]
        groupes.append((cle, proches))
    lignes = []
    for cle, proches in groupes:
        ids = ", ".join(f"{pp.get('id')} ({pp.get('agent')}, tour "
                        f"{pp.get('tour')})" for pp in proches)
        lignes.append(f"- {ids} : « {proches[0].get('conclusion')[:160]} »")
    return ("INFÉRENCES OUVERTES (elles peuvent bloquer le gate final) :\n"
            + "\n".join(lignes)
            + "\nSi une PREUVE de ce débat (retour d'outil, code exécuté, "
              "métrique relue) tranche l'une d'elles, clôturez-la avec "
              "resoudre_inference (verifiee / refutee / retiree / remplacee ; "
              "raison obligatoire ; preuve exigée pour refutee). Sinon "
              "laissez-la ouverte : un désaccord substantiel doit rester "
              "visible et peut bloquer le livrable. Une simple piste pour "
              "un cycle futur n'est PAS une inférence à résoudre.")


def _ligne_sante_session(etat):
    """SANTÉ DE SESSION (23/11/2026, autonomie d'arrêt) : visibilité agrégée
    donnée aux agents à chaque tour — échecs API, incidents, dérive cumulée.
    Au-delà de 30 % d'échecs, la consigne rappelle que DECISION ARRET est
    une décision RECEVABLE (s'arrêter coûte moins que continuer à tort)."""
    compteur = etat.get("compteur") or {}
    appels = int(compteur.get("appels") or 0)
    echecs = int(compteur.get("echecs") or 0)
    pct = (100.0 * echecs / appels) if appels else 0.0
    incidents = len(etat.get("incidents") or [])
    derive = etat.get("niveau_derive_cumul") or "DRIFT_NONE"
    ligne = (f"SANTÉ DE SESSION : {echecs}/{appels} appels en échec "
             f"({pct:.0f} %) | {incidents} incident(s) | dérive cumulée : "
             f"{derive}.")
    if pct >= 30.0 or incidents >= 3:
        ligne += (" Session dégradée : vous POUVEZ décider "
                  "« DECISION ARRET : technique — santé dégradée » au lieu "
                  "de poursuivre — c'est une décision recevable.")
    return ligne


# 30/11/2026 (076, 8e et 9e tentatives) : le Concepteur écrivait « la
# soumission de développement est lancée dans l'appel qui suit cette
# contribution » (8e, tours 3-5) puis « J'exécute : une soumission… soumission
# émise ce tour » (9e, tours 3-4) SANS jamais appeler l'outil — vérifié sur la
# chronologie des appels (aucune réponse portant un contrat avant le tour 8 ;
# ses seules réponses longues étaient ses textes finaux). Il croyait pouvoir
# publier PUIS appeler : or la première réponse sans outil clôt le tour
# (boucle_outils). Le prompt de tour ne le disait pas ; c'est dit ici.
REGLE_FIN_DE_TOUR = (
    "RÈGLE DE TOUR (mécanique) : ta première réponse SANS appel d'outil est "
    "publiée comme ta contribution et CLÔT ton tour — aucun appel n'a lieu "
    "après elle. Toute action (soumettre_developpement, demander_experience, "
    "proposer_hypothese…) doit être APPELÉE AVANT ton texte final ; une action "
    "seulement annoncée dans le texte (« je soumets », « lancée dans l'appel "
    "suivant ») n'a PAS eu lieu, et l'écrire comme faite serait une "
    "affirmation fausse.")


def interroger_agent(agent, historique, tour, etat):
    """Fait réagir un agent : appel au modèle + boucle d'outils.
    Renvoie sa contribution (texte libre final)."""
    config = etat["config"]
    messages = [{"role": "system", "content": system_prompt(agent, etat)}]
    messages += contexte_historique(historique, etat)
    messages.append({"role": "user", "content": (
        f"TOUR {tour} — C'est à toi de publier ta contribution. Tu peux d'abord "
        f"utiliser tes outils si c'est utile, puis termine par ta contribution en "
        f"texte libre (idées, analyses, propositions, réactions aux autres). "
        f"Si tu approches de la fin de ton budget d'outils, publie ta "
        f"contribution avec ce que tu as : une contribution incomplète vaut "
        f"mieux qu'aucune.")})
    if config["forum"].get("outils_experimentaux"):
        messages.append({"role": "system", "content": _ligne_sante_session(etat)})
        messages.append({"role": "system", "content": REGLE_FIN_DE_TOUR})
        modele = etat.get("modele_canonique") or {}
        if modele.get("source") == "degrade":
            # 23/11/2026 (stabilisation de la boucle ouverte) : les missions
            # RÉDIGÉES PAR LE LABO passent en mode dégradé (pas de bloc
            # MODÈLE CANONIQUE parseable) — leurs exigences de FORMAT sont
            # réinjectées mécaniquement ici, pas perdues avec la structure.
            messages.append({"role": "system", "content": (
                "MISSION EN MODE DÉGRADÉ — les exigences de format restent "
                "OBLIGATOIRES : à la fin de ta contribution finale de la "
                "session, rends la décision au format EXACT « DECISION P1 : "
                "<VERDICT> — <justification> » (ou P2/P3 si la mission les "
                "demande) ; le verdict est EXACTEMENT l'un des cinq mots "
                "suivants, sans variation de genre ni de nombre : "
                "SOUTENUE, REFUTEE, NON_CONCLUANTE, NON_TESTEE, "
                "INVALIDE_METHODOLOGIQUEMENT ; et si la mission le demande, "
                "inclus la section « ## Proposition de mission suivante "
                "(<id>) » commençant par « ## MODÈLE CANONIQUE DE LA "
                "MISSION ».")})
    # Mission 017 : les inférences ouvertes qui peuvent BLOQUER le gate sont
    # montrées AVANT chaque contribution (id, auteur, tour, formulation),
    # regroupées par formulation proche SANS jamais tronquer les identifiants
    # (un agent ne peut pas résoudre une inférence qu'il ne sait pas ouverte).
    if config["forum"].get("resoudre_inference"):
        consigne = _consigne_inferences_ouvertes(
            etat.get("registre_inferences") or [])
        if consigne:
            messages.append({"role": "system", "content": consigne})

    return boucle_outils(agent, messages, etat, tour)


def boucle_outils(agent, messages, etat, tour, outils_restreints=None,
                  max_allers_retours=None):
    """Boucle d'appels au modèle + exécution d'outils (23/11/2026 : extraite
    d'interroger_agent pour être réutilisée par le SUPERVISEUR DE RECHERCHE —
    24/11/2026). `outils_restreints` : liste de noms — seuls ces outils sont
    montrés au modèle ET exécutables (garde dure, pas seulement cosmétique)."""
    config = etat["config"]
    # outils_experimentaux (17/11/2026) : OUTILS_EXPERIMENTAUX n'est JAMAIS
    # envoyé au modèle sauf activation explicite dans config.yaml du thème —
    # Relaiflow/essai/mesia ne voient jamais demander_experience/
    # soumettre_developpement.
    outils_actifs = OUTILS
    if config["forum"].get("outils_experimentaux"):
        # Outils expérimentaux à surface OPTIONNELLE (correctifs 014h et
        # mission 015) : chacun n'est exposé qu'au thème qui le déclare
        # explicitement — les autres thèmes à outils expérimentaux
        # (recherche-ia et son cron du lundi) gardent exactement leur
        # surface d'origine. Un outil absent de ce dict est toujours exposé.
        OPTIONNELS = {"lire_resultats": "lire_resultats",
                      "inventaire_experiences": "inventaire_experiences",
                      "resoudre_inference": "resoudre_inference",
                      "lire_archives": "lire_archives",
                      "mettre_a_jour_synthese": "mettre_a_jour_synthese",
                      "mettre_a_jour_programme": "mettre_a_jour_programme",
                      "corriger_banc": "corriger_banc",
                      "signaler_impasse": "signaler_impasse",
                      "decrire_harnais": "audit_code",
                      "lire_code_harnais": "audit_code",
                      "lire_journal": "audit_code",
                      "verifier_diagnostic": "audit_code"}
        outils_actifs = OUTILS + [
            t for t in OUTILS_EXPERIMENTAUX
            if t["function"]["name"] not in OPTIONNELS
            or config["forum"].get(OPTIONNELS[t["function"]["name"]])]
    if outils_restreints is not None:
        demandes = set(outils_restreints)
        outils_actifs = [t for t in outils_actifs
                         if t["function"]["name"] in demandes]
    noms_actifs = {t["function"]["name"] for t in outils_actifs}

    # 23/11/2026 (diagnostic des contributions vides) : deux mécanismes
    # produisaient des tours vides — (1) DOMINANT : le tour s'arrêtait juste
    # après le DERNIER appel d'outil exécuté, sans laisser le modèle réagir
    # au résultat (la boucle bouclait, messages[-1] = tool → placeholder) ;
    # (2) une réponse finale sans outil mais au contenu VIDE. Correctif :
    # au dernier aller-retour, l'outil n'est PAS exécuté — un appel final
    # sans outils exige la publication ; et une réponse vide sans outils est
    # relancée une fois avec la même exigence.
    # 01/12/2026 : budget d'outils DÉDIÉ possible (le superviseur réécrit des
    # documents complets et épuisait les 16 allers-retours de la session —
    # cf. 400 en cascade de la 082) ; défaut = config du thème.
    max_ar = (max_allers_retours
              or config["forum"]["max_allers_retours_outils"])
    for i in range(max_ar):
        reponse, fournisseur, modele_id, erreurs = appeler_modele(
            agent, messages, etat, outils=outils_actifs)
        if reponse is None:
            if agent.get("invite"):
                retirer_agent(agent, etat, tour, "; ".join(erreurs))
                return (f"[AGENT RETIRÉ — « {agent['nom']} » ne peut jamais être appelé : "
                        f"{'; '.join(erreurs)}]")
            compter_appel(etat, agent, None, "aucun", erreur="; ".join(erreurs))
            signaler_incident(etat, f"Tour {tour} — {agent['nom']} : {'; '.join(erreurs)}",
                              agent["nom"])
            return f"[ÉCHEC API — {agent['nom']} : {'; '.join(erreurs)}]"

        message = reponse.choices[0].message
        # 30/11/2026 (superviseur, 11e tentative) : finish_reason == "length"
        # = sortie COUPÉE par la limite (max_tokens) — un appel d'outil émis
        # en même temps a toutes les chances d'avoir ses arguments tronqués.
        # Le json.loads échouait alors SILENCIEUSEMENT (arguments={}), l'outil
        # répondait une erreur générique et le modèle retentait la même sortie
        # à l'identique jusqu'à l'épuisement du budget. Détecté ici une fois.
        tronque = getattr(reponse.choices[0], "finish_reason", None) == "length"
        # (comptage et journalisation déjà faits dans appeler_modele)
        messages.append({"role": "assistant", "content": message.content,
                         "tool_calls": [{"id": tc.id, "type": "function",
                                         "function": {"name": tc.function.name,
                                                      "arguments": tc.function.arguments}}
                                        for tc in (message.tool_calls or [])]})
        def _publication_forcee(contexte_manquant):
            """23/11/2026 (résidu des contributions vides) : jusqu'à 3
            relances à incitation croissante pour obtenir UNE publication ;
            sinon, un placeholder de TRAÇABILITÉ (jamais de contenu inventé)."""
            incitations = [
                contexte_manquant,
                "Ta réponse est encore vide. C'est ta dernière chance : "
                "publie au moins DEUX phrases en texte libre, sans outil.",
                "Réponse vide pour la troisième fois. Écris UNE phrase, "
                "n'importe laquelle, sur l'état de ton travail ce tour, "
                "sans outil.",
            ]
            for incitation in incitations:
                messages.append({"role": "system", "content": incitation})
                reponse_r, _, _, _ = appeler_modele(
                    agent, messages, etat, outils=[])
                if reponse_r is None:
                    continue
                contenu = reponse_r.choices[0].message.content
                if contenu and contenu.strip():
                    return contenu
            return ("(contribution vide — réponses finales vides après 3 "
                    "relances ; traçabilité : " +
                    str(sum(1 for m in messages if m["role"] == "tool")) +
                    " résultats d'outils reçus ce tour, aucun texte produit)")
        if not message.tool_calls:
            if message.content:
                return message.content
            # réponse finale VIDE : relances avec exigence explicite.
            return _publication_forcee(
                "Ta réponse était vide. Publie MAINTENANT ta contribution "
                "en texte libre, sans outil.")
        if i == max_ar - 1:
            # Dernier aller-retour : ne PAS exécuter — exiger la publication.
            # 01/12/2026 (superviseur de la 082, 400 en cascade) : l'API
            # refuse un message assistant avec tool_calls NON suivi de
            # messages tool — l'incitation insérée juste après produisait
            # « An assistant message with tool_calls must be followed by
            # tool messages » sur deepseek ET together, tuant les 3 relances
            # de _publication_forcee. Fermer CHAQUE appel par un message tool
            # AVANT l'incitation (même idiome que la garde des outils
            # inconnus).
            for tc in message.tool_calls:
                messages.append({"role": "tool", "tool_call_id": tc.id,
                                 "content": ("[BUDGET D'OUTILS ÉPUISÉ] cet "
                                             "appel n'a pas été exécuté.")})
            return _publication_forcee(
                "Budget d'outils épuisé : publie MAINTENANT ta contribution "
                "en texte libre, avec les résultats d'outils déjà reçus, "
                "sans appeler d'outil.")
        for tc in message.tool_calls:
            if tc.function.name not in noms_actifs:
                # garde dure : l'outil n'était pas montré au modèle (ou a été
                # filtré par outils_restreints) — jamais exécuté.
                messages.append({"role": "tool", "tool_call_id": tc.id,
                                 "content": (f"ERREUR : l'outil « {tc.function.name} » "
                                             "n'est pas autorisé pour ce rôle.")})
                continue
            try:
                arguments = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                arguments = {}
                if tronque:
                    # Sortie coupée au milieu du JSON : dire POURQUOI et quoi
                    # faire, au lieu d'une erreur générique qui invite à
                    # répéter la même sortie (boucle observée le 30/11/2026).
                    messages.append({"role": "tool", "tool_call_id": tc.id,
                                     "content": ("[RÉPONSE TRONQUÉE — LIMITE DE "
                                                 "SORTIE] ta réponse a été coupée "
                                                 "(max_tokens) au milieu de cet "
                                                 "appel d'outil : ses arguments "
                                                 "sont illisibles et l'outil n'a "
                                                 "PAS été exécuté. Ne répète PAS "
                                                 "la même sortie : découpe la mise "
                                                 "à jour en plus petits morceaux "
                                                 "(ou résume), et rappelle l'outil.")})
                    continue
            resultat = executer_outil(tc.function.name, arguments, etat, agent, tour)
            messages.append({"role": "tool", "tool_call_id": tc.id, "content": resultat})

    dernier = messages[-1]["content"] if messages[-1]["role"] == "assistant" else ""
    return (dernier or "(pas de contribution)") + \
        "\n\n[Note : nombre maximal d'allers-retours d'outils atteint pour ce tour.]"


VERDICTS_DECISION = {"SOUTENUE", "REFUTEE", "NON_CONCLUANTE", "NON_TESTEE",
                     "INVALIDE_METHODOLOGIQUEMENT"}
SECTIONS_STRUCTURE_RAPPORT = [
    "Limites", "Conclusion", "Décisions scientifiques par proposition",
    "Couverture des preuves", "FINAL_GATE", "Inférences principales",
    "Contrôle de dérive", "Incidents", "Coûts estimés de la session"]


def extraire_structure_rapport(texte):
    """Structure factuelle DÉTERMINISTE d'un rapport de session (01/12/2026,
    boucle 3 temps, demande Christophe « lecture intégrale mais compactée ») :
    le superviseur doit voir l'INTÉGRALITÉ des faits sans charger le rapport
    entier. Extraction mécanique (zéro LLM, aucune invention possible) —
    contrairement à une mémoire régénérée par un LLM (014i : 3 expériences
    sur 4 oubliées), les sections sont RECOPIÉES, jamais résumées. On
    complète par la fenêtre de fin du rapport pour le contexte argumentatif.
    « Avancement du programme » est exclu : la grille est fournie à part."""
    decisions = collections.defaultdict(list)
    for m in re.finditer(r"D[eé]CISION\s+(P\d+)\s*:\s*(\w+)", texte, re.I):
        verdict = m.group(2).upper()
        if verdict in VERDICTS_DECISION:
            decisions[m.group(1)].append(verdict)
    sections = {}
    for titre in SECTIONS_STRUCTURE_RAPPORT:
        m = re.search(rf"^## {re.escape(titre)}\s*$", texte, re.M)
        if not m:
            continue
        suivant = re.search(r"^## ", texte[m.end():], re.M)
        fin = m.end() + suivant.start() if suivant else len(texte)
        sections[titre] = texte[m.end():fin].strip()
    status = None
    m_status = re.search(r"FINAL_STATUS = \*\*(\w+)\*\*", texte)
    if m_status:
        status = m_status.group(1)
    lignes = ["STRUCTURE FACTUELLE COMPLÈTE DU RAPPORT (extraction "
              "déterministe — les sections sont recopiées intégralement, "
              "jamais résumées) :"]
    if status:
        lignes.append(f"- Statut final : {status}")
    for prop in sorted(decisions):
        vals = decisions[prop]
        suite = (f" ; séquence : {', '.join(vals)}"
                 if len(set(vals)) > 1 else "")
        lignes.append(f"- Décisions {prop} ({len(vals)}) : "
                      f"dernière = {vals[-1]}{suite}")
    if not decisions:
        lignes.append("- Aucune décision P<num> au format canonique trouvée.")
    for titre, corps in sections.items():
        lignes.append(f"\n### Section « {titre} » :\n{corps}")
    return "\n".join(lignes)


def _decisions_du_tour(contributions, tour):
    """Verdicts P1 au format canonique des contributions d'un tour, par agent
    (01/12/2026, tours adaptatifs). Seuls les 5 verdicts canoniques comptent."""
    decisions = {}
    for c in contributions:
        if c.get("tour") != tour:
            continue
        for m in re.finditer(r"D[eé]CISION\s+P1\s*:\s*(\w+)",
                             c.get("texte", ""), re.I):
            verdict = m.group(1).upper()
            if verdict in VERDICTS_DECISION:
                decisions[c["agent"]] = verdict
    return decisions


def convergence_decisions(contributions, tour, agents_requis=3,
                          tours_consecutifs=2):
    """True si TOUS les agents actifs du tour rendent la MÊME décision P1 et
    que ce verdict est identique sur `tours_consecutifs` tours consécutifs —
    l'aboutissement est CONSTATÉ par le code, jamais auto-déclaré."""
    actifs = {c["agent"] for c in contributions if c.get("tour") == tour}
    if len(actifs) < agents_requis:
        return False
    sequence = []
    for t in range(tour - tours_consecutifs + 1, tour + 1):
        d = _decisions_du_tour(contributions, t)
        if not actifs.issubset(d.keys()):
            return False
        vals = {d[a] for a in actifs}
        if len(vals) != 1:
            return False
        sequence.append(next(iter(vals)))
    return len(set(sequence)) == 1


def proposition_presente(contributions):
    """La proposition aux marqueurs (DEBUT/FIN PROPOSITION chacun seul sur sa
    ligne, dans cet ordre) figure dans les contributions."""
    texte = "\n".join(str(c.get("texte", "")) for c in contributions)
    debut = re.search(r"^[ \t]*<!-- DEBUT PROPOSITION -->[ \t]*$", texte, re.M)
    fin = re.search(r"^[ \t]*<!-- FIN PROPOSITION -->[ \t]*$", texte, re.M)
    return bool(debut and fin and debut.end() < fin.start())


def _reinserer_schemas_syntheses():
    """08/12/2026 : les schémas SVG référencés dans les synthèses sont
    perdus à CHAQUE réécriture par le superviseur (la consigne en prose ne
    tient pas face à une réécriture LLM — vécu : technique 0/3, banalisée
    1/3 après la 211). Réinsertion DÉTERMINISTE aux ancres de chapitres,
    exécutée après chaque phase superviseur : les programmes réparent ce
    que les agents réécrivent."""
    pieces = DOSSIER / "pieces-labo"
    ancres_technique = [
        ("## Chapitre 1 — ",
         "![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)"),
        ("## Chapitre 2 — ",
         "![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)"),
        ("## Chapitre 4 — ",
         "![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)"),
        # 09/12/2026 : les structures du prototype permanent (v001/v002).
        ("## Chapitre 8 — ", [
         "![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)",
         "![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)"]),
    ]
    ancres_banalisee = [
        ("## Ce qu'on a testé",
         "![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)"),
        ("**(167) : le fil composition est CLOS",
         "![La composition rejeu_kv — rejeu dans les poids + KV de sortie](schema-composition-rejeu-kv.svg)"),
        ("## Ce qui reste ouvert",
         "![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)"),
        # 09/12/2026 : les deux structures du prototype, pour lecture banalisée.
        ("## Ce qu'on a établi en 237", [
         "![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)",
         "![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)"]),
    ]
    for nom, ancres in (("SYNTHESE-TECHNIQUE.md", ancres_technique),
                        ("SYNTHESE-BANALISEE.md", ancres_banalisee)):
        chemin = pieces / nom
        if not chemin.is_file():
            continue
        texte = chemin.read_text(encoding="utf-8")
        modifie = False
        for ancre, images in ancres:
            if ancre not in texte:
                continue
            if isinstance(images, str):
                images = [images]
            bloc = []
            for image in images:
                nom_svg = image.split("](")[1].rstrip(")")
                if nom_svg not in texte:
                    bloc.append(image)
            if bloc:
                texte = texte.replace(ancre, ancre + "\n\n"
                                     + "\n\n".join(bloc) + "\n", 1)
                modifie = True
        if modifie:
            chemin.write_text(texte, encoding="utf-8")
            print(f"réinsertion des schémas dans {nom}")


def phase_superviseur(etat, contributions, rapport, mission_id=None):
    """24/11/2026 (demande Christophe) : le SUPERVISEUR DE RECHERCHE garde la
    vue d'ensemble — à la fin de chaque session (ou à des « points d'étape »,
    toutes les `periode` missions), il relit les synthèses vivantes et les
    met à jour avec les nouveaux acquis. Agent HORS débat : jamais dans le
    roster, outils restreints (lecture + mettre_a_jour_synthese seulement).
    Config : config.forum.superviseur = {actif, modele, prompt, periode,
    nom, max_tokens}. Renvoie un dict de synthèse ou None si non exécuté."""
    cfg = etat["config"]["forum"].get("superviseur")
    if not cfg or not cfg.get("actif"):
        return None
    sessions = etat["memoire"].get("sessions", [])
    periode = max(1, int(cfg.get("periode", 1)))
    if (len(sessions) + 1) % periode != 0:
        return None  # point d'étape pas encore atteint
    modele = cfg.get("modele") or "deepseek"
    if modele not in etat["config"].get("modeles", {}):
        signaler_incident(etat, f"Superviseur : modèle « {modele} » absent "
                                "du catalogue config.yaml — phase sautée.")
        return None
    nom = cfg.get("nom") or "Superviseur-recherche"
    agent = {"nom": nom, "slug": slugify(nom),
             "role": "Superviseur de recherche — tient l'inventaire complet "
                     "des acquis du laboratoire",
             "modele": modele,
             "prompt_fichier": cfg.get("prompt") or "prompts-002/superviseur.txt",
             "connecteurs": None, "invite": False,
             # 30/11/2026 : défaut 2500 → 8192 (plafond de sortie deepseek-chat).
             # Le superviseur réécrit des documents COMPLETS (synthèse technique
             # ~1,9k tokens) : 2500 coupait l'appel d'outil au milieu du JSON →
             # arguments illisibles → retry aveugle (17 appels, contexte 17k→55k,
             # puis 400). Un défaut doit être calibré sur la tâche qu'il sert.
             "max_tokens": cfg.get("max_tokens") or 8192,
             "superviseur": True}
    emettre(etat, "superviseur_start", agent=nom, modele=modele,
            mission_id=mission_id)
    if etat.get("simulation"):
        texte = ("[SIMULATION] Superviseur : relit les synthèses et les met "
                 "à jour avec les acquis de la session.")
        emettre(etat, "superviseur_end", agent=nom, simulation=True,
                contribution=texte)
        return {"agent": nom, "simulation": True, "contribution": texte,
                "syntheses_mises_a_jour": []}
    # Suivi des fichiers de synthèse touchés pendant la phase.
    pieces = (DOSSIER / "pieces-labo")
    cibles = ["SYNTHESE-TECHNIQUE.md", "SYNTHESE-BANALISEE.md"]
    avant = {nom: (pieces / nom).stat().st_mtime_ns
             for nom in cibles if (pieces / nom).is_file()}
    # 30/11/2026 : la FIN du rapport (décisions, expériences, gate) est la
    # source factuelle du bilan — borner_tokens (début) avait fait écrire
    # une grille sur l'état de la mi-session (cf. borner_tokens_fin).
    extrait = borner_tokens_fin(rapport, cfg.get("max_tokens_rapport", 4500))
    structure = borner_tokens(extraire_structure_rapport(rapport),
                              cfg.get("max_tokens_structure", 6000))
    grille_texte = ""
    try:
        grille_texte = (DOSSIER / "serie" / "programme-avancement.yaml"
                        ).read_text(encoding="utf-8")
    except OSError:
        pass
    messages = [{"role": "system", "content": system_prompt(agent, etat)}]
    messages.append({"role": "user", "content": (
        f"FIN DE SESSION{(' — mission ' + str(mission_id)) if mission_id else ''}. "
        f"Gate final : {etat.get('gate_final', {}).get('statut', 'inconnu')}. "
        f"Voici la STRUCTURE FACTUELLE COMPLÈTE du rapport (toutes les "
        f"décisions et les sections clés, extraites mécaniquement — c'est "
        f"ta source d'exhaustivité, fie-t'y pour ce qui s'est réellement "
        f"passé) :\n\n{structure}\n\n"
        f"Voici la FIN du rapport pour le contexte argumentatif :\n\n"
        f"{extrait}\n\n"
        f"Voici la grille d'avancement ACTUELLE (tu la mets à jour avec "
        f"mettre_a_jour_programme si un verdict a été enregistré cette "
        f"session) :\n\n{borner_tokens(grille_texte, 2000)}\n\n"
        "TÂCHE : relis les synthèses actuelles (outil lire_archives), puis "
        "mets-les à jour (outil mettre_a_jour_synthese — les DEUX documents : "
        "technique puis banalisée) avec les nouveaux acquis de cette session, "
        "et mets à jour la grille d'avancement (mettre_a_jour_programme) si "
        "un verdict a été enregistré. Le document technique suit le format "
        "imposé : un chapitre par structure testée (« ## Chapitre N — <nom> »), "
        "chaque chapitre = « Structure et fonctionnement » puis « Propriétés "
        "testées et résultats » (une propriété par ligne avec son résultat). "
        "N'invente aucun résultat : uniquement ce que le rapport établit. "
        "Conserve les acquis des sessions précédentes.")})
    tour = 0  # hors tours de débat : les outils ne doivent pas croire à un tour
    outils_superviseur = ["lire_archives", "lire_resultats",
                          "inventaire_experiences", "mettre_a_jour_synthese",
                          "mettre_a_jour_programme"]

    def _fichiers_maj():
        apres = {nom: (pieces / nom).stat().st_mtime_ns
                 for nom in cibles if (pieces / nom).is_file()}
        return [nom for nom in cibles
                if nom in avant and nom in apres and apres[nom] > avant[nom]]

    tache = messages[-1]["content"]
    # 01/12/2026 : budget d'outils PROPRE au superviseur (défaut 24, config
    # superviseur.max_allers_retours) — réécrire deux synthèses complètes et
    # la grille épuisait les 16 allers-retours de la session (082).
    max_ar_superviseur = int(cfg.get("max_allers_retours") or 24)
    texte = boucle_outils(agent, messages, etat, tour,
                          outils_restreints=outils_superviseur,
                          max_allers_retours=max_ar_superviseur)
    maj = _fichiers_maj()
    if not maj and "contribution vide" in texte:
        # 30/11/2026 (boucle en 3 temps, demande Christophe) : PASSE DE
        # SECOURS — une seule — quand la phase n'a produit ni texte ni mise à
        # jour. La cause historique (troncature max_tokens) est corrigée,
        # mais une réponse vide transitoire ne doit plus geler les synthèses
        # des jours entiers. Priorité explicite à la grille, puis synthèses.
        messages_secours = [
            {"role": "system", "content": system_prompt(agent, etat)},
            {"role": "user", "content": (
                tache + "\n\nPASSE DE SECOURS — ta phase précédente a produit "
                "une contribution vide sans mettre à jour les synthèses. "
                "Priorité : mettre_a_jour_programme PUIS les DEUX synthèses ; "
                "garde les documents aussi courts que possible sans perdre "
                "d'acquis (résume les chapitres anciens).")}]
        texte = boucle_outils(agent, messages_secours, etat, tour,
                              outils_restreints=outils_superviseur,
                              max_allers_retours=max_ar_superviseur)
        maj = _fichiers_maj()
    if not maj and "contribution vide" in texte:
        # 24/11/2026 (premier exercice réel, mission 052) : le superviseur
        # avait brûlé tout son budget d'outils en lecture sans produire ni
        # texte ni mise à jour — incident TRACÉ pour que ce ne soit jamais
        # silencieux.
        signaler_incident(etat, f"Superviseur de recherche : phase sans "
                                f"texte ni mise à jour ({len(texte)} "
                                f"caractères, contribution vide après "
                                f"relances).")
    emettre(etat, "superviseur_end", agent=nom,
            syntheses_mises_a_jour=maj, contribution=texte)
    return {"agent": nom, "modele": modele,
            "contribution": texte, "syntheses_mises_a_jour": maj}


# ------------------------------------------------------------ mode simulation


def interroger_agent_simule(agent, tour, etat):
    """Version de test SANS appel API : déroule les outils pour valider tout le
    pipeline (recrutement, garde-fous, contrôle des sources, mémoire)."""
    if tour == 1 and agent["nom"] == "Explorateur":
        executer_outil("inviter_agent",
                       {"role": "Économiste des plateformes", "modele": "deepseek",
                        "justification": "je manque d'expertise en économie des "
                                         "plateformes pour évaluer la viabilité des "
                                         "modèles de revenus"},
                       etat, agent, tour)
        executer_outil("proposer_ressource",
                       {"nom": "Python (site officiel)", "url": "https://www.python.org/",
                        "categorie": "outil",
                        "description": "Langage de référence pour automatiser des services."},
                       etat, agent, tour)
        executer_outil("chercher_web",
                       {"requete": "API téléphonie programmable"}, etat, agent, tour)
        executer_outil("noter_piste",
                       {"titre": "Agents vocaux autonomes", "statut": "a_creuser",
                        "notes": "Piste simulée pour tester la mémoire."}, etat, agent, tour)
        return ("[SIMULATION] Contribution de l'Explorateur : exploration large — trois "
                "pistes esquissées (agents vocaux autonomes, conciergerie automatisée, "
                "coaching IA). Un économiste a été invité, une ressource proposée. "
                "Conformité [FAIT]/[HYPOTHESE] appliquée.")
    if tour == 1 and agent["nom"] == "Batisseur":
        refus = executer_outil("inviter_agent",
                       {"role": "Consultant stratégie", "modele": "gpt-5-preview",
                        "justification": "je manque d'expertise en stratégie pour "
                                         "challenger les idées du forum"},
                       etat, agent, tour)
        rejet = executer_outil("proposer_ressource",
                       {"nom": "Ressource de test inexistante",
                        "url": "https://example.com/forum-test-ressource-inexistante",
                        "categorie": "outil",
                        "description": "Sert uniquement à tester le rejet d'une URL morte."},
                       etat, agent, tour)
        return (f"[SIMULATION] Contribution du Bâtisseur : architecture d'un système de "
                f"génération de leads vocaux (TTS + PABX cloud + CRM).\n"
                f"- Garde-fou liste noire testé : {refus}\n- Contrôle de source testé : {rejet}")
    if tour == 1 and agent["nom"] == "Automatiseur":
        # simule l'indicateur de patience (agent_wait) du mode --live :
        # en session réelle, il est émis pendant les pauses Pollinations
        emettre(etat, "agent_wait", agent="Automatiseur",
                raison="patience pollinations (simulée)", secondes=2)
        attente = executer_outil("inviter_agent",
                       {"role": "Expert conformité télécom", "modele": "qwen3-max",
                        "mode_acces": "sans_cle",
                        "justification": "je manque d'expertise en réglementation "
                                         "télécom pour évaluer les appels automatisés"},
                       etat, agent, tour)
        return (f"[SIMULATION] Contribution de l'Automatiseur : décomposition des tâches "
                f"automatisables et goulots humains de chaque piste.\n"
                f"- Invitation mise en attente testée : {attente}")
    if tour == 2 and agent["nom"] == "Économiste des plateformes":
        return ("[SIMULATION] Contribution de l'Économiste des plateformes (invité au "
                "tour 1, présent dès le tour 2) : analyse des modèles de revenus — "
                "marketplace, abonnement, commission. Le recrutement dynamique "
                "fonctionne, l'invité voit bien les contributions précédentes.")
    return (f"[SIMULATION] Contribution de {agent['nom']} (tour {tour}) : réaction aux "
            f"contributions précédentes, distinction [FAIT]/[HYPOTHESE] conforme aux règles.")


# ------------------------------------------------------------ intégrité du modèle


def controler_integrite(etat, texte, agent, tour):
    """Model Guardian (déterministe, 0 appel LLM) : contrôle une contribution
    contre le modèle canonique, enregistre les inférences déclarées
    ([INFERENCE]…), émet un événement et renvoie le verdict. Sur conflit ou
    dérive, le verdict porte un « feedback » court à injecter dans le fil :
    le modèle canonique reste en vigueur et les agents continuent avec lui.
    Les contrôles les plus fins (question effectivement traitée, statuts des
    inférences non résolues, arbitrage des propositions) restent à l'arbitre
    finaliseur de fin de session — le garde ne fait que le déterministe sûr."""
    modele = etat.get("modele_canonique") or model_canonique.modele_vide()
    journal = etat.setdefault("journal_integrite", [])
    registre = etat.setdefault("registre_inferences", [])
    # question de référence = question ACTIVE de session (16/11/2026) : après
    # un ANGLE_CHANGE_ACCEPTED, la dérive se mesure contre la nouvelle
    # question, plus jamais contre la question canonique initiale.
    verdict = model_canonique.controler_contribution(modele, texte, journal,
                                                     agent["nom"], tour,
                                                     question=etat.get("question_active"))
    model_canonique.enregistrer_inference(registre, texte, agent["nom"], tour)
    detail = ""
    for cle in ("violations", "pivots", "escalations", "avertissements"):
        if verdict.get(cle):
            detail = verdict[cle][0].get("detail", "")
            break
    emettre(etat, "integrite_controle", agent=agent["nom"], tour=tour,
            verdict=verdict["verdict"], detail=detail)
    if verdict["verdict"] not in ("MODEL_CONFLICT", "MISSION_DRIFT"):
        return verdict
    lignes = [f"[Model Guardian — tour {tour}] La contribution de {agent['nom']} "
              f"a été signalée {verdict['verdict']}."]
    for v in verdict["violations"]:
        lignes.append(f"- {v['detail']}")
    for p in verdict["pivots"]:
        lignes.append(f"- {p['detail']}")
    lignes.append("Le modèle canonique reste EN VIGUEUR : continuez de raisonner avec "
                  "lui. Pour le modifier, utilisez l'outil proposer_changement_modele "
                  "(la proposition sera tranchée par l'arbitre finaliseur).")
    verdict["feedback"] = "\n".join(lignes)
    return verdict


def construire_modele_llm(etat):
    """PHASE MODEL_BUILD, complétion LLM (1 appel, optionnelle) : quand la
    mission n'a pas de structure « MODÈLE CANONIQUE », un modèle extrait
    question, acteurs, flux, invariants et hypothèses au format JSON. Tout
    échec renvoie le modèle dégradé (la session continue, garde moins
    puissant mais inoffensif)."""
    config = etat["config"]
    integrite = config.get("integrite_modele", {})
    pseudo = {"nom": "modélisateur", "modele": integrite.get(
        "modele_model_build", config["forum"]["synthese"].get("modele", "gpt-oss-120b")),
        "connecteurs": None}
    messages = [{"role": "system", "content":
                 "Tu es le modélisateur d'un forum d'agents. Tu extrais de la mission "
                 "le MODÈLE CANONIQUE du problème et tu réponds UNIQUEMENT en JSON, "
                 "sans texte autour, avec exactement ces clés : mission_question (string), "
                 "actors (liste de {nom, definition}), relationships (liste de "
                 "« A -> B »), invariants (liste de {id, texte} — ce qui ne doit PAS "
                 "changer), structural_hypotheses (liste de {id, texte} — ce qui reste "
                 "à prouver), definitions (liste de strings), forbidden_ambiguities "
                 "(dict terme -> [remplacements]), hors_perimetre (liste de strings)."},
                {"role": "user", "content": config["mission"].strip()[-9000:]}]
    reponse, _, _, erreurs = appeler_modele(pseudo, messages, etat, outils=None)
    if reponse is None:
        print("MODEL_BUILD : complétion LLM impossible (" + "; ".join(erreurs)
              + ") — modèle dégradé conservé.")
        return etat["modele_canonique"]
    brut = reponse.choices[0].message.content
    if not brut or not brut.strip():
        print("MODEL_BUILD : réponse vide du modèle — modèle dégradé conservé.")
        return etat["modele_canonique"]
    try:
        debut, fin = brut.index("{"), brut.rindex("}") + 1
        donnees = json.loads(brut[debut:fin])
    except (ValueError, json.JSONDecodeError):
        print("MODEL_BUILD : JSON illisible — modèle dégradé conservé.")
        return etat["modele_canonique"]
    modele = model_canonique.modele_depuis_json(donnees, config["mission"].strip())
    return modele


def arbitre_integrite(etat, contributions):
    """Fin de session : passe d'intégrité (validation déterministe des
    inférences, détection de pseudo-convergence, niveau de dérive) puis, si
    configuré et hors simulation, UN appel LLM d'arbitrage (question
    effectivement traitée, statut des inférences non résolues, approbation ou
    rejet des propositions de changement de modèle). Le LLM arbitre, le code
    applique via les fonctions déterministes du module."""
    modele = etat.get("modele_canonique") or model_canonique.modele_vide()
    registre = etat.setdefault("registre_inferences", [])
    journal = etat.setdefault("journal_integrite", [])
    changements = etat.setdefault("changements_modele", [])
    model_canonique.valider_inferences(modele, registre)
    convergence = model_canonique.detecter_pseudo_convergence(registre)
    resultat = {"niveau_derive": model_canonique.niveau_derive(modele, journal),
                "convergence": convergence,
                "question_effective": None, "remarques": [],
                "inferences": registre, "changements": changements,
                # champ structuré de la demande SEO (16/11/2026) : UNVERIFIED
                # par défaut, seul l'arbitre finaliseur peut le faire évoluer
                # (avec une raison écrite). Le gate final le consomme.
                "seo_demand_status": etat.get("seo_demand_status"),
                "seo_demand_raison": None,
                "angles": etat.get("propositions_angle", [])}
    integrite = etat["config"].get("integrite_modele", {})
    if integrite.get("arbitre_llm") and not etat["simulation"] and contributions:
        resultat = _arbitre_llm(etat, resultat, contributions)
    return resultat


def _appliquer_decisions_angles(etat, resultat, donnees):
    """Applique les décisions d'angle de l'arbitre finaliseur. Extraite de
    _arbitre_llm le 09/12/2026 pour être testable sans appel LLM — et pour
    porter la garde angles_autorises sur le CHEMIN ARBITRE (dérive de la
    237 : le flag ne gatait que l'outil proposer_angle, l'arbitre acceptait
    quand même la proposition — la question active d'une mission
    scientifique était déviée malgré la garde)."""
    angles = model_canonique.angles_a_arbitrer(resultat["angles"])
    for idx_cle, decision in (donnees.get("angles") or {}).items():
        try:
            idx = int(idx_cle)
            prop = angles[idx]
        except (ValueError, IndexError, TypeError):
            continue
        if not isinstance(decision, dict) or decision.get("decision") not in ("accepte", "rejete"):
            continue
        deja_active = prop["statut"] == "ACCEPTEE_MECANIQUEMENT"
        if decision["decision"] == "accepte":
            if not etat["config"]["forum"].get("angles_autorises", True):
                # 09/12/2026 (dérive de la 237, retrouvée par l'analyse
                # externe) : même règle que l'outil — la question d'une
                # mission scientifique est fixée par la désignation.
                prop["statut"] = "REFUSEE_MECANIQUEMENT"
                prop["raison"] = ("angles désactivés sur ce thème "
                                  "(angles_autorises: false) — la question "
                                  "d'une mission scientifique est fixée par "
                                  "la désignation, pas déviable en session")
                resultat["remarques"].append(
                    f"angle NON appliqué (angles_autorises: false) : "
                    f"« {prop['question']} »")
                continue
            if deja_active:
                # 16/11/2026 (relance) : l'arbitre confirme l'angle accepté
                # mécaniquement en début de session — il reste la question
                # active, seule la trace change (revue explicite).
                prop["statut"] = "CONFIRMEE_PAR_ARBITRE"
                prop["raison"] = str(decision.get("raison") or "")
                resultat["remarques"].append(
                    f"angle déjà actif confirmé par l'arbitre : « {prop['question']} »")
            else:
                prop["statut"] = "ACCEPTEE_PAR_ARBITRE"
                prop["raison"] = str(decision.get("raison") or "")
                # 16/11/2026 (req. 2) : chemin unique de validation — la
                # question active est REMPLACÉE (une seule vérité) et
                # l'historique des angles conserve la précédente.
                model_canonique.appliquer_angle_accepte(etat, prop["question"],
                                                        mode="arbitre")
                emettre(etat, "angle_change_accepte", agent=prop["agent"],
                        tour=prop["tour"], question=prop["question"], mode="arbitre")
                resultat["remarques"].append(
                    f"angle accepté par l'arbitre : « {prop['question']} »")
        else:
            prop["statut"] = "REJETEE_PAR_ARBITRE"
            prop["raison"] = str(decision.get("raison") or "")
            if deja_active and etat.get("question_active") == prop["question"]:
                # fail closed (16/11/2026, relance) : l'arbitre invalide
                # l'angle sur lequel la pièce a été rédigée (ex. paraphrase
                # d'une clause interdite). question_active redevient vide →
                # le gate final rejette (MISSION_CONFLICT non résolu).
                etat["question_active"] = None
                emettre(etat, "angle_change_rejete", agent=prop["agent"],
                        tour=prop["tour"], question=prop["question"],
                        raison=prop["raison"])
                resultat["remarques"].append(
                    f"angle actif rejeté par l'arbitre : « {prop['question']} » — "
                    "question active invalidée (gate final : REJECTED)")


def _arbitre_llm(etat, resultat, contributions):
    """L'arbitre finaliseur (1 appel LLM). Il juge ce que le déterministe ne
    sait pas juger, et uniquement cela : la question effectivement traitée
    (dérive), les inférences restées UNRESOLVED/PROPOSED, les MODEL_CHANGE_PROPOSAL
    (approbation avec preuve obligatoire, sinon rejet), la demande SEO
    (seo_demand_status, avec raison écrite) et les propositions d'angle restées
    EN_ATTENTE_ARBITRE. Repli silencieux sur le déterministe en cas d'échec —
    la session ne dépend pas de lui. Le gate final est calculé APRÈS par
    model_canonique.composants_gate : l'arbitre influence des composants,
    il ne décide jamais LIVRABLE_OK/HOLD/REJECTED lui-même."""
    modele = etat["modele_canonique"]
    config = etat["config"]
    integrite = config.get("integrite_modele", {})
    pseudo = {"nom": "arbitre du modèle", "modele": integrite.get(
        "modele_arbitre", config["forum"]["synthese"].get("modele", "gpt-oss-120b")),
        "connecteurs": None}
    resume = model_canonique.resume_modele(modele, 900)
    texte = "\n\n".join(f"« {c['agent']} » : {c['texte']}"
                        for c in contributions)[-9000:]
    non_resolues = [i for i in resultat["inferences"]
                    if i["statut"] in ("INFERENCE_PROPOSED", "INFERENCE_UNRESOLVED")]
    propositions = [c for c in resultat["changements"] if c["statut"] == "UNRESOLVED"]
    # 16/11/2026 (relance) : l'arbitre revoit AUSSI l'angle accepté mécaniquement
    # en début de session (MISSION_CONFLICT) — l'anti-doublon mécanique ne refuse
    # que le verbatim, une paraphrase de clause interdite doit pouvoir être
    # invalidée en fin de session (fail closed : question active retirée).
    angles = model_canonique.angles_a_arbitrer(resultat["angles"])
    consigne = (
        "Tu es l'arbitre de l'intégrité du modèle canonique d'un forum d'agents.\n"
        "Contrôle 1 — la question EFFECTIVEMENT traitée par le débat : compare à la "
        "QUESTION ACTIVE de session (fournie ci-dessous ; après un changement "
        "d'angle, la question canonique d'origine ne sert plus de référence "
        "rédactionnelle). Niveau de dérive DRIFT_NONE, DRIFT_MINOR, DRIFT_MAJOR "
        "ou DRIFT_CRITICAL. Le champ question_effective que tu renseignes est "
        "INFORMATIF (affiché au rapport) : la question ACTIVE ci-dessous reste la "
        "SEULE référence rédactionnelle — ne juge jamais la dérive contre une "
        "question qui n'est plus active.\n"
        "Contrôle 2 — pour chaque inférence non résolue : VALIDATED (prémisses "
        "suffisantes, pas de contradiction) ou REJECTED (fallacieuse, contredit un "
        "invariant, prémisses absentes) ; UNRESOLVED reste permis si rien ne permet "
        "de trancher. Les inférences marquées implicite:true viennent de la prose "
        "du livrable (détectées par marqueur lexical : donc, par conséquent, "
        "si…alors, ne peut que…) : tranche-les avec la même rigueur — une "
        "conclusion opérationnelle que le texte ne prouve pas doit être REJECTED "
        "ou UNRESOLVED, jamais ignorée si le livrable la publie. PRÉFÈRE une "
        "réécriture en RECOMMANDATION (champ reformulation, ex. « Je recommande "
        "de formaliser… ») quand elle élimine proprement une inférence non "
        "appuyée : la recommandation n'est pas un fait, elle ne bloque plus la "
        "publication.\n"
        "Contrôle 3 — pour chaque proposition de changement de modèle : approuve "
        "SEULEMENT avec une preuve (source CLAIM_SUPPORTE ou argument vérifiable), "
        "sinon rejette.\n" +
        ("Contrôle 4 — la mission exige une requête SEO validée : tranche "
         "seo_demand_status = VALIDATED (requête démontrée correspondre à une "
         "demande réelle du public cible), PLAUSIBLE (cohérente avec le persona "
         "mais non démontrée), WRONG_PERSONA (vise un autre public que celui de "
         "la mission) ou UNVERIFIED (rien ne permet de trancher), et écris "
         "seo_demand_raison. Ne valide JAMAIS sur une simple hypothèse.\n"
         if resultat.get("seo_demand_status") else "") +
        ("Contrôle 5 — pour chaque proposition d'angle : "
         "{\"decision\": \"accepte|rejete\", \"raison\": string}. N'accepte que "
         "si l'angle respecte la mission et apporte une valeur neuve (pas une "
         "reformulation de la question interdite, pas un doublon de page "
         "publiée). Une proposition marquée « déjà ACTIVE » a été acceptée "
         "mécaniquement en début de session (MISSION_CONFLICT) et la pièce a "
         "été rédigée dessus : ne la REJETTE que pour une violation nette de "
         "la mission (ex. paraphrase de la question interdite) — sinon "
         "confirme-la (\"accepte\").\n" if angles else "") +
        "Contrôle 6 — anti-doublon SÉMANTIQUE (16/11/2026) : compare la requête "
        "SEO visée par la pièce et la question active aux familles INTERDITES par "
        "la mission et aux pages déjà publiées (listées dans le modèle). Raisonne "
        "sur l'intention : « mon client m'impose sa PA », « plateforme agréée "
        "imposée par mon client » et « plateforme choisie par le client » sont la "
        "MÊME famille de requête. duplicate_angle_status = ANGLE_DUPLICATE "
        "(même intention qu'une page publiée ou qu'une famille interdite) | "
        "ANGLE_OVERLAP (chevauchement important) | ANGLE_UNCERTAIN (tu ne peux "
        "pas trancher) | ANGLE_UNIQUE, avec duplicate_angle_raison. ANGLE_DUPLICATE "
        "empêche LIVRABLE_OK, même si la demande SEO est validée : une demande "
        "forte peut signifier « améliorer la page existante », pas « créer une "
        "page concurrente ».\n"
        "Contrôle 7 — ALIGNEMENT (16/11/2026) : la pièce finale traite-t-elle la "
        "DERNIÈRE question active ? Compare le SUJET de la question active (ce qui "
        "ne relève pas de la famille « l'entreprise utilisatrice impose sa PA ») au "
        "titre, à la requête SEO visée et au sujet réel de la pièce. "
        "active_question_alignment = ALIGNED | PARTIAL | MISALIGNED avec "
        "active_question_alignment_raison. MISALIGNED empêche LIVRABLE_OK.\n"
        "Contrôle 2bis — REQUALIFICATION D'IMPACT (01/12/2026) : les impacts "
        "sont classés par MOTS-CLÉS déterministes ; une inférence peut avoir "
        "été classée LEGAL_REGULATORY à tort (ex. « loi » au sens scientifique : "
        "loi dose-réponse, loi de mise à jour, famille de lois). Si TU lis une "
        "inférence dont l'impact mot-clé est manifestement faux (scientifique ou "
        "opérationnelle, pas juridique), requalifie-la : impacts_requalifies = "
        "{\"<id>\": {\"impact\": \"OPERATIONAL|EDITORIAL_MINOR|RESEARCH_LIMITATION|"
        "STRUCTURAL|PRODUCT\", \"raison\": string}}. Ne requalifie QUE sur une "
        "lecture claire ; en cas de doute, n'inscris rien (le doute reste "
        "bloquant, fail closed).\n"
        "Réponds UNIQUEMENT en JSON, sans texte autour : "
        "{\"niveau_derive\": \"DRIFT_...\", \"question_effective\": string, "
        "\"inferences\": {\"<id>\": \"VALIDATED|REJECTED|UNRESOLVED\" ou "
        "{\"statut\": \"...\", \"reformulation\": string}}, "
        "\"impacts_requalifies\": {\"<id>\": {\"impact\": string, \"raison\": "
        "string}}, "
        "\"changements\": {\"<id>\": {\"decision\": \"approuve|rejete\", "
        "\"preuve\": string, \"raison\": string}}, "
        "\"seo_demand_status\": \"VALIDATED|PLAUSIBLE|WRONG_PERSONA|UNVERIFIED\", "
        "\"seo_demand_raison\": string, "
        "\"angles\": {\"<index>\": {\"decision\": \"accepte|rejete\", "
        "\"raison\": string}}, "
        "\"duplicate_angle_status\": \"ANGLE_UNIQUE|ANGLE_OVERLAP|ANGLE_DUPLICATE|"
        "ANGLE_UNCERTAIN\", \"duplicate_angle_raison\": string, "
        "\"active_question_alignment\": \"ALIGNED|PARTIAL|MISALIGNED\", "
        "\"active_question_alignment_raison\": string, \"remarques\": [string]}\n\n"
        "Question active de session : " + str(etat.get("question_active") or "AUCUNE") +
        "\nQuestion initiale (historique) : " + str(modele.get("mission_question") or "AUCUNE") +
        "\nAngles acceptés (historique) : " + json.dumps(etat.get("angle_history") or [],
                                                     ensure_ascii=False) +
        "\nModèle canonique :\n" + resume + "\n\nContributions :\n" + texte +
        "\n\nInférences non résolues :\n" + json.dumps(
            [{"id": i["id"], "premises": i["premises"],
              "conclusion": i["conclusion"], "assumptions": i["assumptions"],
              "implicite": bool(i.get("implicite")),
              "marqueurs": i.get("marqueurs", [])}
             for i in non_resolues], ensure_ascii=False) +
        "\n\nPropositions de changement :\n" + json.dumps(
            [{"id": c["id"], "invariant": c["invariant"], "ancien": c.get("ancien"),
              "proposition": c["proposition"], "justification": c["justification"],
              "sources": c["sources"]} for c in propositions], ensure_ascii=False) +
        ("\n\nPropositions d'angle :\n" + json.dumps(
            [{"index": idx, "question": p["question"], "agent": p["agent"],
              "statut": ("déjà ACTIVE — acceptée mécaniquement"
                         if p["statut"] == "ACCEPTEE_MECANIQUEMENT" else "en attente"),
              "justification": p.get("justification", "")}
             for idx, p in enumerate(angles)], ensure_ascii=False)
         if angles else ""))
    messages = [{"role": "system", "content":
                 "Tu es l'arbitre de l'intégrité du modèle dans un forum d'agents. "
                 "Tu réponds UNIQUEMENT en JSON, sans texte autour."},
                {"role": "user", "content": consigne}]
    reponse, _, _, erreurs = appeler_modele(pseudo, messages, etat, outils=None)
    if reponse is None:
        resultat["remarques"].append("arbitre LLM indisponible (" + "; ".join(erreurs)
                                     + ") — repli déterministe.")
        return resultat
    brut = reponse.choices[0].message.content
    if not brut or not brut.strip():
        # vu en session réelle le 27/10/2026 : le fournisseur renvoie une
        # réponse sans contenu (None) → AttributeError sur brut.index. Repli
        # déterministe comme pour les autres échecs de l'arbitre.
        resultat["remarques"].append("arbitre LLM : réponse vide — repli déterministe.")
        return resultat
    try:
        debut, fin = brut.index("{"), brut.rindex("}") + 1
        donnees = json.loads(brut[debut:fin])
    except (ValueError, json.JSONDecodeError):
        resultat["remarques"].append("arbitre LLM : JSON illisible — repli déterministe.")
        return resultat
    niveau = donnees.get("niveau_derive")
    if niveau in model_canonique.NIVEAUX_DRIFT:
        resultat["niveau_derive"] = niveau
    resultat["question_effective"] = donnees.get("question_effective")
    resultat["remarques"].extend(
        str(r) for r in (donnees.get("remarques") or []) if str(r).strip())
    for id_inf, requal in (donnees.get("impacts_requalifies") or {}).items():
        # 01/12/2026 (086) : requalification SÉMANTIQUE de l'impact par
        # l'arbitre — trace consignée, respectée par qualifier_impact_inference
        # au recalcul du gate (le déterministe ne doit pas l'écraser).
        inf = next((i for i in resultat["inferences"] if i["id"] == id_inf), None)
        if inf is None or not isinstance(requal, dict):
            continue
        impact = requal.get("impact")
        if impact not in model_canonique.IMPACTS_VALIDES:
            continue
        inf["impact"] = impact
        inf["impact_requalifie"] = {"par": "arbitre finaliseur",
                                    "raison": str(requal.get("raison") or "")}
        resultat["remarques"].append(
            f"impact de {id_inf} requalifié par l'arbitre : {impact}")
    for id_inf, valeur in (donnees.get("inferences") or {}).items():
        # valeur = "VALIDATED|REJECTED|UNRESOLVED" ou {"statut": ..., "reformulation": ...}
        reformulation = None
        if isinstance(valeur, dict):
            statut, reformulation = valeur.get("statut"), valeur.get("reformulation")
        else:
            statut = valeur
        if statut not in ("INFERENCE_VALIDATED", "INFERENCE_REJECTED"):
            continue
        inf = next((i for i in resultat["inferences"] if i["id"] == id_inf), None)
        if not inf or inf["statut"] not in ("INFERENCE_PROPOSED", "INFERENCE_UNRESOLVED"):
            continue
        if reformulation and str(reformulation).strip():
            # réécriture en RECOMMANDATION (16/11/2026) : la formulation n'est
            # plus présentée comme un fait — elle sort des inférences
            # bloquantes du gate (INFERENCE_REFORMULEE).
            inf["statut"] = "INFERENCE_REFORMULEE"
            inf["reformulation"] = str(reformulation).strip()
            inf["review_reason"] = "arbitre finaliseur (LLM) — réécrit en recommandation"
        else:
            inf["statut"] = statut
            inf["review_reason"] = "arbitre finaliseur (LLM)"
    seo_status = donnees.get("seo_demand_status")
    if seo_status in model_canonique.STATUTS_SEO and resultat.get("seo_demand_status"):
        resultat["seo_demand_status"] = seo_status
        resultat["seo_demand_raison"] = str(donnees.get("seo_demand_raison") or "")
        etat["seo_demand_status"] = seo_status
        etat["seo_demand_raison"] = resultat["seo_demand_raison"]
        emettre(etat, "seo_demand_tranche", statut=seo_status,
                raison=resultat["seo_demand_raison"])
    _appliquer_decisions_angles(etat, resultat, donnees)
    for id_chg, decision in (donnees.get("changements") or {}).items():
        if not isinstance(decision, dict) \
                or decision.get("decision") not in ("approuve", "rejete"):
            continue
        if decision["decision"] == "rejete":
            model_canonique.rejeter_changement(resultat["changements"], id_chg,
                                               decision.get("raison", ""))
            continue
        res = model_canonique.approuver_changement(
            modele, resultat["changements"], id_chg,
            preuve=decision.get("preuve", ""),
            raison=decision.get("raison", ""),
            impact=decision.get("impact", ""))
        if res["statut"] == "ERREUR":
            resultat["remarques"].append(
                f"changement {id_chg} non appliqué : {res['detail']}")
    # 16/11/2026 (req. 3-5) : l'arbitre peut TRANCHER sémantiquement
    # l'anti-doublon (verdict structuré) et l'alignement question active ↔
    # pièce — consommés à la fin pour primer sur tout verdict déterministe
    # intermédiaire. Si l'arbitre ne tranche pas, le déterministe s'applique
    # (composants_gate).
    dup = donnees.get("duplicate_angle_status")
    if dup in model_canonique.VERDICTS_ANGLE:
        etat["duplicate_angle_status"] = dup
        etat["duplicate_angle_raison"] = str(donnees.get("duplicate_angle_raison") or "")
        resultat["duplicate_angle_status"] = dup
    align = donnees.get("active_question_alignment")
    if align in model_canonique.STATUTS_ALIGNEMENT:
        etat["alignment_status"] = align
        resultat["active_question_alignment"] = align
    return resultat


# ------------------------------------------------------------ synthèse finale


def synthese_finale(etat, contributions):
    """Demande à un modèle une synthèse « Pistes émergentes » pour le rapport.
    Renvoie (texte, erreur) — texte vaut None si la synthèse est impossible."""
    config = etat["config"]
    spec = config["forum"]["synthese"]
    if not spec.get("active") or etat["simulation"]:
        return None, None
    texte = "\n\n".join(f"« {c['agent']} » : {c['texte']}" for c in contributions)[-14000:]
    pseudo = {"nom": "secrétaire de séance", "modele": spec["modele"], "connecteurs": None}
    messages = [{"role": "system", "content":
                 "Tu es le secrétaire de séance d'un forum exploratoire. Tu synthétises "
                 "en français, sans juger la faisabilité et sans départager les pistes."},
                {"role": "user", "content":
                 "Voici les contributions du forum. Produis une synthèse concise intitulée "
                 "« Pistes émergentes » : liste à puces des pistes les plus prometteuses, "
                 "avec 1 à 2 lignes chacune.\n\n" + texte}]
    reponse, _, _, erreurs = appeler_modele(pseudo, messages, etat, outils=None)
    if reponse is None:
        return None, f"synthèse impossible : {'; '.join(erreurs)}"
    return reponse.choices[0].message.content, None


def _gate_config(config):
    """Configuration du gate : elle vit sous `integrite_modele.gate`, JAMAIS
    à la racine de la config (piège trouvé par les tests de la mission 015 —
    `config["gate"]` est silencieusement vide, donc le mode scientifique ne
    s'activait jamais et le composant decision_scientifique n'apparaissait
    pas)."""
    return (config.get("integrite_modele") or {}).get("gate") or {}


def _propositions_mission(config):
    """Propositions scientifiques déclarées par la mission (§4.1)."""
    return [str(x) for x in (_gate_config(config).get("propositions") or [])]


def synthese_reconciliation(etat, contributions):
    """Synthèse finale de RÉCONCILIATION (mission 015 §4.3).

    La section « Pistes émergentes » de `synthese_finale` ne réconcilie
    rien : elle liste des pistes. Et le corps du rapport est une
    concaténation chronologique — c'est ainsi qu'une recommandation
    explicitement réfutée au tour 8 (la théorie « il faut mettre le script
    dans banc/ ») s'est retrouvée telle quelle dans les recommandations
    finales de la mission 014.

    Cette synthèse part donc des éléments STRUCTURÉS déjà calculés
    mécaniquement — décisions par proposition, états des inférences,
    couverture des preuves — et demande explicitement de dire quelle
    position l'emporte et laquelle est abandonnée, avec sa raison. Le
    modèle réconcilie, il ne décide pas : les verdicts restent ceux du
    gate, qu'il n'a pas le droit de contredire.

    Renvoie (texte, erreur) ; (None, None) si désactivée."""
    config = etat["config"]
    if not config["forum"].get("synthese_reconciliation") or etat["simulation"]:
        return None, None
    spec = config["forum"].get("synthese") or {}
    gate = etat.get("gate_final") or {}
    decisions = model_canonique.extraire_decisions_scientifiques(
        contributions,
        [str(p).upper() for p in _propositions_mission(config)])
    inferences = etat.get("registre_inferences") or []
    etats_inf = [f"{i.get('id')} : {model_canonique.etat_inference(i)} — "
                 f"{str(i.get('conclusion'))[:160]}" for i in inferences]
    couv = etat.get("couverture_preuves") or {}
    faits = [
        "DÉCISIONS RENDUES (verdicts mécaniquement relevés, à ne pas contredire) : "
        + (", ".join(f"{p}={d['verdict']}" for p, d in decisions["decisions"].items())
           or "aucune"),
        f"COUVERTURE DES PREUVES : expériences valides relues = {couv.get('couvertes') or []} ; "
        f"non relues = {couv.get('manquantes') or []} ; "
        f"écartées avec motif = {[e['experience_id'] for e in couv.get('ecartees') or []]}",
        "ÉTATS DES INFÉRENCES : " + (" | ".join(etats_inf) or "aucune"),
        f"STATUT DU GATE : {gate.get('statut')} — "
        + "; ".join(gate.get("raisons") or []) or "",
    ]
    texte = "\n\n".join(f"« {c['agent']} » : {c['texte']}"
                        for c in contributions)[-12000:]
    pseudo = {"nom": "rapporteur de réconciliation",
              "modele": spec.get("modele", "gpt-oss-120b"), "connecteurs": None}
    messages = [
        {"role": "system", "content":
         "Tu rédiges la synthèse de réconciliation finale d'une session "
         "scientifique. Tu ne décides RIEN : les verdicts te sont donnés et tu "
         "ne peux pas les contredire. Ton travail est de réconcilier le débat : "
         "dire quelle position l'emporte, laquelle est abandonnée et POURQUOI, "
         "en français, sans réécrire l'histoire et sans inventer de chiffre."},
        {"role": "user", "content":
         "ÉLÉMENTS STRUCTURÉS DE LA SESSION :\n" + "\n".join(faits)
         + "\n\nCONTRIBUTIONS (extrait final) :\n" + texte
         + "\n\nProduis une synthèse en quatre parties, sans en ajouter :\n"
           "1. Ce qui est établi — par proposition, avec le verdict rendu et la "
           "preuve qui le fonde (identifiant d'expérience + métrique).\n"
           "2. Ce qui a été abandonné en cours de session — chaque position "
           "retirée ou réfutée, avec la preuve qui l'a écartée. N'omets aucune "
           "recommandation réfutée : une proposition contredite ne doit PAS "
           "survivre dans les recommandations finales.\n"
           "3. Ce qui reste ouvert — désaccords non tranchés et preuves qui "
           "manquent pour les trancher.\n"
           "4. Limites assumées — ce que le protocole ne permet pas de conclure."}]
    reponse, _, _, erreurs = appeler_modele(pseudo, messages, etat, outils=None,
                                            max_tokens=2200)
    if reponse is None:
        return None, f"synthèse de réconciliation impossible : {'; '.join(erreurs)}"
    return (reponse.choices[0].message.content or None), None


# ------------------------------------------------------------ livrable formel


def controler_livrable_session(etat, contributions):
    """Contrôle mécanique du livrable de fin de session (P0-2 du 27/10/2026).
    Actif uniquement si la mission exige un livrable formel (elle porte les
    marqueurs DEBUT PIECE / FIN PIECE). Déterministe : comptage des
    marqueurs, fermeture propre, aucune contribution intercalée, notes de
    vérification complètes. Renvoie None si la mission n'exige pas de
    livrable, sinon le résultat de model_canonique.controler_livrable
    (stocké dans etat["controle_livrable"])."""
    mission = etat["config"]["mission"].strip()
    if (model_canonique.MARQUEUR_DEBUT_PIECE not in mission
            or model_canonique.MARQUEUR_FIN_PIECE not in mission):
        return None
    controle = model_canonique.controler_livrable(contributions, mission)
    etat["controle_livrable"] = controle
    emettre(etat, "livrable_controle", statut=controle["statut"],
            defauts=[d["code"] for d in controle["defauts"]],
            debut=controle["debut"], fin=controle["fin"])
    return controle


def extraire_piece_deterministe(contributions):
    """01/12/2026 (assembleur mort en cascade, 077/079/083/084/089) : repli
    SANS LLM — la DERNIÈRE pièce encadrée (DEBUT/FIN PIECE chacun seul sur
    sa ligne, écart ≤ 12000 car.) écrite par les agents pendant la session,
    recopiée telle quelle avec ses marqueurs. Zéro invention, zéro appel :
    les agents ont déjà rédigé la pièce au format exigé, l'assemblage LLM
    n'est qu'un polissage."""
    texte = "\n".join(str(c.get("texte", "")) for c in contributions or [])
    debuts = list(re.finditer(
        r"^[ \t]*" + model_canonique.MARQUEUR_DEBUT_PIECE + r"[ \t]*$",
        texte, re.M))
    fins = list(re.finditer(
        r"^[ \t]*" + model_canonique.MARQUEUR_FIN_PIECE + r"[ \t]*$",
        texte, re.M))
    for dm in reversed(debuts):
        for fm in fins:
            if fm.start() > dm.end() and fm.start() - dm.end() <= 12000:
                corps = texte[dm.end():fm.start()].strip()
                if corps:
                    return texte[dm.start():fm.end()]
    return None


def assembler_piece_deterministe(etat, contributions):
    """02/12/2026 (durcissement du correctif 23) : si AUCUNE pièce encadrée
    n'existe dans les contributions, assembler un brouillon HONNÊTE de
    secours — titre de la mission, corps = dernières contributions
    recopiées (marqueurs parasites retirés), notes = extraites des
    contributions ou, à défaut, comptage factuel des lectures et
    soumissions de la session. Zéro invention : chaque phrase vient de la
    session. Le contrôle mécanique reste le juge (fail-closed conservé :
    un brouillon trop pauvre reste invalide)."""
    if not contributions:
        return None
    titre = (etat.get("config", {}).get("mission", "").strip()
             .splitlines() or ["Mission"])[0][:120]
    corps = "\n\n".join(str(c.get("texte", "")) for c in contributions[-4:])
    corps = corps.replace(model_canonique.MARQUEUR_DEBUT_PIECE, "") \
                 .replace(model_canonique.MARQUEUR_FIN_PIECE, "")
    corps = corps[-6000:]
    notes = _extraire_notes_contributions(contributions) \
        or _notes_factuelles_session(etat)
    return ("<!-- DEBUT PIECE -->\n"
            f"**Titre** : {titre}\n\n"
            f"{corps}\n\n"
            f"## Notes de vérification\n\n{notes}\n"
            "<!-- FIN PIECE -->")


def _extraire_notes_contributions(contributions):
    """23/11/2026 (complétion mécanique des notes) : extrait la section
    « Notes de vérification » des contributions du labo (son propre texte,
    jamais inventé) — le ré-assemblage LLM la perdait régulièrement."""
    meilleure = ""
    for c in contributions or []:
        texte = c.get("texte") or ""
        m = re.search(
            r"(?im)^(?:#{1,4}|\*{1,2})?\s*Notes de vérification"
            r"[\s:\*]*(.*?)(?=\n#{1,4}\s|\Z)",
            texte, re.S)
        if m:
            section = m.group(1).strip()
            if len(section) > len(meilleure):
                meilleure = section
    return meilleure[:1500]


def _notes_factuelles_session(etat):
    """03/12/2026 : comptage factuel de la session (jamais inventé) — notes
    de dernier recours quand aucune contribution ne porte de section
    « Notes de vérification »."""
    return ("Brouillon mécanique de secours (aucune pièce encadrée produite "
            "par les agents) — faits de session : "
            f"{len(etat.get('experiences_lues') or [])} lecture(s) "
            f"d'expérience enregistrée(s), "
            f"{int(etat.get('soumissions_utilisees', 0) or 0)} "
            "soumission(s) de développement.")


def _normaliser_notes_piece(piece, notes):
    """03/12/2026 (cause racine de notes_absentes) : rend la section
    « Notes de vérification » conforme au contrôle mécanique — un titre
    markdown (#{1,4}) SEUL sur sa ligne, suivi d'un contenu non vide. Le
    gras inline que les agents et l'ancien code produisaient
    (**Notes de vérification** : …) n'est JAMAIS reconnu par le contrôle
    (vérifié par exécution directe — correctif 23 du 23/11 et brouillon du
    02/12 échouaient tous deux). Ne touche à rien si la pièce a déjà une
    section conforme non vide ; sans marqueur FIN PIECE, no-op (le contrôle
    signalera le défaut réel, jamais de texte inventé hors pièce)."""
    notes = (notes or "").strip()
    if not notes:
        return piece
    m = re.search(r"^#{1,4}\s*notes?\s+de\s+v[ée]rification\s*$",
                  piece, re.I | re.M)
    if m:
        suite = piece[m.end():]
        if model_canonique.MARQUEUR_FIN_PIECE in suite:
            suite = suite.split(model_canonique.MARQUEUR_FIN_PIECE, 1)[0]
        if re.search(r"\S", suite):
            return piece  # déjà conforme : ne pas écraser les notes réelles
    piece = re.sub(
        r"(?im)^[ \t]*\*{1,2}\s*Notes de vérification[ \t]*:?[^\n]*\n?",
        "", piece)
    piece = re.sub(
        r"(?im)^[ \t]*#{1,4}\s*notes?\s+de\s+v[ée]rification[ \t]*\n?",
        "", piece)
    return piece.replace(
        "<!-- FIN PIECE -->",
        f"## Notes de vérification\n\n{notes}\n<!-- FIN PIECE -->", 1)


def reassembler_livrable(etat, contributions, controle):
    """Ré-assemblage du livrable (1 appel LLM) : l'« Assembleur du livrable »
    reprend le rôle de l'Éditeur final et refait l'assemblage à partir des
    contributions existantes. Il n'ajoute AUCUN fait, source ou URL qui ne
    figure pas déjà dans la session — il remet seulement la pièce au format
    exigé par la mission. Renvoie le texte produit, ou None en cas d'échec
    (la session continue, le défaut reste signalé au rapport)."""
    config = etat["config"]
    spec = config["forum"]["synthese"]
    pseudo = {"nom": "assembleur du livrable", "modele": spec["modele"],
              "connecteurs": None}
    defauts = "\n".join(f"- {d['code']} : {d['detail']}" for d in controle["defauts"])
    # Bornes volontairement serrées : le prompt de l'assembleur doit tenir
    # sous le TPM 8000 de groq (constaté le 27/10/2026 : 6332 tokens demandés
    # → 429 rate limit).
    extraits = "\n\n".join(
        f"« {c['agent']} (tour {c['tour']}) » :\n{c['texte'][:1500]}"
        for c in contributions[-6:])[-8000:]
    consigne = (
        "Tu es l'assembleur final du livrable d'une session de forum d'agents. "
        "Ta tâche unique : produire le livrable COMPLET au format Markdown exigé "
        "par la mission, encadré EXACTEMENT par un seul "
        "<!-- DEBUT PIECE --> et un seul <!-- FIN PIECE -->.\n"
        "Contraintes absolues :\n"
        "- un seul DEBUT PIECE, un seul FIN PIECE, et rien d'autre entre eux que "
        "le livrable — jamais de texte d'agent, jamais d'en-tête de tour ;\n"
        "- la pièce CONTIENT une section « Notes de vérification » NON VIDE "
        "(si les contributions originales l'ont omise, reconstitue-la depuis "
        "les artefacts et lignes cités dans la session) ;\n"
        "- aucune invention : tu n'ajoutes aucun fait, aucun chiffre, aucune "
        "source, aucune URL qui ne figure pas dans les contributions ci-dessous ;\n"
        "- tu réutilises le meilleur contenu existant (brouillon publiable, "
        "corrections de la revue croisée, notes de vérification) — tu ne "
        "réécris pas de zéro ce qui est déjà correct ;\n"
        "- réponds UNIQUEMENT avec le livrable Markdown, sans aucun commentaire "
        "autour.\n\n"
        "Défauts relevés par le contrôle mécanique :\n" + defauts + "\n\n"
        "Mission (format du livrable exigé) :\n" + config["mission"].strip()[-4500:]
        + "\n\nContributions de la session :\n" + extraits)
    messages = [{"role": "system", "content":
                 "Tu es l'assembleur final du livrable d'un forum d'agents. "
                 "Tu réponds UNIQUEMENT avec le livrable Markdown, sans texte autour."},
                {"role": "user", "content": consigne}]
    # Budget de sortie dédié : le livrable complet (brouillon 600-900 mots +
    # notes de vérification) dépasse le max_tokens_reponse de 2000 réservé aux
    # contributions — constaté le 27/10/2026 : la pièce était tronquée avant
    # le marqueur FIN PIECE.
    reponse, _, _, erreurs = appeler_modele(pseudo, messages, etat, outils=None,
                                            max_tokens=5000)
    if reponse is None:
        signaler_incident(etat, "Ré-assemblage du livrable impossible : "
                          + "; ".join(erreurs))
        return None
    texte = _nettoyer_memoire_longue(reponse.choices[0].message.content)
    if not texte:
        signaler_incident(etat, "Ré-assemblage du livrable : réponse vide du modèle.")
        return None
    return texte


def gerer_livrable(etat, contributions, interrompu=False):
    """Fin de session : contrôle mécanique du livrable puis, si la pièce est
    absente ou invalide, jusqu'à 2 ré-assemblages LLM. Les marqueurs
    parasites produits par les agents pendant les tours (constaté les
    26-27/10 malgré la mission) sont retirés avant chaque contrôle : seule
    la DERNIÈRE contribution portant un marqueur est l'assemblage final.
    En simulation, sur arrêt coût ou interruption, le contrôle seul tourne
    (le défaut reste signalé). Renvoie le dernier contrôle (ou None si la
    mission n'exige pas de livrable)."""
    mission = etat["config"]["mission"].strip()
    if (model_canonique.MARQUEUR_DEBUT_PIECE not in mission
            or model_canonique.MARQUEUR_FIN_PIECE not in mission):
        return None

    def recontroler():
        retires = model_canonique.nettoyer_marqueurs_parasites(contributions)
        if retires:
            print(f"{retires} marqueur(s) parasite(s) retiré(s) des "
                  "contributions des tours — la pièce finale est l'unique livrable.")
            emettre(etat, "livrable_nettoye", marqueurs=retires)
        controle = model_canonique.controler_livrable(contributions, mission)
        etat["controle_livrable"] = controle
        emettre(etat, "livrable_controle", statut=controle["statut"],
                defauts=[d["code"] for d in controle["defauts"]],
                debut=controle["debut"], fin=controle["fin"])
        return controle

    controle = recontroler()
    # 23/11/2026 (047 : notes perdues au ré-assemblage) — complétion
    # MÉCANIQUE d'abord : insérer les notes du labo dans sa pièce avant
    # tout appel LLM. Déterministe, honnête, zéro coût.
    # 03/12/2026 : le format inséré (gras inline) n'était PAS celui que le
    # contrôle exige (titre markdown seul sur sa ligne) — la complétion
    # échouait en silence depuis le 23/11. Passée par _normaliser_notes_piece,
    # condition élargie à notes_vides.
    if any(d["code"] in ("notes_absentes", "notes_vides")
           for d in controle["defauts"]):
        notes = _extraire_notes_contributions(contributions)
        if notes:
            for c in reversed(contributions):
                texte_c = c.get("texte") or ""
                if ("DEBUT PIECE" in texte_c and "FIN PIECE" in texte_c):
                    c["texte"] = _normaliser_notes_piece(texte_c, notes)
                    emettre(etat, "livrable_notes_completees",
                            agent=c.get("agent"))
                    controle = recontroler()
                    break
    essais = 0
    while controle["statut"] != "LIVRABLE_OK" and essais < 3 \
            and not etat["simulation"] and not etat.get("arret_cout") \
            and not interrompu:
        texte = reassembler_livrable(etat, contributions, controle)
        essais += 1
        nom_assembleur = "Assembleur du livrable"
        if texte is None:
            # 01/12/2026 : repli DÉTERMINISTE — l'assemblage LLM a échoué
            # (réponses vides en cascade, 077/079/083/084/089) : la pièce
            # écrite par les agents est extraite mécaniquement, jamais
            # inventée. Le contrôle mécanique reste le juge.
            texte = extraire_piece_deterministe(contributions)
            if texte:
                nom_assembleur = "Assembleur déterministe (repli sans LLM)"
                print("  REPLI DÉTERMINISTE : pièce extraite des "
                      "contributions (assembleur LLM en échec).")
            else:
                # 02/12/2026 : dernier filet — brouillon mécanique honnête
                # (titre + contributions + notes factuelles), jamais inventé.
                texte = assembler_piece_deterministe(etat, contributions)
                if texte:
                    nom_assembleur = ("Assembleur déterministe "
                                      "(brouillon mécanique)")
                    print("  BROUILLON MÉCANIQUE : pièce assemblée depuis "
                          "la session (assembleur LLM en échec).")
                else:
                    break
        # 03/12/2026 : normaliser les notes AVANT ajout, quel que soit le
        # chemin (assembleur LLM, pièce extraite, brouillon) — sinon la
        # pièce échoue notes_absentes à chaque essai et la chaîne ne
        # descend jamais (la pièce ré-extraite est réinjectée à l'identique).
        texte = _normaliser_notes_piece(
            texte,
            _extraire_notes_contributions(contributions)
            or _notes_factuelles_session(etat))
        contributions.append({"tour": etat["nb_tours"] + essais,
                              "agent": nom_assembleur,
                              "modele": etat["config"]["forum"]["synthese"]["modele"],
                              "texte": texte})
        emettre(etat, "livrable_reassemble", essai=essais,
                agent=nom_assembleur)
        controle = recontroler()
    etat["essais_livrable"] = essais
    if controle["statut"] == "DELIVERABLE_INVALID":
        signaler_incident(etat, "DELIVERABLE_INVALID après " + str(essais)
                          + " ré-assemblage(s) : "
                          + "; ".join(d["code"] for d in controle["defauts"]))
    elif controle["statut"] == "LIVRABLE_ABSENT":
        signaler_incident(etat, "Aucun livrable produit après " + str(essais)
                          + " tentative(s) d'assemblage — la session n'a pas "
                          "produit de pièce publiable.")
    return controle


def extraire_inferences_livrable(etat):
    """P1 du 27/10/2026 : les inférences IMPLICITES de la partie publiable du
    livrable (marqueurs « donc », « si… alors », « ne peut que »…) entrent
    dans le registre AVANT l'arbitrage d'intégrité — elles passent donc dans
    l'audit logique (validation déterministe + arbitre finaliseur) et le
    rapport ne peut plus annoncer « aucune inférence » en ignorant la prose.
    Renvoie le nombre d'inférences extraites."""
    controle = etat.get("controle_livrable")
    if not controle or controle["statut"] != "LIVRABLE_OK":
        return 0
    publiable = model_canonique.partie_publiable(controle["piece"])
    registre = etat.setdefault("registre_inferences", [])
    creees = model_canonique.enregistrer_inferences_implicites(
        registre, publiable, "livrable", etat["nb_tours"])
    if creees:
        marqueurs = sorted({m for c in creees for m in c["marqueurs"]})
        print(f"{len(creees)} inférence(s) implicite(s) extraite(s) du livrable "
              f"(marqueurs : " + ", ".join(marqueurs) + ") — soumises à "
              "l'audit logique (validation + arbitre finaliseur).")
        emettre(etat, "inferences_implicites", nombre=len(creees))
    return len(creees)


# ------------------------------------------------------------ mémoire longue


def _nettoyer_memoire_longue(texte):
    """Défait ce que les modèles de chat ajoutent volontiers (```markdown```,
    premier niveau de titres doublé) : on ne garde que le corps markdown."""
    texte = (texte or "").strip()
    texte = re.sub(r"^```(?:markdown|md)?\s*", "", texte)
    texte = re.sub(r"\s*```\s*$", "", texte)
    return texte.strip()


def extraire_decisions_memoire(memoire):
    """Sections d'extraction locale depuis memoire.json (aucun appel LLM) :
    - DÉCISIONS TRANCHÉES ← pistes au statut « active » ;
    - PISTES ÉCARTÉES ← pistes au statut « abandonnee » ;
    - RESSOURCES CLÉS ← ressources [CLAIM_SUPPORTE] puis [SOURCE_LUE] ;
    - AGENTS ACTIFS ← agents recrutés (derniers uniquement).
    Les autres sections (CORRECTIONS FACTUELLES, REDITES NOTABLES, ACQUIS
    TECHNIQUES) restent telles quelles dans memoire_longue.md : elles n'ont
    pas de source structurée dans memoire.json et ne sont modifiées que par
    la régénération pilotée par un LLM en fin de session."""
    lignes = []
    actives = [p for p in memoire.get("pistes", []) if p.get("statut") == "active"]
    if actives:
        lignes.append("## DÉCISIONS TRANCHÉES")
        for p in actives[-10:]:
            lignes.append(f"- {p.get('titre', '?')} — {p.get('notes', '')[:200]}")
    ecartees = [p for p in memoire.get("pistes", []) if p.get("statut") == "abandonnee"]
    if ecartees:
        lignes.append("## PISTES ÉCARTÉES")
        for p in ecartees[-10:]:
            lignes.append(f"- {p.get('titre', '?')} (raison : {p.get('notes', '')[:160]})")
    appuyees = [r for r in memoire.get("ressources", []) if r.get("statut") == "CLAIM_SUPPORTE"]
    lues = [r for r in memoire.get("ressources", []) if r.get("statut") == "SOURCE_LUE"]
    if appuyees or lues:
        lignes.append("## RESSOURCES CLÉS")
        for r in (appuyees + lues)[-10:]:
            lignes.append(f"- {r.get('nom', '?')} [{r.get('statut', '?')}] — {r.get('url', '?')}")
    recrutes = memoire.get("agents_recrutes", [])
    if recrutes:
        lignes.append("## AGENTS ACTIFS")
        for a in recrutes[-15:]:
            lignes.append(f"- {a.get('role', '?')} (modèle {a.get('modele', '?')})")
    return "\n".join(lignes)


def cle_section(en_tete):
    """Clé de section normalisée : en-tête jusqu'à la première parenthèse.
    Les modèles copient parfois les parenthèses des règles dans les en-têtes
    (« ## CORRECTIONS FACTUELLES (valeur fausse → valeur juste) ») — constaté
    au bac à sable du 25/09 : les sections sortaient alors de l'ordre imposé."""
    return re.sub(r"\s*\(.*", "", en_tete.strip())


def decouper_sections(texte):
    """Découpe un markdown en {clé_normalisée: [lignes]} (en-tête d'origine en
    première ligne) ; le texte avant la première section va dans corps_avant."""
    sections, en_cours, corps_avant = {}, None, []
    for ligne in texte.split("\n"):
        s = ligne.strip()
        if s.startswith("## "):
            en_cours = cle_section(s)
            sections.setdefault(en_cours, []).append(ligne)
        elif s.startswith("# "):
            continue  # titre de niveau 1 éventuellement émis par le modèle
        elif en_cours:
            sections[en_cours].append(ligne)
        else:
            corps_avant.append(ligne)
    return sections, corps_avant


def borner_proportionnel(texte, budget):
    """Borne un texte en répartissant le budget sur ses sections (## …)
    proportionnellement à leur taille : aucune section n'est supprimée en
    entier, chacune garde ses premières lignes. Filet utilisé quand
    l'extraction locale dépasse à elle seule le budget de la mémoire longue
    (constaté en prod le 26/09 : memoire.json plein ≈ 1750 tokens)."""
    if len(texte) <= budget * 4:
        return texte
    sections, _ = decouper_sections(texte)
    total = sum(len("\n".join(lignes)) for lignes in sections.values()) or 1
    resultats = []
    for en_tete, lignes in sections.items():
        part = max(80, budget * 4 * len("\n".join(lignes)) // total)
        resultats.append(borner_tokens(
            en_tete + "\n" + "\n".join(lignes[1:] if lignes[0].startswith("## ") else lignes),
            part // 4))
    return "\n\n".join(resultats)


def fusionner_memoire_longue(fondu, locales, budget):
    """Réassemble memoire_longue.md : sections locales (extraction de
    memoire.json) en priorité, fondu LLM pour le reste, dans l'ordre imposé.
    Les sections locales restent ENTIÈRES tant que le budget le permet ; si
    elles le dépassent à elles seules, réduction proportionnelle par section
    (aucune section supprimée, troncature douce à la queue de chacune). Le
    fondu se partage le reste — borner le tout après coup tronquerait la
    queue (AGENTS ACTIFS) au profit de sections déjà couvertes."""
    ordre = ("## DÉCISIONS TRANCHÉES", "## CORRECTIONS FACTUELLES",
             "## PISTES ÉCARTÉES", "## REDITES NOTABLES",
             "## RESSOURCES CLÉS VÉRIFIÉES", "## ACQUIS TECHNIQUES",
             "## AGENTS ACTIFS")

    def rendre(sections, s):
        contenu = sections.get(s)
        if not contenu:
            return None
        return s + "\n" + "\n".join(contenu[1:] if contenu[0].startswith("## ") else contenu)

    sections_fondu, corps_avant = decouper_sections(fondu)
    sections_locales, _ = decouper_sections(locales)
    # 1. budget : locales entières si possible (filet proportionnel sinon),
    #    le fondu se partage le reste (budget en tokens, 1 token ≈ 4 car.).
    #    Le bornage porte sur TOUT le fondu (sections imposées + hors ordre),
    #    sinon les sections hors ordre (SYNTHÈSE…) contourneraient le budget.
    blocs_locaux = [rendre(sections_locales, s) for s in ordre]
    texte_local = "\n\n".join(b for b in blocs_locaux if b)
    texte_local = borner_proportionnel(texte_local, budget)
    budget_fondu = max(0, budget - len(texte_local) // 4)
    blocs_fondu = [rendre(sections_fondu, s) for s in ordre]
    for s, contenu in sections_fondu.items():
        if s not in ordre and contenu:
            blocs_fondu.append(s + "\n" + "\n".join(
                contenu[1:] if contenu[0].startswith("## ") else contenu))
    texte_fondu = borner_tokens("\n\n".join(b for b in blocs_fondu if b), budget_fondu)
    sections_fondu2, _ = decouper_sections(texte_fondu)
    # 2. réassemblage dans l'ordre imposé : local d'abord, fondu sinon
    blocs = []
    if corps_avant:
        blocs.append("\n".join(corps_avant))
    for s in ordre:
        contenu = rendre(sections_locales, s) or rendre(sections_fondu2, s)
        if contenu:
            blocs.append(contenu)
    # sections hors ordre imposé (ex. SYNTHÈSE DE SESSION) ajoutées à la fin
    for s, contenu in sections_fondu2.items():
        if s not in ordre and contenu:
            blocs.append(s + "\n" + "\n".join(contenu[1:] if contenu[0].startswith("## ") else contenu))
    corps = "\n\n".join(b.strip() for b in blocs if b.strip())
    return "# Mémoire longue — Forum\n\n" + corps


def regen_memoire_longue(etat, contributions, synthese):
    """Régénère memoire_longue.md après une session : section « PISTES » du
    rapport (produite par la synthèse LLM) + sections extraites localement de
    memoire.json, en relisant l'ancienne mémoire longue pour préserver les
    sections que seul un LLM sait fondre (CORRECTIONS FACTUELLES, REDITES
    NOTABLES, ACQUIS TECHNIQUES, DÉCISIONS TRANCHÉES). Échec non bloquant :
    la session est déjà finie, on signale dans le rapport/console seulement."""
    config = etat["config"]
    ctx = config.get("contexte", {})
    nom_fichier = ctx.get("fichier_memoire_longue", "memoire_longue.md")
    chemin = DOSSIER / nom_fichier
    ancienne = chemin.read_text(encoding="utf-8") if chemin.exists() else ""

    # 1. la mémoire longue du LLM (décisions/corrections/redites/acquis)
    #    + la synthèse du débat (les pistes retenues par la synthèse).
    texte_fil = "## DÉCISIONS TRANCHÉES\n- (aucune nouvelle décision cette session)"
    if synthese:
        texte_fil += "\n\n## SYNTHÈSE DE SESSION\n" + synthese
    if ancienne:
        texte_fil = ancienne + "\n\n" + texte_fil
    # En mode simulation : rien à régénérer (memoire.json n'est pas modifié).
    if etat["simulation"]:
        return None, "simulation — memoire_longue.md non régénérée"
    modele_memoire = ctx.get("modele_memoire_longue", "deepseek")
    spec = config["modeles"].get(modele_memoire)
    if not spec:
        return None, f"modèle de mémoire longue « {modele_memoire} » absent du catalogue"
    # numéro de session : regen s'exécute avant l'ajout de la session courante
    # à memoire.json (cf. main), donc len(sessions) + 1 = la session qui se
    # termine — sinon le modèle invente un numéro (constaté au bac à sable :
    # « session 2 » pour la première session, déduit à tort du numéro de tour).
    num_session = len(etat["memoire"].get("sessions", [])) + 1
    pseudo = {"nom": "archiviste", "modele": modele_memoire, "connecteurs": None}
    messages = [{"role": "system", "content":
                 "Tu es l'archiviste d'un forum exploratoire. Tu fonds le contenu "
                 "structurant des sessions dans une mémoire longue markdown, en "
                 "français. Tu ne juges pas, tu restitues les faits tranchés."},
                {"role": "user", "content": (
                 f"Fonds la mémoire longue existante et la session qui vient de se "
                 f"terminer : session numéro {num_session}, datée du {maintenant()}. "
                 "Règles : 1) sections imposées, dans cet ordre, en-têtes exacts "
                 "(rien à ajouter après le titre) : DÉCISIONS TRANCHÉES, "
                 "CORRECTIONS FACTUELLES, PISTES ÉCARTÉES, REDITES NOTABLES, "
                 "RESSOURCES CLÉS VÉRIFIÉES, ACQUIS TECHNIQUES, AGENTS ACTIFS. "
                 "2) Chaque entrée doit garder sa date/session quand elle est connue. "
                 "3) Pour les redites, donne le nombre de répétitions quand il est "
                 "connu. 4) Fusionne les doublons entre l'ancienne mémoire et la "
                 "session. 5) Restitue uniquement le markdown des sections, pas de "
                 "préambule. 6) Émets TOUTES les sections imposées, même sans "
                 "nouveau contenu (conserve alors l'existant) ; si une section de la "
                 "mémoire existante porte la mention « bootstrap : à compléter », "
                 "remplis-la à partir de la session quand du contenu s'y rapporte.\n"
                 "\n=== MÉMOIRE LONGUE EXISTANTE ===\n"
                 + (borner_tokens(ancienne, 2500) or "(première session)")
                 + "\n\n=== SESSION À FONDRE ===\n" + (synthese or "(sans synthèse)")
                 + "\n\n=== PISTES NOTÉES CETTE SESSION (statut + notes) ===\n"
                 + "\n".join(f"- {p.get('titre', '?')} [{p.get('statut', '?')}] : "
                             f"{p.get('notes', '')[:200]}"
                             for p in etat["pistes_session"][-20:])
                 + "\n\n=== CORRECTIONS/FAITS DE LA SESSION ===\n"
                 + ("(aucune)" if not contributions else
                    "\n\n".join(f"« {c['agent']} » : {c['texte'][:3000]}"
                                for c in contributions[-6:])))}]
    reponse, fournisseur, modele_id, erreurs = appeler_modele(pseudo, messages, etat, outils=None)
    if reponse is None:
        return None, f"régénération mémoire longue impossible : {'; '.join(erreurs)}"
    fondu = _nettoyer_memoire_longue(reponse.choices[0].message.content)
    if len(fondu) < 100:
        return None, "régénération mémoire longue abandonnée (réponse trop courte)"

    # fusion par sections : extraction locale (memoire.json) prioritaire, fondu
    # LLM pour le reste, budget réparti dans fusionner_memoire_longue.
    locales = extraire_decisions_memoire(etat["memoire"])
    budget = ctx.get("max_tokens_memoire_longue", 1500)
    final = fusionner_memoire_longue(fondu, locales, budget)
    chemin.write_text(final, encoding="utf-8")
    etat["memoire_longue"] = final
    return (len(final), f"régénérée par {modele_memoire} ({fournisseur}/{modele_id})")


# ------------------------------------------------------------ rapport.md


def _lignes_inferences(inferences):
    """Rendu pur de la section « Inférences principales » (mission 018 :
    extrait de gen_rapport pour être testable hors session). Une réfutation
    CONTESTÉE reste affichée comme décision historique, avec l'état courant
    (ouverte) et l'historique complet."""
    lignes = []
    if not inferences:
        return ["Aucune inférence : ni bloc [INFERENCE] déclaré, ni marqueur "
                "inférentiel détecté dans la prose du livrable."]
    for inf in inferences:
        premisses = " ; ".join(inf["premises"]) or "—"
        marque = ""
        if inf.get("implicite"):
            marque = (" [implicite — marqueur « "
                      + " », « ".join(inf.get("marqueurs", [])) + " »]")
        motif = f" — {inf['review_reason']}" if inf.get("review_reason") else ""
        etat_inf = model_canonique.etat_inference(inf)
        lignes.append(f"- **{inf['statut']}** [état : {etat_inf}]{marque} "
                      f"« {inf['conclusion']} » "
                      f"(prémisses : {premisses}) — convergence : {inf['convergence']}{motif}")
        if inf.get("resolution_raison"):
            lignes.append(f"  - Résolution ({etat_inf}) : {inf['resolution_raison']}")
        if inf.get("resolution_perimetre"):
            lignes.append(f"  - Périmètre de la preuve : {inf['resolution_perimetre']}")
        if inf.get("reouvert_par"):
            lignes.append(f"  - RÉOUVERTE par {inf['reouvert_par']} : "
                          f"{inf.get('reouverture_raison', '')}")
        if inf.get("historique_resolutions"):
            trace = " ; ".join(f"{h['etat']} ({h['agent']})"
                               for h in inf["historique_resolutions"])
            lignes.append(f"  - Historique des résolutions : {trace}")
        for cle, libelle in (("preuves", "Preuves à l'appui"),
                             ("preuves_contraires", "Preuves contradictoires")):
            if inf.get(cle):
                lignes.append(f"  - {libelle} : " + " ; ".join(str(p) for p in inf[cle]))
        if inf.get("remplace_par"):
            lignes.append(f"  - Remplacée par : {inf['remplace_par']}")
        observes = inf.get("observed_by") or []
        if len(observes) > 1:
            lignes.append("  - Observée par : "
                          + ", ".join(f"{o['agent']} (tour {o['tour']})" for o in observes))
        if inf.get("impact"):
            lignes.append(f"  - Impact qualifié : **{inf['impact']}**")
        if inf.get("reformulation"):
            lignes.append(f"  - Reformulée en recommandation : « {inf['reformulation']} »")
    return lignes


def _lignes_avancement_programme():
    """Avancement du programme (23/11/2026, demande Christophe) : lit
    serie/programme-avancement.yaml — tenu PAR LE LABO depuis le 24/11/2026
    (outil mettre_a_jour_programme, à la demande de Christophe : « laisser
    le labo déterminer cette progression »). « clos » = verdict enregistré
    (registre ou rapport archivé), pas question résolue — la plupart des
    verdicts sont des résultats négatifs propres."""
    chemin = DOSSIER / "serie" / "programme-avancement.yaml"
    if not chemin.is_file():
        return None
    try:
        donnees = yaml.safe_load(chemin.read_text(encoding="utf-8"))
        axes = list(donnees.get("axes") or [])
    except Exception:  # noqa: BLE001
        return None
    if not axes:
        return None
    # 01/12/2026 (demande Christophe : « la somme pondérée des 2, on doit
    # voir au moins une petite avancée ») : le poids égal par axe était
    # devenu INSENSIBLE à la production de la boucle — chaque question
    # tranchée ajoutait un axe clos qui compensait son propre ajout au
    # dénominateur (stagnation à ~90 % de la 088 à la 097). Nouveau calcul :
    # 50 % × chantiers structurants clos + 50 % × sous-étapes de questions
    # closes/(closes+ouvertes). Chaque question tranchée fait avancer la
    # composante questions ; ouvrir une question la recule un peu jusqu'à
    # sa clôture (le travail restant est le dénominateur). Genre d'un axe :
    # clé `type` posée par le superviseur, sinon préfixe « Question ».
    def _genre_axe(a):
        return a.get("type") or (
            "question" if str(a.get("nom", "")).startswith("Question")
            else "chantier")

    def _progression_genre(genre):
        clos = ouv = 0
        for a in axes:
            if _genre_axe(a) != genre:
                continue
            sous = a.get("sous_axes") or []
            if sous:
                clos += sum(1 for f in sous if f.get("statut") == "clos")
                ouv += sum(1 for f in sous if f.get("statut") != "clos")
            elif a.get("statut") == "clos":
                clos += 1
            else:
                ouv += 1
        total = clos + ouv
        return (clos / total if total else 0.0), clos, total

    p_chantiers, c_chantiers, t_chantiers = _progression_genre("chantier")
    p_questions, c_questions, t_questions = _progression_genre("question")
    # 03/12/2026 (demande Christophe : « chaque expérience validée ou
    # invalidée doit faire avancer le curseur ») : TROISIÈME composante
    # alimentée MÉCANIQUEMENT par le registre — le capital expérimental
    # compte les expériences VÉRIFIÉES (VALID + INVALID : une réfutation
    # propre est un acquis autant qu'une confirmation), normalisé par
    # l'objectif du programme et saturé. Pondération 40/40/20.
    objectif = int(donnees.get("objectif_experiences") or 60)
    executees = 0
    try:
        chemin_reg = DOSSIER / "registre.sqlite"
        if chemin_reg.is_file():
            con_reg = sqlite3.connect(f"file:{chemin_reg}?mode=ro", uri=True)
            executees = con_reg.execute(
                "SELECT COUNT(*) FROM experiences WHERE validite IN "
                "('EXPERIMENT_VALID', 'EXPERIMENT_INVALID')").fetchone()[0]
            con_reg.close()
    except Exception:  # noqa: BLE001 — registre absent/illisible : 0, jamais fatale
        pass
    capital = min(1.0, executees / objectif) if objectif else 0.0
    pct = 100.0 * (0.4 * p_chantiers + 0.4 * p_questions + 0.2 * capital)
    decomposes = [a for a in axes if a.get("sous_axes")]
    detail = " ; ".join(
        f"axe « {a.get('nom', '').split(' (')[0]} » à "
        f"{sum(1 for f in a.get('sous_axes', []) if f.get('statut') == 'clos')}"
        f"/{len(a.get('sous_axes', []))}"
        for a in decomposes)
    # 08/12/2026 (signalé par Christophe) : afficher « 127/120 » sans
    # mention de saturation était trompeur — le calcul, lui, sature bien.
    capital_texte = (
        f"capital expérimental saturé ({executees}/{objectif} — objectif "
        f"atteint)" if executees >= objectif else
        f"capital expérimental ({executees}/{objectif} expériences vérifiées)")
    if donnees.get("indicateur_etape") == "prototypes":
        # 09/12/2026 (étape 3, objection O-2 de la méta 231 + AMBITION.md §9) :
        # plus de pourcentage global artificiel — la progression s'affiche
        # par COMPÉTENCES FONCTIONNELLES mesurées (versions, courbes,
        # référence courante), jamais par un % hérité de l'étape close.
        lignes = ["Étape 3 — progression par compétences fonctionnelles "
                  "(prototypes permanents ; AMBITION.md §9 : pas "
                  "d'indicateur global artificiel) — phase « "
                  + str(donnees.get("phase", "?")) + " » (grille tenue "
                  "par le labo)."]
        racine_proto = DOSSIER / "prototypes"
        if racine_proto.is_dir():
            for dossier in sorted(racine_proto.iterdir()):
                if not dossier.is_dir():
                    continue
                try:
                    resume = prototype_support.resumer_versions(
                        DOSSIER, dossier.name)
                except prototype_support.ErreurPrototype:
                    continue
                ref = resume["reference"]
                ligne = (f"- prototype {dossier.name} : référence "
                         f"{ref or 'aucune'}")
                statuts = [f"{v['version']}/{v['statut']}"
                           for v in resume["versions"][-4:]]
                if statuts:
                    ligne += " — versions : " + ", ".join(statuts)
                if ref:
                    try:
                        res = prototype_support.charger_resultats(
                            DOSSIER, dossier.name, ref)
                        ligne += (" — final : " + ", ".join(
                            f"{k}={v}" for k, v in res["final"].items()))
                    except prototype_support.ErreurPrototype:
                        pass
                lignes.append(ligne)
        lignes.append("Axes de la grille (mémoire — l'étape 3 avance par "
                      "prototype, ci-dessus) :")
    else:
        lignes = [f"{pct:.1f} % — 40 % × chantiers "
                  f"({c_chantiers}/{t_chantiers} clos) + 40 % × sous-étapes "
                  f"de questions ({c_questions}/{t_questions} closes) + "
                  f"20 % × {capital_texte}"
                  + (f" ; {detail}" if detail else "")
                  + f" — phase « {donnees.get('phase', '?')} » (grille tenue "
                  f"par le labo)."]
    for a in axes:
        sous = a.get("sous_axes") or []
        if sous:
            clos_axe = sum(1 for f in sous if f.get("statut") == "clos")
            etat = a.get("statut", "ouvert")
            lignes.append(f"- {etat} — {a.get('nom')} ({clos_axe}/{len(sous)} "
                          f"sous-étapes) : {a.get('verdict', '')}")
            for f in sous:
                coche = f.get("statut", "ouvert")
                lignes.append(f"    - {coche} — {f.get('nom')} : "
                              f"{f.get('verdict', '')}")
        else:
            coche = a.get("statut", "ouvert")
            lignes.append(f"- {coche} — {a.get('nom')} : "
                          f"{a.get('verdict', '')}")
    return lignes


def phase_meta_evaluation(etat, contributions, rapport, mission_id=None):
    """08/12/2026 (cycle métascientifique v1, feu vert Christophe + revue
    externe) : MÉTA-ÉVALUATION contradictoire du laboratoire en fin d'étape.
    TROIS phases séquentielles à contextes séparés (mécanisme du superviseur
    étendu) : (1) Évaluateur indépendant — objections depuis les données
    brutes, sans l'interprétation de l'Architecte ; (2) Architecte —
    réponses avec preuves exécutées, chaque correction classée
    corrigée_et_vérifiée / proposée_non_réalisée / diagnostic_non_tranché ;
    (3) Évaluateur — maintient ou retire chaque objection, six rubriques.
    Produit pieces-labo/DOSSIER-META-<id>.md et consigne le registre
    métascientifique. Ne modifie RIEN d'autre — l'arbitrage est humain.
    Config : config.forum.meta = {actif, evaluateur: {modele, prompt, nom},
    architecte: {modele, prompt, nom}}."""
    cfg = etat["config"]["forum"].get("meta")
    if not cfg or not cfg.get("actif"):
        return None
    mission = etat["config"]["mission"].strip()
    if "MÉTA-ÉVALUATION" not in mission and "META-ÉVALUATION" not in mission \
            and "méta-évaluation" not in mission:
        return None

    def _agent_phase(cle, role_texte, outils):
        c = cfg.get(cle) or {}
        modele = c.get("modele") or "deepseek"
        if modele not in etat["config"].get("modeles", {}):
            signaler_incident(etat, f"Méta {cle} : modèle « {modele} » absent "
                                    "du catalogue — phase sautée.")
            return None
        return {"nom": c.get("nom") or ("Évaluateur indépendant"
                                        if cle == "evaluateur"
                                        else "Architecte du laboratoire"),
                "slug": "evaluateur_meta" if cle == "evaluateur"
                        else "architecte_meta",
                "role": role_texte,
                "modele": modele,
                "prompt_fichier": c.get("prompt")
                or f"prompts-002/{cle}-meta.txt",
                "connecteurs": None, "invite": False,
                "max_tokens": int(c.get("max_tokens") or 8192),
                "superviseur": True}, outils

    outils_evaluateur = ["lire_archives", "lire_resultats",
                         "inventaire_experiences", "lire_journal",
                         "lire_registre_meta", "consigner_meta"]
    outils_architecte = outils_evaluateur + ["calculer", "lire_code_harnais",
                                             "verifier_diagnostic"]
    res_ev = _agent_phase(
        "evaluateur",
        "Évaluateur indépendant — évalue le laboratoire lui-même (efficacité, "
        "fiabilité, capitalisation, trajectoire) depuis les données brutes",
        outils_evaluateur)
    res_ar = _agent_phase(
        "architecte",
        "Architecte du laboratoire — répond aux objections avec preuves "
        "exécutées, corrections classées par statut",
        outils_architecte)
    if res_ev is None or res_ar is None:
        return None
    agent_ev, ev_outils = res_ev
    agent_ar, ar_outils = res_ar

    # contexte factuel commun (données brutes, pas d'interprétation)
    grille_texte = ""
    try:
        grille_texte = (DOSSIER / "serie" / "programme-avancement.yaml"
                        ).read_text(encoding="utf-8")
    except OSError:
        pass
    registre_meta = _lire_registre_meta()
    contexte = (
        f"FIN D'ÉTAPE{(' — mission ' + str(mission_id)) if mission_id else ''}. "
        "Données brutes : consulte la grille d'avancement, le registre "
        "expérimental (inventaire_experiences), les coûts cumulés, les "
        "synthèses (lire_archives), les journaux d'incidents (lire_journal), "
        "le registre métascientifique (lire_registre_meta) et AMBITION.md "
        "(lire_archives).\n"
        f"Grille d'avancement :\n{borner_tokens(grille_texte, 3000)}\n\n"
        f"Registre métascientifique :\n{borner_tokens(registre_meta, 2000)}\n\n"
        "Rapport de session (source factuelle) :\n"
        f"{borner_tokens_fin(rapport, 4500)}\n")
    emettre(etat, "meta_phase", phase=1, agent=agent_ev["nom"])
    tour = 0
    # --- phase 1 : objections de l'évaluateur ---
    m1 = [{"role": "system", "content": system_prompt(agent_ev, etat)}]
    m1.append({"role": "user", "content": contexte + (
        "PHASE 1 — ÉVALUATEUR : produis tes objections factuelles sur "
        "l'étape écoulée, chacune avec ses preuves (chiffres, fichiers, "
        "dates). Couvre : efficacité (coût par connaissance), capitalisation, "
        "stratégie vs AMBITION.md, fonctionnement, fiabilité. Vérifie chaque "
        "critique sur les données avant de la formuler — une critique déjà "
        "formulée n'est pas nécessairement juste.")})
    texte1 = boucle_outils(agent_ev, m1, etat, tour,
                           outils_restreints=ev_outils,
                           max_allers_retours=12)
    emettre(etat, "meta_phase", phase=1, fin=True,
            contribution=texte1[:200])
    # --- phase 2 : réponses de l'architecte ---
    emettre(etat, "meta_phase", phase=2, agent=agent_ar["nom"])
    m2 = [{"role": "system", "content": system_prompt(agent_ar, etat)}]
    m2.append({"role": "user", "content": contexte + (
        "PHASE 2 — ARCHITECTE : voici les objections de l'Évaluateur. "
        "Réponds à CHACUNE avec des preuves exécutées (calculer, "
        "lire_code_harnais, verifier_diagnostic — indépendants du quota "
        "scientifique). Classe chaque correction : corrigée_et_vérifiée, "
        "proposée_non_réalisée ou diagnostic_non_tranché.\n\n"
        f"OBJECTIONS DE L'ÉVALUATEUR :\n{texte1}")})
    texte2 = boucle_outils(agent_ar, m2, etat, tour,
                           outils_restreints=ar_outils,
                           max_allers_retours=12)
    emettre(etat, "meta_phase", phase=2, fin=True,
            contribution=texte2[:200])
    # --- phase 3 : maintien/retrait + rubriques ---
    emettre(etat, "meta_phase", phase=3, agent=agent_ev["nom"])
    m3 = [{"role": "system", "content": system_prompt(agent_ev, etat)}]
    m3.append({"role": "user", "content": contexte + (
        "PHASE 3 — ÉVALUATEUR : voici les réponses de l'Architecte. Pour "
        "CHAQUE objection : MAINTIENS ou RETIRE, avec motif écrit — un "
        "retrait argumenté n'est pas une correction. Remplis ensuite les SIX "
        "rubriques avec un verdict chacune : (a) avancement administratif ; "
        "(b) connaissances produites ; (c) qualification des mécanismes ; "
        "(d) progression vers l'IA fonctionnelle ; (e) fiabilité ; "
        "(f) efficacité et coûts. Rappels : une étape close n'est pas une "
        "hypothèse tranchée ; un échec instrumental n'est pas une réfutation. "
        "Consigne chaque objection au registre (consigner_meta) avec son "
        "statut.\n\nRÉPONSES DE L'ARCHITECTE :\n"
        f"{texte2}\n\nTES OBJECTIONS INITIALES :\n{texte1}")})
    texte3 = boucle_outils(agent_ev, m3, etat, tour,
                           outils_restreints=ev_outils,
                           max_allers_retours=12)
    emettre(etat, "meta_phase", phase=3, fin=True,
            contribution=texte3[:200])
    # --- dossier contradictoire ---
    dossier = (
        f"# DOSSIER MÉTA {mission_id or '?'} — évaluation contradictoire "
        f"({datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')} "
        f"UTC)\n\n"
        f"## Objections de l'Évaluateur (phase 1)\n\n{texte1}\n\n"
        f"## Réponses de l'Architecte (phase 2)\n\n{texte2}\n\n"
        f"## Verdicts par objection + six rubriques (phase 3)\n\n{texte3}\n"
        "\n> Ce dossier est produit pour l'ARBITRAGE HUMAIN : la mission "
        "méta ne modifie rien d'autre. Les désaccords conservés sont "
        "intentionnels.")
    pieces = DOSSIER / "pieces-labo"
    pieces.mkdir(exist_ok=True)
    (pieces / f"DOSSIER-META-{mission_id or 'x'}.md").write_text(
        dossier, encoding="utf-8")
    emettre(etat, "meta_terminee", mission_id=mission_id,
            dossier=f"DOSSIER-META-{mission_id or 'x'}.md")
    return {"dossier": f"DOSSIER-META-{mission_id or 'x'}.md",
            "phases": [len(texte1), len(texte2), len(texte3)]}


def _lire_registre_meta():
    """Registre métascientifique (08/12/2026) : append-only JSONL."""
    chemin = DOSSIER / "meta" / "registre-meta.jsonl"
    if not chemin.is_file():
        return ""
    try:
        lignes = chemin.read_text(encoding="utf-8").splitlines()
        return "\n".join(lignes[-40:])
    except OSError:
        return ""


def outil_consigner_meta(arguments, etat, agent, tour):
    """Consigne une entrée du registre métascientifique (append-only)."""
    if not etat["config"]["forum"].get("outils_experimentaux"):
        return "ERREUR : outils expérimentaux non activés sur ce thème."
    id_entree = str(arguments.get("id") or "").strip()
    probleme = str(arguments.get("probleme") or "").strip()
    statut = str(arguments.get("statut") or "").strip()
    preuves = str(arguments.get("preuves") or "").strip()
    statuts = ("OUVERTE", "CONFIRMEE", "REFUTEE", "CORRECTION_PROPOSEE",
               "CORRIGEE_VERIFIEE", "ARBITREE", "REAPPARUE")
    if statut not in statuts:
        return f"ERREUR : statut parmi {', '.join(statuts)}."
    if len(probleme) < 10 or len(preuves) < 5:
        return "ERREUR : probleme (≥10 car.) et preuves (≥5 car.) exigés."
    chemin = DOSSIER / "meta" / "registre-meta.jsonl"
    chemin.parent.mkdir(exist_ok=True)
    entree = {"id": id_entree or uuid.uuid4().hex[:8],
              "date": datetime.datetime.now().astimezone().isoformat(
                  timespec="seconds"),
              "agent": agent["nom"], "probleme": probleme, "statut": statut,
              "preuves": preuves,
              "reapparition_de": arguments.get("reapparition_de") or None}
    with open(chemin, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entree, ensure_ascii=False) + "\n")
    emettre(etat, "meta_consignee", id=entree["id"], statut=statut)
    return (f"[REGISTRE MÉTA] entrée {entree['id']} consignée — statut "
            f"{statut}. Le registre est relu au début de chaque méta-"
            "évaluation.")

def _lignes_couts_cumules():
    """Coûts cumulés du laboratoire (23/11/2026, demande Christophe) : lit
    serie/couts-cumules.json, tenu par l'enchaîneur (et backfillé par
    l'opérateur depuis les rapports archivés)."""
    chemin = DOSSIER / "serie" / "couts-cumules.json"
    if not chemin.is_file():
        return None
    try:
        d = json.loads(chemin.read_text(encoding="utf-8"))
        total = float(d.get("total_usd", 0.0))
        sessions = d.get("sessions") or []
    except Exception:  # noqa: BLE001
        return None
    return [f"**{total:.4f} USD** sur {len(sessions)} session(s) "
            "(journal serie/couts-cumules.json, mis à jour après chaque "
            "session ; estimations aux prix de config.yaml)."]


def gen_rapport(etat, contributions, synthese):
    """Assemble le rapport Markdown complet de la session."""
    config = etat["config"]
    l, ajout = [], lambda t: l.append(t)
    ajout(f"# Rapport du forum — {maintenant()}")
    # 30/11/2026 : arrêt automatique sur défaut de tuyauterie. La ligne
    # « DECISION ARRET : … » est REQUISE au format reconnu par
    # enchainer_serie.py (RE_ARRET) — c'est elle qui met la chaîne en pause
    # sans intervention de l'opérateur pendant la session.
    if etat.get("arret_infra"):
        ajout("\n> **ARRÊT AUTOMATIQUE — DÉFAUT DE TUYAUTERIE**\n>\n> "
              f"DECISION ARRET : {etat['arret_infra']}\n")
    if etat.get("arret_precoce"):
        # 01/12/2026 (tours adaptatifs) : note de traçabilité, SANS DECISION
        # ARRET — l'arrêt précoce n'arrête pas la chaîne, c'est une fin
        # normale constatée mécaniquement.
        ajout("\n> **ARRÊT PRÉCOCE** : décisions P1 convergées et proposition "
              "encadrée — la session s'est terminée avant son plafond de "
              "tours.\n")
    if etat["simulation"]:
        ajout("\n> **Mode simulation** : aucun appel API réel, mémoire persistante "
              "non modifiée.\n")
    ajout("## Mission\n" + config["mission"].strip() + "\n")

    ajout("## Roster initial")
    for a in etat["roster"]:
        if a["tour_arrivee"] == 1 and not a.get("invite"):
            ajout(f"- **{a['nom']}** — {a.get('role', '')} — modèle `{a['modele']}`")
    ajout("\n## État des fournisseurs au démarrage")
    for nom, s in etat["sante"].items():
        marque = "OK" if s.get("disponible") else "indisponible"
        ajout(f"- `{nom}` : {marque} — {s.get('detail', '')}")
    ajout("")

    ajout("## Historique des tours")
    for tour in range(1, etat["nb_tours"] + 1):
        ajout(f"### Tour {tour}")
        for c in contributions:
            if c["tour"] == tour:
                ajout(f"#### {c['agent']} (`{c['modele']}`)\n{c['texte']}\n")

    ajout("## Pistes émergentes")
    ajout(synthese or ("Synthèse désactivée ou indisponible." +
                       ("" if not etat["pistes_session"] else
                        " Pistes notées pendant la session : " +
                        ", ".join(p["titre"] for p in etat["pistes_session"]))))

    # --- intégrité du modèle (23/10/2026) : sections obligatoires du rapport.
    # Ajoutées sans rien retirer aux anciennes — les rapports antérieurs ne
    # changent pas de format, les nouveaux portent ces sections en plus.
    modele = etat.get("modele_canonique") or {}
    arbitrage = etat.get("arbitrage_integrite") or {}
    if modele:
        ajout("\n## Modèle canonique")
        ajout(f"- Source : {modele.get('source', '?')} "
              f"(construit le {str(modele.get('construit_le', '?'))[:19]})")
        if etat.get("modele_invalide"):
            ajout(f"- ⚠ CANONICAL_MODEL_INVALID au démarrage — "
                  f"{etat['modele_invalide']['defauts']} "
                  f"({etat['modele_invalide']['acteurs_retires']} acteurs bruités "
                  "retirés, dégradé autorisé par la config).")
        question = modele.get("mission_question", "")
        if question and len(question) <= 400:
            ajout(f"- **Question exacte** : {question}")
        else:
            ajout("- **Question exacte** : mission sans structure imposée — "
                  "voir la section « Mission » ci-dessus.")
        if etat.get("mission_conflit"):
            ajout("\n## MISSION_CONFLICT (avant le tour 1)")
            for c in etat["mission_conflit"]:
                ajout(f"- La question exacte enfreint la clause « {c['expression']} » "
                      f"de la mission ({c['extrait']}) — question retirée du champ "
                      "rédactionnel.")
        question_active = etat.get("question_active")
        if question_active and question_active != question:
            ajout(f"- **Question active de session** (angle accepté) : {question_active}")
            ajout("- La question exacte ci-dessus est conservée pour l'historique, "
                  "elle ne sert plus de référence rédactionnelle.")
        for a in modele.get("actors", []):
            ajout(f"- **{a['nom']}** — {a.get('definition', '')}")
        for r in modele.get("relationships", []):
            ajout(f"- Relation : {r}")
        for e in modele.get("flow", []):
            etiquette = f" — {e['etiquette']}" if e.get("etiquette") else ""
            ajout(f"- Flux : {e['de']} → {e['vers']}{etiquette}")
        if modele.get("forbidden_ambiguities"):
            for terme, remplacements in modele["forbidden_ambiguities"].items():
                if remplacements:
                    ajout(f"- Vocabulaire : « {terme} » banni seul → " +
                          ", ".join(remplacements))

        ajout("\n## Invariants")
        if modele.get("invariants"):
            for i in modele["invariants"]:
                ajout(f"- **{i['id']}.** {i['texte']}")
        else:
            ajout("Aucun invariant formalisé (mission sans structure imposée — "
                  "construction dégradée).")

        ajout("\n## Hypothèses structurantes et leur statut")
        escaladees = {es.get("hypothese")
                      for e in etat.get("journal_integrite", [])
                      for es in e.get("escalations", []) if es.get("hypothese")}
        if modele.get("structural_hypotheses"):
            for h in modele["structural_hypotheses"]:
                statut = ("ESCALADE D'ÉVIDENCE SIGNALÉE" if h["id"] in escaladees
                          else "hypothèse — non prouvée")
                ajout(f"- **{h['id']}** : {h['texte']} — *{statut}*")
        else:
            ajout("Aucune hypothèse structurante formalisée (construction dégradée).")

        ajout("\n## Faits nouveaux (niveaux de preuve)")
        faits = [r for r in etat.get("ressources_session", [])
                 if r.get("statut") in ("CLAIM_SUPPORTE", "SOURCE_LUE")]
        if faits:
            for r in faits:
                claim = f" — appuie : {r['claim']}" if r.get("claim") else ""
                ajout(f"- [{r['statut']}] **{r['nom']}** — {r['url']}{claim}")
        else:
            ajout("Aucun fait sourcé [CLAIM_SUPPORTE]/[SOURCE_LUE] pendant cette session.")

        ajout("\n## Inférences principales")
        inferences = arbitrage.get("inferences", etat.get("registre_inferences", []))
        for ligne in _lignes_inferences(inferences):
            ajout(ligne)

        ajout("\n## Propositions de changement de modèle")
        changements = etat.get("changements_modele", [])
        if changements:
            for c in changements:
                ajout(f"- {c['statut']} **{c['id']}** — invariant {c['invariant']} : "
                      f"« {c.get('ancien') or '—'} » → « {c['proposition']} » "
                      f"(par {c['agent']}, tour {c['tour']})")
                if c.get("raison_rejet"):
                    ajout(f"  - Rejet : {c['raison_rejet']}")
        else:
            ajout("Aucune.")

        ajout("\n## Contrôle de dérive")
        niveau = arbitrage.get("niveau_derive", "DRIFT_NONE")
        ajout(f"- Niveau de dérive : **{niveau}**")
        # 16/11/2026 (req. 2) : la question active est UNE — le rapport
        # affiche la chaîne complète (initiale, active, historique), et la
        # question « effectivement traitée » de l'arbitre reste informative.
        question_initiale = modele.get("mission_question")
        ajout(f"- initial_question : {question_initiale or '(aucune)'}")
        ajout(f"- active_session_question : {etat.get('question_active') or '(aucune)'}")
        ajout(f"- angle_history : {etat.get('angle_history') or []}")
        question_eff = arbitrage.get("question_effective")
        if question_eff:
            ajout(f"- question effectivement traitée (arbitre — INDICATIF, la question "
                  f"active est la seule référence) : {question_eff}")
        if arbitrage.get("seo_demand_status"):
            ajout(f"- Demande SEO (seo_demand_status) : **{arbitrage['seo_demand_status']}**"
                  + (f" — {arbitrage['seo_demand_raison']}"
                     if arbitrage.get("seo_demand_raison") else ""))
        angles = etat.get("propositions_angle", [])
        if angles:
            ajout("- Propositions d'angle :")
            for p in angles:
                ajout(f"  - {p['statut']} « {p['question']} » "
                      f"(par {p['agent']}, tour {p['tour']})"
                      + (f" — {p['raison']}" if p.get("raison") else ""))
        convergence = arbitrage.get("convergence") or {}
        if convergence.get("groupes"):
            ajout(f"- Pseudo-convergence : "
                  f"{convergence.get('confirmations_independantes', 0)} confirmation(s) "
                  f"indépendante(s) — les inférences répétées (mêmes prémisses ou même "
                  f"source) sont marquées DEPENDENT_REASONING et ne comptent qu'une fois.")
        verdicts = {v: sum(1 for e in etat.get("journal_integrite", [])
                           if e["verdict"] == v) for v in model_canonique.VERDICTS_GARDE}
        ajout("- Verdicts du garde : " + ", ".join(
            f"{v} × {verdicts[v]}" for v in model_canonique.VERDICTS_GARDE if verdicts[v]))
        if arbitrage.get("remarques"):
            ajout("- Remarques de l'arbitre :")
            for r in arbitrage["remarques"]:
                ajout(f"  - {r}")

        ajout("\n## Limites")
        limites = []
        if modele.get("source") == "degrade":
            limites.append("modèle canonique construit en mode dégradé (mission sans "
                           "structure) : garde moins puissant, pas d'invariants formels.")
        if etat.get("modele_invalide"):
            limites.append("CANONICAL_MODEL_INVALID au démarrage ("
                           + etat["modele_invalide"]["defauts"] + ") — dégradé autorisé, "
                           + str(etat["modele_invalide"]["acteurs_retires"])
                           + " acteur(s) bruité(s) retiré(s) : le garde reste peu puissant.")
        if not arbitrage.get("question_effective"):
            limites.append("arbitre LLM indisponible : dérive et inférences jugées sur "
                           "les contrôles déterministes uniquement.")
        limites.append("le Model Guardian est déterministe et conservateur : des "
                       "violations subtiles peuvent lui échapper (l'arbitre finaliseur "
                       "les couvre en partie).")
        for l_ in limites:
            ajout(f"- {l_}")

        ajout("\n## Conclusion")
        autorisee, raison = model_canonique.conclusion_autorisee(
            modele, etat.get("journal_integrite", []),
            arbitrage.get("niveau_derive", "DRIFT_NONE"),
            etat.get("changements_modele", []))
        if not autorisee:
            ajout(f"> **CONCLUSION_BLOCKED** — {raison}")
        else:
            ajout(synthese or "Voir la section « Pistes émergentes » ci-dessus.")

    # --- livrable formel (27/10/2026) : section « Livrable » quand la
    # mission exige une pièce encadrée DEBUT PIECE / FIN PIECE. 16/11/2026
    # (req. 1) : UN SEUL statut public — celui du FINAL_GATE. L'ancien statut
    # mécanique (LIVRABLE_OK = conformité des marqueurs) ne s'affiche plus
    # comme un statut final : c'est un détail technique du composant
    # final_format du gate.
    gate = etat.get("gate_final")
    controle_livrable = etat.get("controle_livrable")
    if controle_livrable:
        ajout("\n## Livrable")
        statut_public = model_canonique.statut_livrable_public(etat)
        if gate:
            ajout(f"- Statut : **{statut_public}** (statut final unique, "
                  "détaillé dans FINAL_GATE ci-dessous)")
        else:
            ajout(f"- Statut (contrôle mécanique des marqueurs, hors gate) : "
                  f"**{statut_public}**")
        if etat.get("essais_livrable"):
            ajout(f"- Ré-assemblages : {etat['essais_livrable']} "
                  "(« Assembleur du livrable » — reprise du rôle de l'Éditeur final)")
        if controle_livrable.get("piece"):
            ajout(f"- Pièce : {len(controle_livrable['piece'])} caractères")
        for d in controle_livrable.get("defauts", []):
            ajout(f"- Défaut : {d['code']} — {d['detail']}")

    # --- FINAL_GATE (16/11/2026) : statut final mécanique, calculé par
    # model_canonique.composants_gate APRÈS l'arbitrage (lieu unique). Le
    # finaliseur LLM commente, il ne décide pas. Format : une ligne par
    # composant + FINAL_STATUS.
    # --- mission 015 : décisions par proposition, couverture des preuves et
    # synthèse de réconciliation. Rendues AVANT le gate pour que le lecteur
    # ait les faits avant le verdict ; absentes des missions non scientifiques.
    propositions_cfg = [str(p).upper()
                        for p in _propositions_mission(config)]
    if propositions_cfg:
        extraction = model_canonique.extraire_decisions_scientifiques(
            contributions, propositions_cfg)
        ajout("\n## Décisions scientifiques par proposition")
        libelles = _gate_config(config).get("propositions_libelles") or {}
        for pid in propositions_cfg:
            d = extraction["decisions"].get(pid)
            libelle = libelles.get(pid) or libelles.get(pid.lower()) or ""
            if d:
                ajout(f"- **{pid}** {libelle} → **{d['verdict']}** "
                      f"(rendue par {d['agent']})")
            else:
                ajout(f"- **{pid}** {libelle} → *aucune décision rendue*")
        if len(extraction["historique"]) > len(extraction["decisions"]):
            ajout("\nCheminement (décisions successives, la dernière compte) :")
            for e in extraction["historique"]:
                ajout(f"- {e['proposition']} = {e['verdict']} ({e['agent']})")

    couv = etat.get("couverture_preuves")
    if couv:
        ajout("\n## Couverture des preuves")
        ajout(f"- Expériences valides relues : "
              f"{', '.join(str(e) for e in couv.get('couvertes') or []) or 'aucune'}")
        if couv.get("ecartees"):
            for e in couv["ecartees"]:
                ajout(f"- Expérience {e['experience_id']} écartée avec motif "
                      f"({e['agent']}) : « {e['extrait']} »")
        if couv.get("manquantes"):
            ajout(f"- **Expériences valides NON relues ni écartées : "
                  f"{', '.join(str(e) for e in couv['manquantes'])}**")
        if couv.get("statuts_perimes"):
            for s in couv["statuts_perimes"]:
                ajout(f"- **Statut périmé** : expérience {s['experience_id']} "
                      f"déclarée invalide par {s['agent']} alors que le registre "
                      f"indique {s['statut_registre']}")

    if etat.get("synthese_reconciliation"):
        ajout("\n## Synthèse de réconciliation")
        ajout(etat["synthese_reconciliation"])

    if gate:
        ajout("\n## FINAL_GATE")
        for ligne in model_canonique.lignes_gate(gate["composants"]):
            ajout(ligne)
        ajout(f"\nFINAL_STATUS = **{gate['statut']}**")
        if gate["statut"] != model_canonique.GATE_OK:
            ajout("Composants bloquants :")
            for r in gate["raisons"]:
                ajout(f"- {r}")

    ajout("\n## Ressources découvertes (cette session)")
    if not etat["ressources_session"]:
        ajout("Aucune ressource proposée pendant cette session.")
    for statut in ("CLAIM_SUPPORTE", "SOURCE_LUE", "URL_OK", "DEPRECIEE",
                   "URL_INVALIDE", "URL_NON_CONFIRMEE"):
        liste = [r for r in etat["ressources_session"] if r["statut"] == statut]
        if liste:
            ajout(f"### [{statut}]")
            for r in liste:
                ajout(f"- **{r['nom']}** — {r['url']} — {r.get('description', '')}")

    ajout("\n## Sources de réflexion intégrées (mémoire)")
    if etat["memoire"]["sources_reflexion"]:
        for r in etat["memoire"]["sources_reflexion"][-20:]:
            ajout(f"- **{r['nom']}** — {r['url']} [{r.get('statut', '?')}]")
    else:
        ajout("Aucune pour l'instant.")

    ajout("\n## Journal des invitations")
    if not etat["invitations_session"]:
        ajout("Aucune invitation pendant cette session.")
    for statut in ("acceptee", "en_attente", "refusee"):
        liste = [i for i in etat["invitations_session"] if i["statut"] == statut]
        if liste:
            ajout(f"### {statut.upper()}")
            for i in liste:
                ajout(f"- {i['invite_par']} → « {i['role_invite']} » "
                      f"(modèle `{i['modele']}`) — tour {i['tour']} — {i.get('justification', '')}")
                if i.get("raison"):
                    ajout(f"  - Raison : {i['raison']}")

    ajout("\n## Journal des vérifications de ressources")
    if not etat["verifications_session"]:
        ajout("Aucune vérification pendant cette session.")
    for v in etat["verifications_session"]:
        ajout(f"- « {v['nom']} » → [{v['statut']}] {v.get('detail', '')} "
              f"(vérifié par : {v['verifie_par']}, tour {v['tour']})")

    ajout("\n## Agents retirés")
    if etat["retires"]:
        for r in etat["retires"]:
            ajout(f"- « {r['agent']} » (tour {r['tour']}) : {r['raison']}")
    else:
        ajout("Aucun.")

    ajout("\n## Roster final")
    ajout("| Agent | Modèle | Fournisseurs (ordre de bascule) | Arrivée | Invité par |")
    ajout("|---|---|---|---|---|")
    for a in etat["roster"]:
        if a.get("retire"):
            continue
        arrivee = "initial" if a["tour_arrivee"] == 1 else f"tour {a['tour_arrivee']}"
        invite_par = a.get("invite_par") or "—"
        fournisseurs = ", ".join(c[0] for c in connecteurs_actifs(a, etat))
        ajout(f"| {a['nom']} | `{a['modele']}` | {fournisseurs} | {arrivee} | {invite_par} |")

    ajout("\n## Incidents")
    if etat["incidents"]:
        for i in etat["incidents"]:
            ajout(f"- {i}")
    else:
        ajout("Aucun.")

    soupcons = etat.get("soupcons_gate") or []
    if soupcons:
        ajout("\n## Soupçons sur le gate (contestations du laboratoire)")
        for s in soupcons:
            ajout(f"- {s['agent']} (tour {s['tour']}) — composant "
                  f"`{s['composant']}` : rejeu mécanique **{s['rejeu']}** — "
                  f"raison : {s['raison']}")
        ajout("\n> Ces soupçons ne modifient pas le verdict du gate : ils "
              "sont consignés pour l'opérateur (vérification humaine).")

    examinees = etat.get("observations_examinees") or []
    if examinees:
        ajout("\n## Observations externes examinées")
        for o in examinees:
            ajout(f"- {o['id']} → **{o['verdict']}** ({o['agent']}, tour "
                  f"{o['tour']}) — {o['justification']}")

    ajout("\n## Coûts estimés de la session")
    ajout("| Fournisseur | Appels | Coût estimé (USD) |")
    ajout("|---|---|---|")
    noms_fournisseurs = set(etat["compteur"]["par_fournisseur"]) \
        | set(etat["compteur"]["appels_par_fournisseur"])
    for nom in sorted(noms_fournisseurs):
        cout = etat["compteur"]["par_fournisseur"].get(nom, 0.0)
        nb = etat["compteur"]["appels_par_fournisseur"].get(nom, 0)
        ajout(f"| {nom} | {nb} | {cout:.4f} |")
    ajout(f"| **Total appels modèles** | {etat['compteur']['appels']} | "
          f"**{etat['compteur']['total']:.4f}** |")
    ajout(f"| Recherches web (Tavily) | {etat['compteur']['recherches']} | "
          f"{etat['compteur']['cout_recherches']:.4f} |")
    total = etat["compteur"]["total"] + etat["compteur"]["cout_recherches"]
    ajout(f"| **Total session** | — | **{total:.4f}** |")
    ajout(f"| Appels en échec | {etat['compteur']['echecs']} | — |")
    ajout("\n> Estimations basées sur les prix de `config.yaml` (modifiables) ; "
          "les fournisseurs sans clé coûtent 0 ; `None` = prix non renseigné.\n")

    avancement = _lignes_avancement_programme()
    if avancement:
        ajout("\n## Avancement du programme")
        for ligne in avancement:
            ajout(ligne)
    cumuls = _lignes_couts_cumules()
    if cumuls:
        ajout("\n## Coûts cumulés du laboratoire")
        for ligne in cumuls:
            ajout(ligne)
    ajout("## Mémoire (état cumulé après session)")
    ajout(f"- Ressources en mémoire : {len(etat['memoire']['ressources'])} "
          f"({sum(1 for r in etat['memoire']['ressources'] if r.get('statut') in ('SOURCE_LUE', 'CLAIM_SUPPORTE'))} lues/appuyées)")
    ajout(f"- Sources de réflexion : {len(etat['memoire']['sources_reflexion'])}")
    ajout(f"- Pistes notées : {len(etat['memoire']['pistes'])}")
    ajout(f"- Agents recrutés (cumul) : {len(etat['memoire']['agents_recrutes'])}")
    ajout(f"- Sessions passées : {len(etat['memoire']['sessions'])}")
    if etat.get("memoire_longue_regenerée"):
        ajout("- Mémoire longue (memoire_longue.md) : régénérée cette session "
              f"({etat['memoire_longue_regenerée']} caractères)")
    return "\n".join(l)


# ------------------------------------------------------------ sondes et vérifs


def sonder_fournisseurs(etat):
    """Vérifie au démarrage quels fournisseurs sont joignables."""
    config = etat["config"]
    sante = etat["sante"]
    for nom, spec in config["fournisseurs"].get("sans_cle", {}).items():
        if etat["simulation"]:
            sante[nom] = {"disponible": True, "detail": "simulation — non sondé", "sans_cle": True}
            continue
        try:
            r = httpx.get(spec["base_url"].rstrip("/") + "/models", timeout=20)
            sante[nom] = {"disponible": r.status_code < 500, "sans_cle": True,
                          "detail": f"HTTP {r.status_code}"}
        except Exception as e:
            sante[nom] = {"disponible": False, "sans_cle": True, "detail": str(e)}
    for nom, spec in config["fournisseurs"].get("avec_cle", {}).items():
        cle = os.environ.get(spec["api_key_env"])
        if not cle:
            sante[nom] = {"disponible": False, "sans_cle": False,
                          "detail": f"clé {spec['api_key_env']} absente du .env"}
            continue
        if etat["simulation"]:
            sante[nom] = {"disponible": True, "sans_cle": False, "detail": "simulation — non sondé"}
            continue
        try:
            client = OpenAI(base_url=spec["base_url"], api_key=cle,
                            timeout=60, max_retries=0)
            # Sonde par mini-appel réel (8 tokens) : plus fiable qu'un simple
            # listage de modèles (un compte peut lister mais être bloqué,
            # ex. échec de paiement 402 chez Mistral).
            client.chat.completions.create(
                model=spec.get("sonde_modele", "gpt-4o"),
                messages=[{"role": "user", "content": "OK"}], max_tokens=8)
            sante[nom] = {"disponible": True, "sans_cle": False,
                          "detail": f"mini-appel OK ({spec.get('sonde_modele')})"}
        except Exception as e:
            sante[nom] = {"disponible": False, "sans_cle": False, "detail": str(e)[:200]}


def lister_modeles(base_url, cle):
    """Liste les modèles d'un fournisseur. Les formats de réponse varient :
    OpenAI/Mistral/Groq renvoient {"data": [...]}, Together renvoie une liste
    nue (constaté le 26/09/2026 — le listage via le SDK OpenAI plantait sur
    le format Together). Gère les deux, via httpx."""
    r = httpx.get(base_url.rstrip("/") + "/models",
                  headers={"Authorization": "Bearer " + cle}, timeout=30)
    r.raise_for_status()
    corps = r.json()
    entrees = corps.get("data", []) if isinstance(corps, dict) else corps
    ids = []
    for e in entrees:
        ids.append(e["id"] if isinstance(e, dict) else str(e))
    return sorted(ids)


def verifier_modeles(config):
    """Commande --verif-modeles : liste les modèles actifs de chaque fournisseur."""
    for nom, spec in config["fournisseurs"].get("sans_cle", {}).items():
        try:
            r = httpx.get(spec["base_url"].rstrip("/") + "/models", timeout=30)
            print(f"- {nom} (sans clé) : HTTP {r.status_code}")
            try:
                ids = sorted(m["id"] for m in r.json().get("data", []))
                print("    " + (", ".join(ids) if ids else
                                "(liste vide ou absente — certains alias répondent quand même)"))
            except Exception:
                print("    (réponse non JSON)")
        except Exception as e:
            print(f"- {nom} (sans clé) : ERREUR {e}")
    for nom, spec in config["fournisseurs"].get("avec_cle", {}).items():
        cle = os.environ.get(spec["api_key_env"])
        if not cle:
            print(f"- {nom} : clé {spec['api_key_env']} absente — ignoré.")
            continue
        try:
            ids = lister_modeles(spec["base_url"], cle)
            print(f"- {nom} : {len(ids)} modèles actifs")
            for m in ids:
                print(f"    {m}")
        except Exception as e:
            print(f"- {nom} : ERREUR {e}")


# ------------------------------------------------------------ programme principal


def main():
    parseur = argparse.ArgumentParser(description="Forum créatif multi-agents (phase 1).")
    parseur.add_argument("--tours", type=int,
                         help="Nombre de tours (sinon : valeur de config.yaml).")
    parseur.add_argument("--simulation", action="store_true",
                         help="Test complet sans clé API (agents simulés).")
    parseur.add_argument("--live", action="store_true",
                         help="Diffuse le débat en direct vers un navigateur (SSE, port 8000).")
    parseur.add_argument("--headless", action="store_true",
                         help="Mode administré par admin.py : pas de serveur web, les "
                              "événements vont dans logs/evenements_<id>.jsonl. Un SIGTERM "
                              "provoque un arrêt propre (rapport partiel écrit).")
    parseur.add_argument("--verif-modeles", action="store_true",
                         help="Liste les modèles actifs de chaque fournisseur, puis quitte.")
    parseur.add_argument("--mission-id", type=str, default=None,
                         help="Identifiant court de la mission (ex. 007-A), repris dans le "
                              "nom du rapport archivé — rapport_<id>_<horodatage>.md au lieu "
                              "de rapport_<horodatage>.md. Optionnel : absent, le nom actuel "
                              "est inchangé (ex. sessions sans mission numérotée, Relaiflow).")
    args = parseur.parse_args()
    if args.mission_id and not re.fullmatch(r"[A-Za-z0-9-]+", args.mission_id):
        parseur.error("--mission-id : seuls lettres, chiffres et tiret sont acceptés "
                      f"(reçu {args.mission_id!r})")

    load_dotenv(DOSSIER / ".env")
    config = charger_config()
    if args.verif_modeles:
        verifier_modeles(config)
        return

    # 25/11/2026 (demande Christophe) : POINT DE REPRISE — état mécanique de
    # la mission précédente (écrit par l'enchaîneur), injecté dans la mission
    # pour que le labo reprenne où il s'était arrêté au lieu de re-dériver le
    # contexte (les tours s'épuisaient en relectures d'inventaires).
    try:
        reprise = json.loads((DOSSIER / "serie" / "point-reprise.json")
                             .read_text(encoding="utf-8"))
        config["mission"] = (config["mission"] or "") + (
            "\n\n## Point de reprise (état mécanique de la mission "
            f"{reprise.get('mission', '?')})\n"
            f"- Gate : {reprise.get('status', '?')} ; verdicts : "
            f"{reprise.get('verdicts')} ; coût : {reprise.get('cout')}\n"
            "- Les acquis, archives et l'inventaire sont dans l'état de la "
            "mission précédente : NE PAS tout relire depuis le début — "
            "reprendre à l'étape suivante du plan de la mission.")
    except (OSError, json.JSONDecodeError, AttributeError):
        pass

    initialiser_fichiers_memoire(config)
    memoire = charger_memoire(config)
    nb_tours = args.tours or config["forum"]["tours"]

    # journaux cumulatifs : rotation au démarrage (appels_api, recherche_web,
    # context_warnings) — l'ancien fichier est archivé avec horodatage, la
    # session repart sur un fichier vierge (cf. rotater_logs_session).
    (DOSSIER / "logs").mkdir(exist_ok=True)
    archives = rotater_logs_session(config)
    for nom in archives:
        print(f"Journal archivé : logs/{nom}")

    # mémoire longue (niveau long terme) : résumé structuré de toutes les
    # sessions, injecté dans le prompt système de chaque agent. Simple
    # lecture ; l'écriture n'a lieu qu'en fin de session (regen_memoire_longue).
    nom_memoire_longue = config.get("contexte", {}).get(
        "fichier_memoire_longue", "memoire_longue.md")
    chemin_memoire_longue = DOSSIER / nom_memoire_longue
    memoire_longue = (chemin_memoire_longue.read_text(encoding="utf-8")
                      if chemin_memoire_longue.exists() else None)

    # option « stop » : ne pas écraser un rapport existant
    fichier_rapport = "rapport-simulation.md" if args.simulation else "rapport.md"
    if (not args.simulation and config["forum"]["rapport"]["mode"] == "stop"
            and (DOSSIER / fichier_rapport).exists()):
        sys.exit("ARRÊT : un rapport.md existe déjà (mode 'stop' dans config.yaml). "
                 "Renomme-le ou passe en mode 'ecraser'.")

    # --- roster initial (depuis config.yaml) ---
    roster = []
    for a in config["agents"]:
        spec = config["modeles"].get(a["modele"])
        if not spec:
            sys.exit(f"ERREUR : le modèle « {a['modele']} » de l'agent {a['nom']} "
                     f"n'est pas dans le catalogue de config.yaml.")
        roster.append({"nom": a["nom"], "slug": slugify(a["nom"]),
                       "role": a.get("role", ""), "modele": a["modele"],
                       "prompt_fichier": a["prompt"], "tour_arrivee": 1,
                       "invite_par": None, "justification": None,
                       "connecteurs": a.get("connecteurs"), "invite": False,
                       "max_tokens": a.get("max_tokens")})

    # --- réintégration des invités de la session précédente (optionnel) ---
    if config["forum"].get("recharger_invites"):
        for rec in memoire.get("agents_recrutes", []):
            if len(roster) >= config["validation_invitations"]["plafond_agents"]:
                break
            if rec.get("modele") not in config["modeles"]:
                continue  # catalogue session-scopé : modèle non reconductible
            fichier = rec.get("prompt_fichier", "")
            if not (DOSSIER / fichier).exists():
                continue
            roster.append({"nom": rec["role"], "slug": rec.get("slug", slugify(rec["role"])),
                           "role": rec["role"], "modele": rec["modele"],
                           "prompt_fichier": fichier, "tour_arrivee": 1,
                           "invite_par": rec.get("invite_par"),
                           "justification": rec.get("justification"),
                           "connecteurs": rec.get("connecteurs"), "invite": True,
                           "persistant": True,
                           "max_tokens": rec.get("max_tokens")})

    etat = {"config": config, "memoire": memoire, "roster": roster,
            "memoire_longue": memoire_longue,
            "clients": {}, "sante": {}, "dernier_appel": {},
            "compteur": {"appels": 0, "echecs": 0, "total": 0.0,
                         "par_fournisseur": {}, "par_modele": {},
                         "appels_par_fournisseur": {},
                         "recherches": 0, "cout_recherches": 0.0},
            "incidents": [], "retires": [],
            "invitations_session": [], "verifications_session": [],
            "ressources_session": [], "pistes_session": [],
            "recherches_par_agent_tour": {}, "arret_cout": False,
            "echecs_infra": 0, "arret_infra": None,
            "simulation": args.simulation, "nb_tours": nb_tours}

    # Laboratoire de recherche autonome (17/11/2026) : backend d'exécution,
    # registre scientifique et dev-agent ne sont construits QUE si le thème
    # active outils_experimentaux — jamais sur Relaiflow/essai/mesia.
    if config["forum"].get("outils_experimentaux"):
        etat["backend_execution"] = sandbox_experience.ExecutionLocaleBubblewrap()
        chemin_registre = DOSSIER / config["forum"].get("registre_fichier", "registre.sqlite")
        etat["registre_con"] = registre.connecter(chemin_registre)
        cfg_dev_agent = config["forum"].get("dev_agent") or {}
        if cfg_dev_agent.get("type") == "opencode":
            import dev_agents_opencode
            etat["dev_agent"] = dev_agents_opencode.OpenCodeAdapter(
                provider=cfg_dev_agent["provider"],
                modele=cfg_dev_agent["modele"],
                # 09/12/2026 : durcissement réseau/accès disque du dev-agent
                # (config dev_agent.isoler_bwrap: false pour désactiver).
                isoler_bwrap=bool(cfg_dev_agent.get("isoler_bwrap", True)))
        # proposer_hypothese (18/11/2026) a besoin d'un numéro de cycle pour
        # enregistrer_hypothese (colonne NOT NULL) — dérivé du préfixe
        # numérique de --mission-id (« 007-A » -> 7), jamais inventé : sans
        # --mission-id, cycle_actuel reste None et l'outil refuse plutôt que
        # d'enregistrer sous un cycle arbitraire (fail closed, cf. CLAUDE.md).
        etat["cycle_actuel"] = None
        if args.mission_id:
            m = re.match(r"(\d+)", args.mission_id)
            if m:
                etat["cycle_actuel"] = int(m.group(1))
        # Correctif 014f (20/11/2026) : contrat canonique de mission — les
        # 6 soumissions de 014e sont toutes parties SANS contrat valide,
        # donc sans aucune expérience vérifiable possible. Si la config du
        # thème déclare un contrat canonique, il est validé ici UNE FOIS
        # (refus = incident affiché, jamais un silencieux : un contrat
        # canonique invalide garantirait 0 EXPERIMENT_VALID) puis appliqué
        # par soumettre_developpement quand l'agent n'en fournit pas
        # (contrat_obligatoire). Aucun effet sur les thèmes sans ces clés.
        contrat_canonique = config["forum"].get("contrat_canonique")
        if contrat_canonique:
            ok_cc, defauts_cc = sandbox_experience.valider_contrat(contrat_canonique)
            if not ok_cc:
                print("INCIDENT : contrat_canonique de la config refusé par "
                      f"valider_contrat ({len(defauts_cc)} défaut(s)) — il ne "
                      "sera PAS appliqué :\n"
                      + "\n".join(f"- {d}" for d in defauts_cc))
                contrat_canonique = None
            else:
                # 30/11/2026 : un contrat canonique dont le plan dépasse le
                # plafond ferait refuser CHAQUE soumission (dimensionnement
                # préalable) — défaut opérateur, signalé ici une fois.
                refus_cc = _refus_plan_au_dela_du_plafond(
                    contrat_canonique, origine="canonique")
                if refus_cc:
                    print("INCIDENT : contrat_canonique de la config au-delà du "
                          "plafond d'exécutions — il ne sera PAS appliqué : "
                          + refus_cc)
                    contrat_canonique = None
        etat["contrat_canonique"] = contrat_canonique

    # --- mode --live : serveur SSE dans un thread d'arrière-plan ---
    # (dépendance : aucune — live_server.py utilise la bibliothèque standard ;
    #  en cas d'échec, le forum continue simplement sans streaming)
    if args.live:
        try:
            from live_server import demarrer_live
            etat["bus"] = demarrer_live(titre=config.get("titre"))
        except Exception as e:
            print(f"AVERTISSEMENT : mode --live indisponible ({e}) — "
                  f"le forum continue sans streaming.")

    # --- mode --headless : administré par admin.py ---
    # Pas de serveur web (le port appartient au maître) ; les événements sont
    # écrits dans un fichier JSONL relu par admin.py. Le SIGTERM est converti
    # en KeyboardInterrupt : l'arrêt administrateur écrit un rapport partiel.
    if args.headless:
        # Sans FORUM_SESSION_ID (lancement CLI), id horodaté comme
        # /admin/start : « manuel » cumulait toutes les sessions CLI dans le
        # même fichier (constaté le 21/10/2026).
        session_id = (os.environ.get("FORUM_SESSION_ID")
                      or time.strftime("%Y%m%d-%H%M%S"))
        (DOSSIER / "logs").mkdir(exist_ok=True)
        etat["evenements_fichier"] = DOSSIER / "logs" / f"evenements_{session_id}.jsonl"
        signal.signal(signal.SIGTERM, _sigterm)
        print(f"[headless] Session {session_id} — événements relayés vers "
              f"logs/evenements_{session_id}.jsonl")

    print("Sondage des fournisseurs…")
    sonder_fournisseurs(etat)
    for nom, s in etat["sante"].items():
        marque = "OK" if s["disponible"] else "indisponible"
        print(f"  - {nom} : {marque} ({s['detail']})")
    indispo_cles = [nom for nom, s in etat["sante"].items()
                    if not s["disponible"] and not s.get("sans_cle")
                    and "clé" in s.get("detail", "")]
    if indispo_cles:
        print("AVERTISSEMENT : clés manquantes pour : " + ", ".join(indispo_cles) +
              " — le forum basculera sur les fournisseurs sans clé.")

    emettre(etat, "session_start",
            roster=[{"nom": a["nom"], "modele": a["modele"]}
                    for a in roster if a["tour_arrivee"] == 1],
            mission=config["mission"].strip(),
            tours=nb_tours, simulation=args.simulation)

    # --- PHASE MODEL_BUILD (23/10/2026, durcie le 27/10/2026) : modèle
    # canonique de la mission. Construit AVANT le tour 1 (question, acteurs,
    # flux, invariants, hypothèses, vocabulaire). État séparé de la mémoire
    # conversationnelle : il n'est jamais modifié implicitement. Parseur
    # déterministe du format « ## MODÈLE CANONIQUE » + complétion LLM
    # optionnelle (1 appel) pour les missions sans structure.
    # Fail closed (P0-1 du 27/10/2026) : un modèle invalide (acteurs bruités
    # type « API, DEBUT, Markdown », bloc canonique non parsé…) est
    # RECONSTRUIT, jamais utilisé tel quel ; si la reconstruction échoue, la
    # session REFUSE de démarrer — sauf missions en prose explicitement
    # autorisées (degrade_autorise), dont le modèle est alors nettoyé de ses
    # acteurs bruités.
    integrite = config.get("integrite_modele", {})
    if integrite.get("actif", True):
        modele = model_canonique.construire_modele(config["mission"].strip())
        etat["modele_canonique"] = modele
        defauts = model_canonique.defauts_modele(modele)
        reconstructions = 0
        if defauts and integrite.get("construction_llm"):
            print("Modèle canonique invalide (" + "; ".join(d["code"] for d in defauts)
                  + ") — reconstruction par LLM…")
            modele = construire_modele_llm(etat)
            reconstructions = 1
            defauts = model_canonique.defauts_modele(modele)
        if defauts:
            details = "; ".join(f"{d['code']} : {d['detail']}" for d in defauts)
            if modele["source"] == "degrade" and integrite.get("degrade_autorise", True):
                retires = model_canonique.nettoyer_modele(modele)
                print("AVERTISSEMENT — CANONICAL_MODEL_INVALID mais dégradé autorisé : "
                      + details + f" — {retires} acteur(s) bruité(s) retiré(s), "
                      "le garde reste peu puissant.")
                etat["modele_invalide"] = {
                    "defauts": details, "degrade_autorise": True,
                    "acteurs_retires": retires, "reconstructions": reconstructions}
            else:
                emettre(etat, "modele_invalide", defauts=details,
                        reconstructions=reconstructions)
                sys.exit("CANONICAL_MODEL_INVALID : " + details + " — session refusée "
                         "(fail closed). Fournir un bloc « ## MODÈLE CANONIQUE DE LA "
                         "MISSION » dans la mission, ou activer "
                         "integrite_modele.construction_llm / degrade_autorise.")
        etat["modele_canonique"] = modele
        etat["journal_integrite"] = []
        etat["registre_inferences"] = []
        etat["changements_modele"] = []
        etat["propositions_angle"] = []
        # --- état du gate (16/11/2026) : la question active démarre sur la
        # question exacte du modèle ; le champ SEO démarre UNVERIFIED quand la
        # mission exige une requête SEO (seul l'arbitre finaliseur peut le
        # faire évoluer, avec une raison écrite).
        etat["question_active"] = modele.get("mission_question") or None
        # 16/11/2026 (req. 2) : historique des angles acceptés — démarre sur
        # la question initiale, chaque acceptation (mécanique ou arbitre)
        # ajoute la nouvelle question (appliquer_angle_accepte).
        etat["angle_history"] = ([modele["mission_question"]]
                                 if modele.get("mission_question") else [])
        etat["seo_demand_status"] = (model_canonique.SEO_UNVERIFIED
                                     if model_canonique.mission_seo(modele) else None)
        etat["mission_conflit"] = model_canonique.conflits_question(modele)
        if etat["mission_conflit"]:
            # MISSION_CONFLICT AVANT le tour 1 : la question canonique est
            # retirée du champ rédactionnel, plus aucune question active tant
            # qu'un angle propre n'est pas proposé et accepté.
            etat["question_active"] = None
            emettre(etat, "mission_conflit",
                    clauses=[c["expression"] for c in etat["mission_conflit"]],
                    extraits=[c["extrait"] for c in etat["mission_conflit"]])
            print("MISSION_CONFLICT détecté AVANT le tour 1 : la question exacte "
                  "enfreint la mission (" + "; ".join(
                      "« " + c["expression"] + " »" for c in etat["mission_conflit"])
                  + ") — rédaction interdite tant qu'un angle n'est pas accepté.")
        m = modele
        emettre(etat, "modele_construit", source=m["source"],
                acteurs=len(m["actors"]), invariants=len(m["invariants"]),
                hypotheses=len(m["structural_hypotheses"]),
                vocabulaire=len(m["forbidden_ambiguities"]))
        print(f"Modèle canonique construit (source : {m['source']}) — "
              f"{len(m['actors'])} acteurs, {len(m['invariants'])} invariants, "
              f"{len(m['structural_hypotheses'])} hypothèses.")

    historique, contributions = [], []
    # --- retours humains de la page de débat (logs/retours.jsonl) ---
    # Lus au démarrage de la session, injectés dans le fil comme première
    # contribution (les agents les voient dès le tour 1) et marqués lus.
    retours = charger_retours_non_lus()
    if retours:
        for r in retours:
            historique.append({"role": "user", "content":
                               f"[Retour de l'humain avant la session, {r.get('date', '')}]\n"
                               f"{r.get('texte', '')}"})
            contributions.append({"tour": 1, "agent": "Humain (retour)",
                                  "modele": "—", "texte": r.get("texte", "")})
            print(f"Retour humain injecté : {r.get('texte', '')[:80]}…")
        marquer_retours_lus()
        emettre(etat, "incident", agent="Orchestrateur",
                message=f"{len(retours)} retour(s) humain(s) relu(s) en ouverture de session "
                        f"(affiché(s) dans le rapport, tour 1).")
    # --- MISSION_CONFLICT (16/11/2026) : consigne injectée comme première
    # contribution visible par les agents dès le tour 1. La question canonique
    # est interdite ; la session doit accepter un nouvel angle (proposer_angle)
    # avant toute rédaction.
    if etat.get("mission_conflit"):
        historique.append({"role": "user", "content":
                           "[Contrôleur du forum — AVANT LE TOUR 1]\nMISSION_CONFLICT : "
                           "la question exacte du modèle canonique enfreint la mission "
                           "elle-même (" + "; ".join(
                               "« " + c["expression"] + " »" for c in etat["mission_conflit"])
                           + "). Elle est retirée du champ rédactionnel. Avant de rédiger "
                           "quoi que ce soit, proposez un nouvel ANGLE avec l'outil "
                           "proposer_angle : une question alternative qui respecte la "
                           "mission et ne reformule pas une page déjà publiée. La première "
                           "proposition propre sera acceptée comme question active de "
                           "session ; les contrôles de dérive s'y référeront ensuite."})
    interrompu = False
    print(f"Début de la session — {nb_tours} tours, {len(roster)} agents au départ.")
    # 01/12/2026 (tours adaptatifs, demande Christophe) : l'étude peut
    # s'étendre au-delà de ses tours configurés quand une soumission attend
    # d'être exploitée sans décision convergée (le dev-agent prend 13-27 min,
    # la décision restait NON_TESTEE faute de fenêtre de lecture) — borné à
    # +4 tours, jamais une boucle.
    EXTENSION_ETUDE_MAX = 4
    try:
        nb_tours_effectif = nb_tours
        tour = 1
        while tour <= nb_tours_effectif:
            etat["tour_en_cours"] = tour
            print(f"--- Tour {tour} ---")
            emettre(etat, "tour_start", tour=tour)
            for agent in list(roster):
                if agent.get("retire") or agent["tour_arrivee"] > tour:
                    continue
                emettre(etat, "agent_start", agent=agent["nom"],
                        modele=agent["modele"], tour=tour)
                if args.simulation:
                    texte = interroger_agent_simule(agent, tour, etat)
                else:
                    texte = interroger_agent(agent, historique, tour, etat)
                emettre(etat, "agent_chunk", agent=agent["nom"], texte=texte)
                emettre(etat, "agent_end", agent=agent["nom"])
                contributions.append({"tour": tour, "agent": agent["nom"],
                                      "modele": agent["modele"], "texte": texte})
                historique.append({"role": "user", "content":
                                   f"[Tour {tour} — {agent['nom']} ({agent['modele']})]\n{texte}"})
                # --- Model Guardian : contrôle d'intégrité de la contribution ---
                # (déterministe ; sur conflit/dérive, le verdict revient avec
                # un feedback injecté dans le fil — la contribution elle-même
                # n'est jamais supprimée)
                verdict = controler_integrite(etat, texte, agent, tour)
                if verdict.get("feedback"):
                    historique.append({"role": "user", "content": verdict["feedback"]})
                print(f"  - {agent['nom']} ({agent['modele']}) : contribution reçue"
                      f" — garde : {verdict['verdict']}")
                if etat.get("arret_cout"):
                    print("  ARRÊT : plafond de coût atteint — fin de la session.")
                    break
                if etat.get("arret_infra"):
                    print("  ARRÊT : défaut de tuyauterie répété — fin de la session.")
                    break
            emettre(etat, "tour_end", tour=tour)
            if integrite.get("actif", True):
                niveau = model_canonique.niveau_derive(
                    etat.get("modele_canonique") or model_canonique.modele_vide(),
                    etat.get("journal_integrite", []))
                emettre(etat, "controle_derive", tour=tour, niveau=niveau)
                etat["niveau_derive_cumul"] = niveau
            if etat.get("arret_cout"):
                break
            if etat.get("arret_infra"):
                break
            # 01/12/2026 (tours adaptatifs) : arrêt précoce MÉCANIQUE des
            # désignations — décisions P1 identiques chez tous les agents sur
            # 2 tours consécutifs ET proposition aux marqueurs présente :
            # l'aboutissement est constaté par le code, jamais auto-déclaré.
            if (etat["config"]["forum"].get("arret_precoce_designation")
                    and tour >= 4
                    and convergence_decisions(contributions, tour)
                    and proposition_presente(contributions)):
                etat["arret_precoce"] = True
                emettre(etat, "arret_precoce", tour=tour,
                        raison="décisions convergées + proposition encadrée")
                print(f"  ARRÊT PRÉCOCE (tour {tour}) : décisions convergées "
                      "et proposition encadrée — fin de la session.")
                break
            # 01/12/2026 (tours adaptatifs) : extension BORNÉE de l'étude —
            # une soumission a eu lieu et la décision n'est pas convergée :
            # laisser le temps de lire et de trancher (max +4 tours).
            if (etat["config"]["forum"].get("extension_etude")
                    and tour == nb_tours_effectif
                    and nb_tours_effectif < nb_tours + EXTENSION_ETUDE_MAX
                    and int(etat.get("soumissions_utilisees", 0) or 0) > 0
                    and not convergence_decisions(contributions, tour)):
                nb_tours_effectif += 1
                print(f"  EXTENSION (tour {tour} → {nb_tours_effectif}, max "
                      f"{nb_tours + EXTENSION_ETUDE_MAX}) : soumission à "
                      "exploiter, décision non convergée.")
            tour += 1
    except KeyboardInterrupt:
        # Interruption pendant le débat (SIGTERM de l'admin en mode --headless,
        # ou Ctrl+C) : rapport partiel avec les contributions des tours terminés.
        interrompu = True
        print("\nARRÊT demandé pendant le débat — rapport partiel en cours d'écriture.")
        signaler_incident(etat, "Session interrompue par l'administrateur — "
                                "rapport partiel (contributions des tours terminés).")

    if interrompu or etat.get("arret_cout") or etat.get("arret_infra"):
        synthese, erreur_synthese = None, None
    else:
        synthese, erreur_synthese = synthese_finale(etat, contributions)
    if erreur_synthese:
        signaler_incident(etat, erreur_synthese)

    # --- livrable formel (27/10/2026) : contrôle mécanique DEBUT PIECE /
    # FIN PIECE, ré-assemblage si invalide, puis extraction des inférences
    # implicites de la partie publiable — AVANT l'arbitrage d'intégrité pour
    # qu'elles passent dans l'audit logique (validation + arbitre).
    if integrite.get("actif", True):
        if interrompu or etat.get("arret_cout") or etat.get("arret_infra"):
            controler_livrable_session(etat, contributions)  # contrôle seul
        else:
            gerer_livrable(etat, contributions)
        extraire_inferences_livrable(etat)

    # --- arbitre d'intégrité fin de session (déterministe + 1 appel LLM) ---
    # Valide les inférences, détecte la pseudo-convergence, mesure la dérive
    # et tranche les propositions de changement de modèle. Tourne aussi sur
    # session interrompue (partie déterministe).
    if integrite.get("actif", True):
        etat["arbitrage_integrite"] = arbitre_integrite(etat, contributions)
        print(f"Arbitrage d'intégrité : dérive "
              f"{etat['arbitrage_integrite']['niveau_derive']} — "
              f"{etat['arbitrage_integrite']['convergence']['confirmations_independantes']} "
              f"confirmation(s) d'inférence indépendante(s).")
        # --- 16/11/2026 (req. 4-5) : la requête SEO que la PIÈCE déclare
        # viser (peut différer de la question active) et l'alignement
        # question active ↔ pièce (déterministe si l'arbitre n'a pas
        # tranché) — consommés par composants_gate.
        controle = etat.get("controle_livrable") or {}
        if controle.get("piece"):
            requete = model_canonique.requete_seo_piece(controle["piece"])
            if requete:
                etat["requete_seo_finale"] = requete
            if etat.get("alignment_status") not in model_canonique.STATUTS_ALIGNEMENT:
                etat["alignment_status"] = model_canonique.alignement_question_piece(
                    etat.get("question_active")
                    or (etat.get("modele_canonique") or {}).get("mission_question") or "",
                    controle["piece"], etat.get("modele_canonique") or {})
        # anti-fabrication : rafraîchi ICI, pas seulement au démarrage — les
        # expériences s'accumulent pendant la session, le composant
        # claims_experimentales doit voir l'état le plus récent. Depuis le
        # 19/11/2026 : ancrage sur les expériences EXPERIMENT_VALID (vérifiées
        # mécaniquement contre leur contrat), et non plus sur succes=1 (qui ne
        # signifiait que « le script est sorti avec le code 0 » — cf.
        # diagnostic Étape A, défauts 63/67).
        if etat.get("registre_con"):
            etat["hypotheses_avec_experience_valide"] = (
                registre.hypotheses_avec_experience_valide(etat["registre_con"]))
            etat["experiences_valides"] = (
                registre.experiences_valides(etat["registre_con"]))
            # Couverture des preuves (mission 015 §3.2) : les expériences
            # VALID du cycle sont les preuves que le collectif DEVAIT
            # exploiter ; la lecture effective est prouvée par les appels
            # réels à lire_resultats (etat["experiences_lues"]), jamais par
            # la citation d'un identifiant dans le texte. Les statuts servent
            # aussi à détecter une affirmation périmée (« exp N invalide »
            # alors que le registre dit VALID — défaut exact de la mission
            # 014, dont la phrase sur 63/67 était périmée).
            if etat["config"]["forum"].get("couverture_preuves"):
                # Mission 017 : périmètre TOUS CYCLES (piège 015-A : les 4
                # VALID sont rattachées à l'hypothèse 65 du cycle 12 — un
                # filtre sur cycle_actuel les excluait et produisait un PASS
                # trivial « 0 relue »), rétréci aux hypothèses que la mission
                # déclare (couverture_preuves.hypotheses), défini AVANT la
                # session dans la config. L'exhaustivité est VÉRIFIÉE par
                # comptage (COUNT) : une liste tronquée par la limite rend le
                # périmètre indéterminé, jamais un PASS.
                cfg_couv = etat["config"]["forum"].get("couverture_preuves")
                cfg_couv = cfg_couv if isinstance(cfg_couv, dict) else {}
                hyps = cfg_couv.get("hypotheses")
                total_dispo = registre.compter_experiences(
                    etat["registre_con"], hypotheses=hyps)
                lignes_exp = registre.lister_experiences(
                    etat["registre_con"], cycle=None, limite=500,
                    hypotheses=hyps)
                exhaustif = len(lignes_exp) >= total_dispo
                statuts_exp = {d["id"]: d.get("validite") for d in lignes_exp}
                valides_cycle = [d["id"] for d in lignes_exp
                                 if d.get("validite")
                                 == sandbox_experience.STATUT_EXPERIENCE_VALIDE]
                preuve_requise = list(cfg_couv.get(
                    "preuve_requise", ["agregat", "code"]))
                etat["couverture_preuves"] = (
                    model_canonique.verifier_couverture_preuves(
                        contributions, valides_cycle,
                        etat.get("lectures_preuves") or {}, statuts_exp,
                        preuve_requise=preuve_requise,
                        exhaustive=exhaustif,
                        requise=cfg_couv.get("requise", True)))
        # --- GATE FINAL (16/11/2026) : statut calculé ICI, mécaniquement,
        # après l'arbitrage (l'arbitre peut influencer des composants — angle,
        # SEO, inférences — mais ne décide jamais le statut). LIEU UNIQUE :
        # model_canonique.composants_gate. Le finaliseur LLM commente le
        # résultat dans le rapport, il ne le produit pas.
        etat["versions_evaluees"] = _versions_evaluees()
        etat["gate_final"] = model_canonique.composants_gate(etat, contributions)
        emettre(etat, "gate_final", statut=etat["gate_final"]["statut"],
                composants={cle: c["statut"]
                            for cle, c in etat["gate_final"]["composants"].items()},
                raisons=etat["gate_final"]["raisons"])
        print(f"Gate final : {etat['gate_final']['statut']} — "
              f"{len(etat['gate_final']['raisons'])} composant(s) non-PASS.")

        # Synthèse de RÉCONCILIATION (mission 015 §4.3) : calculée APRÈS le
        # gate, car elle cite ses verdicts sans pouvoir les contredire.
        texte_reco, erreur_reco = synthese_reconciliation(etat, contributions)
        if erreur_reco:
            signaler_incident(etat, erreur_reco)
        if texte_reco:
            etat["synthese_reconciliation"] = texte_reco

    # --- mémoire longue : régénération après session (non bloquante) ---
    # En simulation, memoire.json n'est pas modifié : pas de régénération.
    # Protocole de regen_memoire_longue : (nombre_de_caractères, message) en
    # cas de succès, (None, raison) en cas d'échec — le discriminant d'erreur
    # est donc detail_ml is None, PAS message (le succès met son libellé dans
    # le 2e élément ; traité comme une erreur, il signalait un incident et
    # imprimait « AVERTISSEMENT » sur une régénération réussie — constaté sur
    # la session prod du 25/09 20:01).
    if not args.simulation:
        detail_ml, message_ml = regen_memoire_longue(etat, contributions, synthese)
        if detail_ml is None:
            signaler_incident(etat, "Mémoire longue : " + (message_ml or "échec inconnu"))
            print("AVERTISSEMENT — mémoire longue non régénérée : " + (message_ml or ""))
        else:
            etat["memoire_longue_regenerée"] = detail_ml
            print(f"Mémoire longue régénérée : {nom_memoire_longue} "
                  f"({detail_ml} caractères, {message_ml})")

    rapport = gen_rapport(etat, contributions, synthese)
    (DOSSIER / fichier_rapport).write_text(rapport, encoding="utf-8")
    print(f"Rapport écrit : {fichier_rapport}")

    # --- anti-fabrication sur le RAPPORT FINAL (19/11/2026, corpus Étape
    # anti-fabrication) : les contributions sont vérifiées par le gate, mais
    # le texte du rapport (écrit par le finaliseur LLM) n'était JAMAIS
    # contrôlé — le rapport 012 affirmait « L'expérience 63 montre une
    # rétention quasi-parfaite » sans qu'aucun composant déclenche
    # (diagnostic Étape A). Fail-closed : si le rapport contient des
    # affirmations non étayées, un composant REJECTED est AJOUTÉ au gate
    # (jamais retiré) et le statut re-agrégé ; s'il est propre, rien ne
    # change. Scopé aux thèmes outils_experimentaux comme le composant.
    violations_rapport = _verifier_rapport_anti_fabrication(etat, rapport)
    if violations_rapport:
        emettre(etat, "gate_final_rapport",
                statut=etat["gate_final"]["statut"],
                violations=violations_rapport)
        print(f"Gate final (rapport) : {etat['gate_final']['statut']} — "
              f"{len(violations_rapport)} violation(s) anti-fabrication "
              f"dans le rapport.")

    # --- SUPERVISEUR DE RECHERCHE (24/11/2026) : tient l'inventaire complet
    # des acquis (synthèses vivantes) — phase hors débat, après le gate et le
    # rapport (elle s'appuie sur le rapport comme source factuelle).
    resultat_superviseur = phase_superviseur(
        etat, contributions, rapport, mission_id=args.mission_id)
    _reinserer_schemas_syntheses()  # les schémas survivent aux réécritures
    if resultat_superviseur:
        etat["superviseur_session"] = resultat_superviseur
        maj = ", ".join(resultat_superviseur.get("syntheses_mises_a_jour") or [])
        print(f"Superviseur de recherche : {resultat_superviseur['agent']} — "
              f"synthèses mises à jour : {maj or 'aucune'}")

    # --- MÉTA-ÉVALUATION (08/12/2026) : si cette session EST la mission
    # méta, les trois phases contradictoires tournent ici (après le
    # superviseur) et produisent le dossier pour l'arbitrage humain.
    resultat_meta = phase_meta_evaluation(
        etat, contributions, rapport, mission_id=args.mission_id)
    if resultat_meta:
        etat["meta_session"] = resultat_meta
        print(f"Méta-évaluation : dossier {resultat_meta['dossier']} — "
              f"phases {resultat_meta['phases']}")

    # --- archive horodatée : une copie par session, dans rapports/ ---
    prefixe_mission = f"{args.mission_id}_" if args.mission_id else ""
    nom_archive = f"rapport_{prefixe_mission}{horodatage_archive()}.md"
    if args.simulation:
        nom_archive = nom_archive.replace(".md", "_simulation.md")
    dossier_archives = DOSSIER / "rapports"
    dossier_archives.mkdir(exist_ok=True)
    (dossier_archives / nom_archive).write_text(rapport, encoding="utf-8")
    # archive= distingue CETTE session de la dernière : nom_archive est
    # horodaté à la FIN de session, donc différent du session_id (horodaté
    # au DÉBUT) — sans ce champ, la page de consultation ne peut pas savoir
    # quel fichier de rapports/ correspond à la session rejouée et retombe
    # sur /rapport (= toujours le rapport.md le plus récent). Émis APRÈS
    # l'écriture de l'archive : un client qui réagit à l'événement trouve
    # déjà le fichier sur disque.
    emettre(etat, "session_end", rapport=fichier_rapport, archive=nom_archive)
    print(f"Archive écrite : rapports/{nom_archive}")

    if not args.simulation:
        etat["memoire"]["sessions"].append({
            "date": maintenant(), "tours": nb_tours,
            "nb_agents": len([a for a in roster if not a.get("retire")]),
            "rapport": "rapport.md",
            "archive": nom_archive,
            "cout_estime_usd": round(etat["compteur"]["total"]
                                     + etat["compteur"]["cout_recherches"], 4),
            # intégrité du modèle (champ optionnel, ajouté le 23/10/2026 —
            # les anciennes entrées de memoire.json n'en ont pas)
            "integrite": {
                "derive": etat.get("arbitrage_integrite", {}).get(
                    "niveau_derive", "DRIFT_NONE"),
                "conflits": sum(1 for e in etat.get("journal_integrite", [])
                                if e["verdict"] == "MODEL_CONFLICT"),
                "avertissements": sum(1 for e in etat.get("journal_integrite", [])
                                      if e["verdict"] == "MODEL_WARNING"),
                # livrable formel (champ optionnel, 27/10/2026) : statut du
                # contrôle mécanique DEBUT PIECE / FIN PIECE — absent si la
                # mission n'exige pas de livrable
                "livrable": (etat.get("controle_livrable") or {}).get("statut"),
                # gate final (16/11/2026) : statut mécanique LIVRABLE_OK /
                # LIVRABLE_HOLD / LIVRABLE_REJECTED calculé par
                # composants_gate après l'arbitrage — absent si l'intégrité
                # du modèle est désactivée
                "gate": (etat.get("gate_final") or {}).get("statut"),
            }})
        ecrire_json(DOSSIER / config["memoire"]["fichier"], memoire)
        print("Mémoire mise à jour : memoire.json")
    else:
        print("Mode simulation : memoire.json n'est PAS modifié "
              "(journaux de simulation : invitations/verifications séparés).")

    print("\n===== RÉCAPITULATIF =====")
    print(f"Tours : {nb_tours} | Agents au départ : {len(config['agents'])} | "
          f"Agents en fin de session : "
          f"{len([a for a in roster if not a.get('retire')])}")
    print(f"Appels modèles : {etat['compteur']['appels']} "
          f"(dont {etat['compteur']['echecs']} en échec)")
    print(f"Coût modèles estimé : {etat['compteur']['total']:.4f} USD")
    print(f"Recherches web : {etat['compteur']['recherches']} "
          f"({etat['compteur']['cout_recherches']:.4f} USD)")
    print(f"Invitations : {len(etat['invitations_session'])} "
          f"({sum(1 for i in etat['invitations_session'] if i['statut'] == 'acceptee')} acceptées, "
          f"{sum(1 for i in etat['invitations_session'] if i['statut'] == 'en_attente')} en attente, "
          f"{sum(1 for i in etat['invitations_session'] if i['statut'] == 'refusee')} refusées)")
    print(f"Incidents : {len(etat['incidents'])}")

    # En mode --live, on reste en vie après la session : le serveur web
    # continue de servir la page (relecture du débat) jusqu'à Ctrl+C.
    if etat.get("bus"):
        print("\n[live] Session terminée. Le serveur reste actif sur "
              "http://0.0.0.0:8000 — Ctrl+C pour tout arrêter.")
        try:
            threading.Event().wait()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nArrêt demandé (Ctrl+C) — forum et serveur --live arrêtés.")
