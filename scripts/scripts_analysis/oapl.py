import MDAnalysis as mda
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ============================================================
# PATHS
# ============================================================
sim_base    = Path("/home/casakurai/data/CDL-force-field-validation/systems/JCB_2026_simulations")
output_base = Path("/scratch/local/montsecampa/cardiolipin-variants-data/.pixi/analysis-ENLACE")

# ============================================================
# Simulation map — folder number → lipid name
# ============================================================
sim_map = {
    5:  "CL01",
    7:  "TOCL",
    8:  "MLCL",
    9:  "POCL",
    10: "MLC1"
}

# Number of lipids per leaflet for each system
lipids_per_leaflet = {
    5:  2704,
    7:  2704,
    8:  2704,
    9:  2704,
    10: 2704
}

# ============================================================
# Calculate APL for each simulation
# ============================================================
rows = []

for sim_num, lipid_name in sim_map.items():
    sim_dir = sim_base / str(sim_num)
    print(f"\nProcessing sim {sim_num} ({lipid_name})...")
    print(f"  Folder: {sim_dir}")

    # Find structure and trajectory files
    gro_candidates = [
        sim_dir / "production.gro",
        sim_dir / f"{lipid_name}_prod1.gro",
        sim_dir / "md.gro",
    ]
    xtc_candidates = [
        sim_dir / "production.xtc",
        sim_dir / f"{lipid_name}_prod1.xtc",
        sim_dir / "md.xtc",
    ]

    gro_file = next((f for f in gro_candidates if f.exists()), None)
    xtc_file = next((f for f in xtc_candidates if f.exists()), None)

    if gro_file is None or xtc_file is None:
        print(f"  ⚠️  Files not found in {sim_dir}")
        print(f"  Available files:")
        for f in sim_dir.iterdir():
            print(f"    {f.name}")
        continue

    print(f"  GRO: {gro_file}")
    print(f"  XTC: {xtc_file}")

    # Load universe
    u = mda.Universe(str(gro_file), str(xtc_file))
    print(f"  Atoms:  {len(u.atoms)}")
    print(f"  Frames: {len(u.trajectory)}")

    # Calculate APL for each frame
    n_leaflet  = lipids_per_leaflet[sim_num]
    apl_values = []

    for ts in u.trajectory:
        Lx   = ts.dimensions[0]     # box X in Angstroms
        Ly   = ts.dimensions[1]     # box Y in Angstroms
        area = Lx * Ly              # total area in Å²
        apl  = area / n_leaflet     # area per lipid in Å²
        apl_values.append(apl)

    apl_array = np.array(apl_values)
    mean_apl  = np.mean(apl_array)
    std_apl   = np.std(apl_array)

    print(f"  Mean APL = {mean_apl:.2f} Å²")
    print(f"  Std  APL = {std_apl:.4f} Å²")

    rows.append({
        "System":    lipid_name,
        "Sim":       sim_num,
        "Mean (Å²)": mean_apl,
        "Std (Å²)":  std_apl
    })

# ============================================================
# Build dataframe
# ============================================================
df = pd.DataFrame(rows)
print("\nFinal APL data:")
print(df)

# ============================================================
# Save CSV
# ============================================================
csv_output = output_base / "APL_JCB_simulations.csv"
df.to_csv(csv_output, index=False)
print(f"\nCSV saved: {csv_output}")

# ============================================================
# Nombres de los lípidos
# ============================================================
lipid_names = {
    "CL01": "CL01\nCardiolipin variant 01\nCL(18:1)$_4$",
    "TOCL": "TOCL\nTetraoleoyl cardiolipin\nCL(18:1)$_4$",
    "MLCL": "MLCL\nMonolysocardiolipin\nMLCL(18:1)$_3$",
    "POCL": "POCL\nPalmitoyl-oleoyl cardiolipin\nCL(16:0/18:1)$_2$",
    "MLC1": "MLC1\nMonosaturated monolysocardiolipin\nMLCL(16:0)(18:1)$_2$"
}

df["Lipid"] = df["System"].map(lipid_names)

# ============================================================
# Estilo tipo publicación científica
# ============================================================
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 11,
    "axes.labelsize": 13,
    "xtick.labelsize": 9,
    "ytick.labelsize": 11,
    "axes.linewidth": 1.0,
    "pdf.fonttype": 42,
    "ps.fonttype": 42
})

colors = [
    "#264653",   # CL01
    "#2A9D8F",   # TOCL
    "#E09F3E",   # MLCL
    "#9B72AA",   # POCL
    "#E63946",   # MLC1
]

# ============================================================
# Crear figura
# ============================================================
fig, ax = plt.subplots(figsize=(11, 6))

bars = ax.bar(
    df["Lipid"],
    df["Mean (Å²)"],
    yerr=df["Std (Å²)"],              # ← ERROR BARS ✅
    color=colors,
    edgecolor="black",
    linewidth=0.8,
    width=0.62,
    zorder=3,
    capsize=5,                         # ← caps on error bars ✅
    error_kw={"elinewidth": 1.2, "ecolor": "black"}  # ← error bar style ✅
)

# ============================================================
# Etiquetas encima de las barras
# ============================================================
ax.bar_label(
    bars,
    labels=[rf"{value:.1f}" for value in df["Mean (Å²)"]],
    padding=8,
    fontsize=10
)

# ============================================================
# Formula in top left corner
# ============================================================
ax.text(
    0.02, 0.95,
    r"$APL = \dfrac{L_x \cdot L_y}{N_l / 2}$",
    transform=ax.transAxes,
    fontsize=13,
    ha="left",
    va="top",
    bbox=dict(
        boxstyle="round,pad=0.4",
        facecolor="white",
        edgecolor="lightgray",
        alpha=0.8
    )
)

# ============================================================
# Formato
# ============================================================
ax.set_ylabel(r"Area per lipid (Å$^2$)")
ax.set_xlabel("Cardiolipin species")
ax.set_title(
    "Average Area per Lipid — JCB 2026 Simulations",
    fontweight="bold",
    pad=15
)
ax.grid(axis="y", linestyle="--", alpha=0.5, zorder=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.tight_layout()

# ============================================================
# Guardar figura
# ============================================================
output = output_base / "apl_JCB_simulations.png"
fig.savefig(output, dpi=300, bbox_inches="tight")
print(f"\nPlot saved: {output}")