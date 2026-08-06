import subprocess
import numpy as np
import matplotlib.pyplot as plt

# TCL1
subprocess.run(
    f"echo 'a P*\nq\n' | gmx make_ndx "
    f"-f TCL1_eq6.gro "
    f"-o index-density.ndx",
    shell=True,
    check=True
)

subprocess.run(
    f"echo '5\n' | gmx density "
    f"-f TCL1_eq6.xtc "
    f"-s TCL1_eq6.tpr "
    f"-b 1500 "
    f"-d Y "
    f"-n index-density.ndx "
    f"-o TCL1-y-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

data = np.loadtxt(
    f"TCL1-y-density.xvg",
    comments=["#", "@"]
)

x = data[:, 0]
y = data[:, 1]

plt.plot(x, y)
plt.xlabel("Position y (nm)")
plt.ylabel(r"Mass density (kg m$^{-3}$)")
plt.title("TCL1 phosphate density profile along y")
plt.grid()
plt.savefig("TCL1-y-density.png")
plt.show()
plt.close()


# TCL2
subprocess.run(
    f"echo 'a P*\nq\n' | gmx make_ndx "
    f"-f TCL2_eq6.gro "
    f"-o index-density.ndx",
    shell=True,
    check=True
)

subprocess.run(
    f"echo '5\n' | gmx density "
    f"-f TCL2_eq6.xtc "
    f"-s TCL2_eq6.tpr "
    f"-b 1500 "
    f"-d Y "
    f"-n index-density.ndx "
    f"-o TCL2-y-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

data = np.loadtxt(
    f"TCL2-y-density.xvg",
    comments=["#", "@"]
)

x = data[:, 0]
y = data[:, 1]

plt.plot(x, y)
plt.xlabel("Position y (nm)")
plt.ylabel(r"Mass density (kg m$^{-3}$)")
plt.title("TCL2 phosphate density profile along y")
plt.grid()
plt.savefig("TCL2-y-density.png")
plt.show()
plt.close()


# TLCL
subprocess.run(
    f"echo 'a P*\nq\n' | gmx make_ndx "
    f"-f TLCL_eq6.gro "
    f"-o index-density.ndx",
    shell=True,
    check=True
)

subprocess.run(
    f"echo '5\n' | gmx density "
    f"-f TLCL_eq6.xtc "
    f"-s TLCL_eq6.tpr "
    f"-b 1500 "
    f"-d Y "
    f"-n index-density.ndx "
    f"-o TLCL-y-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

data = np.loadtxt(
    f"TLCL-y-density.xvg",
    comments=["#", "@"]
)

x = data[:, 0]
y = data[:, 1]

plt.plot(x, y)
plt.xlabel("Position y (nm)")
plt.ylabel(r"Mass density (kg m$^{-3}$)")
plt.title("TLCL phosphate density profile along y")
plt.grid()
plt.savefig("TLCL-y-density.png")
plt.show()
plt.close()