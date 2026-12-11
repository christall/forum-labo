#!/usr/bin/env python3
"""Interference sous representations imposees partagees, associations compatibles."""
from pathlib import Path
import argparse,csv,hashlib,json,platform
import numpy as np

ETA=.05
SNAPSHOTS=(0,100,500,1000,2000)
ALPHAS=(0.,.25,.5,.75)
PROBE_STEPS=12
READOUT_ALPHA=.25


def cues_for(a):
    b=np.sqrt(1-a*a)
    cues=np.eye(4)
    cues[2]=[a,0,b,0]
    cues[3]=[0,a,0,b]
    targets=np.array([[.5,0],[0,.5],[0,.5],[.5,0]])
    solution=np.array([[.5,0,-.5*a/b,.5/b],[0,.5,.5/b,-.5*a/b]])
    return cues,targets,solution


def train_initial():
    c=np.zeros((2,4));history=[c.copy()]
    cues,targets,_=cues_for(0.)
    ids=np.tile([0,1],500)
    for i in ids:
        c=np.clip(c+ETA*np.outer(targets[i]-c@cues[i],cues[i]),-1,1)
        history.append(c.copy())
    return c,np.asarray(history),ids


def stream_for(name):
    ids=[];new_index=0;old_index=0
    if name in ('nouveaux_seuls','gele'):
        return np.tile([2,3],1000)
    for clock in range(2000):
        if name in ('replay_4_1','placebo_4_silence'):
            new=clock%5<4
        elif name=='mix_equilibre':
            new=clock%4<2
        else:
            raise ValueError(name)
        if new:
            ids.append(2+new_index%2);new_index+=1
        elif name=='placebo_4_silence':
            ids.append(-1)
        else:
            ids.append(old_index%2);old_index+=1
    return np.array(ids)


def probes(c,cues):
    z=cues@c.T
    ys=np.zeros((4,PROBE_STEPS+1,2))
    for t in range(PROBE_STEPS):
        ys[:,t+1]=.75*ys[:,t]+.25*np.tanh(z)
    return z,ys


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',required=True,type=Path)
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=False)
    raw={};checks=[];metrics=[];summary=[];counts=[]
    def check(name,error,tol=1e-12):
        assert error<tol,(name,error)
        checks.append({'nom':name,'erreur_max':float(error),'tolerance':tol})
    initial,history,phase1_ids=train_initial()
    raw['phase1_poids']=history
    raw['phase1_ids']=phase1_ids
    raw['phase1_cues']=np.eye(4)[phase1_ids]
    raw['phase1_targets']=np.eye(2)[phase1_ids]*.5
    expected=np.zeros((2,4));expected[0,0]=expected[1,1]=.5*(1-.95**500)
    check('phase1_formule_analytique',float(np.max(abs(initial-expected))))
    clipping_total=0
    cases=('nouveaux_seuls','replay_4_1','placebo_4_silence','mix_equilibre','gele')
    for a in ALPHAS:
        cues,targets,solution=cues_for(a)
        tag=f'a{a:g}'
        raw[tag+'_cues']=cues;raw[tag+'_targets']=targets;raw[tag+'_solution_exacte']=solution
        check(tag+'_normes_cues',float(np.max(abs(np.linalg.norm(cues,axis=1)-1))))
        check(tag+'_compatibilite_solution',float(np.max(abs(cues@solution.T-targets))))
        assert np.max(abs(solution))<1
        for name in cases:
            key=tag+'_'+name
            ids=stream_for(name)
            stream_cues=np.array([cues[i] if i>=0 else np.zeros(4) for i in ids])
            stream_targets=np.array([targets[i] if i>=0 else np.zeros(2) for i in ids])
            raw[key+'_ids']=ids;raw[key+'_flux_cues']=stream_cues;raw[key+'_flux_targets']=stream_targets
            c=initial.copy();cs=[c.copy()];snap_cs=[];snap_ys=[];snap_z=[]
            clip_count=0
            for clock in range(2001):
                if clock in SNAPSHOTS:
                    z,y=probes(c,cues)
                    snap_cs.append(c.copy());snap_ys.append(y);snap_z.append(z)
                    expected_y=(1-.75**PROBE_STEPS)*np.tanh(z)
                    check(key+f'_sonde_{clock}',float(np.max(abs(y[:,-1]-expected_y))))
                    for i in range(4):
                        target_index=int(np.argmax(targets[i]))
                        metrics.append({'a':a,'condition':name,'clock':clock,'cue':i,'role':'ancien' if i<2 else 'nouveau','mse_preactivation':float(np.mean((z[i]-targets[i])**2)),'marge_preactivation':float(z[i,target_index]-z[i,1-target_index]),'sortie_B0':float(y[i,-1,0]),'sortie_B1':float(y[i,-1,1]),'marge_sortie':float(y[i,-1,target_index]-y[i,-1,1-target_index]),'mse_sortie_contre_cible_sonde':float(np.mean((y[i,-1]-(1-.75**PROBE_STEPS)*np.tanh(targets[i]))**2))})
                    for role,indices in [('ancien',[0,1]),('nouveau',[2,3])]:
                        summary.append({'a':a,'condition':name,'clock':clock,'role':role,'mse_preactivation':float(np.mean((z[indices]-targets[indices])**2)),'marge_sortie_moyenne':float(np.mean([y[i,-1,int(np.argmax(targets[i]))]-y[i,-1,1-int(np.argmax(targets[i]))] for i in indices]))})
                if clock==2000:break
                if name!='gele':
                    cue=stream_cues[clock];target=stream_targets[clock]
                    before_clip=c+ETA*np.outer(target-c@cue,cue)
                    clip_count+=int(np.count_nonzero(abs(before_clip)>1))
                    c=np.clip(before_clip,-1,1)
                cs.append(c.copy())
            raw[key+'_poids_historique']=np.asarray(cs)
            raw[key+'_poids_snapshots']=np.asarray(snap_cs)
            raw[key+'_sondes_trajectoires']=np.asarray(snap_ys)
            raw[key+'_sondes_preactivations']=np.asarray(snap_z)
            if name=='nouveaux_seuls':
                expected_new=initial.copy()
                for i in (2,3):
                    expected_new+=(1-.95**1000)*np.outer(targets[i]-initial@cues[i],cues[i])
                check(key+'_solution_dynamique_delta',float(np.max(abs(c-expected_new))))
            clipping_total+=clip_count
            assert np.all(np.isfinite(cs))
            counts.append({'a':a,'condition':name,'phase2_clock':2000,'cue0':int(sum(ids==0)),'cue1':int(sum(ids==1)),'cue2':int(sum(ids==2)),'cue3':int(sum(ids==3)),'silence':int(sum(ids==-1)),'clipping_effectif':clip_count,'poids_abs_max':float(np.max(np.abs(cs)))})
            if name=='gele':check(key+'_poids_geles',float(np.max(abs(c-initial))))
            if a==0 and name in ('nouveaux_seuls','placebo_4_silence'):
                check(key+'_colonnes_anciennes_inchangees',float(np.max(abs(c[:,:2]-initial[:,:2]))))
            # Reset total : preactivation et sortie doivent etre rigoureusement nulles.
            zero_z,zero_y=probes(np.zeros((2,4)),cues)
            check(key+'_reset_total',float(max(np.max(abs(zero_z)),np.max(abs(zero_y)))))
    assert clipping_total==0,clipping_total
    for filename,data in [('mesures.csv',metrics),('resume.csv',summary),('expositions.csv',counts)]:
        with (args.out/filename).open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
    np.savez_compressed(args.out/'donnees.npz',**raw)
    config={'eta':ETA,'decay':0,'clip':[-1,1],'phase1_presentations':1000,'phase2_clock':2000,'snapshot_clock':SNAPSHOTS,'recouvrement_a':ALPHAS,'regle':'C <- clip(C+.05*outer(target-C@cue,cue),-1,1)','sonde':'etat initial0, poids figes, 12pas y <-.75y+.25tanh(C@cue)','conception':'representations, cibles et signe des poids imposes ; apprentissage supervise de coefficients, pas de representations apprises','hasard':'aucun tirage aleatoire ; pas de repetitions statistiques','comparaisons':'replay vs placebo : memes1600 nouveaux, replay400 anciens vs400 silences ; mix1000nouveaux+1000anciens ; nouveaux seuls2000nouveaux ; gele2000nouveaux sans mise a jour','clipping_effectif_total':clipping_total,'controles':checks,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'python':platform.python_version(),'numpy':np.__version__}
    (args.out/'configuration.json').write_text(json.dumps(config,indent=2,ensure_ascii=False))
    final=[r for r in summary if r['clock']==2000]
    print(json.dumps({'controles_ok':len(checks),'clipping_effectif':clipping_total,'final':final},indent=2,ensure_ascii=False))
if __name__=='__main__':main()
