#!/bin/bash
set -e 
#sets the base path
MDP_BASE="/scratch/casakurai/cardiolipin-variants-data/mdps"
initial_insane="/scratch/casakurai/cardiolipin-variants-data/initial_insane/system1_CDL"


#this prevents GROMACS from creating backup files (#file.x#)
export GMX_MAXBACKUP=-1
#suppresses warning about contrains (lets grommp continue despite many warnings)
export GMX_MAXCONSTRWARN=-1

#creates the .tpr file
gmx grompp -f "${MDP_BASE}/step6.0_minimization.mdp" -c "${initial_insane}/initial.gro" -r "${initial_insane}/initial.gro" -p "${initial_insane}/system.top" -o "${initial_insane}/minimization0.tpr"

#-deffnm GROMACS will automatically name all input and output files with minimization0
#-64 means use of 64 threads
#-rdd 1.5: inceases the neighborhood searching distances 
gmx mdrun -deffnm /scratch/casakurai/cardiolipin-variants-data/initial_insane/system1_CDL/minimization0 -v -nt 64 -rdd 1.5


#second minimization step, creating the .tpr file
gmx grompp -f "${MDP_BASE}/step6.1_minimization.mdp" -c "${initial_insane}/minimization0.gro" -p "${initial_insane}/system.top" -o "${initial_insane}/minimization1.tpr"

#running the minimization for min1
gmx mdrun -deffnm /scratch/casakurai/cardiolipin-variants-data/initial_insane/system1_CDL/minimization1 -v -nt 64

unsetenv GMX_MAXCONSTRWARN
unsetenv GMX_MAXBACKUP
