"""Protection estimée sur l'activité ancienne ; test de changement de base."""
from pathlib import Path
import argparse,csv,json,hashlib
import numpy as np
from interference_partage import cues_for,probes

ETA=.05

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);out=p.parse_args().out;out.mkdir(exist_ok=False)
 rows=[];checks=[];raw={};metadata=[];capacity=[];noise_diagnostics=[]
 def check(name,err,tol=1e-10):
  assert err<tol,(name,err);checks.append({'name':name,'error':float(err),'tolerance':tol})
 reference={}
 for seed in range(13):
  if seed==0:r=np.eye(4)
  else:r=np.linalg.qr(np.random.default_rng(30000+seed).normal(size=(4,4)))[0]
  check(f'rotation_{seed}',np.max(abs(r.T@r-np.eye(4))))
  old=np.eye(4)[:2]@r.T;targets=np.eye(2)*.5
  stream=old[np.tile([0,1],500)];c=np.zeros((2,4));h=[c.copy()]
  for t,x in enumerate(stream):c+=ETA*np.outer(targets[t%2]-c@x,x);h.append(c.copy())
  initial=c.copy();cov=stream.T@stream/len(stream)
  centered=stream-stream.mean(axis=0)
  centered_values=np.linalg.eigvalsh(centered.T@centered/len(stream))
  centered_rank=int(sum(centered_values>1e-8*max(centered_values)))
  assert centered_rank==1
  values,vectors=np.linalg.eigh(cov);selected=values>1e-8*max(values);assert sum(selected)==2
  p_cov=vectors[:,selected]@vectors[:,selected].T
  indices=np.argsort(np.diag(cov),kind='stable')[-2:];p_diag=np.diag(np.isin(np.arange(4),indices).astype(float))
  fixed=np.diag([1.,1.,0.,0.]);oracle=r@fixed@r.T
  rnd=np.linalg.qr(np.random.default_rng(40000+seed).normal(size=(4,2)))[0];p_random=rnd@rnd.T
  transforms={'baseline':np.eye(4),'axes_fournis':np.eye(4)-fixed,'diag_activite':np.eye(4)-p_diag,'cov_activite':np.eye(4)-p_cov,'oracle_tourne':np.eye(4)-oracle,'aleatoire_fixe':np.eye(4)-p_random,'uniforme_02':.2*np.eye(4)}
  check(f'cov_oracle_{seed}',np.max(abs(p_cov-oracle)))
  raw[f's{seed}_rotation']=r;raw[f's{seed}_phase1_inputs']=stream;raw[f's{seed}_phase1_weights']=np.asarray(h);raw[f's{seed}_covariance']=cov
  for name,t in transforms.items():raw[f's{seed}_{name}_transform']=t
  for a in (0.,.25,.5,.75):
   cues,targs,solution=cues_for(a);cues=cues@r.T;solution=solution@r.T
   check(f'compatible_{seed}_{a}',np.max(abs(cues@solution.T-targs)))
   for name,transform in transforms.items():
    c=initial.copy();history=[c.copy()]
    for clock in range(2000):
     i=2+clock%2;c+=ETA*np.outer(targs[i]-c@cues[i],cues[i]@transform);history.append(c.copy())
    z,y=probes(c,cues);old_error=np.max(abs((c-initial)@old.T))
    if name in ('cov_activite','oracle_tourne'):check(f'conservation_{seed}_{a}_{name}',old_error)
    if name in ('baseline','cov_activite','oracle_tourne','uniforme_02'):
     canonical=c@r
     if seed==0:reference[a,name]=canonical.copy()
     else:check(f'equivariance_{seed}_{a}_{name}',np.max(abs(canonical-reference[a,name])))
    row={'seed':seed,'rotated':int(seed!=0),'a':a,'condition':name,'old_mse':float(np.mean((z[:2]-targs[:2])**2)),'new_mse':float(np.mean((z[2:]-targs[2:])**2)),'old_margin':float(np.mean([y[0,-1,0]-y[0,-1,1],y[1,-1,1]-y[1,-1,0]])),'new_margin':float(np.mean([y[2,-1,1]-y[2,-1,0],y[3,-1,0]-y[3,-1,1]])),'old_prediction_change':float(old_error),'max_abs_weight':float(np.max(np.abs(history)))}
    rows.append(row);key=f's{seed}_a{a}_{name}';raw[key+'_weights']=np.asarray(history);raw[key+'_probe']=y
  metadata.append({'seed':seed,'centered_rank':centered_rank,'eigenvalues':values.tolist(),'diag_selected_indices':indices.tolist(),'covariance_rank':int(sum(selected))})
  # Diagnostic séparé : bruit sur le SEUL canal de statistique, pas sur apprentissage initial.
  for sigma in (.001,.01,.1):
   noisy=stream+np.random.default_rng(50000+seed).normal(0,sigma,stream.shape)
   second=noisy.T@noisy/len(noisy)
   evn,vn=np.linalg.eigh(second);sel=evn>1e-8*max(evn);pn=vn[:,sel]@vn[:,sel].T
   noise_diagnostics.append({'seed':seed,'sigma':sigma,'selected_rank':int(sum(sel)),'remaining_projection_norm':float(np.linalg.norm(np.eye(4)-pn,2))})
   raw[f's{seed}_noise{sigma}_statistic_inputs']=noisy
   raw[f's{seed}_noise{sigma}_second_moment']=second
   assert int(sum(sel))==4
  # Exemple construit d'épuisement : quatre directions ont été observées.
  all_inputs=np.eye(4)@r.T;full_cov=all_inputs.T@all_inputs/4
  ev,vec=np.linalg.eigh(full_cov);p_all=vec[:,ev>1e-8*max(ev)]@vec[:,ev>1e-8*max(ev)].T
  update_direction=np.array([1.,2.,3.,4.])@(np.eye(4)-p_all)
  check(f'capacite_espace_plein_{seed}',np.max(abs(update_direction)))
  capacity.append({'seed':seed,'observed_rank':4,'projected_update_norm':float(np.linalg.norm(update_direction))})
 with (out/'mesures.csv').open('w',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
 np.savez_compressed(out/'donnees.npz',**raw)
 config={'eta':ETA,'phase1':1000,'phase2':2000,'rotations':13,'seed_identity':0,'random_rotation_seeds':'30001..30012','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'parent_sha256':hashlib.sha256((Path(__file__).parent/'interference_partage.py').read_bytes()).hexdigest(),'clipping':'ABSENT volontairement : bornes par coefficient non invariantes sous rotation ; changement explicite du modèle précédent','learning_protection':'second moment NON CENTRE des1000anciennes entrees et sous-espace eigenseuil1e-8lambda_max ; ne consulte pas les anciennes cibles pour calculer P','phase_boundary':'fournie par experimentateur ; P fige avant phase2','locality':'covariance inter-entrées et décomposition spectrale GLOBALes, pas mécanisme synaptique local démontré','resources':'matrice covariance4x4 + projecteur4x4 pour méthodecov, contre8poids ; aucune ancienne cible stockée dansP','metadata':metadata,'noise_diagnostic':noise_diagnostics,'noise_limit':'bruit ajouté uniquement aux observations utilisées pour la statistique ; pas test de tout le système appris sur données bruitées','capacity_control':capacity,'checks':checks}
 (out/'configuration.json').write_text(json.dumps(config,indent=2,ensure_ascii=False))
 summary=[]
 for name in transforms:
  sub=[row for row in rows if row['seed']!=0 and row['a']==.75 and row['condition']==name]
  summary.append({'condition':name,'median_old_mse':float(np.median([x['old_mse'] for x in sub])),'median_new_mse':float(np.median([x['new_mse'] for x in sub])),'min_old_mse':min(x['old_mse'] for x in sub),'max_old_mse':max(x['old_mse'] for x in sub)})
 (out/'resume.json').write_text(json.dumps(summary,indent=2));print(json.dumps({'checks':len(checks),'rows':len(rows),'summary':summary},indent=2))
if __name__=='__main__':main()
