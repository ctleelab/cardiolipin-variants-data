#creating .top files for martini glass

# #TCL1
import subprocess

#your files

#TCL2
#your files
top = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/figs_tcl/TCL2_martiniglass.top"
gro = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/3/TCL2_prod1.gro"
xtc = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/3/TCL2_prod1.xtc"
tpr = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/3/TCL2_prod1.tpr"
PATH2="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/figs_tcl/TCL2"

# step1: Create MartiniGlass visualization topology
martini_glass_top = f"martiniglass -p {top} -vf -f {gro}"
subprocess.run(martini_glass_top, shell=True, check=True)

# step2: Make visualization gro
trj = f"gmx trjconv -f {gro} -s {gro} -n index.ndx -o {PATH2}vis.gro"
subprocess.run(trj, shell=True, check=True)

# step3: Make whole/centered trajectory
xtc = f"echo 0 0 |gmx trjconv -f {xtc} -n index.ndx -s {tpr} -pbc mol -center -o {PATH2}traj_whole.xtc"
subprocess.run(xtc, shell=True, check=True)

