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


#eq1
gmx grompp -f ${MDPDIR}/step2.2_equilibration.mdp -c TCL1min2.gro -r TCL1min2.gro -p TCL1.top -n TCL1index.ndx -o TCL1_eq1.tpr
gmx mdrun -deffnm TCL1_eq1 -v
gmx grompp -f ${MDPDIR}/step2.2_equilibration.mdp -c TCL2min2.gro -r TCL2min2.gro -p TCL2.top -n TCL2index.ndx -o TCL2_eq1.tpr
gmx mdrun -deffnm TCL2_eq1 -v
gmx grompp -f ${MDPDIR}/step2.2_equilibration.mdp -c TLCLmin2.gro -r TLCLmin2.gro -p TLCL.top -n TLCLindex.ndx -o TLCL_eq1.tpr
gmx mdrun -deffnm TLCL_eq1 -v

# #eq2
# gmx grompp -f ${MDPDIR}/step2.3_equilibration.mdp -c TCL1_eq1.gro -r TCL1_eq1.gro -p TCL1.top -t TCL1_eq1.cpt -n TCL1index.ndx -o TCL1_eq2.tpr
# gmx mdrun -deffnm TCL1_eq2 -v
# gmx grompp -f ${MDPDIR}/step2.3_equilibration.mdp -c TCL2_eq1.gro -r TCL2_eq1.gro -p TCL2.top -t TCL2_eq1.cpt -n TCL2index.ndx -o TCL2_eq2.tpr
# gmx mdrun -deffnm TCL2_eq2 -v
# gmx grompp -f ${MDPDIR}/step2.3_equilibration.mdp -c TLCL_eq1.gro -r TLCL_eq1.gro -p TLCL.top -t TLCL_eq1.cpt -n TLCLindex.ndx -o TLCL_eq2.tpr
# gmx mdrun -deffnm TLCL_eq2 -v

# #eq3
# gmx grompp -f ${MDPDIR}/step2.4_equilibration.mdp -c TCL1_eq2.gro -r TCL1_eq2.gro -p TCL1.top -t TCL1_eq2.cpt -n TCL1index.ndx -o TCL1_eq3.tpr
# gmx mdrun -deffnm TCL1_eq3 -v
# gmx grompp -f ${MDPDIR}/step2.4_equilibration.mdp -c TCL2_eq2.gro -r TCL2_eq2.gro -p TCL2.top -t TCL2_eq2.cpt -n TCL2index.ndx -o TCL2_eq3.tpr
# gmx mdrun -deffnm TCL2_eq3 -v
# gmx grompp -f ${MDPDIR}/step2.4_equilibration.mdp -c TLCL_eq2.gro -r TLCL_eq2.gro -p TLCL.top -t TLCL_eq2.cpt -n TLCLindex.ndx -o TLCL_eq3.tpr
# gmx mdrun -deffnm TLCL_eq3 -v

# #eq4
# gmx grompp -f ${MDPDIR}/step2.5_equilibration.mdp -c TCL1_eq3.gro -r TCL1_eq3.gro -p TCL1.top -t TCL1_eq3.cpt -n TCL1index.ndx -o TCL1_eq4.tpr
# gmx mdrun -deffnm TCL1_eq4 -v
# gmx grompp -f ${MDPDIR}/step2.5_equilibration.mdp -c TCL2_eq3.gro -r TCL2_eq3.gro -p TCL2.top -t TCL2_eq3.cpt -n TCL2index.ndx -o TCL2_eq4.tpr
# gmx mdrun -deffnm TCL2_eq4 -v
# gmx grompp -f ${MDPDIR}/step2.5_equilibration.mdp -c TLCL_eq3.gro -r TLCL_eq3.gro -p TLCL.top -t TLCL_eq3.cpt -n TLCLindex.ndx -o TLCL_eq4.tpr
# gmx mdrun -deffnm TLCL_eq4 -v

# #eq 5
# gmx grompp -f ${MDPDIR}/step2.6_equilibration.mdp -c TCL1_eq4.gro -r TCL1_eq4.gro -p TCL1.top -t TCL1_eq4.cpt -n TCL1index.ndx -o TCL1_eq5.tpr
# gmx mdrun -deffnm TCL1_eq5 -v
# gmx grompp -f ${MDPDIR}/step2.6_equilibration.mdp -c TCL2_eq4.gro -r TCL2_eq4.gro -p TCL2.top -t TCL2_eq4.cpt -n TCL2index.ndx -o TCL2_eq5.tpr
# gmx mdrun -deffnm TCL2_eq5 -v
# gmx grompp -f ${MDPDIR}/step2.6_equilibration.mdp -c TLCL_eq4.gro -r TLCL_eq4.gro -p TLCL.top -t TLCL_eq4.cpt -n TLCLindex.ndx -o TLCL_eq5.tpr
# gmx mdrun -deffnm TLCL_eq5 -v

# #eq 6
# gmx grompp -f ${MDPDIR}/step2.7_equilibration.mdp -c TCL1_eq5.gro -r TCL1_eq5.gro -p TCL1.top -t TCL1_eq5.cpt -n TCL1index.ndx -o TCL1_eq6.tpr
# gmx mdrun -deffnm TCL1_eq6 -v
# gmx grompp -f ${MDPDIR}/step2.7_equilibration.mdp -c TCL2_eq5.gro -r TCL2_eq5.gro -p TCL2.top -t TCL2_eq5.cpt -n TCL2index.ndx -o TCL2_eq6.tpr
# gmx mdrun -deffnm TCL2_eq6 -v
# gmx grompp -f ${MDPDIR}/step2.7_equilibration.mdp -c TLCL_eq5.gro -r TLCL_eq5.gro -p TLCL.top -t TLCL_eq5.cpt -n TLCLindex.ndx -o TLCL_eq6.tpr
# gmx mdrun -deffnm TLCL_eq6 -v