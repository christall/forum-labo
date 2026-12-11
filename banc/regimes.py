#!/usr/bin/env python3
"""Essai descriptif hors contraction garantie, sans plasticité ni bruit dynamique."""
from pathlib import Path
import argparse,csv,json,hashlib
import numpy as np
from banc import matrices,simulate,ALPHA
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);out=p.parse_args().out
    out.mkdir(parents=True,exist_ok=False)
    raw={};rows=[];checks=[];steps=600
    # Étalon scalaire bistable : état nul instable, point positif calculé par dichotomie.
    lo,hi=.01,1.
    for _ in range(80):
        mid=(lo+hi)/2
        if np.tanh(2*mid)>mid:lo=mid
        else:hi=mid
    fixed=(lo+hi)/2
    tr=simulate(np.array([[2.]]),np.array([.01]),steps)
    error=float(abs(tr[-1,0]-fixed));assert error<1e-12
    checks.append({'name':'point_fixe_scalaire_calculable','error':error,'expected':fixed})
    assert np.all(simulate(np.array([[2.]]),np.zeros(1),steps)==0)
    checks.append({'name':'zero_exact_instable_sans_perturbation','error':0.})
    raw['controle_point_fixe']=tr
    for seed in range(20):
        source=matrices(seed,8)[0]['bidirectionnel'];source=source/np.linalg.norm(source,2)
        for gain in (.8,1.2,2.,4.):
            w=gain*source;raw[f's{seed}_g{gain}_W']=w
            linear_radius=float(max(abs(np.linalg.eigvals((1-ALPHA)*np.eye(16)+ALPHA*w))))
            initials={}
            for label,site,amp in [('impulsion',0,1.),('minuscule0',0,1e-6),('minuscule1',1,1e-6)]:
                x=np.zeros(16);x[site]=amp
                states=simulate(w,x,steps);initials[label]=states
                assert np.isfinite(states).all() and abs(states).max()<=1.+1e-12
                raw[f's{seed}_g{gain}_{label}']=states
                tail=states[-101:]
                rows.append({'seed':seed,'gain_norm2':gain,'initial':label,'zero_linear_radius':linear_radius,'zero_locally_unstable':int(linear_radius>1+1e-10),'norm_end':float(np.linalg.norm(states[-1])),'norm_max':float(np.linalg.norm(states,axis=1).max()),'tail_step_rms':float(np.sqrt(np.mean(np.diff(tail,axis=0)**2))),'tail_temporal_rms':float(np.sqrt(np.mean((tail-tail.mean(axis=0))**2))),'distance_tiny_sites_end':0.})
            difference=float(np.linalg.norm(initials['minuscule0'][-1]-initials['minuscule1'][-1]))
            for row in rows[-3:]:row['distance_tiny_sites_end']=difference
    with (out/'mesures.csv').open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
    np.savez_compressed(out/'trajectoires.npz',**raw)
    config={'steps':steps,'alpha':ALPHA,'seeds':list(range(20)),'gains_norm2':[.8,1.2,2.,4.],'plasticity':False,'geometry':False,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'banc_sha256':hashlib.sha256((Path(__file__).parent/'banc.py').read_bytes()).hexdigest(),'checks':checks,'trajectory_count':242,'note':'240 trajectoires de reseaux + 2 controles scalaires (second controle verifie, non archive car entierement nul).'}
    (out/'configuration.json').write_text(json.dumps(config,indent=2))
    summaries=[]
    for gain in config['gains_norm2']:
        sub=[r for r in rows if r['gain_norm2']==gain and r['initial']=='impulsion']
        summaries.append({'gain':gain,'unstable_zero_count':sum(r['zero_locally_unstable'] for r in sub),'median_norm_end':float(np.median([r['norm_end'] for r in sub])),'median_tail_step_rms':float(np.median([r['tail_step_rms'] for r in sub])),'median_distance_tiny_sites_end':float(np.median([r['distance_tiny_sites_end'] for r in sub]))})
    (out/'resume.json').write_text(json.dumps(summaries,indent=2))
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    for gain in config['gains_norm2']:
        sub=[r for r in rows if r['gain_norm2']==gain and r['initial']=='impulsion']
        axes[0].scatter([gain]*20,[r['norm_end'] for r in sub],alpha=.45)
        axes[1].scatter([gain]*20,[r['tail_step_rms'] for r in sub],alpha=.45)
    axes[0].set(xlabel='Norme opérateur de W',ylabel='Norme état au pas 600')
    axes[1].set(xlabel='Norme opérateur de W',ylabel='Variation RMS par pas, fin de trajectoire')
    axes[1].set_yscale('symlog',linthresh=1e-12)
    fig.suptitle('Poids fixes ; observations finies, pas identification d’attracteurs');fig.tight_layout();fig.savefig(out/'observations.png',dpi=160)
    print(json.dumps({'checks':checks,'summary':summaries},indent=2))
if __name__=='__main__':main()
