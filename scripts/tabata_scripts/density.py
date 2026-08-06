systems = '/scratch/local/ttorres/cardiolipin-variants-data/systems'

import subprocess
import numpy as np
import matplotlib.pyplot as plt
#-------------------Z------------------------

# TCL1
# subprocess.run(
#     f"echo 'a P*\nq\n' | gmx make_ndx "
#     f"-f {systems}/TCL1-eq6.gro "
#     f"-o {systems}/index-density.ndx",
#     shell=True,
#     check=True
# )

# subprocess.run(
#     f"echo '5\n' | gmx density "
#     f"-f {systems}/TCL1-eq6.xtc "
#     f"-s {systems}/TCL1-eq6.tpr "
#     f"-b 1500 "
#     f"-n {systems}/index-density.ndx "
#     f"-o {systems}/TCL1-p-density.xvg "
#     f"-xvg no",
#     shell=True,
#     check=True
# )

# import numpy as np
# import matplotlib.pyplot as plt

# data = np.loadtxt(
#     f"{systems}/TCL1-p-density.xvg",
#     comments=["#", "@"]
# )

# x = data[:, 0]
# y = data[:, 1]

# plt.plot(x, y)
# plt.xlabel("Position z (nm)")
# plt.ylabel(r"Mass density (kg m$^{-3}$)")
# plt.title("TCL1 phosphate density profile")
# plt.grid()
# plt.savefig("TCL1-z-density.png")
# plt.show()
# plt.close()

# # TCL2
# subprocess.run(
#     f"echo 'a P*\nq\n' | gmx make_ndx "
#     f"-f {systems}/TCL2-eq6.gro "
#     f"-o {systems}/index-density.ndx",
#     shell=True,
#     check=True
# )

# subprocess.run(
#     f"echo '5\n' | gmx density "
#     f"-f {systems}/TCL2-eq6.xtc "
#     f"-s {systems}/TCL2-eq6.tpr "
#     f"-b 1500 "
#     f"-n {systems}/index-density.ndx "
#     f"-o {systems}/TCL2-p-density.xvg "
#     f"-xvg no",
#     shell=True,
#     check=True
# )

# import numpy as np
# import matplotlib.pyplot as plt

# data = np.loadtxt(
#     f"{systems}/TCL2-p-density.xvg",
#     comments=["#", "@"]
# )

# x = data[:, 0]
# y = data[:, 1]

# plt.plot(x, y)
# plt.xlabel("Position z (nm)")
# plt.ylabel(r"Mass density (kg m$^{-3}$)")
# plt.title("TCL2 phosphate density profile")
# plt.grid()
# plt.savefig("TCL2-z-density.png")
# plt.show()
# plt.close()

# # TLCL
# subprocess.run(
#     f"echo 'a P*\nq\n' | gmx make_ndx "
#     f"-f {systems}/TLCL-eq6.gro "
#     f"-o {systems}/index-density.ndx",
#     shell=True,
#     check=True
# )

# subprocess.run(
#     f"echo '5\n' | gmx density "
#     f"-f {systems}/TLCL-eq6.xtc "
#     f"-s {systems}/TLCL-eq6.tpr "
#     f"-b 1500 "
#     f"-n {systems}/index-density.ndx "
#     f"-o {systems}/TLCL-p-density.xvg "
#     f"-xvg no",
#     shell=True,
#     check=True
# )

# import numpy as np
# import matplotlib.pyplot as plt

# data = np.loadtxt(
#     f"{systems}/TLCL-p-density.xvg",
#     comments=["#", "@"]
# )

# x = data[:, 0]
# y = data[:, 1]

# plt.plot(x, y)
# plt.xlabel("Position z (nm)")
# plt.ylabel(r"Mass density (kg m$^{-3}$)")
# plt.title("TLCL phosphate density profile")
# plt.grid()
# plt.savefig("TLCL-z-density.png")
# plt.show()
# plt.close

#-------------------X------------------------


# TCL1
# subprocess.run(
#     f"echo 'a P*\nq\n' | gmx make_ndx "
#     f"-f {systems}/TCL1-eq6.gro "
#     f"-o {systems}/index-density.ndx",
#     shell=True,
#     check=True
# )

# subprocess.run(
#     f"echo '5\n' | gmx density "
#     f"-f {systems}/TCL1-eq6.xtc "
#     f"-s {systems}/TCL1-eq6.tpr "
#     f"-b 1500 "
#     f"-d Y "
#     f"-n {systems}/index-density.ndx "
#     f"-o {systems}/TCL1-y-density.xvg "
#     f"-xvg no",
#     shell=True,
#     check=True
# )

# data = np.loadtxt(
#     f"{systems}/TCL1-y-density.xvg",
#     comments=["#", "@"]
# )

# x = data[:, 0]
# y = data[:, 1]

# plt.plot(x, y)
# plt.xlabel("Position y (nm)")
# plt.ylabel(r"Mass density (kg m$^{-3}$)")
# plt.title("TCL1 phosphate density profile along y")
# plt.grid()
# plt.savefig("TCL1-y-density.png")
# plt.show()
# plt.close()


# # TCL2
# subprocess.run(
#     f"echo 'a P*\nq\n' | gmx make_ndx "
#     f"-f {systems}/TCL2-eq6.gro "
#     f"-o {systems}/index-density.ndx",
#     shell=True,
#     check=True
# )

# subprocess.run(
#     f"echo '5\n' | gmx density "
#     f"-f {systems}/TCL2-eq6.xtc "
#     f"-s {systems}/TCL2-eq6.tpr "
#     f"-b 1500 "
#     f"-d Y "
#     f"-n {systems}/index-density.ndx "
#     f"-o {systems}/TCL2-y-density.xvg "
#     f"-xvg no",
#     shell=True,
#     check=True
# )

# data = np.loadtxt(
#     f"{systems}/TCL2-y-density.xvg",
#     comments=["#", "@"]
# )

# x = data[:, 0]
# y = data[:, 1]

# plt.plot(x, y)
# plt.xlabel("Position y (nm)")
# plt.ylabel(r"Mass density (kg m$^{-3}$)")
# plt.title("TCL2 phosphate density profile along y")
# plt.grid()
# plt.savefig("TCL2-y-density.png")
# plt.show()
# plt.close()


# # TLCL
# subprocess.run(
#     f"echo 'a P*\nq\n' | gmx make_ndx "
#     f"-f {systems}/TLCL-eq6.gro "
#     f"-o {systems}/index-density.ndx",
#     shell=True,
#     check=True
# )

# subprocess.run(
#     f"echo '5\n' | gmx density "
#     f"-f {systems}/TLCL-eq6.xtc "
#     f"-s {systems}/TLCL-eq6.tpr "
#     f"-b 1500 "
#     f"-d Y "
#     f"-n {systems}/index-density.ndx "
#     f"-o {systems}/TLCL-y-density.xvg "
#     f"-xvg no",
#     shell=True,
#     check=True
# )

# data = np.loadtxt(
#     f"{systems}/TLCL-y-density.xvg",
#     comments=["#", "@"]
# )

# x = data[:, 0]
# y = data[:, 1]

# plt.plot(x, y)
# plt.xlabel("Position y (nm)")
# plt.ylabel(r"Mass density (kg m$^{-3}$)")
# plt.title("TLCL phosphate density profile along y")
# plt.grid()
# plt.savefig("TLCL-y-density.png")
# plt.show()
# plt.close()

# -------------------------------- X------------------------

systems = '/scratch/local/ttorres/cardiolipin-variants-data/systems'

import subprocess
import numpy as np
import matplotlib.pyplot as plt

# TCL1
subprocess.run(
    f"echo 'a P*\nq\n' | gmx make_ndx "
    f"-f {systems}/TCL1-eq6.gro "
    f"-o {systems}/index-density.ndx",
    shell=True,
    check=True
)

subprocess.run(
    f"echo '5\n' | gmx density "
    f"-f {systems}/TCL1-eq6.xtc "
    f"-s {systems}/TCL1-eq6.tpr "
    f"-b 1500 "
    f"-d X "
    f"-n {systems}/index-density.ndx "
    f"-o {systems}/TCL1-x-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

data = np.loadtxt(
    f"{systems}/TCL1-x-density.xvg",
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
    f"-f {systems}/TCL2-eq6.gro "
    f"-o {systems}/index-density.ndx",
    shell=True,
    check=True
)

subprocess.run(
    f"echo '5\n' | gmx density "
    f"-f {systems}/TCL2-eq6.xtc "
    f"-s {systems}/TCL2-eq6.tpr "
    f"-b 1500 "
    f"-d X "
    f"-n {systems}/index-density.ndx "
    f"-o {systems}/TCL2-x-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

data = np.loadtxt(
    f"{systems}/TCL2-x-density.xvg",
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
    f"-f {systems}/TLCL-eq6.gro "
    f"-o {systems}/index-density.ndx",
    shell=True,
    check=True
)

subprocess.run(
    f"echo '5\n' | gmx density "
    f"-f {systems}/TLCL-eq6.xtc "
    f"-s {systems}/TLCL-eq6.tpr "
    f"-b 1500 "
    f"-d X "
    f"-n {systems}/index-density.ndx "
    f"-o {systems}/TLCL-x-density.xvg "
    f"-xvg no",
    shell=True,
    check=True
)

data = np.loadtxt(
    f"{systems}/TLCL-x-density.xvg",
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