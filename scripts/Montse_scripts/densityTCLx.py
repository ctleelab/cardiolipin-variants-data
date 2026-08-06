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
    f"-d X "
    f"-n index-density.ndx "
    f"-o TCL1-x-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

data = np.loadtxt(
    f"TCL1-x-density.xvg",
    comments=["#", "@"]
)

x = data[:, 0]
y = data[:, 1]

plt.plot(x, y)
plt.xlabel("Position x (nm)")
plt.ylabel(r"Mass density (kg m$^{-3}$)")
plt.title("TCL1 phosphate density profile along x")
plt.grid()
plt.savefig("TCL1-x-density.png")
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
    f"-d X "
    f"-n index-density.ndx "
    f"-o TCL2-x-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

data = np.loadtxt(
    f"TCL2-x-density.xvg",
    comments=["#", "@"]
)

x = data[:, 0]
y = data[:, 1]

plt.plot(x, y)
plt.xlabel("Position x (nm)")
plt.ylabel(r"Mass density (kg m$^{-3}$)")
plt.title("TCL2 phosphate density profile along x")
plt.grid()
plt.savefig("TCL2-x-density.png")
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
    f"-d X "
    f"-n index-density.ndx "
    f"-o TLCL-x-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

data = np.loadtxt(
    f"TLCL-x-density.xvg",
    comments=["#", "@"]
)

x = data[:, 0]
y = data[:, 1]

plt.plot(x, y)
plt.xlabel("Position x (nm)")
plt.ylabel(r"Mass density (kg m$^{-3}$)")
plt.title("TLCL phosphate density profile along x")
plt.grid()
plt.savefig("TLCL-x-density.png")
plt.show()
plt.close()