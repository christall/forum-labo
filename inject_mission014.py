# -*- coding: utf-8 -*-
"""Injection mission 014 dans config.yaml (thème labo-autonome, VM).
- Remplace le champ `mission:` (colonne 0) jusqu'à la prochaine clé racine
  par un bloc scalaire `mission: |` indenté de 2 espaces.
- Ajuste tours 5→8, max_allers_retours_outils 10→12, cout_max_session_eur 1.5→2.5
  par remplacements textuels ciblés (assertion d'unicité sur chacun).
- Jamais de parse/dump YAML (détruirait les commentaires).
"""
import re
import sys
from pathlib import Path

p = Path("config.yaml")
txt = p.read_text(encoding="utf-8")
lignes = txt.split("\n")

i0 = next(i for i, l in enumerate(lignes) if l.startswith("mission:"))
i1 = next(i for i in range(i0 + 1, len(lignes))
          if re.match(r"^[A-Za-z_][A-Za-z0-9_]*:", lignes[i]))
assert lignes[i1].startswith("forum:"), lignes[i1]

mission = Path("mission-014.md").read_text(encoding="utf-8").rstrip("\n")
contenu = ["mission: |"] + [
    ("  " + l) if l.strip() else "" for l in mission.split("\n")]
lignes[i0:i1] = contenu
txt2 = "\n".join(lignes)

for ancien, nouveau in (("  tours: 5\n", "  tours: 8\n"),
                        ("  max_allers_retours_outils: 10\n",
                         "  max_allers_retours_outils: 12\n"),
                        ("  cout_max_session_eur: 1.5\n",
                         "  cout_max_session_eur: 2.5\n")):
    assert txt2.count(ancien) == 1, f"{ancien!r} : {txt2.count(ancien)} occurrence(s)"
    txt2 = txt2.replace(ancien, nouveau)

p.write_text(txt2, encoding="utf-8")
print(f"OK : mission remplacée (lignes {i0+1}→{i1}), 3 champs ajustés, "
      f"{len(txt2)} octets écrits")
