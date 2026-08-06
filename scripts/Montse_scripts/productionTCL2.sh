#!/bin/bash
#SBATCH --job-name=tcl2
#SBATCH --output=tcl2-%j.out
#SBATCH --error=tcl2-%j.err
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

# TCL2
gmx grompp -f ${MDPDIR}/step3.8_production.mdp -c TCL2_eq6.gro -t TCL2_eq6.cpt -p TCL2.top -n TCL2index.ndx -o TCL2_prod1.tpr
gmx mdrun -deffnm TCL2_prod1 -v 
