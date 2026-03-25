import util
import numpy as np

simulations = util.simulations

# Means from 100% systems (replace with your own values as needed)
pure_means = {
    "CL10": 18.36453270622159,  # sim 5
    "CL11": 24.76771224001849,  # sim 6
    "TOCL": 15.99771074943716,  # sim 7
    "MLCL": 23.92293014073925,  # sim 8
    "POCL": 27.603100183263443, # sim 9
    "MLC1": 24.952146099469793, # sim 10
    "MLC2": 26.58005154398434,  # sim 11
}

# Compositions for each mixed system (in percent)
system_compositions = util.system_compositions

# Observed means from simulations (if you want to compare)
observed_means = {
    1: 16.578099869099535,
    2: 18.165912777485307,
    3: 16.66899299359227,
    4: 21.211985140030762,
    12: 16.654330446389917,
    13: 18.41590888174441,
    14: 16.676562046338283,
    15: 21.96712728880299,
}

print("system\tpredicted\tobserved\tdiff(obs-pred)")
for sid, comp in sorted(system_compositions.items()):
    # linear mixing prediction
    pred = sum((pct / 100.0) * pure_means[lip] for lip, pct in comp.items())
    obs = observed_means.get(sid)
    if obs is None:
        print(f"{sid}\t{pred:.4f}\tNA\tNA")
    else:
        diff = obs - pred
        print(f"{sid}\t{pred:.4f}\t{obs:.4f}\t{diff:.4f}")
