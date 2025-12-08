#!/bin/csh

setenv GMX_GPU_DD_COMMS 1
setenv GMX_FORCE_UPDATE_DEFAULT_GPU 1

set GPU_ID = $1
@ GPU_ID = ($GPU_ID % 2)
@ NT = 16
@ OFFSET = ($1 * $NT)
set MDP_BASE="/scratch/csarto/work/cardiolipin-variants-data/mdps"

gmx grompp -p system.top -f ${MDP_BASE}/step2.2_equilibration.mdp -n index.ndx -c minimization1.gro -maxwarn 10 -r minimization1.gro -o equilibration2.tpr 
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration2 

gmx grompp -p system.top -f ${MDP_BASE}/step2.3_equilibration.mdp -n index.ndx -c equilibration2.gro -maxwarn 10 -r equilibration2.gro -t equilibration2.cpt -o equilibration3.tpr
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration3 

gmx grompp -p system.top -f ${MDP_BASE}/step2.4_equilibration.mdp -n index.ndx -c equilibration3.gro -maxwarn 10 -r equilibration3.gro -t equilibration3.cpt -o equilibration4.tpr 
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration4 

gmx grompp -p system.top -f ${MDP_BASE}/step2.5_equilibration.mdp -n index.ndx -c equilibration4.gro -maxwarn 10 -r equilibration4.gro -t equilibration4.cpt -o equilibration5.tpr
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration5 

gmx grompp -p system.top -f ${MDP_BASE}/step2.6_equilibration.mdp -n index.ndx -c equilibration5.gro -maxwarn 10 -r equilibration5.gro -t equilibration5.cpt -o equilibration6.tpr
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration6 

gmx grompp -p system.top -f ${MDP_BASE}/step2.7_equilibration.mdp -n index.ndx -c equilibration6.gro -maxwarn 10 -r equilibration6.gro -t equilibration6.cpt -o equilibration7.tpr
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration7 
