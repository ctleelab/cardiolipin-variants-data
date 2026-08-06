import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ============================================================
# PATHS
# ============================================================
analysis_base = Path("/scratch/local/montsecampa/cardiolipin-variants-data/.pixi/analysis-ENLACE")
csv_path = analysis_base / "apl_all_combined.csv"

# ============================================================
# Leer datos
# ============================================================
df = pd.read_csv(csv_path)
print("Data loaded:")
print(df)

# Keep all systems in correct order
df = (
    df.set_index("System")
      .loc[["CL01", "TOCL", "MLCL", "POCL", "MLC1", "TLCL", "TCL1", "TCL2"]]
      .reset_index()
)

# ============================================================
# Nombres de los lípidos
# ============================================================
lipid_names = {
    "CL01": "CL01\nCardiolipin variant 01\nCL(18:1)$_4$",
    "TOCL": "TOCL\nTetraoleoyl cardiolipin\nCL(18:1)$_4$",
    "MLCL": "MLCL\nMonolysocardiolipin\nMLCL(18:1)$_3$",
    "POCL": "POCL\nPalmitoyl-oleoyl cardiolipin\nCL(16:0/18:1)$_2$",
    "MLC1": "MLC1\nMonosaturated monolysocardiolipin\nMLCL(16:0)(18:1)$_2$",
    "TLCL": "TLCL\nTetralinoleoyl cardiolipin\nCL(18:2)$_4$",
    "TCL1": "TCL1\nSN1 Tetralinoleoyl cardiolipin\nCL(18:1/18:2/18:1/18:1)",
    "TCL2": "TCL2\nSN2 Palmitoyl-oleoyl cardiolipin\n(18:2/18:1/18:1/18:1)"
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
    "#457B9D",   # TLCL
    "#2D6A4F",   # TCL1
    "#B55239",   # TCL2
]

# ============================================================
# Crear figura
# ============================================================
fig, ax = plt.subplots(figsize=(15, 6))

bars = ax.bar(
    df["Lipid"],
    df["Mean (Å²)"],
    yerr=df["Std (Å²)"],              # ← error bars
    color=colors,
    edgecolor="black",
    linewidth=0.8,
    width=0.62,
    zorder=3,
    capsize=5,
    error_kw={"elinewidth": 1.2, "ecolor": "black"}
)

# ============================================================
# Etiquetas encima de las barras
# ============================================================
ax.bar_label(
    bars,
    labels=[rf"{value:.1f}" for value in df["Mean (Å²)"]],
    padding=8,
    fontsize=9
)

# ============================================================
# Vertical separator between JCB and new systems
# ============================================================
ax.axvline(x=4.5, color="gray", linestyle="--", linewidth=1, alpha=0.6)

# ============================================================
# Group labels
# ============================================================
ax.annotate(
    "JCB 2026 simulations",
    xy=(2, -0.42),
    xycoords=("data", "axes fraction"),
    ha="center",
    fontsize=10,
    color="gray",
    style="italic"
)
ax.annotate(
    "New systems",
    xy=(6, -0.42),
    xycoords=("data", "axes fraction"),
    ha="center",
    fontsize=10,
    color="gray",
    style="italic"
)

# ============================================================
# Formula in top left corner
# ============================================================
ax.text(
    0.02, 1.09,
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
    "Average Area per Lipid of Cardiolipin Variants",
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
output = analysis_base / "apl_all_combined.png"
fig.savefig(output, dpi=300, bbox_inches="tight")
print(f"\nSaved: {output}")