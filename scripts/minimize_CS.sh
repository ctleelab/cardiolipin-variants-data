#!/bin/bash
set -e 
#sets the base path
MDP_BASE="/scratch/casakurai/cardiolipin-variants-data/mdps"
minimization="/scratch/casakurai/cardiolipin-variants-data/systems/system2_CDL_sat1/minimization"


#this prevents GROMACS from creating backup files (#file.x#)
export GMX_MAXBACKUP=-1
#suppresses warning about contrains (lets grommp continue despite many warnings)
export GMX_MAXCONSTRWARN=-1

#creates the .tpr file
gmx grompp -f "${MDP_BASE}/step6.0_minimization.mdp" -c "${minimization}/initial.gro" -r "${minimization}/initial.gro" -p "${minimization}/system.top" -o "${minimization}/minimization0.tpr"

#-deffnm GROMACS will automatically name all input and output files with minimization0
#-64 means use of 64 threads
#-rdd 1.5: inceases the neighborhood searching distances 
gmx mdrun -deffnm /scratch/casakurai/cardiolipin-variants-data/systems/system2_CDL_sat1/minimization/minimization0 -v -nt 64 -rdd 1.5 



#second minimization step, creating the .tpr file
gmx grompp -f "${MDP_BASE}/step6.1_minimization.mdp" -c "${minimization}/minimization0.gro" -p "${minimization}/system.top" -o "${minimization}/minimization1.tpr"

#running the minimization for min1
gmx mdrun -deffnm /scratch/casakurai/cardiolipin-variants-data/systems/system2_CDL_sat1/minimization/minimization1 -v -nt 64 


unsetenv GMX_MAXCONSTRWARN
unsetenv GMX_MAXBACKUP
