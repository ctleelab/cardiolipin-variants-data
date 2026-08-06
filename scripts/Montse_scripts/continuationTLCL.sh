#!/bin/bash
#SBATCH --job-name=tlcl
#SBATCH --output=tlcl-%j.out
#SBATCH --error=tlcl-%j.err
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

gmx convert-tpr \
  -s TLCL_prod1.tpr \
  -extend $EXTEND_TIME \
  -o TLCL_prod1.tpr \
 
gmx mdrun -deffnm TLCL_prod1 -cpi TLCL_prod1.cpt