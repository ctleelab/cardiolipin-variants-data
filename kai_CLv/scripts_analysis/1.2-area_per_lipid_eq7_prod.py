import MDAnalysis as mda
import numpy as np
import matplotlib.pyplot as plt
import os
import MemAnalysis as ma
import util

# --- Systems ---
# systems_large = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
# systems_small = ["1_small", "2_small", "3_small", "4_small", "5_small", "6_small", "7_small", "8_small", "9_small", "10_small", "11_small", "12_small", "13_small", "14_small", "15_small"]
systems_large = ["6", "9"]
systems_small = ["6_small", "9_small"]
# --- Plot setup ---
fig, axes = plt.subplots(2, 1, figsize=(8,10), sharex=False)

# --- Large systems ---
for system_id in systems_large:
    sys = util.scratch_path / system_id

    # Collect available trajectory files (eq2–eq7)
    trajs = []
    for i in range(7, 8):
        xtc = os.path.join(sys, f"equilibration{i}.xtc")
        if os.path.exists(xtc):
            trajs.append(xtc)
        else:
            print(f"Warning: {xtc} not found, skipping.")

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

pt_9 =  util.scratch_path / "9" / "phase_transition"
u = mda.Universe( pt_9 / "minimization1.gro", pt_9 / "production.xtc" )
apl_values = ma.apl.area_per_lipid_per_frame(u)
axes[0].plot(apl_values, label="9 (phase transition)", color = "tomato")

axes[0].set_xlabel("Frame")
axes[0].set_ylabel("Area per lipid (A²)")
axes[0].set_title("Area per lipid vs. Frame (Large systems)")
axes[0].legend(fontsize=7)



# --- Small systems ---
for system_id in systems_small:
    sys = util.scratch_path / system_id

    trajs = []
    for i in range(7, 8):
        xtc = os.path.join(sys, f"equilibration{i}.xtc")
        if os.path.exists(xtc):
            trajs.append(xtc)
        else:
            print(f"Warning: {xtc} not found, skipping.")
    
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

    axes[1].plot(apl_values, label=f"{system_id}")

axes[1].set_xlabel("Frame")
axes[1].set_ylabel("Area per lipid (A²)")
axes[1].set_title("Area per lipid vs. Frame (Small systems)")
axes[1].legend(fontsize=7)

# --- Save ---
plt.tight_layout()
output_dir = util.analysis_path / "plots"
plt.savefig(os.path.join(output_dir, "apl_eqLast_prod6_9.png"), dpi=300)
plt.close()
