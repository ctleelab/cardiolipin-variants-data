#creating .top files for martini glass

# #TCL1
import subprocess

#your files
top = "TCL1_martiniglass.top"
gro = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/TCL1_eq6.gro"
xtc = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/TCL1_eq6.xtc"
tpr = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/TCL1_eq6.tpr"
PATH="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/figs_tcl/TCL1"
# step1: Create MartiniGlass visualization topology
martini_glass_top = f"martiniglass -p {top} -vf -f {gro}"
subprocess.run(martini_glass_top, shell=True, check=True)

#step2: Make visualization gro
trj = f"gmx trjconv -f {gro} -s {gro} -n index.ndx -o {PATH}vis.gro"
subprocess.run(trj, shell=True, check=True)

# step3: Make whole/centered trajectory
xtc = f"echo 0 0 |gmx trjconv -f {xtc} -s {tpr} -pbc mol -center -o {PATH}traj_whole.xtc"
subprocess.run(xtc, shell=True, check=True)

#TCL2
#your files
top = "TCL2_martiniglass.top"
gro = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/TCL2_eq6.gro"
xtc = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/TCL2_eq6.xtc"
tpr = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/TCL2_eq6.tpr"
PATH2="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/figs_tcl/TCL2"

# step1: Create MartiniGlass visualization topology
martini_glass_top = f"martiniglass -p {top} -vf -f {gro}"
subprocess.run(martini_glass_top, shell=True, check=True)

# step2: Make visualization gro
trj = f"gmx trjconv -f {gro} -s {gro} -n index.ndx -o {PATH2}vis.gro"
subprocess.run(trj, shell=True, check=True)

# step3: Make whole/centered trajectory
xtc = f"echo 0 0 |gmx trjconv -f {xtc} -s {tpr} -pbc mol -center -o {PATH2}traj_whole.xtc"
subprocess.run(xtc, shell=True, check=True)


#TLCL
#your files
top = "TLCL_martiniglass.top"
gro = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/TLCL_eq6.gro"
xtc = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/TLCL_eq6.xtc"
tpr = "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/TLCL_eq6.tpr"
PATH3="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/figs_tcl/TLCL"

# step1: Create MartiniGlass visualization topology
martini_glass_top = f"martiniglass -p {top} -vf -f {gro}"
subprocess.run(martini_glass_top, shell=True, check=True)

# step2: Make visualization gro
trj = f"gmx trjconv -f {gro} -s {gro} -n index.ndx -o {PATH3}vis.gro"
subprocess.run(trj, shell=True, check=True)

# step3: Make whole/centered trajectory
xtc = f"echo 0 0 |gmx trjconv -f {xtc} -s {tpr} -pbc mol -center -o {PATH3}traj_whole.xtc"
subprocess.run(xtc, shell=True, check=True)
