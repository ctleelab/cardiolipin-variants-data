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

gmx grompp -f ${md}/step3.8_production.mdp -c ${systems}/TLCL-eq6.gro -t ${systems}/TLCL-eq6.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-production1.tpr
gmx mdrun -deffnm ${systems}/TLCL-production1 -v