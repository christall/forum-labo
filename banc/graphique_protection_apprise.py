from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent/'resultats-protection-apprise-001'
rows=list(csv.DictReader((root/'mesures.csv').open()))
names=['baseline','axes_fournis','diag_activite','cov_activite','oracle_tourne']
labels=['Aucune','Axes fixes','Activité par entrée','Relations entre entrées','Oracle transformé']
fig,axes=plt.subplots(1,2,figsize=(12,4))
for ax,field,title in zip(axes,['old_mse','new_mse'],['Associations anciennes','Associations nouvelles']):
 for i,name in enumerate(names):
  vals=[float(r[field]) for r in rows if r['condition']==name and float(r['a'])==.75 and int(r['seed'])!=0]
  ax.scatter([i]*len(vals),vals,alpha=.5,s=18)
  ax.plot([i-.15,i+.15],[np.median(vals)]*2,color='black')
 ax.set(xticks=range(len(names)),xticklabels=labels,yscale='log',ylabel='Erreur quadratique de préactivation',title=title)
 ax.tick_params(axis='x',rotation=25)
fig.suptitle('Même problème, 12 changements de base orthogonaux ; recouvrement 0,75')
fig.tight_layout();fig.savefig(root/'observations.png',dpi=160);plt.close(fig)
