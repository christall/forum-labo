set -eu
cd "$(dirname "$0")/.."
backup=$(mktemp -d backups/reprise007-XXXXXXXX 2>/dev/null || mktemp -d reprise-007/sauvegarde-XXXXXXXX)
cp -p config.yaml "$backup/config.yaml"
for axis in A B; do
  .venv/bin/python - "$axis" <<'PY'
from pathlib import Path
import sqlite3
import sys
import yaml
import model_canonique as mc

axis = sys.argv[1]
mission = Path(f"mission-007-{axis}.md")
with sqlite3.connect("registre.sqlite") as db:
    hyp, = db.execute("SELECT id FROM hypotheses WHERE cycle=7 AND mission_fichier=?",
                      (mission.name,)).fetchone()
text = mission.read_text()
model = mc.construire_modele(text)
assert len(model["invariants"]) == 5 and not mc.defauts_modele(model)
text += (
    f"\n## Exécution de ce cycle\n\nHypothèse du registre pour les outils : {hyp}. "
    "Tour 1 : fixer le protocole pilote, le critère et les cas nuls. "
    "Tour 2 : produire et exécuter un premier calcul dans les outils disponibles. "
    "Tour 3 : rendre les métriques, le chemin des artefacts, les paramètres, les limites et le verdict provisoire. "
    "Décrire les interfaces avant tout appel à un banc existant. "
    "Si l’exécution est bloquée, documenter l’erreur et livrer la spécification de reprise. "
    "Les autres variantes peuvent suivre dans un cycle ultérieur.\n\n"
    + Path("memoire-scientifique-006.md").read_text()
)
path = Path("config.yaml")
config = yaml.safe_load(path.read_text())
config["mission"] = text
assert config["forum"]["outils_experimentaux"]
temp = path.with_name("config.yaml.reprise-007")
temp.write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False))
temp.chmod(path.stat().st_mode & 0o777)
temp.replace(path)
PY
  echo "START $axis $(date -u +%FT%TZ)"
  status=0
  timeout --signal=TERM --kill-after=45s 12m .venv/bin/python -u forum.py --headless --tours 3 > "reprise-007/console-$axis.log" 2>&1 || status=$?
  echo "END $axis code=$status $(date -u +%FT%TZ)"
done
