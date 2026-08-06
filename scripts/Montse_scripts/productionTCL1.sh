#!/bin/bash
#SBATCH --job-name=tcl1
#SBATCH --output=tcl1-%j.out
#SBATCH --error=tcl1-%j.err
#SBATCH --partition=shard
#SBATCH --gres=shard:1
#SBATCH --nodelist=manta
#SBATCH --cpus-per-task=4
#SBATCH --time=7-00:00:00

set -ex

module purge
module load gromacs/2025.2-cuda-13

MDPDIR="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310"

# Production step 3.8

# TCL1
gmx grompp -f ${MDPDIR}/step3.8_production.mdp -c TCL1_eq6.gro -t TCL1_eq6.cpt -p TCL1.top -n TCL1index.ndx -o TCL1_prod1.tpr
gmx mdrun -deffnm TCL1_prod1 -v 