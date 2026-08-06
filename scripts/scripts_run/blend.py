import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# ============================================================
# Output path
# ============================================================

output_dir = Path("/scratch/local/montsecampa/cardiolipin-variants-data/.pixi/analysis-ENLACE/apl")
output_dir.mkdir(parents=True, exist_ok=True)


# ============================================================
# Datos obtenidos de las gráficas del espectro de fluctuaciones
# ============================================================

lipid_names = ["CL01", "TOCL", "MLCL", "POCL", "MLC1", "TLCL", "TCL1", "TCL2"]

kc_values = np.array([
    18,      #CL01
    16,      #TOCL
    23.9,    #MLCL
    27.6,    #POCL
    25,      #MLC1
    9.3,    # TLCL
    12.8,  # TCL1
    13.2   # TCL2
])

kc_errors = np.array([
    0.3,    #CL01
    0.2,    #TOCL
    0.2,    #MLCL
    0.2,    #POCL
    0.2,    #MLC1
    0.1,   # TLCL
    0.1,   # TCL1
    0.2    # TCL2
])


# Colores que estabas utilizando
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
# Estilo tipo publicación científica (igual al de la gráfica de APL)
# ============================================================

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 11,
    "axes.labelsize": 13,
    "xtick.labelsize": 12,
    "ytick.labelsize": 11,
    "axes.linewidth": 1.0,
    "pdf.fonttype": 42,
    "ps.fonttype": 42
})


# ============================================================
# Crear gráfica
# ============================================================

fig, ax = plt.subplots(figsize=(15, 6), dpi=300)

x = np.arange(len(lipid_names))

bars = ax.bar(
    x,
    kc_values,
    yerr=kc_errors,
    width=0.62,
    color=colors,
    edgecolor="black",
    linewidth=0.8,
    capsize=5,
    zorder=3,
    error_kw={
        "elinewidth": 1.2,
        "ecolor": "black"
    }
)


# ============================================================
# Etiquetas encima de las barras
# ============================================================

for bar, value, error in zip(bars, kc_values, kc_errors):

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        value + error + 0.4,
        rf"${value:.1f}\pm{error:.1f}$",
        ha="center",
        va="bottom",
        fontsize=9
    )


# ============================================================
# Vertical separator between JCB 2026 and new systems
# ============================================================

ax.axvline(x=4.5, color="gray", linestyle="--", linewidth=1, alpha=0.6)


# ============================================================
# Group labels
# ============================================================

ax.annotate(
    "JCB 2026 simulations",
    xy=(2, -0.16),
    xycoords=("data", "axes fraction"),
    ha="center",
    fontsize=10,
    color="gray",
    style="italic"
)
ax.annotate(
    "New systems",
    xy=(6, -0.16),
    xycoords=("data", "axes fraction"),
    ha="center",
    fontsize=10,
    color="gray",
    style="italic"
)


# ============================================================
# Ejes
# ============================================================

ax.set_title(
    "Bending Rigidity of Cardiolipin Membranes",
    fontweight="bold",
    pad=15
)

ax.set_ylabel(r"$K_c\;(k_BT)$")
ax.set_xlabel("Cardiolipin species")

ax.set_xticks(x)
ax.set_xticklabels(lipid_names)

# Dynamic y-limit based on the tallest bar + its error bar, with headroom for labels
y_max = (kc_values + kc_errors).max()
ax.set_ylim(0, y_max * 1.15)
ax.yaxis.set_major_locator(plt.MaxNLocator(6))


# ============================================================
# Formato de los bordes y grid (igual al de la gráfica de APL)
# ============================================================

ax.grid(axis="y", linestyle="--", alpha=0.5, zorder=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.tight_layout()


# ============================================================
# Guardar
# ============================================================

fig.savefig(
    output_dir / "bending_modulus_bars.png",
    dpi=600,
    bbox_inches="tight",
    facecolor="white"
)

fig.savefig(
    output_dir / "bending_modulus_bars.pdf",
    bbox_inches="tight",
    facecolor="white"
)

plt.show()