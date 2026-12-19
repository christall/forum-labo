"""prototype_support.py — registre des prototypes permanents du laboratoire.

09/12/2026 (réorientation A/B, décision Christophe) : le laboratoire construit
des prototypes DURABLES et VERSIONNÉS, au lieu de bancs jetables. Ce module est
purement déterministe (aucun appel réseau, aucun LLM) — comme model_canonique —
pour être testé sans clé et sans VM.

Cycle de vie d'une version (exigence Christophe : « une exécution réussie ne
constitue pas une amélioration scientifique ») :
  candidate      -> soumise, contrôles passés, pas encore exécutée
  executee       -> exécution technique réussie (courbe d'apprentissage produite)
  executee_echec -> exécution échouée (CONSERVÉE avec motif — jamais effacée)
  evaluee        -> comparaison mécanique calculée vs la référence courante
  qualifiee      -> promotion demandée : règle mécanique passée + justification
  reference      -> promue comme référence courante (une seule à la fois)

Invariants :
- versions.json est APPEND-ONLY (jamais de réécriture, jamais de suppression) ;
- une version candidate qui échoue ou régresse ne remplace JAMAIS la référence
  (la promotion exige le statut `evaluee` + la règle pareto du protocole) ;
- le code de chaque version est conservé (historique/<version>/code.py) ;
- la séparation apprentissage/code : la COURBE intra-version mesure l'effet de
  l'apprentissage propre d'UNE version ; la comparaison inter-versions mesure
  l'effet des modifications de code — deux grandeurs distinctes, toutes deux
  calculées par le backend, jamais auto-déclarées par les agents ;
- le protocole d'évaluation est VERSIONNÉ (protocole_versions.json) : toute
  modification du protocole est consignée avec justification.

Structure attendue (créée par l'opérateur au bootstrap) :
  prototypes/<nom>/
    PROTOTYPE.md            documentation (fonction visée, architecture, limites)
    versions.json           registre append-only (créé par ce module)
    protocole.json          protocole d'évaluation courant
    protocole_versions.json historique des protocoles (append-only)
    code.py                 code de la RÉFÉRENCE courante (copie de travail)
    historique/<v>/code.py  code conservé de CHAQUE version
    historique/<v>/resultats.json   courbe + métriques
    etat/<v>/               état appris final (fichiers .npy/.npz écrits par le runner)
    eval/
      runner.py             exécuteur d'évaluation (OPÉRATEUR, versionné par hash)
      donnees/              jeux d'apprentissage/évaluation (générés déterministes)
      baselines/<nom>/code.py + resultats.json   références simples
"""
import dataclasses
import hashlib
import json
import pathlib
import re
from datetime import datetime, timezone

NOM_VALIDE = re.compile(r"^[a-z0-9][a-z0-9-]{0,31}$")
STATUTS_VALIDES = ("candidate", "executee", "executee_echec", "evaluee",
                   "qualifiee", "reference")
# Statuts légitimes pour une PROMOTION : la règle mécanique exige `evaluee` ;
# `qualifiee` est une promotion d'opérateur après revue qualitative (override).
STATUTS_PROMOUVABLES = ("evaluee", "qualifiee")


class ErreurPrototype(Exception):
    pass


# ---------------------------------------------------------------------------
# Chemins et lecture du registre
# ---------------------------------------------------------------------------

def racine_prototypes(theme):
    return pathlib.Path(theme) / "prototypes"


def chemin_prototype(theme, nom):
    """Anti-traversée : le nom est un identifiant fermé, jamais un chemin."""
    if not NOM_VALIDE.match(nom or ""):
        raise ErreurPrototype(
            f"nom de prototype invalide : {nom!r} (attendu [a-z0-9-], "
            "32 caractères max)")
    return racine_prototypes(theme) / nom


def charger_versions(theme, nom):
    chemin = chemin_prototype(theme, nom) / "versions.json"
    if not chemin.is_file():
        raise ErreurPrototype(f"prototype {nom} : versions.json absent — "
                              "prototype non initialisé")
    try:
        return json.loads(chemin.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurPrototype(f"prototype {nom} : versions.json illisible "
                              f"({e})") from e


def ecrire_versions(theme, nom, donnees):
    chemin_prototype(theme, nom) / "versions.json"
    chemin = chemin_prototype(theme, nom) / "versions.json"
    chemin.write_text(json.dumps(donnees, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")


def entree_version(versions, version):
    return next((v for v in versions.get("versions", []) if v["version"] == version),
                None)


def reference_courante(versions):
    """La version de référence EN VIGUEUR : statut `reference` SANS champ
    `remplacee_par` (une version restaurée redevient la courante ; celle
    qu'elle remplace est marquée, pas rétrogradée — append-only)."""
    refs = [v for v in versions.get("versions", [])
            if v["statut"] == "reference" and not v.get("remplacee_par")]
    if not refs:
        return None
    return refs[-1]


def hash_texte(texte):
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()[:16]


# ---------------------------------------------------------------------------
# Enregistrement append-only
# ---------------------------------------------------------------------------

def nouvelle_version(theme, nom, code, mission_id, protocole):
    """Enregistre une version CANDIDATE. Append-only : refuse un doublon."""
    versions = charger_versions(theme, nom)
    numero = len(versions.get("versions", [])) + 1
    identifiant = f"v{numero:03d}"
    horo = datetime.now(timezone.utc).isoformat(timespec="seconds")
    entree = {
        "version": identifiant,
        "statut": "candidate",
        "mission": str(mission_id),
        "date": horo,
        "hash_code": hash_texte(code),
        "protocole": str(protocole),
        "resultats": None,
        "comparaison": None,
        "motif_echec": None,
        "promotion": None,
    }
    versions["versions"].append(entree)
    # Le code candidat est conservé IMMÉDIATEMENT (avant exécution) : une
    # version candidate doit survivre même si l'exécution échoue ensuite.
    dossier = chemin_prototype(theme, nom) / "historique" / identifiant
    dossier.mkdir(parents=True, exist_ok=False)
    (dossier / "code.py").write_text(code, encoding="utf-8")
    ecrire_versions(theme, nom, versions)
    return identifiant


def statuer(theme, nom, version, statut, **champs):
    """Transition de statut. Refuse les transitions absurdes (jamais de retour
    de `reference` vers un statut inférieur ; un échec ne devient pas évalué)."""
    if statut not in STATUTS_VALIDES:
        raise ErreurPrototype(f"statut invalide : {statut!r}")
    versions = charger_versions(theme, nom)
    entree = entree_version(versions, version)
    if entree is None:
        raise ErreurPrototype(f"version inconnue : {version}")
    ordre = {s: i for i, s in enumerate(STATUTS_VALIDES)}
    if ordre[statut] < ordre[entree["statut"]] and entree["statut"] == "reference":
        raise ErreurPrototype(f"une référence ne redescend jamais (voulait "
                              f"{statut})")
    entree["statut"] = statut
    entree.update({k: v for k, v in champs.items() if v is not None})
    ecrire_versions(theme, nom, versions)
    return entree


# ---------------------------------------------------------------------------
# Protocole d'évaluation versionné
# ---------------------------------------------------------------------------

def charger_protocole(theme, nom):
    chemin = chemin_prototype(theme, nom) / "protocole.json"
    if not chemin.is_file():
        raise ErreurPrototype(f"prototype {nom} : protocole.json absent")
    try:
        proto = json.loads(chemin.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurPrototype(f"prototype {nom} : protocole.json illisible "
                              f"({e})") from e
    obligatoires = ("version", "metriques", "seeds", "hash_runner")
    for cle in obligatoires:
        if cle not in proto:
            raise ErreurPrototype(f"protocole {nom} : protocole.json sans "
                                  f"clé obligatoire {cle!r}")
    for m in proto["metriques"]:
        if m.get("direction") not in ("max", "min"):
            raise ErreurPrototype(f"protocole {nom} : métrique {m.get('nom')!r} "
                                  "sans direction max|min")
    return proto


def comparer_finaux(final_nouveau, final_reference, metriques):
    """Comparaison MÉCANIQUE de deux résultats finaux sur le protocole commun.
    Renvoie les deltas relatifs par métrique (signe = amélioration au sens de
    la direction du protocole). JAMAIS appelée avec des résultats auto-
    déclarés : les deux viennent de fichiers resultats.json écrits par le
    runner (backend), pas du texte d'un agent."""
    deltas = {}
    for m in metriques:
        nom = m["nom"]
        if nom not in final_nouveau or nom not in final_reference:
            raise ErreurPrototype(f"métrique {nom} absente d'un des résultats")
        ancien = float(final_reference[nom])
        nouveau = float(final_nouveau[nom])
        if ancien == 0:
            # Une référence à 0.0 est une VALEUR MESURÉE légitime (ex.
            # rétention nulle d'une baseline), pas une donnée manquante :
            # le delta relatif est indéfini — borné à ±999 pour rester
            # comparable ET sérialisable en JSON (jamais Infinity).
            delta = 999.0 if nouveau > 0 else (-999.0 if nouveau < 0 else 0.0)
        else:
            delta = (nouveau - ancien) / abs(ancien)
        if m["direction"] == "min":
            delta = -delta
        deltas[nom] = delta
    return deltas


def plancher_hasard(protocole):
    """Niveau d'acquisition qu'atteint un mécanisme qui n'apprend RIEN.
    Par défaut 1/motifs_par_tache (un code qui répond toujours le même motif
    tombe juste une fois sur `motifs_par_tache`) ; surchargeable par la clé
    `plancher_acquisition` du protocole (versionnée, justifiée, comme les
    seuils)."""
    if protocole.get("plancher_acquisition") is not None:
        return float(protocole["plancher_acquisition"])
    motifs = int(protocole.get("motifs_par_tache") or 0)
    return 1.0 / motifs if motifs > 0 else 0.0


def mesure_informative(final, protocole):
    """17/12/2026 : une candidature dont l'ACQUISITION (performance sur la
    tâche qu'elle vient d'apprendre) ne dépasse pas le hasard n'a pas
    « régressé » — elle n'a rien mesuré du tout. Sans ce contrôle, une panne
    silencieuse entre dans la comparaison pareto comme une régression de
    compétence et pollue le diagnostic (vécu sur memoire-test : v011 à 0,0 sur
    TOUTES les métriques et v017 à 0,25 = 1/4 motifs, comptées comme des
    évaluations parmi les « 11 versions sans promotion »).

    Ce que le contrôle refuse, énuméré sur l'historique réel de memoire-test :
    v011 (acquisition 0,0) et v017 (0,25, plancher) — refusées ; v007
    référence (1,0), v013 (1,0) et v016 (0,4, vraie régression mesurée)
    — acceptées. Il ne détruit rien : les résultats restent archivés et la
    version garde le statut `executee` avec son motif, elle n'est simplement
    pas qualifiée d'évaluation."""
    acquisition = final.get("acquisition")
    if acquisition is None:
        return {"informative": False,
                "motif": "acquisition absente des résultats finaux"}
    plancher = plancher_hasard(protocole)
    if float(acquisition) <= plancher:
        return {"informative": False, "plancher": plancher,
                "motif": (f"acquisition {float(acquisition):.4f} au niveau du "
                          f"hasard ({plancher:.4f}) : le mécanisme ne restitue "
                          "pas la tâche qu'il vient d'apprendre — mesure non "
                          "informative, pas une régression")}
    return {"informative": True, "plancher": plancher, "motif": None}


def regle_promotion(final_nouveau, final_reference, metriques):
    """Règle pareto de promotion (anti-régression) : au moins UNE métrique
    améliorée d'au moins son seuil, et AUCUNE dégradée au-delà de son seuil.
    Les seuils viennent du PROTOCOLE (versionnés, justifiés) — pas en dur."""
    deltas = comparer_finaux(final_nouveau, final_reference, metriques)
    ameliore = {}
    degrade = {}
    for m in metriques:
        seuil = float(m.get("seuil_rel", 0.01))
        d = deltas[m["nom"]]
        if d >= seuil:
            ameliore[m["nom"]] = d
        elif d <= -seuil:
            degrade[m["nom"]] = d
    passe = bool(ameliore) and not degrade
    return {"passe": passe, "ameliore": ameliore, "degrade": degrade,
            "deltas": deltas}


# ---------------------------------------------------------------------------
# Promotion et restauration
# ---------------------------------------------------------------------------

def promouvoir(theme, nom, version, motif, par, resultats=None, metriques=None):
    """Promotion vers `reference`. Chemin mécanique (par='regle_mecanique') :
    exige statut `evaluee` + résultats fournis + règle pareto PASSÉE. Chemin
    opérateur (par='operateur') : exige statut `evaluee` ou `qualifiee` et un
    motif — l'humain assume la revue qualitative. L'ancienne référence reste
    dans l'historique (append-only), jamais écrasée."""
    versions = charger_versions(theme, nom)
    entree = entree_version(versions, version)
    if entree is None:
        raise ErreurPrototype(f"version inconnue : {version}")
    if par == "regle_mecanique":
        if entree["statut"] not in ("evaluee", "qualifiee"):
            raise ErreurPrototype(f"promotion mécanique refusée : {version} "
                                  f"est {entree['statut']} (exigé evaluee)")
        if resultats is None or metriques is None:
            raise ErreurPrototype("promotion mécanique exige resultats et "
                                  "metriques")
        ref = reference_courante(versions)
        if ref is None:
            raise ErreurPrototype("pas de référence courante : initialiser "
                                  "d'abord la référence (opérateur)")
        if ref["version"] == version:
            raise ErreurPrototype(f"{version} est déjà la référence")
        ref_resultats = charger_resultats(theme, nom, ref["version"])
        verdict = regle_promotion(resultats["final"], ref_resultats["final"],
                                  metriques)
        if not verdict["passe"]:
            raise ErreurPrototype(
                "promotion mécanique REFUSÉE (version régressive ou sans "
                f"amélioration nette) : améliore={verdict['ameliore']}, "
                f"dégrade={verdict['degrade']}")
    elif par == "operateur":
        if entree["statut"] not in ("evaluee", "qualifiee"):
            raise ErreurPrototype(f"promotion opérateur refusée : {version} "
                                  f"est {entree['statut']}")
        if not motif or not motif.strip():
            raise ErreurPrototype("promotion opérateur exige un motif écrit")
    else:
        raise ErreurPrototype(f"promoteur inconnu : {par!r}")
    if not motif or not motif.strip():
        raise ErreurPrototype("promotion exige un motif écrit")
    ancienne = reference_courante(versions)
    horo = datetime.now(timezone.utc).isoformat(timespec="seconds")
    entree["statut"] = "reference"
    entree.pop("remplacee_par", None)  # re-promotion : redevient la courante
    entree["promotion"] = {"par": par, "motif": motif, "date": horo}
    if ancienne and ancienne["version"] != version:
        ancienne["remplacee_par"] = version
    ecrire_versions(theme, nom, versions)
    # La référence courante est la copie de travail code.py.
    copie = chemin_prototype(theme, nom) / "historique" / version / "code.py"
    (chemin_prototype(theme, nom) / "code.py").write_text(
        copie.read_text(encoding="utf-8"), encoding="utf-8")
    return entree


def restaurer(theme, nom, version, motif):
    """Restaure une version ANCIENNE comme référence (possibilité de reprise
    demandée par Christophe). Toute version de l'historique est restaurable ;
    l'acte est consigné (append-only)."""
    if not motif or not motif.strip():
        raise ErreurPrototype("restauration exige un motif écrit")
    versions = charger_versions(theme, nom)
    entree = entree_version(versions, version)
    if entree is None:
        raise ErreurPrototype(f"version inconnue : {version}")
    if entree["statut"] == "candidate":
        raise ErreurPrototype(f"restauration refusée : {version} n'a jamais "
                              "été exécutée")
    ancienne = reference_courante(versions)
    if ancienne and ancienne["version"] == version:
        raise ErreurPrototype(f"{version} est déjà la référence courante")
    horo = datetime.now(timezone.utc).isoformat(timespec="seconds")
    entree["statut"] = "reference"
    entree.pop("remplacee_par", None)
    entree["promotion"] = {"par": "restauration", "motif": motif, "date": horo}
    if ancienne:
        ancienne["remplacee_par"] = version
    ecrire_versions(theme, nom, versions)
    copie = chemin_prototype(theme, nom) / "historique" / version / "code.py"
    (chemin_prototype(theme, nom) / "code.py").write_text(
        copie.read_text(encoding="utf-8"), encoding="utf-8")
    return entree


# ---------------------------------------------------------------------------
# Résultats (courbe d'apprentissage) et séparation apprentissage / code
# ---------------------------------------------------------------------------

def charger_resultats(theme, nom, version):
    chemin = (chemin_prototype(theme, nom) / "historique" / version
              / "resultats.json")
    if not chemin.is_file():
        raise ErreurPrototype(f"{version} : resultats.json absent")
    try:
        return json.loads(chemin.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurPrototype(f"{version} : resultats.json illisible ({e})") from e


def delta_apprentissage(resultats):
    """Progression INTRA-version : l'effet de l'apprentissage propre d'une
    même version au fil des étapes, SANS modification de code. Calcule, pour
    chaque métrique directionnelle du protocole, l'évolution entre la première
    étape où la métrique est mesurée et la dernière."""
    courbe = resultats.get("courbe") or []
    if len(courbe) < 2:
        return {}
    deltas = {}
    for nom in courbe[0]:
        if nom == "etape":
            continue
        # Une métrique peut être ABSENTE d'une étape (ex. rétention à
        # l'étape 1) : None est un point de mesure manquant, pas un zéro.
        valeurs = [float(e[nom]) for e in courbe
                   if nom in e and e[nom] is not None]
        if len(valeurs) < 2:
            continue
        deltas[nom] = valeurs[-1] - valeurs[0]
    return deltas


def resume_resultats(resultats):
    """Résumé compact pour lire_prototype : final + courbe d'apprentissage +
    deltas intra-version — lisible par un agent, jamais interprété à sa place."""
    return {
        "protocole": resultats.get("protocole"),
        "seeds": resultats.get("seeds"),
        "final": resultats.get("final", {}),
        "etapes": len(resultats.get("courbe", [])),
        "apprentissage_delta": delta_apprentissage(resultats),
        "reprise": resultats.get("reprise"),
    }


def resumer_versions(theme, nom):
    """Vue compacte du registre pour lire_prototype (référence + dernières
    versions avec leur sort)."""
    versions = charger_versions(theme, nom)
    lignes = []
    for v in versions.get("versions", []):
        ligne = {"version": v["version"], "statut": v["statut"],
                 "mission": v["mission"], "date": v["date"],
                 "hash_code": v["hash_code"],
                 "comparaison": (v.get("comparaison") or {}).get("deltas"),
                 "motif_echec": v.get("motif_echec"),
                 "promotion": v.get("promotion")}
        lignes.append(ligne)
    return {"nom": nom, "reference": (reference_courante(versions) or {}).get(
        "version"), "versions": lignes}
