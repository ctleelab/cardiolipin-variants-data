#!/bin/csh -e

set MDP_BASE="/scratch/ctlee/2022-mitochondria-lipidomics-md/mdps_continuation/"


setenv GMX_MAXBACKUP -1
setenv GMX_MAXCONSTRWARN -1
gmx grompp -f ${MDP_BASE}/step6.0_minimization.mdp -c initial.gro -r initial.gro -p system.top  -o minimization0.tpr -maxwarn 10000
gmx mdrun -deffnm minimization0 -v -nt 64 -rdd 1.5

gmx grompp -f ${MDP_BASE}/step6.1_minimization.mdp -c minimization0.gro -p system.top -o minimization1.tpr 
gmx mdrun -deffnm minimization1 -v -nt 64
unsetenv GMX_MAXCONSTRWARN
unsetenv GMX_MAXBACKUP
