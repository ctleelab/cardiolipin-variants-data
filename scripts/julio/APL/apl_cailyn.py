import MDAnalysis as mda
import numpy as np
import matplotlib.pyplot as plt
import os
import MemAnalysis as ma
import util

prod= ("/home/casakurai/data/CDL-force-field-validation/systems/JCB_2026_simulations")


# --- Systems ---
systems_large = [ "7", "8", "9", "10"]
systems_small = [ "7_small", "8_small", "9_small", "10_small"]

# --- Plot setup ---
fig, axes = plt.subplots(2, 1, figsize=(8,10), sharex=False)

# --- Large systems ---
for system_id in systems_large:
    sys = util.sim_path / system_id

    trajs = []
    prod=os.path.join(sys, "production.xtc")
    if os.path.exists(prod):
        trajs.append(prod)
    else:
        print(f"Warning: production.xtc not found, skipping.")

    gro = os.path.join(sys, "minimization1.gro")
    if not os.path.exists(gro) or not trajs:
        print(f"Skipping {system_id}, missing files.")
        continue

    u = mda.Universe(gro, *trajs)
    apl_values = ma.apl.area_per_lipid_per_frame(u)

    axes[0].plot(apl_values, label=f"{system_id}")


axes[0].set_xlabel("Frame")
axes[0].set_ylabel("Area per lipid (A²)")
axes[0].set_title("Area per lipid vs. Frame (Large systems)")
axes[0].legend(fontsize=7)



# --- Small systems ---
for system_id in systems_small:
    sys = util.sim_path / system_id

    trajs = []
    prod=os.path.join(sys, "production.trr")
    if os.path.exists(prod):
        trajs.append(prod)
    else:
        print(f"Warning: production.trr not found, skipping.")
    
    prod_100=os.path.join(sys, "production_100.trr")
    if os.path.exists(prod_100):
        trajs.append(prod_100)
    else:
        print(f"Warning: production_100.trr not found, skipping.")

    gro = os.path.join(sys, "minimization1.gro")
    if not os.path.exists(gro) or not trajs:
        print(f"Skipping {system_id}, missing files.")
        continue

    u = mda.Universe(gro, *trajs)
    apl_values = ma.apl.area_per_lipid_per_frame(u)

    axes[1].plot(apl_values, label=f"{system_id}")

axes[1].set_xlabel("Frame")
axes[1].set_ylabel("Area per lipid (A²)")
axes[1].set_title("Area per lipid vs. Frame (Small systems)")
axes[1].legend(fontsize=7)

# --- Save ---
plt.tight_layout()
output_dir = "/scratch/mola/julio/cardiolipin-variants-data/systems/Anlysis Cailyn"
plt.savefig(os.path.join(output_dir, "apl_prod_small.png"), dpi=300)
plt.close()
