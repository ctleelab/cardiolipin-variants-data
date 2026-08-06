#!/bin/bash
#SBATCH --job-name=production-TLCL
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
#SBATCH --nodelist=surubi
#SBATCH --cpus-per-task=4
#SBATCH --time=7-00:00:00

systems='/scratch/mola/julio/cardiolipin-variants-data/systems'
mdps='/scratch/mola/julio/cardiolipin-variants-data/mdps_310'

set -ex
module purge
module load gromacs/2025.2-cuda-13

gmx grompp -f ${mdps}/step3.8_production.mdp -c ${systems}/TCL1_6equilibration.gro -t ${systems}/TCL1_6equilibration.cpt -p ${systems}/TCL1-100.top -n ${systems}/TCL1_index.ndx  -o ${systems}/TCL1_prod.tpr
gmx mdrun -s ${systems}/TCL1_prod.tpr -v -c ${systems}/TCL1_pro.gro