#!/bin/bash 
set -e

# PROCESS=$(( $1 + 1 ))      # Runs on half right nodes
PROCESS=$1          # Runs on half left node
GPU_ID=$((PROCESS % 2))
NT=8
PINSTRIDE=2
OFFSET=$(( ( PROCESS * NT ) + 1 ))

echo "GPU_ID: $GPU_ID"
echo "OFFSET: $OFFSET"

MDP_BASE="/scratch/csarto/Repos/cardiolipin-variants-data/mdps_310"

# Prevents GROMACS from creating backup files (#file.x#)
export GMX_MAXBACKUP=-1
# Suppresses warning about contrains (lets grommp continue despite many warnings)
export GMX_MAXCONSTRWARN=-1

gmx grompp -p system.top -f ${MDP_BASE}/step2.2_equilibration.mdp -n index.ndx -c minimization1.gro -r minimization1.gro -o equilibration2.tpr 
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm equilibration2 

gmx grompp -p system.top -f ${MDP_BASE}/step2.3_equilibration.mdp -n index.ndx -c equilibration2.gro -r equilibration2.gro -t equilibration2.cpt -o equilibration3.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm equilibration3 

gmx grompp -p system.top -f ${MDP_BASE}/step2.4_equilibration.mdp -n index.ndx -c equilibration3.gro -r equilibration3.gro -t equilibration3.cpt -o equilibration4.tpr 
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm equilibration4 

gmx grompp -p system.top -f ${MDP_BASE}/step2.5_equilibration.mdp -n index.ndx -c equilibration4.gro -r equilibration4.gro -t equilibration4.cpt -o equilibration5.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm equilibration5 

gmx grompp -p system.top -f ${MDP_BASE}/step2.6_equilibration.mdp -n index.ndx -c equilibration5.gro -r equilibration5.gro -t equilibration5.cpt -o equilibration6.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm equilibration6 

gmx grompp -p system.top -f ${MDP_BASE}/step2.7_equilibration.mdp -n index.ndx -c equilibration6.gro -r equilibration6.gro -t equilibration6.cpt -o equilibration7.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm equilibration7 
