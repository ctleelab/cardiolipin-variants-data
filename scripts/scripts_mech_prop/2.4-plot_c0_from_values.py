import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
plt.style.use("white_background_ctl.mplstyle")

system_labels = {
    1:  "OA",
    2:  "PA",
    3:  "TAZ-KO OA",
    4:  "TAZ-KO PA",
    5:  "SCL1",
    6:  "SCL2",
    7:  "TOCL",
    8:  "MLCL",
    9:  "POCL",
    10: "MLC1",
    11: "MLC2",
    12: "OA",
    13: "PA",
    14: "TAZ-KO OA",
    15: "TAZ-KO PA",
}

c0_mean_std = {
    1:  (-0.0538, 0.0021),
    2:  (-0.0480, 0.0009),
    3:  (-0.0463, 0.0017),
    4:  (-0.0353, 0.0010),
    5:  (-0.0477, 0.0025),
    6:  (-0.0389, 0.0005),
    7:  (-0.0563, 0.0018),
    8:  (-0.0137, 0.0028),
    9:  (-0.0349, 0.0008),
    10: (-0.0120, 0.0020),
    11: (-0.0060, 0.0010),
    12: (-0.0535, 0.0020),
    13: (-0.0476, 0.0006),
    14: (-0.0501, 0.0015),
    15: (-0.0329, 0.0018),
}

# ---------------------------------------------------------
# Colors, alpha, and hatch patterns
# ---------------------------------------------------------
# ---------------------------------------------------------
# Colors for pure systems
# ---------------------------------------------------------
color_map = {
    7:  "#d55e00",
    5:  "#de8f05",
    6:  "#cc78bc",
    9:  "#949494",
    8:  "#0173b2",
    10:  "#56b4e9",
    11:  "#029e73",
    1:  "#cc78bc",
    2:  "#cc78bc",
    3:  "#cc78bc",
    4:  "#cc78bc",
    12:  "#949494",
    13:  "#949494",
    14:  "#949494",
    15:  "#949494"


}

hatch_map = {
    7: "xx",
    8: "//",
    5: "x",
    10: "/",
    6: "",
    9: "",
    11: "",
    1: "---",
    2: "-",
    3: "||",
    4: "|",
    12: "---",
    13: "-",
    14: "||",
    15: "|"
}

alpha_map = {
    7: 1.0,
    5: 1.0,
    6: 1.0,
    9: 1.0,
    8: 1.0,
    10: 1.0,
    11: 1.0,
    1: 0.9,
    2: 0.9,
    3: 1.0,
    4: 1.0,
    12: 0.9,
    13: 0.9,
    14: 1.0,
    15: 1.0
}

# Correct biological order with corrected mapping
ordered_systems = [
    7, 5, 6, 9, 8, 10, 11,   # CL, SCL1, SCL2, POCL, MLCL, MLC1, MLC2
    1, 2, 3, 4,              # in cell
    12, 13, 14, 15           # in vitro
]

means = [c0_mean_std[s][0] for s in ordered_systems]
stds  = [c0_mean_std[s][1] for s in ordered_systems]
labels = [system_labels[s] for s in ordered_systems]

fig, ax = plt.subplots(figsize=(12, 6))

for i, sim in enumerate(ordered_systems):
    if sim in color_map:
        bar_color = color_map[sim]
        hatch_option = hatch_map[sim]
        alpha_value = alpha_map[sim]
    else:
        bar_color = "black"
        hatch_option = ""
        alpha_value = 1.0

    ax.bar(
        i,
        means[i],
        yerr=stds[i],
        color=bar_color,
        edgecolor="black",
        ecolor="black",
        linewidth=1.2,
        alpha=alpha_value,
        hatch=hatch_option,
        capsize=4,
    )


ax.set_xticks(range(len(ordered_systems)))
ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=16)

ax.set_ylabel(r"Spontaneous Curvature (Å$^{-1}$)", fontsize=16)



legend_systems = [1, 2, 3, 4]

legend_handles = []

for sim in legend_systems:
    hatch = hatch_map.get(sim, "")
    
    patch = mpatches.Patch(
        # facecolor="black",
        # edgecolor="black",
        hatch=hatch,
        label=system_labels[sim]
    )
    legend_handles.append(patch)

ax.tick_params(axis="both", labelsize=15)

# ax.legend(handles=legend_handles, 
#           bbox_to_anchor=(1.05, 1), 
#           loc="upper left", 
#           fontsize=15
#           )
# ax.legend(
#     handles=legend_handles,
#     fontsize=14,
#     frameon=False,
#     loc="upper left"
# )


# Define group boundaries (index ranges)
group_labels = [
    ("100%", 0, 6),      # systems 1–7
    ("In cell (SCL2)", 7, 10),  # systems 8–11
    ("In vitro (POCL)", 11, 14) # systems 12–15
]

# Add text labels centered over each group
# for label, start, end in group_labels:
#     x_center = (start + end) / 2
#     ax.text(
#         x_center,
#         -8,                   # adjust vertical position if needed
#         label,
#         ha='center',
#         va='top',
#         fontsize=16,
#         fontweight='bold'
#     )

# Increase bottom margin so labels fit
plt.subplots_adjust(bottom=0.22)

# ax.spines["top"].set_visible(False)
# ax.spines["right"].set_visible(False)

# plt.tight_layout()
output_dir = "/scratch/local/csarto/kai_CLv/analysis/plots/"
plt.savefig(os.path.join(output_dir,"c0_barplot.pdf"), dpi=300)
