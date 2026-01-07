"""Plot barplot of area per lipid (APL) for cardiolipin variants,
   ordered by unsaturation level and system size (large/small).
   Create an analysis directory for plots if it doesn't exist."""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# --- Labels with lipid info ---
system_labels = {
    "1": "TOCL >> CL10",
    "2": "TOCL > CL10 = CL11",
    "3": "TOCL > CL10 = MLCL",
    "4": "CL11 > MLCL > CL10",
    "5": "CL10",
    "6": "CL11",
    "7": "TOCL",
    "8": "MLCL",
    "9": "POCL"
}

# --- Colors for lipids ---
colors = {
    "TOCL": "crimson",
    "CL10": "royalblue",
    "CL11": "seagreen",
    "MLCL": "darkorange",
    "1": "#8c30b0",
    "2": "#774b24", 
    "3": "#bf7c41",
    "4": "#5fa092",
    "9" : "#AE9D00"  # Grey for mixed systems
}

# --- Style rules per system ---
# Hatch density encodes unsaturation:
# TOCL = dense ////, CL10 = //, CL11 = /, MLCL = dotted ..
system_styles = {
    "1": {"facecolor": colors["1"], "edgecolor": "black", "hatch": "////"},  # TOCL >> CL10
    "2": {"facecolor": colors["2"], "edgecolor": "black", "hatch": "//"},    # TOCL > CL10 = CL11
    "3": {"facecolor": colors["3"], "edgecolor": "black", "hatch": "//"},    # TOCL > CL10 = MLCL
    "4": {"facecolor": colors["4"], "edgecolor": "black", "hatch": "/"},     # CL11 > MLCL > CL10
    "5": {"facecolor": colors["CL10"], "edgecolor": "black", "hatch": "//"},           # CL10
    "6": {"facecolor": colors["CL11"], "edgecolor": "black", "hatch": "/"},            # CL11
    "7": {"facecolor": colors["TOCL"], "edgecolor": "black", "hatch": "////"},         # TOCL
    "8": {"facecolor": colors["MLCL"], "edgecolor": "black", "hatch": ".."},           # MLCL (missing chain)
    "9": {"facecolor": colors["9"], "edgecolor": "black", "hatch": "////"}                # POCL (mixed)
}

# --- Load stats ---
input_dir = "/scratch/csarto/kai_CLv/analysis/"
df = pd.read_csv(os.path.join(input_dir, "apl_stats.csv"))

# --- Custom order ---
plot_order = ["7", "5", "6", "8", "9", "1", "2", "3", "4"]

means_large = [df[(df.system == s) & (df.type == "large")]["mean"].values[0] for s in plot_order]
stds_large = [df[(df.system == s) & (df.type == "large")]["std"].values[0] for s in plot_order]

means_small = [df[(df.system == f"{s}_small") & (df.type == "small")]["mean"].values[0] for s in plot_order]
stds_small = [df[(df.system == f"{s}_small") & (df.type == "small")]["std"].values[0] for s in plot_order]

# --- Barplot ---
x = np.arange(len(plot_order))
width = 0.35

fig, ax = plt.subplots(figsize=(12,6))

# Large systems
for i, sys in enumerate(plot_order):
    style = system_styles[sys]
    ax.bar(x[i] - width/2, means_large[i], width,
           yerr=stds_large[i],
           color=style["facecolor"],
           edgecolor=style["edgecolor"],
           hatch=style["hatch"],
           capsize=5)

# Small systems
for i, sys in enumerate(plot_order):
    style = system_styles[sys]
    ax.bar(x[i] + width/2, means_small[i], width,
           yerr=stds_small[i],
           color=style["facecolor"],
           edgecolor=style["edgecolor"],
           hatch=style["hatch"],
           alpha=0.5,
           capsize=5)

ax.set_ylabel("Area per lipid (Å²)", fontsize=12)

ax.set_xticks(x)
ax.set_xticklabels([system_labels[l] for l in plot_order], rotation=45, ha="right")

# Y-axis range and tick font size
ax.set_ylim(0, 200)
ax.tick_params(labelsize=13)

# Legend
legend_elements = [
    plt.Rectangle((0,0),1,1,facecolor=colors["TOCL"], hatch="////", label="TOCL (most unsaturated)"),
    plt.Rectangle((0,0),1,1,facecolor=colors["CL10"], hatch="//", label="CL10 (−1 unsaturation)"),
    plt.Rectangle((0,0),1,1,facecolor=colors["CL11"], hatch="/", label="CL11 (−2 unsaturations)"),
    plt.Rectangle((0,0),1,1,facecolor=colors["MLCL"], hatch="..", label="MLCL (missing chain)"),
]
ax.legend(handles=legend_elements + [
    plt.Rectangle((0,0),1,1,facecolor="grey", alpha=1.0, label="Large systems"),
    plt.Rectangle((0,0),1,1,facecolor="grey", alpha=0.5, label="Small systems")
], loc="upper right", fontsize=12)

plt.tight_layout()
output_dir = input_dir + "/plots/"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "apl_barplot_unsaturation_order.png")
plt.savefig(output_path, dpi=300)
plt.close()
print(f"Saved plot to {output_path}")
