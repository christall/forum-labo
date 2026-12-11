"""Vérification locale des propositions du forum004, masques oracle déclarés."""
from pathlib import Path
import csv,itertools,json,hashlib
import numpy as np
from interference_partage import cues_for,train_initial,probes

root=Path(__file__).resolve().parent;out=root/'resultats-protection-001';out.mkdir(exist_ok=False)
initial,_,_=train_initial();raw={};rows=[];checks=[]
conditions={'baseline':np.ones(4),'differentiel_02':np.array([.2,.2,1,1]),'uniforme_02':np.full(4,.2)}
for frozen in itertools.combinations(range(4),2):
 m=np.ones(4);m[list(frozen)]=0;conditions['gele_'+''.join(map(str,frozen))]=m
for a in (0.,.25,.5,.75):
 cues,targets,solution=cues_for(a)
 raw[f'a{a}_cues']=cues;raw[f'a{a}_targets']=targets
 for name,mask in conditions.items():
  c=initial.copy();weights=[c.copy()];clipping=0
  for t in range(2000):
   i=2+t%2
   before=c+.05*np.outer(targets[i]-c@cues[i],cues[i])*mask[None,:]
   clipping+=int(np.count_nonzero(abs(before)>1))
   c=np.clip(before,-1,1);weights.append(c.copy())
  z,y=probes(c,cues)
  row={'a':a,'condition':name,'clipping':clipping,'old_mse':float(np.mean((z[:2]-targets[:2])**2)),'new_mse':float(np.mean((z[2:]-targets[2:])**2)),'old_margin':float(np.mean([y[0,-1,0]-y[0,-1,1],y[1,-1,1]-y[1,-1,0]])),'new_margin':float(np.mean([y[2,-1,1]-y[2,-1,0],y[3,-1,0]-y[3,-1,1]]))}
  rows.append(row);key=f'a{a}_{name}';raw[key+'_weights']=np.asarray(weights);raw[key+'_probe']=y;raw[key+'_mask']=mask
  if name=='gele_01':
   err=float(np.max(abs(c[:,:2]-initial[:,:2])));assert err<1e-12
   checks.append({'a':a,'check':'poids_anciens_inchanges','error':err})
   assert row['new_mse']<1e-14
  # Contrôle analytique de mise à jour sur chaque entrée nouvelle orthogonale.
  expected=initial.copy()
  for cue_id in (2,3):
   u=cues[cue_id];mu=float(np.dot(u*mask,u))
   if mu:
    expected+=np.outer(targets[cue_id]-initial@u,u*mask)*(1-(1-.05*mu)**1000)/mu
  if clipping==0:
   error=float(np.max(abs(c-expected)));assert error<1e-12
   checks.append({'a':a,'condition':name,'check':'poids_solution_analytique_finie','error':error})
with (out/'mesures.csv').open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
np.savez_compressed(out/'donnees.npz',**raw)
config={'eta':.05,'phase2':2000,'a':[0,.25,.5,.75],'supervision':'codes/cibles imposés ; masque fixe fourni par concepteur, pas appris','masks':'six gels exhaustifs de deux colonnes, différentielle [.2,.2,1,1], uniforme [.2]*4, baseline','checks':checks,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'source_parent_sha256':hashlib.sha256((root/'interference_partage.py').read_bytes()).hexdigest()}
(out/'configuration.json').write_text(json.dumps(config,indent=2,ensure_ascii=False))
print(json.dumps({'checks':len(checks),'a075':[r for r in rows if r['a']==.75]},indent=2))
