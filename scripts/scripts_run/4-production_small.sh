#!/bin/bash 
set -e

PROCESS=$1          
GPU_ID=$((PROCESS % 2))
NT=8
PINSTRIDE=2
OFFSET=$((PROCESS*NT*2))   ## Runs on half left nodes

MDP_BASE="../../mdps_310"

EXTEND_TIME=1000000

gmx grompp -p system.top -f ${MDP_BASE}/step3.8_production.mdp -n index.ndx -c equilibration7.gro -o production.tpr -t equilibration7.cpt
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm production 

gmx convert-tpr -s production.tpr -extend $EXTEND_TIME -o production.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm production -cpi production.cpt

EXTEND_TIME_LP=100000

# RESTART AS NEW TRAJECTORY
gmx grompp -p system.top -f ${MDP_BASE}/step3.9_production.mdp -n index.ndx -c production.gro -o production_100.tpr -t production.cpt
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm production_100

gmx convert-tpr -s production_100.tpr -extend $EXTEND_TIME_LP -o production_100.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm production_100 -cpi production_100.cpt

gmx convert-tpr -s production_100.tpr -extend $EXTEND_TIME_LP -o production_100.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm production_100 -cpi production_100.cpt

