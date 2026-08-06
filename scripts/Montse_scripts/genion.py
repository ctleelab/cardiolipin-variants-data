import subprocess 
gmx="/software/repo/gromacs/2025.2/bin/gmx"
PATH="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310"

# subprocess.run([gmx, "grompp", "-f", f"{PATH}/step1.1_minimization.mdp", "-p", "TCL1.top", "-c", "TCL1.gro", "-o", "TCL1_minimization.tpr"])
# subprocess.run([gmx, "genion", "-s", "TCL1_minimization.tpr", "-o", "TCL1_solvated.gro", "-p", "TCL1.top", "-neutral", "-conc", "0.15"])

# subprocess.run([gmx, "grompp", "-f", f"{PATH}/step1.1_minimization.mdp", "-p", "TCL2.top", "-c", "TCL2.gro", "-o", "TCL2_minimization.tpr"])
# subprocess.run([gmx, "genion", "-s", "TCL2_minimization.tpr", "-o", "TCL2_solvated.gro", "-p", "TCL2.top", "-neutral", "-conc", "0.15"])

subprocess.run([gmx, "grompp", "-f", f"{PATH}/step1.1_minimization.mdp", "-p", "TLCL.top", "-c", "TLCL.gro", "-o", "TLCL_minimization.tpr"])
subprocess.run([gmx, "genion", "-s", "TLCL_minimization.tpr", "-o", "TLCL_solvated.gro", "-p", "TLCL.top", "-neutral", "-conc", "0.15"])
