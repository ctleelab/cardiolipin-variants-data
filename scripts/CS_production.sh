#!/bin/bash

set -e
export GMX_GPU_DD_COMMS=1
export GMX_FORCE_UPDATE_DEFAULT_GPU=1

GPU_ID=$1
GPU_ID=$(( GPU_ID % 2))
NT=32
OFFSET=$(( $1 * NT ))

#sets the base path
MDP_BASE="/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/mdps"

OUTPUT_DIR="/scratch/casakurai/cardiolipin-variants-project/cardiolipin-variants-data/systems/system1_CDL/prod"

echo "Enter your minimization path:"
read minimization 
echo "$minimization"

echo "Enter your equilibration path:"
read equil
echo "$equil"

echo "Enter your production path:"
read prod
echo "$prod"

#set EXTEND_TIME=1000000

gmx grompp -p "${minimization}/system.top" -f "${MDP_BASE}/step7.2_production.mdp" -c "${equil}/equilibration6.gro" -o "${prod}/production1.tpr" -t "${equil}/equilibration6.cpt"

gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm "${prod}/production1"


#gmx convert-tpr -s production.tpr -extend $EXTEND_TIME -o production.tpr
#gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm production -cpi production.cpt


#gmx convert-tpr -s production.tpr -extend $EXTEND_TIME -o production.tpr
#gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm production -cpi production.cpt


#gmx convert-tpr -s production.tpr -extend $EXTEND_TIME -o production.tpr
#gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm production -cpi production.cpt


#gmx convert-tpr -s production.tpr -extend $EXTEND_TIME -o production.tpr
#gmx mdrun -nt $NT -pin on -update gpu -gpu_id $GPU_ID -deffnm production -cpi production.cpt

# RESTART AS NEW TRAJECTORY
#gmx grompp -p ./system.top -f ${MDP_BASE}/step7.3_production.mdp -n ./index.ndx -maxwarn 10 -c ./production.gro -o ./production+100.tpr -t production.cpt
#gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -deffnm production+100
