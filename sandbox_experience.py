"""sandbox_experience.py — bac à sable et interfaces interchangeables pour le
laboratoire de recherche autonome (thème recherche-ia / labo-autonome).

Zéro appel LLM dans ce fichier : le contrôle mécanique (valider_code_candidat)
est déterministe, même esprit que model_canonique.py. L'exécution (classe
ExecutionLocaleBubblewrap) isole par bubblewrap + limites de ressources ;
elle ne fait jamais confiance au code généré par un LLM, seulement au
contrôle + à l'isolation (deux lignes de défense indépendantes, cf.
AUDIT-LABO-AUTONOME-20261117.md §3B).

Hardlinké entre thèmes comme model_canonique.py — si un thème est créé/mis à
jour, forum-theme.sh doit aussi le lier (piège déjà vécu le 26/10/2026 avec
model_canonique.py, cf. forum/CLAUDE.md)."""

import ast
import collections
import dataclasses
import hashlib
import json
import os
import re
import resource
import subprocess
import time
from pathlib import Path
from typing import Protocol


# ---------------------------------------------------------------------------
# Contrôle mécanique du code candidat (jamais exécuté avant ce contrôle)
# ---------------------------------------------------------------------------

MODULES_INTERDITS = {
    # 09/12/2026 (décision Christophe : « il faut permettre à un labo de
    # recherche IA d'importer des lib ! ») : la logique est INVERSÉE — un
    # import est AUTORISÉ par défaut, seule une DENYLIST de capacités
    # SYSTÈME est refusée. Un labo de recherche importe scipy/sklearn/
    # pandas/etc. sans aller-retour ; ce qui reste interdit, ce sont les
    # capacités qui dépassent le calcul scientifique, pour du code LLM
    # exécuté AUTOMATIQUEMENT sur la VM partagée :
    # - réseau (l'expérience ne parle pas au monde) ;
    # - process/signaux (un banc ne lance pas de sous-process) ;
    # - chargement dynamique de code arbitraire (importlib/ctypes/… :
    #   contournerait ce contrôle même) ;
    # - fichiers hors du schéma contrôlé (le contrôle statique ne vérifie
    #   que open() — shutil/tempfile/archives écriraient sans contrôle).
    # Un module non installé côté système meurt en ImportError PROPRE à
    # l'exécution (jamais un risque) : l'opérateur l'installe (comme torch
    # le 19/11) si le labo le demande. Les gardes fines restent : os est
    # borné aux chemins (OS_APPELS_INTERDITS), _labo a son format, eval/
    # exec/__import__ sont refusés à l'appel, open() exige un chemin
    # littéral dans le dossier de sortie.
    # Réseau
    "socket", "urllib", "urllib2", "http", "httplib", "ftplib",
    "requests", "aiohttp", "websocket", "websockets", "smtplib", "poplib",
    "imaplib", "telnetlib", "nntplib", "ssl", "xmlrpc",
    # Process / signaux / concurrence système
    "subprocess", "multiprocessing", "signal", "pty", "resource", "asyncio",
    # Chargement dynamique / code arbitraire / désérialisation
    "importlib", "ctypes", "cffi", "marshal", "runpy", "code", "codeop",
    "pkgutil", "pickle", "shelve",
    # Fichiers hors du schéma contrôlé (open() seul est vérifié)
    "shutil", "tempfile", "sqlite3", "gzip", "bz2", "lzma", "zipfile",
    "tarfile",
}

APPELS_INTERDITS = {"eval", "exec", "compile", "__import__"}

# Fonctions de os interdites même quand le module est autorisé : les chemins
# (os.path.join, os.makedirs) sont le besoin réel du code généré ; un spawn
# de process, un signal ou un changement d'identité depuis du code LLM jamais
# relu par un humain doit rester hors jeu (deuxième ligne de défense,
# indépendante de bubblewrap). Contrôlées à l'import (`from os import ...`)
# ET à l'appel (`os.<fonction>(...)`).
OS_APPELS_INTERDITS = {
    "system", "popen", "spawnl", "spawnlp", "spawnlpe", "spawnv", "spawnvp",
    "spawnvpe", "execv", "execve", "execvp", "execvpe", "execl", "execlp",
    "execlpe", "fork", "forkpty", "posix_spawn", "posix_spawnp", "kill",
    "killpg", "setuid", "setgid",
}

# Noms réellement définis par LABO_MODULE — un `from _labo import X` n'est
# accepté que pour eux ; le motif réel vu le 19/11/2026
# (`from _labo import _labo` dans kv_memory_experiment.py) passe l'analyse
# mais meurt à l'exécution (ImportError), autant le refuser tout de suite.
NOMS_LABO_IMPORTABLES = {"phase", "metrique", "graine", "parametre"}


def _chemin_statique(noeud):
    """Évalue statiquement un chemin open() acceptable : chaîne littérale,
    os.path.join de littéraux, Path('x') / 'y' de littéraux. Renvoie le
    chemin normalisé, ou None si la forme n'est pas résoluble (refus
    fail-closed, comme un chemin non littéral). Les motifs acceptés sont
    ceux du code réellement généré par le dev agent (opencode) — os.path.join
    de littéraux couvrait la majorité des 10+ rejets des 17-19/11/2026."""
    if isinstance(noeud, ast.Constant) and isinstance(noeud.value, str):
        return noeud.value
    if (isinstance(noeud, ast.Call) and isinstance(noeud.func, ast.Attribute)
            and noeud.func.attr == "join"):
        parties = []
        for a in noeud.args:
            if isinstance(a, ast.Constant) and isinstance(a.value, str):
                parties.append(a.value)
            else:
                return None
        return os.path.join(*parties) if parties else None
    if (isinstance(noeud, ast.Call) and isinstance(noeud.func, ast.Name)
            and noeud.func.id == "Path" and noeud.args
            and isinstance(noeud.args[0], ast.Constant)
            and isinstance(noeud.args[0].value, str)):
        return noeud.args[0].value
    if isinstance(noeud, ast.BinOp) and isinstance(noeud.op, ast.Div):
        gauche = _chemin_statique(noeud.left)
        droite = _chemin_statique(noeud.right)
        if gauche is not None and droite is not None:
            return os.path.join(gauche, droite)
    return None


def valider_code_candidat(code, dossier_sortie):
    """Contrôle mécanique déterministe d'un code généré avant exécution.
    Analyse statique uniquement (ast) — n'exécute jamais le code. Renvoie
    (ok: bool, raisons: list[str]). L'isolation du bac à sable est une
    DEUXIÈME ligne de défense, indépendante : ce contrôle refuse par
    exemple un import réseau même si bubblewrap aurait aussi coupé le
    réseau — les deux protections ne doivent jamais dépendre l'une de
    l'autre."""
    raisons = []
    try:
        arbre = ast.parse(code)
    except SyntaxError as e:
        return False, [f"code non parsable : {e}"]

    dossier_sortie = str(dossier_sortie)
    for noeud in ast.walk(arbre):
        if isinstance(noeud, (ast.Import, ast.ImportFrom)):
            modules = ([a.name for a in noeud.names] if isinstance(noeud, ast.Import)
                      else [noeud.module or ""])
            for m in modules:
                racine = m.split(".")[0]
                if racine in MODULES_INTERDITS:
                    raisons.append(f"import non autorisé : {m}")
                elif racine == "os":
                    # os est autorisé pour les CHEMINS seulement : un import
                    # nominatif de fonction de spawn est refusé ici, même si
                    # l'appel direct l'est aussi plus bas (deux contrôles
                    # indépendants, deux lignes de défense).
                    for n in noeud.names:
                        if n.name == "*" or n.name.split(".")[0] in OS_APPELS_INTERDITS:
                            raisons.append(f"import interdit : {m} ({n.name})")
                elif racine == "_labo" and isinstance(noeud, ast.ImportFrom):
                    inconnus = sorted({n.name for n in noeud.names}
                                      - NOMS_LABO_IMPORTABLES)
                    if inconnus:
                        raisons.append(
                            f"importer _labo tel quel : `import _labo` puis "
                            f"_labo.phase(...) — `from _labo import "
                            f"{', '.join(inconnus)}` échouerait à l'exécution")
        elif isinstance(noeud, ast.Call):
            nom = getattr(noeud.func, "id", None)
            if nom in APPELS_INTERDITS:
                raisons.append(f"appel interdit : {nom}()")
            elif (isinstance(noeud.func, ast.Attribute)
                  and isinstance(noeud.func.value, ast.Name)
                  and noeud.func.value.id == "os"
                  and noeud.func.attr in OS_APPELS_INTERDITS):
                raisons.append(f"appel interdit : os.{noeud.func.attr}()")
            elif nom == "open":
                if not noeud.args:
                    raisons.append("open() sans argument de chemin")
                else:
                    arg0 = noeud.args[0]
                    chemin = _chemin_statique(arg0)
                    if chemin is None:
                        raisons.append("open() avec chemin non littéral — "
                                       "impossible à vérifier statiquement")
                    elif not isinstance(chemin, str):
                        raisons.append(f"open() avec argument non-texte : {chemin!r}")
                    elif os.path.isabs(chemin) or ".." in Path(chemin).parts:
                        raisons.append(f"open() hors du dossier de sortie déclaré : {chemin!r}")
                    # chemin relatif sans '..' : autorisé, confiné par bubblewrap
                    # (cwd = dossier_sortie) en deuxième ligne de défense.

    return (len(raisons) == 0), raisons


def ecrire_manifeste(dossier):
    """SHA256 de chaque fichier d'un dossier de résultats — même convention
    que les manifestes de campagne de recherche-ia (MANIFEST-campagne-*.json).
    Renvoie le SHA256 global (hash des hash triés, déterministe)."""
    dossier = Path(dossier)
    empreintes = []
    for chemin in sorted(dossier.rglob("*")):
        if chemin.is_file():
            empreintes.append(hashlib.sha256(chemin.read_bytes()).hexdigest())
    return hashlib.sha256("".join(empreintes).encode()).hexdigest()


# ---------------------------------------------------------------------------
# Interfaces interchangeables (§6 du plan — même motif que les fournisseurs
# LLM de config.yaml, un niveau au-dessus)
# ---------------------------------------------------------------------------

@dataclasses.dataclass
class SpecExperience:
    """Une exécution demandée : code déjà validé (script_path) OU code
    nouveau (code, texte) — jamais les deux. origine distingue les deux
    chemins pour le registre scientifique."""
    origine: str  # "valide" | "nouveau"
    dossier_sortie: Path
    script_path: Path = None
    code: str = None
    parametres: dict = dataclasses.field(default_factory=dict)
    # 900 s depuis le 17/12/2026 (était 120) : la VM est passée à 4 vCPU
    # (Comfort 4-8-80) et le banc mesuré fait ~163 s pour 1500 pas d'un
    # Transformer 1,4 M params — le plafond de 120 s tuait des exécutions
    # LÉGITIMES (phase A de Q4, missions 321/322/333). 900 s = marge pour
    # les campagnes de 10 000 pas (~18 min mesurées à 4 cœurs), sans
    # laisser une boucle infinie tourner indéfiniment.
    timeout_s: int = 900
    # 2048 Mo depuis le 17/12/2026 (était 1024, lui-même 512 avant le
    # 19/11/2026) : mesuré — import torch + mini-SGD culmine à ~620 Mo
    # d'espace d'adressage (VmPeak) ; 512 tuait l'import (MemoryError
    # vérifié). La VM a maintenant 7,6 Go de RAM : 2048 = marge pour les
    # grilles/tables mémoire et les modèles plus gros, en restant sous la
    # RAM totale — un script hors de contrôle échoue proprement au lieu
    # d'emporter l'hôte.
    memoire_mo: int = 2048
    reseau: bool = False
    # 09/12/2026 (prototypes A/B) : fichiers supplémentaires écrits dans le
    # dossier de travail (nom -> contenu) — ex. le runner d'évaluation et le
    # protocole du prototype ; script_principal = le fichier EXÉCUTÉ (défaut
    # _candidat.py, inchangé pour les expériences classiques) ;
    # dossier_etat = dossier DURABLE monté en lecture-écriture (états appris
    # du prototype), créé s'il manque — jamais un dossier jetable.
    fichiers: dict = dataclasses.field(default_factory=dict)
    script_principal: str = "_candidat.py"
    dossier_etat: Path = None

    def __post_init__(self):
        if self.origine not in ("valide", "nouveau"):
            raise ValueError(f"origine invalide : {self.origine!r}")
        if self.origine == "valide" and self.script_path is None:
            raise ValueError("origine='valide' exige script_path")
        if self.origine == "nouveau" and self.code is None:
            raise ValueError("origine='nouveau' exige code")
        # Anti-traversée : le script principal est un NOM de fichier simple.
        if Path(self.script_principal).name != self.script_principal \
                or not self.script_principal:
            raise ValueError(f"script_principal invalide : "
                             f"{self.script_principal!r}")


@dataclasses.dataclass
class ResultatExperience:
    succes: bool
    stdout: str
    stderr: str
    duree_s: float
    dossier_sortie: Path
    sha256_manifeste: str = None
    raisons_echec: list = dataclasses.field(default_factory=list)


class BackendExecution(Protocol):
    def executer(self, spec: SpecExperience) -> ResultatExperience: ...


@dataclasses.dataclass
class SpecTache:
    instructions: str
    dossier_travail: Path
    fichiers_contexte: list
    budget_usd: float
    timeout_s: int


@dataclasses.dataclass
class ResultatTache:
    succes: bool
    diff: str
    fichiers_modifies: list
    logs: str
    cout_usd: float
    duree_s: float
    erreur: str = None


class AgentDev(Protocol):
    def soumettre(self, tache: SpecTache) -> ResultatTache: ...


# ---------------------------------------------------------------------------
# Backend d'exécution v1 : local, bubblewrap + resource + timeout
# ---------------------------------------------------------------------------

class ExecutionLocaleBubblewrap:
    """BackendExecution v1 — sur la même VM que le forum. Risque de
    perturbation temporaire accepté explicitement (cf. plan, décision
    Christophe du 17/11/2026). Protection des secrets : variables
    d'environnement filtrées à une allowlist stricte, jamais l'environnement
    complet du process forum (qui porte les clés des fournisseurs LLM)."""

    ENV_AUTORISE = {"PATH", "PYTHONPATH", "LANG", "LC_ALL"}

    def __init__(self, dossiers_lecture=()):
        # Dossiers supplémentaires à monter en lecture seule (ex. le dossier
        # des dépendances numpy/matplotlib si elles ne sont pas dans /usr —
        # à renseigner après vérification réelle sur la VM, cf. tâche #2).
        self.dossiers_lecture = list(dossiers_lecture)

    def executer(self, spec: SpecExperience) -> ResultatExperience:
        debut = time.monotonic()
        # dossier_sortie est le dossier de TRAVAIL (créé par nous, lecture-
        # écriture) — PAS le dossier --out des scripts banc/ (ceux-ci font
        # tous out.mkdir(exist_ok=False), donc --out doit être un sous-
        # dossier pas encore créé, jamais dossier_sortie lui-même).
        spec.dossier_sortie = Path(spec.dossier_sortie)
        spec.dossier_sortie.mkdir(parents=True, exist_ok=False)  # jamais d'écrasement
        # Protocole d'évidence (19/11/2026) : injecté dans le cwd de CHAQUE
        # exécution — un script qui veut attester ses phases/métriques/graines
        # fait `import _labo`. Son absence de l'évidence est un fait vérifiable
        # (verifier_experience), pas une erreur d'exécution.
        (spec.dossier_sortie / "_labo.py").write_text(LABO_MODULE, encoding="utf-8")
        for nom, contenu in (spec.fichiers or {}).items():
            if Path(nom).name != nom or not nom:
                raise ValueError(f"nom de fichier invalide : {nom!r}")
            (spec.dossier_sortie / nom).write_text(contenu, encoding="utf-8")

        args_script = []
        if spec.origine == "nouveau":
            script = spec.dossier_sortie / "_candidat.py"
            script.write_text(spec.code, encoding="utf-8")
            dossier_script = spec.dossier_sortie
            # 19/11/2026 : les paramètres sont transmis en arguments CLI pour
            # les deux origines — les exécutions multiples du plan
            # contractuel (témoins, valeurs contrastées) en dépendent.
            for cle, valeur in (spec.parametres or {}).items():
                args_script += [f"--{cle}", str(valeur)]
        else:
            script = Path(spec.script_path)
            dossier_script = script.parent
            # Convention vérifiée dans les 14 scripts banc/ existants :
            # --out <dossier neuf> est le seul argument commun et obligatoire.
            dossier_resultats = spec.dossier_sortie / "resultats"
            args_script = ["--out", str(dossier_resultats)]
            for cle, valeur in (spec.parametres or {}).items():
                args_script += [f"--{cle}", str(valeur)]

        env = {k: v for k, v in os.environ.items() if k in self.ENV_AUTORISE}
        # 20/11/2026 : _labo est injecté dans dossier_sortie, mais pour les
        # scripts banc (origine valide, le script vit dans banc/) sys.path[0]
        # pointe vers le répertoire DU SCRIPT, pas le cwd — `import _labo`
        # échouait (ModuleNotFoundError, vu sur protection_kv_durci). Le
        # PYTHONPATH rend le protocole d'évidence importable pour TOUTES les
        # origines, comme le promet le commentaire de l'injection.
        env["PYTHONPATH"] = str(spec.dossier_sortie) + (
            os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")

        cmd = ["bwrap",
               "--ro-bind", "/usr", "/usr",
               "--ro-bind", "/lib", "/lib",
               "--ro-bind-try", "/lib64", "/lib64",
               # /etc entier (pas seulement ld.so.cache) : sur Debian/Ubuntu,
               # libblas.so.3 passe par /etc/alternatives/... (vérifié le
               # 17/11/2026 — sans /etc, numpy échoue avec un message
               # trompeur "import depuis le répertoire source" qui masque
               # la vraie cause, liblapack/libblas introuvables). Aucun
               # secret dans /etc sur cette VM (les .env vivent sous
               # /home/ubuntu, jamais bindé) — risque accepté, pas un oubli.
               "--ro-bind", "/etc", "/etc",
               "--ro-bind", str(dossier_script), str(dossier_script)]
        for d in self.dossiers_lecture:
            cmd += ["--ro-bind", str(d), str(d)]
        if spec.dossier_etat is not None:
            # 09/12/2026 (prototypes A/B) : dossier DURABLE en lecture-
            # écriture pour les états appris — créé par le backend (jamais
            # par le code candidat), survivant entre exécutions. Chemin
            # ABSOLU inchangé (soumettre_candidature transmet ce même
            # chemin en paramètre --sauver-etat à son runner de confiance).
            spec.dossier_etat.mkdir(parents=True, exist_ok=True)
            cmd += ["--bind", str(spec.dossier_etat), str(spec.dossier_etat)]
        cmd += ["--bind", str(spec.dossier_sortie), str(spec.dossier_sortie),
                "--proc", "/proc", "--dev", "/dev",
                # --unshare-net RÉACTIVÉ le 09/12/2026 : le blocage du
                # 17/11 (bwrap: loopback: Failed RTM_NEWADDR — AppArmor
                # apparmor_restrict_unprivileged_userns) est levé par le
                # profil AppArmor bwrap posé ce jour-là — re-testé le
                # 09/12/2026 sur la VM : la résolution DNS échoue
                # proprement dans le netns (réseau coupé, exécution OK).
                # La denylist d'imports réseau reste en deuxième ligne de
                # défense (indépendante, cf. valider_code_candidat).
                "--unshare-net",
                "--unshare-user", "--unshare-pid", "--unshare-ipc",
                "--unshare-uts", "--unshare-cgroup",
                "--die-with-parent"]
        if spec.dossier_etat is not None:
            # 16/12/2026 (déblocage Q4, I2(g)) : lié EN PLUS sous un nom
            # littéral FIXE relatif au dossier de travail (<dossier_sortie>/
            # etat) — APRÈS le bind de dossier_sortie (l'ordre compte : le
            # point de montage doit déjà être visible dans l'espace de noms
            # bwrap). Le code candidat peut ainsi faire open("etat/<nom>")
            # en chemin PUREMENT littéral, accepté par valider_code_candidat
            # SANS aucune exception nouvelle dans le contrôle statique — le
            # bind absolu ci-dessus reste inchangé pour soumettre_candidature.
            (spec.dossier_sortie / "etat").mkdir(parents=True, exist_ok=True)
            cmd += ["--bind", str(spec.dossier_etat),
                    str(spec.dossier_sortie / "etat")]
        cmd += [
                # 09/12/2026 (prototypes) : script_principal ne s'applique
                # qu'à l'origine "nouveau" (le code candidat vit dans le
                # dossier de travail) ; origine "valide" exécute le banc.
                "python3", str(spec.script_principal
                               if spec.origine == "nouveau"
                               else script)] + args_script

        def limites():
            resource.setrlimit(resource.RLIMIT_CPU, (spec.timeout_s, spec.timeout_s))
            resource.setrlimit(resource.RLIMIT_AS,
                               (spec.memoire_mo * 1024 * 1024,
                                spec.memoire_mo * 1024 * 1024))

        try:
            resultat = subprocess.run(
                cmd, env=env, cwd=spec.dossier_sortie,
                capture_output=True, text=True,
                timeout=spec.timeout_s, preexec_fn=limites)
            ok = resultat.returncode == 0
            manifeste = ecrire_manifeste(spec.dossier_sortie) if ok else None
            return ResultatExperience(
                succes=ok, stdout=resultat.stdout, stderr=resultat.stderr,
                duree_s=time.monotonic() - debut,
                dossier_sortie=spec.dossier_sortie,
                sha256_manifeste=manifeste,
                raisons_echec=[] if ok else [resultat.stderr[-500:]])
        except subprocess.TimeoutExpired:
            return ResultatExperience(
                succes=False, stdout="", stderr="",
                duree_s=float(spec.timeout_s),
                dossier_sortie=spec.dossier_sortie,
                raisons_echec=[f"timeout dépassé ({spec.timeout_s}s)"])
        except FileNotFoundError as e:
            # bwrap absent (ex. environnement de développement local, pas
            # encore installé) — échec propre, jamais une exception non
            # rattrapée qui interromprait tout le tour du forum.
            return ResultatExperience(
                succes=False, stdout="", stderr="",
                duree_s=time.monotonic() - debut,
                dossier_sortie=spec.dossier_sortie,
                raisons_echec=[f"commande introuvable : {e}"])


# ---------------------------------------------------------------------------
# Contrat expérimental + vérification mécanique Niveau 2 (19/11/2026)
# ---------------------------------------------------------------------------
# Diagnostic Étape A : la seule notion de « réussite » qui existait était
# exit code 0, et aucune vérification ne portait sur le contenu scientifique
# du code généré. Ici : le contrat (10 points) devient une donnée, le
# protocole _labo produit une évidence horodatée, et verifier_experience
# compare les deux mécaniquement. Zéro LLM, zéro I/O hors des dossiers de
# résultats — même discipline que valider_code_candidat.

LABO_MODULE = '''"""_labo.py — protocole d'évidence du laboratoire, injecté par le bac à sable.

À utiliser dans le script d'expérience (import _labo) pour attester ce qui
s'est RÉELLEMENT passé à l'exécution : phases dans l'ordre, métriques et leur
moment, graines. Sans ces appels, verifier_experience ne peut pas valider la
structure de l'expérience (fail-closed) : un script qui n'atteste rien n'est
pas une expérience vérifiée. Écrit _labo_evidence.jsonl dans le répertoire
courant (une ligne JSON par événement, horodatée)."""
import json
import time


def _ecrire(entree):
    entree["t"] = time.time()
    with open("_labo_evidence.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entree, ensure_ascii=False) + "\\n")


def phase(nom):
    """Déclare qu'une phase expérimentale commence MAINTENANT (ordre réel)."""
    _ecrire({"type": "phase", "nom": nom})


def metrique(nom, valeur):
    """Déclare la valeur d'une métrique au moment où elle est mesurée."""
    _ecrire({"type": "metrique", "nom": nom, "valeur": valeur})


def graine(valeur):
    """Déclare la graine aléatoire de l'exécution (comparabilité des témoins)."""
    _ecrire({"type": "graine", "valeur": valeur})


def parametre(nom, valeur):
    """Déclare la valeur effective d'un paramètre de l'exécution."""
    _ecrire({"type": "parametre", "nom": nom, "valeur": str(valeur)})


def serie(nom, valeurs, cibles=None):
    """Archive une SÉRIE de valeurs au moment où elle est produite (ex.
    prédictions par exemple : valeurs=y_pred, cibles=y_vrai). Écrit
    _labo_series.jsonl dans le répertoire courant — c'est le SEUL artefact
    qui permet de vérifier l'IDENTITÉ des prédictions par exemple : une MSE
    agrégée ne suffit jamais (I5 des missions). valeurs et cibles doivent
    être JSON-sérialisables (nombres ou listes de nombres)."""
    entree = {"type": "serie", "nom": nom, "valeurs": valeurs}
    if cibles is not None:
        entree["cibles"] = cibles
    entree["t"] = time.time()
    with open("_labo_series.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entree, ensure_ascii=False) + "\\n")
'''

CHAMPS_CONTRAT = {
    "phenomene": str,
    "variables_manipulees": list,
    "variables_controlees": list,
    "phases": list,
    "temoins": list,
    "metriques": list,
    "predictions_falsifiables": list,
    "criteres_validite": list,
    "criteres_soutien": list,
    "criteres_refutation": list,
    "criteres_ouverte": list,
}

_RE_MOMENT = re.compile(r"^(avant|apres)_(.+)$")

STATUT_EXPERIENCE_VALIDE = "EXPERIMENT_VALID"
STATUT_EXPERIENCE_INVALIDE = "EXPERIMENT_INVALID"
STATUT_EXECUTE_NON_VERIFIE = "EXECUTED_UNVALIDATED"


def _noms_metriques(contrat):
    """Noms des métriques déclarées (entrées valides seulement)."""
    return [m["nom"] for m in contrat.get("metriques") or []
            if isinstance(m, dict) and m.get("nom")]


def _prediction_reliee(prediction, noms_metriques):
    """Prédicat UNIQUE (30/11/2026) partagé par valider_contrat (avant
    développement) et verifier_experience (contrôle 7, après exécution) :
    une prédiction est reliée si son texte contient le nom EXACT d'au moins
    une métrique déclarée. Lexical par construction — « elle tombe sous… »
    (anaphore de la prédiction précédente, 076 8e tentative) n'est pas relié."""
    return isinstance(prediction, str) and any(
        nom in prediction for nom in noms_metriques)


def valider_contrat(contrat):
    """Contrôle de complétude des 10 points AVANT développement. Fail-closed :
    un contrat incomplet est refusé avec la liste des manques — l'agent le
    complète, jamais un contrat implicite n'est deviné à sa place.

    30/11/2026 (076, 8e tentative, exp 233) : tout défaut entièrement
    déterminé par le CONTRAT SEUL — qui ferait de toute façon bloquer le
    vérificateur après 15-30 min de dev-agent et une série d'exécutions —
    est refusé ICI, sans consommer de soumission : poids_concernes en prose
    (itéré caractère par caractère : 100+ BLOQUE sur des « poids » 't',
    'u', 's'…), prédiction qui ne nomme aucune métrique déclarée. Aucune
    contrainte nouvelle : chaque refus avancé correspond à un BLOQUE
    certain du vérificateur."""
    if not isinstance(contrat, dict):
        return False, ["le contrat doit être un objet JSON"]
    defauts = []
    for champ, type_attendu in CHAMPS_CONTRAT.items():
        valeur = contrat.get(champ)
        if valeur is None or valeur == "":
            defauts.append(f"champ {champ} manquant ou vide")
        elif type_attendu is list and not isinstance(valeur, list):
            # 07/12/2026 (mission 175, DECISION ARRET du labo) : le message
            # « manquant ou vide » mentait quand le champ était PRÉSENT mais
            # du mauvais type (chaîne au lieu de liste) — 3 refus
            # incompréhensibles, le labo a conclu à un défaut d'interface.
            # Message honnête : dire le type reçu et le type attendu.
            defauts.append(
                f"champ {champ} : attendu une LISTE de chaînes (entre "
                f"crochets, une par critère), reçu un(e) "
                f"{type(valeur).__name__} — ex. {champ}: [\"critère 1\"]")
    for i, v in enumerate(contrat.get("variables_manipulees", [])):
        if not isinstance(v, dict) or not v.get("nom"):
            defauts.append(f"variables_manipulees[{i}] : 'nom' requis")
        elif not isinstance(v.get("valeurs"), list) or len(v["valeurs"]) < 2:
            defauts.append(f"variable {v['nom']} : 'valeurs' doit lister au "
                           f"moins 2 valeurs contrastées")
    for i, p in enumerate(contrat.get("phases", [])):
        if not isinstance(p, dict) or not p.get("nom"):
            defauts.append(f"phases[{i}] : 'nom' requis (ordre déclaré par la "
                           f"position dans la liste)")
        elif p.get("poids_concernes") is not None and (
                not isinstance(p["poids_concernes"], list)
                or not all(isinstance(n, str) and n.isidentifier()
                           for n in p["poids_concernes"])):
            # Le contrôle apprentissage_reel compte les réécritures de ces
            # noms EXACTS dans l'AST (identifiants Python simples) : une
            # phrase, ou une entrée qui n'est pas un identifiant, échoue à
            # coup sûr — et une chaîne était itérée caractère par caractère.
            defauts.append(
                f"phase {p['nom']!r} : poids_concernes doit être une LISTE de "
                f"noms de variables Python du code (ex. [\"W\", \"b\"]) que le "
                f"vérificateur exige réécrites pendant la phase — ou [] pour "
                f"n'en déclarer aucun ; reçu {p['poids_concernes']!r}")
    for i, t in enumerate(contrat.get("temoins", [])):
        if not isinstance(t, dict) or not t.get("nom"):
            defauts.append(f"temoins[{i}] : 'nom' requis")
    for i, m in enumerate(contrat.get("metriques", [])):
        if not isinstance(m, dict) or not m.get("nom"):
            defauts.append(f"metriques[{i}] : 'nom' requis")
        elif not m.get("moment"):
            defauts.append(f"métrique {m.get('nom', i)} : 'moment' requis "
                           f"(avant_phase_X / apres_phase_X / fin_experience)")
    if not contrat.get("metriques"):
        defauts.append("champ metriques vide : au moins une métrique mesurable "
                       "est requise pour une expérience")
    noms_metriques = _noms_metriques(contrat)
    if noms_metriques and isinstance(contrat.get("predictions_falsifiables"), list):
        for i, pred in enumerate(contrat["predictions_falsifiables"]):
            if not _prediction_reliee(pred, noms_metriques):
                defauts.append(
                    f"prédiction [{i}] ne nomme aucune métrique déclarée "
                    f"({', '.join(noms_metriques)}) : chaque prédiction doit "
                    f"citer le nom EXACT de la métrique qu'elle teste (« elle », "
                    f"« sinon » ne suffisent pas) — sinon le vérificateur la "
                    f"bloque après exécution (« non reliée à une métrique "
                    f"déclarée ») ; reçu {str(pred)[:120]!r}")
    if not contrat.get("temoins"):
        defauts.append("champ temoins vide : au moins une condition témoin est "
                       "requise (sans comparaison, aucune conclusion possible)")
    if "archive_predictions" in contrat and not isinstance(
            contrat["archive_predictions"], bool):
        defauts.append("champ archive_predictions : booléen attendu (true = "
                       "chaque exécution archive la série « predictions » via "
                       "_labo.serie, exigée par le vérificateur)")
    return (len(defauts) == 0), defauts


def _signature_argparse_lancabilite(code):
    """Lecture AST des arguments argparse pour la vérification de lancabilité :
    pour chaque add_argument, renvoie les noms déclarés (littéraux seulement),
    si l'argument est REQUIS au lancement, et la liste des options longues
    (--x) utilisables via la transmission CLI. Renvoie None si l'analyse ne
    peut pas être certaine (noms dynamiques, code non analysable) — dans ce
    cas NE PAS bloquer : seule une preuve certaine autorise un refus."""
    try:
        arbre = ast.parse(code)
    except SyntaxError:
        return None
    arguments = []  # {"noms": [...], "requis": bool, "longs": [...], "positionnel": bool}
    for noeud in ast.walk(arbre):
        if not (isinstance(noeud, ast.Call) and isinstance(noeud.func, ast.Attribute)
                and noeud.func.attr == "add_argument"):
            continue
        if not noeud.args:
            continue
        noms = []
        for a in noeud.args:
            if isinstance(a, ast.Constant) and isinstance(a.value, str):
                noms.append(a.value)
            else:
                return None  # nom non littéral : analyse incertaine, ne pas bloquer
        if not noms:
            continue
        kwargs = {kw.arg: kw.value for kw in noeud.keywords}
        requis_explicite = bool(getattr(kwargs.get("required"), "value", False))
        a_defaut = "default" in kwargs
        action = getattr(kwargs.get("action"), "value", None)
        nargs = getattr(kwargs.get("nargs"), "value", None)
        positionnel = not any(n.startswith("-") for n in noms)
        # Un argument optionnel SANS default et SANS required=True n'est PAS
        # requis par argparse (vaut None) — on ne bloque jamais sur ce cas.
        requis = requis_explicite or (
            positionnel and nargs not in ("?", "*") and not a_defaut)
        longs = [n[2:] for n in noms if n.startswith("--")]
        arguments.append({"noms": noms, "requis": requis,
                          "longs": longs, "positionnel": positionnel})
    return arguments


def verifier_lancabilite_plan(code, plan, fournis_automatiques=()):
    """Vérification PRÉALABLE (mission 014) qu'aucune exécution du plan
    n'échouera mécaniquement à l'interface argparse — le défaut exact des
    10/10 échecs de la mission 013 (arguments requis vs exécution principale
    lancée avec {}) et des « unrecognized arguments » (paramètre du plan
    absent du script) :

    1. chaque argument REQUIS du script est fourni par les paramètres de
       CHAQUE exécution (plus ceux fournis automatiquement par l'outil) ;
    2. chaque paramètre fourni correspond à une option longue (--x)
       réellement déclarée par le script.

    Ne bloque que sur preuve certaine : signature argparse illisible (noms
    dynamiques) → indecidable=True et l'appelant laisse exécuter. Renvoie
    (ok, raisons, indecidable)."""
    signature = _signature_argparse_lancabilite(code)
    if signature is None:
        return True, [], True
    if not signature:
        # Aucun argparse : un plan sans paramètres démarre ; tout paramètre
        # fourni serait refusé par python (unrecognized arguments).
        raisons = []
        for i, p in enumerate(plan):
            if p:
                raisons.append(
                    f"exécution {i} fournit {sorted(p)} mais le script ne "
                    f"déclare AUCUN argument argparse")
        return (not raisons), raisons, False
    requis_longs = sorted({l for a in signature if a["requis"] for l in a["longs"]})
    tous_longs = {l for a in signature for l in a["longs"]}
    requis_positionnels = [a["noms"][0] for a in signature
                           if a["requis"] and a["positionnel"]]
    raisons = []
    if requis_positionnels:
        # La transmission ne fournit QUE des --option valeur : un positionnel
        # requis ne peut JAMAIS être satisfait par cette interface.
        raisons.append(
            f"le script déclare l'argument positionnel requis "
            f"{'« ' + requis_positionnels[0] + ' »'}"
            + (f" (et {len(requis_positionnels) - 1} autre(s))"
               if len(requis_positionnels) > 1 else "")
            + " — la transmission ne fournit que des --option valeur : "
              "le déclarer en option longue (--x) avec default")
    for i, p in enumerate(plan):
        fournis = set((fournis_automatiques or ())) | set(p or {})
        manquants = sorted(set(requis_longs) - fournis)
        inconnus = sorted(set(p or {}) - tous_longs)
        etiquette = "l'exécution principale" if i == 0 else f"l'exécution {i} {p}"
        if manquants:
            raisons.append(
                f"{etiquette} ne fournit pas le(s) argument(s) requis "
                f"{', '.join('--' + m for m in manquants)} — donner un default "
                f"à chacun ou les fournir dans CHAQUE exécution du plan")
        if inconnus:
            raisons.append(
                f"{etiquette} fournit {', '.join('--' + u for u in inconnus)}"
                + f" que le script ne déclare pas en option longue — "
                  f"options réelles : {sorted(tous_longs) or '(aucune)'}")
    return (not raisons), raisons, False


def _nom_racine_subscript(noeud):
    """Nom racine d'une cible en indice (blocs[i][cle] -> 'blocs').
    15/12/2026 (mission 325, exp 385) : le compteur ne voyait que
    `d[k] -= ...` (valeur = Name) et manquait les sous-indices IMBRIQUÉS
    `blocs[i][cle] -= ...` -> faux BLOQUE apprentissage_reel sur 'blocs'."""
    while isinstance(noeud, ast.Subscript):
        noeud = noeud.value
    return noeud.id if isinstance(noeud, ast.Name) else None


def _nom_racine_cible(noeud):
    """Nom racine d'une cible d'écriture quelconque : indices ET attributs,
    imbriqués (`modele.blocs[i].weight` -> 'modele'). 17/12/2026 (exp 388,
    391) : une écriture d'ATTRIBUT (`tok_emb.weight -= ...`) modifie bien
    l'objet nommé mais n'était comptée nulle part -> faux BLOQUE."""
    while isinstance(noeud, (ast.Subscript, ast.Attribute)):
        noeud = noeud.value
    return noeud.id if isinstance(noeud, ast.Name) else None


def _fonctions_ecrivant_parametres(arbre):
    """17/12/2026 (exp 391) : le contrôle d'apprentissage est LEXICAL — une
    écriture déléguée à une fonction utilitaire (`def inserer(table, ...):
    table[k] = v` appelée avec `inserer(table_rapide, ...)`) ne portait le nom
    déclaré NULLE PART, d'où un faux BLOQUE « l'apprentissage déclaré n'a pas
    lieu » sur du code pourtant correct (4e récidive de cette classe).

    Renvoie {nom_fonction: (params, params_dont_le_CONTENU_est_modifié)} —
    seules les écritures d'indice, d'attribut et les `+=` comptent : une
    assignation simple du paramètre (`table = {}`) rebind le nom local et ne
    modifie PAS l'objet de l'appelant, elle ne crédite donc rien."""
    resultat = {}
    for noeud in ast.walk(arbre):
        if not isinstance(noeud, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        a = noeud.args
        params = [p.arg for p in
                  (getattr(a, "posonlyargs", []) + a.args + a.kwonlyargs)]
        ecrits = set()
        for sous in ast.walk(noeud):
            if isinstance(sous, ast.Assign):
                cibles = sous.targets
            elif isinstance(sous, ast.AugAssign):
                cibles = [sous.target]
            else:
                continue
            for cible in cibles:
                if isinstance(cible, ast.Name):
                    continue  # rebind local : ne modifie pas l'objet appelant
                racine = _nom_racine_cible(cible)
                if racine in params:
                    ecrits.add(racine)
        if ecrits:
            resultat[noeud.name] = (params, ecrits)
    return resultat


def _analyse_ast_experience(code):
    """Statique (jamais exécuté) : ce que le code fait réellement aux noms —
    écritures par nom (assignation directe, écriture d'indice, +=), attributs
    lus sur `args`, flags argparse déclarés. Limite documentée : l'analyse est
    lexicale, deux variables homonymes dans deux fonctions distinctes sont
    fusionnées — un nom écrit ailleurs « crédite » l'autre fonction."""
    try:
        arbre = ast.parse(code)
    except SyntaxError:
        return {"erreur": "code non parsable"}
    assignations = collections.Counter()
    ecritures_indice = collections.Counter()
    ecritures_attribut = collections.Counter()
    ecritures_deleguees = collections.Counter()
    aug = collections.Counter()
    args_lus = set()
    flags = set()
    fonctions_ecrivantes = _fonctions_ecrivant_parametres(arbre)

    for noeud in ast.walk(arbre):
        if isinstance(noeud, ast.Assign):
            for cible in noeud.targets:
                for sous in ast.walk(cible):
                    if isinstance(sous, ast.Name) and isinstance(sous.ctx, ast.Store):
                        assignations[sous.id] += 1
                    elif (isinstance(sous, ast.Subscript)
                          and isinstance(sous.ctx, ast.Store)):
                        racine = _nom_racine_subscript(sous.value)
                        if racine:
                            ecritures_indice[racine] += 1
                    elif (isinstance(sous, ast.Attribute)
                          and isinstance(sous.ctx, ast.Store)):
                        racine = _nom_racine_cible(sous.value)
                        if racine:
                            ecritures_attribut[racine] += 1
        elif isinstance(noeud, ast.AugAssign):
            if isinstance(noeud.target, ast.Name):
                aug[noeud.target.id] += 1
            elif isinstance(noeud.target, ast.Subscript):
                racine = _nom_racine_subscript(noeud.target.value)
                if racine:
                    ecritures_indice[racine] += 1
            elif isinstance(noeud.target, ast.Attribute):
                racine = _nom_racine_cible(noeud.target.value)
                if racine:
                    ecritures_attribut[racine] += 1
        elif (isinstance(noeud, ast.Attribute)
              and isinstance(noeud.value, ast.Name)
              and noeud.value.id == "args"
              and isinstance(noeud.ctx, ast.Load)):
            args_lus.add(noeud.attr)
        elif isinstance(noeud, ast.Call):
            f = noeud.func
            if (isinstance(f, ast.Attribute) and f.attr == "add_argument"
                    and noeud.args):
                a0 = noeud.args[0]
                if (isinstance(a0, ast.Constant) and isinstance(a0.value, str)
                        and a0.value.startswith("--")):
                    flags.add(a0.value.lstrip("-"))
            # 17/12/2026 (exp 391) : écriture DÉLÉGUÉE — un nom passé à une
            # fonction locale qui modifie le contenu de ce paramètre est
            # réellement modifié, même si son nom n'apparaît dans aucune
            # cible d'affectation.
            elif isinstance(f, ast.Name) and f.id in fonctions_ecrivantes:
                params, ecrits = fonctions_ecrivantes[f.id]
                for i, argument in enumerate(noeud.args):
                    if (isinstance(argument, ast.Name) and i < len(params)
                            and params[i] in ecrits):
                        ecritures_deleguees[argument.id] += 1
                for kw in noeud.keywords:
                    if (kw.arg in ecrits and isinstance(kw.value, ast.Name)):
                        ecritures_deleguees[kw.value.id] += 1
    return {"assignations": dict(assignations),
            "ecritures_indice": dict(ecritures_indice),
            "ecritures_attribut": dict(ecritures_attribut),
            "ecritures_deleguees": dict(ecritures_deleguees),
            "aug": dict(aug),
            "args_lus": args_lus,
            "flags": flags}


def _lire_evidence(dossier):
    """Événements horodatés du protocole _labo (liste dans l'ordre
    d'écriture), [] si le script n'a rien attesté."""
    chemin = Path(dossier) / "_labo_evidence.jsonl"
    if not chemin.is_file():
        return []
    evenements = []
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        ligne = ligne.strip()
        if not ligne:
            continue
        try:
            evenements.append(json.loads(ligne))
        except json.JSONDecodeError:
            continue
    return evenements


def enregistrements_metrics(contenu):
    """Lecteur d'enregistrements UNIQUE d'un metrics.json (30/11/2026, exp
    234), partagé par le vérificateur, l'inventaire et lire_resultats.
    Formats reconnus : dict avec « conditions »/« records » (format canonique
    66-69, prioritaire, comportement inchangé) ; sinon la PLUS LONGUE liste
    de dicts sous une clé racine (« lignes », « medianes »… — exp 234 : 96
    lignes par graine contre 12 médianes) ; liste nue de dicts à la racine
    (format 073bis). Renvoie (clé, enregistrements), ou (None, None).
    Avant ce lecteur, seuls conditions/records étaient compris : un
    metrics.json par lignes, parfaitement exploitable, donnait « métrique
    absente des artefacts » au vérificateur et « 0 enregistrement » aux
    agents — la leçon 073bis avait été corrigée côté banc, jamais pour le
    code des dev-agents, à qui aucun format n'est imposé."""
    if isinstance(contenu, list):
        recs = [r for r in contenu if isinstance(r, dict)]
        return ("(racine)", recs) if recs else (None, None)
    if not isinstance(contenu, dict):
        return None, None
    for cle in ("conditions", "records"):
        valeur = contenu.get(cle)
        if isinstance(valeur, list) and valeur and isinstance(valeur[0], dict):
            return cle, valeur
    candidats = sorted(
        ((len(v), cle) for cle, v in contenu.items()
         if isinstance(v, list) and v and all(isinstance(x, dict) for x in v)),
        key=lambda t: (-t[0], t[1]))
    if not candidats:
        return None, None
    return candidats[0][1], contenu[candidats[0][1]]


def _colonnes_metriques(contenu):
    """{nom: valeur} d'un metrics.json pour le vérificateur : les clés
    racine d'un dict (format canonique, elles priment) + les colonnes
    {nom: [valeurs]} de TOUTES les listes d'enregistrements (racine ou sous
    une clé racine). Une métrique est « archivée » dès que son nom figure
    réellement dans le fichier — jamais devinée."""
    colonnes = {}
    if isinstance(contenu, list):
        listes = [contenu]
    elif isinstance(contenu, dict):
        listes = [v for v in contenu.values() if isinstance(v, list)]
    else:
        return colonnes
    for liste in listes:
        for ligne in liste:
            if isinstance(ligne, dict):
                for cle, valeur in ligne.items():
                    colonnes.setdefault(cle, []).append(valeur)
    if isinstance(contenu, dict):
        colonnes.update(contenu)
    return colonnes


def _metriques_des_artefacts(dossier):
    """{nom: valeur} lus dans metrics.json / metrics_*.json du dossier —
    les artefacts archivés (sha256_manifeste), pas l'évidence seule.
    30/11/2026 : les enregistrements par lignes sont lus aussi
    (_colonnes_metriques) — avant, seules les clés racine d'un dict."""
    trouve = {}
    # rglob : les scripts banc/ écrivent leurs artefacts dans un sous-dossier
    # --out (resultats/), les scripts nouveaux dans le dossier courant.
    for chemin in Path(dossier).rglob("metrics*.json"):
        try:
            contenu = json.loads(chemin.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            continue
        trouve.update(_colonnes_metriques(contenu))
    return trouve


def _position_evenement(evenements, type_evenement, nom):
    for i, e in enumerate(evenements):
        if e.get("type") == type_evenement and e.get("nom") == nom:
            return i
    return None


def _executions_reussies(executions):
    return [e for e in executions if e.get("succes")]


def verifier_experience(contrat, dossier_principal, code, executions):
    """Vérification mécanique Niveau 2 (19/11/2026) : compare le contrat
    déclaré à ce que le code fait (AST) et à ce que l'exécution a attesté
    (_labo) et produit (artefacts). Déterministe, zéro LLM. Renvoie
    {"statut": EXPERIMENT_VALID|EXPERIMENT_INVALID, "controles": [...],
     "executions": [...]} — un seul contrôle BLOQUE suffit à rendre
    l'expérience INVALID : une exécution techniquement réussie n'est JAMAIS
    validée par défaut, elle doit prouver chaque élément du contrat.

    executions : liste de {"parametres": {...}, "dossier": Path,
    "succes": bool, "sha256_manifeste": str, "principal": bool}."""
    controles = []

    def ajout(nom, resultat, detail):
        controles.append({"nom": nom, "resultat": resultat, "detail": detail})

    principal = next((e for e in executions if e.get("principal")), None)
    if principal is None and executions:
        principal = executions[0]
    statique = _analyse_ast_experience(code or "")

    if principal is None or not principal.get("succes"):
        ajout("execution_principale", "BLOQUE",
              "aucune exécution principale réussie — la vérification de "
              "validité ne peut pas commencer")
        return {"statut": STATUT_EXPERIENCE_INVALIDE, "controles": controles,
                "executions": executions}
    if "erreur" in statique:
        ajout("analyse_statique", "BLOQUE", statique["erreur"])
        return {"statut": STATUT_EXPERIENCE_INVALIDE, "controles": controles,
                "executions": executions}

    evenements = _lire_evidence(principal["dossier"])
    artefacts_principal = _metriques_des_artefacts(principal["dossier"])

    # --- 1. Phases : réellement attestées, dans l'ordre déclaré ---
    phases = contrat.get("phases") or []
    if phases:
        positions = [(_position_evenement(evenements, "phase", p["nom"]), p)
                     for p in phases]
        if all(pos is None for pos, _ in positions):
            ajout("phases", "BLOQUE",
                  "aucune phase attestée dans l'évidence d'exécution — le "
                  "script n'utilise pas le protocole _labo (import _labo ; "
                  "_labo.phase('nom')) donc son déroulement séquentiel est "
                  "invérifiable")
        else:
            precedente = -1
            defaut_ordre = None
            for pos, p in positions:
                if pos is None:
                    ajout("phases", "BLOQUE",
                          f"phase {p['nom']!r} absente de l'évidence "
                          f"d'exécution (déclarée dans le contrat)")
                    defaut_ordre = "trouve"
                    break
                if pos <= precedente:
                    ajout("phases", "BLOQUE",
                          f"phase {p['nom']!r} attestée avant la phase "
                          f"précédente — l'ordre réel ne respecte pas le "
                          f"contrat")
                    defaut_ordre = "trouve"
                    break
                precedente = pos
            if defaut_ordre is None:
                ajout("phases", "OK",
                      f"{len(phases)} phase(s) attestée(s) dans l'ordre déclaré")
    else:
        ajout("phases", "OK", "contrat sans phases séquentielles déclarées")

    # --- 2. Apprentissage réel : les poids déclarés sont-ils modifiés ? ---
    for p in phases:
        if isinstance(p.get("poids_concernes"), str):
            # 30/11/2026 (exp 233) : une phrase était itérée caractère par
            # caractère (100+ BLOQUE illisibles sur 't', 'u', 's'…). Refusée
            # en amont par valider_contrat ; ici, un seul BLOQUE explicite
            # pour les contrats enregistrés avant ce contrôle.
            ajout("apprentissage_reel", "BLOQUE",
                  f"phase {p['nom']!r} : poids_concernes est une phrase "
                  f"({p['poids_concernes'][:80]!r}), pas une liste de noms de "
                  f"variables — l'apprentissage déclaré est invérifiable")
            continue
        for nom in p.get("poids_concernes") or []:
            ecritures = (statique["assignations"].get(nom, 0)
                         + statique["ecritures_indice"].get(nom, 0)
                         + statique.get("ecritures_attribut", {}).get(nom, 0)
                         + statique.get("ecritures_deleguees", {}).get(nom, 0)
                         + statique["aug"].get(nom, 0))
            if ecritures <= 1:
                ajout("apprentissage_reel", "BLOQUE",
                      f"poids {nom!r} (déclaré appris en phase "
                      f"{p['nom']!r}) n'est jamais modifié après son "
                      f"initialisation dans le code — l'apprentissage "
                      f"déclaré n'a pas lieu")
    if not any("poids_concernes" in p for p in phases):
        ajout("apprentissage_reel", "OK",
              "aucun poids à entraîner déclaré dans le contrat")

    # --- 3. Variables manipulées : flag CLI déclaré ET réellement lu ---
    for v in contrat.get("variables_manipulees") or []:
        nom = v["nom"]
        if nom not in statique["flags"]:
            ajout("variables_manipulees", "BLOQUE",
                  f"variable {nom!r} : aucun argument CLI --{nom} déclaré "
                  f"(argparse) — le contraste n'est pas paramétrable")
        elif nom not in statique["args_lus"]:
            ajout("variables_manipulees", "BLOQUE",
                  f"variable {nom!r} : --{nom} déclaré mais jamais lu "
                  f"(args.{nom}) — paramètre mort, le contraste ne peut "
                  f"rien montrer")
        else:
            ajout("variables_manipulees", "OK",
                  f"variable {nom!r} paramétrable et lue")
    if not contrat.get("variables_manipulees"):
        ajout("variables_manipulees", "OK",
              "aucune variable manipulée déclarée")

    # --- 4. Témoins : réellement exécutés, comparables ---
    reussies = _executions_reussies(executions)
    for t in contrat.get("temoins") or []:
        if t.get("parametre") and t.get("valeur") is not None:
            execute = any(
                e.get("parametres", {}).get(t["parametre"]) == t["valeur"]
                for e in reussies)
            if not execute:
                ajout("temoins", "BLOQUE",
                      f"témoin {t['nom']!r} ({t['parametre']}={t['valeur']!r}) "
                      f"non exécuté — un témoin nommé dans le contrat mais "
                      f"jamais exécuté n'est pas une comparaison")
            else:
                ajout("temoins", "OK",
                      f"témoin {t['nom']!r} exécuté "
                      f"({t['parametre']}={t['valeur']!r})")
        else:
            ajout("temoins", "SIGNAL",
                  f"témoin {t['nom']!r} déclaré sans forme mécanique "
                  f"(parametre+valeur) — ne compte pas comme comparaison "
                  f"exécutable")
    graines = {}
    for e in reussies:
        ev = _lire_evidence(e["dossier"])
        for evt in ev:
            if evt.get("type") == "graine":
                graines.setdefault(e["dossier"], evt.get("valeur"))
    graine_principale = graines.get(principal["dossier"]) if principal else None
    if graines and graine_principale is not None:
        differentes = [str(d) for d, g in graines.items()
                       if g != graine_principale and d != principal["dossier"]]
        if differentes:
            ajout("comparabilite_temoins", "SIGNAL",
                  f"{len(differentes)} exécution(s) témoin avec graine "
                  f"différente de l'exécution principale — comparaison non "
                  f"directement appariée")
        else:
            ajout("comparabilite_temoins", "OK",
                  "graines appariées entre exécutions")
    else:
        ajout("comparabilite_temoins", "OK",
              "graines non attestées (protocole _labo non utilisé pour la "
              "graine) — comparabilité non vérifiée, déclarée telle quelle")

    # --- 5. Métriques : mesurées au moment déclaré ET dans un artefact ---
    # 19/11/2026 (renforcé pour Étape C) : « apres_phase1 » exige une mesure
    # attestée ENTRE la fin de phase1 et le début de la phase suivante
    # déclarée — une unique mesure de fin d'exécution ne satisfait PAS un
    # moment intermédiaire (défaut 63/011-B : pas de ligne de base avant
    # l'intervention, ou mesure prise au mauvais moment).
    for m in contrat.get("metriques") or []:
        nom = m["nom"]
        moment = m.get("moment", "")
        positions_metrique = [i for i, evt in enumerate(evenements)
                              if evt.get("type") == "metrique"
                              and evt.get("nom") == nom]
        dans_artefact = nom in artefacts_principal
        if not positions_metrique and not dans_artefact:
            ajout("metriques", "BLOQUE",
                  f"métrique {nom!r} jamais mesurée : absente de l'évidence "
                  f"ET des artefacts (metrics.json)")
            continue
        if not dans_artefact:
            ajout("metriques", "BLOQUE",
                  f"métrique {nom!r} attestée en évidence mais absente des "
                  f"artefacts fichiers (metrics.json) — un résultat sans "
                  f"fichier de preuve archivé n'est pas vérifiable")
            continue
        if not positions_metrique:
            ajout("metriques", "SIGNAL",
                  f"métrique {nom!r} présente dans metrics.json mais sans "
                  f"évidence de moment (pas d'appel _labo.metrique) — le "
                  f"moment déclaré ({moment}) est invérifiable")
            continue
        m_apres = _RE_MOMENT.match(moment or "")
        if not m_apres:
            ajout("metriques", "OK",
                  f"métrique {nom!r} attestée (moment déclaré : "
                  f"{moment or 'non précisé'}) et archivée")
            continue
        sens, phase_nom = m_apres.group(1), m_apres.group(2)
        pos_phase = _position_evenement(evenements, "phase", phase_nom)
        if pos_phase is None:
            ajout("metriques", "BLOQUE",
                  f"métrique {nom!r} : phase de référence {phase_nom!r} "
                  f"absente de l'évidence — le moment déclaré ({moment}) "
                  f"est invérifiable")
            continue
        if sens == "apres":
            borne_haute = None
            idx_phase = next((i for i, p in enumerate(phases)
                              if p["nom"] == phase_nom), None)
            if idx_phase is not None and idx_phase + 1 < len(phases):
                borne_haute = _position_evenement(
                    evenements, "phase", phases[idx_phase + 1]["nom"])
            ok_positions = [p for p in positions_metrique
                            if p > pos_phase
                            and (borne_haute is None or p < borne_haute)]
            if not ok_positions:
                ajout("metriques", "BLOQUE",
                      f"métrique {nom!r} : aucune mesure attestée au moment "
                      f"déclaré ({moment}) — toutes ses mesures sont AVANT "
                      f"la phase {phase_nom!r} ou après la phase suivante "
                      f"(ligne de base intermédiaire absente)")
                continue
        else:  # avant
            ok_positions = [p for p in positions_metrique if p < pos_phase]
            if not ok_positions:
                ajout("metriques", "BLOQUE",
                      f"métrique {nom!r} : aucune mesure attestée AVANT la "
                      f"phase {phase_nom!r} alors que le contrat la déclare "
                      f"'avant_{phase_nom}'")
                continue
        ajout("metriques", "OK",
              f"métrique {nom!r} mesurée au moment déclaré "
              f"({moment}) et archivée")
    if not contrat.get("metriques"):
        ajout("metriques", "OK", "aucune métrique déclarée")

    # --- 6. Discrimination des variables manipulées (exécutions multiples) ---
    for v in contrat.get("variables_manipulees") or []:
        nom = v["nom"]
        valeurs = v.get("valeurs") or []
        executions_var = {}
        for e in reussies:
            val = e.get("parametres", {}).get(nom)
            if val is not None:
                executions_var.setdefault(val, e)
        manquantes = [val for val in valeurs if val not in executions_var]
        if manquantes:
            ajout("discrimination", "BLOQUE",
                  f"variable {nom!r} : valeur(s) {manquantes} déclarée(s) "
                  f"dans le contrat mais non exécutée(s)")
            continue
        identiques_partout = True
        for m in contrat.get("metriques") or []:
            vals = []
            for val in valeurs:
                e = executions_var[val]
                ev = _lire_evidence(e["dossier"])
                trouve = next((evt.get("valeur")
                               for evt in ev
                               if evt.get("type") == "metrique"
                               and evt.get("nom") == m["nom"]), None)
                if trouve is None:
                    trouve = _metriques_des_artefacts(e["dossier"]).get(m["nom"])
                vals.append(trouve)
            if len(set(map(str, vals))) > 1 or any(v is None for v in vals):
                identiques_partout = False
        if identiques_partout:
            ajout("discrimination", "SIGNAL",
                  f"variable {nom!r} : toutes les valeurs contrastées "
                  f"donnent des métriques identiques — paramètre sans effet "
                  f"mesurable : explication requise (résultat négatif "
                  f"possible, ou code mort résiduel à construire un test "
                  f"pour trancher)")
        else:
            ajout("discrimination", "OK",
                  f"variable {nom!r} : les valeurs contrastées produisent "
                  f"des résultats distincts")
    if not contrat.get("variables_manipulees"):
        ajout("discrimination", "OK",
              "aucune variable manipulée à discriminer")

    # --- 7. Prédictions falsifiables : reliées aux métriques déclarées ---
    noms_metriques = _noms_metriques(contrat)
    for i, pred in enumerate(contrat.get("predictions_falsifiables") or []):
        if not _prediction_reliee(pred, noms_metriques):
            ajout("predictions", "BLOQUE",
                  f"prédiction [{i}] non reliée à une métrique déclarée du "
                  f"contrat — elle n'est pas testable par cette expérience")
    if contrat.get("predictions_falsifiables"):
        if not any(c["nom"] == "predictions" and c["resultat"] == "BLOQUE"
                   for c in controles):
            ajout("predictions", "OK",
                  "prédictions reliées aux métriques déclarées")
    else:
        ajout("predictions", "BLOQUE",
              "aucune prédiction falsifiable déclarée")

    # --- 8. Séries archivées (20/11/2026, reprise 017-SC) : si le contrat
    # déclare archive_predictions, CHAQUE exécution réussie (principale et
    # témoins) doit avoir archivé au moins une série « predictions » non vide
    # via _labo.serie — sans cela, l'identité des prédictions par exemple
    # reste structurellement invérifiable (lacune réelle des expériences
    # 66-69 : seules des MSE scalaires étaient archivées).
    if contrat.get("archive_predictions"):
        def _series(dossier):
            chemin = Path(dossier) / "_labo_series.jsonl"
            if not chemin.is_file():
                return []
            try:
                return [json.loads(l) for l in
                        chemin.read_text(encoding="utf-8").splitlines() if l.strip()]
            except (OSError, json.JSONDecodeError):
                return []
        manque_series = []
        for e in reussies:
            series = _series(e["dossier"])
            ok = any(s.get("type") == "serie" and s.get("nom") == "predictions"
                     and s.get("valeurs") not in (None, [], {})
                     for s in series)
            if not ok:
                manque_series.append(str(e.get("dossier")))
        if manque_series:
            ajout("series_archivees", "BLOQUE",
                  "archive_predictions déclaré : série « predictions » non "
                  "vide absente de " + ", ".join(manque_series)
                  + " — appeler _labo.serie('predictions', y_pred, "
                    "cibles=y_vrai) à l'évaluation")
        else:
            ajout("series_archivees", "OK",
                  f"série « predictions » archivée dans les "
                  f"{len(reussies)} exécution(s) réussie(s)")
    else:
        ajout("series_archivees", "OK",
              "archive_predictions non déclaré au contrat — identité des "
              "prédictions non exigée (indéterminée par construction)")

    blocages = [c for c in controles if c["resultat"] == "BLOQUE"]
    return {
        "statut": (STATUT_EXPERIENCE_INVALIDE if blocages
                   else STATUT_EXPERIENCE_VALIDE),
        "controles": controles,
        "executions": [
            {"parametres": e.get("parametres", {}),
             "dossier": str(e.get("dossier")),
             "succes": e.get("succes"),
             "graine": graines.get(e.get("dossier"))}
            for e in executions],
    }
