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

gmx grompp -f ${mdps}/step3.8_production.mdp -c ${systems}/TLCL_6equilibration.gro -t ${systems}/TLCL_6equilibration.cpt -p ${systems}/TLCL-100.top -n ${systems}/TLCL_index.ndx  -o ${systems}/TLCL_prod.tpr
gmx mdrun -s ${systems}/TLCL_prod.tpr -v -c ${systems}/TLCL_pro.gro


