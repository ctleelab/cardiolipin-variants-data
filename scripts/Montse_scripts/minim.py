import os 
os.environ["GMX_MAXBACKUP"] = "-1"

# #min1
# PATH="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310"
# import subprocess 
# subprocess.run(f"gmx grompp -f {PATH}/step1.1_minimization.mdp -c TCL1_solvated.gro -p TCL1.top -n TCL1index.ndx -o TCL1min.tpr", shell=True, check=True)
# subprocess.run(f"gmx mdrun -deffnm TCL1min", shell=True, check=True) 

# subprocess.run(f"gmx grompp -f {PATH}/step1.1_minimization.mdp -c TCL2_solvated.gro -p TCL2.top -n TCL2index.ndx -o TCL2min.tpr", shell=True, check=True)
# subprocess.run(f"gmx mdrun -deffnm TCL2min", shell=True, check=True)

# subprocess.run(f"gmx grompp -f {PATH}/step1.1_minimization.mdp -c TLCL_solvated.gro -p TLCL.top -n TLCLindex.ndx -o TLCLmin.tpr", shell=True, check=True)
# subprocess.run(f"gmx mdrun -deffnm TLCLmin", shell=True, check=True)

#min2
PATH="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310"
import subprocess 
subprocess.run(f"gmx grompp -f {PATH}/step1.2_minimization.mdp -c TCL1_solvated.gro -p TCL1.top -n TCL1index.ndx -o TCL1min2.tpr", shell=True, check=True)
subprocess.run(f"gmx mdrun -deffnm TCL1min2", shell=True, check=True) 

subprocess.run(f"gmx grompp -f {PATH}/step1.2_minimization.mdp -c TCL2_solvated.gro -p TCL2.top -n TCL2index.ndx -o TCL2min2.tpr", shell=True, check=True)
subprocess.run(f"gmx mdrun -deffnm TCL2min2", shell=True, check=True)

subprocess.run(f"gmx grompp -f {PATH}/step1.2_minimization.mdp -c TLCL_solvated.gro -p TLCL.top -n TLCLindex.ndx -o TLCLmin2.tpr", shell=True, check=True)
subprocess.run(f"gmx mdrun -deffnm TLCLmin2", shell=True, check=True)

