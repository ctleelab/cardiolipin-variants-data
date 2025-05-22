#!/bin/bash
set -e 

setenv GMX_GPU_DD_COMMS 1
setenv GMX_FORCE_UPDATE_DEFAULT_GPU 1

set GPU_ID = $1
@ GPU_ID = ($GPU_ID % 2)
@ NT = 16
@ OFFSET = ($1 * $NT)

#sets the base path
MDP_BASE="/scratch/casakurai/cardiolipin-variants-data/mdps"

#first equilibration 
gmx grompp -p system.top -f ${MDP_BASE}/step6.2_equilibration.mdp -n index.ndx -c minimization1.gro -r minimization1.gro -o equilibration.tpr 
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration 

#second equilibration 
gmx grompp -p system.top -f ${MDP_BASE}/step6.3_equilibration.mdp -n index.ndx -c minimization1.gro -r minimization1.gro -o equilibration.tpr -t equilibration.cpt
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration -cpi equilibration.cpt -noappend


gmx grompp -p system.top -f ${MDP_BASE}/step6.4_equilibration.mdp -n index.ndx -c minimization1.gro -r minimization1.gro -o equilibration.tpr -t equilibration.cpt 
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration -cpi equilibration.cpt -noappend

gmx grompp -p system.top -f ${MDP_BASE}/step6.5_equilibration.mdp -n index.ndx -c minimization1.gro -r minimization1.gro -o equilibration.tpr -t equilibration.cpt
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration -cpi equilibration.cpt -noappend

gmx grompp -p system.top -f ${MDP_BASE}/step6.6_equilibration.mdp -n index.ndx -c minimization1.gro -r minimization1.gro -o equilibration.tpr -t equilibration.cpt
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration -cpi equilibration.cpt -noappend

gmx grompp -p system.top -f ${MDP_BASE}/step6.7_equilibration.mdp -n index.ndx -c minimization1.gro -r minimization1.gro -o equilibration.tpr -t equilibration.cpt
gmx mdrun -nt $NT -update gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride 1 -nstlist 100 -deffnm equilibration -cpi equilibration.cpt -noappend
