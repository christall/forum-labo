#!/usr/bin/env python3
"""Etalon impose d'association locale : distingue etat transitoire et poids.
Aucun apprentissage autonome, aucune architecture generale : supervision forte.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import platform
import numpy as np

ETA=.02
LAMBDA=.01
MAX_WEIGHT=1.
ALPHA=.25
STEPS=100
PROBE_STEPS=12


def update(c,a,b,decay,plastic=True):
    if not plastic:
        return c.copy()
    return np.clip((1-decay)*c+ETA*np.outer(b,a),0.,MAX_WEIGHT)


def schedule(kind):
    # Les lignes correspondent a des PRESENTATIONS SIMULTANEES imposees.
    if kind=='associe':
        pairs=[(0,0),(1,1)]*50
    elif kind=='inverse':
        pairs=[(0,1),(1,0)]*50
    elif kind=='non_contingent':
        pairs=[(0,0),(0,1),(1,0),(1,1)]*25
    else:
        raise ValueError(kind)
    a=np.eye(2)[[p[0] for p in pairs]]
    b=np.eye(2)[[p[1] for p in pairs]]
    return a,b


def train(a,b,decay=0.,plastic=True):
    c=np.zeros((2,2),dtype=np.float64)
    history=[c.copy()]
    for ai,bi in zip(a,b):
        c=update(c,ai,bi,decay,plastic)
        history.append(c.copy())
    # Pendant l'exposition, les etats postsynaptiques sont imposes par l'humain.
    return c,np.asarray(history),b[-1].copy()


def probe(c,initial_state):
    # Entrees seules maintenues 12 pas ; aucun target et aucune plasticite.
    outputs=np.empty((2,PROBE_STEPS+1,2))
    for cue in range(2):
        state=initial_state.copy()
        outputs[cue,0]=state
        a=np.eye(2)[cue]
        for t in range(PROBE_STEPS):
            state=(1-ALPHA)*state+ALPHA*np.tanh(c@a)
            outputs[cue,t+1]=state
    return outputs


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    raw={};checks=[];rows=[]
    def verify(name,err,tol=1e-12):
        assert err<tol,(name,err)
        checks.append({'nom':name,'erreur_max':float(err),'tolerance':tol})
    # eta=.02, lambda=.01 : controle analytique independant de la comparaison.
    for n in (30,100):
        c=np.zeros((2,2));history=[c.copy()]
        for t in range(n):
            c=update(c,np.array([1.,0.]),np.array([1.,0.]),LAMBDA)
            history.append(c.copy())
        expected=min(MAX_WEIGHT,ETA*(1-(1-LAMBDA)**n)/LAMBDA)
        verify(f'formule_synapse_coactive_{n}_pas',abs(c[0,0]-expected))
        raw[f'controle_decay_{n}_poids']=np.asarray(history)
    # Decroissance seule, sous le plafond : nouvelle verification calculable.
    c=np.array([[.8,0],[0,0]])
    for _ in range(40):
        c=update(c,np.zeros(2),np.zeros(2),LAMBDA)
    verify('decroissance_sans_coactivation',abs(c[0,0]-.8*.99**40))

    trained={}
    for kind in ('associe','inverse','non_contingent'):
        a,b=schedule(kind)
        assert len(a)==STEPS and np.array_equal(a.sum(axis=0),[50,50])
        assert np.array_equal(b.sum(axis=0),[50,50])
        c,history,last_state=train(a,b)
        trained[kind]=(c,last_state)
        raw[f'{kind}_entrees']=a;raw[f'{kind}_cibles_imposees']=b
        raw[f'{kind}_poids_historique']=history
        raw[f'{kind}_table_cooccurrences']=b.T@a
        # lambda=0 neutralise le vieillissement ; permutation des presentations.
        rng=np.random.default_rng(20261116)
        permutation=rng.permutation(STEPS)
        c_perm,_,_=train(a[permutation],b[permutation])
        verify(f'invariance_ordre_exposition_{kind}',np.max(abs(c-c_perm)))
    verify('poids_associes_calculables',np.max(abs(trained['associe'][0]-np.eye(2))))
    verify('poids_inverses_calculables',np.max(abs(trained['inverse'][0]-np.fliplr(np.eye(2)))))
    verify('poids_non_contingents_calculables',np.max(abs(trained['non_contingent'][0]-.5)))

    a,b=schedule('associe')
    frozen,frozen_history,last_state=train(a,b,plastic=False)
    raw['gele_poids_historique']=frozen_history
    verify('poids_geles_inchanges',np.max(abs(frozen)))
    cases={
        'associe_reset_etat':(trained['associe'][0],np.zeros(2)),
        'inverse_reset_etat':(trained['inverse'][0],np.zeros(2)),
        'non_contingent_reset_etat':(trained['non_contingent'][0],np.zeros(2)),
        'gele_reset_etat':(frozen,np.zeros(2)),
        'associe_reset_poids_et_etat':(np.zeros((2,2)),np.zeros(2)),
        'associe_sans_reset_etat':trained['associe'],
        'reset_poids_seulement_etat_conserve':(np.zeros((2,2)),trained['associe'][1]),
    }
    for name,(c,initial) in cases.items():
        y=probe(c,initial)
        raw[f'{name}_poids_sonde']=c
        raw[f'{name}_etat_initial_sonde']=initial
        raw[f'{name}_sorties_sonde']=y
        expected=(1-ALPHA)**PROBE_STEPS*initial[None,:]+(1-(1-ALPHA)**PROBE_STEPS)*np.tanh(c.T)
        verify('sonde_analytique_'+name,np.max(abs(y[:,-1]-expected)))
        for cue in range(2):
            correct=cue
            margin=float(y[cue,-1,correct]-y[cue,-1,1-correct])
            # Lecture FIXE selon association A1-B1/A2-B2, y compris cas inverse.
            rows.append({'condition':name,'cue':cue,'sortie_B1':float(y[cue,-1,0]),'sortie_B2':float(y[cue,-1,1]),'marge_lecture_fixe':margin,'plastique_pendant_sonde':False})
    non=probe(trained['non_contingent'][0],np.zeros(2))
    verify('non_contingent_marges_nulles',np.max(abs(non[:,-1,0]-non[:,-1,1])))
    reset=probe(np.zeros((2,2)),np.zeros(2))
    verify('reset_total_reponse_nulle',np.max(abs(reset)))
    assert np.all(np.isfinite(np.asarray([r['marge_lecture_fixe'] for r in rows])))
    np.savez_compressed(args.out/'donnees.npz',**raw)
    with (args.out/'mesures.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    config={
        'eta':ETA,'lambda_comparaison':0.,'lambda_controle_analytique':LAMBDA,'borne_poids':MAX_WEIGHT,
        'n_entrees':2,'n_sorties':2,'presentations':STEPS,'alpha_sonde':ALPHA,'pas_sonde':PROBE_STEPS,
        'regle':'C <- clip((1-lambda)*C + eta*outer(B_impose,A_impose),0,1)',
        'exposition':'A et B simultanement imposes ; comptes exacts 50 activations par neurone',
        'sonde':'entree seule maintenue ; B suivant equation a fuite ; poids figes ; lecture fixe',
        'comparaison':'lambda=0 pour neutraliser les differences de vieillissement entre chronologies ; pas preuve pour lambda=.01',
        'hasard':'aucun dans les conditions ; graine 20261116 pour verification permutation uniquement',
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'python':platform.python_version(),'numpy':np.__version__,'controles':checks,
    }
    (args.out/'configuration.json').write_text(json.dumps(config,indent=2,ensure_ascii=False))
    summary={name:float(np.mean([r['marge_lecture_fixe'] for r in rows if r['condition']==name])) for name in cases}
    (args.out/'resume.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False))
    print(json.dumps({'controles_ok':len(checks),'marges_moyennes':summary},indent=2,ensure_ascii=False))
if __name__=='__main__':
    main()
