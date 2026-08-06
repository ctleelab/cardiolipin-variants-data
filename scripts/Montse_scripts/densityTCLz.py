import subprocess

subprocess.run(
    f"echo 'a P*\nq\n' | gmx make_ndx "
    f"-f TCL2_eq6.gro "
    f"-o index-densityTCL2.ndx",
    shell=True,
    check=True
)

subprocess.run(
    f"echo '5\n' | gmx density "
    f"-f TCL2_eq6.xtc "
    f"-s TCL2_eq6.tpr "
    f"-b 1500 "
    f"-n index-densityTCL2.ndx "
    f"-o TCL2-p-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt(
    f"TCL2-p-density.xvg",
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