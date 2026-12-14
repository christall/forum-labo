"""Enchaineur de missions — niveau 2 (23/11/2026, demande Christophe
« lancer le forum/labo sur plusieurs missions qu'il enchaînerait »).

Chaque mission de la série est injectée dans config.yaml (mêmes ancres que
les préparateurs éprouvés, backup horodaté, validation yaml), puis forum.py
est lancé en headless ; à la fin, la DECISION P1... du rapport choisit la
mission suivante dans l'arbre `suivant_si` rédigé par l'opérateur — jamais
par le labo lui-même (leçon mesIA v1 : une mission auto-écrite peut
rétrécir son propre sujet).

Arrêts (fail-closed) : fin d'arbre ; FINAL_STATUS dans `arret_si` ;
budget cumulé dépassé ; absence de rapport (crash) ; session déjà en cours.

Usage : cd /home/ubuntu/forum-themes/labo-autonome &&
  .venv/bin/python3 serie/enchainer_serie.py [--serie serie/serie-025-027.yaml]
À lancer dans un tmux (la série dure ~30-60 min).
"""
import argparse
import json
import os
import pathlib
import signal
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

import yaml

# model_canonique.py vit à la RACINE du thème ; le script tourne dans serie/
# (sys.path[0] = serie/). Résilient : sans lui, la validation de parse est
# sautée (mais le crash CANONICAL_MODEL_INVALID du forum, lui, reste dur).
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
try:
    import model_canonique as mc
except Exception:  # noqa: BLE001
    mc = None

THEME = pathlib.Path("/home/ubuntu/forum-themes/labo-autonome")
CONFIG = THEME / "config.yaml"
RE_DECISION = re.compile(r"D[eé]CISION (P\d+) : (\w+)", re.I)
# 26/11/2026 : seuls les 5 verdicts canoniques comptent. Les rapports recopient
# le GABARIT « DECISION P1 : VERDICT — justification » de la mission APRÈS les
# vraies décisions ; sans ce filtre, la dernière occurrence gagnait et le
# point-reprise de 074 a enregistré « P1: VERDICT » au lieu de « SOUTENUE ».
VERDICTS_VALIDES = {"SOUTENUE", "REFUTEE", "NON_CONCLUANTE", "NON_TESTEE",
                    "INVALIDE_METHODOLOGIQUEMENT"}
# 30/11/2026 (076, 11e tentative) : la section « Avancement du programme »
# cite l'ÉTAT PÉRIMÉ du registre programme — « DECISION P1 : NON_TESTEE »
# écrit AVANT que l'expérience 235 ne soit tranchée — et la dernière
# occurrence écrasait les 10 décisions NON_CONCLUANTE de la session, pourtant
# validées par le gate (decision_scientifique PASS). Une décision de session
# ne peut pas être extraite d'une section qui décrit l'état du programme.
SECTIONS_ETAT_PROGRAMME = ("## Avancement du programme",
                           "## Mémoire (état cumulé")
ARGS_SERIE = None
# 11/12/2026 (faux positif, arrêt indu de la boucle après la 258) : une
# proposition citait « DECISION ARRET » dans une consigne (« ne doit pas
# boucler si le quota est épuisé ») et l'extracteur l'a pris pour une
# décision de session. Une décision d'arrêt s'écrit SUR SA PROPRE LIGNE
# (comme les DECISION P1) : match en début de ligne uniquement.
RE_ARRET = re.compile(r"^DECISION\s+ARRET\s*[:=–—]\s*(.{0,200})", re.I | re.M)
RE_STATUS = re.compile(r"FINAL_STATUS = \*\*(\w+)\*\*")
RE_COUT = re.compile(
    r"\|\s*\*{0,2}Total session\*{0,2}\s*\|[^|]*\|"
    r"\s*\*{0,2}([\d.]+)\*{0,2}\s*\|")


def extraire_decisions(texte):
    """{P<n>: VERDICT} depuis un rapport — la DERNIÈRE occurrence valide
    gagne, bornée AVANT les sections d'état du programme (cf.
    SECTIONS_ETAT_PROGRAMME) qui citent des décisions PÉRIMÉES."""
    borne = len(texte)
    for section in SECTIONS_ETAT_PROGRAMME:
        pos = texte.find(section)
        if 0 <= pos < borne:
            borne = pos
    verdicts = {}
    for m in RE_DECISION.finditer(texte[:borne]):
        ligne = texte[m.start():].splitlines()[0]
        if "|" in ligne:
            continue  # menu « SOUTENUE | REFUTEE | ... » d'un format, pas une décision
        if m.group(2).upper() not in VERDICTS_VALIDES:
            continue  # citation du gabarit « DECISION P1 : VERDICT », pas une décision
        verdicts[m.group(1)] = m.group(2).upper()
    return verdicts


def session_en_cours():
    # 13/12/2026 : scopée par RÉPERTOIRE DE TRAVAIL (cwd) — une session
    # forum.py d'un AUTRE thème (formation-scientifique, recherche-ia…)
    # ne bloque plus la boucle de CE thème. Avant : toute session headless
    # bloquait tout lancement (exclusion mutuelle involontaire).
    for p in pathlib.Path("/proc").iterdir():
        if not p.name.isdigit():
            continue
        try:
            cmd = (p / "cmdline").read_bytes().decode(errors="replace")
            cwd = os.readlink(p / "cwd")
        except OSError:
            continue
        if "forum.py" in cmd and "--headless" in cmd:
            if cwd == str(THEME):
                return p.name
    return None


def injecter(brut, mission_texte, reglages, mission_id):
    def remplacer(texte, ancien, nouveau, nom):
        n = texte.count(ancien)
        if n != 1:
            raise SystemExit(f"ancre {nom} : {n} occurrence(s) (attendu 1)")
        return texte.replace(ancien, nouveau, 1)

    actuel = yaml.safe_load(brut)
    f = actuel["forum"]
    brut = remplacer(brut, f"  tours: {f['tours']}",
                     f"  tours: {reglages['tours']}", "tours")
    brut = remplacer(brut, "  max_soumissions_developpement: "
                     f"{f['max_soumissions_developpement']}",
                     "  max_soumissions_developpement: "
                     f"{reglages['max_soumissions_developpement']}", "quota")
    def fmt(v):
        return ("true" if v else "false") if isinstance(v, bool) else str(v)

    for cle in ("interdire_proposer_hypothese", "contrat_impose",
                "contrat_obligatoire", "arret_precoce_designation",
                "extension_etude"):
        # 01/12/2026 (tours adaptatifs) : les deux dernières clés sont
        # optionnelles dans les réglages (défaut false) — les missions qui
        # ne les portent pas désactivent les mécanismes.
        brut = remplacer(brut, f"  {cle}: {fmt(f[cle])}",
                         f"  {cle}: {fmt(reglages.get(cle, False))}", cle)

    # Gate : retirer l'ancienne liste de propositions puis poser la nouvelle.
    gate = (actuel.get("integrite_modele") or {}).get("gate") or {}
    anciennes = gate.get("propositions") or []
    if anciennes:
        # Formatage manuel : yaml.safe_dump émet en style bloc (- P1) alors
        # que la config est en style flux ([P1]).
        brut = remplacer(brut,
                         "    propositions: [" + ", ".join(anciennes) + "]\n",
                         "", "propositions-anciennes")
    if reglages.get("gate_propositions"):
        brut = remplacer(
            brut, "  gate:\n",
            "  gate:\n    propositions: ["
            + ", ".join(reglages["gate_propositions"]) + "]\n", "gate")

    # Mission : bloc scalaire remplacé jusqu'à la prochaine clé racine.
    ancres = [m.start() for m in re.finditer(r"^mission:", brut, re.M)]
    if len(ancres) != 1:
        raise SystemExit(f"{len(ancres)} ancre(s) 'mission:'")
    debut = ancres[0]
    suite = brut[debut + len("mission:"):]
    m = re.search(r"^[A-Za-z_][A-Za-z0-9_]*:", suite, re.M)
    fin = debut + len("mission:") + m.start()
    bloc = "mission: |\n" + "".join(
        ("  " + l if l.strip() else "") + "\n" for l in mission_texte.splitlines())
    brut = brut[:debut] + bloc + brut[fin:]

    d = yaml.safe_load(brut)
    assert f"Mission {mission_id}" in d["mission"], "mission non injectée"
    assert d["forum"]["tours"] == reglages["tours"]
    assert d["forum"]["max_soumissions_developpement"] == \
        reglages["max_soumissions_developpement"]
    g = (d.get("integrite_modele") or {}).get("gate") or {}
    assert (g.get("propositions") or []) == \
        (reglages.get("gate_propositions") or []), "propositions du gate"
    return brut


def lancer_mission(reglages, mission_id):
    pid = session_en_cours()
    if pid:
        print(f"[SÉRIE] REFUS : une session forum.py tourne déjà (pid {pid}).")
        return None, None
    brut = CONFIG.read_text(encoding="utf-8")
    horo = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    backup = CONFIG.with_name(f"config.yaml.avant-serie-{mission_id}-{horo}")
    shutil.copy2(CONFIG, backup)
    chemin_mission = THEME / "serie" / f"mission-{mission_id}-proposition.md"
    if chemin_mission.is_file():
        print(f"[SÉRIE] mission {mission_id} : PROPOSITION DU LABO utilisée "
              f"({chemin_mission.name}).")
    else:
        chemin_mission = THEME / "serie" / reglages["fichier"]
    mission_texte = chemin_mission.read_text(encoding="utf-8").rstrip() + "\n"
    brut = injecter(brut, mission_texte, reglages, mission_id)
    CONFIG.write_text(brut, encoding="utf-8")
    print(f"[SÉRIE] mission {mission_id} injectée (backup {backup.name}).")

    log = THEME / "logs" / f"console-serie-{mission_id}.log"
    with open(log, "w", encoding="utf-8") as fout:
        proc = subprocess.Popen(
            [str(THEME / ".venv" / "bin" / "python3"), "./forum.py",
             "--headless", "--mission-id", mission_id,
             "--tours", str(reglages["tours"])],
            cwd=str(THEME), stdout=fout, stderr=subprocess.STDOUT)
        ecrire_etat_serie(mission_id, proc.pid)
        proc.wait()
    rapports = sorted(THEME.glob(f"rapports/rapport_{mission_id}_*.md"),
                      key=lambda p: p.stat().st_mtime)
    if not rapports:
        print(f"[SÉRIE] mission {mission_id} : AUCUN rapport (crash ?) — "
              f"console : {log}")
        return None, None
    rapport = rapports[-1]
    texte = rapport.read_text(encoding="utf-8")
    verdicts = extraire_decisions(texte)
    m_arret = RE_ARRET.search(texte)
    m_status = RE_STATUS.search(texte)
    m_cout = RE_COUT.search(texte)
    cout = float(m_cout.group(1)) if m_cout else None
    status = m_status.group(1) if m_status else None
    print(f"[SÉRIE] mission {mission_id} : rapport {rapport.name}")
    print(f"[SÉRIE]   décisions {verdicts} | gate {status} | coût {cout}")
    # 25/11/2026 (demande Christophe) : POINT DE REPRISE mécanique — un état
    # court écrit après CHAQUE mission, injecté dans la mission suivante par
    # forum.py, pour que le labo reprenne où il s'était arrêté au lieu de
    # re-dériver le contexte (les tours s'épuisaient en relectures).
    try:
        reprise = {"mission": mission_id, "status": status,
                   "verdicts": verdicts, "cout": cout,
                   "arret": bool(m_arret),
                   "horodatage": datetime.now(timezone.utc).isoformat(
                       timespec="seconds")}
        (THEME / "serie" / "point-reprise.json").write_text(
            json.dumps(reprise, ensure_ascii=False, indent=2),
            encoding="utf-8")
    except OSError:
        pass
    epuisement = detecter_epuisement(texte, log)
    if epuisement:
        print(f"[SÉRIE]   ⚠ ÉPUISEMENT DE CRÉDIT détecté : « {epuisement} »")
    return {"verdicts": verdicts, "status": status, "cout": cout,
            "arret_motif": (m_arret.group(1).strip(" -:—") if m_arret
                            else None),
            "epuisement_credit": epuisement}, texte


RE_PROPOSITION = re.compile(
    r"##\s*Proposition de mission suivante\s*\(([A-Za-z0-9-]+)\)")
RE_QUESTION_PROP = re.compile(r"[«\"]{1,2}(.{10,400})[»\"]{1,2}")

# 28/11/2026 (D1, trouvé par le thème audit) : sentinelles explicites du
# corps de la proposition, mêmes que celles de la pièce (controler_livrable)
# — insensibles au markdown interne, contrairement à la coupe par niveau de
# titre qui rendait l'extraction VIDE dès qu'un « ### » ouvrait le corps.
MARQUEUR_DEBUT_PROPOSITION = "<!-- DEBUT PROPOSITION -->"
MARQUEUR_FIN_PROPOSITION = "<!-- FIN PROPOSITION -->"
# Fenêtre de recherche des marqueurs (même idiome que les 7000 car. du
# contrôle « quota » plus bas) : au-delà, un FIN appartiendrait à une autre
# section du rapport. Plafond de validation = 6000 car. (longueur hors
# bornes refusée par valider_proposition_mechanique), 12000 laisse la marge.
FENETRE_MARQUEURS_PROPOSITION = 12000

# 24/11/2026 (demande Christophe) : une chaîne doit s'arrêter si un modèle
# payant renvoie un message d'épuisement de crédit — continuer consommerait
# du budget sur des sessions d'agents en échec. Signatures FATALES seulement
# (jamais les 429 « rate limit », transitoires et gérés par la diversité des
# fournisseurs ; jamais « quota de développement », vocabulaire normal des
# missions).
RE_EPUISEMENT = re.compile(
    r"(insufficient_quota|insufficient balance|balance too low|low balance|"
    r"out of credits?|no credits?( remaining| available)?|"
    r"billing hard limit|quota exceeded|"
    r"plus de crédit|crédit épuisé|crédit insuffisant|solde insuffisant)",
    re.I)


def detecter_epuisement(texte_rapport, chemin_log):
    """Recherche un épuisement de crédit dans le rapport puis dans la console
    de la mission (les erreurs fournisseur y sont journalisées même si le
    rapport est propre). Renvoie la signature trouvée, sinon None."""
    sources = [texte_rapport or ""]
    try:
        contenu = pathlib.Path(chemin_log).read_text(
            encoding="utf-8", errors="replace")
        sources.append(contenu[-30000:])
    except OSError:
        pass
    for source in sources:
        m = RE_EPUISEMENT.search(source)
        if m:
            return m.group(0)
    return None


def extraire_proposition(texte_rapport, identifiant):
    """Extrait la « Proposition de mission suivante (<id>) » du rapport
    (23/11/2026, mandat Christophe : le labo oriente ses enchaînements).

    28/11/2026 (correctif D1, défaut trouvé et rejoué par le thème audit) :
    la coupe par niveau de titre markdown renvoyait une chaîne VIDE dès que
    le corps de la proposition s'ouvrait sur un sous-titre « ### » au lieu
    de labels en gras — et l'échec était SILENCIEUX (chaîne vide = falsy :
    l'appelant conclut « aucune proposition » et met la chaîne en pause,
    comme si le labo n'avait rien proposé). Chemin PRINCIPAL désormais :
    les sentinelles explicites MARQUEUR_DEBUT/FIN_PROPOSITION, insensibles
    au markdown interne. L'ancienne heuristique reste en REPLI pour les
    rapports historiques sans marqueur, mais son usage est ANNONCÉ sur la
    sortie — c'est son silence, pas son imprécision, qui a coûté cher."""
    # La PREMIÈRE occurrence est souvent l'instruction de la mission citée
    # dans le rapport — la vraie proposition est la DERNIÈRE (dans la pièce).
    # 25/11/2026 (réparations 053/062) : quand la pièce est mal refermée,
    # la dernière occurrence peut être une CITATION d'agent tronquée — on
    # préfère la dernière occurrence STRUCTURELLEMENT COMPLÈTE (avec
    # « **Contraintes** » et le mot « quota »), sinon la dernière tout court.
    candidates = [c for c in RE_PROPOSITION.finditer(texte_rapport)
                  if c.group(1) == identifiant]
    if not candidates:
        return None
    m = candidates[-1]
    # 28/11/2026 (D1) : préférence n°1 — l'occurrence suivie du MARQUEUR DE
    # FIN (signal explicite, bien plus fort que « quota » : une citation des
    # consignes de la mission contient « quota » mais jamais le marqueur).
    # Préférence n°2 (historique, rapports sans marqueur) : l'occurrence
    # structurellement complète.
    for cand in reversed(candidates):
        if MARQUEUR_FIN_PROPOSITION in texte_rapport[
                cand.end():cand.end() + FENETRE_MARQUEURS_PROPOSITION]:
            m = cand
            break
    else:
        for cand in reversed(candidates):
            fenetre = texte_rapport[cand.end():cand.end() + 7000]
            if "quota" in fenetre.lower():
                m = cand
                break
    suite = texte_rapport[m.end():]

    def _sauter_bloc_canonique(corps):
        """Le bloc canonique est exigé en tête de proposition : le sauter
        (sinon une coupe au premier « ## » le retirait et la proposition
        paraissait vide). Tolère un saut de ligne devant."""
        corps_lstrip = corps.lstrip("\n")
        if corps_lstrip.startswith("## MODÈLE CANONIQUE DE LA MISSION"):
            return corps_lstrip[len("## MODÈLE CANONIQUE DE LA MISSION"):]
        return corps

    # Chemin PRINCIPAL (réécrit le 30/11/2026 après la 077, trois défauts
    # empilés) : chercher les PAIRES de marqueurs SEULS sur leur ligne dans
    # TOUT le rapport, en remontant depuis la fin — indépendamment du titre
    # (dont la dernière occurrence est souvent une CITATION des consignes),
    # des citations INLINE des marqueurs (« encadré par `<!-- DEBUT
    # PROPOSITION -->` et `<!-- FIN PROPOSITION -->` » : 6 car. entre les
    # deux), et de la position de la pièce (au milieu du rapport, pas
    # forcément dans ses 12000 derniers caractères). Une paire = DEBUT-ligne
    # suivi d'un FIN-ligne à au plus 6500 car. (la validation borne la
    # proposition à 6000) ; la DERNIÈRE paire qui mentionne l'identifiant
    # près de son DEBUT est la vraie proposition.
    for debut_m in reversed(list(re.finditer(
            r"^[ \t]*" + re.escape(MARQUEUR_DEBUT_PROPOSITION) + r"[ \t]*$",
            texte_rapport, re.M))):
        zone = texte_rapport[debut_m.end():debut_m.end() + 6500]
        fin_m = re.search(
            r"^[ \t]*" + re.escape(MARQUEUR_FIN_PROPOSITION) + r"[ \t]*$",
            zone, re.M)
        if not fin_m:
            continue
        depart = debut_m.end()
        fin = depart + fin_m.start()
        voisinage = texte_rapport[max(0, depart - 300):depart + 300]
        if identifiant in voisinage:
            return _sauter_bloc_canonique(
                texte_rapport[depart:fin]).strip()

    # TOLÉRANCE (30/11/2026) : un FIN-LIGNE SANS DEBUT-ligne — la pièce a
    # écrit la fermeture en oubliant l'ouverture — coupe quand même ; départ
    # = la dernière occurrence du titre de la proposition avant ce FIN
    # (jamais une citation INLINE de la consigne : celles-là ne sont pas en
    # début de ligne).
    fins_ligne_seuls = [m.start() for m in re.finditer(
        r"^[ \t]*" + re.escape(MARQUEUR_FIN_PROPOSITION) + r"[ \t]*$",
        texte_rapport, re.M)]
    if fins_ligne_seuls:
        fin_marque = fins_ligne_seuls[-1]
        avant = texte_rapport[:fin_marque]
        titres = list(re.finditer(
            r"##\s*Proposition de mission suivante\s*\(\s*"
            + re.escape(identifiant) + r"\s*\)", avant))
        depart = titres[-1].end() if titres else 0
        return _sauter_bloc_canonique(
            texte_rapport[depart:fin_marque]).strip()

    # REPLI (rapports historiques sans marqueur) : heuristique par niveau de
    # titre, fragile — annoncée pour ne jamais échouer en silence (D1).
    suite = _sauter_bloc_canonique(suite)
    fin = len(suite)
    for motif in (r"\n###? ", r"\n## "):
        mm = re.search(motif, suite)
        if mm:
            fin = min(fin, mm.start())
    extrait = suite[:fin].strip()
    print(f"[SÉRIE] proposition {identifiant} : aucun "
          f"{MARQUEUR_FIN_PROPOSITION} — repli sur l'heuristique de titre, "
          f"{len(extrait)} car. extraits"
          + (" (VIDE : un sous-titre « ### » ouvre probablement le corps, "
             "cf. D1 — la proposition existe peut-être dans le rapport)"
             if not extrait else ""))
    return extrait


def valider_proposition_mechanique(texte):
    """Validation MÉCANIQUE d'une proposition de mission (leçon mesIA v1) :
    la structure minimale, la question bornée, le format de décision — la
    revue sémantique reste à l'opérateur (supervision de fond)."""
    # 23/11/2026 (cascade de rejets fragiles sur les propositions du labo) :
    # les critères fins (guillemets de la question, casse de « Décision »)
    # étaient trop rigides — la vraie protection est le PARSE RÉEL du modèle
    # canonique (ci-dessous) + les bornes de longueur + la contrainte de
    # quota. La question est bornée par le parseur du forum lui-même.
    # 07/12/2026 (décision Christophe) : borne haute relevée 6000 → 9500 —
    # la borne 6000 (28/11) n'a jamais attrapé que d'EXCELLENTES
    # propositions (4 pauses cette semaine : 139, 161, 163, 164), son coût
    # réel = pauses + compressions manuelles dénaturantes. 9500 car ≈
    # 2400 tokens de mission : sans risque pour les fenêtres des modèles
    # (32k+ tokens, alerte contexte à 20k).
    if not texte or not (500 <= len(texte) <= 9500):
        return False, "longueur hors bornes"
    if "quota" not in texte.lower():
        return False, "contrainte de quota absente"
    # Parse RÉEL : le bloc MODÈLE CANONIQUE doit produire un template sans
    # défaut (une mission sans bloc fait dégrader le parseur en bruit
    # d'acteurs — crash CANONICAL_MODEL_INVALID vécu sur 034).
    if mc is None:
        return True, "ok (parse indisponible)"
    try:
        essai = "## MODÈLE CANONIQUE DE LA MISSION\n" + texte
        modele = mc.construire_modele(essai)
        source = modele.get("source")
        if source not in ("template", "degrade"):
            return False, f"parse modele : source={source}"
        defauts = mc.defauts_modele(modele)
        if defauts:
            # 05/12/2026 (crash de la 149) : question_absente n'est PAS un
            # défaut nettoyable — le forum refuse la session au lancement
            # (CANONICAL_MODEL_INVALID) même avec degrade_autorise. La
            # validation de proposition doit le refuser ICI, pas le
            # découvrir au lancement (l'enchaîneur s'arrête alors sur
            # « pas de rapport exploitable » au lieu d'un repli propre).
            codes = [d.get("code") for d in defauts]
            if "question_absente" in codes:
                return False, "question exacte non parsable (format citation " \
                              "« > » requis) — défaut non nettoyable"
            if "question_trop_longue" in codes:
                # 07/12/2026 (179 refusée pour 401 car.) : message honnête —
                # la question EST extraite, elle dépasse la borne de 400.
                d = next(x for x in defauts
                         if x.get("code") == "question_trop_longue")
                return False, d.get("detail", "question trop longue")
            # Le forum nettoie (au lieu de refuser) si degrade_autorise est
            # vrai sur le thème : les acteurs bruités sont retirés et la
            # mission tourne. Sinon : refus dur (CANONICAL_MODEL_INVALID).
            try:
                cfg_theme = yaml.safe_load(
                    (THEME / "config.yaml").read_text(encoding="utf-8"))
                degrade_ok = bool(
                    (cfg_theme.get("integrite_modele") or {}).get(
                        "degrade_autorise"))
            except Exception:  # noqa: BLE001
                degrade_ok = False
            if not degrade_ok:
                return False, f"defauts modele : {defauts}"
            print(f"[SÉRIE] proposition en mode dégradé (nettoyée au "
                  f"lancement) — défauts : {defauts}")
    except Exception as e:  # noqa: BLE001
        return False, f"parse modele impossible : {type(e).__name__}"
    return True, "ok"


# 30/11/2026 (boucle en 3 temps, demande Christophe) : les missions peuvent
# porter un ROLE — « etude » (défaut) ou « designation ». La désignation ne
# cherche jamais d'expériences (quota 0, hypothèses interdites) : elle fait le
# bilan (synthèses vivantes + registre) et écrit la proposition <id+1>. Après
# une étude SANS proposition, l'enchaîneur lance automatiquement une
# désignation au lieu de mettre la chaîne en pause.
ROLE_ETUDE = "etude"
ROLE_DESIGNATION = "designation"
PLACEHOLDER_ID_SUIVANT = "__ID_SUIVANT__"


def etape_suivante_mode_ouvert(role, precedent, tour, max_ouvert,
                               proposition_valide):
    """(genre, id, raison) de l'étape suivante en mode ouvert (30/11/2026).
    Désignation → l'étude suit si sa proposition est valide (sinon pause :
    fail closed, une désignation sans proposition ne désigne rien). Étude →
    sa proposition valide est enchaînée directement (comportement
    historique) ; sinon une désignation prend le relais. Pure, testable."""
    try:
        suivant = int(precedent) + 1
    except (TypeError, ValueError):
        return "pause", None, "identifiant non numérique"
    if tour >= max_ouvert:
        return "pause", None, f"plafond de {max_ouvert} missions ouvertes atteint"
    if role == ROLE_DESIGNATION:
        if not proposition_valide:
            return "pause", None, ("désignation sans proposition valide "
                                   "(fail closed — opérateur requis)")
        return ROLE_ETUDE, f"{suivant:03d}", "proposition de la désignation"
    if proposition_valide:
        return ROLE_ETUDE, f"{suivant:03d}", "proposition du labo (étude)"
    return ROLE_DESIGNATION, f"{suivant:03d}", ("étude sans proposition — "
                                                "désignation du fil suivant")


def preparer_gabarit_designation(texte, id_mission, id_suivant):
    """Remplace les placeholders __ID_MISSION__ (titre — exigé par
    l'assertion d'injection) et __ID_SUIVANT__ (la proposition attendue —
    sans lui, l'extracteur ne la reconnaîtrait pas) du gabarit de
    désignation. L'id suivant est formaté SUR 3 CHIFFRES, exactement comme
    l'extracteur (f\"{int(precedent)+1:03d}\") — 01/12/2026 : le str() brut
    (« 82 ») a fait échouer la recherche de « 082 » et la chaîne s'est
    arrêtée en fail-closed sur la désignation 081. Erreur dure si un
    placeholder est absent : un gabarit qui ne dit pas où va la proposition
    est un gabarit cassé."""
    for placeholder, valeur in ((PLACEHOLDER_ID_SUIVANT, f"{int(id_suivant):03d}"),
                                ("__ID_MISSION__", str(id_mission))):
        if placeholder not in texte:
            raise SystemExit(f"gabarit de désignation sans placeholder "
                             f"{placeholder}")
        texte = texte.replace(placeholder, valeur)
    return texte


def ecrire_etat_serie(mission_id, pid, statut="en_cours"):
    """État de la série pour le bouton Stop de la page (23/11/2026) :
    serie/etat-serie.json — lu par admin.py (/stop-serie) pour tuer le
    process en cours et poser le drapeau serie/STOP."""
    chemin = THEME / "serie" / "etat-serie.json"
    donnees = {"statut": statut, "mission": mission_id,
               "pid_forum": int(pid) if pid else None,
               "serie": str(ARGS_SERIE)}
    chemin.write_text(json.dumps(donnees, ensure_ascii=False), encoding="utf-8")


def noter_cout(mission_id, cout):
    """Append au journal serie/couts-cumules.json (23/11/2026, demande
    Christophe : coût cumulé du laboratoire dans le rapport de mission)."""
    chemin = THEME / "serie" / "couts-cumules.json"
    d = {"total_usd": 0.0, "sessions": []}
    if chemin.is_file():
        try:
            d = json.loads(chemin.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass
    d["sessions"] = (d.get("sessions") or []) + [{
        "mission": mission_id,
        "date": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "cout_usd": round(float(cout), 4)}]
    d["total_usd"] = round(sum(s.get("cout_usd", 0.0)
                               for s in d["sessions"]), 4)
    chemin.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")


def choisir_suivant(reglages, resultat):
    arbre = reglages.get("suivant_si") or {}
    if resultat is None:
        return None
    verdicts = resultat["verdicts"]
    for prop in ("P1", "P2", "P3"):
        if prop in verdicts:
            return arbre.get(f"{prop}_{verdicts[prop]}", arbre.get("defaut"))
    return arbre.get("defaut")


def declencher_meta_fin_etape(THEME, courant, reglages, reglages_ouvert,
                             resultat_meta=None, forcer=False):
    """08/12/2026 (cycle métascientifique v1) ; 09/12/2026 étendu à la
    CLÔTURE STRATÉGIQUE (décision Christophe : une décision de clôture
    stratégique n'est JAMAIS assimilée à un objectif scientifique atteint).

    Motifs de clôture DISTINGUÉS (lus sur la grille) :
      - objectif_atteint: true          → OBJECTIF_ATTEINT (méta lancée)
      - cloture_strategique: {motif…}   → CLOTURE_STRATEGIQUE (méta lancée,
        avec le contexte de clôture : objectif initial, état réel, motif)
      - interruption: {motif…}          → PAS de méta (arrêt propre, motif
        consigné) — jamais de relance de recherche
      - echec_instrumental: {motif…}    → PAS de méta (idem)

    Renvoie (action, meta_id) où action ∈ {"lancer", "deja_traitee",
    "echouee", "inactive", "arreter"}. IDEMPOTENT : persisté dans
    serie/etat-meta.json ; une même étape ne déclenche qu'une seule méta ;
    un échec n'est JAMAIS relancé automatiquement ; aucune reprise de
    recherche n'est engagée ici. Le verdict scientifique de l'étape n'est
    PAS modifié : la grille est lue, jamais réécrite par ce déclencheur."""
    import json as _json
    try:
        grille = yaml.safe_load(
            (THEME / "serie" / "programme-avancement.yaml"
             ).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return ("arreter", None)
    if not isinstance(grille, dict):
        return ("arreter", None)
    type_cloture, motif = _type_cloture(grille)
    if type_cloture is None:
        return ("arreter", None)
    phase_etape = str(grille.get("phase", "?") or "?")
    etat_meta_p = THEME / "serie" / "etat-meta.json"
    etat_meta = {}
    if etat_meta_p.is_file():
        try:
            etat_meta = _json.loads(etat_meta_p.read_text(encoding="utf-8"))
        except _json.JSONDecodeError:
            etat_meta = {}
    statut = etat_meta.get("statut")
    # Appel de CLÔTURE (resultat_meta fourni par l'enchaîneur après la
    # mission méta) : statuer d'abord — jamais re-déclencher.
    if resultat_meta is not None:
        ok = bool(resultat_meta)
        etat_meta_p.write_text(_json.dumps(
            {"etape": phase_etape,
             "statut": "terminee" if ok else "echouee",
             "type_cloture": etat_meta.get("type_cloture"),
             "mission_meta_id": etat_meta.get("mission_meta_id")},
            ensure_ascii=False), encoding="utf-8")
        return ("terminee" if ok else "echouee",
                etat_meta.get("mission_meta_id"))
    if etat_meta.get("etape") == phase_etape and statut in ("en_cours", "terminee"):
        return ("deja_traitee", etat_meta.get("mission_meta_id"))
    if statut == "echouee" and not forcer:
        return ("echouee", etat_meta.get("mission_meta_id"))
    # Interruption / échec instrumental : PAS de méta automatique — motif
    # consigné, arrêt propre. (La distinction est exigée par Christophe ;
    # ces deux motifs ne fabriquent jamais une évaluation de complaisance.)
    if type_cloture in ("interruption", "echec_instrumental"):
        etat_meta_p.write_text(_json.dumps(
            {"etape": phase_etape, "statut": "arretee",
             "type_cloture": type_cloture, "motif": motif},
            ensure_ascii=False), encoding="utf-8")
        return ("arreter", None)
    # Garde (point 5 de la revue) : meta.actif requis.
    try:
        cfg_theme = yaml.safe_load(
            (THEME / "config.yaml").read_text(encoding="utf-8"))
        meta_actif = bool((cfg_theme.get("forum") or {}).get("meta", {})
                          .get("actif"))
    except Exception:  # noqa: BLE001
        meta_actif = False
    if not meta_actif:
        return ("inactive", None)
    meta_id = str(int(courant) + 1)
    contexte = _contexte_cloture(grille, type_cloture, motif)
    etat_meta_p.write_text(_json.dumps(
        {"etape": phase_etape, "statut": "en_cours",
         "type_cloture": type_cloture, "motif": motif,
         "mission_meta_id": meta_id}, ensure_ascii=False),
        encoding="utf-8")
    gabarit_meta = THEME / "serie" / "mission-meta-evaluation.md"
    if not gabarit_meta.is_file():
        return ("arreter", None)
    (THEME / "serie" / f"mission-{meta_id}-meta.md").write_text(
        gabarit_meta.read_text(encoding="utf-8").replace(
            "__ID_MISSION__", meta_id).replace(
            "__CONTEXTE_CLOTURE__", contexte), encoding="utf-8")
    return ("lancer", meta_id)


def _type_cloture(grille):
    """(type, motif) depuis la grille. Priorité : interruption et échec
    instrumental (états dégradés) avant objectif_atteint — une grille qui
    porterait les deux doit s'arrêter, pas célébrer."""
    for cle in ("interruption", "echec_instrumental"):
        champ = grille.get(cle)
        if isinstance(champ, dict):
            return cle, str(champ.get("motif") or "")
    if grille.get("objectif_atteint"):
        return "objectif_atteint", ""
    champ = grille.get("cloture_strategique")
    if isinstance(champ, dict):
        return "cloture_strategique", str(champ.get("motif") or "")
    return None, None


def _contexte_cloture(grille, type_cloture, motif):
    """Contexte injecté dans le gabarit de méta-évaluation : l'objectif
    initial de l'étape, son ÉTAT RÉEL (statuts et verdicts de la grille,
    jamais réécrits), et le motif de clôture. Le dossier de méta doit
    conserver tout cela — exigence Christophe : distinguer clôture
    stratégique et objectif atteint, sans fabriquer de verdict positif."""
    lignes = [f"- Type de clôture : {type_cloture}",
              f"- Motif : {motif or '(non fourni)'}"]
    objectif = str(grille.get("objectif_etape") or "").strip()
    lignes.append("- Objectif initial de l'étape : "
                  + (objectif if objectif else "(absent de la grille)"))
    lignes.append("- Objectif chiffré enregistré (objectif_experiences) : "
                  + str(grille.get("objectif_experiences", "?")))
    axes = grille.get("axes") or []
    if axes:
        lignes.append("- État réel des axes au moment de la clôture :")
        for axe in axes[:12]:
            statut = axe.get("statut", "?")
            verdict = str(axe.get("verdict") or "").strip()
            lignes.append(f"  - [{statut}] {axe.get('nom', '?')}")
            if verdict:
                lignes.append(f"    verdict : {verdict[:300]}")
    return "\n".join(lignes)


def traiter_meta(THEME, courant, reglages, reglages_ouvert):
    """Point UNIQUE de lancement de la méta-évaluation de fin d'étape
    (déclencheur + mission + clôture d'état). Renvoie (code_retour, message)
    pour la boucle comme pour le mode --cloture-maintenant. ARRÊT EFFECTIF
    après la méta dans tous les cas : la stratégie suivante ne part que par
    une action d'opérateur (arbitrage humain)."""
    action_meta, meta_id = declencher_meta_fin_etape(
        THEME, courant, reglages, reglages_ouvert)
    if action_meta == "lancer":
        reglages_meta = dict(reglages_ouvert or reglages)
        reglages_meta.update({
            "fichier": f"mission-{meta_id}-meta.md",
            "max_soumissions_developpement": 0,
            "interdire_proposer_hypothese": True})
        print(f"[SÉRIE] FIN D'ÉTAPE — lancement de la méta-évaluation "
              f"{meta_id}.")
        resultat_meta, _ = lancer_mission(reglages_meta, meta_id)
        # 09/12/2026 (méta 231 réelle) : le résultat de lancer_mission ne
        # porte JAMAIS de clé « rapport » (l'ancienne condition, héritée du
        # code d'origine et jamais exercée, classait donc TOUTE méta comme
        # échouée). Le succès = une session terminée avec un statut de gate
        # exploitable — LIVRABLE_HOLD est un résultat VALIDE pour une méta
        # (pas de décision P1 dans le gabarit : le livrable est le dossier).
        ok = bool(resultat_meta
                  and resultat_meta.get("status")
                  and resultat_meta.get("status") not in (
                      "DELIVERABLE_INVALID", "LIVRABLE_ABSENT"))
        declencher_meta_fin_etape(THEME, courant, reglages,
                                  reglages_ouvert,
                                  resultat_meta=ok)
        print(f"[SÉRIE] ARRÊT : FIN D'ÉTAPE — méta "
              f"{'terminée' if ok else 'échouée'} ({meta_id}) — "
              "arbitrage humain requis (stratégie suivante).")
        return 0, "meta_lancee"
    if action_meta == "deja_traitee":
        print("[SÉRIE] méta déjà traitée pour cette étape — ARRÊT sans "
              "relance.")
        return 0, "deja_traitee"
    if action_meta == "echouee":
        print("[SÉRIE] méta en échec — pas de relance automatique "
              "(opérateur requis).")
        return 1, "echouee"
    if action_meta == "inactive":
        print("[SÉRIE] ARRÊT : FIN D'ÉTAPE — méta non activée ; arbitrage "
              "humain requis.")
        return 0, "inactive"
    # arreter : pas de motif de clôture, ou interruption/echec_instrumental
    # consignés — arrêt propre, jamais de reprise de recherche.
    print("[SÉRIE] pas de déclenchement méta (motif absent ou interruption "
          "consignée) — la boucle continue ou s'arrête selon le flux.")
    return None, "arreter"


def main():
    p = argparse.ArgumentParser(description="Enchaîner les missions d'une série")
    p.add_argument("--serie", default="serie/serie-025-027.yaml")
    p.add_argument("--premiere", help="id de la première mission (défaut : la "
                                       "première du fichier)")
    p.add_argument("--a-sec", action="store_true",
                   help="n'injecte et ne lance rien : vérifie la série et "
                        "l'injection (dry-run)")
    p.add_argument("--une-seule", action="store_true",
                   help="mode SURVEILLÉ : exécute UNE mission puis s'arrête "
                        "(l'opérateur supervise et reprend avec --premiere)")
    p.add_argument("--cloture-maintenant", action="store_true",
                   help="09/12/2026 : sans lancer de mission, traite la "
                        "clôture de l'étape (cloture_strategique ou "
                        "objectif_atteint sur la grille) — lance la "
                        "méta-évaluation si le déclencheur le décide puis "
                        "s'arrête pour arbitrage humain.")
    args = p.parse_args()

    global ARGS_SERIE
    ARGS_SERIE = args.serie
    definition = yaml.safe_load(
        (THEME / args.serie).read_text(encoding="utf-8"))
    budget_max = float(definition["budget_max_usd"])
    arret_si = set(definition["arret_si"] or [])
    mode_ouvert = bool(definition.get("mode_ouvert"))
    max_ouvert = int(definition.get("missions_ouvertes_max", 8))
    missions = {m["id"]: m for m in definition["missions"]}
    ids = [m["id"] for m in definition["missions"]]
    # 24/11/2026 (étape 2) : réglages des missions ENCHAÎNÉES EN MODE OUVERT.
    # Sans ce bloc, les propositions du labo héritaient des réglages de la
    # DERNIÈRE mission du fichier — or 052 (session de décision) porte quota
    # 0/hypothèses interdites, ce qui paralyserait les missions
    # expérimentales 053+.
    reglages_ouvert = definition.get("reglages_ouvert")
    if reglages_ouvert:
        requis = ("tours", "max_soumissions_developpement",
                  "interdire_proposer_hypothese", "contrat_impose",
                  "contrat_obligatoire")
        manquants = [k for k in requis if k not in reglages_ouvert]
        if manquants:
            print(f"[SÉRIE] reglages_ouvert incomplet : clés manquantes "
                  f"{manquants} — corrige la série.")
            return 2

    courant = args.premiere or ids[0]
    # Reprise en MODE OUVERT : --premiere <id> hors de l'arbre, avec une
    # proposition déjà écrite (mission-<id>-proposition.md) → la mission est
    # enregistrée dynamiquement et la boucle ouverte continue ensuite.
    if (mode_ouvert and args.premiere and args.premiere not in missions
            and (THEME / "serie"
                 / f"mission-{args.premiere}-proposition.md").is_file()):
        modele = reglages_ouvert or missions[ids[-1]]
        missions[args.premiere] = dict(modele)
        missions[args.premiere]["fichier"] = (
            f"mission-{args.premiere}-proposition.md")
        print(f"[SÉRIE] MODE OUVERT : reprise directe sur {args.premiere} "
              "(proposition déjà validée).")
    # 09/12/2026 : CLÔTURE SANS MISSION — l'opérateur pose la clôture
    # stratégique (ou objectif_atteint) sur la grille puis appelle ce mode :
    # méta-évaluation lancée si le déclencheur le décide, puis ARRÊT pour
    # arbitrage humain — aucune mission d'étude n'est engagée au passage.
    if args.cloture_maintenant:
        reglages_courant = missions.get(courant) or reglages_ouvert or {}
        code_meta, _ = traiter_meta(THEME, courant, reglages_courant,
                                    reglages_ouvert)
        return code_meta
    budget = 0.0
    tour = 0
    while courant and courant in missions and tour < 20:
        courant_precedent = courant
        tour += 1
        reglages = missions[courant]
        if args.a_sec:
            brut = CONFIG.read_text(encoding="utf-8")
            texte = (THEME / "serie" / reglages["fichier"]
                     ).read_text(encoding="utf-8").rstrip() + "\n"
            injecter(brut, texte, reglages, courant)
            print(f"[SÉRIE] dry-run : mission {courant} injectable (yaml OK).")
            suivant = choisir_suivant(reglages, {"verdicts": {}})
            courant = suivant
            continue
        if (THEME / "serie" / "STOP").is_file():
            print("[SÉRIE] ARRÊT : drapeau serie/STOP posé par l'opérateur "
                  "(bouton Stop de la page).")
            return 0
        print(f"[SÉRIE] === mission {courant} (tour {tour}, budget dépensé "
              f"{budget:.2f} / {budget_max:.2f}) ===")
        resultat, texte_rapport = lancer_mission(reglages, courant)
        if resultat is None:
            print("[SÉRIE] ARRÊT : pas de rapport exploitable.")
            return 1
        if resultat.get("epuisement_credit"):
            print(f"[SÉRIE] ARRÊT : épuisement de crédit d'un modèle payant "
                  f"détecté (« {resultat['epuisement_credit']} ») — la "
                  f"chaîne s'arrête (décision Christophe).")
            return 1
        if resultat.get("arret_motif"):
            print(f"[SÉRIE] ARRÊT DÉCIDÉ PAR LE LABORATOIRE : "
                  f"{resultat['arret_motif']}")
            return 0
        if args.une_seule:
            print("[SÉRIE] mode surveillé : pause après cette mission "
                  "(--une-seule) — reprendre avec --premiere <id>.")
            return 0
        if resultat["cout"]:
            budget += resultat["cout"]
            noter_cout(mission_id=courant, cout=resultat["cout"])
        # 08/12/2026 (cycle métascientifique v1) ; 09/12/2026 étendu à la
        # CLÔTURE STRATÉGIQUE (distincte de objectif_atteint — cf.
        # traiter_meta, point unique). IDEMPOTENT (etat-meta.json) ; un
        # échec n'est JAMAIS relancé en boucle ; aucune reprise de
        # recherche n'est engagée ici.
        code_meta, _ = traiter_meta(THEME, courant, reglages, reglages_ouvert)
        if code_meta is not None:
            return code_meta

        if resultat["status"] in arret_si:
            print(f"[SÉRIE] ARRÊT : gate {resultat['status']} (dans arret_si).")
            return 1
        if budget > budget_max:
            print(f"[SÉRIE] ARRÊT : budget {budget:.2f} > {budget_max:.2f}.")
            return 1
        courant = choisir_suivant(reglages, resultat)
        if courant and courant != "stop" and texte_rapport:
            proposition = extraire_proposition(texte_rapport, courant)
            if proposition:
                valide, raison = valider_proposition_mechanique(proposition)
                if valide:
                    # Le titre « # Mission <id> — … » est EXIGÉ par l'injecteur
                    # (assertion) et absent des pièces : le préfixer ici.
                    (THEME / "serie" / f"mission-{courant}-proposition.md"
                     ).write_text(
                        f"# Mission {courant} — PROPOSITION DU LABO "
                        f"(validée mécaniquement, reprise de la pièce de la "
                        f"mission précédente)\n\n"
                        f"## MODÈLE CANONIQUE DE LA MISSION\n\n"
                        + proposition + "\n",
                        encoding="utf-8")
                    print(f"[SÉRIE] proposition du labo pour {courant} : "
                          f"VALIDÉE mécaniquement — utilisée.")
                else:
                    print(f"[SÉRIE] proposition du labo pour {courant} : "
                          f"REJETÉE ({raison}) — repli opérateur.")
        if courant == "stop" or courant is None:
            if mode_ouvert and texte_rapport and tour < max_ouvert:
                # 30/11/2026 (boucle en 3 temps, demande Christophe) : l'étape
                # suivante dépend du ROLE de la mission qui vient de finir —
                # une étude sans proposition enchaîne sur une DÉSIGNATION
                # (bilan + préparation + validation), qui produit la
                # proposition de l'étude suivante.
                role = reglages.get("role", ROLE_ETUDE)
                try:
                    suivant_id = f"{int(courant_precedent) + 1:03d}"
                except (TypeError, ValueError):
                    suivant_id = None
                proposition = (extraire_proposition(texte_rapport, suivant_id)
                               if suivant_id else None)
                valide = False
                raison = ""
                if proposition:
                    valide, raison = valider_proposition_mechanique(proposition)
                genre, id_etape, raison_etape = etape_suivante_mode_ouvert(
                    role, courant_precedent, tour, max_ouvert, valide)
                if genre == ROLE_ETUDE:
                    (THEME / "serie"
                     / f"mission-{id_etape}-proposition.md").write_text(
                        f"# Mission {id_etape} — PROPOSITION DU LABO "
                        f"(mode ouvert)\n\n## MODÈLE CANONIQUE DE LA "
                        f"MISSION\n\n" + proposition + "\n",
                        encoding="utf-8")
                    missions[id_etape] = dict(reglages_ouvert or reglages)
                    missions[id_etape]["fichier"] = (
                        f"mission-{id_etape}-proposition.md")
                    courant = id_etape
                    print(f"[SÉRIE] MODE OUVERT : {raison_etape} — le labo "
                          f"enchaîne sur {id_etape}.")
                    continue
                if genre == ROLE_DESIGNATION:
                    gabarit = definition.get("designation") or {}
                    if not gabarit.get("fichier"):
                        print("[SÉRIE] MODE OUVERT : désignation demandée "
                              "mais aucune clé « designation » dans la série "
                              "— pause, opérateur requis.")
                        return 1
                    texte_gabarit = (THEME / "serie"
                                     / gabarit["fichier"]).read_text(
                        encoding="utf-8")
                    texte_designation = preparer_gabarit_designation(
                        texte_gabarit, id_etape, int(id_etape) + 1)
                    (THEME / "serie"
                     / f"mission-{id_etape}-designation.md").write_text(
                        texte_designation, encoding="utf-8")
                    missions[id_etape] = dict(gabarit)
                    missions[id_etape]["fichier"] = (
                        f"mission-{id_etape}-designation.md")
                    missions[id_etape]["role"] = ROLE_DESIGNATION
                    courant = id_etape
                    print(f"[SÉRIE] MODE OUVERT : {raison_etape} — désignation "
                          f"{id_etape} lancée (proposition attendue : "
                          f"{int(id_etape) + 1}).")
                    continue
                detail = (f" (proposition rejetée : {raison})"
                          if (proposition and not valide) else "")
                print(f"[SÉRIE] MODE OUVERT : pause — {raison_etape}{detail}.")
                print("[SÉRIE] fin de l'arbre — série terminée.")
                return 0
            else:
                if mode_ouvert:
                    print(f"[SÉRIE] MODE OUVERT : plafond de {max_ouvert} "
                          "missions atteint — pause opérateur.")
            print("[SÉRIE] fin de l'arbre — série terminée.")
            return 0
    ecrire_etat_serie(None, None, statut="terminee")
    print(f"[SÉRIE] série terminée (budget total {budget:.2f} $).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
