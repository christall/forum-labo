#!/usr/bin/env python3
"""Superviseur événementiel du labo — Fable 5.2 (clé API, appels rares).

v2 (14/12/2026, demande Christophe : « que Fable sur la VM fasse ce genre de
contrôle ») : le superviseur peut désormais AGIR — verdict RELANCER_FORMATION
= Fable écrit son propre contexte de relance, le superviseur le pose dans le
gabarit de formation puis relance la boucle de formation.

Cron (toutes les 10 min) :
  */10 * * * * cd /home/ubuntu/forum-themes/labo-autonome && \
      /home/ubuntu/forum/.venv/bin/python ops/superviseur.py >> logs/superviseur.log 2>&1

Comportement :
  1. État déterministe (zéro LLM) : processus des deux boucles, dernière
     ligne d'arrêt, dernier rapport, nombre de fiches.
  2. Appel à Fable SEULEMENT si l'état a changé depuis le dernier appel ET
     que tout est arrêté (rien ne tourne) — ou avec --force.
  3. Verdict + actions :
       RELANCER_FORMATION → gabarit formation = base + contexte Fable ;
                            lance ops/boucle-formation.py (détaché).
       ATTENDRE / ESCALADER / CLORE → rien (journal seulement).
  4. Journal : logs/supervision-journal.md ; état : logs/supervision.state.json.
"""
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys

THEME = pathlib.Path("/home/ubuntu/forum-themes/labo-autonome")
FORM = pathlib.Path("/home/ubuntu/forum-themes/formation-scientifique")
LOGS = THEME / "logs"
STATE = LOGS / "supervision.state.json"
JOURNAL = LOGS / "supervision-journal.md"
PY = "/home/ubuntu/forum/.venv/bin/python"
APPEL = "/home/ubuntu/appel_fable.py"
CONTEXTE_MD = THEME / "ops" / "SUPERVISION-CONTEXTE.md"
ENV_FORUM = pathlib.Path("/home/ubuntu/forum/.env")
GABARIT = pathlib.Path("/tmp/mission-formation-cursus.md")
GABARIT_BASE = FORM / "ops" / "mission-formation-cursus.base.md"

COOLDOWN_S = 600
MAX_APPELS_JOUR = 8


def _run(args):
    try:
        return subprocess.run(args, capture_output=True, text=True,
                              timeout=20).stdout.strip()
    except Exception:
        return ""


def _pgrep(motif):
    return _run(["pgrep", "-fc", motif]) or "0"


def _lignes(chemin, n=3000):
    try:
        return pathlib.Path(chemin).read_text(
            encoding="utf-8", errors="replace").splitlines()[-n:]
    except Exception:
        return []


def _dernier_rapport(dossier):
    try:
        fichiers = sorted(dossier.glob("rapport_*.md"),
                          key=lambda p: p.stat().st_mtime)
        return fichiers[-1] if fichiers else None
    except Exception:
        return None


def _missions_en_cours():
    """Compte les missions forum.py --mission-id en cours par thème (cwd)."""
    import os
    labo = form = 0
    for pid in _run(["pgrep", "-f", "mission-id"]).split():
        try:
            cwd = os.readlink(f"/proc/{pid}/cwd")
        except OSError:
            continue
        if "labo-autonome" in cwd:
            labo += 1
        elif "formation-scientifique" in cwd:
            form += 1
    return labo, form


def etat():

    lignes_serie = _lignes(LOGS / "serie-boucle.log")
    arrets = [l for l in lignes_serie if "ARRÊT :" in l]
    arret = arrets[-1].strip() if arrets else ""
    lignes_form = _lignes(FORM / "logs" / "boucle-formation.log")
    form_last = lignes_form[-1].strip() if lignes_form else ""
    try:
        fiches = len(json.loads(
            (THEME.parent / "patrimoine" / "index.json").read_text())["fiches"])
    except Exception:
        fiches = -1
    rap_labo = _dernier_rapport(THEME / "rapports")
    rap_form = _dernier_rapport(FORM / "rapports")
    return {
        "ench": _pgrep("enchainer_serie.py"),
        "boucle": _pgrep("boucle-formation.py"),
        "forum_form": str(_missions_en_cours()[1]),
        "arret": arret[:120],
        "n_arrets": str(len(arrets)),
        "form_last": form_last[:120],
        "rap_labo": rap_labo.name if rap_labo else "",
        "rap_form": rap_form.name if rap_form else "",
        "fiches": str(fiches),
        "mission_labo": str(_missions_en_cours()[0]),
        "mission_form": str(_missions_en_cours()[1]),
    }


def extrait_labo(rapport):
    if rapport is None:
        return "(aucun rapport)"
    t = rapport.read_text(encoding="utf-8", errors="replace")
    lignes = t.splitlines()
    p1 = [l for l in lignes if l.startswith("DECISION P1")]
    fin = [l for l in lignes if "FINAL_STATUS" in l]
    entete = " | ".join(x[:220] for x in p1[-2:] + fin[-1:])
    return (entete[:700] + "\n...\n" + t[-500:]).strip()


def extrait_form(rapport):
    """Extrait utile du dernier rapport de formation : le bloc « Prochaines
    étapes du cursus » s'il existe, sinon la fin du rapport."""
    if rapport is None:
        return "(aucun rapport)"
    t = rapport.read_text(encoding="utf-8", errors="replace")
    i = t.rfind("Prochaines étapes du cursus")
    if i >= 0:
        return t[i:i + 1800].strip()
    return t[-800:].strip()


def construire_prompt(e, rap_labo, rap_form):
    return f"""Tu es le SUPERVISEUR du laboratoire autonome (VM forum.christall.net).
Tu n'es appelé que sur ÉVÉNEMENT : sois bref et concret.

## État détecté (déterministe)
- recherche labo-autonome : processus enchainer_serie = {e['ench']} ; mission forum en cours = {e['mission_labo']} ; dernière ligne d'arrêt = « {e['arret']} » (total arrêts = {e['n_arrets']} ; ATTENTION : peut être ANTÉRIEURE à la mission en cours) ; dernier rapport = {e['rap_labo']}
- formation-scientifique : processus boucle = {e['boucle']}, forum = {e['forum_form']} ; mission en cours = {e['mission_form']} ; dernière ligne = « {e['form_last']} » ; dernier rapport = {e['rap_form']} ; fiches = {e['fiches']}

## Extrait du dernier rapport RECHERCHE
{extrait_labo(rap_labo)}

## Extrait du dernier rapport FORMATION (prochaines étapes si présentes)
{extrait_form(rap_form)}

## Ta tâche
1. L'arrêt est-il attendu (verdict, budget, stagnation du garde) ou suspect (crash, boucle morte sans motif) ?
2. Le dernier cycle est-il constructif, ou en dérive (instrumentation sans fond, re-mesurage, boucle fermée) ?
3. Que faire ? Termine EXACTEMENT par ces lignes :
VERDICT: <RELANCER_FORMATION|ATTENDRE|ESCALADER|CLORE>
RAISON: <une ou deux phrases>
CONTEXTE: <si et seulement si VERDICT = RELANCER_FORMATION : le texte (200-800 mots) qui sera injecté en tête du gabarit de la mission de formation (contexte des missions précédentes, ce qu'il faut faire/éviter) ; sinon : aucune>
"""


def relancer_formation(contexte, horodatage):
    """Pose le gabarit = base + contexte Fable, puis lance la boucle formation."""
    if not GABARIT_BASE.exists():
        GABARIT_BASE.write_text(
            GABARIT.read_text(encoding="utf-8"), encoding="utf-8")
    base = GABARIT_BASE.read_text(encoding="utf-8")
    bloc = (f"## Contexte de relance (superviseur Fable, {horodatage})\n\n"
            + contexte.strip() + "\n\n")
    pos = base.find("## MODÈLE CANONIQUE DE LA MISSION")
    if pos < 0:
        pos = len(base)
    GABARIT.write_text(base[:pos] + bloc + base[pos:], encoding="utf-8")
    log = open(FORM / "logs" / "boucle-formation.log", "a", encoding="utf-8")
    subprocess.Popen([PY, "-u", str(FORM / "ops" / "boucle-formation.py")],
                     stdout=log, stderr=subprocess.STDOUT,
                     start_new_session=True)
    return "boucle de formation relancée avec le contexte Fable"



def _cle_api():
    for ligne in ENV_FORUM.read_text().splitlines():
        if ligne.startswith("ANTHROPIC_API_KEY="):
            return ligne.split("=", 1)[1].strip().strip('"')
    return ""


def appeler_fable_cli(prompt):
    """Fable 5.2 par le CLI Claude Code + clé API, outils lecture seule
    (Read/Glob/Grep) : Fable peut lire les rapports du labo lui-même."""
    env = dict(os.environ)
    env["ANTHROPIC_API_KEY"] = _cle_api()
    return subprocess.run(
        ["claude", "-p", prompt, "--model", "claude-fable-5-2",
         "--allowedTools", "Read", "Glob", "Grep"],
        capture_output=True, text=True, env=env, timeout=900, cwd="/tmp")


def main():
    force = "--force" in sys.argv
    LOGS.mkdir(parents=True, exist_ok=True)
    state = {}
    if STATE.exists():
        try:
            state = json.loads(STATE.read_text(encoding="utf-8"))
        except Exception:
            state = {}
    e = etat()
    fp = json.dumps(e, sort_keys=True)
    maintenant = datetime.datetime.now(datetime.timezone.utc)
    jour = maintenant.strftime("%Y-%m-%d")

    if not force:
        if state.get("fingerprint") == fp:
            return
        if not (e["ench"] == "0" and e["boucle"] == "0" and e["forum_form"] == "0"):
            return
        if maintenant.timestamp() - float(state.get("dernier_appel", 0)) < COOLDOWN_S:
            return
        if state.get("jour") == jour and int(state.get("n_jour", 0)) >= MAX_APPELS_JOUR:
            print(f"[superviseur] plafond quotidien atteint ({MAX_APPELS_JOUR})")
            return

    rap_labo = _dernier_rapport(THEME / "rapports")
    rap_form = _dernier_rapport(FORM / "rapports")
    prompt = construire_prompt(e, rap_labo, rap_form)
    if CONTEXTE_MD.exists():
        prompt += ("\n\n## Document de contexte (SUPERVISION-CONTEXTE.md)\n\n"
                   + CONTEXTE_MD.read_text(encoding="utf-8")[:8000])
    prompt += ("\n\n## Accès\nTu peux LIRE les fichiers du labo avec les outils "
               "Read/Glob/Grep (lecture seule) ; chemins utiles dans le document "
               "de contexte. Lis les rapports cités avant de conclure si utile.")
    r = appeler_fable_cli(prompt)
    if r.returncode != 0:
        print("[superviseur] échec appel Fable CLI :", r.stderr[-300:])
        return
    reponse = r.stdout.strip()
    horodatage = maintenant.strftime("%Y-%m-%d %H:%M UTC")
    m = re.search(r"^\s*VERDICT\s*:\s*([A-Z_ÉÈ]+)", reponse, re.MULTILINE)
    verdict = m.group(1).strip() if m else "(non lu)"
    action = ""
    if verdict == "RELANCER_FORMATION":
        mc = re.search(r"^\s*CONTEXTE\s*:\s*(.+)$", reponse, re.MULTILINE)
        contexte = mc.group(1).strip() if mc else ""
        if contexte and len(contexte) > 60:
            action = relancer_formation(contexte, horodatage)
        else:
            action = "contexte vide — pas de relance"
    with open(JOURNAL, "a", encoding="utf-8") as f:
        f.write(f"\n## {horodatage} — événement\n\n"
                f"État : ench={e['ench']} boucle={e['boucle']} "
                f"forum_form={e['forum_form']} fiches={e['fiches']} "
                f"arrêt=« {e['arret']} » form_last=« {e['form_last']} »\n\n"
                f"**Réponse Fable :**\n\n{reponse}\n")
        if action:
            f.write(f"\n**Action du superviseur :** {action}\n")
    state.update({"fingerprint": fp, "dernier_appel": maintenant.timestamp(),
                  "jour": jour,
                  "n_jour": (int(state.get("n_jour", 0)) + 1
                             if state.get("jour") == jour else 1)})
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1),
                     encoding="utf-8")
    print(f"[superviseur] {horodatage} : appel Fable — verdict {verdict}"
          + (f" — {action}" if action else ""))
    print(reponse[:600])


if __name__ == "__main__":
    main()
