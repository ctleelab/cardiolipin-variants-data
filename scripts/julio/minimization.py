#grouping
systems="/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/systems"
mdps="/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/mdps_310"
from curses import echo
import os
import subprocess

# if os.path.exists(f"{systems}/TCL1_index.ndx"):
#     os.remove(f"{systems}/TCL1_index.ndx")
# subprocess.run (f'echo -e "r W | r NA | r CL\n name 7 Solvent\\n r TCL1\n name 8 Bilayer\nq" | gmx make_ndx -f {systems}/TCL1_neutral.gro -o {systems}/TCL1_index.ndx', shell=True, check=True)

# if os.path.exists(f"{systems}/TCL2_index.ndx"):
#     os.remove(f"{systems}/TCL2_index.ndx")
# subprocess.run (f'echo -e "r W | r NA | r CL\n name 7 Solvent\\n r TCL2\n name 8 Bilayer\nq" | gmx make_ndx -f {systems}/TCL2_neutral.gro -o {systems}/TCL2_index.ndx', shell=True, check=True)

# if os.path.exists(f"{systems}/TLCL_index.ndx"):
#     os.remove(f"{systems}/TLCL_index.ndx")
# subprocess.run (f'echo -e "r W | r NA | r CL\n name 7 Solvent\\n r TLCL\n name 8 Bilayer\nq" | gmx make_ndx -f {systems}/TLCL_neutral.gro -o {systems}/TLCL_index.ndx', shell=True, check=True)

#MINIMIZATION

# subprocess.run (f"gmx grompp -f {mdps}/step1.1_minimization.mdp -c {systems}/TCL1_neutral.gro -p {systems}/TCL1-100.top -n {systems}/TCL1_index.ndx -o {systems}/TCL1_minimized.tpr", shell=True, check=True)
# subprocess.run (f"gmx mdrun -deffnm {systems}/TCL1_minimized", shell=True, check=True)

# subprocess.run (f"gmx grompp -f {mdps}/step1.1_minimization.mdp -c {systems}/TCL2_neutral.gro -p {systems}/TCL2-100.top -n {systems}/TCL2_index.ndx -o {systems}/TCL2_minimized.tpr", shell=True, check=True)
# subprocess.run (f"gmx mdrun -deffnm {systems}/TCL2_minimized", shell=True, check=True)

# subprocess.run (f"gmx grompp -f {mdps}/step1.1_minimization.mdp -c {systems}/TLCL_neutral.gro -p {systems}/TLCL-100.top -n {systems}/TLCL_index.ndx -o {systems}/TLCL_minimized.tpr", shell=True, check=True)
# subprocess.run (f"gmx mdrun -deffnm {systems}/TLCL_minimized", shell=True, check=True)

# subprocess.run (f"gmx grompp -f {mdps}/step1.2_minimization.mdp -c {systems}/TCL1_neutral.gro -p {systems}/TCL1-100.top -n {systems}/TCL1_index.ndx -o {systems}/TCL1_2minimized.tpr", shell=True, check=True)
# subprocess.run (f"gmx mdrun -deffnm {systems}/TCL1_2minimized", shell=True, check=True)

# subprocess.run (f"gmx grompp -f {mdps}/step1.2_minimization.mdp -c {systems}/TCL2_neutral.gro -p {systems}/TCL2-100.top -n {systems}/TCL2_index.ndx -o {systems}/TCL2_2minimized.tpr", shell=True, check=True)
# subprocess.run (f"gmx mdrun -deffnm {systems}/TCL2_2minimized", shell=True, check=True)

subprocess.run (f"gmx grompp -f {mdps}/step1.2_minimization.mdp -c {systems}/TLCL_neutral.gro -p {systems}/TLCL-100.top -n {systems}/TLCL_index.ndx -o {systems}/TLCL_2minimized.tpr", shell=True, check=True)
subprocess.run (f"gmx mdrun -deffnm {systems}/TLCL_2minimized", shell=True, check=True)
