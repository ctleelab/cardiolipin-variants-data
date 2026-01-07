#!/bin/bash

export GMX_MAXBACKUP=-1

# Systems to analyze
systems=() 
for i in {1..15}; do 
    systems+=("$i" "${i}_small") 
done

# Equilibration steps
steps=(3 4 5 6 7)

for sys in "${systems[@]}"; do
  base="/scratch/csarto/kai_CLv/systems_308/${sys}"

  # Create analysis directory if it doesn't exist
  analysis_dir="/scratch/csarto/kai_CLv/analysis_308/${sys}"

  for step in "${steps[@]}"; do
    edr="${base}/equilibration${step}.edr"

    if [[ -f "$edr" ]]; then
      echo "Processing $edr"

      echo "Temperature" | gmx energy -f "$edr" -o "${analysis_dir}/temperature${step}.xvg"
      echo "Pressure"    | gmx energy -f "$edr" -o "${analysis_dir}/pressure${step}.xvg"
      echo "Density"     | gmx energy -f "$edr" -o "${analysis_dir}/density${step}.xvg"
    else
      echo "Warning: $edr not found, skipping."
    fi
  done
done
