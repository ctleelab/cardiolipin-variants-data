#!/bin/csh  -e

#setenv GMX_ENABLE_DIRECT_GPU_COMM 1
#setenv GMX_FORCE_UPDATE_DEFAULT_GPU 1

set GPU_ID = $1
@ GPU_ID = ($GPU_ID % 2)
@ NT = 32
@ OFFSET = ($1 * $NT)
set MDP_BASE="/scratch/ctlee/2022-mitochondria-lipidomics-md/mdps_continuation/"


set EXTEND_TIME=1000000

gmx grompp -p ./system.top -f ${MDP_BASE}/step7.2_production.mdp -n ./index.ndx -maxwarn 10 -c ./equilibration.gro -o ./production.tpr -t equilibration.cpt
gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm production 


gmx convert-tpr -s production.tpr -extend $EXTEND_TIME -o production.tpr
gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm production -cpi production.cpt


gmx convert-tpr -s production.tpr -extend $EXTEND_TIME -o production.tpr
gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm production -cpi production.cpt


gmx convert-tpr -s production.tpr -extend $EXTEND_TIME -o production.tpr
gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm production -cpi production.cpt


gmx convert-tpr -s production.tpr -extend $EXTEND_TIME -o production.tpr
gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm production -cpi production.cpt

# RESTART AS NEW TRAJECTORY
#gmx grompp -p ./system.top -f ${MDP_BASE}/step7.3_production.mdp -n ./index.ndx -maxwarn 10 -c ./production.gro -o ./production+100.tpr -t production.cpt
#gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -deffnm production+100
