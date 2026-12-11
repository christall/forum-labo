#!/usr/bin/env python3
"""Exploration 002 : séquences, perturbation commune et interaction non linéaire."""
from pathlib import Path
import argparse,csv,json,hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from banc import matrices,ALPHA


def run(w,events,steps,nonlinear):
    states=np.zeros((steps+1,len(w)),dtype=np.float64)
    for t in range(steps+1):
        if t in events: states[t]+=events[t]
        if t<steps:
            z=w@states[t]
            states[t+1]=(1-ALPHA)*states[t]+ALPHA*(np.tanh(z) if nonlinear else z)
    return states


def sequence(w,gap,amp,order,mask,probe,nonlinear,steps):
    v=np.eye(len(w));events={}
    if mask[0]:events[0]=amp*v[order[0]]
    if mask[1]:events[gap]=amp*v[order[1]]
    if probe:events[2*gap]=.5*v[2]
    return run(w,events,steps,nonlinear)


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);out=p.parse_args().out
    out.mkdir(parents=True,exist_ok=False)
    rows=[];checks=[];norms=[];summaries=[]
    for seed in range(12):
        ws,_=matrices(seed,8);raw={}
        for name,w in ws.items():
            raw[name+'_W']=w;norms.append({'seed':seed,'condition':name,'norm2':float(np.linalg.norm(w,2))})
            for gap in (4,16):
                steps=2*gap+80;post=2*gap
                for amp in (.1,1.):
                    for nonlinear in (False,True):
                        for probe in (False,True):
                            trajectories={}
                            for label,order in [('AB',(0,1)),('BA',(1,0))]:
                                pieces={}
                                for mask in ((0,0),(1,0),(0,1),(1,1)):
                                    trajectory=sequence(w,gap,amp,order,mask,probe,nonlinear,steps)
                                    key=f'{name}_g{gap}_a{amp}_nl{int(nonlinear)}_p{int(probe)}_{label}_{mask[0]}{mask[1]}'
                                    raw[key]=trajectory;pieces[mask]=trajectory
                                interaction=pieces[1,1]-pieces[1,0]-pieces[0,1]+pieces[0,0]
                                trajectories[label]=(pieces,interaction)
                                if not nonlinear:
                                    err=float(np.max(abs(interaction)));assert err<1e-12
                                    checks.append(err)
                            ab,ba=trajectories['AB'][0][1,1],trajectories['BA'][0][1,1]
                            orderdist=np.linalg.norm(ab-ba,axis=1)/(amp*np.sqrt(2))
                            nonlinear_order=trajectories['AB'][1]-trajectories['BA'][1]
                            interactiondist=np.linalg.norm(nonlinear_order,axis=1)/amp
                            # Après la dernière entrée identique, la contraction doit reprendre.
                            q=1-ALPHA+ALPHA*np.linalg.norm(w,2)
                            assert np.all(orderdist[post+1:]<=q*orderdist[post:-1]+1e-13)
                            # Contribution de l'événement ANCIEN, à dernier événement identique.
                            first_effect=np.linalg.norm(ab-trajectories['AB'][0][0,1],axis=1)/amp
                            row={'seed':seed,'condition':name,'gap':gap,'amplitude':amp,'nonlinear':int(nonlinear),'probe':int(probe),'linear_interaction_max':float(max(abs(nonlinear_order).flat)) if not nonlinear else 0.,'order_at_common_probe':float(orderdist[post]),'old_event_at_probe':float(first_effect[post]),'interaction_at_probe':float(interactiondist[post]),'interaction_peak_post':float(max(interactiondist[post:]))}
                            for delay in (1,8,32,64):
                                row[f'order_delay_{delay}']=float(orderdist[post+delay])
                                row[f'interaction_delay_{delay}']=float(interactiondist[post+delay])
                            rows.append(row)
        np.savez_compressed(out/f'trajectoires-seed-{seed:02}.npz',**raw)
    with (out/'mesures.csv').open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
    config={'seeds':list(range(12)),'gaps':[4,16],'amplitudes':[.1,1.],'probe_common':'impulsion +0.5 site2 à 2*gap ou absente','inputs':'impulsions additives dans etat aux temps 0 et gap ; conventions conservées par contrôle linéaire','masks':['00','10','01','11'],'contrast':'R_AB-R_BA avec R=x11-x10-x01+x00','post_duration':80,'alpha':ALPHA,'plasticity':False,'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'matrices_source_sha256':hashlib.sha256((Path(__file__).parent/'banc.py').read_bytes()).hexdigest(),'linear_checks':len(checks),'max_linear_error':max(checks),'rows':len(rows),'trajectory_count':len(rows)*8,'norms':norms}
    (out/'configuration.json').write_text(json.dumps(config,indent=2,ensure_ascii=False))
    for name in ws:
        for amp in (.1,1.):
            sub=[r for r in rows if r['condition']==name and r['amplitude']==amp and r['gap']==4 and r['nonlinear']==1 and r['probe']==1]
            summaries.append({'condition':name,'amplitude':amp,'median_order_probe':float(np.median([r['order_at_common_probe'] for r in sub])),'median_nonlinear_order_probe':float(np.median([r['interaction_at_probe'] for r in sub])),'median_old_event_probe':float(np.median([r['old_event_at_probe'] for r in sub]))})
    (out/'resume.json').write_text(json.dumps(summaries,indent=2))
    fig,axes=plt.subplots(1,2,figsize=(11,4))
    for amp in (.1,1.):
        vals=[r for r in rows if r['condition']=='bidirectionnel' and r['gap']==4 and r['nonlinear']==1 and r['probe']==1 and r['amplitude']==amp]
        for ax,prefix in zip(axes,['order','interaction']):
            med=[np.median([r[f'{prefix}_delay_{d}'] for r in vals]) for d in (1,8,32,64)]
            ax.semilogy([1,8,32,64],med,marker='o',label=f'amplitude {amp}')
    for ax in axes:ax.set_xlabel('Délai après impulsion commune');ax.legend()
    axes[0].set_ylabel('Distance AB–BA normalisée');axes[1].set_ylabel('Interaction temporelle non linéaire normalisée')
    fig.suptitle('Bidirectionnel ; intervalle 4 ; médianes de 12 tirages ; poids fixes');fig.tight_layout();fig.savefig(out/'observations.png',dpi=160);plt.close(fig)
    print(json.dumps({'trajectories':config['trajectory_count'],'linear_checks':len(checks),'max_linear_error':max(checks),'summary':summaries},indent=2))
if __name__=='__main__':main()
