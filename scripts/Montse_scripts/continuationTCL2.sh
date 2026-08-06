#!/bin/bash
#SBATCH --job-name=tcl2
#SBATCH --output=tcl2-%j.out
#SBATCH --error=tcl2-%j.err
#SBATCH --partition=shard
#SBATCH --gres=shard:1
#SBATCH --nodelist=manta
#SBATCH --cpus-per-task=4
#SBATCH --time=7-00:00:00

MDPDIR="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310"
set -ex
module purge
module load gromacs/2025.2-cuda-13

# extend production5 (1us)
EXTEND_TIME=1000000

MDPDIR="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310"

gmx convert-tpr \
  -s TCL2_prod1.tpr \
  -extend $EXTEND_TIME \
  -o TCL2_prod1.tpr \
 
gmx mdrun -deffnm TCL2_prod1 -cpi TCL2_prod1.cpt