import numpy as np
import matplotlib.pyplot as plt
import os

# --- Systems ---
# --- Systems ---
systems_large = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
systems_small = ["1_small", "2_small", "3_small", "4_small", "5_small", "6_small", "7_small", "8_small", "9_small", "10_small", "11_small", "12_small", "13_small", "14_small", "15_small"]
steps = [3, 4, 5, 6, 7]

# --- Paths ---
basepath = "/scratch/csarto/kai_CLv/analysis/"
output_dir = "/scratch/csarto/kai_CLv/analysis/plots/"
os.makedirs(output_dir, exist_ok=True)

# --- Step-specific timesteps (ps) ---
dt_map = {
    3: 0.005,
    4: 0.01,
    5: 0.015,
    6: 0.02,
    7: 0.02
}

# --- Loader ---
def load_xvg(filename):
    if not os.path.exists(filename):
        return None, None
    # GROMACS .xvg files use @ and # for comments
    data = np.loadtxt(filename, comments=("@", "#"))
    return data[:,0], data[:,1]

# --- Concatenator ---
def concatenate_potential(sys):
    all_time = []
    all_val = []
    offset = 0.0

    for step in steps:
        xvg_eq = os.path.join(basepath, sys, f"temperature{step}.xvg")
        time, val = load_xvg(xvg_eq)
        if time is not None and len(time) > 0:
            dt = dt_map[step]              # step-specific timestep
            time = time * dt + offset      # convert to ps
            all_time.extend(time)
            all_val.extend(val)
            offset = all_time[-1]
    
    # # Production 
    # xvg_prod = os.path.join(basepath, sys, "potential_production.xvg")
    # time, val = load_xvg(xvg_prod)
    # if time is not None:
    #     dt = dt_map[steps[-1]]          # use last step's timestep
    #     time = time * dt + offset
    #     all_time.extend(time)
    #     all_val.extend(val)
    #     offset = all_time[-1]
    
    return all_time, all_val

# --- Plot with two subplots ---
fig, axes = plt.subplots(2, 1, figsize=(8,10), sharex=False)

# Large systems
for sys in systems_large:
    time, val = concatenate_potential(sys)
    if time and len(time) > 0:
        axes[0].plot(time, val, label=sys)
axes[0].set_xlabel("Simulation time (ps)")
axes[0].set_ylabel("Temperature (K)")
axes[0].set_title("Temperature: Equilibration (Large systems)")
axes[0].legend(fontsize=7)

# Small systems
for sys in systems_small:
    time, val = concatenate_potential(sys)
    if time and len(time) > 0:
        axes[1].plot(time, val, label=sys)
axes[1].set_xlabel("Simulation time (ps)")
axes[1].set_ylabel("Temperature (K)")
axes[1].set_title("Temperature: Equilibration (Small systems)")
axes[1].legend(fontsize=7)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "temp_eq.png"), dpi=300)
plt.close()
