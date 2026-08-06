#!/bin/bash
#SBATCH --job-name=tcl1
#SBATCH --output=tcl1-%j.out
#SBATCH --error=tcl1-%j.err
#SBATCH --partition=shard
#SBATCH --gres=shard:1
#SBATCH --nodelist=manta
#SBATCH --cpus-per-task=4
#SBATCH --time=7-00:00:00


systems='/scratch/local/ttorres/cardiolipin-variants-data/systems'
md='/scratch/local/ttorres/cardiolipin-variants-data/mdps_310'

set -ex
module purge
module load gromacs/2025.2-cuda-13


gmx grompp -f ${md}/step3.8_production.mdp -c ${systems}/TCL1-eq6.gro -t ${systems}/TCL1-eq6.cpt -p ${systems}/TLC1.top -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-production1.tpr
gmx mdrun -deffnm ${systems}/TCL1-production1 -v