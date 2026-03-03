#!/bin/bash 
set -e

PROCESS=$1          
GPU_ID=$((PROCESS % 2))
NT=8
PINSTRIDE=2
OFFSET=$((PROCESS*NT*2))   ## Runs on half left nodes

MDP_BASE="/scratch/csarto/Repos/cardiolipin-variants-data/mdps_310"

EXTEND_TIME=100000

# gmx convert-tpr -s production_100.tpr -extend $EXTEND_TIME -o production_100.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm production_100 -cpi production_100.cpt

gmx convert-tpr -s production_100.tpr -extend $EXTEND_TIME -o production_100.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm production_100 -cpi production_100.cpt

gmx convert-tpr -s production_100.tpr -extend $EXTEND_TIME -o production_100.tpr
gmx mdrun -nt $NT -update gpu -bonded gpu -gpu_id $GPU_ID -pin on -pinoffset $OFFSET -v -pinstride $PINSTRIDE -nstlist 100 -deffnm production_100 -cpi production_100.cpt
