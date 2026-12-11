"""Graphiques dérivés des mesures archivées ; aucun nouvel entraînement."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent/'resultats-partage-001'
rows=list(csv.DictReader((root/'resume.csv').open()))
fig,axes=plt.subplots(1,2,figsize=(11,4))
colors={'nouveaux_seuls':'tab:red','placebo_4_silence':'tab:orange','replay_4_1':'tab:blue','mix_equilibre':'tab:green','gele':'gray'}
for name in colors:
    final=[r for r in rows if r['condition']==name and r['role']=='ancien' and int(r['clock'])==2000]
    axes[0].plot([float(r['a']) for r in final],[float(r['marge_sortie_moyenne']) for r in final],marker='o',label=name,color=colors[name])
    series=[r for r in rows if r['condition']==name and r['role']=='ancien' and float(r['a'])==.75]
    axes[1].plot([int(r['clock']) for r in series],[float(r['mse_preactivation']) for r in series],marker='o',color=colors[name])
axes[0].axhline(0,color='black',ls='--');axes[0].set(xlabel='Recouvrement imposé a',ylabel='Marge ancienne association, après phase2')
axes[1].set(xlabel='Présentations de phase2 ; a=0,75',ylabel='Erreur quadratique ancienne, préactivation')
axes[0].legend(fontsize=7);fig.suptitle('Deux tâches compatibles ; enseignant et codes imposés ; aucun état résiduel')
fig.tight_layout();fig.savefig(root/'observations.png',dpi=160);plt.close(fig)
