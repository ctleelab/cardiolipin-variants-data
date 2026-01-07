#!/bin/bash

### Set GROMACS environment variable to avoid backup files
export GMX_MAXBACKUP=-1

###  Systems to process
systems=() 
for i in {1..15}; do 
    systems+=("$i" "${i}_small") 
done

### Equilibration steps
steps=(2 3 4 5 6 7)

### Loop over each system and process energy files
for sys in "${systems[@]}"; do

  ### Define base directory for the system
  base="/scratch/csarto/kai_CLv/systems_Tbody/${sys}"

  ### Create analysis directory if it doesn't exist
  analysis_dir="/scratch/csarto/kai_CLv/analysis/${sys}"
  mkdir -p "$analysis_dir"

  # # --- Minimization ---
  # edr_min="${base}/minimization1.edr"
  # if [[ -f "$edr_min" ]]; then
  #   echo "Processing $edr_min"
  #   echo "Potential" | gmx energy -f "$edr_min" -o "${analysis_dir}/potential_minimization1.xvg"
  # else
  #   echo "Warning: $edr_min not found for $sys, skipping."
  # fi

  # --- Equilibration steps ---
  for step in "${steps[@]}"; do
    edr="${base}/equilibration${step}.edr"
    if [[ -f "$edr" ]]; then
      echo "Processing $edr"
      echo "Potential" | gmx energy -f "$edr" -o "${analysis_dir}/potential_eq${step}.xvg"
    else
      echo "Warning: $edr not found for $sys, skipping."
    fi
  done

  # # --- Production ---
  # edr_prod="${base}/production.edr"
  # if [[ -f "$edr_prod" ]]; then
  #   echo "Processing $edr_prod"
  #   echo "Potential" | gmx energy -f "$edr_prod" -o "${analysis_dir}/potential_production.xvg"
  # else
  #   echo "Warning: $edr_prod not found for $sys, skipping."
  # fi

done
