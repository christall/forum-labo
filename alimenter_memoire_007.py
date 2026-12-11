"""Import idempotent des décisions de reprise dans un registre déjà présent."""
import argparse
from pathlib import Path
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("theme", type=Path)
args = parser.parse_args()
theme = args.theme.resolve(strict=True)
database = theme / "registre.sqlite"
if not database.is_file():
    parser.error(f"registre introuvable dans {theme}")
sys.path.insert(0, str(theme))

import registre
from sandbox_experience import ecrire_manifeste

with registre.connecter(database) as con:
    ids = {}
    for axis, question, status in (
        ("A", "Le classement du crédit améliore-t-il la rétention sur des tâches réservées, à acquisition comparable ?", "en_cours"),
        ("B", "Une organisation en assemblages récurrents améliore-t-elle le transfert d’une règle d’adaptation ?", "proposee"),
    ):
        mission = f"mission-007-{axis}.md"
        (theme / mission).read_text(encoding="utf-8")
        row = con.execute(
            "SELECT id FROM hypotheses WHERE cycle=7 AND mission_fichier=?",
            (mission,),
        ).fetchone()
        ids[axis] = row[0] if row else registre.enregistrer_hypothese(
            con, 7, question, mission_fichier=mission, statut=status,
        )

    for name, script, dossier, summary in (
        ("audit-independant-006", "banc/importance_synaptique.py",
         "banc/resultats-importance-006",
         "Signe vérifié. Égalité en propre. Avantage descriptif du crédit sous bruit "
         "sur douze flux et une seule géométrie. Robustesse et transfert ouverts."),
        ("audit-candidat-20261118", "banc/audit-labo-20261118/test_protection.py",
         "banc/audit-labo-20261118",
         "JSON reproduit. Colonnes disjointes, aucune interférence attendue. "
         "Facteur deux erroné sur le gradient du score, masque médian inchangé."),
    ):
        manifest = ecrire_manifeste(theme / dossier)
        exists = con.execute(
            "SELECT 1 FROM experiences WHERE campagne=? AND sha256_manifeste=?",
            (name, manifest),
        ).fetchone()
        if not exists:
            registre.enregistrer_experience(
                con, ids["A"], name, script=script, dossier_resultat=dossier,
                sha256_manifeste=manifest, resume=summary, succes=True,
            )

    memory = "memoire-scientifique-006.md"
    (theme / memory).read_text(encoding="utf-8")
    if not con.execute(
        "SELECT 1 FROM sessions_forum WHERE cycle=6 AND analyse_fichier=?", (memory,)
    ).fetchone():
        registre.enregistrer_session_forum(
            con, 6, "Audit externe. Le manifeste distant 002 est vérifié. "
            "Les deux MSE sondent des tâches distinctes après phase 2. Sept bras, "
            "gel fixe pour axes_fournis. L’audit du signe repart de zéro. "
            "Le rejet d’un protocole au cycle 005 ne réfute pas son hypothèse générale.",
            analyse_fichier=memory,
        )
    print(f"Hypothèses de reprise : A={ids['A']}, B={ids['B']}")
