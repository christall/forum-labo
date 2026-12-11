#!/usr/bin/env python3
"""Interférence d'associations imposées, poids et états séparés ; aucun décodeur appris."""
from pathlib import Path
import argparse,csv,hashlib,json,platform
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ETA=.02
NINPUT=4
NOUTPUT=2
PHASE1=100
PHASE2=200
SNAPSHOTS=(0,10,25,50,100,200)
CONDITIONS=('repetition','inversion','nouveaux_indices','non_contingent','silence','rejeu_4_1','inversion_4_silence_1','inversion_gelee')

def events(kind,steps):
    inputs=np.zeros((steps,4));targets=np.zeros((steps,2))
    for t in range(steps):
        if kind=='silence':continue
        if kind=='non_contingent':cue,target=((0,0),(0,1),(1,0),(1,1))[t%4]
        elif kind in ('rejeu_4_1','inversion_4_silence_1'):
            if t%5==4:
                if kind=='inversion_4_silence_1':continue
                cue=(t//5)%2;target=cue
            else:cue=(4*(t//5)+t%5)%2;target=1-cue
        elif kind=='nouveaux_indices':cue=2+t%2;target=t%2
        else:cue=t%2;target=cue if kind=='repetition' else 1-cue
        inputs[t,cue]=1;targets[t,target]=1
    return inputs,targets

def update(c,a,target,rule,decay,frozen=False):
    if frozen:return c.copy()
    signal=target if rule=='hebb' else target-c@a
    return np.clip((1-decay)*c+ETA*np.outer(signal,a),0,1)

def expose(c,inputs,targets,rule,decay,frozen=False):
    history=[c.copy()]
    for a,b in zip(inputs,targets):
        c=update(c,a,b,rule,decay,frozen);history.append(c.copy())
    return np.asarray(history)

def probe(c,initial=None):
    # Quatre cues, sondés indépendamment ; états remis à zéro par défaut.
    y=np.zeros((4,13,2))
    if initial is not None:y[:,0]=initial
    for cue in range(4):
        for t in range(12):y[cue,t+1]=.75*y[cue,t]+.25*np.tanh(c[:,cue])
    expected=.75**12*y[:,0]+(1-.75**12)*np.tanh(c.T)
    assert np.max(abs(y[:,-1]-expected))<1e-12
    return y

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);out=p.parse_args().out
    out.mkdir(parents=True,exist_ok=False)
    rows=[];diagnostics=[];raw={};counts=[];checks=[]
    def check(name,err):
        assert err<1e-12,(name,err);checks.append({'controle':name,'erreur':float(err)})
    a1,b1=events('repetition',PHASE1);raw['phase1_inputs']=a1;raw['phase1_targets']=b1
    for rule in ('hebb','delta'):
        for decay in (0.,.01):
            phase1=expose(np.zeros((2,4)),a1,b1,rule,decay)
            prefix=f'{rule}_decay{decay}';raw[prefix+'_phase1']=phase1
            baseline=phase1[-1]
            if decay==0:
                expected=np.zeros((2,4));expected[0,0]=expected[1,1]=1 if rule=='hebb' else 1-.98**50
                check(prefix+'_phase1_analytique',np.max(abs(baseline-expected)))
            for condition in CONDITIONS:
                a,b=events(condition,PHASE2);key=prefix+'_'+condition
                history=expose(baseline.copy(),a,b,rule,decay,condition=='inversion_gelee')
                raw[key+'_inputs']=a;raw[key+'_targets']=b;raw[key+'_weights']=history
                counts.append({'rule':rule,'decay':decay,'condition':condition,'pair_counts':(b.T@a).tolist(),'silence_steps':int(np.sum(a.sum(axis=1)==0))})
                check(key+'_phase1_preservee',np.max(abs(history[0]-baseline)))
                if condition=='silence':check(key+'_silence_analytique',np.max(abs(history[-1]-baseline*(1-decay)**200)))
                if condition=='inversion_gelee':check(key+'_gele',np.max(abs(history-baseline)))
                if decay==0 and condition=='nouveaux_indices':check(key+'_colonnes_disjointes',np.max(abs(history[:,:,:2]-baseline[:,:2])))
                if decay==0 and condition=='inversion':
                    expected=np.zeros((2,4))
                    if rule=='hebb':expected[:,:2]=1
                    else:
                        expected[0,0]=expected[1,1]=(1-.98**50)*.98**100
                        expected[1,0]=expected[0,1]=1-.98**100
                    check(key+'_inversion_analytique',np.max(abs(history[-1]-expected)))
                for stage in SNAPSHOTS:
                    c=history[stage];y=probe(c);raw[key+f'_probe{stage}']=y
                    # Vieille tâche :0->0,1->1. Nouvelle : inversion ou indices distincts.
                    inverse=condition in ('inversion','inversion_gelee','rejeu_4_1','inversion_4_silence_1')
                    cues=(2,3) if condition=='nouveaux_indices' else (0,1)
                    old=[];new=[]
                    for j in range(2):
                        old.append(float(y[j,-1,j]-y[j,-1,1-j]))
                        cue=cues[j];target=1-j if inverse else j
                        new.append(float(y[cue,-1,target]-y[cue,-1,1-target]))
                    if inverse:check(key+f'_objectifs_incompatibles_{stage}',max(abs(np.array(old)+np.array(new))))
                    row={'rule':rule,'decay':decay,'condition':condition,'phase2_step':stage,'old_margin_0':old[0],'old_margin_1':old[1],'old_mean':float(np.mean(old)),'new_margin_0':new[0],'new_margin_1':new[1],'new_mean':float(np.mean(new)),'weights_changed_frob':float(np.linalg.norm(c-baseline)),'old_preactivation_mse':float(np.mean((c[:,:2]-np.eye(2))**2))}
                    rows.append(row)
                # Diagnostic final : reset etat, reset poids+etat, reset poids seul.
                last=b[-1]
                for name,c,initial in [('etat_zero_poids_conserves',history[-1],np.zeros(2)),('poids_zero_etat_zero',np.zeros((2,4)),np.zeros(2)),('poids_zero_etat_residuel',np.zeros((2,4)),last)]:
                    y=probe(c,initial);raw[key+'_diagnostic_'+name]=y
                    if name=='poids_zero_etat_zero':check(key+'_reset_total',float(max(abs(y).flat)))
                    if name=='poids_zero_etat_residuel':check(key+'_residu_etat',float(max(abs(y[:,-1]-.75**12*last).flat)))
                    for cue in (0,1):diagnostics.append({'rule':rule,'decay':decay,'condition':condition,'diagnostic':name,'cue':cue,'margin_old':float(y[cue,-1,cue]-y[cue,-1,1-cue])})
    for filename,items in [('mesures.csv',rows),('diagnostics.csv',diagnostics)]:
        with (out/filename).open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(items[0]));writer.writeheader();writer.writerows(items)
    np.savez_compressed(out/'donnees.npz',**raw)
    config={'eta':ETA,'inputs':NINPUT,'outputs':NOUTPUT,'phase1':PHASE1,'phase2':PHASE2,'snapshots':SNAPSHOTS,'decays':[0,.01],'rules':['hebb:clip((1-decay)C+eta outer(target,input),0,1)','delta:clip((1-decay)C+eta outer(target-C@input,input),0,1)'],'supervision':'entree et cible imposees, one-hot ; aucune autonomie ni nouveaux codes appris','probe':'12 pas, y=.75y+.25tanh(C@input), etat initial0, poids figes','delta_target':'erreur sur preactivation C@input ; cible1 n est pas sortie tanh1','non_contingent':'pas de cible nouvelle deterministe unique ; new_mean conventionnelle identique a ancienne, ne vaut pas score acquisition','global_decay':'decroissance de tous les poids a chaque presentation, y compris silence, sauf gele qui bloque tout','checks':checks,'pair_counts':counts,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'python':platform.python_version(),'numpy':np.__version__}
    (out/'configuration.json').write_text(json.dumps(config,indent=2,ensure_ascii=False))
    final=[r for r in rows if r['phase2_step']==200]
    (out/'resume.json').write_text(json.dumps(final,indent=2))
    fig,axes=plt.subplots(1,2,figsize=(12,4))
    for ax,rule in zip(axes,('hebb','delta')):
        for condition in ('inversion','nouveaux_indices','non_contingent','silence','rejeu_4_1','inversion_4_silence_1'):
            sub=[r for r in rows if r['rule']==rule and r['decay']==0 and r['condition']==condition]
            ax.plot([r['phase2_step'] for r in sub],[r['old_mean'] for r in sub],marker='.',label=condition)
        ax.set(title=rule+' ; sans décroissance',xlabel='Présentations de phase2',ylabel='Marge ancienne association après reset état');ax.axhline(0,color='gray',ls='--')
    axes[1].legend(fontsize=7);fig.suptitle('Cibles imposées ; entrées one-hot ; pas apprentissage autonome');fig.tight_layout();fig.savefig(out/'observations.png',dpi=160);plt.close(fig)
    print(json.dumps({'checks':len(checks),'measure_rows':len(rows),'end_no_decay':[r for r in final if r['decay']==0]},indent=2))
if __name__=='__main__':main()
