"""Contraste de réponse à la sonde : calcul dérivé des trajectoires conservées."""
from pathlib import Path
import csv,json,hashlib
import numpy as np
ROOT=Path(__file__).resolve().parent/'resultats-sequences-001'
rows=[];max_linear=0.
for seed in range(12):
    with np.load(ROOT/f'trajectoires-seed-{seed:02}.npz') as raw:
        for name in ('deconnecte','A_vers_B','bidirectionnel','repartition'):
            for gap in (4,16):
                for amp in (.1,1.):
                    for nl in (0,1):
                        def get(probe,label):return raw[f'{name}_g{gap}_a{amp}_nl{nl}_p{probe}_{label}_11']
                        delta=(get(1,'AB')-get(0,'AB'))-(get(1,'BA')-get(0,'BA'))
                        dist=np.linalg.norm(delta,axis=1)/amp;start=2*gap
                        assert dist[start]<1e-12
                        if not nl:
                            max_linear=max(max_linear,float(max(dist)));assert max(dist)<1e-12
                        row={'seed':seed,'condition':name,'gap':gap,'amplitude':amp,'nonlinear':nl,'at_probe':float(dist[start]),'peak_after_probe':float(max(dist[start+1:]))}
                        for d in (1,8,32,64):row[f'delay_{d}']=float(dist[start+d])
                        rows.append(row)
with (ROOT/'reponse_sonde.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
summary=[]
for gap in (4,16):
    for amp in (.1,1.):
        sub=[r for r in rows if r['condition']=='bidirectionnel' and r['gap']==gap and r['amplitude']==amp and r['nonlinear']==1]
        summary.append({'gap':gap,'amplitude':amp,'median_peak_after_probe':float(np.median([r['peak_after_probe'] for r in sub])),'median_delay8':float(np.median([r['delay_8'] for r in sub]))})
config={'formula':'D=(x_AB,sonde-x_AB,sans)-(x_BA,sonde-x_BA,sans)','normalized_by':'amplitude des événements AB','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'max_linear_residual':max_linear,'rows':len(rows),'summary_bidirectionnel':summary}
(ROOT/'analyse_sonde.json').write_text(json.dumps(config,indent=2));print(json.dumps(config,indent=2))
