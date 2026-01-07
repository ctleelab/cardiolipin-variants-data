import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm
import os
import util

# --- Systems ---
systems_large = [] #"1"]#, "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
systems_small = ["3_small"] #, "2_small", "3_small", "4_small", "5_small", "6_small", "7_small", "8_small", "9_small", "10_small", "11_small", "12_small", "13_small", "14_small", "15_small"]
steps = [7]

# --- Paths ---
# basepath = util.scratch_path
basepath = "/scratch/csarto/kai_CLv/tests/analysis/"
output_dir = "/scratch/csarto/kai_CLv/tests/analysis/plots/" 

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
    data = np.loadtxt(filename, comments=("@", "#"))
    return data[:,0], data[:,1]

# --- Concatenator ---
def concatenate_potential(sys):
    all_time = []
    all_val = []
    offset = 0.0

    for step in steps:
        xvg_eq = os.path.join(basepath, sys, f"pressure{step}.xvg")
        time, val = load_xvg(xvg_eq)
        if time is not None and len(time) > 0:
            dt = dt_map[step]
            time = time * dt + offset
            all_time.extend(time)
            all_val.extend(val)
            offset = all_time[-1]

    return np.array(all_time), np.array(all_val)

# --- Plot with two subplots ---
fig, axes = plt.subplots(2, 1, figsize=(8,10), sharex=False)

# Large systems
all_large_vals = []
for sys in systems_large:
    time, val = concatenate_potential(sys)
    if len(time) > 0:
        axes[0].plot(time, val, label=sys)
        all_large_vals.extend(val)

axes[0].set_xlabel("Simulation time (ps)")
axes[0].set_ylabel("Pressure (bar)")
axes[0].set_title("Pressure: Equilibration (Large systems)")
axes[0].legend(fontsize=7)

# Small systems
all_small_vals = []
for sys in systems_small:
    time, val = concatenate_potential(sys)
    if len(time) > 0:
        axes[1].plot(time, val, label=sys)
        all_small_vals.extend(val)

axes[1].set_xlabel("Simulation time (ps)")
axes[1].set_ylabel("Pressure (bar)")
axes[1].set_title("Pressure: Equilibration (Small systems)")
axes[1].legend(fontsize=7)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "pres_eq.png"), dpi=300)
plt.close()

# ============================================================
# === KDE + Gaussian overlay for all pressures combined ======
# ============================================================

all_vals = np.array(all_large_vals + all_small_vals)

mean = np.mean(all_vals)
std = np.std(all_vals)

# KDE plot
plt.figure(figsize=(8,6))
sns.kdeplot(all_vals, fill=True, color="blue", label="KDE")

# Gaussian curve
xmin, xmax = plt.xlim()
x = np.linspace(xmin, xmax, 500)
gauss = norm.pdf(x, mean, std)
plt.plot(x, gauss, 'r--', label="Gaussian")

plt.title(f"Pressure Distribution\nMean = {mean:.3f}, SD = {std:.3f}")
plt.xlabel("Pressure (bar)")
plt.ylabel("Density")
plt.legend()

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "pressure_kde.png"), dpi=300)
plt.close()
