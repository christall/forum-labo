"""Audit de signe, pas implémentation de Synaptic Intelligence."""
from pathlib import Path
import hashlib,json
import numpy as np
root=Path(__file__).resolve().parent;out=root/'audit-forum005';out.mkdir(exist_ok=False)
c=np.zeros((2,4));signed=np.zeros_like(c)
for t in range(1000):
 x=np.eye(4)[t%2];target=np.eye(2)[t%2]*.5
 gradient=np.outer(c@x-target,x) # L=.5*||C@x-target||²
 delta=-.05*gradient
 signed+=gradient*delta;c+=delta
assert np.all(signed<=0)
assert np.all(np.maximum(signed,0)==0)
result={'loss':'.5*||C@x-target||²','gradient_definition':'dL/dC','eta':.05,'steps':1000,'sum_gradient_delta':signed.tolist(),'positive_part':np.maximum(signed,0).tolist(),'credit_negative_gradient_delta':(-signed).tolist(),'warning':'Si g signifie direction de descente au lieu de gradient de perte, le signe doit être redéfini explicitement. Ce test ne reproduit pas la méthode SI.','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(out/'resultat.json').write_text(json.dumps(result,indent=2,ensure_ascii=False));print('Contrôle de signe exécuté et conservé.')
