#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
admin.py — Maître du forum : serveur web public (lecture seule) + interface
d'administration qui lance et arrête les sessions depuis le navigateur, sans SSH.

Architecture
------------

    Internet → Nginx (80/443, TLS) → admin.py (127.0.0.1:8000, HTTP)

admin.py écoute en LOOPBACK UNIQUEMENT : l'accès public passe par Nginx
(qui termine le TLS et écrase le header X-Forwarded-For avec $remote_addr —
c'est sur cet écrasement, configuré côté Nginx, que repose la fiabilité du
blocage /admin), l'accès admin passe par le tunnel SSH
(ssh -L 8000:localhost:8000 ubuntu@… puis http://localhost:8000/admin) ou,
si ADMIN_ALLOWED_IPS est renseigné dans .env, via Nginx en HTTPS depuis
une IP connue.

Rôles :
- / et /events : page de débat en lecture seule, protégée par le token depuis
  le 24/09/2026 — réutilise le BusLive et page_html() de live_server.py (titre
  déduit de la mission, clé « titre » de config.yaml). Le paramètre ?theme=
  choisit le thème affiché (défaut : le thème principal « relaiflow »).
- /admin : interface d'administration (token ADMIN_TOKEN du .env,
  cookie signé 24 h à renouvellement glissant, CSRF, rate-limit 5/min/IP).
- Thèmes (20/10/2026) : un thème = un dossier avec sa config, sa mémoire, ses
  rapports et ses logs. « relaiflow » est ce dossier-ci ; les autres vivent
  sous /home/ubuntu/forum-themes (créés par forum-theme.sh ou par la page
  admin). Une session PAR THÈME à la fois : verrou fichier .session.lock dans
  le dossier du thème (création atomique O_EXCL), purgé au démarrage s'il est
  orphelin. Les thèmes différents tournent en parallèle.
- Le worker est forum.py --headless (pas de serveur web, événements écrits
  dans logs/evenements_<id>.jsonl puis relus et diffusés dans le bus).
  Un SIGTERM au worker déclenche son arrêt propre (rapport partiel écrit) ;
  SIGKILL après 5 s en dernier recours.
- Toutes les actions admin sont journalisées dans logs/admin.jsonl
  (timestamp, action, paramètres, IP, résultat — jamais le token).
"""

import datetime
import hashlib
import hmac
import ipaddress
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import httpx
import yaml
from dotenv import load_dotenv

from live_server import TITRE_DEFAUT, BusLive, page_html

# ------------------------------------------------------------------ chemins

DOSSIER = Path(__file__).resolve().parent  # dossier du projet (là où vit forum.py)
CHEMIN_ADMIN_LOG = DOSSIER / "logs" / "admin.jsonl"

HOTE = "127.0.0.1"  # loopback uniquement : Nginx et le tunnel SSH s'y branchent
PORT = int(os.environ.get("FORUM_ADMIN_PORT", "8000"))
# FORUM_ADMIN_PORT : surcharge pour lancer une instance de test sur un autre
# port (avec son propre ADMIN_TOKEN en variable d'environnement) sans toucher
# à l'instance de production.

# ------------------------------------------------------------- thèmes
# Un thème = un dossier avec sa config, sa mémoire, ses rapports et ses logs.
# « relaiflow » est le thème principal (ce dossier) ; les autres vivent sous
# RACINE_THEMES (même structure que forum-theme.sh). Les noms sont validés
# strictement : ils deviennent des chemins de fichiers.

RACINE_THEMES = Path("/home/ubuntu/forum-themes")
NOM_PRINCIPAL = "relaiflow"
THEME_VALIDE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,31}$")


def dossier_theme(nom):
    """Dossier du thème, ou None si le nom est invalide ou inconnu."""
    if nom == NOM_PRINCIPAL:
        return DOSSIER
    if not THEME_VALIDE.match(nom or ""):
        return None
    dossier = (RACINE_THEMES / nom).resolve()
    if dossier.parent != RACINE_THEMES.resolve():
        return None
    return dossier if dossier.is_dir() else None


def session_valide(session_id):
    """Identifiant de session sûr : uniquement [A-Za-z0-9._-], jamais de
    séparateur de chemin (les événements sont relus dans
    logs/evenements_<id>.jsonl)."""
    autorises = set("abcdefghijklmnopqrstuvwxyz"
                    "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-")
    return bool(session_id) and all(c in autorises for c in session_id)


SESSION_HORODATEE = re.compile(r"^(\d{4})(\d{2})(\d{2})-(\d{2})(\d{2})(\d{2})$")

# Nom d'archive produit par forum.py (nom_archive, cf. horodatage_archive()) :
# rapport_[<mission-id>_]2026-11-16T09-06-09[_simulation].md — le segment
# <mission-id> (18/11/2026, --mission-id) est optionnel, [A-Za-z0-9-]+ sans
# underscore pour que le PREMIER '_' après lui délimite sans ambiguïté le
# début de l'horodatage. Charset fermé, aucune traversée de chemin possible
# (pas de '/', pas de '..').
ARCHIVE_VALIDE = re.compile(
    r"^rapport_(?:[A-Za-z0-9-]+_)?\d{4}-\d{2}-\d{2}T\d{2}-\d{2}-\d{2}(_simulation)?\.md$")


def _date_session(identifiant):
    """Date/heure lisible (jj/mm hh:mm) si l'identifiant suit la convention
    AAAAMMJJ-HHMMSS (toutes les sessions depuis le 21/10/2026, et les
    sessions historiques déjà nommées ainsi). None pour les ids legacy
    (ex. manuel-1..5) : leur contenu ne porte aucun horodatage fiable — pas
    de date fabriquée à partir du mtime (artificiel pour ces fichiers-là)."""
    m = SESSION_HORODATEE.match(identifiant)
    if not m:
        return None
    _aaaa, mm, jj, hh, mi, _ss = m.groups()
    return f"{jj}/{mm} {hh}:{mi}"


def _libelle_session(chemin, identifiant):
    """Libellé du menu déroulant : « jj/mm hh:mm — début de la mission »
    (date/heure tirée de l'identifiant, cf. _date_session ; absente pour les
    ids legacy). Mission lue dans la première ligne du fichier d'événements ;
    en-têtes markdown retirés, lignes vides ignorées, plafonnée à 60 car."""
    libelle = identifiant
    try:
        with open(chemin, encoding="utf-8") as f:
            mission = json.loads(f.readline()).get("mission") or ""
        morceaux = []
        for ligne in mission.splitlines():
            ligne = re.sub(r"^#+\s*", "", ligne).strip()
            if not ligne:
                continue
            morceaux.append(ligne)
            if len(" ".join(morceaux)) >= 60:
                break
        texte = " ".join(morceaux)
        if texte:
            libelle = texte[:60] + ("…" if len(texte) > 60 else "")
    except (OSError, ValueError, json.JSONDecodeError):
        pass
    date = _date_session(identifiant)
    return f"{date} — {libelle}" if date else libelle


def sessions_du_theme(theme):
    """Sessions rejouables du thème (un par logs/evenements_*.jsonl), du
    plus récent au plus ancien — alimente le menu déroulant de la page.
    Chaque entrée : {id, label} (label = début de la mission)."""
    dossier = dossier_theme(theme)
    fichiers = []
    if dossier is not None and (dossier / "logs").is_dir():
        for chemin in (dossier / "logs").glob("evenements_*.jsonl"):
            identifiant = chemin.stem[len("evenements_"):]
            if not session_valide(identifiant):
                continue
            try:
                horodatage = chemin.stat().st_mtime
            except OSError:
                continue
            fichiers.append((horodatage, identifiant, chemin))
    return [{"id": i, "label": _libelle_session(c, i)}
            for _, i, c in sorted(fichiers, reverse=True)]


def themes_disponibles():
    noms = [NOM_PRINCIPAL]
    if RACINE_THEMES.is_dir():
        noms += sorted(p.name for p in RACINE_THEMES.iterdir()
                       if p.is_dir() and THEME_VALIDE.match(p.name))
    return noms


def creer_theme(nom):
    """Crée un thème (structure identique à forum-theme.sh : config et .env
    copiés depuis le thème principal, code partagé par lien dur, prompts et
    venv par lien symbolique). Retourne (ok, message)."""
    if not THEME_VALIDE.match(nom or "") or nom == NOM_PRINCIPAL:
        return False, ("nom de thème invalide (minuscules, chiffres, « - » et "
                       "« _ », 32 caractères max)")
    dossier = RACINE_THEMES / nom
    if dossier.exists():
        return False, "ce thème existe déjà"
    try:
        dossier.mkdir(parents=True)
        (dossier / "logs").mkdir()
        os.link(DOSSIER / "forum.py", dossier / "forum.py")
        for fichier in ("admin.py", "live_server.py"):
            try:
                os.link(DOSSIER / fichier, dossier / fichier)
            except OSError:
                pass
        (dossier / "prompts").symlink_to(DOSSIER / "prompts",
                                         target_is_directory=True)
        (dossier / ".venv").symlink_to(DOSSIER / ".venv",
                                       target_is_directory=True)
        shutil.copy2(DOSSIER / "config.yaml", dossier / "config.yaml")
        shutil.copy2(DOSSIER / ".env", dossier / ".env")
        os.chmod(dossier / ".env", 0o600)
    except OSError as e:
        return False, f"création impossible : {e}"
    return True, ""

# ----------------------------------------------------------------- config

load_dotenv(DOSSIER / ".env")
TOKEN = os.environ.get("ADMIN_TOKEN", "")
# Optionnel : adresses autorisées à accéder à /admin à travers un proxy.
# Accepte des IP simples et des préfixes CIDR (ex. 100.64.0.0/10 = tout le
# tailnet Tailscale). Vide = loopback uniquement.


def _parser_reseaux(brut):
    reseaux = []
    for morceau in brut.split(","):
        morceau = morceau.strip()
        if not morceau:
            continue
        try:
            reseaux.append(ipaddress.ip_network(morceau, strict=False))
        except ValueError:
            print(f"ATTENTION : ADMIN_ALLOWED_IPS — entrée ignorée « {morceau} » "
                  "(ni adresse IP ni préfixe CIDR valide)")
    return reseaux


RESEAUX_ADMIN_AUTORISES = _parser_reseaux(os.environ.get("ADMIN_ALLOWED_IPS", ""))


def ip_autorisee(ip):
    """Vrai si l'IP est du loopback ou dans un réseau autorisé."""
    try:
        adresse = ipaddress.ip_address(ip)
    except ValueError:
        return False
    if adresse.is_loopback:
        return True
    return any(adresse in reseau for reseau in RESEAUX_ADMIN_AUTORISES)

PYTHON_WORKER = str(DOSSIER / ".venv" / "bin" / "python")
if not Path(PYTHON_WORKER).exists():
    PYTHON_WORKER = sys.executable

NOM_COOKIE = "forum_admin"
DUREE_COOKIE_S = 24 * 3600
MAX_TENTATIVES_LOGIN = 5   # par IP et par minute
FENETRE_TENTATIVES_S = 60

# ------------------------------------------------------------------- état

def bus_theme(nom):
    """Bus d'événements d'un thème (créé à la demande). Un bus par thème :
    deux sessions parallèles ne mélangent pas leurs flux SSE."""
    return BUS_PAR_THEME.setdefault(nom, BusLive())


BUS_PAR_THEME = {}
# Les bus ne connaissent que les événements émis depuis le démarrage
# d'admin.py ; si un rapport de session précédente existe, l'état doit le
# refléter dès le départ (le lien « Rapport de session » de la page de débat
# en dépend).
for _t in themes_disponibles():
    _d = dossier_theme(_t)
    if _d is not None and (_d / "rapport.md").exists():
        BUS_PAR_THEME.setdefault(_t, BusLive()).etat["rapport"] = "rapport.md"
ETAT = threading.Lock()
SESSIONS = {}           # nom de thème -> dict(pid, session_id, tours, demarrage, processus, ip)
TENTATIVES_LOGIN = {}   # ip -> [horodatages]
REFUS_LOGUES = {}       # ip -> dernier log d'accès refusé (dédup 1/min)
SERVEUR = None


def journaliser_admin(action, ip, parametres=None, resultat="ok", theme=None):
    """Ajoute une ligne dans logs/admin.jsonl. Jamais le token."""
    DOSSIER.joinpath("logs").mkdir(exist_ok=True)
    ligne = {
        "date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "action": action,
        "parametres": parametres or {},
        "ip": ip,
        "resultat": resultat,
    }
    if theme:
        ligne["theme"] = theme
    with open(CHEMIN_ADMIN_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(ligne, ensure_ascii=False) + "\n")


def journaliser_retour(texte, ip, theme=NOM_PRINCIPAL):
    """Retour libre de l'humain (formulaire « retour rapide » de la page de
    débat) : une ligne JSONL dans le logs/retours.jsonl du THÈME (lu par la
    prochaine session de ce thème). Tronqué à 2000 caractères ; jamais de
    donnée sensible attendue ici."""
    try:
        dossier = dossier_theme(theme)
        if dossier is None:
            return
        dossier.joinpath("logs").mkdir(exist_ok=True)
        ligne = {
            "date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
            "ip": ip,
            "texte": texte[:2000],
        }
        with open(dossier / "logs" / "retours.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
    except OSError:
        pass  # le retour humain est secondaire : jamais bloquer la requête


def derniere_ligne_log():
    try:
        with open(CHEMIN_ADMIN_LOG, encoding="utf-8") as f:
            lignes = [l for l in f if l.strip()]
        if not lignes:
            return None
        return lignes[-1].strip()
    except FileNotFoundError:
        return None


# ------------------------------------------------------------- verrou fichier

def lire_verrou(theme=NOM_PRINCIPAL):
    """Relit le .session.lock du thème. None s'il n'existe pas ou est illisible."""
    dossier = dossier_theme(theme)
    if dossier is None:
        return None
    try:
        return json.loads((dossier / ".session.lock").read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def pid_vivant(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except (PermissionError, OSError):
        return True  # vivant mais pas le droit de le sonder


def purger_verrou_au_demarrage():
    """Au démarrage : verrou orphelin (worker laissé par un crash du maître)
    → SIGTERM propre au worker, SIGKILL après 5 s, puis purge du fichier.
    Fait pour CHAQUE thème connu."""
    for nom in themes_disponibles():
        dossier = dossier_theme(nom)
        if dossier is None:
            continue
        chemin_verrou = dossier / ".session.lock"
        lock = lire_verrou(nom)
        if not lock:
            continue
        pid = lock.get("pid")
        if pid and pid_vivant(pid):
            print(f"[admin] Worker orphelin vivant (thème {nom}, pid {pid}, session "
                  f"{lock.get('session_id', '?')}) — arrêt propre…")
            try:
                os.kill(pid, signal.SIGTERM)
            except OSError:
                pass
            time.sleep(5)  # laisse au worker le temps d'écrire son rapport partiel
            if pid_vivant(pid):
                try:
                    os.kill(pid, signal.SIGKILL)
                except OSError:
                    pass
        chemin_verrou.unlink(missing_ok=True)
        print(f"[admin] Verrou orphelin purgé (thème {nom}).")


# ------------------------------------------------------------- mission config.yaml

MAX_MISSION = 30000  # caractères, borne pour le champ mission du formulaire
MAX_DEMANDE = 20000  # caractères, borne pour la demande soumise au modèle
# Plafond de sortie du rédacteur. 10000 tokens ≈ 33 000 caractères en français :
# de la marge au-delà de MAX_MISSION, pour qu'une mission longue ne soit jamais
# tronquée (une troncature est traitée en erreur, cf. _appel_chat). La borne
# mission est passée de 20 000 à 30 000 le 24/09 : la proposition de Christophe
# faisait 24 671 caractères et l'application était refusée.
MAX_TOKENS_REDACTEUR = 10000

# Prompt du « rédacteur de mission » : il ne débat pas, il rédige. La mission
# existante est le cadre ; la demande de l'administrateur l'amende.
SYSTEME_REDACTEUR = (
    "Tu es le rédacteur des missions d'un forum d'agents IA. On te donne la "
    "mission actuelle et une demande de l'administrateur. Tu produis la "
    "NOUVELLE mission complète, en français, prête à être lue par les agents.\n"
    "Règles :\n"
    "- Intègre la demande DANS le cadre de la mission actuelle : conserve ce "
    "qu'elle impose (objectif, règles, contraintes, livrable, critère de "
    "succès) sauf si la demande le contredit explicitement.\n"
    "- Structure identique à la mission actuelle (mêmes sections, mêmes "
    "numérotations de règles), enrichie ou amendée selon la demande.\n"
    "- Rends la demande explicite et sans ambiguïté pour un agent qui ne "
    "connaît pas le contexte : pas de sous-entendu, pas de « [À REMPLIR] ».\n"
    "- N'invente aucun chiffre, aucune URL, aucune source : si la demande est "
    "vague sur un point chiffré, écris la contrainte en mots.\n"
    "- Réponds UNIQUEMENT par le texte de la mission. Aucun préambule, aucun "
    "commentaire, aucun bloc de code, aucune explication de tes choix.")


def charger_config_yaml(theme=NOM_PRINCIPAL):
    """Charge le config.yaml du thème (lecture seule). Lève OSError ou
    yaml.YAMLError ; FileNotFoundError si le thème est inconnu."""
    dossier = dossier_theme(theme)
    if dossier is None:
        raise FileNotFoundError(f"thème inconnu : {theme}")
    with open(dossier / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def lire_mission_active(theme=NOM_PRINCIPAL):
    """Mission actuellement dans le config.yaml du thème. Retourne (texte, erreur)."""
    try:
        config = charger_config_yaml(theme)
    except (OSError, yaml.YAMLError) as e:
        return "", f"config.yaml illisible : {e}"
    return (config.get("mission") or "").strip(), None


def lire_titre(theme=NOM_PRINCIPAL):
    """Titre de la page de débat (clé « titre » du config.yaml du thème), ou None."""
    try:
        return (charger_config_yaml(theme).get("titre") or "").strip() or None
    except (OSError, yaml.YAMLError):
        return None


def _connecteurs_redacteur(config):
    """Connecteurs du modèle rédacteur : clé optionnelle
    forum.synthese.modele_redacteur si présente, sinon le modèle de synthèse.
    (Ajout du 26/09/2026 : gpt-oss-120b/groq plafonné à 8000 TPM faisait des
    413 sur les vraies demandes — mission actuelle + demande ≈ 8-9k tokens —
    puis pollinations tronquait. Le rédacteur a besoin d'un grand contexte :
    deepseek-chat, fenêtre 64k, est le bon choix.)"""
    synthese = config.get("forum", {}).get("synthese", {}) or {}
    nom = synthese.get("modele_redacteur") or synthese.get("modele")
    entree = (config.get("modeles") or {}).get(nom) or {}
    return nom, entree.get("connecteurs") or []


def _appel_chat(config, nom_fournisseur, modele_id, messages, max_tokens):
    """Appel chat/completions compatible OpenAI, en httpx direct.

    Volontairement autonome (pas d'import de forum.py) : le maître ne doit pas
    dépendre du module worker, qui fait des sys.exit() et gère son propre état.
    """
    spec = None
    for section in ("sans_cle", "avec_cle"):
        if nom_fournisseur in config["fournisseurs"].get(section, {}):
            spec = config["fournisseurs"][section][nom_fournisseur]
            break
    if spec is None:
        raise ValueError(f"fournisseur « {nom_fournisseur} » absent de config.yaml")
    cle = (spec.get("cle_factice") if "api_key_env" not in spec
           else os.environ.get(spec["api_key_env"]))
    if "api_key_env" in spec and not cle:
        raise ValueError(f"clé {spec['api_key_env']} absente du .env")
    entetes = {"Authorization": f"Bearer {cle}"} if cle else {}
    reponse = httpx.post(spec["base_url"].rstrip("/") + "/chat/completions",
                         json={"model": modele_id, "messages": messages,
                               "temperature": 0.3, "max_tokens": max_tokens},
                         headers=entetes, timeout=120)
    reponse.raise_for_status()
    choix = reponse.json()["choices"][0]
    contenu = choix["message"].get("content") or ""
    if not contenu.strip():
        raise ValueError("réponse vide")
    if choix.get("finish_reason") == "length":
        # Mieux vaut une erreur visible qu'une mission tronquée appliquée sans
        # que personne ne s'en aperçoive.
        raise ValueError("réponse tronquée (limite de tokens atteinte)")
    return contenu.strip()


def _nettoyer_proposition(texte):
    """Retire les scories fréquentes des modèles : bloc de code englobant,
    balises recopiées, ligne d'étiquette en tête."""
    texte = texte.strip()
    if texte.startswith("```"):  # bloc de code englobant
        lignes = texte.split("\n")
        lignes = lignes[1:]
        if lignes and lignes[-1].strip().startswith("```"):
            lignes = lignes[:-1]
        texte = "\n".join(lignes).strip()
    for balise in ("<mission_actuelle>", "</mission_actuelle>",
                   "<nouvelle_mission>", "</nouvelle_mission>",
                   "<mission>", "</mission>"):
        texte = texte.replace(balise, "")
    premiere, _, reste = texte.partition("\n")
    etiquette = premiere.strip().rstrip(":").strip().upper()
    if etiquette in ("MISSION", "MISSION ACTUELLE", "NOUVELLE MISSION",
                     "MISSION DU FORUM", "NOUVELLE MISSION DU FORUM"):
        texte = reste
    return texte.strip()


def reformuler_mission(demande, theme=NOM_PRINCIPAL):
    """Fait rédiger la nouvelle mission (mission actuelle + demande) par le
    modèle rédacteur. Retourne (texte, fournisseur, erreur)."""
    try:
        config = charger_config_yaml(theme)
    except (OSError, yaml.YAMLError) as e:
        return None, None, f"config.yaml illisible : {e}"
    mission = (config.get("mission") or "").strip()
    nom_modele, connecteurs = _connecteurs_redacteur(config)
    if not connecteurs:
        return None, None, ("aucun connecteur pour le modèle rédacteur "
                            f"« {nom_modele} » dans config.yaml")
    # Balises XML plutôt que des étiquettes en majuscules : le modèle recopiait
    # l'étiquette « MISSION ACTUELLE : » en tête de sa réponse (constaté sur
    # groq/gpt-oss-120b le 22/09/2026).
    messages = [
        {"role": "system", "content": SYSTEME_REDACTEUR},
        {"role": "user", "content":
         "<mission_actuelle>\n" + (mission or "(aucune)") +
         "\n</mission_actuelle>\n\n<demande>\n" + demande + "\n</demande>\n\n"
         "Rédige la nouvelle mission complète, en commençant directement par "
         "son premier mot (pas de titre « nouvelle mission », pas de balise)."}]
    erreurs = []
    for connecteur in connecteurs:
        fournisseur = connecteur.get("fournisseur")
        try:
            texte = _appel_chat(config, fournisseur, connecteur.get("modele_id"),
                                messages, max_tokens=MAX_TOKENS_REDACTEUR)
            return _nettoyer_proposition(texte), fournisseur, None
        except Exception as e:  # noqa: BLE001 — on bascule sur le suivant
            erreurs.append(f"{fournisseur} : {type(e).__name__} {e}")
    return None, None, " ; ".join(erreurs)


SYSTEME_TITREUR = (
    "Tu titres la page web d'un forum d'agents IA. On te donne sa mission. "
    "Tu réponds UNIQUEMENT par un titre de 3 à 7 mots, en français, qui dit de "
    "quoi traite la mission. Pas de guillemets, pas de ponctuation finale, pas "
    "de préfixe « Titre : », aucun commentaire. N'invente ni chiffre ni nom "
    "propre absent de la mission.")


def deduire_titre(mission, theme=NOM_PRINCIPAL):
    """Titre court déduit de la mission par le modèle. Retourne (titre, erreur).
    Un échec n'est jamais bloquant : la page retombe sur un libellé neutre."""
    try:
        config = charger_config_yaml(theme)
    except (OSError, yaml.YAMLError) as e:
        return None, f"config.yaml illisible : {e}"
    _, connecteurs = _connecteurs_redacteur(config)
    messages = [{"role": "system", "content": SYSTEME_TITREUR},
                {"role": "user", "content":
                 "<mission>\n" + mission[:6000] + "\n</mission>\n\nTitre :"}]
    erreurs = []
    for connecteur in connecteurs:
        fournisseur = connecteur.get("fournisseur")
        try:
            # 400 tokens et non ~60 : gpt-oss-120b est un modèle à raisonnement,
            # une limite basse est entièrement consommée par le raisonnement
            # interne et « content » ressort VIDE (constaté le 24/09/2026).
            brut = _appel_chat(config, fournisseur, connecteur.get("modele_id"),
                               messages, max_tokens=400)
            titre = brut.strip().strip('"').strip("«»").strip()
            titre = titre.split("\n")[0].strip().rstrip(".").strip()
            for prefixe in ("Titre :", "Titre:", "TITRE :", "TITRE:"):
                if titre.startswith(prefixe):
                    titre = titre[len(prefixe):].strip()
            if not titre:
                raise ValueError("titre vide après nettoyage")
            return titre[:120], None
        except Exception as e:  # noqa: BLE001 — on bascule sur le suivant
            erreurs.append(f"{fournisseur} : {type(e).__name__} {e}")
    return None, " ; ".join(erreurs)


def mettre_a_jour_titre(titre, theme=NOM_PRINCIPAL):
    """Écrit la clé « titre » du config.yaml du thème (créée si absente, juste
    avant « mission: »). Retourne un message d'erreur ou None."""
    dossier = dossier_theme(theme)
    if dossier is None:
        return f"thème inconnu : {theme}"
    chemin = dossier / "config.yaml"
    try:
        with open(chemin, encoding="utf-8") as f:
            lignes = f.read().split("\n")
    except OSError as e:
        return f"impossible de lire config.yaml : {e}"
    valeur = json.dumps(titre, ensure_ascii=False)  # guillemets + échappement
    ligne_titre = f"titre: {valeur}"
    for i, ligne in enumerate(lignes):
        if ligne.startswith("titre:"):
            lignes[i] = ligne_titre
            break
    else:
        for i, ligne in enumerate(lignes):
            if ligne.startswith("mission:"):
                lignes.insert(i, ligne_titre)
                lignes.insert(i + 1, "")
                break
        else:
            return "clé « mission: » introuvable — titre non écrit"
    try:
        with open(chemin, "w", encoding="utf-8") as f:
            f.write("\n".join(lignes))
    except OSError as e:
        return f"impossible d'écrire config.yaml : {e}"
    return None


def mettre_a_jour_mission(texte, theme=NOM_PRINCIPAL):
    """Insère `texte` comme clé « mission » du config.yaml du thème (bloc
    littéral |), sans toucher au reste du fichier. Retourne un message
    d'erreur ou None."""
    dossier = dossier_theme(theme)
    if dossier is None:
        return f"thème inconnu : {theme}"
    chemin = dossier / "config.yaml"
    try:
        with open(chemin, encoding="utf-8") as f:
            lignes = f.read().split("\n")
    except OSError as e:
        return f"impossible de lire config.yaml : {e}"
    debut = None
    for i, ligne in enumerate(lignes):
        if ligne.startswith("mission:"):
            debut = i
            break
    if debut is None:
        return "clé « mission: » introuvable dans config.yaml"
    fin = len(lignes)  # le bloc va jusqu'à la clé racine suivante
    for i in range(debut + 1, len(lignes)):
        if lignes[i] and not lignes[i][0].isspace():
            fin = i
            break
    texte = texte.replace("\t", "    ")  # YAML interdit les tabulations
    bloc = ["mission: |"] + [("    " + l) if l else "" for l in texte.splitlines()]
    nouveau = lignes[:debut] + bloc + lignes[fin:]
    try:
        with open(chemin, "w", encoding="utf-8") as f:
            f.write("\n".join(nouveau))
    except OSError as e:
        return f"impossible d'écrire config.yaml : {e}"
    return None


# ------------------------------------------------------------- session worker

def lancer_session(tours, ip, theme=NOM_PRINCIPAL):
    """Lance forum.py --headless dans le dossier du thème. Retourne
    (ok, message, session_id). Une session par thème à la fois ; les thèmes
    différents tournent en parallèle."""
    global SESSIONS
    dossier = dossier_theme(theme)
    if dossier is None:
        return False, f"thème inconnu : {theme}", None
    chemin_verrou = dossier / ".session.lock"
    python_worker = str(dossier / ".venv" / "bin" / "python")
    if not Path(python_worker).exists():
        python_worker = PYTHON_WORKER
    with ETAT:
        if SESSIONS.get(theme) is not None:
            return False, f"une session est déjà en cours sur le thème {theme}", None
        lock = lire_verrou(theme)
        if lock and lock.get("pid") and pid_vivant(lock["pid"]):
            return False, (f"verrou actif : session {lock.get('session_id', '?')} "
                           f"(pid {lock['pid']})"), None
        if lock:  # verrou orphelin : purge
            chemin_verrou.unlink(missing_ok=True)
        session_id = time.strftime("%Y%m%d-%H%M%S")
        try:
            fd = os.open(chemin_verrou, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        except FileExistsError:
            return False, "verrou posé par un processus concurrent — réessayez", None
        (dossier / "logs").mkdir(exist_ok=True)  # un thème neuf n'a pas encore de logs/
        console = open(dossier / "logs" / f"console_{session_id}.log", "wb")
        try:
            processus = subprocess.Popen(
                [python_worker, "-u", str(dossier / "forum.py"),
                 "--tours", str(tours), "--headless"],
                cwd=str(dossier),
                env={**os.environ, "FORUM_SESSION_ID": session_id},
                stdout=console, stderr=subprocess.STDOUT,
                start_new_session=True)
        except OSError as e:
            os.close(fd)
            console.close()
            chemin_verrou.unlink(missing_ok=True)
            return False, f"impossible de lancer le worker : {e}", None
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"pid": processus.pid, "session_id": session_id,
                       "tours": tours,
                       "demarrage": datetime.datetime.now(
                           datetime.timezone.utc).isoformat()}, f)
        SESSIONS[theme] = {"pid": processus.pid, "session_id": session_id,
                           "tours": tours, "demarrage": time.time(),
                           "processus": processus, "ip": ip}
    threading.Thread(target=surveiller_session, args=(theme, session_id),
                     daemon=True).start()
    threading.Thread(target=suivre_evenements, args=(theme, session_id),
                     daemon=True).start()
    journaliser_admin("start", ip, {"tours": tours, "session_id": session_id},
                      theme=theme)
    return True, "", session_id


def surveiller_session(theme, session_id):
    """Attend la fin naturelle du worker : libère le verrou et journalise."""
    global SESSIONS
    with ETAT:
        session = SESSIONS.get(theme)
        if session is None or session["session_id"] != session_id:
            return
        proc = session["processus"]
    code = proc.wait()
    with ETAT:
        if SESSIONS.get(theme) is not None and \
                SESSIONS[theme]["session_id"] == session_id:
            del SESSIONS[theme]
        (dossier_theme(theme) / ".session.lock").unlink(missing_ok=True)
    journaliser_admin("session_terminee", "-",
                      {"session_id": session_id, "code_sortie": code},
                      theme=theme)


def suivre_evenements(theme, session_id):
    """Relit le fichier d'événements du worker et le diffuse dans le bus DU
    THÈME (les flux SSE de deux thèmes ne se mélangent pas)."""
    chemin = dossier_theme(theme) / "logs" / f"evenements_{session_id}.jsonl"
    bus = bus_theme(theme)
    position = 0
    while True:
        try:
            with open(chemin, encoding="utf-8") as f:
                f.seek(position)
                for ligne in f:
                    ligne = ligne.strip()
                    if not ligne:
                        continue
                    try:
                        ev = json.loads(ligne)
                    except json.JSONDecodeError:
                        continue
                    bus.emettre(ev["type"], **{k: v for k, v in ev.items()
                                               if k != "type"})
                position = f.tell()
        except FileNotFoundError:
            pass
        with ETAT:
            session = SESSIONS.get(theme)
            fini = session is None or session["session_id"] != session_id
        if fini:
            return
        time.sleep(0.4)


def arreter_session(ip, action, theme=NOM_PRINCIPAL):
    """SIGTERM au worker (rapport partiel), SIGKILL après 5 s, libère le
    verrou du thème. Retourne (session_id, moyen) ou (None, None) si rien ne
    tourne sur ce thème."""
    global SESSIONS
    with ETAT:
        session = SESSIONS.get(theme)
    if session is None:
        journaliser_admin(action, ip, resultat="aucune session", theme=theme)
        return None, None
    proc = session["processus"]
    moyen = "sigterm"
    if proc.poll() is None:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
            moyen = "sigkill"
    with ETAT:
        if SESSIONS.get(theme) is not None and \
                SESSIONS[theme]["session_id"] == session["session_id"]:
            del SESSIONS[theme]
        (dossier_theme(theme) / ".session.lock").unlink(missing_ok=True)
    journaliser_admin(action, ip,
                      {"session_id": session["session_id"], "moyen": moyen},
                      theme=theme)
    return session["session_id"], moyen


def arreter_toutes_sessions(ip, action):
    """Arrête les sessions de TOUS les thèmes (fermeture de l'accès web)."""
    for theme in list(SESSIONS):
        arreter_session(ip, action, theme)


def _arret_serveur():
    """Arrêt du serveur HTTP, appelé depuis un thread de handler."""
    time.sleep(0.5)
    SERVEUR.shutdown()


# --------------------------------------------------------- cookies et sécurité

def valeur_cookie():
    """La VALEUR du cookie (expiration + signature HMAC) — sert aussi de
    jeton CSRF : un site tiers ne peut pas la lire."""
    exp = int(time.time()) + DUREE_COOKIE_S
    payload = str(exp).encode("ascii")
    sig = hmac.new(TOKEN.encode("utf-8"), payload, hashlib.sha256).hexdigest()
    return f"exp={exp}.sig={sig}"


def entete_cookie():
    # Path=/ : le même cookie couvre la page de débat (protégée depuis le
    # 24/09/2026) et /admin. Avec Path=/admin, le navigateur ne l'envoyait pas
    # sur / ni sur /events.
    return (f"{NOM_COOKIE}={valeur_cookie()}; HttpOnly; SameSite=Lax; "
            f"Path=/")


def cookie_valide(valeur):
    try:
        partie_exp, partie_sig = valeur.split(".")
        exp = int(partie_exp.split("=")[1])
        sig = partie_sig.split("=")[1]
        attendu = hmac.new(TOKEN.encode("utf-8"),
                           str(exp).encode("ascii"),
                           hashlib.sha256).hexdigest()
        return hmac.compare_digest(sig, attendu) and time.time() < exp
    except Exception:
        return False


def trop_de_tentatives(ip):
    maintenant = time.time()
    tentatives = [t for t in TENTATIVES_LOGIN.get(ip, [])
                  if maintenant - t < FENETRE_TENTATIVES_S]
    TENTATIVES_LOGIN[ip] = tentatives
    return len(tentatives) >= MAX_TENTATIVES_LOGIN


def enregistrer_tentative(ip):
    TENTATIVES_LOGIN.setdefault(ip, []).append(time.time())


# --------------------------------------------------------------------- pages

PAGE_LOGIN = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>__TITRE__</title>
<style>
  body { font-family: system-ui, sans-serif; background: #10151f; color: #e8e8e8;
         max-width: 480px; margin: 60px auto; padding: 0 16px; }
  h1 { font-size: 20px; }
  label { display: block; margin: 12px 0 16px; font-size: 14px; color: #9aa3b5; }
  input { width: 100%; padding: 8px 10px; font-size: 15px; background: #1b2333;
          color: #e8e8e8; border: 1px solid #3a4c7d; border-radius: 6px; box-sizing: border-box; }
  button { background: #00adb5; color: #10151f; border: 0; padding: 10px 18px;
           border-radius: 6px; font-size: 15px; cursor: pointer; }
  .message { background: #4a1b1b; color: #ff9b9b; padding: 8px 12px;
             border-radius: 6px; font-size: 14px; margin-bottom: 16px; }
</style>
</head>
<body>
<h1>__TITRE__</h1>
__MESSAGE__
<form method="POST" action="__ACTION__">
  <label>Token d'accès
    <input type="password" name="token" autofocus>
  </label>
  <button type="submit">Se connecter</button>
</form>
</body>
</html>
"""

PAGE_RAPIDE = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Retour enregistré — forum</title>
<style>
  body { font-family: system-ui, sans-serif; background: #10151f; color: #e8e8e8;
         max-width: 560px; margin: 40px auto; padding: 0 16px; }
  h1 { font-size: 18px; color: #8be28b; }
  p { color: #9aa3b5; font-size: 14px; line-height: 1.5; }
  a { color: #00adb5; }
</style>
</head>
<body>
<h1>Retour enregistré</h1>
<p>Il sera relu au lancement de la prochaine session.</p>
<p><a href="/">← Revenir au forum</a></p>
</body>
</html>
"""

PAGE_ADMIN = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Forum — administration</title>
<style>
  body { font-family: system-ui, sans-serif; background: #10151f; color: #e8e8e8;
         max-width: 640px; margin: 40px auto; padding: 0 16px; }
  h1 { font-size: 20px; }
  #etat { background: #1b2333; border: 1px solid #3a4c7d; border-radius: 8px;
          padding: 12px 16px; margin: 16px 0; font-size: 14px; }
  #etat p { margin: 6px 0; }
  .ok { color: #8be28b; font-weight: bold; }
  .log { color: #9aa3b5; font-family: monospace; font-size: 12px; }
  .actions > div { margin: 10px 0; }
  button { background: #00adb5; color: #10151f; border: 0; padding: 8px 16px;
           border-radius: 6px; font-size: 14px; cursor: pointer; }
  button.danger { background: #e94560; color: white; }
  button.secondaire { background: #3a4c7d; color: #e8e8e8; }
  input { padding: 7px 9px; font-size: 14px; background: #1b2333; color: #e8e8e8;
          border: 1px solid #3a4c7d; border-radius: 6px; width: 80px; }
  label { font-size: 14px; color: #9aa3b5; }
  #resultat { font-family: monospace; font-size: 13px; color: #ffd369;
              margin-top: 12px; white-space: pre-wrap; }
  h2 { font-size: 16px; margin: 28px 0 8px; border-top: 1px solid #3a4c7d;
       padding-top: 20px; }
  .note { font-size: 13px; color: #9aa3b5; margin: 6px 0; }
  #mission_active { background: #1b2333; border: 1px solid #3a4c7d;
                    border-radius: 8px; padding: 12px 16px; font-size: 13px;
                    white-space: pre-wrap; max-height: 220px; overflow-y: auto;
                    line-height: 1.45; }
  textarea { width: 100%; box-sizing: border-box; padding: 8px 10px;
             font-size: 14px; background: #1b2333; color: #e8e8e8;
             border: 1px solid #3a4c7d; border-radius: 6px;
             font-family: inherit; line-height: 1.45; }
  #bloc_proposition { display: none; margin-top: 14px; }
</style>
</head>
<body>
<h1>Administration du forum</h1>
<div id="bloc-theme" style="background:#1b2333;border:1px solid #3a4c7d;border-radius:8px;padding:10px 16px;margin:16px 0">
  <label>Thème :
    <select id="theme" style="width:180px">__THEMES__</select>
  </label>
  <input type="text" id="nouveau_theme" placeholder="nouveau thème" maxlength="32" style="width:140px;margin-left:10px">
  <button class="secondaire" type="button" onclick="creerTheme()">Créer le thème</button>
  <p class="note">Une session par thème à la fois ; les thèmes différents
  tournent en parallèle. Le thème « relaiflow » est celui du pipeline de
  contenu. Changer de thème charge sa mission, son état et son historique.</p>
</div>
<div id="etat">__ETAT__</div>
<div class="actions">
  <div>
    <label>Tours (1-30) : <input type="number" id="tours" min="1" max="30" value="10"></label>
    <button onclick="action('start')">Lancer la session</button>
    <p class="note">La session utilise la mission active ci-dessous.</p>
  </div>
  <div><button onclick="action('stop')">Arrêter la session</button></div>
  <div><button class="danger" onclick="action('shutdown')">Fermer l'accès web</button></div>
</div>
<div id="resultat"></div>

<h2>Mission active</h2>
<p class="note" id="titre_actuel"></p>
<div id="mission_active">chargement…</div>

<h2>Modifier la mission</h2>
<p class="note">Décris ta demande en langage libre. Un modèle rédige la
nouvelle mission <em>en l'intégrant dans la mission actuelle</em> ci-dessus.
Tu relis, tu corriges si besoin, puis tu appliques.</p>
<textarea id="demande" rows="5" maxlength="30000"
          placeholder="Ex. : ajoute une règle imposant que chaque piste soit testable en une semaine, et recentre sur les services aux commerçants."></textarea>
<div style="margin-top:8px">
  <button onclick="preparerMission()">Préparer avec l'IA</button>
  <button class="secondaire" onclick="editerDirect()">Écrire moi-même</button>
</div>

<div id="bloc_proposition">
  <p class="note" id="origine_proposition"></p>
  <textarea id="proposition" rows="16" maxlength="30000"></textarea>
  <div style="margin-top:8px">
    <button onclick="appliquerMission()">Appliquer à config.yaml</button>
    <button class="secondaire" onclick="annulerProposition()">Annuler</button>
  </div>
</div>

<form method="POST" action="/admin/logout">
  <input type="hidden" name="csrf" value="__CSRF__">
  <button class="secondaire" type="submit">Se déconnecter</button>
</form>
<script>
const csrf = "__CSRF__";
const theme = new URLSearchParams(location.search).get("theme") || "relaiflow";
document.getElementById("theme").value = theme;
document.getElementById("theme").addEventListener("change", () => {
  location.search = "?theme=" + document.getElementById("theme").value;
});
function creerTheme() {
  const nom = document.getElementById("nouveau_theme").value.trim();
  const zone = document.getElementById("resultat");
  if (!nom) { zone.textContent = "Nom vide."; return; }
  zone.textContent = "…";
  fetch("/admin/theme/creer", { method: "POST",
    body: new URLSearchParams({ csrf: csrf, nom: nom }) })
    .then(r => r.json())
    .then(d => { zone.textContent = JSON.stringify(d);
                 if (d.ok) location.search = "?theme=" + nom; })
    .catch(err => { zone.textContent = "Erreur réseau : " + err; });
}

function duree(s) {
  if (s === null || s === undefined) return "—";
  return Math.floor(s / 60) + " min " + (s % 60) + " s";
}

function afficher(e) {
  const el = document.getElementById("etat");
  let h = "";
  if (e.session_en_cours) {
    h += '<p class="ok">Session en cours : OUI</p>';
    h += "<p>Tours : " + e.tours + " — ID : " + e.session_id +
         " — durée écoulée : " + duree(e.duree_secondes) + "</p>";
  } else {
    h += "<p>Session en cours : non</p>";
  }
  h += '<p class="log">' + (e.derniere_ligne_log || "aucune action journalisée") + "</p>";
  el.innerHTML = h;
}

async function action(nom) {
  const corps = new URLSearchParams();
  corps.set("csrf", csrf);
  corps.set("theme", theme);
  if (nom === "start") corps.set("tours", document.getElementById("tours").value);
  const zone = document.getElementById("resultat");
  zone.textContent = "…";
  try {
    const rep = await fetch("/admin/" + nom, { method: "POST", body: corps });
    let texte;
    try { texte = JSON.stringify(await rep.json()); } catch (err) {
      texte = rep.status + " " + rep.statusText;
    }
    zone.textContent = "[" + rep.status + "] " + texte;
  } catch (err) {
    zone.textContent = "Erreur réseau : " + err;
  }
  rafraichir();
}

async function rafraichir() {
  try {
    const rep = await fetch("/admin/etat?theme=" + theme);
    if (!rep.ok) return;
    afficher(await rep.json());
  } catch (err) { /* serveur en cours d'arrêt : rien à faire */ }
}

async function chargerMission() {
  const el = document.getElementById("mission_active");
  try {
    const rep = await fetch("/admin/mission?theme=" + theme);
    if (!rep.ok) { el.textContent = "mission illisible (" + rep.status + ")"; return; }
    const d = await rep.json();
    el.textContent = d.erreur ? d.erreur : (d.mission || "(aucune mission dans config.yaml)");
    document.getElementById("titre_actuel").textContent =
      "Titre de la page de débat : " + (d.titre || "(aucun — libellé neutre)");
  } catch (err) { el.textContent = "Erreur réseau : " + err; }
}

function montrerProposition(texte, origine) {
  document.getElementById("proposition").value = texte;
  document.getElementById("origine_proposition").textContent = origine;
  document.getElementById("bloc_proposition").style.display = "block";
  document.getElementById("proposition").scrollIntoView({ behavior: "smooth" });
}

function annulerProposition() {
  document.getElementById("bloc_proposition").style.display = "none";
  document.getElementById("proposition").value = "";
}

function editerDirect() {
  montrerProposition(document.getElementById("mission_active").textContent,
                     "Édition directe — aucun modèle appelé.");
}

async function preparerMission() {
  const demande = document.getElementById("demande").value.trim();
  const zone = document.getElementById("resultat");
  if (!demande) { zone.textContent = "Écris d'abord ta demande."; return; }
  zone.textContent = "Rédaction en cours (quelques secondes)…";
  const corps = new URLSearchParams();
  corps.set("csrf", csrf);
  corps.set("theme", theme);
  corps.set("demande", demande);
  try {
    const rep = await fetch("/admin/mission/preparer", { method: "POST", body: corps });
    const d = await rep.json();
    if (!rep.ok || !d.ok) {
      zone.textContent = "[" + rep.status + "] " + (d.erreur || "échec");
      return;
    }
    zone.textContent = "Proposition rédigée par " + d.fournisseur +
                       " — relis-la avant d'appliquer.";
    montrerProposition(d.proposition,
                       "Proposition du modèle (" + d.fournisseur +
                       ") — modifiable avant application.");
  } catch (err) { zone.textContent = "Erreur réseau : " + err; }
}

async function appliquerMission() {
  const mission = document.getElementById("proposition").value.trim();
  const zone = document.getElementById("resultat");
  if (!mission) { zone.textContent = "Proposition vide."; return; }
  zone.textContent = "…";
  const corps = new URLSearchParams();
  corps.set("csrf", csrf);
  corps.set("theme", theme);
  corps.set("mission", mission);
  try {
    const rep = await fetch("/admin/mission/appliquer", { method: "POST", body: corps });
    const d = await rep.json();
    zone.textContent = "[" + rep.status + "] " + JSON.stringify(d);
    if (rep.ok && d.ok && d.erreur_titre) {
      zone.textContent += "\\n(mission écrite ; titre non mis à jour : " + d.erreur_titre + ")";
    }
    if (rep.ok && d.ok) {
      annulerProposition();
      document.getElementById("demande").value = "";
      chargerMission();
    }
  } catch (err) { zone.textContent = "Erreur réseau : " + err; }
}

setInterval(rafraichir, 5000);
rafraichir();
chargerMission();
</script>
</body>
</html>
"""


def lire_retours(limite=10, theme=NOM_PRINCIPAL):
    """Derniers retours humains du thème (logs/retours.jsonl), du plus récent
    au plus ancien. Chaque entrée : date, texte, lu (bool)."""
    dossier = dossier_theme(theme)
    if dossier is None:
        return []
    try:
        with open(dossier / "logs" / "retours.jsonl", encoding="utf-8") as f:
            lignes = [json.loads(l) for l in f if l.strip()]
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    return sorted(lignes, key=lambda e: e.get("date", ""), reverse=True)[:limite]


def html_etat(etat):
    h = ""
    h += (f'<p style="color:#9aa3b5">Thème actif : '
          f'<strong style="color:#e8e8e8">{etat["theme"]}</strong></p>')
    if etat["autres_sessions"]:
        h += (f'<p style="color:#ffd369">Autres thèmes en session : '
              f'{", ".join(etat["autres_sessions"])}</p>')
    if etat["session_en_cours"]:
        h += '<p class="ok">Session en cours : OUI</p>'
        h += (f"<p>Tours : {etat['tours']} — ID : {etat['session_id']} — "
              f"durée écoulée : {int(etat['duree_secondes'] // 60)} min "
              f"{int(etat['duree_secondes'] % 60)} s</p>")
    else:
        h += "<p>Session en cours : non</p>"
    h += (f'<p class="log">{etat["derniere_ligne_log"] or "aucune action journalisée"}'
          f"</p>")
    retours = lire_retours(3, etat["theme"])
    if retours:
        h += '<p style="margin-top:10px">Retours humains récents :</p><ul style="margin:4px 0;padding-left:20px">'
        for r in retours:
            h += (f'<li style="font-size:12px;color:#9aa3b5">'
                  f'[{r.get("date","?")[5:16].replace("T"," ")}] '
                  f'{r.get("texte","")[:120]}</li>')
        h += "</ul>"
    return h


def etat_public(theme=NOM_PRINCIPAL):
    with ETAT:
        session = SESSIONS.get(theme)
        autres = sorted(t for t in SESSIONS if t != theme)
    base = {"theme": theme, "themes": themes_disponibles(),
            "autres_sessions": autres}
    if session:
        base.update({"session_en_cours": True, "tours": session["tours"],
                     "session_id": session["session_id"],
                     "duree_secondes": int(time.time() - session["demarrage"]),
                     "derniere_ligne_log": derniere_ligne_log()})
        return base
    base.update({"session_en_cours": False, "tours": None, "session_id": None,
                 "duree_secondes": None,
                 "derniere_ligne_log": derniere_ligne_log()})
    return base


# ------------------------------------------------------------------ serveur

class GestionnaireAdmin(BaseHTTPRequestHandler):
    """Routes publiques (/ et /events) + routes /admin protégées."""

    server_version = "ForumAdmin/1.0"

    # ------------------------------------------------------------ utilitaires

    def _ip(self):
        # Nginx écrase X-Forwarded-For avec $remote_addr (voir la config
        # /etc/nginx/sites-available/forum) : la valeur est fiable. En accès
        # direct (tunnel SSH → loopback), le header est absent.
        xff = self.headers.get("X-Forwarded-For")
        if xff:
            return xff.split(",")[0].strip()
        return self.client_address[0]

    def _ip_autorisee(self):
        return ip_autorisee(self._ip())

    def _refuser_ip(self):
        ip = self._ip()
        maintenant = time.time()
        if maintenant - REFUS_LOGUES.get(ip, 0) > 60:  # dédup 1/min par IP
            REFUS_LOGUES[ip] = maintenant
            journaliser_admin("acces_refuse", ip,
                              {"chemin": self.path}, "refuse")
        self._repondre_json(403, {"erreur": "accès réservé à une adresse autorisée"})

    def _cookie_courant(self):
        # Le navigateur peut envoyer PLUSIEURS cookies forum_admin : un résidu
        # périmé Path=/admin (d'avant le passage à Path=/ le 24/09) arrive en
        # premier (path le plus spécifique) et masquait le cookie valide →
        # boucle de login malgré un token correct (constaté le 25/09). On
        # renvoie la première valeur VALIDE ; à défaut la première occurrence
        # (comportement d'origine, utile pour comparer le CSRF).
        entete = self.headers.get("Cookie") or ""
        premiere = None
        for morceau in entete.split(";"):
            if "=" in morceau and morceau.split("=", 1)[0].strip() == NOM_COOKIE:
                valeur = morceau.split("=", 1)[1].strip()
                if premiere is None:
                    premiere = valeur
                if cookie_valide(valeur):
                    return valeur
        return premiere

    def _authentifier(self):
        """Cookie valide → prépare le renouvellement glissant (en-tête
        Set-Cookie + jeton CSRF à jour) et renvoie True."""
        valeur = self._cookie_courant()
        if valeur and TOKEN and cookie_valide(valeur):
            self.cookie_a_renouveler = entete_cookie()
            self.csrf_token = valeur_cookie()
            return True
        return False

    def _envoyer_entetes_cookie(self):
        if getattr(self, "cookie_a_renouveler", None):
            self.send_header("Set-Cookie", self.cookie_a_renouveler)

    def _theme(self):
        """Thème demandé : paramètre ?theme= (GET et POST /retour) ; pour les
        routes admin, le champ de formulaire « theme » est lu par l'appelant.
        Défaut : le thème principal."""
        brut = parse_qs(urlparse(self.path).query)
        return (brut.get("theme") or [""])[0] or NOM_PRINCIPAL

    def _lire_formulaire(self):
        try:
            longueur = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            longueur = 0
        brut = self.rfile.read(longueur) if longueur else b""
        return parse_qs(brut.decode("utf-8", errors="replace"))

    def _repondre_json(self, code, donnees):
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self._envoyer_entetes_cookie()
        corps = json.dumps(donnees, ensure_ascii=False).encode("utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def _servir_html_brut(self, html):
        data = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _repondre_404(self):
        self.send_response(404)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self._envoyer_entetes_cookie()
        corps = b"Not Found"
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    # ---------------------------------------------------------- routes GET

    def do_GET(self):  # noqa: N802 (nom imposé par http.server)
        demande = urlparse(self.path)
        chemin = demande.path
        params = parse_qs(demande.query)
        theme = self._theme()
        if chemin == "/dossier":
            return self._traiter_dossier()
        if chemin in ("/", "/index.html"):
            # Page de débat : protégée par le token depuis le 24/09/2026.
            # Pas de filtre d'adresse ici (contrairement à /admin) : la page
            # reste joignable depuis Internet, le token seul fait la porte.
            if not self._authentifier():
                return self._servir_page_login("", 200, action="/login",
                                               titre=lire_titre(theme) or TITRE_DEFAUT)
            # ?session=<id> : rejoue les événements de
            # logs/evenements_<id>.jsonl (session lancée en CLI, ou relecture
            # d'une session passée) au lieu du bus en mémoire.
            session = (params.get("session") or [None])[0]
            if session is not None and not session_valide(session):
                return self._repondre_json(404, {"erreur": "session inconnue"})
            corps = page_html(lire_titre(theme), theme, session,
                              sessions_du_theme(theme),
                              themes_disponibles()).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self._envoyer_entetes_cookie()
            self.send_header("Content-Length", str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)
        elif chemin == "/events":
            if not self._authentifier():
                return self._repondre_json(403, {"erreur": "authentification requise"})
            session = (params.get("session") or [None])[0]
            if session is not None and not session_valide(session):
                return self._repondre_json(404, {"erreur": "session inconnue"})
            if session:
                self._servir_sse_fichier(theme, session)
            else:
                self._servir_sse(theme)
        elif chemin == "/rapport":
            # Rapport de session, servi tel quel (markdown brut). Même
            # protection que la page de débat : le token. Le fichier est
            # écrit en fin de session (rapport partiel si la session est
            # arrêtée) — le lien de la page n'apparaît qu'à ce moment-là.
            # ?archive=<nom> : rapport ARCHIVÉ d'une session rejouée (cf.
            # lienRapport côté JS) — sans lui, on sert toujours le dernier
            # rapport.md en date, qui ne correspond pas forcément à la
            # session consultée via ?session= sur /.
            if not self._authentifier():
                return self._repondre_json(403, {"erreur": "authentification requise"})
            dossier = dossier_theme(theme)
            if dossier is None:
                return self._repondre_json(404, {"erreur": "thème inconnu"})
            archive = (params.get("archive") or [None])[0]
            if archive is not None:
                if not ARCHIVE_VALIDE.match(archive):
                    return self._repondre_json(404, {"erreur": "rapport introuvable"})
                chemin_rapport = dossier / "rapports" / archive
            else:
                chemin_rapport = dossier / "rapport.md"
            if not chemin_rapport.exists():
                return self._repondre_json(404, {"erreur": "pas encore de rapport"})
            corps = chemin_rapport.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/markdown; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self._envoyer_entetes_cookie()
            self.send_header("Content-Length", str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)
        elif chemin == "/login":
            # Le login est une route POST ; un GET (retour arrière du
            # navigateur, signet) renvoie simplement vers la page.
            self.send_response(303)
            self.send_header("Location", "/")
            self.end_headers()
        elif chemin == "/admin":
            if not self._ip_autorisee():
                return self._refuser_ip()
            if self._authentifier():
                options = "".join(
                    f'<option value="{t}"{" selected" if t == theme else ""}>'
                    f"{t}</option>" for t in themes_disponibles())
                corps = (PAGE_ADMIN.replace("__CSRF__", self.csrf_token)
                         .replace("__THEMES__", options)
                         .replace("__ETAT__", html_etat(etat_public(theme)))
                         .encode("utf-8"))
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self._envoyer_entetes_cookie()
                self.send_header("Content-Length", str(len(corps)))
                self.end_headers()
                self.wfile.write(corps)
            else:
                self._servir_page_login("", 200)
        elif chemin == "/admin/etat":
            if not self._ip_autorisee():
                return self._refuser_ip()
            if not self._authentifier():
                return self._repondre_json(403, {"erreur": "cookie absent ou expiré"})
            self._repondre_json(200, etat_public(theme))
        elif chemin == "/admin/themes":
            if not self._ip_autorisee():
                return self._refuser_ip()
            if not self._authentifier():
                return self._repondre_json(403, {"erreur": "cookie absent ou expiré"})
            self._repondre_json(200, {"theme": theme,
                                      "themes": themes_disponibles()})
        elif chemin == "/admin/mission":
            if not self._ip_autorisee():
                return self._refuser_ip()
            if not self._authentifier():
                return self._repondre_json(403, {"erreur": "cookie absent ou expiré"})
            mission, erreur = lire_mission_active(theme)
            self._repondre_json(200, {"mission": mission, "erreur": erreur,
                                      "titre": lire_titre(theme)})
        else:
            self._repondre_404()

    def _servir_sse(self, theme=NOM_PRINCIPAL):
        bus = bus_theme(theme)
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        try:
            index, instantane = bus.abonnement()
            self._envoyer_ev(instantane)
            while True:
                ev = bus.suivant(index, timeout=15)
                if ev is None:
                    self.wfile.write(b": ping\n\n")
                    self.wfile.flush()
                    continue
                index += 1
                self._envoyer_ev(ev)
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass  # navigateur fermé : on libère la connexion

    def _servir_sse_fichier(self, theme, session_id):
        """SSE rejoué depuis logs/evenements_<session>.jsonl du thème :
        l'historique complet, puis le suivi en direct (tail) tant que le
        client reste connecté. Par connexion : le bus du thème n'est pas
        touché, la page live normale (sans ?session=) continue de refléter
        l'état réel. C'est le seul moyen de voir une session lancée en CLI
        (--headless) : ses événements ne passent pas par le bus (réservé au
        lancement via /admin/start) — constaté le 21/10/2026."""
        dossier = dossier_theme(theme)
        if dossier is None:
            return self._repondre_json(404, {"erreur": "thème inconnu"})
        if not session_valide(session_id):
            return self._repondre_json(404, {"erreur": "session inconnue"})
        chemin = dossier / "logs" / f"evenements_{session_id}.jsonl"
        if not chemin.exists():
            return self._repondre_json(404,
                                       {"erreur": f"session inconnue : {session_id}"})
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        position = 0
        try:
            while True:
                with open(chemin, encoding="utf-8") as f:
                    f.seek(position)
                    for ligne in f:
                        ligne = ligne.strip()
                        if not ligne:
                            continue
                        try:
                            ev = json.loads(ligne)
                        except json.JSONDecodeError:
                            continue
                        ev["rejouer"] = True  # affichage instantané côté page
                        self._envoyer_ev(ev)
                    position = f.tell()
                time.sleep(0.4)
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass  # navigateur fermé : on libère la connexion

    def _envoyer_ev(self, ev):
        donnees = json.dumps(ev, ensure_ascii=False)
        self.wfile.write(f"data: {donnees}\n\n".encode("utf-8"))
        self.wfile.flush()

    def _traiter_retour(self):
        """POST /retour : retour libre de l'humain. Authentifié par le même
        token que la page de débat ; pas de filtre d'adresse (la page est
        publique, le formulaire aussi). Journalisé dans le THÈME (porté par
        l'URL du formulaire), jamais lu en direct."""
        if not self._authentifier():
            return self._repondre_json(403, {"erreur": "authentification requise"})
        corps = self._lire_formulaire()
        texte = (corps.get("retour") or [""])[0].strip()
        if not texte:
            self._envoyer_entetes_cookie()
            return self._servir_page_rapide()
        theme = self._theme()
        if dossier_theme(theme) is None:
            return self._repondre_json(404, {"erreur": "thème inconnu"})
        journaliser_retour(texte, self._ip(), theme)
        return self._servir_page_rapide()

    def _servir_page_rapide(self):
        """Petite page de confirmation du retour (PAGE_RAPIDE)."""
        corps = PAGE_RAPIDE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self._envoyer_entetes_cookie()
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def _servir_page_login(self, message, code, action="/admin/login",
                           titre="Administration du forum"):
        message_html = ""
        if message:
            message_html = ('<div class="message">' + message + "</div>")
        corps = (PAGE_LOGIN.replace("__MESSAGE__", message_html)
                 .replace("__ACTION__", action)
                 .replace("__TITRE__", titre).encode("utf-8"))
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    # --------------------------------------------------------- routes POST

    def do_POST(self):  # noqa: N802 (nom imposé par http.server)
        chemin = urlparse(self.path).path
        if chemin == "/dossier":
            return self._traiter_dossier()
        if chemin == "/login":  # porte publique de la page de débat
            return self._traiter_login(public=True)
        if chemin == "/retour":  # retour libre de la page de débat (même porte : le token)
            return self._traiter_retour()
        if chemin == "/stop-serie":
            return self._traiter_stop_serie()
        if chemin == "/admin/login":
            return self._traiter_login()
        if not chemin.startswith("/admin"):
            return self._repondre_404()
        if not self._ip_autorisee():
            return self._refuser_ip()
        if not TOKEN:
            return self._repondre_json(503, {"erreur": "ADMIN_TOKEN non configuré"})
        if not self._authentifier():
            return self._repondre_json(403, {"erreur": "cookie absent ou expiré"})
        corps = self._lire_formulaire()
        csrf = (corps.get("csrf") or [""])[0]
        # Le jeton CSRF est une valeur signée par le serveur (non lisible par un
        # site tiers). On le valide par sa SIGNATURE, pas par égalité stricte
        # avec le cookie courant : le renouvellement glissant réécrit le cookie
        # à chaque requête (l'expiration change chaque seconde), alors que le
        # jeton reste figé dans la page — l'égalité stricte cassait tous les
        # boutons quelques secondes après le chargement (constaté 22/09/2026).
        if not (hmac.compare_digest(csrf, self._cookie_courant() or "")
                or cookie_valide(csrf)):
            journaliser_admin("csrf_invalide", self._ip(),
                              {"route": chemin}, "refuse")
            return self._repondre_json(403, {"erreur": "jeton CSRF invalide"})
        theme = (corps.get("theme") or [""])[0] or NOM_PRINCIPAL
        if chemin == "/admin/start":
            self._traiter_start(corps, theme)
        elif chemin == "/admin/theme/creer":
            self._traiter_theme_creer(corps)
        elif chemin == "/admin/mission/preparer":
            self._traiter_mission_preparer(corps, theme)
        elif chemin == "/admin/mission/appliquer":
            self._traiter_mission_appliquer(corps, theme)
        elif chemin == "/admin/stop":
            self._traiter_stop(corps, theme)
        elif chemin == "/admin/shutdown":
            self._traiter_shutdown()
        elif chemin == "/admin/logout":
            self._traiter_logout()
        else:
            self._repondre_404()

    def _traiter_dossier(self):
        """GET /dossier?type=preuves|banalise (23/11/2026) : les deux
        dossiers vivants de l'étape, accessibles depuis la page de débat.
        Même porte d'authentification que la page (token)."""
        # 23/11/2026 : /dossier est PUBLIC (synthèse de recherche, aucun
        # secret) — la porte d'auth par cookie rendait le diagnostic
        # impossible et cassait l'accès (cache + spinner). Décision assumée.
        q = urlparse(self.path).query
        if "synthese" in q:
            type_doc = "synthese-technique"
        elif "banalise" in q:
            type_doc = "synthese-banalisee"
        elif "fichier" in q:
            type_doc = "fichier"
        else:
            type_doc = "preuves"
        # 25/11/2026 (signalé par Christophe) : le thème était CODÉ EN DUR
        # (« labo-autonome ») — la route doit suivre ?theme= (avec repli sur
        # le thème principal), comme la page de débat.
        theme_demande = (parse_qs(q).get("theme") or [""])[0].strip()
        nom_theme = theme_demande or "labo-autonome"
        try:
            labo = dossier_theme(nom_theme)
        except Exception:  # noqa: BLE001
            labo = None
        if labo is None:
            return self._repondre_json(404, {"erreur": "theme introuvable"})
        if type_doc == "fichier":
            # 07/12/2026 (demande Christophe) : servir un fichier nommé de
            # pieces-labo/ (ex. labo-assemblages.html) — nom STRICTEMENT
            # validé (lettres, chiffres, . _ -), jamais de chemin.
            nom_fichier = (parse_qs(q).get("nom") or [""])[0].strip()
            if not re.fullmatch(r"[A-Za-z0-9._-]+", nom_fichier):
                return self._repondre_json(400, {"erreur": "nom invalide"})
            chemin = labo / "pieces-labo" / nom_fichier
            if not chemin.is_file():
                return self._repondre_json(404, {"erreur": "fichier absent"})
            brut = chemin.read_bytes()
            ctype = {"html": "text/html; charset=utf-8",
                     "svg": "image/svg+xml; charset=utf-8"}.get(
                chemin.suffix[1:], "text/plain; charset=utf-8")
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(brut)))
            self._envoyer_entetes_cookie()
            self.end_headers()
            self.wfile.write(brut)
            return
        nom = {"synthese-technique": "SYNTHESE-TECHNIQUE.md",
               "synthese-banalisee": "SYNTHESE-BANALISEE.md",
               "preuves": "DOSSIER-PREUVES.md"}[type_doc]
        chemin = labo / "pieces-labo" / nom
        if not chemin.is_file():
            return self._repondre_json(404, {"erreur": "dossier absent"})
        texte = chemin.read_text(encoding="utf-8", errors="replace")
        # Horodatage (25/11/2026, demande Christophe) : le mtime du fichier
        # tenu par le labo — preuve que la page sert le document vivant.
        try:
            import datetime as _dt
            horo = _dt.datetime.fromtimestamp(
                chemin.stat().st_mtime).strftime("%d/%m/%Y %H:%M:%S")
        except OSError:
            horo = "?"
        texte = (f"*Dernière mise à jour : {horo} (fichier vivant du thème "
                 f"« {nom_theme} », tenu par le labo).*\n\n" + texte)
        titre = {"synthese-technique": "Synthèse technique (tenue par le labo)",
                 "synthese-banalisee": "Synthèse banalisée (tenue par le labo)",
                 "preuves": "Dossier de preuves (annexe)"}[type_doc]
        import live_server  # import LOCAL : admin.py ne l'importe pas au
        # niveau module (NameError vécu le 23/11 — 502 côté nginx).
        html = live_server.page_dossier(f"{titre} — forum", texte, theme=nom_theme)
        self._envoyer_entetes_cookie()
        return self._servir_html_brut(html)

    def _traiter_stop_serie(self):
        """POST /stop-serie (23/11/2026) : bouton Stop de la page de débat.
        Même porte d'authentification que /retour (le token de la page).
        Pose serie/STOP (arrêt propre entre missions) ET envoie SIGTERM au
        forum.py en cours (arrêt immédiat — rapport partiel géré par
        forum.py). Ne touche JAMAIS admin.py ni les autres thèmes."""
        if not self._authentifier():
            return self._repondre_json(403, {"erreur": "authentification requise"})
        try:
            labo = dossier_theme("labo-autonome")
        except Exception:  # noqa: BLE001
            labo = None
        if labo is None:
            return self._repondre_json(
                404, {"erreur": "theme labo-autonome introuvable"})
        etat_fichier = labo / "serie" / "etat-serie.json"
        reponse = {"statut": "aucune serie en cours", "drapeau_stop": False}
        if etat_fichier.is_file():
            try:
                import json as _json
                etat = _json.loads(etat_fichier.read_text(encoding="utf-8"))
            except Exception:  # noqa: BLE001
                etat = {}
            if etat.get("statut") == "en_cours":
                (labo / "serie" / "STOP").write_text(
                    "arrêt demandé par l'opérateur via la page\n",
                    encoding="utf-8")
                reponse = {"statut": "stop demande", "drapeau_stop": True,
                           "mission": etat.get("mission")}
                pid = etat.get("pid_forum")
                if pid:
                    try:
                        import os as _os
                        import signal as _signal
                        _os.kill(int(pid), _signal.SIGTERM)
                        reponse["pid_termine"] = True
                    except ProcessLookupError:
                        reponse["pid_termine"] = False
                    except Exception:  # noqa: BLE001
                        reponse["pid_termine"] = "erreur"
            else:
                reponse = {"statut": etat.get("statut"), "drapeau_stop": False}
        journaliser_admin("stop_serie", self._ip(), reponse, "stop-serie")
        self._envoyer_entetes_cookie()
        return self._repondre_json(200, reponse)

    def _traiter_login(self, public=False):
        """Login commun aux deux portes. `public=True` = login de la page de
        débat : joignable depuis Internet (pas de filtre d'adresse) et retour
        vers /. Sinon login d'administration : filtre d'adresse, retour /admin.
        Le même token ouvre les deux — voir README § Page de débat protégée."""
        ip = self._ip()
        action = "/login" if public else "/admin/login"
        titre = "Forum multi-agents" if public else "Administration du forum"
        if not public and not self._ip_autorisee():
            return self._refuser_ip()
        if not TOKEN:
            return self._servir_page_login(
                "ADMIN_TOKEN n'est pas configuré dans le .env — accès désactivé.",
                503, action=action, titre=titre)
        if trop_de_tentatives(ip):
            journaliser_admin("login_refuse", ip,
                              {"raison": "trop de tentatives", "public": public},
                              "refuse")
            return self._servir_page_login(
                "Trop de tentatives — réessayez dans une minute.", 429,
                action=action, titre=titre)
        corps = self._lire_formulaire()
        fourni = (corps.get("token") or [""])[0]
        if hmac.compare_digest(fourni.encode("utf-8"), TOKEN.encode("utf-8")):
            TENTATIVES_LOGIN.pop(ip, None)
            journaliser_admin("login_ok", ip, {"public": public})
            self.send_response(303)
            self.send_header("Set-Cookie", entete_cookie())
            self.send_header("Location", "/" if public else "/admin")
            self.end_headers()
        else:
            enregistrer_tentative(ip)
            journaliser_admin("login_echoue", ip, {"public": public}, "refuse")
            self._servir_page_login("Token incorrect.", 401,
                                    action=action, titre=titre)

    def _traiter_start(self, corps, theme):
        ip = self._ip()
        brut = (corps.get("tours") or ["10"])[0]
        try:
            tours = int(brut)
        except ValueError:
            tours = 10
        if not 1 <= tours <= 30:
            journaliser_admin("start", ip, {"tours": brut}, "refuse", theme=theme)
            return self._repondre_json(400, {"erreur": "tours doit être entre 1 et 30"})
        ok, message, session_id = lancer_session(tours, ip, theme)
        if ok:
            return self._repondre_json(202, {"ok": True, "theme": theme,
                                             "session_id": session_id,
                                             "tours": tours,
                                             "mission": "celle de config.yaml"})
        return self._repondre_json(409, {"ok": False, "erreur": message})

    def _traiter_theme_creer(self, corps):
        ip = self._ip()
        nom = (corps.get("nom") or [""])[0].strip()
        ok, message = creer_theme(nom)
        journaliser_admin("theme_creer", ip, {"nom": nom},
                          "ok" if ok else "refuse")
        if ok:
            return self._repondre_json(200, {"ok": True, "theme": nom,
                                             "message": message or
                                             "thème créé (config et .env copiés "
                                             "du thème principal)"})
        return self._repondre_json(400, {"ok": False, "erreur": message})

    def _traiter_mission_preparer(self, corps, theme):
        """Fait rédiger la nouvelle mission par le modèle. N'écrit rien :
        la proposition revient à l'administrateur, qui la relit puis applique."""
        ip = self._ip()
        demande = (corps.get("demande") or [""])[0].strip()
        if not demande:
            return self._repondre_json(400, {"erreur": "demande vide"})
        if len(demande) > MAX_DEMANDE:
            journaliser_admin("mission_preparer", ip,
                              {"demande": "trop longue"}, "refuse", theme=theme)
            return self._repondre_json(400, {"erreur": f"demande trop longue "
                                             f"(max {MAX_DEMANDE} caractères)"})
        debut = time.time()
        texte, fournisseur, erreur = reformuler_mission(demande, theme)
        if erreur:
            journaliser_admin("mission_preparer", ip,
                              {"taille_demande": len(demande), "erreur": erreur},
                              "refuse", theme=theme)
            return self._repondre_json(502, {"ok": False, "erreur": erreur})
        journaliser_admin("mission_preparer", ip,
                          {"taille_demande": len(demande), "fournisseur": fournisseur,
                           "taille_proposition": len(texte),
                           "duree_s": round(time.time() - debut, 1)}, theme=theme)
        return self._repondre_json(200, {"ok": True, "proposition": texte,
                                         "fournisseur": fournisseur})

    def _traiter_mission_appliquer(self, corps, theme):
        """Écrit la mission validée dans le config.yaml du thème (seul chemin
        d'écriture)."""
        ip = self._ip()
        mission = (corps.get("mission") or [""])[0].strip()
        if not mission:
            return self._repondre_json(400, {"erreur": "mission vide"})
        if len(mission) > MAX_MISSION:
            journaliser_admin("mission_appliquer", ip,
                              {"mission": "trop longue"}, "refuse", theme=theme)
            return self._repondre_json(400, {"erreur": f"mission trop longue "
                                             f"(max {MAX_MISSION} caractères)"})
        if SESSIONS.get(theme) is not None:
            journaliser_admin("mission_appliquer", ip,
                              {"raison": "session en cours"}, "refuse",
                              theme=theme)
            return self._repondre_json(409, {"ok": False, "erreur":
                                             "une session tourne sur ce thème — "
                                             "la mission serait modifiée en "
                                             "pleine séance"})
        erreur = mettre_a_jour_mission(mission, theme)
        if erreur:
            journaliser_admin("mission_appliquer", ip, {"erreur": erreur},
                              "refuse", theme=theme)
            return self._repondre_json(500, {"ok": False, "erreur": erreur})
        # Titre de la page déduit de la nouvelle mission. Volontairement
        # non bloquant : la mission est déjà écrite, un titre absent ne fait
        # retomber la page que sur son libellé neutre.
        titre, erreur_titre = deduire_titre(mission, theme)
        if titre:
            erreur_titre = mettre_a_jour_titre(titre, theme)
        journaliser_admin("mission_appliquer", ip,
                          {"taille": len(mission), "titre": titre,
                           "erreur_titre": erreur_titre}, theme=theme)
        return self._repondre_json(200, {"ok": True,
                                         "message": "mission écrite dans config.yaml",
                                         "titre": titre,
                                         "erreur_titre": erreur_titre})

    def _traiter_stop(self, corps, theme):
        ip = self._ip()
        session_id, moyen = arreter_session(ip, "stop", theme)
        if session_id is None:
            return self._repondre_json(409, {"ok": False, "erreur":
                                             "aucune session en cours sur ce thème"})
        return self._repondre_json(200, {"ok": True, "theme": theme,
                                         "session_id": session_id,
                                         "moyen": moyen})

    def _traiter_shutdown(self):
        ip = self._ip()
        arreter_toutes_sessions(ip, "shutdown")
        journaliser_admin("shutdown", ip)
        threading.Thread(target=_arret_serveur, daemon=True).start()
        return self._repondre_json(200, {"ok": True,
                                         "message": "serveur en cours d'arrêt — "
                                                    "redémarrage manuel via SSH requis"})

    def _traiter_logout(self):
        journaliser_admin("logout", self._ip())
        self.send_response(303)
        self.send_header("Set-Cookie",
                         f"{NOM_COOKIE}=; Max-Age=0; Path=/")
        # Purge aussi le résidu Path=/admin posé avant le 24/09.
        self.send_header("Set-Cookie",
                         f"{NOM_COOKIE}=; Max-Age=0; Path=/admin")
        self.send_header("Location", "/admin")
        self.end_headers()

    def log_message(self, *args):  # silence : pas de log par requête
        pass


def main():
    global SERVEUR
    if not TOKEN:
        print("ATTENTION : ADMIN_TOKEN absent du .env — /admin désactivé "
              "(les routes admin répondent 503).")
    purger_verrou_au_demarrage()
    SERVEUR = ThreadingHTTPServer((HOTE, PORT), GestionnaireAdmin)
    print(f"[admin] Serveur en écoute sur http://{HOTE}:{PORT} "
          f"(page publique /, administration /admin)")
    try:
        SERVEUR.serve_forever()
    except KeyboardInterrupt:
        pass
    print("[admin] Serveur arrêté.")


if __name__ == "__main__":
    main()
