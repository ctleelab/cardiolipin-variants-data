#!/bin/bash
set -e 
#sets the base path
MDP_BASE="/scratch/csarto/Repos/cardiolipin-variants-data/mdps_310"

# Prevents GROMACS from creating backup files (#file.x#)
export GMX_MAXBACKUP=-1
# Suppresses warning about contrains (lets grommp continue despite many warnings)
export GMX_MAXCONSTRWARN=-1

#creates the .tpr file
gmx grompp -f "${MDP_BASE}/step1.1_minimization.mdp" -c initial.gro -r initial.gro -p system.top -o minimization1.tpr

#running the minimization for min1
gmx mdrun -deffnm minimization1 -v -nt 32 -rdd 1.5 

