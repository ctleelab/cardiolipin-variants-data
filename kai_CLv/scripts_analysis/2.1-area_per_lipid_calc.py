"""Calculate area per lipid statistics for large and small membrane systems
and save them to a CSV file. Create an analysis directory if it doesn't exist."""

import MDAnalysis as mda
import MemAnalysis as ma
import numpy as np
import pandas as pd
import os

systems_large = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
systems_small = ["1_small", "2_small", "3_small", "4_small", "5_small", "6_small", "7_small", "8_small", "9_small", "10_small", "11_small", "12_small", "13_small", "14_small", "15_small"]

def compute_stats(system_id):
    sys = f"/scratch/csarto/kai_CLv/systems_Tbody/{system_id}"
    xtc = os.path.join(sys, "equilibration7.xtc")
    gro = os.path.join(sys, "equilibration7.gro")

    if not os.path.exists(xtc) or not os.path.exists(gro):
        print(f"Skipping {system_id}, missing files.")
        return None, None

    u = mda.Universe(gro, xtc)
    apl_values = ma.apl.area_per_lipid_per_frame(u)
    return np.mean(apl_values), np.std(apl_values)

rows = []
for sys_id in systems_large:
    mean, std = compute_stats(sys_id)
    if mean is not None:
        rows.append({"system": sys_id, "type": "large", "mean": mean, "std": std})

for sys_id in systems_small:
    mean, std = compute_stats(sys_id)
    if mean is not None:
        rows.append({"system": sys_id, "type": "small", "mean": mean, "std": std})

df = pd.DataFrame(rows)

output_dir = "/scratch/csarto/kai_CLv/analysis/"
os.makedirs(output_dir, exist_ok=True)
csv_path = os.path.join(output_dir, "apl_stats.csv")
df.to_csv(csv_path, index=False)
print(f"Saved stats to {csv_path}")
