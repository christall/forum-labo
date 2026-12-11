#!/bin/bash
# Push quotidien du labo vers GitHub (repo privé christall/forum-labo).
# 11/12/2026 — à exécuter après la sauvegarde restic (cron 4h05).
# N'échoue jamais violemment : si le repo distant est absent, le commit
# local est fait quand même et le push réessaiera au passage suivant.
cd /home/ubuntu/forum-themes/labo-autonome || exit 1
export GIT_SSH_COMMAND="ssh -i /home/ubuntu/.ssh/id_ed25519_github_labo -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
python3 -c "
import sqlite3
c = sqlite3.connect('registre.sqlite')
open('registre-dump.sql','w').write('\n'.join(c.iterdump()) + '\n')
" || { echo "$(date -u '+%F %T') pousser_github : ECHEC dump registre"; exit 1; }
git add -A
if git diff --cached --quiet; then
  echo "$(date -u '+%F %T') pousser_github : rien à pousser"
  exit 0
fi
git commit -q -m "labo $(date -u '+%F %H:%M UTC')" || true
if git push -q origin master 2>> logs/pousser-github.log; then
  echo "$(date -u '+%F %T') pousser_github : push OK"
else
  echo "$(date -u '+%F %T') pousser_github : push ECHEC (repo distant absent ?) — le commit local est fait"
fi
