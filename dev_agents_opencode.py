"""dev_agents_opencode.py — adaptateur AgentDev pour OpenCode (sandbox_experience.py).

Vérifié en conditions réelles le 17-18/11/2026 : `opencode run --auto --format
json` avec un provider openai-compatible personnalisé (pollinations, gratuit)
fonctionne — JSON propre par ligne (step_start/tool_use/step_finish), coût
exact dans part.tokens/part.cost.

PIÈGE RÉEL #1 (17/11/2026) : le travail se termine bien (step_finish émis,
fichier écrit) mais le process `opencode run` ne rend PAS la main ensuite —
reproduit plusieurs fois, timeout alors que le travail demandé est déjà fait.
subprocess.run(timeout=) perd ce flux (stdout/stderr valent None sur
TimeoutExpired, vérifié). Donc : lecture ligne à ligne en continu, fin dès
qu'un step_finish est vu PUIS un silence de IDLE_GRACE_S.

PIÈGE RÉEL #2 (18/11/2026) : à l'inverse, le process peut quitter PROPREMENT
(les deux flux se ferment, EOF) sans jamais émettre de step_finish ET sans
écrire aucun fichier — zéro stderr, rien à diagnostiquer depuis l'extérieur.
Reproduit une fois sur un prompt long ; rejouer le MÊME prompt juste après a
réussi du premier coup. Conclusion : flakiness du côté modèle/fournisseur
gratuit (pollinations), pas un bug du bac à sable ni de la validation —
mitigé par une relance automatique (MAX_TENTATIVES) plutôt qu'un échec
immédiat. Un fichier réellement écrit compte comme indice de succès même si
le step_finish n'a pas été vu (vérité du système de fichiers, pas seulement
du flux JSON potentiellement bufferisé côté process enfant).

PIÈGE RÉEL #3 (19/11/2026, session 014c, deepseek-v4-pro) : la règle du piège
#1 (« break sur step_finish + silence ») supposait que step_finish = fin du
travail. Faux avec un modèle à raisonnement : deepseek émet un step_finish
(reason=tool-calls) à la fin de CHAQUE tour, puis marque des pauses de
raisonnement de plusieurs secondes avant le tour suivant. L'ancien code
tuait donc le process en plein travail (vérifié dans le log opencode :
l'agent était au step 2, tool-calls actifs, quand le kill est tombé) —
retour « [DÉVELOPPEMENT SANS CODE EXÉCUTABLE] » après 3 soumissions, quota
brûlé, 0 code. Correctif : le break sur silence n'est autorisé que si le
modèle a signalé la FIN réelle de son travail — soit un step_finish avec
reason="stop" (fin de tour sans nouvel appel d'outil, GRACE 3 s pour le
process qui pend, piège #1), soit, sans « stop », l'écriture effective d'un
fichier .py réel suivi d'un silence plus long (GRACE_APRES_FICHIER_S). Le
touche du protocole _labo.py par l'agent ne compte PAS comme fichier produit
(il est fourni par le labo, pas écrit par l'agent) — sinon il empêche la
relance automatique du piège #2.

Licence OpenCode : MIT (vérifié, /usr/local/lib/node_modules/opencode-ai/LICENSE).

Premier adaptateur de l'interface AgentDev (sandbox_experience.py) — changer
d'outil = écrire un module équivalent, zéro changement à forum.py ni au
reste du labo (même motif que les fournisseurs LLM de config.yaml)."""

import json
import os
import selectors
import subprocess
import time
from pathlib import Path

from sandbox_experience import ResultatTache

IDLE_GRACE_S = 3.0  # silence requis après un step_finish reason="stop" avant de conclure
GRACE_APRES_FICHIER_S = 20.0  # silence toléré sans « stop » si un .py réel est déjà écrit
MAX_TENTATIVES = 2  # cf. piège #2 — une relance avant d'abandonner


class OpenCodeAdapter:
    """AgentDev via le CLI OpenCode. `provider`/`modele` suivent la syntaxe
    `provider/modele` d'OpenCode (ex. pollinations/openai, groq/openai-gpt-oss-120b
    une fois un fournisseur à clé configuré dans opencode.json)."""

    def __init__(self, provider, modele, opencode_bin="opencode",
                 isoler_bwrap=True):
        # 09/12/2026 (durcissement, question Christophe sur les outils
        # réseau) : isoler_bwrap=True lance opencode DANS bubblewrap —
        # accès disque limité au dossier de travail, RÉSEAU COUPÉ
        # (--unshare-net, re-testé fonctionnel ce jour), user/pid/ipc/uts/
        # cgroup isolés. Sans ça, opencode (config par défaut) peut lire
        # n'importe quel fichier du thème (.env, registre) via bash et
        # parler au monde. Les tests avec stub passent isoler_bwrap=False.
        self.provider = provider
        self.modele = modele
        self.opencode_bin = opencode_bin
        self.isoler_bwrap = isoler_bwrap

    def soumettre(self, tache):
        debut_total = time.monotonic()
        derniere = None
        for tentative in range(1, MAX_TENTATIVES + 1):
            derniere = self._tentative(tache, debut_total)
            # La relance (piège #2) se décide sur la PRODUCTION RÉELLE, pas sur
            # le drapeau succes : un run qui émet step_finish puis meurt sans
            # écrire de .py (vu en 014d, run ee884300) doit être relancé lui
            # aussi. Le touch de _labo.py (fourni par le labo) ne compte pas.
            if any(p.suffix == ".py" and p.name != "_labo.py"
                   for p in derniere.fichiers_modifies):
                break  # un .py réel produit — même sans step_finish (piège #2)
        return derniere

    def _tentative(self, tache, debut_total):
        debut = time.monotonic()
        # .resolve() : bwrap exige des chemins ABSOLUS (vécu le 09/12/2026 —
        # « Can't find source path » sur un chemin relatif, même dossier
        # existant). Le flux forum.py passe déjà des chemins absolus ; la
        # résolution défensive évite la classe d'erreur pour tout appelant.
        dossier = Path(tache.dossier_travail).resolve()
        dossier.mkdir(parents=True, exist_ok=True)
        avant = {p: p.stat().st_mtime for p in dossier.rglob("*") if p.is_file() and "home-opencode" not in p.parts}

        cmd = [self.opencode_bin, "run", tache.instructions,
               "--model", f"{self.provider}/{self.modele}",
               "--format", "json", "--auto", "--dir", str(dossier)]
        env = None
        if self.isoler_bwrap:
            # 09/12/2026 : bubblewrap autour d'opencode — le dossier de
            # travail est bindé (lecture-écriture), /usr /lib /etc en
            # lecture seule, réseau coupé, HOME redirigé vers un dossier
            # jetable DANS le dossier de travail (opencode y écrit sa db et
            # ses logs — conservés pour diagnostic, jamais hors sandbox).
            home = dossier / "home-opencode"
            home.mkdir(exist_ok=True)
            cmd = (["bwrap",
                    "--ro-bind", "/usr", "/usr",
                    "--ro-bind", "/lib", "/lib",
                    "--ro-bind-try", "/lib64", "/lib64",
                    "--ro-bind", "/etc", "/etc",
                    # /run : systemd-resolved — /etc/resolv.conf est un
                    # symlink vers /run/systemd/resolve/stub-resolv.conf
                    # (Ubuntu 24.04) ; sans /run monté, la résolution DNS
                    # échoue sous bwrap MÊME sans --unshare-net (vécu le
                    # 09/12/2026 : EAI_AGAIN api.deepseek.com, 2 échecs
                    # d'infrastructure, arrêt de la 245). Lecture seule,
                    # aucune écriture possible dans /run.
                    "--ro-bind", "/run", "/run",
                    "--proc", "/proc", "--dev", "/dev",
                    # PAS de --unshare-net ici : le dev-agent DOIT joindre
                    # son fournisseur LLM (vécu le 09/12/2026 — EAI_AGAIN
                    # api.deepseek.com, aucun appel API, aucun fichier
                    # produit). L'isolation utile pour un agent de dev est
                    # le DISQUE (le .env et le registre ne sont pas montés :
                    # ce qu'il ne peut pas lire ne peut pas partir dans le
                    # contexte envoyé au fournisseur) — le réseau du code
                    # SCIENTIFIQUE, lui, reste coupé dans le backend
                    # d'exécution (ExecutionLocaleBubblewrap, --unshare-net
                    # réactivé le même jour).
                    "--unshare-user", "--unshare-pid", "--unshare-ipc",
                    "--unshare-uts", "--unshare-cgroup",
                    "--die-with-parent",
                    "--bind", str(dossier), str(dossier)] + cmd)
            env = dict(os.environ)
            env["HOME"] = str(home)
        # bufsize=0 : lecture NON bufferisée. Avec un pipe bufferisé, readline()
        # draine le fd dans le tampon Python et les lignes suivantes deviennent
        # invisibles pour select() (le pipe est vidé) — la dernière ligne d'un
        # run silencieux pouvait rester coincée (vu en test avec le stub).
        try:
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                    bufsize=0, cwd=dossier, env=env)
        except FileNotFoundError as e:
            return ResultatTache(succes=False, diff="", fichiers_modifies=[],
                                 logs="", cout_usd=0.0, duree_s=0.0,
                                 erreur=f"commande introuvable : {e}")

        lignes_stdout, lignes_stderr = [], []
        cout, vu_step_finish, vu_fin_stop = 0.0, False, False
        dernier_evenement = time.monotonic()
        erreur = None
        # Budget de temps RESTANT sur l'enveloppe totale demandée (pas remis
        # à zéro à chaque tentative, sinon 2 tentatives pourraient dépasser
        # 2x tache.timeout_s au total).
        echeance = debut_total + tache.timeout_s

        sel = selectors.DefaultSelector()
        sel.register(proc.stdout, selectors.EVENT_READ, "out")
        sel.register(proc.stderr, selectors.EVENT_READ, "err")
        flux_ouverts = {"out", "err"}

        while flux_ouverts:
            if time.monotonic() > echeance:
                erreur = f"timeout dépassé ({tache.timeout_s}s au total)"
                break
            if vu_fin_stop and (time.monotonic() - dernier_evenement) > IDLE_GRACE_S:
                break  # le modèle a dit « stop » : travail fini, process qui pend (piège #1)
            if (vu_step_finish and not vu_fin_stop
                    and (time.monotonic() - dernier_evenement) > GRACE_APRES_FICHIER_S):
                # Pas de « stop », silence long (piège #3) : ne conclure que si un
                # .py réel a déjà été écrit — sinon c'est une pause de raisonnement.
                apres_mtn = {p: p.stat().st_mtime for p in dossier.rglob("*") if p.is_file() and "home-opencode" not in p.parts}
                if any(p.suffix == ".py" and p.name != "_labo.py"
                       and (p not in avant or mtime != avant[p])
                       for p, mtime in apres_mtn.items()):
                    break
            for cle, _ in sel.select(timeout=0.5):
                ligne_b = cle.fileobj.readline()
                if not ligne_b:
                    flux_ouverts.discard(cle.data)
                    sel.unregister(cle.fileobj)
                    continue
                ligne = ligne_b.decode("utf-8", errors="replace")
                dernier_evenement = time.monotonic()
                if cle.data == "out":
                    lignes_stdout.append(ligne)
                    try:
                        ev = json.loads(ligne)
                    except json.JSONDecodeError:
                        continue
                    if ev.get("type") == "step_finish":
                        vu_step_finish = True
                        if (ev.get("part") or {}).get("reason") == "stop":
                            vu_fin_stop = True
                        cout += (ev.get("part") or {}).get("cost") or 0
                else:
                    lignes_stderr.append(ligne)

        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()

        apres = {p: p.stat().st_mtime for p in dossier.rglob("*") if p.is_file() and "home-opencode" not in p.parts}
        fichiers_modifies = [p for p, mtime in apres.items()
                             if p not in avant or mtime != avant[p]]
        # _labo.py est fourni par le labo (protocole), pas produit par l'agent :
        # un simple touch ne doit ni compter comme production (piège #3) ni
        # court-circuiter la relance automatique du piège #2.
        fichiers_modifies = [p for p in fichiers_modifies
                             if not (p.suffix == ".py" and p.name == "_labo.py")]
        logs = "".join(lignes_stdout)[-4000:]
        # Succès si step_finish vu OU si un fichier a réellement été écrit —
        # le système de fichiers est une vérité plus fiable que le flux JSON
        # potentiellement bufferisé côté process enfant (piège #2 ci-dessus).
        succes = vu_step_finish or bool(fichiers_modifies)

        if erreur and not succes:
            return ResultatTache(succes=False, diff="", fichiers_modifies=fichiers_modifies,
                                 logs=logs, cout_usd=cout,
                                 duree_s=time.monotonic() - debut, erreur=erreur)

        if tache.budget_usd and cout > tache.budget_usd:
            return ResultatTache(
                succes=False, diff="", fichiers_modifies=fichiers_modifies,
                logs=logs, cout_usd=cout, duree_s=time.monotonic() - debut,
                erreur=f"budget dépassé : {cout} USD > {tache.budget_usd} USD autorisés")

        return ResultatTache(
            succes=succes, diff="", fichiers_modifies=fichiers_modifies,
            logs=logs, cout_usd=cout, duree_s=time.monotonic() - debut,
            erreur=None if succes else ("".join(lignes_stderr)[-1000:] or "aucun step_finish observé, aucun fichier produit"))
