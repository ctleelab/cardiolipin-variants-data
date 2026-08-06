import MDAnalysis as mda
import numpy as np
import matplotlib.pyplot as plt
import os 
import subprocess




cailyn="/home/casakurai/data/CDL-force-field-validation/systems/JCB_2026_simulations/7"
systems='/scratch/mola/julio/cardiolipin-variants-data/systems'
png='/scratch/mola/julio/cardiolipin-variants-data/systems/PNG'

# Load the trajectory
u = mda.Universe( f"{cailyn}/production3.tpr", f"{cailyn}/production.xtc")
# Number of lipids in ONE leaflet
n_leaflet = 2704

time = []
apl = []

for ts in u.trajectory:
    lx = ts.dimensions[0]      # Å
    ly = ts.dimensions[1]      # Å

    area = lx * ly             # Å²
    apl.append(area / n_leaflet)

    time.append(ts.time / 1000)   # ns

apl = np.array(apl)

print(f"Average APL = {apl.mean():.2f} Å²")
print(f"Std = {apl.std():.2f} Å²")

plt.figure(figsize=(6,4))
plt.plot(time, apl)
plt.xlabel("Time (ns)")
plt.ylabel(r"APL ($\AA^2$/lipid)")
plt.tight_layout()
plt.savefig(f"{png}/apl_cailyn.png", dpi=300)
plt.show()