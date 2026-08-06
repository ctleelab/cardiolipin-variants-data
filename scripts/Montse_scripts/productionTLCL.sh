#!/bin/bash
#SBATCH --job-name=tlcl
#SBATCH --output=tlcl-%j.out
#SBATCH --error=tlcl-%j.err
#SBATCH --partition=shard
#SBATCH --gres=shard:1
#SBATCH --nodelist=manta
#SBATCH --cpus-per-task=4
#SBATCH --time=7-00:00:00

set -ex

module purge
module load gromacs/2025.2-cuda-13

MDPDIR="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310"

# TLCL
gmx grompp -f ${MDPDIR}/step3.8_production.mdp -c TLCL_eq6.gro -t TLCL_eq6.cpt -p TLCL.top -n TLCLindex.ndx -o TLCL_prod1.tpr
gmx mdrun -deffnm TLCL_prod1 -v 

