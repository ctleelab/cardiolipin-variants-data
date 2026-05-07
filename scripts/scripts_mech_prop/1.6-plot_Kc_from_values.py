import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
plt.style.use("dark_background_ctl.mplstyle")

system_labels = {
    1:  "OA",
    2:  "PA",
    3:  "TAZ-KO OA",
    4:  "TAZ-KO PA",
    5:  "SCL1",   # corrected
    6:  "SCL2",   # corrected
    7:  "CL",     # corrected
    8:  "MLCL",   # corrected
    9:  "POCL",   # corrected
    10: "MLC1",
    11: "MLC2",
    12: "OA",
    13: "PA",
    14: "TAZ-KO OA",
    15: "TAZ-KO PA",
}

kc_mean_std = {
    1:  (16.577268803429305, 0.17840355628163165),
    2:  (18.167133102650816, 0.18847455123238782),
    3:  (16.6681998131242,   0.19597525890327394),
    4:  (21.132944110285035, 0.2007352403525697),
    5:  (18.365351163807187, 0.18837978803850133),
    6:  (24.770268801412502, 0.19519806767236736),
    7:  (15.997707179699592, 0.18146840938848657),
    8:  (23.924444021068833, 0.23890355001893115),
    9:  (27.605273511866088, 0.21487595222227246),
    10: (24.952994177774517, 0.2013281409145373),
    11: (26.580409203242365, 0.23745697388611484),
    12: (16.654348148828888, 0.17865782296578314),
    13: (18.415219008151166, 0.20721712177186258),
    14: (16.674955937989083, 0.1842869071150571),
    15: (21.964804549332232, 0.23228373005457198),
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

means = [kc_mean_std[s][0] for s in ordered_systems]
stds  = [kc_mean_std[s][1] for s in ordered_systems]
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
        edgecolor="white",
        ecolor="white",
        linewidth=1.2,
        alpha=alpha_value,
        hatch=hatch_option,
        capsize=4,
    )


ax.set_xticks(range(len(ordered_systems)))
ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=16)

ax.set_ylabel(r"$K_c$ ($k_BT$)", fontsize=16)



legend_systems = [1, 2, 3, 4]

legend_handles = []

for sim in legend_systems:
    hatch = hatch_map.get(sim, "")
    
    patch = mpatches.Patch(
        facecolor="black",
        edgecolor="white",
        hatch=hatch,
        label=system_labels[sim]
    )
    legend_handles.append(patch)

ax.tick_params(axis="both", labelsize=15)

ax.legend(handles=legend_handles, 
          bbox_to_anchor=(1.05, 1), 
          loc="upper left", 
          fontsize=15
          )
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
for label, start, end in group_labels:
    x_center = (start + end) / 2
    ax.text(
        x_center,
        -8,                   # adjust vertical position if needed
        label,
        ha='center',
        va='top',
        fontsize=16,
        fontweight='bold'
    )

# Increase bottom margin so labels fit
plt.subplots_adjust(bottom=0.22)

# ax.spines["top"].set_visible(False)
# ax.spines["right"].set_visible(False)

plt.tight_layout()
output_dir = "/scratch/local/csarto/kai_CLv/analysis/plots/"
plt.savefig(os.path.join(output_dir,"kc_barplot_dark.pdf"), dpi=300)
