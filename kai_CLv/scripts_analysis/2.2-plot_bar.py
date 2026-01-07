import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# --- Load stats ---
input_dir = "/scratch/csarto/kai_CLv/analysis/"
df = pd.read_csv(os.path.join(input_dir, "apl_stats.csv"))

# -----------------------------
# GROUP DEFINITIONS (corrected)
# -----------------------------
group_CL11 = ["1", "2", "3", "4"]
group_100  = ["7", "5", "6", "9", "8", "10", "11"]   # corrected order
group_POCL = ["12", "13", "14", "15"]

subplot_groups = [
    ("100% systems", group_100),
    ("CL11 (in cells) systems", group_CL11),
    ("POCL (in-vitro) systems", group_POCL)
]

# -----------------------------
# LABELS FOR 100% SYSTEMS
# -----------------------------
labels_100 = {
    "5": "CL10",
    "6": "C11Z",
    "7": "TOCL",
    "8": "MLCL",
    "9": "POCL",
    "10": "MLC1",
    "11": "MLC2"
}

labels_POCL = {
    "12": "1",
    "13": "2",
    "14": "3",
    "15": "4"
}

# -----------------------------
# COLOR PALETTES
# -----------------------------

# Paired colors for (1,12), (2,13), (3,14), (4,15)
paired_colors = {
    "1":  "#D81B60", "12": "#D81B60",
    "2":  "#1E88E5", "13": "#1E88E5",
    "3":  "#FFC107", "14": "#FFC107",
    "4":  "#004D40", "15": "#004D40"
}

# Distinct colors for 5–11 (100% systems)
pocl_colors = {
    "5": "#8E24AA",
    "6": "#3949AB",
    "7": "#039BE5",
    "8": "#43A047",
    "9": "#F4511E",
    "10": "#6D4C41",
    "11": "#757575"
}

colors = {**paired_colors, **pocl_colors}

# -----------------------------
# HATCH PATTERNS
# -----------------------------
hatches = {
    "1":  "", "12": ".",
    "2":  "", "13": ".",
    "3":  "", "14": ".",
    "4":  "", "15": ".",
    "5":  "/",
    "6":  "//",
    "7":  "",
    "8":  "",
    "9":  "//",
    "10": "x",
    "11": "xx"
}

# -----------------------------
# Extract means/stds
# -----------------------------
def get_stats(system):
    mean_large = df[(df.system == system) & (df.type == "large")]["mean"].values[0]
    std_large  = df[(df.system == system) & (df.type == "large")]["std"].values[0]
    mean_small = df[(df.system == f"{system}_small") & (df.type == "small")]["mean"].values[0]
    std_small  = df[(df.system == f"{system}_small") & (df.type == "small")]["std"].values[0]
    return mean_large, std_large, mean_small, std_small

# -----------------------------
# PLOT
# -----------------------------
fig, axes = plt.subplots(3, 1, figsize=(12, 16), sharey=True)

for ax, (title, systems) in zip(axes, subplot_groups):

    x = np.arange(len(systems))
    width = 0.35

    means_large = []
    stds_large = []
    means_small = []
    stds_small = []

    for s in systems:
        ml, sl, ms, ss = get_stats(s)
        means_large.append(ml)
        stds_large.append(sl)
        means_small.append(ms)
        stds_small.append(ss)

    # Plot large systems
    for i, s in enumerate(systems):
        ax.bar(
            x[i] - width/2, means_large[i], width,
            yerr=stds_large[i],
            color=colors[s],
            edgecolor="black",
            hatch=hatches[s],
            capsize=4
        )

    # Plot small systems
    for i, s in enumerate(systems):
        ax.bar(
            x[i] + width/2, means_small[i], width,
            yerr=stds_small[i],
            color=colors[s],
            edgecolor="black",
            hatch=hatches[s],
            alpha=0.45,
            capsize=4
        )

    # --- X-axis labels ---
    if systems == group_100:
        xticklabels = [labels_100[s] for s in systems]

    elif systems == group_POCL:
        xticklabels = [labels_POCL[s] for s in systems]

    else:
        xticklabels = systems


    ax.set_xticks(x)
    ax.set_xticklabels(xticklabels, rotation=0, fontsize=13, ha="center")

    ax.set_title(title, fontsize=15, weight="bold")
    ax.set_ylabel("APL (Å²)", fontsize=13)

# axes[-1].set_xlabel("System", fontsize=13)

plt.tight_layout()

output_dir = os.path.join(input_dir, "plots")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "apl_barplot_3panel.png")
plt.savefig(output_path, dpi=300)
plt.close()

print(f"Saved plot to {output_path}")
