#!/usr/bin/env python3
"""Mesure d'usage de la mémoire méthodologique (19/11/2026, mission §14/15).

Ce que cet instrument mesure — et ce qu'il ne mesure PAS (limites publiées) :

1. CITATIONS EXPLICITES d'un enseignement existant dans les contributions des
   agents (texte des événements `agent_chunk` des archives de session) :
   - par identifiant : « enseignement #5 » (le « R5 » du prompt est compté
     séparément, format déployé le 19/11 — baseline 0 sur les sessions
     antérieures, par construction) ;
   - par catégorie : « enseignement [erreur_scientifique] » — attribué à la
     règle de cette catégorie SI elle est unique à cet instant (attribution
     par catégorie, le contenu de la phrase n'est pas vérifié : limite publiée).
2. PROPOSITIONS distinguées : « Enseignement #8 à consigner » où 8 n'existe
   pas dans le registre = une PROPOSITION d'agent, pas un usage — jamais
   compté dans un numérateur d'usage.
3. RÉFÉRENCES DE CYCLE distinguées : « enseignement 9 » (nombre sans #) est
   une référence à la session/cycle d'origine, pas un identifiant de règle —
   rapporté à part, jamais compté en usage.

DÉNOMINATEURS réels : pour chaque règle, le nombre de contributions
(agent_chunk) horodatées APRÈS la création de la règle (cree_le) — une règle
ne peut être utilisée avant d'exister. Les horodatages sont comparés en UTC.

Ce que l'instrument ne mesure PAS (et ne prétend pas mesurer) : l'effet
causal d'une règle sur le comportement. La co-occurrence de vocabulaire
(« max_abs_weight » présent dans 12/12 contributions de 011-B) a été écartée
après inspection : elle mesure la discussion du PROBLÈME à l'origine de la
règle, pas l'usage de la règle (cas vérifié : la règle 5 est née de la
session 011-B — origine 'forum', tour 3 — où ce vocabulaire domine tout le
débat). Un comptage lexical lâche serait un proxy fragile (§9) : il n'y a
pas de numérateur par mots-clés ici.

Usage :
    python3 memoire_methodologique/mesure_usage_20261119.py \
        --registre registre.sqlite --archives 'logs/evenements_*.jsonl' \
        --sortie memoire_methodologique/mesure-usage-20261119.json
"""
import argparse
import glob
import json
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

# « enseignement(s) #5 » — identifiant explicite de règle. Le # est le seul
# marqueur d'identifiant : « enseignement 9 » SANS # est une référence de
# cycle/session (constaté dans 011-A : « (enseignement 9) » = session 9).
_RE_CITATION_ID = re.compile(r"\benseignement(?:s)?\s*#\s*(\d+)\b", re.I)
# « enseignement [erreur_scientifique] » — citation par catégorie.
_RE_CITATION_CATEGORIE = re.compile(
    r"\benseignement(?:s)?\s*\[\s*([a-z_]+)\s*\]", re.I)
# « enseignement 9 » sans # — référence de cycle, rapportée, jamais comptée.
_RE_CITATION_NUMERO = re.compile(r"\benseignement(?:s)?\s+(\d+)\b", re.I)
# « R5 » — format citable déployé le 19/11/2026. Exclusion des contextes de
# formule (« R2 = 0.95 ») : R suivi de '=' n'est pas une citation de règle.
# Limite publiée : un « R2 » de prose statistique non suivi de '=' serait un
# faux positif — les futures mesures devront reclasser à la main les extraits.
_RE_R_ID = re.compile(r"\bR(\d+)\b")


def _horodatage_utc(texte):
    """ISO 8601 (ex. '2026-11-18T15:01:48+00:00') -> datetime UTC conscient ;
    None si absent/illisible (l'événement sort alors des fenêtres)."""
    if not texte:
        return None
    try:
        return datetime.fromisoformat(texte.replace("Z", "+00:00")).astimezone(
            timezone.utc)
    except ValueError:
        return None


def _cree_le_utc(texte):
    """cree_le du registre ('2026-11-18 14:59:32', UTC) -> datetime UTC."""
    try:
        return datetime.strptime(texte, "%Y-%m-%d %H:%M:%S").replace(
            tzinfo=timezone.utc)
    except ValueError:
        return None


def charger_enseignements(con):
    """id -> {categorie, cree_le (datetime UTC ou None)} pour TOUTES les règles."""
    return {r[0]: {"categorie": r[1], "cree_le": _cree_le_utc(r[2])}
            for r in con.execute(
                "SELECT id, categorie, cree_le FROM enseignements").fetchall()}


def lister_chunks(chemin_jsonl):
    """Événements agent_chunk : [{agent, horodatage (datetime|None), texte}]."""
    chunks = []
    with open(chemin_jsonl, encoding="utf-8") as fh:
        for ligne in fh:
            try:
                ev = json.loads(ligne)
            except json.JSONDecodeError:
                continue
            if ev.get("type") != "agent_chunk":
                continue
            chunks.append({"agent": ev.get("agent", "?"),
                           "horodatage": _horodatage_utc(ev.get("horodatage")),
                           "texte": ev.get("texte", "")})
    return chunks


def citer(texte):
    """Classes de citations dans UN texte (les R sans # sont comptés à part)."""
    id_directs = [int(m) for m in _RE_CITATION_ID.findall(texte)]
    categories = [m.lower() for m in _RE_CITATION_CATEGORIE.findall(texte)]
    numeros = [int(m) for m in _RE_CITATION_NUMERO.findall(texte)]
    r_ids = []
    for m in _RE_R_ID.finditer(texte):
        # exclusion POSITIONNELLE des contextes de formule (« R2 = 0.95 ») :
        # seul l'occurrence suivie de '=' est écartée, pas les autres.
        if not re.match(r"\s*=", texte[m.end():m.end() + 3]):
            r_ids.append(int(m.group(1)))
    return {"ids": id_directs, "categories": categories,
            "numeros": numeros, "r_ids": r_ids}


def mesurer(chemin_registre, chemins_archives):
    """Mesure complète : par règle, citations par fenêtre + dénominateurs réels.

    Retourne un dict JSON-sérialisable, le même qui est archivé — la fonction
    est pure (fichiers en entrée uniquement), testable sur des archives
    synthétiques."""
    con = sqlite3.connect(chemin_registre)
    regles = charger_enseignements(con)
    archives = sorted(chemins_archives)
    resultat = {
        "regles": {str(i): {"categorie": r["categorie"],
                            "citations_id": 0, "citations_categorie": 0,
                            "citations_r": 0, "denominateur": 0,
                            "extraits": []}
                   for i, r in regles.items()},
        "propositions": [],          # #id inexistant -> proposition d'agent
        "references_cycle": [],      # enseignement N sans # -> cycle/session
        "archives": [str(Path(a)) for a in archives],
        "nb_chunks_total": 0,
    }
    for chemin in archives:
        for chunk in lister_chunks(chemin):
            resultat["nb_chunks_total"] += 1
            if chunk["horodatage"] is None:
                continue  # horodatage illisible : hors fenêtres, mais compté
            cites = citer(chunk["texte"])
            for i, regle in regles.items():
                cree = regle["cree_le"]
                if cree is not None and chunk["horodatage"] < cree:
                    continue  # la règle n'existait pas encore
                resultat["regles"][str(i)]["denominateur"] += 1
                cle = str(i)
                if i in cites["ids"]:
                    resultat["regles"][cle]["citations_id"] += 1
                    resultat["regles"][cle]["extraits"].append(_extrait(
                        chunk, f"#<{i}>",
                        rf"enseignement(?:s)?\s*#\s*{i}\b"))
                if i in cites["r_ids"]:
                    resultat["regles"][cle]["citations_r"] += 1
                    resultat["regles"][cle]["extraits"].append(_extrait(
                        chunk, f"R<{i}>", rf"\bR{i}\b"))
            # citations par catégorie : uniquement si LA catégorie est portée
            # par une seule règle existante à cet instant (sinon ambigu).
            for cat in cites["categories"]:
                candidates = [i for i, r in regles.items()
                              if r["categorie"] == cat and (
                                  r["cree_le"] is None or
                                  chunk["horodatage"] >= r["cree_le"])]
                if len(candidates) == 1:
                    i = candidates[0]
                    resultat["regles"][str(i)]["citations_categorie"] += 1
                    resultat["regles"][str(i)]["extraits"].append(_extrait(
                        chunk, f"[{cat}]",
                        rf"enseignement(?:s)?\s*\[\s*{cat}\s*\]"))
            for n in cites["ids"]:
                if n not in regles:
                    resultat["propositions"].append(_extrait(
                        chunk, f"#{n}", rf"enseignement(?:s)?\s*#\s*{n}\b"))
            for n in cites["numeros"]:
                resultat["references_cycle"].append(_extrait(
                    chunk, str(n), rf"enseignement(?:s)?\s+{n}\b"))
    return resultat


_FENETRE_EXTRAIT = 200


def _extrait(chunk, marqueur, motif=None):
    """Extrait publiable pour audit : centré sur la citation exacte (motif),
    pas sur le début du texte — la citation doit être visible dans l'archive."""
    texte = chunk["texte"]
    if motif is not None:
        m = re.search(motif, texte, re.I)
        if m:
            debut = max(0, m.start() - _FENETRE_EXTRAIT)
            fin = min(len(texte), m.end() + _FENETRE_EXTRAIT)
            texte = texte[debut:fin]
    return {"agent": chunk["agent"],
            "horodatage": chunk["horodatage"].isoformat()
            if chunk["horodatage"] else None,
            "marqueur": marqueur,
            "texte": texte}


def afficher(resultat):
    lignes = [f"Archives : {len(resultat['archives'])} session(s), "
              f"{resultat['nb_chunks_total']} contributions au total."]
    for i, r in sorted(resultat["regles"].items(), key=lambda kv: int(kv[0])):
        lignes.append(
            f"R{i} [{r['categorie']}] : #id={r['citations_id']} "
            f"categorie={r['citations_categorie']} R={r['citations_r']} "
            f"/ {r['denominateur']} contributions dans la fenêtre")
    lignes.append(f"Propositions (#id inexistant) : {len(resultat['propositions'])}")
    lignes.append(f"Références de cycle (nombre sans #) : "
                  f"{len(resultat['references_cycle'])}")
    return "\n".join(lignes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registre", required=True)
    parser.add_argument("--archives", required=True,
                        help="glob des evenements_*.jsonl (sessions)")
    parser.add_argument("--sortie", required=True)
    args = parser.parse_args()
    chemins = sorted(glob.glob(args.archives))
    if not chemins:
        parser.error(f"aucune archive ne correspond à {args.archives!r}")
    resultat = mesurer(args.registre, chemins)
    sortie = Path(args.sortie)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(json.dumps(resultat, ensure_ascii=False, indent=2),
                      encoding="utf-8")
    print(afficher(resultat))
    print(f"Archive écrite : {sortie}")


if __name__ == "__main__":
    main()
