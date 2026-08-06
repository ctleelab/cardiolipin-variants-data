import pandas as pd
from pathlib import Path

# ============================================================
# PATHS
# ============================================================
analysis_base = Path("/scratch/local/montsecampa/cardiolipin-variants-data/.pixi/analysis-ENLACE")

csv1 = analysis_base / "apl_cardiolipin_variants.csv"   # TLCL, TCL1, TCL2
csv2 = analysis_base / "APL_JCB_simulations.csv"        # CL01, TOCL, MLCL, POCL, MLC1

# ============================================================
# Read both files
# ============================================================
df1 = pd.read_csv(csv1)
df2 = pd.read_csv(csv2)

print("File 1 — apl_cardiolipin_variants.csv:")
print(df1)
print(f"Columns: {df1.columns.tolist()}")

print("\nFile 2 — APL_JCB_simulations.csv:")
print(df2)
print(f"Columns: {df2.columns.tolist()}")

# ============================================================
# Standardize columns — keep only System, Mean (Å²), Std (Å²)
# ============================================================

# Drop Sim column from df2 if it exists
if "Sim" in df2.columns:
    df2 = df2.drop(columns=["Sim"])

# Make sure both have the same columns
df1 = df1[["System", "Mean (Å²)", "Std (Å²)"]]
df2 = df2[["System", "Mean (Å²)", "Std (Å²)"]]

# ============================================================
# Combine — JCB first, then new systems
# Order: CL01, TOCL, MLCL, POCL, MLC1, TLCL, TCL1, TCL2
# ============================================================
combined = pd.concat([df2, df1], ignore_index=True)

print("\nCombined result:")
print(combined)

# ============================================================
# Save combined file
# ============================================================
output = analysis_base / "apl_all_combined.csv"
combined.to_csv(output, index=False)
print(f"\nSaved: {output}")