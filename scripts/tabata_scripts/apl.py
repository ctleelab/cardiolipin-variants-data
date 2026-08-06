import MDAnalysis as mda
import numpy as np
import matplotlib.pyplot as plt
import os 


# TCL1

systems='/scratch/local/ttorres/cardiolipin-variants-data/systems'

# Load the trajectory
u = mda.Universe( f"{systems}/TCL1-eq6.tpr", f"{systems}/TCL1-eq6.xtc")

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
plt.title("APL vs Time for TCL1")
plt.savefig(f"aplTCL1.png", dpi=300)
plt.show()
plt.close()

# TCL2

systems='/scratch/local/ttorres/cardiolipin-variants-data/systems'

# Load the trajectory
u = mda.Universe( f"{systems}/TCL2-eq6.tpr", f"{systems}/TCL2-eq6.xtc")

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
plt.title("APL vs Time for TCL2")
plt.savefig(f"aplTCL2.png", dpi=300)
plt.show()
plt.close()

# TlCL

systems='/scratch/local/ttorres/cardiolipin-variants-data/systems'

# Load the trajectory
u = mda.Universe( f"{systems}/TLCL-eq6.tpr", f"{systems}/TLCL-eq6.xtc")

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
plt.title("APL vs Time for TLCL")
plt.savefig(f"aplTLCL.png", dpi=300)
plt.show()
plt.close()