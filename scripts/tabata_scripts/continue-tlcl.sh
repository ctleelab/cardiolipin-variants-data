#!/bin/bash
#SBATCH --job-name=tlcl
#SBATCH --output=tlcl-%j.out
#SBATCH --error=tlcl-%j.err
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

# extend production5 (1us)
EXTEND_TIME=1000000

gmx convert-tpr \
  -s ${systems}/TLCL-production1.tpr \
  -extend $EXTEND_TIME \
  -o ${systems}/TLCL-production1.tpr
  
gmx mdrun -deffnm ${systems}/TLCL-production1 -cpi ${systems}/TLCL-production1.cpt
