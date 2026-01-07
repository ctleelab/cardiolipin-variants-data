import numpy as np
import matplotlib.pyplot as plt
import os

# --- Systems ---

systems_large = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
systems_small = ["1_small", "2_small", "3_small", "4_small", "5_small", "6_small", "7_small", "8_small", "9_small", "10_small", "11_small", "12_small", "13_small", "14_small", "15_small"]
steps = [2]#[2, 3, 4, 5, 6, 7]

basepath = "/scratch/csarto/kai_CLv/analysis/"

def load_xvg(filename):
    if not os.path.exists(filename):
        return None, None
    data = np.loadtxt(filename, comments=["@", "#"])
    return data[:,0], data[:,1]

def concatenate_potential(sys):
    """Concatenate minimization + equilibration potentials for one system."""
    all_time = []
    all_val = []
    offset = 0.0

    # Minimization
    xvg_min = os.path.join(basepath, sys, "potential_minimization1.xvg")
    time, val = load_xvg(xvg_min)
    if time is not None:
        all_time.extend(time)
        all_val.extend(val)
        offset = all_time[-1]

    # Equilibration steps
    for step in steps:
        xvg_eq = os.path.join(basepath, sys, "analysis", f"potential_eq{step}.xvg")

        time, val = load_xvg(xvg_eq)
        if time is not None:
            time = time + offset
            all_time.extend(time)
            all_val.extend(val)
            offset = all_time[-1]
    
    return all_time, all_val

# --- Plot with two subplots ---
fig, axes = plt.subplots(2, 1, figsize=(8,10), sharex=False)

# Large systems
for sys in systems_large:
    time, val = concatenate_potential(sys)
    if time:
        axes[0].plot(time, val, label=sys)
axes[0].set_xlabel("Simulation time (ps / steps)")
axes[0].set_ylabel("Potential Energy (kJ/mol)")
axes[0].set_title("Potential Energy: Minimization + Equilibration")
axes[0].legend(fontsize=7)

# Small systems
for sys in systems_small:
    time, val = concatenate_potential(sys)
    if time:
        axes[1].plot(time, val, label=sys)
axes[1].set_xlabel("Simulation time (ps / steps)")
axes[1].set_ylabel("Potential Energy (kJ/mol)")
axes[1].set_title("Potential Energy: Minimization + Equilibration")
axes[1].legend(fontsize=7)

plt.tight_layout()
output_dir = "/scratch/csarto/kai_CLv/analysis/plots/"
plt.savefig(output_dir+"PotentialEnergy.png", dpi=300)
