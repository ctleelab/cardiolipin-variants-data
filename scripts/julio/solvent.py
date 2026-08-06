systems="/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/systems"
mdps = "/scratch/local/julio/tutorial-martini/cardiolipin-variants-data/mdps_310"
import subprocess
import os
from curses import echo 


# subprocess.run(f'gmx grompp -f {mdps}/step1.1_minimization.mdp -p {systems}/TCL1-100.top -c {systems}/TCL1_100.gro -o {systems}/TCL1-100.tpr', shell=True, check=True)
# subprocess.run(f"gmx genion -s {systems}/TCL1-100.tpr -o {systems}/TCL1_neutral.gro -p {systems}/TCL1-100.top -neutral -conc 0.15", shell=True, check=True)

# subprocess.run(f'gmx grompp -f {mdps}/step1.1_minimization.mdp -p {systems}/TCL2-100.top -c {systems}/TCL2_100.gro -o {systems}/TCL2-100.tpr', shell=True, check=True)
# subprocess.run(f"gmx genion -s {systems}/TCL2-100.tpr -o {systems}/TCL2_neutral.gro -p {systems}/TCL2-100.top -neutral -conc 0.15", shell=True, check=True)

# subprocess.run(f'gmx grompp -f {mdps}/step1.1_minimization.mdp -p {systems}/TLCL-100.top -c {systems}/TLCL_100.gro -o {systems}/TLCL-100.tpr', shell=True, check=True)
# subprocess.run(f"gmx genion -s {systems}/TLCL-100.tpr -o {systems}/TLCL_neutral.gro -p {systems}/TLCL-100.top -neutral -conc 0.15", shell=True, check=True)

subprocess.run("gmx grompp \ -f step1.1_minimization.mdp \ -c {systems}/TCL1_neutral.gro \ -p TCL1-100.top \-o test.tpr", check=True, shell=True)