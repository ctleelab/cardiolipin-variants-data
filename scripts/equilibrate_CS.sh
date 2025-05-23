#!/bin/bash
set -e 

export GMX_GPU_DD_COMMS=1
export GMX_FORCE_UPDATE_DEFAULT_GPU=1

GPU_ID=$1
GPU_ID=$(( GPU_ID % 2 ))
NT=16
OFFSET=$(( $1 * NT ))

echo "GPU_ID: $GPU_ID"
echo "OFFSET: $OFFSET"

#sets the base path
MDP_BASE="/scratch/casakurai/cardiolipin-variants-data/mdps"
minimization="/scratch/casakurai/cardiolipin-variants-data/systems/system2_CDL_sat1/minimization"
equil="/scratch/casakurai/cardiolipin-variants-data/systems/system2_CDL_sat1/equil"

#first equilibration 
#maxwarn set at 1 to allow Berendsen barostat to be used
#gmx grompp -p "${minimization}/system.top" -f "${MDP_BASE}/step6.2_equilibration.mdp" -c "${minimization}/minimization1.gro" -r "${minimization}/minimization1.gro" -o "${equil}/equilibration1.tpr" -maxwarn 1
#gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm "${equil}/equilibration1"

#second equilibration 
#gmx grompp -p "${minimization}/system.top" -f "${MDP_BASE}/step6.3_equilibration.mdp" -c "${equil}/equilibration1.gro" -r "${equil}/equilibration1.gro" -o "${equil}/equilibration2.tpr" -maxwarn 1
#gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm "${equil}/equilibration2"  

#third equilibration
#gmx grompp -p "${minimization}/system.top" -f "${MDP_BASE}/step6.4_equilibration.mdp" -c "${equil}/equilibration2.gro" -r "${equil}/equilibration2.gro" -o "${equil}/equilibration3.tpr" -maxwarn 1
#gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm "${equil}/equilibration3" 

#fourth equilibration 
gmx grompp -p "${minimization}/system.top" -f "${MDP_BASE}/step6.5_equilibration.mdp" -c "${equil}/equilibration3.gro" -r "${equil}/equilibration3.gro" -o "${equil}/equilibration4.tpr" -maxwarn 1
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm "${equil}/equilibration4"  

#fifth equilibration
gmx grompp -p "${minimization}/system.top" -f "${MDP_BASE}/step6.6_equilibration.mdp" -c "${equil}/equilibration4.gro" -r "${equil}/equilibration4.gro" -o "${equil}/equilibration5.tpr" -maxwarn 1
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm "${equil}/equilibration5" 

#sixth equilibration 
#no force imposed on lipids 
#shorter time step 
#gmx grompp -p system.top -f ${MDP_BASE}/step6.7_equilibration.mdp -c minimization1.gro -r minimization1.gro -o equilibration.tpr 
#gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration  -noappend
