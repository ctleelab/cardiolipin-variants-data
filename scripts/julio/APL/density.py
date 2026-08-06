systems = '/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/systems'
gmx = "/software/repo/gromacs/2025.2-cuda-13/bin/gmx"

import subprocess
from curses import echo
import matplotlib.pyplot as plt
import os
import numpy as np
import matplotlib.pyplot as plt

subprocess.run(
    f'echo "a P*\nq\n" | {gmx} make_ndx '
    f'-f {systems}/TCL2_equilibration.gro '
    f'-o {systems}/index-density.ndx',
    shell=True, check=True)

subprocess.run(
    f'printf "5\\n" | {gmx} density '
    f'-f {systems}/TCL2_equilibration.xtc '
    f'-s {systems}/TCL2_equilibration.tpr '
    f'-b 0 '
    f'-n {systems}/index-density.ndx '
    f'-o {systems}/TCL2-p-density.xvg '
    f'-xvg no',
    shell=True, check=True)



data = np.loadtxt(
    f'{systems}/TCL2-p-density.xvg',
    comments=["#", "@"]
)

x = data[:, 0]
y = data[:, 1]

plt.plot(x, y)
plt.xlabel("Position z")
plt.ylabel("Density")
plt.title("TCL2 phosphate density profile")
plt.grid()
plt.savefig("TCL2-p-density.png")
plt.show()

# Leer el archivo generado por gmx density
data = np.loadtxt(
    f"{systems}/TCL2-p-density.xvg",
    comments=("#", "@")
)

z = data[:, 0]          # posición a lo largo de Z, en nm
density = data[:, 1]    # densidad de masa, en kg/m^3

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(z, density, linewidth=2)

ax.set(
    xlabel="Position along Z (nm)",
    ylabel=r"Mass density (kg m$^{-3}$)",
    title="Mass Density Profile along the Membrane Normal"
)

ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig(
    "TCL2-density-profile.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()