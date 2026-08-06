#!/bin/bash
#SBATCH --job-name=equilibration-TLCL
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
#SBATCH --nodelist=surubi
#SBATCH --cpus-per-task=12
#SBATCH --time=24:00:00

#equilibration step:the main file step2.2_equilibration.mdp
set -ex
module purge
module load gromacs/2025.2-cuda-13

systems='/scratch/mola/julio/cardiolipin-variants-data/systems'
mdps='/scratch/mola/julio/cardiolipin-variants-data/mdps_310'


# step2.4
gmx grompp -f ${mdps}/step2.4_equilibration.mdp -t ${systems}/TCL1_2equilibration.cpt -c ${systems}/TCL1_2equilibration.gro -r ${systems}/TCL1_2equilibration.gro -p ${systems}/TCL1-100.top -n ${systems}/TCL1_index.ndx -o ${systems}/TCL1_3equilibration.tpr
gmx mdrun -deffnm ${systems}/TCL1_3equilibration -v



gmx grompp -f ${mdps}/step2.4_equilibration.mdp -t ${systems}/TLCL_2equilibration.cpt -c ${systems}/TLCL_2equilibration.gro -r ${systems}/TLCL_2equilibration.gro -p ${systems}/TLCL-100.top -n ${systems}/TLCL_index.ndx -o ${systems}/TLCL_3equilibration.tpr
gmx mdrun -deffnm ${systems}/TLCL_3equilibration -v

# step2.5
gmx grompp -f ${mdps}/step2.5_equilibration.mdp -t ${systems}/TCL1_3equilibration.cpt -c ${systems}/TCL1_3equilibration.gro -r ${systems}/TCL1_3equilibration.gro -p ${systems}/TCL1-100.top -n ${systems}/TCL1_index.ndx -o ${systems}/TCL1_4equilibration.tpr
gmx mdrun -deffnm ${systems}/TCL1_4equilibration -v



# step2.6
gmx grompp -f ${mdps}/step2.6_equilibration.mdp -t ${systems}/TCL1_4equilibration.cpt -c ${systems}/TCL1_4equilibration.gro -r ${systems}/TCL1_4equilibration.gro -p ${systems}/TCL1-100.top -n ${systems}/TCL1_index.ndx -o ${systems}/TCL1_5equilibration.tpr
gmx mdrun -deffnm ${systems}/TCL1_5equilibration -v



# step2.7
gmx grompp -f ${mdps}/step2.7_equilibration.mdp -t ${systems}/TCL1_5equilibration.cpt -c ${systems}/TCL1_5equilibration.gro -r ${systems}/TCL1_5equilibration.gro -p ${systems}/TCL1-100.top -n ${systems}/TCL1_index.ndx -o ${systems}/TCL1_6equilibration.tpr
gmx mdrun -deffnm ${systems}/TCL1_6equilibration -v


 