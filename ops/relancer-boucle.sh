#!/bin/bash
# Relance la boucle 3 temps (opérateur). Redirections ABSOLUES : le log est
# tenu par ce script, jamais par les fds de la session SSH qui le lance.
cd /home/ubuntu/forum-themes/labo-autonome || exit 1
exec /home/ubuntu/forum/.venv/bin/python3 -u serie/enchainer_serie.py \
    --serie serie/serie-boucle-3-temps.yaml --premiere 305 \
    >> /home/ubuntu/forum-themes/labo-autonome/logs/serie-boucle.log 2>&1
