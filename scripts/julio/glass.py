#creating .top files for martini glass


import subprocess
from pathlib import Path
import os

glass=Path("/scratch/mola/julio/cardiolipin-variants-data/systems/Martini-glass/TCL1")
glass.mkdir(parents=True, exist_ok=True)
os.chdir(glass)



#your files
systems="/scratch/mola/julio/cardiolipin-variants-data/systems"

top = f"{systems}/TCL1-100.top"
gro = f"{systems}/TCL1_6equilibration.gro"
xtc = f"{systems}/TCL1_6equilibration.xtc"
tpr = f"{systems}/TCL1_6equilibration.tpr"



# step1: Create MartiniGlass visualization topology
martini_glass_top = f"martiniglass -p {top} -vf -f {gro}"
subprocess.run(martini_glass_top, shell=True, check=True)




# step2: Make visualization gro
trj = f"gmx trjconv -f {gro} -s {gro} -n index.ndx -o vis.gro"
subprocess.run(trj, shell=True, check=True)


# step3: Make whole/centered trajectory
xtc = f"echo 0 0 |gmx trjconv -f {xtc} -s {tpr} -pbc mol -center -o traj_whole.xtc"
subprocess.run(xtc, shell=True, check=True)
