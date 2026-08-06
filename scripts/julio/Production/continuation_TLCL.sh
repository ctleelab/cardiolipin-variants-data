#!/bin/bash
#SBATCH --job-name=production-TLCL
#SBATCH --output=TLCL-%j.out
#SBATCH --error=TLCL-%j.err
#SBATCH --partition=shard
#SBATCH --gres=shard:1
#SBATCH --nodelist=surubi
#SBATCH --cpus-per-task=4
#SBATCH --time=7-00:00:00

set -e
module purge
module load gromacs/2025.2-cuda-13

systems='/scratch/mola/julio/cardiolipin-variants-data/systems'
mdps='/scratch/mola/julio/cardiolipin-variants-data/mdps_310'

# extend prodution5 (lus)
 EXTEND_TIME=1000000

 gmx convert-tpr\
    -s ${systems}/TLCL_prod.tpr\
    -extend $EXTEND_TIME \
    -O ${SYSTEMS}/TLCL_prod.tpr
gmx mdrun -deffnm ${systems}/TLCL_prod.tpr -cpi ${systems}/TLCL_prod.cpt



