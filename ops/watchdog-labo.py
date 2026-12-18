#!/usr/bin/env python3
"""Watchdog du laboratoire autonome (06/12/2026, demande Christophe).

Surveillance DÉTERMINISTE de la boucle labo-autonome (zéro LLM, zéro appel
API, zéro coût) : état de la chaîne (en cours / en pause / crash), derniers
gates, incidents, dérive, soupçons du labo sur le gate, budget.

Sorties (les SEULS fichiers qu'il écrit) :
- logs/etat-labo.md : état courant (réécrit à chaque passage) + journal
  d'alertes cumulé — c'est CE fichier que l'opérateur lit.
- logs/etat-labo.state.json : état machine (anti-répétition des alertes).
Lecture seule sur tout le reste : ne touche jamais à la boucle, aux
sessions ni aux fichiers du thème.

Cron utilisateur : toutes les 10 minutes :
  */10 * * * * cd /home/ubuntu/forum-themes/labo-autonome && python3 ops/watchdog-labo.py >> logs/watchdog-labo.log 2>&1

Un état critique (pause, crash, REJECTED, incident, DRIFT_MAJOR, soupçon,
budget) entre dans le journal d'alertes UNE fois par occurrence (pas de
répétition à chaque passage) ; la fonction notifier() est le point unique
où brancher plus tard une notification Telegram."""
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

THEME = Path(__file__).resolve().parent.parent  # labo-autonome
LOGS = THEME / "logs"
SERIE_LOG = LOGS / "serie-boucle.log"
RAPPORT = LOGS / "etat-labo.md"
ETAT_PREC = LOGS / "etat-labo.state.json"
MAX_ALERTES_JOURNAL = 60  # lignes du journal conservées dans le rapport


def utcnow():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def lire_lignes(chemin, n=80):
    try:
        return chemin.read_text(encoding="utf-8").splitlines()[-n:]
    except Exception:
        return []


def etat_process():
    """(boucle_vivante, mission_en_cours) — lecture seule."""
    try:
        out = subprocess.run(
            ["pgrep", "-af", "forum.py|enchainer_serie"],
            capture_output=True, text=True, timeout=10).stdout
        mission = None
        vivant = False
        for ligne in out.splitlines():
            if "bash -c" in ligne:
                continue
            vivant = True
            m = re.search(r"--mission-id\s+(\d+)\s*$", ligne)
            if m:
                mission = m.group(1)
        return vivant, mission
    except Exception:
        return False, None


def ressources_systeme():
    """17/12/2026 (demande Christophe : surveiller et signaler le manque de
    ressources) — RAM, swap, disque, charge, et les plafonds ACTUELS du bac
    à sable (lus dans le code partagé, jamais exécutés). Lecture seule."""
    try:
        mem = {}
        for ligne in Path("/proc/meminfo").read_text().splitlines():
            m = re.match(
                r"(MemTotal|MemAvailable|SwapTotal|SwapFree):\s+(\d+) kB",
                ligne)
            if m:
                mem[m.group(1)] = int(m.group(2)) * 1024
        total = mem.get("MemTotal") or 1
        dispo = mem.get("MemAvailable", 0)
        swap_total = mem.get("SwapTotal") or 0
        swap_libre = mem.get("SwapFree") or 0
        usage = shutil.disk_usage(str(THEME))
        charge1 = float(Path("/proc/loadavg").read_text().split()[0])
        timeout = memoire = None
        try:
            src = Path("/home/ubuntu/forum/sandbox_experience.py").read_text(
                encoding="utf-8")
            m = re.search(r"timeout_s: int = (\d+)", src)
            timeout = int(m.group(1)) if m else None
            m = re.search(r"memoire_mo: int = (\d+)", src)
            memoire = int(m.group(1)) if m else None
        except OSError:
            pass
        return {
            "ram_total_go": total / 1e9,
            "ram_dispo_go": dispo / 1e9,
            "ram_dispo_pct": 100.0 * dispo / total,
            "swap_utilise_pct": (100.0 * (swap_total - swap_libre)
                                 / swap_total if swap_total else 0.0),
            "disque_pct": 100.0 * usage.used / usage.total,
            "disque_libre_go": usage.free / 1e9,
            "charge1": charge1,
            "nproc": os.cpu_count() or 1,
            "timeout_s": timeout,
            "memoire_mo": memoire,
        }
    except Exception:
        return None




def analyser_log_serie(lignes):
    """Dernière mission, statut du dernier cycle, motif d'arrêt, budget."""
    derniere_mission = None
    statut_dernier = None
    arret = None
    budget = None
    crash = None
    for l in lignes:
        m = re.search(r"=== mission (\d+) \(tour (\d+), budget dépensé "
                      r"([\d.]+) / ([\d.]+)\) ===", l)
        if m:
            derniere_mission = m.group(1)
            budget = f"{m.group(3)} / {m.group(4)} USD"
        m = re.search(r"décisions (\{[^}]*\}) \| gate (\S+) \| coût "
                      r"([\d.]+)", l)
        if m:
            statut_dernier = (derniere_mission, m.group(1), m.group(2),
                              m.group(3))
        # Crash : uniquement s'il est RÉCENT (15 dernières lignes) — le log
        # série est cumulatif, un « AUCUN rapport » ancien et réparé ne
        # doit pas ressortir comme alerte (vécu au premier passage).
        m = re.search(r"mission (\d+) : AUCUN rapport \(crash \?\)", l)
        if m:
            crash = m.group(1)
        m = re.search(r"ARRÊT : (.+)$", l)
        if m:
            arret = m.group(1)
    # Bornage du crash sur la fenêtre récente du log :
    if crash:
        fenetre = "\n".join(lignes[-15:])
        m = re.search(r"mission (\d+) : AUCUN rapport \(crash \?\)",
                      fenetre)
        crash = m.group(1) if m else None
    return derniere_mission, statut_dernier, arret, budget, crash


def indicateurs_registre():
    """Compteurs du registre + dernière expérience (lecture seule) — la
    PROGRESSION MESURÉE du labo, indépendante des verdicts déclarés."""
    try:
        con = sqlite3.connect(
            f"file:{THEME / 'registre.sqlite'}?mode=ro", uri=True)
        cur = con.cursor()

        def un(req):
            try:
                return cur.execute(req).fetchone()[0]
            except Exception:
                return None

        ind = {
            "hypotheses": un("SELECT COUNT(*) FROM hypotheses"),
            "experiences": un("SELECT COUNT(*) FROM experiences"),
            "valides": un("SELECT COUNT(*) FROM experiences "
                          "WHERE validite='EXPERIMENT_VALID'"),
            "invalides": un("SELECT COUNT(*) FROM experiences "
                            "WHERE validite='EXPERIMENT_INVALID'"),
            "enseignements": un("SELECT COUNT(*) FROM enseignements"),
            "derniere_experience": un("SELECT MAX(cree_le) FROM experiences"),
        }
        con.close()
        return ind
    except Exception:
        return None


def derniers_evenements():
    """Lit le DERNIER fichier d'événements (queue du fichier, ~200 ko)."""
    fichiers = sorted(LOGS.glob("evenements_*.jsonl"))
    if not fichiers:
        return []
    dernier = fichiers[-1]
    try:
        taille = dernier.stat().st_size
        with open(dernier, "rb") as fh:
            fh.seek(max(0, taille - 200_000))
            brut = fh.read().decode("utf-8", errors="replace")
    except Exception:
        return []
    evs = []
    for ligne in brut.splitlines():
        try:
            evs.append(json.loads(ligne))
        except Exception:
            continue
    return evs


def signaux_evenements(evs):
    """gate final, incidents, dérive, soupçons, tour — depuis les événements."""
    gate = None
    incidents = []
    drifts = []
    soupcons = []
    tour = None
    for e in evs:
        t = e.get("type")
        if t == "gate_final":
            gate = (e.get("statut"),
                    "; ".join(e.get("raisons") or [])[:200])
        elif t == "incident":
            incidents.append(e.get("message") or "")
        elif t == "controle_derive" and e.get("niveau") == "DRIFT_MAJOR":
            drifts.append(e.get("horodatage") or "?")
        elif t == "soupcon_gate":
            soupcons.append(f"{e.get('agent')} — {e.get('composant')} : "
                            f"{e.get('rejeu')}")
        elif t == "tour_start":
            tour = e.get("tour")
    return gate, incidents, drifts, soupcons, tour


def etat_prototypes():
    """09/12/2026 (réorientation A/B) : état des prototypes permanents —
    LECTURE SEULE de prototypes/*/versions.json. Renvoie une liste de
    résumés (nom, référence, dernières versions)."""
    resume = []
    racine = THEME / "prototypes"
    if not racine.is_dir():
        return resume
    for dossier in sorted(racine.iterdir()):
        if not dossier.is_dir():
            continue
        chemin = dossier / "versions.json"
        if not chemin.is_file():
            continue
        try:
            donnees = json.loads(chemin.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        versions = donnees.get("versions") or []
        ref = next((v for v in versions
                    if v.get("statut") == "reference"
                    and not v.get("remplacee_par")), None)
        resume.append({
            "nom": dossier.name,
            "reference": (ref or {}).get("version"),
            "dernieres": [
                f"{v.get('version')}/{v.get('statut')}"
                for v in versions[-5:]],
            "sans_promotion": sum(
                1 for v in versions
                if v.get("statut") in ("evaluee", "qualifiee")),
        })
    return resume


def charger_etat_prec():
    try:
        return json.loads(ETAT_PREC.read_text(encoding="utf-8"))
    except Exception:
        return {"alertes": {}, "dernier_evenement": None,
                "derniere_mission": None}


def notifier(critique, message):
    """Point unique de notification — pour l'instant : journal d'alertes
    seulement. Brancher ici l'envoi Telegram (états critiques) le jour où
    l'auto-reprise sera en place."""
    return f"[{critique}] {message}"


def main():
    maintenant = utcnow()
    lignes = lire_lignes(SERIE_LOG)
    derniere_mission, statut_dernier, arret, budget, crash = \
        analyser_log_serie(lignes)
    vivant, mission_cours = etat_process()
    evs = derniers_evenements()
    gate, incidents, drifts, soupcons, tour = signaux_evenements(evs)
    dernier_evenement = None
    for e in reversed(evs):
        if e.get("horodatage"):
            dernier_evenement = e["horodatage"]
            break

    prec = charger_etat_prec()
    alertes = prec.get("alertes", {})
    nouvelles = []
    ress = ressources_systeme()

    def alerte(cle, critique, message, force=False):
        if cle not in alertes or force:
            alertes[cle] = maintenant
            nouvelles.append(notifier(critique, message))

    # — Détection des états critiques (anti-répétition par clé) —
    if arret and not vivant:
        alerte(f"pause-{maintenant[:10]}-{arret[:40]}", "PAUSE",
               f"chaîne arrêtée : {arret} (mission {derniere_mission})")
    elif not vivant and derniere_mission:
        alerte(f"mort-{maintenant[:10]}-{derniere_mission}", "PAUSE",
               f"aucun process boucle détecté (mission {derniere_mission})")
    if crash:
        alerte(f"crash-{crash}", "CRASH",
               f"mission {crash} : AUCUN rapport (crash ?) — voir "
               f"logs/console-serie-{crash}.log")
    if gate and gate[0] == "LIVRABLE_REJECTED":
        alerte(f"rejected-{derniere_mission}", "REJECTED",
               f"mission {derniere_mission} : gate LIVRABLE_REJECTED — "
               f"{gate[1] or 'raisons non détaillées'}")
    if drifts:
        alerte(f"drift-{dernier_evenement or derniere_mission}", "DERIVE",
               f"DRIFT_MAJOR relevé (mission {derniere_mission}, "
               f"{len(drifts)} occurrence(s))")
    if soupcons:
        alerte(f"soupcon-{dernier_evenement or derniere_mission}",
               "SOUPCON", f"le labo conteste le gate : {' ; '.join(soupcons[-3:])}")
    if incidents:
        alerte(f"incident-{dernier_evenement or derniere_mission}",
               "INCIDENT", f"{len(incidents)} incident(s) : "
               f"{incidents[-1][:150]}")
    # OBJECTIF ATTEINT (07/12/2026) : l'étape est terminée — point
    # opérateur requis pour la stratégie suivante (alerte dédiée).
    if any("OBJECTIF ATTEINT" in l for l in lignes[-8:]):
        alerte(f"objectif-{maintenant[:10]}", "OBJECTIF ATTEINT",
               "la chaîne s'est arrêtée sur l'objectif de l'étape — "
               "refaire le point opérateur (stratégie suivante).")
    # MÉTA-ÉVALUATION (08/12/2026) : la méta de fin d'étape est terminée —
    # le dossier contradictoire attend l'arbitrage humain.
    if any("méta terminée" in l.lower() or "méta-évaluation" in l.lower()
           and "terminée" in l.lower() for l in lignes[-10:]):
        alerte(f"meta-{maintenant[:10]}", "META TERMINEE",
               "méta-évaluation de fin d'étape terminée — dossier "
               "contradictoire prêt, arbitrage humain requis.")
    # RECHERCHE WEB EN PANNE (08/12/2026, crédit Tavily épuisé vécu) :
    # l'incident structuré du forum est capté ici en alerte dédiée.
    if any("RECHERCHE WEB EN PANNE" in i for i in incidents):
        alerte(f"tavily-{maintenant[:10]}", "RECHERCHE WEB",
               "3 échecs consécutifs déclarés par le labo — vérifier le "
               "crédit/la clé Tavily.")
    # RESSOURCES MACHINE (17/12/2026, demande Christophe) : signaler quand
    # on commence à manquer — RAM, swap, disque, charge. Anti-répétition
    # par clé datée (une alerte par jour et par type).
    if ress:
        if ress["ram_dispo_pct"] < 15:
            alerte(f"ram-{maintenant[:10]}", "RESSOURCES",
                   f"RAM disponible {ress['ram_dispo_pct']:.0f} % "
                   f"({ress['ram_dispo_go']:.1f} Go / "
                   f"{ress['ram_total_go']:.1f} Go) — sous le seuil de 15 %")
        if ress["swap_utilise_pct"] > 50:
            alerte(f"swap-{maintenant[:10]}", "RESSOURCES",
                   f"swap utilisé à {ress['swap_utilise_pct']:.0f} % — "
                   f"le système pagine, surveiller les OOM")
        if ress["disque_pct"] > 85:
            alerte(f"disque-{maintenant[:10]}", "RESSOURCES",
                   f"disque à {ress['disque_pct']:.0f} % "
                   f"({ress['disque_libre_go']:.1f} Go libres) — au-delà "
                   f"de 85 %, nettoyer ou étendre")
        if ress["charge1"] > 2 * ress["nproc"]:
            alerte(f"charge-{maintenant[:10]}", "RESSOURCES",
                   f"charge 1 min = {ress['charge1']:.1f} pour "
                   f"{ress['nproc']} vCPU — saturation CPU probable")
    # PROGRESSION : aucune expérience enregistrée depuis 24 h alors que la
    # boucle tourne = signal d'attention doux (le labo peut légitimement
    # être en phase d'analyse/désignation, mais 24 h sans mesure vaut un
    # regard opérateur). Jamais émis si la chaîne est en pause (l'alerte
    # PAUSE couvre déjà ce cas).
    registre = indicateurs_registre()
    if (registre and registre.get("derniere_experience") and vivant):
        try:
            derniere = datetime.strptime(
                registre["derniere_experience"], "%Y-%m-%d %H:%M:%S"
            ).replace(tzinfo=timezone.utc)
            if datetime.now(timezone.utc) - derniere > timedelta(hours=24):
                alerte(f"progression-{maintenant[:10]}", "PROGRESSION",
                       f"aucune expérience enregistrée depuis "
                       f"{registre['derniere_experience']} (boucle active)")
        except ValueError:
            pass

    # Purge des alertes vieilles de plus de 48 h (le journal reste borné).
    seuil = (datetime.now(timezone.utc).replace(microsecond=0)
             - timedelta(hours=48)).strftime("%Y-%m-%d %H:%M")
    alertes = {k: v for k, v in alertes.items() if v[:16] >= seuil}
    prec["alertes"] = alertes
    prec["dernier_evenement"] = dernier_evenement
    prec["derniere_mission"] = derniere_mission
    ETAT_PREC.write_text(json.dumps(prec, ensure_ascii=False, indent=1),
                         encoding="utf-8")

    # — Rapport d'état (réécrit) + journal d'alertes (cumulé) —
    etat = "EN COURS" if vivant else ("EN PAUSE" if derniere_mission
                                      else "INCONNU")
    if vivant and mission_cours:
        etat += f" — mission {mission_cours}"
        if tour:
            etat += f", tour {tour}"
    elif not vivant and arret:
        etat += f" — {arret[:80]}"

    lignes_rapport = [
        "# État du laboratoire autonome (watchdog, toutes les 10 min)",
        f"Dernier passage : {maintenant}",
        "",
        "## État courant",
        f"- Boucle : **{etat}**",
        f"- Dernière mission : {derniere_mission or '?'}",
    ]
    if statut_dernier:
        lignes_rapport.append(
            f"- Dernier verdict : P1 {statut_dernier[1]} | gate "
            f"{statut_dernier[2]} | coût {statut_dernier[3]} USD")
    if budget:
        lignes_rapport.append(f"- Budget série : {budget}")
    if gate:
        lignes_rapport.append(
            f"- Dernier gate_final : {gate[0]}"
            + (f" — {gate[1]}" if gate[1] else ""))
    if registre:
        capital = min(100.0, 100.0 * (registre["valides"]
                                      + registre["invalides"]) / 120.0)
        lignes_rapport += [
            "",
            "## Progression mesurée (registre, lecture seule)",
            f"- Hypothèses : {registre['hypotheses']} | Expériences : "
            f"{registre['experiences']} (**{registre['valides']} VALID** / "
            f"{registre['invalides']} INVALID) | Enseignements : "
            f"{registre['enseignements']}",
            f"- Dernière expérience enregistrée : "
            f"{registre['derniere_experience']}",
            f"- Capital expérimental (VALID+INVALID / objectif 120) : "
            f"{capital:.1f} %",
        ]
    if ress:
        lignes_rapport += [
            "",
            "## Ressources machine (lecture seule)",
            f"- RAM : {ress['ram_dispo_go']:.1f} Go disponibles / "
            f"{ress['ram_total_go']:.1f} Go ({ress['ram_dispo_pct']:.0f} %) "
            f"| swap utilisé : {ress['swap_utilise_pct']:.0f} %",
            f"- Disque : {ress['disque_pct']:.0f} % "
            f"({ress['disque_libre_go']:.1f} Go libres) | charge 1 min : "
            f"{ress['charge1']:.1f} ({ress['nproc']} vCPU)",
            f"- Bac à sable : timeout_s = {ress['timeout_s'] or '?'} s, "
            f"memoire_mo = {ress['memoire_mo'] or '?'} Mo",
        ]
    prototypes = etat_prototypes()
    if prototypes:
        lignes_rapport += ["", "## Prototypes permanents (lecture seule)"]
        for p in prototypes:
            lignes_rapport.append(
                f"- {p['nom']} : référence {p['reference'] or 'aucune'} — "
                f"dernières versions : {', '.join(p['dernieres'])}")
            if p["sans_promotion"] >= 3:
                alerte("prototype-sans-promotion-" + p["nom"], False,
                       f"prototype {p['nom']} : {p['sans_promotion']} "
                       "versions évaluées sans promotion — examiner la "
                       "stagnation (compétence mesurée, pas "
                       "l'instrumentation).")
    lignes_rapport.append(
        f"- Alertes cumulées : {len(alertes)} — journal ci-dessous")
    if nouvelles:
        lignes_rapport += ["", f"### NOUVEAU ce passage ({len(nouvelles)})"]
        lignes_rapport += [f"- {n}" for n in nouvelles]
    lignes_rapport += ["", "## Journal des alertes (récentes d'abord)"]
    for cle, ts in sorted(alertes.items(), key=lambda kv: kv[1],
                          reverse=True)[:MAX_ALERTES_JOURNAL]:
        lignes_rapport.append(f"- {ts} — {cle}")
    lignes_rapport.append("")
    RAPPORT.write_text("\n".join(lignes_rapport), encoding="utf-8")
    print(f"[watchdog-labo] {maintenant} — boucle {etat} — "
          f"{len(nouvelles)} alerte(s) nouvelle(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
