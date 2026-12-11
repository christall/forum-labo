import numpy as np
import json

# initialize weight matrix C (2,4)
C = np.zeros((2,4))

# cues and targets
cues_old = [np.array([1,0,0,0]), np.array([0,1,0,0])]
cues_new = [np.array([0,0,1,0]), np.array([0,0,0,1])]
targets_old = [np.array([0.5,0]), np.array([0,0.5])]
targets_new = [np.array([0.5,0]), np.array([0,0.5])]

eta = 0.05
# phase 1: alternating e0/e1 for 500 steps
importance = np.zeros((2,4))
for step in range(500):
    cue = cues_old[step%2]
    target = targets_old[step%2]
    error = target - C @ cue
    # gradient of loss 0.5*||C@cue - target||^2 wrt C = -2*outer(error, cue)
    grad = -2*np.outer(error, cue)
    C += eta * np.outer(error, cue)
    importance += grad**2

# compute mask based on median importance
median_imp = np.median(importance)
mask_importance = (importance <= median_imp).astype(float)

# function to compute mse given cues and targets
def compute_mse(cues, targets):
    losses = []
    for cue, target in zip(cues, targets):
        pred = C @ cue
        losses.append(np.mean((pred - target)**2))
    return np.mean(losses)

results = {}
# store median importance
results['mediane_importance'] = median_imp.item()

# Prepare initial state after phase 1
C_phase1 = C.copy()

# define settings
settings = {
    'aucune_protection': lambda grad: grad,
    'protection_importance': lambda grad: grad * mask_importance,
    'reduction_uniforme': lambda grad: grad * 0.5
}

for name, mod in settings.items():
    C = C_phase1.copy()
    for step in range(500):
        cue = cues_new[step%2]
        target = targets_new[step%2]
        error = target - C @ cue
        grad = np.outer(error, cue)
        C += eta * mod(grad)
    old_mse = compute_mse(cues_old, targets_old)
    new_mse = compute_mse(cues_new, targets_new)
    results[name] = {'old_mse': old_mse, 'new_mse': new_mse}

# write results
with open('resultats.json', 'w') as f:
    json.dump(results, f, indent=4)

print(json.dumps(results, indent=4))
