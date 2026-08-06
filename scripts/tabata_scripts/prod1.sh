#!/bin/bash
#SBATCH --job-name=equilibration
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
#SBATCH --nodelist=manta
#SBATCH --cpus-per-task=8
#SBATCH --time=168:00:00


systems='/scratch/local/ttorres/cardiolipin-variants-data/systems'
md='/scratch/local/ttorres/cardiolipin-variants-data/mdps_310'

# Cada extensión agrega 1 us
EXTEND_TIME=1000000

# El primer production run ya es 1 us.
# Se agregan 4 extensiones para obtener 5 us totales.
N_EXTENSIONS=4

set -ex
module purge
module load gromacs/2025.2-cuda-13


# ==========================================
# TCL1: producción inicial de 1 us
# ==========================================

gmx grompp \
    -f ${md}/step3.8_production.mdp \
    -c ${systems}/TCL1-eq6.gro \
    -t ${systems}/TCL1-eq6.cpt \
    -p ${systems}/TLC1.top \
    -n ${systems}/index-TCL1.ndx \
    -o ${systems}/TCL1-production1.tpr

gmx mdrun \
    -deffnm ${systems}/TCL1-production1 \
    -v


# TCL1: extensiones hasta llegar a 5 us

for extension in $(seq 1 ${N_EXTENSIONS})
do
    echo "Running TCL1 extension ${extension}"

    gmx convert-tpr \
        -s ${systems}/TCL1-production1.tpr \
        -extend ${EXTEND_TIME} \
        -o ${systems}/TCL1-production1-extended.tpr

    mv \
        ${systems}/TCL1-production1-extended.tpr \
        ${systems}/TCL1-production1.tpr

    gmx mdrun \
        -deffnm ${systems}/TCL1-production1 \
        -cpi ${systems}/TCL1-production1.cpt \
        -append \
        -v
done


# ==========================================
# TCL2: producción inicial de 1 us
# ==========================================

gmx grompp \
    -f ${md}/step3.8_production.mdp \
    -c ${systems}/TCL2-eq6.gro \
    -t ${systems}/TCL2-eq6.cpt \
    -p ${systems}/TLC2.top \
    -n ${systems}/index-TCL2.ndx \
    -o ${systems}/TCL2-production1.tpr

gmx mdrun \
    -deffnm ${systems}/TCL2-production1 \
    -v


# TCL2: extensiones hasta llegar a 5 us

for extension in $(seq 1 ${N_EXTENSIONS})
do
    echo "Running TCL2 extension ${extension}"

    gmx convert-tpr \
        -s ${systems}/TCL2-production1.tpr \
        -extend ${EXTEND_TIME} \
        -o ${systems}/TCL2-production1-extended.tpr

    mv \
        ${systems}/TCL2-production1-extended.tpr \
        ${systems}/TCL2-production1.tpr

    gmx mdrun \
        -deffnm ${systems}/TCL2-production1 \
        -cpi ${systems}/TCL2-production1.cpt \
        -append \
        -v
done


# ==========================================
# TLCL: producción inicial de 1 us
# ==========================================

gmx grompp \
    -f ${md}/step3.8_production.mdp \
    -c ${systems}/TLCL-eq6.gro \
    -t ${systems}/TLCL-eq6.cpt \
    -p ${systems}/TLCL.top \
    -n ${systems}/index-TLCL.ndx \
    -o ${systems}/TLCL-production1.tpr

gmx mdrun \
    -deffnm ${systems}/TLCL-production1 \
    -v


# TLCL: extensiones hasta llegar a 5 us

for extension in $(seq 1 ${N_EXTENSIONS})
do
    echo "Running TLCL extension ${extension}"

    gmx convert-tpr \
        -s ${systems}/TLCL-production1.tpr \
        -extend ${EXTEND_TIME} \
        -o ${systems}/TLCL-production1-extended.tpr

    mv \
        ${systems}/TLCL-production1-extended.tpr \
        ${systems}/TLCL-production1.tpr

    gmx mdrun \
        -deffnm ${systems}/TLCL-production1 \
        -cpi ${systems}/TLCL-production1.cpt \
        -append \
        -v
done