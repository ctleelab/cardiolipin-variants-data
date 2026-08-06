#!/bin/bash
#SBATCH --job-name=production
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
#SBATCH --nodelist=manta
#SBATCH --cpus-per-task=8
#SBATCH --time=24:00:00

set -ex

module purge
module load gromacs/2025.2-cuda-13

MDPDIR="/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/mdps_310"

# Production step 3.8

# TCL1
gmx grompp -f ${MDPDIR}/step3.8_production.mdp -c TCL1_eq6.gro -t TCL1_eq6.cpt -p TCL1.top -n TCL1index.ndx -o TCL1_prod1.tpr
gmx mdrun -deffnm TCL1_prod1 -v 

# TCL2
gmx grompp -f ${MDPDIR}/step3.8_production.mdp -c TCL2_eq6.gro -t TCL2_eq6.cpt -p TCL2.top -n TCL2index.ndx -o TCL2_prod1.tpr
gmx mdrun -deffnm TCL2_prod1 -v 

# TLCL
gmx grompp -f ${MDPDIR}/step3.8_production.mdp -c TLCL_eq6.gro -t TLCL_eq6.cpt -p TLCL.top -n TLCLindex.ndx -o TLCL_prod1.tpr
gmx mdrun -deffnm TLCL_prod1 -v 


# Production 3.9

# TCL1
gmx grompp -f ${MDPDIR}/step3.9_production.mdp -c TCL1_prod1.gro -t TCL1_prod1.cpt -p TCL1.top -n TCL1index.ndx -o TCL1_prod2.tpr
gmx mdrun -deffnm TCL1_prod2 -v 

# TCL2
gmx grompp -f ${MDPDIR}/step3.9_production.mdp -c TCL2_prod1.gro -t TCL2_prod1.cpt -p TCL2.top -n TCL2index.ndx -o TCL2_prod2.tpr
gmx mdrun -deffnm TCL2_prod2 -v

# TLCL
gmx grompp -f ${MDPDIR}/step3.9_production.mdp -c TLCL_prod1.gro -t TLCL_prod1.cpt -p TLCL.top -n TLCLindex.ndx -o TLCL_prod2.tpr
gmx mdrun -deffnm TLCL_prod2 -v