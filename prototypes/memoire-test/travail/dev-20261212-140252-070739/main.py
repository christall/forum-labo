import argparse
import json

import code
import _labo


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dim_entree", type=int, default=16)
    p.add_argument("--dim_sortie", type=int, default=4)
    p.add_argument("--bruit_bits", "--p002", type=int, default=2, dest="bruit_bits")
    p.add_argument("--n_taches", type=int, default=4)
    p.add_argument("--exemples_par_tache", type=int, default=6)
    p.add_argument("--test_par_tache", type=int, default=6)
    p.add_argument("--capacite_table", type=int, default=12)
    p.add_argument("--lr", type=float, default=0.2)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--metrics", type=str, default="metrics.json")
    args = p.parse_args()

    code.PARAMS["bruit_bits"] = args.bruit_bits
    code.PARAMS["lr"] = args.lr
    code.PARAMS["capacite_table"] = args.capacite_table

    metrics, _proto = _labo.run_experience(args, code)

    with open(args.metrics, "w") as f:
        json.dump(metrics, f, indent=2)

    fin = metrics["final"]
    print(json.dumps(fin))
    print("n_table_trouve=%d n_reponses_couche=%d invalidation_I4=%s"
          % (metrics["compteurs"]["n_table_trouve"],
             metrics["compteurs"]["n_reponses_couche"],
             metrics["cadrage_I4"]["invalidation_I4"]))


if __name__ == "__main__":
    main()
