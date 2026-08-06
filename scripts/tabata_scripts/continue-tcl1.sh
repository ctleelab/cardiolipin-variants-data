#!/bin/bash
#SBATCH --job-name=tcl1
#SBATCH --output=tcl1-%j.out
#SBATCH --error=tcl1-%j.err
#SBATCH --partition=shard
#SBATCH --gres=shard:1
#SBATCH --nodelist=manta
#SBATCH --cpus-per-task=4
#SBATCH --time=7-00:00:00


systems='/scratch/local/ttorres/cardiolipin-variants-data/systems'
md='/scratch/local/ttorres/cardiolipin-variants-data/mdps_310'

set -ex
module purge
module load gromacs/2025.2-cuda-13

# extend production5 (1us)
EXTEND_TIME=1000000

gmx convert-tpr \
  -s ${systems}/TCL1-production1.tpr \
  -extend $EXTEND_TIME \
  -o ${systems}/TCL1-production1.tpr

gmx mdrun -deffnm ${systems}/TCL1-production1 -cpi ${systems}/TCL1-production1.cpt


# gmx grompp -f ${md}/step3.8_production.mdp -c ${systems}/TCL2-eq6.gro -t ${systems}/TCL2-eq6.cpt -p ${systems}/TLC2.top -n ${systems}/index-TCL2.ndx -o ${systems}/TCL2-production1.tpr
# gmx mdrun -deffnm ${systems}/TCL2-production1 -v

# gmx grompp -f ${md}/step3.8_production.mdp -c ${systems}/TLCL-eq6.gro -t ${systems}/TLCL-eq6.cpt -p ${systems}/TLCL.top -n ${systems}/index-TLCL.ndx -o ${systems}/TLCL-production1.tpr
# gmx mdrun -deffnm ${systems}/TLCL-production1 -v