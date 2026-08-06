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

# For Eq 1 

gmx grompp -f ${eq}/step2.2_equilibration.mdp -c ${systems}/TCL1-min2.gro -r ${systems}/TCL1-min2.gro -p ${systems}/TLC1.top -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-eq1.tpr
gmx mdrun -deffnm ${systems}/TCL1-eq1 -v 

gmx grompp -f ${eq}/step2.2_equilibration.mdp -c ${systems}/TCL2-min2.gro -r ${systems}/TCL2-min2.gro -p ${systems}/TLC2.top -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-eq1.tpr
gmx mdrun -deffnm ${systems}/TCL2-eq1 -v 

gmx grompp -f ${eq}/step2.2_equilibration.mdp -c ${systems}/TLCL-min2.gro -r ${systems}/TLCL-min2.gro -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-eq1.tpr
gmx mdrun -deffnm ${systems}/TLCL-eq1 -v 


# For Eq 2 
gmx grompp -f ${eq}/step2.3_equilibration.mdp -c ${systems}/TCL1-eq1.gro -r ${systems}/TCL1-eq1.gro -t ${systems}/TCL1-eq1.cpt -p ${systems}/TLC1.top  -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-eq2.tpr
gmx mdrun -deffnm ${systems}/TCL1-eq2 -v 

gmx grompp -f ${eq}/step2.3_equilibration.mdp -c ${systems}/TCL2-eq1.gro -r ${systems}/TCL2-eq1.gro -t ${systems}/TCL2-eq1.cpt -p ${systems}/TLC2.top  -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-eq2.tpr
gmx mdrun -deffnm ${systems}/TCL2-eq2 -v 

gmx grompp -f ${eq}/step2.3_equilibration.mdp -c ${systems}/TLCL-eq1.gro -r ${systems}/TLCL-eq1.gro -t ${systems}/TLCL-eq1.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-eq2.tpr
gmx mdrun -deffnm ${systems}/TLCL-eq2 -v 

# For Eq 3 
gmx grompp -f ${eq}/step2.4_equilibration.mdp -c ${systems}/TCL1-eq2.gro -r ${systems}/TCL1-eq2.gro -t ${systems}/TCL1-eq2.cpt -p ${systems}/TLC1.top -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-eq3.tpr
gmx mdrun -deffnm ${systems}/TCL1-eq3 -v 

gmx grompp -f ${eq}/step2.4_equilibration.mdp -c ${systems}/TCL2-eq2.gro -r ${systems}/TCL2-eq2.gro -t ${systems}/TCL2-eq2.cpt -p ${systems}/TLC2.top -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-eq3.tpr
gmx mdrun -deffnm ${systems}/TCL2-eq3 -v 

gmx grompp -f ${eq}/step2.4_equilibration.mdp -c ${systems}/TLCL-eq2.gro -r ${systems}/TLCL-eq2.gro -t ${systems}/TLCL-eq2.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-eq3.tpr
gmx mdrun -deffnm ${systems}/TLCL-eq3 -v 

# For Eq 4 
gmx grompp -f ${eq}/step2.5_equilibration.mdp -c ${systems}/TCL1-eq3.gro -r ${systems}/TCL1-eq3.gro -t ${systems}/TCL1-eq3.cpt -p ${systems}/TLC1.top -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-eq4.tpr
gmx mdrun -deffnm ${systems}/TCL1-eq4 -v 

gmx grompp -f ${eq}/step2.5_equilibration.mdp -c ${systems}/TCL2-eq3.gro -r ${systems}/TCL2-eq3.gro -t ${systems}/TCL2-eq3.cpt -p ${systems}/TLC2.top -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-eq4.tpr
gmx mdrun -deffnm ${systems}/TCL2-eq4 -v 

gmx grompp -f ${eq}/step2.5_equilibration.mdp -c ${systems}/TLCL-eq3.gro -r ${systems}/TLCL-eq3.gro -t ${systems}/TLCL-eq3.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-eq4.tpr
gmx mdrun -deffnm ${systems}/TLCL-eq4 -v 
 
# For Eq 5 
gmx grompp -f ${eq}/step2.6_equilibration.mdp -c ${systems}/TCL1-eq4.gro -r ${systems}/TCL1-eq4.gro -t ${systems}/TCL1-eq4.cpt -p ${systems}/TLC1.top -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-eq5.tpr
gmx mdrun -deffnm ${systems}/TCL1-eq5 -v 

gmx grompp -f ${eq}/step2.6_equilibration.mdp -c ${systems}/TCL2-eq4.gro -r ${systems}/TCL2-eq4.gro -t ${systems}/TCL2-eq4.cpt -p ${systems}/TLC2.top -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-eq5.tpr
gmx mdrun -deffnm ${systems}/TCL2-eq5 -v 

gmx grompp -f ${eq}/step2.6_equilibration.mdp -c ${systems}/TLCL-eq4.gro -r ${systems}/TLCL-eq4.gro -t ${systems}/TLCL-eq4.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-eq5.tpr
gmx mdrun -deffnm ${systems}/TLCL-eq5 -v 

# For Eq 6 
gmx grompp -f ${eq}/step2.7_equilibration.mdp -c ${systems}/TCL1-eq5.gro -r ${systems}/TCL1-eq5.gro -t ${systems}/TCL1-eq5.cpt -p ${systems}/TLC1.top -n ${systems}/index-TCL1.ndx -o ${systems}/TCL1-eq6.tpr
gmx mdrun -deffnm ${systems}/TCL1-eq6 -v 

gmx grompp -f ${eq}/step2.7_equilibration.mdp -c ${systems}/TCL2-eq5.gro -r ${systems}/TCL2-eq5.gro -t ${systems}/TCL2-eq5.cpt -p ${systems}/TLC2.top -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-eq6.tpr
gmx mdrun -deffnm ${systems}/TCL2-eq6 -v 

gmx grompp -f ${eq}/step2.7_equilibration.mdp -c ${systems}/TLCL-eq5.gro -r ${systems}/TLCL-eq5.gro -t ${systems}/TLCL-eq5.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-eq6.tpr
gmx mdrun -deffnm ${systems}/TLCL-eq6 -v 


