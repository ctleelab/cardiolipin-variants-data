#!/bin/bash
#SBATCH --job-name=equilibration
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

#eq4
gmx grompp -f ${MDPDIR}/step2.5_equilibration.mdp -c TCL1_eq3.gro -r TCL1_eq3.gro -p TCL1.top -t TCL1_eq3.cpt -n TCL1index.ndx -o TCL1_eq4.tpr
gmx mdrun -deffnm TCL1_eq4 -v
gmx grompp -f ${MDPDIR}/step2.5_equilibration.mdp -c TCL2_eq3.gro -r TCL2_eq3.gro -p TCL2.top -t TCL2_eq3.cpt -n TCL2index.ndx -o TCL2_eq4.tpr
gmx mdrun -deffnm TCL2_eq4 -v
gmx grompp -f ${MDPDIR}/step2.5_equilibration.mdp -c TLCL_eq3.gro -r TLCL_eq3.gro -p TLCL.top -t TLCL_eq3.cpt -n TLCLindex.ndx -o TLCL_eq4.tpr
gmx mdrun -deffnm TLCL_eq4 -v

