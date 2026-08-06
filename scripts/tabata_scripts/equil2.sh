#!/bin/bash
#SBATCH --job-name=equilibration
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
#SBATCH --nodelist=manta
#SBATCH --cpus-per-task=8
#SBATCH --time=24:00:00



eq='/scratch/local/ttorres/cardiolipin-variants-data/mdps_310'
systems='/scratch/local/ttorres/cardiolipin-variants-data/systems'

set -ex
module purge
module load gromacs/2025.2-cuda-13

# For Eq 2 
gmx grompp -f ${eq}/step2.3_equilibration.mdp -c ${systems}/TCL1-eq1.gro -r ${systems}/TCL1-eq1.gro -t ${systems}/TCL1-eq1.cpt -p ${systems}/TLC1.top  -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-eq2.tpr
gmx mdrun -deffnm ${systems}/TCL1-eq2 -v 

gmx grompp -f ${eq}/step2.3_equilibration.mdp -c ${systems}/TCL2-eq1.gro -r ${systems}/TCL2-eq1.gro -t ${systems}/TCL2-eq1.cpt -p ${systems}/TLC2.top  -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-eq2.tpr
gmx mdrun -deffnm ${systems}/TCL2-eq2 -v 

gmx grompp -f ${eq}/step2.3_equilibration.mdp -c ${systems}/TLCL-eq1.gro -r ${systems}/TLCL-eq1.gro -t ${systems}/TLCL-eq1.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-eq2.tpr
gmx mdrun -deffnm ${systems}/TLCL-eq2 -v 