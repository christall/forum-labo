import numpy as np

ATTESTATIONS = []


def attester(phase, **metriques):
    rec = {"phase": phase}
    rec.update(metriques)
    ATTESTATIONS.append(rec)
    return rec


def attestations():
    return list(ATTESTATIONS)


def _classe(y):
    return int(np.argmax(y))


def _bruiter(rng, graine, bruit_bits):
    x = graine.copy()
    if bruit_bits > 0:
        k = int(rng.randint(1, bruit_bits + 1))
        idx = rng.choice(len(x), size=k, replace=False)
        x[idx] = 1.0 - x[idx]
    return x


def generer_taches(rng, dim_entree, dim_sortie, n_taches,
                   exemples_par_tache, test_par_tache, bruit_bits):
    taches = []
    for t in range(n_taches):
        graine = rng.randint(0, 2, size=dim_entree).astype(np.float64)
        classe = t % dim_sortie
        cible = np.zeros(dim_sortie, dtype=np.float64)
        cible[classe] = 1.0
        entrainement = [(graine.copy(), cible)]
        for _ in range(exemples_par_tache - 1):
            entrainement.append((_bruiter(rng, graine, bruit_bits), cible))
        test = [(_bruiter(rng, graine, bruit_bits), cible)
                for _ in range(test_par_tache)]
        taches.append({
            "graine": graine,
            "classe": classe,
            "entrainement": entrainement,
            "test": test,
        })
    return taches


def _repondre_source(code, proto, x):
    t0 = proto["n_table_trouve"]
    c0 = proto["n_reponses_couche"]
    y = code.repondre(proto, x)
    if proto["n_table_trouve"] > t0:
        src = "table"
    elif proto["n_reponses_couche"] > c0:
        src = "couche"
    else:
        src = "table_defaut"
    return y, src


def mesurer_accuracy(code, proto, exemples):
    if not exemples:
        return 1.0
    ok = 0
    for x, y in exemples:
        rep = code.repondre(proto, x)
        if _classe(rep) == _classe(y):
            ok += 1
    return ok / len(exemples)


def run_experience(args, code):
    rng = np.random.RandomState(args.seed)
    proto = code.creer(args.dim_entree, args.dim_sortie)

    attester("demarrage", dim_entree=args.dim_entree, dim_sortie=args.dim_sortie,
             bruit_bits=args.bruit_bits, n_taches=args.n_taches,
             capacite_table=args.capacite_table, lr=args.lr, seed=args.seed)

    taches = generer_taches(rng, args.dim_entree, args.dim_sortie, args.n_taches,
                            args.exemples_par_tache, args.test_par_tache,
                            args.bruit_bits)

    acquis = []
    gen = []
    retention_tache_suivie_vals = []
    hist_retention = []
    hist_norme_W = []
    hist_norme_dW = []
    hist_table_tranchee = []
    hist_couche_tranchee = []

    for t, tache in enumerate(taches):
        code.apprendre(proto, tache["entrainement"], rng)
        attester("apprentissage", tache=t)

        norme_W = float(np.linalg.norm(proto["W"]))
        norme_dW = float(proto["norme_dW_etape"])
        hist_norme_W.append(norme_W)
        hist_norme_dW.append(norme_dW)

        acc_acq = mesurer_accuracy(code, proto, tache["entrainement"])
        acquis.append(acc_acq)
        attester("acquisition", tache=t, valeur=acc_acq)

        acc_gen = mesurer_accuracy(code, proto, tache["test"])
        gen.append(acc_gen)
        attester("generalisation", tache=t, valeur=acc_gen)

        # Retention mesuree A CETTE ETAPE sur toutes les taches vues jusqu'ici,
        # avec decomposition table/couche mesuree au meme moment.
        total_ok = 0
        total_n = 0
        table_ok = 0
        table_n = 0
        couche_ok = 0
        couche_n = 0
        for j in range(t + 1):
            for x, y in taches[j]["test"]:
                rep, src = _repondre_source(code, proto, x)
                correct = (_classe(rep) == _classe(y))
                total_n += 1
                if correct:
                    total_ok += 1
                if src in ("table", "table_defaut"):
                    table_n += 1
                    if correct:
                        table_ok += 1
                else:
                    couche_n += 1
                    if correct:
                        couche_ok += 1
        ret_etape = total_ok / total_n if total_n else 0.0
        hist_retention.append(ret_etape)
        hist_table_tranchee.append({"correct": table_ok, "denominateur": table_n,
                                    "valeur": (table_ok / table_n) if table_n else None})
        hist_couche_tranchee.append({"correct": couche_ok, "denominateur": couche_n,
                                     "valeur": (couche_ok / couche_n) if couche_n else None})
        attester("retention_etape", tache=t, valeur=ret_etape,
                 table_correct=table_ok, table_denominateur=table_n,
                 couche_correct=couche_ok, couche_denominateur=couche_n)

        if t >= 1:
            acc_suivie = mesurer_accuracy(code, proto, taches[t - 1]["test"])
            retention_tache_suivie_vals.append(acc_suivie)
            attester("retention_tache_suivie", tache=t, cible=t - 1, valeur=acc_suivie)

    # Cout de memoire de la table SEULE (la couche W,b n'est pas comptee :
    # elle ne doit pas faire varier le cout, cf. v011 cout inchange).
    cout = proto["n_motifs"] * (args.dim_entree + args.dim_sortie)

    # Etat serialise : attester W et b presents.
    etat = code.etat_vers(proto)
    proto2 = code.etat_depuis(etat)
    roundtrip_ok = (
        np.allclose(proto["W"], proto2["W"])
        and np.allclose(proto["b"], proto2["b"])
        and np.allclose(proto["table_entrees"], proto2["table_entrees"])
        and proto2["n_motifs"] == proto["n_motifs"]
    )

    n_table_trouve = int(proto["n_table_trouve"])
    invalidation = (n_table_trouve == 0)
    if invalidation:
        note = ("INVALIDATION DU CADRAGE I4 : sous p002=%d la table n'a trouve "
                "aucun motif (n_table_trouve=0). Le test mesurerait 'couche seule', "
                "pas 'priorite table d'abord'." % args.bruit_bits)
    else:
        note = ("Cadrage I4 valide : la table a tranche %d requetes sous p002=%d; "
                "la couche n'a repondu que sur les absences." %
                (n_table_trouve, args.bruit_bits))

    compteurs = {
        "n_requetes": int(proto["n_requetes"]),
        "n_table_trouve": int(proto["n_table_trouve"]),
        "n_table_absent": int(proto["n_table_absent"]),
        "n_appels_couche": int(proto["n_appels_couche"]),
        "n_reponses_couche": int(proto["n_reponses_couche"]),
    }

    final = {
        "acquisition": float(np.mean(acquis)),
        "generalisation": float(np.mean(gen)),
        "retention": float(hist_retention[-1]),
        "retention_tache_suivie": float(np.mean(retention_tache_suivie_vals))
        if retention_tache_suivie_vals else None,
        "cout": float(cout),
    }

    metrics = {
        "final": final,
        "retention_par_etape": hist_retention,
        "acquisition_par_etape": acquis,
        "generalisation_par_etape": gen,
        "retention_tache_suivie_par_etape": retention_tache_suivie_vals,
        "norme_W_par_etape": hist_norme_W,
        "norme_dW_par_etape": hist_norme_dW,
        "compteurs": compteurs,
        "retention_table_tranchee": hist_table_tranchee[-1],
        "retention_couche_tranchee": hist_couche_tranchee[-1],
        "retention_table_tranchee_par_etape": hist_table_tranchee,
        "retention_couche_tranchee_par_etape": hist_couche_tranchee,
        "cadrage_I4": {
            "p002": args.bruit_bits,
            "n_table_trouve": n_table_trouve,
            "n_table_absent": int(proto["n_table_absent"]),
            "invalidation_I4": invalidation,
            "note": note,
        },
        "etat_vers_cles": sorted(etat.keys()),
        "W_et_b_dans_etat_vers": ("W" in etat) and ("b" in etat),
        "etat_vers_roundtrip_ok": bool(roundtrip_ok),
        "attestations": ATTESTATIONS,
    }

    attester("fin", **final)

    return metrics, proto
