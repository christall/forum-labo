"""Audit des propositions du forum003 sur les données du banc001, sans ajustement."""
from pathlib import Path
import csv,json,hashlib
import numpy as np
root=Path(__file__).resolve().parent
out=root/'audit-forum003';out.mkdir(exist_ok=False)
data=np.load(root/'resultats-001/trajectoires.npz')
measure=list(csv.DictReader((root/'resultats-001/mesures.csv').open()))
rows=[];paired=[];max_reconstruction=0.
for seed in range(20):
    eigs={};duration={}
    for name in ('deconnecte','A_vers_B','bidirectionnel','repartition'):
        w=data[f's{seed}_{name}_W'];j=.75*np.eye(16)+.25*w
        eig=np.linalg.eigvals(j);rho=float(max(abs(eig)));eigs[name]=rho
        norm=float(np.linalg.norm(j,2));assert norm<=.95+1e-12
        comm=float(np.linalg.norm(j.T@j-j@j.T))
        x=np.zeros(16);x[0]=1.
        # Puissances matricielles, calcul indépendant de la récurrence de simulate().
        reconstruction=np.array([np.linalg.matrix_power(j,t)@x for t in range(161)])
        stored=data[f's{seed}_{name}_a1.0_site0_nl0']
        err=float(abs(reconstruction-stored).max());max_reconstruction=max(max_reconstruction,err);assert err<1e-12
        row=[r for r in measure if int(r['seed'])==seed and r['condition']==name and r['nonlinear']=='1' and r['amplitude']=='1.0' and r['site']=='0'][0]
        duration[name]=int(row['last_above_1e_3'])
        rows.append({'seed':seed,'condition':name,'rho_J':rho,'norm2_J':norm,'commutateur_JtJ_JJt':comm,'asymetrie_J_Jt':float(np.linalg.norm(j-j.T)),'duree_tanh':duration[name],'linear_reconstruction_error':err,'active_weights':int(np.count_nonzero(w))})
    assert abs(eigs['deconnecte']-eigs['A_vers_B'])<1e-12
    paired.append({'seed':seed,'delta_rho_uni':eigs['A_vers_B']-eigs['deconnecte'],'delta_duree_uni':duration['A_vers_B']-duration['deconnecte']})
for name,items in [('matrices.csv',rows),('comparaisons.csv',paired)]:
    with (out/name).open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(items[0]));wr.writeheader();wr.writerows(items)
# Matrice normale non symétrique : asymétrie n'est pas non-normalité.
r=np.array([[0.,-1.],[1.,0.]])
normal_counterexample={'asymetrie':float(np.linalg.norm(r-r.T)),'commutateur':float(np.linalg.norm(r.T@r-r@r.T))}
summary={'max_delta_rho_uni':max(abs(r['delta_rho_uni']) for r in paired),'median_delta_duration_uni':float(np.median([r['delta_duree_uni'] for r in paired])),'max_norm2_J':max(r['norm2_J'] for r in rows),'max_linear_reconstruction_error':max_reconstruction,'normal_nonsymmetric_example':normal_counterexample,'active_weights':{name:sorted(set(r['active_weights'] for r in rows if r['condition']==name)) for name in ('deconnecte','A_vers_B','bidirectionnel','repartition')},'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(out/'resume.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
