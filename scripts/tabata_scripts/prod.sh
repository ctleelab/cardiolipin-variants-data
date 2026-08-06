#!/bin/bash
#SBATCH --job-name=equilibration
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
#SBATCH --nodelist=manta
#SBATCH --cpus-per-task=8
#SBATCH --time=25-24:00:00


systems='/scratch/local/ttorres/cardiolipin-variants-data/systems'
md='/scratch/local/ttorres/cardiolipin-variants-data/mdps_310'

set -ex
module purge
module load gromacs/2025.2-cuda-13


# gmx grompp -f ${md}/step3.8_production.mdp -c ${systems}/TCL1-eq6.gro -t ${systems}/TCL1-eq6.cpt -p ${systems}/TLC1.top -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-production1.tpr
# gmx mdrun -deffnm ${systems}/TCL1-production1 -v

gmx grompp -f ${md}/step3.8_production.mdp -c ${systems}/TCL2-eq6.gro -t ${systems}/TCL2-eq6.cpt -p ${systems}/TLC2.top -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-production1.tpr
gmx mdrun -deffnm ${systems}/TCL2-production1 -v

gmx grompp -f ${md}/step3.8_production.mdp -c ${systems}/TLCL-eq6.gro -t ${systems}/TLCL-eq6.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-production1.tpr
gmx mdrun -deffnm ${systems}/TLCL-production1 -v

# gmx grompp -f ${md}/step3.9_production.mdp -c ${systems}/TCL1-production1.gro -t ${systems}/TCL1-production1.cpt -p ${systems}/TLC1.top -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-production2.tpr
# gmx mdrun -deffnm ${systems}/TCL1-production2 -v

# gmx grompp -f ${md}/step3.9_production.mdp -c ${systems}/TCL2-production1.gro -t ${systems}/TCL2-production1.cpt -p ${systems}/TLC2.top -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-production2.tpr
# gmx mdrun -deffnm ${systems}/TCL2-production2 -v

# gmx grompp -f ${md}/step3.9_production.mdp -c ${systems}/TLCL-production1.gro -t ${systems}/TLCL-production1.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-production2.tpr
# gmx mdrun -deffnm ${systems}/TLCL-production2 -v
