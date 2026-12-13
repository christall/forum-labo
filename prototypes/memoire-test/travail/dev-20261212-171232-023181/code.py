import json
import os

import numpy as np

CAPACITE = 84
GRAINE_LOG = 0


def creer(dim_entree, dim_sortie):
    dim_entree = int(dim_entree)
    dim_sortie = int(dim_sortie)
    return {
        "dim_entree": dim_entree,
        "dim_sortie": dim_sortie,
        "capacite": CAPACITE,
        "motifs": np.zeros((0, dim_entree), dtype=np.float64),
        "labels": np.zeros((0,), dtype=np.int64),
        "n_appels_repondre": 0,
        "_etape": 0,
        "_motifs_par_tache": {},
        "_labels_par_tache": {},
    }


def _coerce_label(label):
    arr = np.asarray(label)
    if arr.size == 0:
        return 0
    if arr.ndim == 0:
        return int(arr)
    flat = arr.reshape(-1)
    if flat.size == 1:
        return int(flat[0])
    return int(np.argmax(flat))


def _stocker(proto, motif, label):
    motifs = proto["motifs"]
    labels = proto["labels"]
    capacite = int(proto["capacite"])
    motif = np.asarray(motif, dtype=np.float64).reshape(1, -1)
    if motifs.shape[0] == 0:
        proto["motifs"] = motif
        proto["labels"] = np.array([label], dtype=np.int64)
        return
    if motifs.shape[0] < capacite:
        proto["motifs"] = np.vstack([motifs, motif])
        proto["labels"] = np.append(labels, label)
    else:
        proto["motifs"] = np.vstack([motifs[1:], motif])
        proto["labels"] = np.append(labels[1:], label)


def apprendre(proto, exemples, rng):
    exemples = list(exemples)
    k = int(proto.get("_etape", 0))
    motifs_list = []
    labels_list = []
    for item in exemples:
        if isinstance(item, (tuple, list)) and len(item) == 2:
            motif, label = item[0], item[1]
        else:
            motif, label = item, 0
        motif = np.asarray(motif, dtype=np.float64).reshape(-1)
        label = _coerce_label(label)
        _stocker(proto, motif, label)
        motifs_list.append(motif)
        labels_list.append(label)
    if motifs_list:
        proto.setdefault("_motifs_par_tache", {})[k] = np.vstack(motifs_list)
        proto.setdefault("_labels_par_tache", {})[k] = np.asarray(
            labels_list, dtype=np.int64
        )
    _log_retention(proto, k)
    proto["_etape"] = k + 1
    return proto


def repondre(proto, entree):
    proto["n_appels_repondre"] = int(proto.get("n_appels_repondre", 0)) + 1
    entree = np.asarray(entree, dtype=np.float64).reshape(-1)
    motifs = proto["motifs"]
    if motifs.shape[0] == 0:
        return -1
    distances = np.count_nonzero(motifs != entree, axis=1)
    return int(proto["labels"][int(np.argmin(distances))])


def etat_vers(proto):
    return {
        "dim_entree": np.asarray([int(proto["dim_entree"])]),
        "dim_sortie": np.asarray([int(proto["dim_sortie"])]),
        "capacite": np.asarray([int(proto["capacite"])]),
        "motifs": np.asarray(proto["motifs"], dtype=np.float64),
        "labels": np.asarray(proto["labels"], dtype=np.int64),
    }


def etat_depuis(etat):
    dim_entree = int(np.asarray(etat["dim_entree"]).reshape(-1)[0])
    dim_sortie = int(np.asarray(etat["dim_sortie"]).reshape(-1)[0])
    capacite = int(np.asarray(etat["capacite"]).reshape(-1)[0])
    motifs = np.asarray(etat["motifs"], dtype=np.float64)
    labels = np.asarray(etat["labels"], dtype=np.int64)
    if motifs.ndim == 1:
        motifs = motifs.reshape(1, -1)
    if labels.ndim == 0:
        labels = labels.reshape(1)
    return {
        "dim_entree": dim_entree,
        "dim_sortie": dim_sortie,
        "capacite": capacite,
        "motifs": motifs,
        "labels": labels,
        "n_appels_repondre": 0,
        "_etape": 0,
        "_motifs_par_tache": {},
        "_labels_par_tache": {},
    }


def diagnostic(proto):
    motifs = np.asarray(proto.get("motifs", np.zeros((0, 0))))
    return {
        "n_appels_repondre": int(proto.get("n_appels_repondre", 0)),
        "n_cles": int(motifs.shape[0]),
    }


def retention_fixe(proto, motifs_par_tache, graine, bruit_bits=2):
    resultat = {}
    if not motifs_par_tache:
        return resultat
    graine = int(graine)
    bruit_bits = int(bruit_bits)
    dim_entree = int(proto["dim_entree"])
    labels_par_tache = proto.get("_labels_par_tache", {})
    for k in sorted(motifs_par_tache.keys(), key=lambda x: int(x)):
        motifs = np.asarray(motifs_par_tache[k], dtype=np.float64)
        if motifs.ndim == 1:
            motifs = motifs.reshape(1, -1)
        n = motifs.shape[0]
        labels = labels_par_tache.get(k) if isinstance(labels_par_tache, dict) else None
        rng = np.random.default_rng([graine, int(k), 7])
        nb = max(0, min(bruit_bits, dim_entree))
        correct = 0
        for i in range(n):
            m = motifs[i]
            noised = m.copy()
            if nb > 0:
                positions = rng.choice(dim_entree, size=nb, replace=False)
                noised[positions] = 1.0 - noised[positions]
            if labels is not None and i < len(labels):
                cible = int(np.asarray(labels).reshape(-1)[i])
            else:
                cible = int(repondre(proto, m))
            if int(repondre(proto, noised)) == cible:
                correct += 1
        resultat[k] = {
            "exactitude": (correct / n) if n > 0 else 0.0,
            "n_motifs": n,
            "graine": graine,
            "bruit_bits": bruit_bits,
        }
    return resultat


def _log_retention(proto, k):
    try:
        if os.environ.get("MEMOIRE_TEST_LOG_RETENTION") != "1":
            return
        chemin = os.environ.get("MEMOIRE_TEST_LOG_PATH")
        if not chemin:
            return
        ligne = {
            "etape": k,
            "n_cles": int(np.asarray(proto["motifs"]).shape[0]),
            "capacite": int(proto["capacite"]),
        }
        motifs_par_tache = proto.get("_motifs_par_tache", {})
        if motifs_par_tache:
            try:
                ligne["retention"] = retention_fixe(proto, motifs_par_tache, GRAINE_LOG)
            except Exception:
                pass
        with open(chemin, "a") as f:
            f.write(json.dumps(ligne) + "\n")
    except Exception:
        pass
