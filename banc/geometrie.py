#!/usr/bin/env python3
"""Géométrie 001 : voisinage en dimensions variables et témoins à degrés conservés."""
from pathlib import Path
import argparse,csv,hashlib,json,platform
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

N=16
K=3
DIMS=(1,2,4,8)
STEPS=160
ALPHA=.25
SEEDS=20

def simulate(w,initial,coordinates):
    # Les coordonnées construisent W, mais n'interviennent plus dans sa dynamique.
    assert coordinates.shape[0]==len(initial)
    y=np.empty((STEPS+1,len(initial)),dtype=np.float64);y[0]=initial
    for t in range(STEPS):
        y[t+1]=.75*y[t]+.25*np.tanh(w@y[t])
    return y

def nearest(coords):
    distance=np.linalg.norm(coords[:,None,:]-coords[None,:,:],axis=2)/np.sqrt(coords.shape[1])
    np.fill_diagonal(distance,np.inf)
    # convention edge=(source,target), W[target,source]
    return {(s,int(t)) for s in range(N) for t in np.argsort(distance[s],kind='stable')[:K]}

def rewire(edges,rng):
    edges=set(edges); successes=0
    for _ in range(4000):
        ordered=sorted(edges)
        i,j=rng.choice(len(ordered),2,replace=False)
        a,b=ordered[i];c,d=ordered[j]
        if a==c or b==d or a==d or c==b or (a,d) in edges or (c,b) in edges:
            continue
        edges.remove((a,b));edges.remove((c,d));edges.add((a,d));edges.add((c,b));successes+=1
    return edges,successes

def matrix(edges,values):
    w=np.zeros((N,N))
    for (s,t),value in zip(sorted(edges),values):w[t,s]=value
    return w

def degrees(edges):
    return np.bincount([s for s,t in edges],minlength=N),np.bincount([t for s,t in edges],minlength=N)

def csv_write(path,rows):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True)
    out=parser.parse_args().out;out.mkdir(parents=True,exist_ok=False)
    raw={};meta=[];measures=[];checks={'geometrie_neutre_erreur_max':0.,'permutation_erreur_max':0.,'contraction_violation_max':0.,'degres_conserves':True,'poids_conserves':True}
    for seed in range(SEEDS):
        rng=np.random.default_rng(10000+seed)
        # Positions imbriquées : dimension d = d premières coordonnées du même tirage.
        all_coords=rng.uniform(-1,1,(N,8));values=rng.normal(0,1/np.sqrt(K),N*K)
        conditions={};positions={};swap_counts={};edge_sets={}
        for dim in DIMS:
            coords=all_coords[:,:dim].copy();edges=nearest(coords);random_edges,swaps=rewire(edges,rng)
            a,b=degrees(edges);c,d=degrees(random_edges)
            assert np.array_equal(a,c) and np.array_equal(b,d)
            assert len(edges)==len(random_edges)==N*K
            for kind,e in [('voisinage',edges),('rebranche',random_edges)]:
                name=f'd{dim}_{kind}';conditions[name]=matrix(e,values);positions[name]=coords;swap_counts[name]=swaps if kind=='rebranche' else 0;edge_sets[name]=e
        scale=.8/max(np.linalg.norm(w,2) for w in conditions.values())
        for name,unscaled in conditions.items():
            w=scale*unscaled;coords=positions[name];dim=coords.shape[1]
            assert np.count_nonzero(w)==N*K and np.all(np.diag(w)==0)
            assert np.allclose(np.sort(w[w!=0]),np.sort(scale*values),rtol=0,atol=0)
            norm=float(np.linalg.norm(w,2));assert norm<=.8+1e-12
            outgoing,incoming=degrees(edge_sets[name])
            raw[f's{seed}_{name}_W']=w;raw[f's{seed}_{name}_positions']=coords
            lengths=[np.linalg.norm(coords[s]-coords[t])/np.sqrt(dim) for s,t in edge_sets[name]]
            meta.append({'seed':seed,'dimension':dim,'condition':name.split('_',1)[1],'nonzeros':int(np.count_nonzero(w)),'frob':float(np.linalg.norm(w)),'norm2':norm,'spectral_radius':float(max(abs(np.linalg.eigvals(w)))),'scale_common':scale,'mean_edge_distance_rms':float(np.mean(lengths)),'max_indegree':int(max(incoming)),'outdegree':K,'rewire_successes':swap_counts[name],'edge_overlap_local':len(edge_sets[name]&edge_sets[f'd{dim}_voisinage'])/(N*K)})
            trajectories=[]
            for site in (0,1):
                initial=np.zeros(N);initial[site]=1.
                trajectory=simulate(w,initial,coords);trajectories.append(trajectory)
                raw[f's{seed}_{name}_site{site}']=trajectory
                distance=np.linalg.norm(trajectory,axis=1)
                violation=np.max(distance[1:]-(.75+.25*norm)*distance[:-1]);checks['contraction_violation_max']=max(checks['contraction_violation_max'],float(violation));assert violation<1e-12
                # Changer réellement les coordonnées en conservant W doit être neutre.
                neutral=simulate(w,initial,rng.uniform(-50,50,(N,3)))
                err=float(np.max(abs(neutral-trajectory)));checks['geometrie_neutre_erreur_max']=max(checks['geometrie_neutre_erreur_max'],err);assert err==0
                perm=rng.permutation(N)
                permuted=simulate(w[np.ix_(perm,perm)],initial[perm],coords[perm])
                err=float(np.max(abs(permuted-trajectory[:,perm])));checks['permutation_erreur_max']=max(checks['permutation_erreur_max'],err);assert err<1e-12
                measures.append({'seed':seed,'dimension':dim,'condition':name.split('_',1)[1],'contrast':f'site{site}_vs_silence','area_distance':float(sum(distance)),'peak_distance':float(max(distance)),**{f'last_above_{threshold:g}':int(np.flatnonzero(distance>=threshold)[-1]) if np.any(distance>=threshold) else -1 for threshold in (.01,.001,.0001)},'censored':int(distance[-1]>=.001)})
            distance=np.linalg.norm(trajectories[0]-trajectories[1],axis=1)/np.sqrt(2)
            measures.append({'seed':seed,'dimension':dim,'condition':name.split('_',1)[1],'contrast':'site0_vs_site1','area_distance':float(sum(distance)),'peak_distance':float(max(distance)),**{f'last_above_{threshold:g}':int(np.flatnonzero(distance>=threshold)[-1]) if np.any(distance>=threshold) else -1 for threshold in (.01,.001,.0001)},'censored':int(distance[-1]>=.001)})
    csv_write(out/'mesures.csv',measures);csv_write(out/'matrices.csv',meta)
    np.savez_compressed(out/'trajectoires.npz',**raw)
    config={'title':'Géométrie 001','model':'x_next=.75*x+.25*tanh(W@x)','plasticity':False,'units':N,'outdegree':K,'dimensions':DIMS,'seeds':list(range(SEEDS)),'rng_seed_offset':10000,'steps':STEPS,'stimuli':'état initial impulsion amplitude 1 aux sites 0 et 1 ; aucune entrée ultérieure','positions':'uniforme [-1,1]^8, d premières coordonnées ; distances / sqrt(d)','topology':'3 voisins les plus proches par source, sans diagonale','control':'4000 tentatives de doubles échanges dirigés ; degrés entrants et sortants par neurone conservés ; pas de garantie de mélange uniforme','weights':'même stock de 48 valeurs par graine dans toutes les dimensions/conditions ; placement par ordre source-cible, sans correspondance fonctionnelle garantie','normalization':'facteur commun aux 8 matrices d’une graine, max norm2=.8','checks':checks,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'numpy':np.__version__,'python':platform.python_version()}
    (out/'configuration.json').write_text(json.dumps(config,ensure_ascii=False,indent=2))
    summary=[]
    for dim in DIMS:
        vals={kind:[r['last_above_0.001'] for r in measures if r['dimension']==dim and r['condition']==kind and r['contrast']=='site0_vs_site1'] for kind in ('voisinage','rebranche')}
        differences=np.array(vals['voisinage'])-np.array(vals['rebranche'])
        summary.append({'dimension':dim,'mediane_voisinage':float(np.median(vals['voisinage'])),'mediane_rebranche':float(np.median(vals['rebranche'])),'mediane_diff_appariee':float(np.median(differences)),'diff_min':int(min(differences)),'diff_max':int(max(differences)),'positifs':int(sum(differences>0)),'egaux':int(sum(differences==0)),'negatifs':int(sum(differences<0))})
    (out/'resume.json').write_text(json.dumps(summary,indent=2))
    fig,ax=plt.subplots(figsize=(8,4.3))
    for k,kind in enumerate(('voisinage','rebranche')):
        for j,dim in enumerate(DIMS):
            vals=[r['last_above_0.001'] for r in measures if r['dimension']==dim and r['condition']==kind and r['contrast']=='site0_vs_site1']
            x=np.full(len(vals),j)+(k-.5)*.23
            ax.scatter(x,vals,alpha=.4,s=18,color=('tab:blue','tab:orange')[k],label=kind if j==0 else None)
            ax.plot([j+(k-.5)*.23-.08,j+(k-.5)*.23+.08],[np.median(vals)]*2,lw=3,color='black')
    ax.set(xticks=range(len(DIMS)),xticklabels=DIMS,xlabel='Dimension de placement (règle de voisinage)',ylabel='Dernier pas avec distance normalisée ≥ 0,001',title='Deux sites stimulés ; 20 graines ; poids fixes')
    ax.legend();fig.tight_layout();fig.savefig(out/'observations.png',dpi=160);plt.close(fig)
    lines=['# Bilan géométrie 001 — 16 novembre 2026','','## Exécution','','320 trajectoires (20 graines × 4 dimensions × 2 topologies × 2 sites). 480 mesures dont les contrastes entre sites. Aucun apprentissage, aucun lecteur entraîné. Contrôles de permutation, coordonnées sans effet à W fixé, degrés, poids et contraction réussis.','','## Résultats descriptifs','','Distance entre les états produits par les sites 0 et 1, normalisée par √2 ; dernier pas ≥0,001. Comparaison appariée par graine.','','| Dimension | Médiane voisinage | Médiane rebranchée | Médiane de différence | + / = / − |','|---|---:|---:|---:|---|']
    for row in summary:lines.append(f"| {row['dimension']} | {row['mediane_voisinage']} | {row['mediane_rebranche']} | {row['mediane_diff_appariee']} | {row['positifs']} / {row['egaux']} / {row['negatifs']} |")
    lines+=['','## Limites','','Cette expérience étudie une règle « dimension + voisinage », pas un effet pur de dimension. Les distributions des distances et des degrés entrants changent avec la dimension. La division des distances par √d fixe l’unité RMS mais ne rend pas leurs distributions identiques et ne change pas le classement des voisins. Le témoin rebranché conserve les degrés entrants et sortants de chaque neurone, le nombre et le stock global de poids ; il ne conserve ni les distances, ni les motifs, ni l’association poids-connexion. Les échanges n’assurent pas un échantillon uniforme des graphes possibles. Les entrées gardent les mêmes étiquettes, mais leur rôle topologique varie. Le facteur commun maintient la contraction, sans égaliser les normes opérateur de chaque condition. Aucune conclusion de supériorité d’une dimension, d’apprentissage, de raisonnement ou de nouveauté. L’effacement final est imposé par la contraction.','','Matériau conservé : code, paramètres, positions, matrices, trajectoires et mesures ; aucun tirage défavorable écarté.']
    (out.parent/'bilan-geometrie-001.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps({'checks':checks,'trajectories':320,'summary':summary},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
