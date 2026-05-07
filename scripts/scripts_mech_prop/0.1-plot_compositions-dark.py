import matplotlib.pyplot as plt
import numpy as np
from util import system_compositions
import matplotlib.pyplot as plt
plt.style.use("dark_background_ctl.mplstyle")


# ---------------------------------------------------------
# Lipid order 
# ---------------------------------------------------------
lipid_order = ["TOCL", "CL10", "CL11", "POCL", "MLCL", "MLC1", "MLC2"]

# ---------------------------------------------------------
# Custom names for ALL systems (pure + mixed)
# ---------------------------------------------------------
system_labels = {
    1: "CL",
    2: "SCL1",
    3: "SCL2",
    4: "POCL",
    5: "MLCL",
    6: "MLC1",
    7: "MLC2",
    8: "OA",
    9: "PA",
    10: "TAZ-KO OA",
    11: "TAZ-KO PA",
    12: "OA",
    13: "PA",
    14: "TAZ-KO OA",
    15: "TAZ-KO PA",
}

legend_name_map = {
    "TOCL": "CL",
    "CL10": "SCL1",
    "CL11": "SCL2",
    "POCL": "POCL",
    "MLCL": "MLCL",
    "MLC1": "MLC1",
    "MLC2": "MLC2",
}


# ---------------------------------------------------------
# Identify pure (100%) systems and rename them
# ---------------------------------------------------------
pure_systems = []
mixed_systems = []

for sys_id, comp in system_compositions.items():
    values = list(comp.values())
    if len(values) == 1 and values[0] == 100:
        lipid_name = list(comp.keys())[0]
        pure_systems.append((sys_id, lipid_name))
    else:
        mixed_systems.append(sys_id)

# Sort pure systems by lipid order
pure_systems_sorted = sorted(pure_systems, key=lambda x: lipid_order.index(x[1]))

# Final order: pure systems first, then mixtures
ordered_systems = [name for _, name in pure_systems_sorted] + mixed_systems

# Map system labels to composition keys
system_key_map = {name: sid for sid, name in pure_systems_sorted}
system_key_map.update({sid: sid for sid in mixed_systems})

# ---------------------------------------------------------
# Build data matrix following your lipid order
# ---------------------------------------------------------
data_matrix = []
for label in ordered_systems:
    sys_id = system_key_map[label]
    comp = system_compositions[sys_id]
    row = [comp.get(lipid, 0) for lipid in lipid_order]
    data_matrix.append(row)

data_matrix = np.array(data_matrix)

# ---------------------------------------------------------
# Colors, alpha, and hatch patterns
# ---------------------------------------------------------
color_map = {
    # "TOCL": "#2ca02c",
    "TOCL": "#d55e00",
    "CL10": "#de8f05",
    "CL11": "#cc78bc",
    # "POCL": "#ca9161",
    "POCL": "#949494",
    "MLCL": "#0173b2",
    # "MLC1": "#0173b2",
    "MLC1": "#56b4e9",
    "MLC2": "#029e73",
    # "MLC2": "#8c564b",
    # "MLC2": "#e377c2",
}

alpha_map = {
    "TOCL": 1.00,
    "MLCL": 1.00,
    "CL10": 1.00,
    "MLC1": 1.00,
    "CL11": 1.00,
    "POCL": 1.00,
    "MLC2": 1.00,
}

hatch_map = {
    "TOCL": "xx",
    "MLCL": "//",
    "CL10": "x",
    "MLC1": "/",
    "CL11": "",
    "POCL": "",
    "MLC2": "",
}

# ---------------------------------------------------------
# Plot
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(12, 6))

fig, ax = plt.subplots(figsize=(12, 6))

bottom = np.zeros(len(ordered_systems))

for i, lipid in enumerate(lipid_order):
    ax.bar(
        range(len(ordered_systems)),
        data_matrix[:, i],
        bottom=bottom,
        label=legend_name_map[lipid],
        color=color_map[lipid],
        alpha=alpha_map[lipid],
        hatch=hatch_map[lipid],
        edgecolor="white",
        linewidth=0.4
    )
    bottom += data_matrix[:, i]

# ---------------------------------------------------------
# Formatting
# ---------------------------------------------------------

# ax.set_xticks(range(len(ordered_systems)))
# ax.set_xticklabels(ordered_systems, rotation=45)
xtick_order = list(system_labels.keys())
xtick_labels = [system_labels[sid] for sid in xtick_order]
ax.set_xticks(range(len(ordered_systems)))
ax.set_xticklabels(xtick_labels, rotation=45, ha="right")


ax.tick_params(axis="both", labelsize=15)
ax.set_ylabel("Composition (%)", fontsize=16)
# ax.set_xlabel("System", fontsize=16)
# ax.set_title("Lipid Composition of 15 Systems")

# ---------------------------------------------------------
# Add major category labels above x-axis
# ---------------------------------------------------------

# Define group boundaries (index ranges)
group_labels = [
    ("100%", 0, 6),      # systems 1–7
    ("In cells (SCL2)", 7, 10),  # systems 8–11
    ("In vitro (POCL)", 11, 14) # systems 12–15
]

# Add text labels centered over each group
for label, start, end in group_labels:
    x_center = (start + end) / 2
    ax.text(
        x_center,
        -25,                   # adjust vertical position if needed
        label,
        ha='center',
        va='top',
        fontsize=16,
        color='white',
        fontweight='bold'
    )

# Increase bottom margin so labels fit
plt.subplots_adjust(bottom=0.22)


ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=15)
leg = ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=15)
for text in leg.get_texts():
    text.set_color("white")
leg.get_frame().set_facecolor("black")
leg.get_frame().set_edgecolor("white")


plt.tight_layout()
plt.savefig("lipid_compositions_dark.pdf", dpi=300)
