"""Plot barplot of area per lipid statistics for different cardiolipin systems.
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
    "8": "MLCL"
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
    "4": "#5fa092"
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
}

# --- Load stats ---
input_dir = "/scratch/csarto/kai_CLv/analysis/"
df = pd.read_csv(os.path.join(input_dir, "apl_stats.csv"))

systems_large = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
systems_small = ["1_small", "2_small", "3_small", "4_small", "5_small", "6_small", "7_small", "8_small", "9_small", "10_small", "11_small", "12_small", "13_small", "14_small", "15_small"]

means_large = [df[(df.system == s) & (df.type == "large")]["mean"].values[0] for s in systems_large]
stds_large = [df[(df.system == s) & (df.type == "large")]["std"].values[0] for s in systems_large]

means_small = [df[(df.system == s) & (df.type == "small")]["mean"].values[0] for s in systems_small]
stds_small = [df[(df.system == s) & (df.type == "small")]["std"].values[0] for s in systems_small]

# --- Barplot ---
labels = systems_large
x = np.arange(len(labels))
width = 0.35

fig, ax = plt.subplots(figsize=(12,6))

# Large systems
for i, sys in enumerate(labels):
    style = system_styles[sys]
    ax.bar(x[i] - width/2, means_large[i], width,
           yerr=stds_large[i],
           color=style["facecolor"],
           edgecolor=style["edgecolor"],
           hatch=style["hatch"],
           capsize=5)

# Small systems
for i, sys in enumerate(labels):
    style = system_styles[sys]
    ax.bar(x[i] + width/2, means_small[i], width,
           yerr=stds_small[i],
           color=style["facecolor"],
           edgecolor=style["edgecolor"],
           hatch=style["hatch"],
           alpha=0.5,  # lighter for small systems
           capsize=5)

ax.set_ylabel("Area per lipid (Å²)")

ax.set_xticks(x)
ax.set_xticklabels([system_labels[l] for l in labels], rotation=45, ha="right")

ax.set_ylim(0, 180)

# Legend: system size + lipid encoding
legend_elements = [
    plt.Rectangle((0,0),1,1,facecolor=colors["TOCL"], hatch="////", label="TOCL (0 saturated chains)"),
    plt.Rectangle((0,0),1,1,facecolor=colors["CL10"], hatch="//", label="CL10 (1 saturated chain)"),
    plt.Rectangle((0,0),1,1,facecolor=colors["CL11"], hatch="/", label="CL11 (2 saturated chains)"),
    plt.Rectangle((0,0),1,1,facecolor=colors["MLCL"], hatch="..", label="MLCL (missing chain, 0 saturated)"),
]
ax.legend(handles=legend_elements + [
    plt.Rectangle((0,0),1,1,facecolor="grey", alpha=1.0, label="Large systems"),
    plt.Rectangle((0,0),1,1,facecolor="grey", alpha=0.5, label="Small systems")
], loc="upper left")

plt.tight_layout()
output_dir = input_dir + "/plots/"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "apl_barplot.png")
plt.savefig(output_path, dpi=300)
plt.close()
print(f"Saved plot to {output_path}")
