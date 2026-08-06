import MDAnalysis as mda
import numpy as np
import matplotlib.pyplot as plt

# Load the trajectory
u = mda.Universe("TCL1_eq6.tpr", "TCL1_eq6.xtc")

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
plt.title("Area per Lipid vs Time (TCL1)")
plt.tight_layout()
plt.savefig("Area per Lipid vs Time (TCL1).png", dpi=300)
plt.show()


#TCL2
# Load the trajectory
u = mda.Universe("TCL2_eq6.tpr", "TCL2_eq6.xtc")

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
plt.title("Area per Lipid vs Time (TCL2)")
plt.tight_layout()
plt.savefig("Area per Lipid vs Time (TCL2).png", dpi=300)
plt.show()

#TLCL

# Load the trajectory
u = mda.Universe("TLCL_eq6.tpr", "TLCL_eq6.xtc")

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
plt.title("Area per Lipid vs Time (TLCL)")
plt.tight_layout()
plt.savefig("Area per Lipid vs Time (TLCL).png", dpi=300)
plt.show()
