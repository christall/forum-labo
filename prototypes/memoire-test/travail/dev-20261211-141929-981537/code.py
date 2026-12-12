import argparse
import json

import numpy as np

CAPACITE_TOTALE = 12
CAPACITE_RESERVE = 6
CAPACITE_PARTAGE = 6
NB_TACHES = 5
MOTIFS_PAR_TACHE = 4
REJEU_PLAN = [[2, 1], [3, 1]]
SEEDS = [0, 1, 2]


class _Labo:
    def __init__(self):
        self.phases = []
        self.metrics = {}
        self.anomalies = []

    def phase(self, nom):
        self.phases.append(nom)

    def set(self, nom, valeur):
        self.metrics[nom] = valeur

    def anomalie(self, message):
        self.anomalies.append(message)

    def reset(self):
        self.phases = []
        self.metrics = {}
        self.anomalies = []


_labo = _Labo()


def creer(dim_entree, dim_sortie):
    return {
        "dim_entree": int(dim_entree),
        "dim_sortie": int(dim_sortie),
        "capacite_reserve": CAPACITE_RESERVE,
        "capacite_partage": CAPACITE_PARTAGE,
        "reserve": [],
        "partage": [],
        "motifs_tache1": [],
        "ecritures_reserve_rejeu": 0,
        "cout": 0,
        "tache_courante": 0,
        "tache1_initialisee": False,
    }


def _inserer_zone(proto, zone, entree, sortie):
    entree = np.asarray(entree, dtype=np.float64)
    sortie = np.asarray(sortie, dtype=np.float64)
    capacite = proto["capacite_reserve"] if zone == "reserve" else proto["capacite_partage"]
    liste = proto[zone]
    for i, (e, _s) in enumerate(liste):
        if np.array_equal(e, entree):
            pair = liste.pop(i)
            pair[0] = entree
            pair[1] = sortie
            liste.append(pair)
            return
    if len(liste) < capacite:
        liste.append([entree, sortie])
    else:
        liste.pop(0)
        liste.append([entree, sortie])


def _chercher(proto, entree):
    entree = np.asarray(entree, dtype=np.float64)
    for zone in ("reserve", "partage"):
        for e, s in proto[zone]:
            if np.array_equal(e, entree):
                return s
    return None


def _rejouer_tache1(proto):
    for entree, sortie in proto["motifs_tache1"]:
        _inserer_zone(proto, "reserve", entree, sortie)
        proto["ecritures_reserve_rejeu"] += 1
        proto["cout"] += 1


def apprendre(proto, exemples, rng):
    tache = proto["tache_courante"]
    if tache == 1:
        if not proto["tache1_initialisee"]:
            proto["motifs_tache1"] = [
                [np.asarray(e, dtype=np.float64).copy(), np.asarray(s, dtype=np.float64).copy()]
                for e, s in exemples
            ]
            proto["tache1_initialisee"] = True
        for entree, sortie in exemples:
            _inserer_zone(proto, "reserve", entree, sortie)
            proto["cout"] += 1
    else:
        for entree, sortie in exemples:
            _inserer_zone(proto, "partage", entree, sortie)
            proto["cout"] += 1
    return proto


def repondre(proto, entree):
    entree = np.asarray(entree, dtype=np.float64)
    for zone in ("reserve", "partage"):
        liste = proto[zone]
        for i, (e, s) in enumerate(liste):
            if np.array_equal(e, entree):
                pair = liste.pop(i)
                liste.append(pair)
                return pair[1].copy()
    return np.zeros(proto["dim_sortie"], dtype=np.float64)


def etat_vers(proto):
    d = proto["dim_entree"]
    s = proto["dim_sortie"]

    def empiler(paires):
        n = len(paires)
        e = np.zeros((n, d)) if n else np.zeros((0, d))
        o = np.zeros((n, s)) if n else np.zeros((0, s))
        for i, (ee, ss) in enumerate(paires):
            e[i] = ee
            o[i] = ss
        return e, o

    res_e, res_s = empiler(proto["reserve"])
    par_e, par_s = empiler(proto["partage"])
    m1_e, m1_s = empiler(proto["motifs_tache1"])

    return {
        "dim_entree": np.array([d]),
        "dim_sortie": np.array([s]),
        "capacite_reserve": np.array([proto["capacite_reserve"]]),
        "capacite_partage": np.array([proto["capacite_partage"]]),
        "reserve_entrees": res_e,
        "reserve_sorties": res_s,
        "partage_entrees": par_e,
        "partage_sorties": par_s,
        "motifs_tache1_entrees": m1_e,
        "motifs_tache1_sorties": m1_s,
        "ecritures_reserve_rejeu": np.array([proto["ecritures_reserve_rejeu"]]),
        "cout": np.array([proto["cout"]]),
        "tache_courante": np.array([proto["tache_courante"]]),
        "tache1_initialisee": np.array([int(proto["tache1_initialisee"])]),
    }


def etat_depuis(etat):
    d = int(etat["dim_entree"][0])
    s = int(etat["dim_sortie"][0])

    def deempiler(e, o):
        return [
            [e[i].copy(), o[i].copy()] for i in range(e.shape[0])
        ]

    return {
        "dim_entree": d,
        "dim_sortie": s,
        "capacite_reserve": int(etat["capacite_reserve"][0]),
        "capacite_partage": int(etat["capacite_partage"][0]),
        "reserve": deempiler(etat["reserve_entrees"], etat["reserve_sorties"]),
        "partage": deempiler(etat["partage_entrees"], etat["partage_sorties"]),
        "motifs_tache1": deempiler(etat["motifs_tache1_entrees"], etat["motifs_tache1_sorties"]),
        "ecritures_reserve_rejeu": int(etat["ecritures_reserve_rejeu"][0]),
        "cout": int(etat["cout"][0]),
        "tache_courante": int(etat["tache_courante"][0]),
        "tache1_initialisee": bool(etat["tache1_initialisee"][0]),
    }


def _generer_motifs(rng, dim_entree, dim_sortie):
    taches = {}
    vus = set()
    for t in range(1, NB_TACHES + 1):
        motifs = []
        for _ in range(MOTIFS_PAR_TACHE):
            while True:
                entree = rng.integers(0, 2, size=dim_entree)
                cle = entree.tobytes()
                if cle not in vus:
                    vus.add(cle)
                    break
            sortie = rng.integers(0, 2, size=dim_sortie)
            motifs.append((entree.astype(np.float64), sortie.astype(np.float64)))
        taches[t] = motifs
    return taches


def _exactitude(proto, motifs):
    if not motifs:
        return 1.0
    correct = 0
    for entree, sortie in motifs:
        trouve = _chercher(proto, entree)
        if trouve is not None and np.array_equal(trouve, np.asarray(sortie, dtype=np.float64)):
            correct += 1
    return correct / len(motifs)


def _executer_graine(graine, dim_entree, dim_sortie):
    rng = np.random.default_rng(graine)
    proto = creer(dim_entree, dim_sortie)
    motifs = _generer_motifs(rng, dim_entree, dim_sortie)

    acquisitions = []
    for t in range(1, NB_TACHES + 1):
        proto["tache_courante"] = t
        apprendre(proto, motifs[t], rng)
        acquisitions.append(_exactitude(proto, motifs[t]))
        if t == REJEU_PLAN[0][0]:
            _labo.phase("rejeu_2")
            _rejouer_tache1(proto)
        elif t == REJEU_PLAN[1][0]:
            _labo.phase("rejeu_3")
            _rejouer_tache1(proto)

    _labo.phase("mesure_rts")
    retention_tache_suivie = _exactitude(proto, motifs[1])

    anciens = []
    for t in range(1, NB_TACHES):
        anciens.extend(motifs[t])
    retention = _exactitude(proto, anciens)

    tous = []
    for t in range(1, NB_TACHES + 1):
        tous.extend(motifs[t])
    generalisation = _exactitude(proto, tous)

    capacite_totale_effective = proto["capacite_reserve"] + proto["capacite_partage"]

    return {
        "acquisition": float(np.mean(acquisitions)),
        "generalisation": generalisation,
        "retention": retention,
        "retention_tache_suivie": retention_tache_suivie,
        "cout": int(proto["cout"]),
        "capacite_totale_effective": int(capacite_totale_effective),
        "ecritures_reserve_rejeu": int(proto["ecritures_reserve_rejeu"]),
        "rts_denominateur": MOTIFS_PAR_TACHE,
    }


def _verifier_phases():
    anomalies = []
    phases = _labo.phases
    idx_mesure = [i for i, p in enumerate(phases) if p == "mesure_rts"]
    if len(idx_mesure) != len(SEEDS):
        anomalies.append("nombre de phases mesure_rts (%d) != nombre de graines (%d)" % (len(idx_mesure), len(SEEDS)))
    for k, idx in enumerate(idx_mesure):
        debut = idx_mesure[k - 1] + 1 if k > 0 else 0
        sous = phases[debut:idx]
        if "rejeu_2" not in sous or "rejeu_3" not in sous:
            anomalies.append("mesure_rts prise avant rejeu (graine %d)" % k)
    return anomalies


def _verifier_anomalies(metrics):
    anomalies = []
    for nom in ("acquisition", "generalisation", "retention", "retention_tache_suivie"):
        v = metrics[nom]
        if not (0.0 <= v <= 1.0):
            anomalies.append("valeur hors [0,1]: %s=%r" % (nom, v))
    for ligne in metrics["par_graine"]:
        for nom in ("acquisition", "retention_tache_suivie"):
            v = ligne[nom]
            if not (0.0 <= v <= 1.0):
                anomalies.append("valeur hors [0,1] (graine %d): %s=%r" % (ligne["graine"], nom, v))
    if not isinstance(metrics["cout"], int):
        anomalies.append("cout non entier: %r" % metrics["cout"])
    if metrics["capacite_totale_effective"] != CAPACITE_TOTALE:
        anomalies.append("capacite_totale_effective != %d: %r" % (CAPACITE_TOTALE, metrics["capacite_totale_effective"]))
    anomalies.extend(_verifier_phases())
    return anomalies


def main(dim_entree=16, dim_sortie=8):
    _labo.reset()
    par_graine = []
    rts_vals = []
    cout_total = 0
    som_acq = 0.0
    som_ret = 0.0
    som_gen = 0.0
    som_rts = 0.0
    ecritures_rejeu_total = 0
    capacite_finale = CAPACITE_TOTALE
    rts_denominateur = MOTIFS_PAR_TACHE

    for graine in SEEDS:
        res = _executer_graine(graine, dim_entree, dim_sortie)
        par_graine.append({
            "graine": graine,
            "acquisition": res["acquisition"],
            "retention_tache_suivie": res["retention_tache_suivie"],
        })
        rts_vals.append(res["retention_tache_suivie"])
        cout_total += res["cout"]
        som_acq += res["acquisition"]
        som_ret += res["retention"]
        som_gen += res["generalisation"]
        som_rts += res["retention_tache_suivie"]
        ecritures_rejeu_total += res["ecritures_reserve_rejeu"]
        capacite_finale = res["capacite_totale_effective"]
        rts_denominateur = res["rts_denominateur"]

    n = len(SEEDS)
    metrics = {
        "acquisition": som_acq / n,
        "generalisation": som_gen / n,
        "retention": som_ret / n,
        "retention_tache_suivie": som_rts / n,
        "cout": int(cout_total),
        "capacite_totale_effective": int(capacite_finale),
        "ecritures_reserve_rejeu": int(ecritures_rejeu_total),
        "rts_denominateur": int(rts_denominateur),
        "rts_valeurs_distinctes": sorted(set(round(v, 6) for v in rts_vals)),
        "reserve_alimentee": bool(ecritures_rejeu_total > 0),
        "par_graine": par_graine,
    }
    metrics["anomalies"] = _verifier_anomalies(metrics)
    for cle, valeur in metrics.items():
        _labo.set(cle, valeur)
    return metrics


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dim_entree", type=int, default=16)
    parser.add_argument("--dim_sortie", type=int, default=8)
    parser.add_argument("--out", type=str, default="metrics.json")
    args = parser.parse_args()
    resultat = main(args.dim_entree, args.dim_sortie)
    with open(args.out, "w") as f:
        json.dump(resultat, f, indent=2)
    print(json.dumps(resultat, indent=2))
