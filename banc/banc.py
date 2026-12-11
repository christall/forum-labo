#!/usr/bin/env python3
"""Banc 001 : dynamique fixe après une impulsion initiale, sans apprentissage."""
from pathlib import Path
import argparse, csv, hashlib, json, platform
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ALPHA=.25

def simulate(w, initial, steps, nonlinear=True):
    states=np.empty((steps+1,len(initial)),dtype=np.float64)
    states[0]=initial
    for t in range(steps):
        z=w@states[t]
        states[t+1]=(1-ALPHA)*states[t]+ALPHA*(np.tanh(z) if nonlinear else z)
    return states

def verify():
    checks=[]
    def check(name,error,tol=1e-12):
        assert error<tol,(name,error)
        checks.append({'controle':name,'erreur_max':float(error),'tolerance':tol})
    t=np.arange(81)
    for weight in (0.,.6):
        observed=simulate(np.array([[weight]]),np.ones(1),80,False)[:,0]
        check('relaxation_lineaire_'+str(weight),np.max(abs(observed-(1-ALPHA+ALPHA*weight)**t)))
    # Dynamique effective A'=r A ; B'=r B+g A.
    r,g=.8,.1
    w=np.array([[(r-(1-ALPHA))/ALPHA,0],[g/ALPHA,(r-(1-ALPHA))/ALPHA]])
    observed=simulate(w,np.array([1.,0.]),80,False)
    expected=np.zeros(81);expected[1:]=g*t[1:]*r**(t[1:]-1)
    check('transmission_cascade_analytique',np.max(abs(observed[:,1]-expected)))
    check('absence_impulsion',np.max(abs(simulate(w,np.zeros(2),80))))
    check('absence_couplage_B',np.max(abs(simulate(np.diag([.6,.6]),np.array([1.,0.]),80)[:,1])))
    # La meme matrice doit avoir la meme trajectoire sous permutation coherente.
    perm=np.array([1,0])
    check('permutation_etiquettes',np.max(abs(simulate(w[np.ix_(perm,perm)],np.array([0.,1.]),80,False)-observed[:,perm])))
    # Reproductibilite exacte de deux appels identiques ; aucune geometrie implementee.
    check('reproductibilite_exacte',np.max(abs(simulate(w,np.array([1.,0.]),80)-simulate(w,np.array([1.,0.]),80))))
    return checks

def matrices(seed,n):
    rng=np.random.default_rng(seed)
    a=rng.normal(0,1/np.sqrt(n),(n,n));b=rng.normal(0,1/np.sqrt(n),(n,n))
    c=rng.normal(0,1/np.sqrt(n),(n,n));d=rng.normal(0,1/np.sqrt(n),(n,n))
    zero=np.zeros((n,n))
    base=np.block([[a,zero],[zero,b]])
    uni=np.block([[a,zero],[.35*c,b]])
    bi=np.block([[a,.35*d],[.35*c,b]])
    # Repartir EXACTEMENT les valeurs non nulles de base sur d'autres connexions.
    values=base[base!=0].copy();rng.shuffle(values)
    shuffled=np.zeros_like(base)
    positions=rng.choice(base.size,len(values),replace=False)
    shuffled.flat[positions]=values
    ws={'deconnecte':base,'A_vers_B':uni,'bidirectionnel':bi,'repartition':shuffled}
    # Facteur COMMUN : conserve les poids internes dans les trois premiers bras.
    scale=.8/max(np.linalg.norm(w,2) for w in ws.values())
    return {k:w*scale for k,w in ws.items()},scale

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=False)
    checks=verify();n=8;steps=160;seeds=20
    rows=[];raw={};meta=[]
    for seed in range(seeds):
        ws,scale=matrices(seed,n)
        assert np.array_equal(np.sort(ws['deconnecte'][ws['deconnecte']!=0]),np.sort(ws['repartition'][ws['repartition']!=0]))
        for name,w in ws.items():
            norm=float(np.linalg.norm(w,2)); assert norm<=.800000000001
            raw[f's{seed}_{name}_W']=w
            meta.append({'seed':seed,'condition':name,'nonzeros':int(np.count_nonzero(w)),'frob':float(np.linalg.norm(w)),'norm2':norm,'spectral_radius':float(max(abs(np.linalg.eigvals(w)))),'contraction_bound':1-ALPHA+ALPHA*norm,'common_scale':scale})
            for amplitude in (.1,1.):
                for site in (0,1):
                    x=np.zeros(2*n);x[site]=amplitude
                    for nonlinear in (False,True):
                        trajectory=simulate(w,x,steps,nonlinear)
                        raw[f's{seed}_{name}_a{amplitude}_site{site}_nl{int(nonlinear)}']=trajectory
                        # Etat present distingue impulsion et silence, aucune lecture apprise.
                        distance=np.linalg.norm(trajectory,axis=1)/amplitude
                        assert np.all(distance[1:] <= (1-ALPHA+ALPHA*norm)*distance[:-1]+1e-14)
                        threshold=1e-3
                        above=np.flatnonzero(distance>=threshold)
                        rows.append({'seed':seed,'condition':name,'amplitude':amplitude,'site':site,'nonlinear':int(nonlinear),'area_distance':float(np.sum(distance)),'last_above_1e_3':int(above[-1]) if len(above) else -1,'censored':int(distance[-1]>=threshold),'peak_B_normalized':float(np.max(np.linalg.norm(trajectory[:,n:],axis=1))/amplitude),'distance_final':float(distance[-1]), **{f'last_above_{th:g}':int(np.flatnonzero(distance>=th)[-1]) if np.any(distance>=th) else -1 for th in (1e-2,1e-4)}})
                        if name=='deconnecte': assert np.all(trajectory[:,n:]==0)
    # Contraste entre deux stimuli de meme amplitude sur deux neurones distincts.
    pair_rows=[]
    for seed in range(seeds):
        for amp in (.1,1.):
            for site in (0,1):
                for nl in (0,1):
                    assert np.array_equal(raw[f's{seed}_deconnecte_a{amp}_site{site}_nl{nl}'][:,:n],raw[f's{seed}_A_vers_B_a{amp}_site{site}_nl{nl}'][:,:n])
    for seed in range(seeds):
        for name in ws:
            for amp in (.1,1.):
                for nl in (0,1):
                    delta=raw[f's{seed}_{name}_a{amp}_site0_nl{nl}']-raw[f's{seed}_{name}_a{amp}_site1_nl{nl}']
                    initial_norm=np.linalg.norm(delta[0])
                    for region,part in [('A',delta[:,:n]),('B',delta[:,n:]),('ensemble',delta)]:
                        dist=np.linalg.norm(part,axis=1)/initial_norm
                        pair_rows.append({'seed':seed,'condition':name,'amplitude':amp,'nonlinear':nl,'region':region,'peak_normalized':float(max(dist)),'area_distance':float(sum(dist)),**{f'last_above_{th:g}':int(np.flatnonzero(dist>=th)[-1]) if np.any(dist>=th) else -1 for th in (1e-2,1e-3,1e-4)}})
    def write_csv(filename,data):
        with (args.out/filename).open('w',newline='') as f:
            wr=csv.DictWriter(f,fieldnames=list(data[0]));wr.writeheader();wr.writerows(data)
    write_csv('mesures.csv',rows);write_csv('matrices.csv',meta);write_csv('contrastes_stimuli.csv',pair_rows)
    np.savez_compressed(args.out/'trajectoires.npz',**raw)
    config={'alpha':ALPHA,'n_par_module':n,'steps':steps,'seeds':list(range(seeds)),'amplitudes':[.1,1.],'sites':[0,1],'norm2_max':.8,'stimulation':'etat initial impulsion vs silence ; aucune entree ensuite','plasticite':False,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'python':platform.python_version(),'numpy':np.__version__,'controles':checks}
    (args.out/'configuration.json').write_text(json.dumps(config,indent=2,ensure_ascii=False))
    fig,axes=plt.subplots(1,2,figsize=(11,4))
    for name in ws:
        curves=[np.linalg.norm(raw[f's{s}_{name}_a1.0_site0_nl1'],axis=1) for s in range(seeds)]
        axes[0].semilogy(np.arange(steps+1),np.median(curves,axis=0),label=name)
        vals=[r['last_above_1e_3'] for r in rows if r['condition']==name and r['nonlinear']==1 and r['amplitude']==1. and r['site']==0]
        axes[1].scatter([name]*len(vals),vals,alpha=.4,s=15)
    axes[0].axhline(1e-3,color='gray',ls='--');axes[0].set(xlabel='Pas après impulsion',ylabel='Distance à la trajectoire silencieuse',ylim=(1e-12,2));axes[0].legend(fontsize=8)
    axes[1].set(ylabel='Dernier pas au-dessus de 0,001',title='20 tirages ; une impulsion, poids fixes');axes[1].tick_params(axis='x',rotation=25)
    fig.tight_layout();fig.savefig(args.out/'observations.png',dpi=160);plt.close(fig)
    summary=[]
    for name in ws:
        subset=[r for r in rows if r['condition']==name and r['nonlinear']==1 and r['amplitude']==1. and r['site']==0]
        vals=[r['last_above_1e_3'] for r in subset]
        summary.append({'condition':name,'median_last_above':float(np.median(vals)),'min':min(vals),'max':max(vals),'median_peak_B':float(np.median([r['peak_B_normalized'] for r in subset]))})
    (args.out/'resume.json').write_text(json.dumps(summary,indent=2));print(json.dumps({'controles_ok':len(checks),'trajectoires':len(rows),'resume':summary},indent=2))
if __name__=='__main__':main()
