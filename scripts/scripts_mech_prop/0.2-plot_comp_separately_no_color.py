import matplotlib.pyplot as plt
import numpy as np
from util import system_compositions
import matplotlib.pyplot as plt
plt.style.use("white_background_ctl.mplstyle")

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
    "TOCL": "#d55e00",
    "CL10": "#de8f05",
    "CL11": "#cc78bc",
    "POCL": "#949494",
    "MLCL": "#0173b2",
    "MLC1": "#56b4e9",
    "MLC2": "#029e73",
}

alpha_map = {lipid: 1.0 for lipid in lipid_order}

hatch_map = {
    "TOCL": "xx",
    "MLCL": "\\\\",
    "CL10": "x",
    "MLC1": "\\",
    "CL11": "/",
    "POCL": "/",
    "MLC2": "",
}

# ---------------------------------------------------------
# Helper function to plot a subset
# ---------------------------------------------------------
def plot_subset(indices, title, filename):
    # --- Consistent bar width across all figures ---
    bar_width_in = 0.35      # inches per bar
    bar_spacing_in = 0.15    # spacing between bars
    left_margin = 1.0
    right_margin = 2.0

    n = len(indices)

    # Compute figure width dynamically
    fig_width = left_margin + right_margin + n * (bar_width_in + bar_spacing_in)
    fig_height = 5

    fig, ax = plt.subplots(figsize=(fig_width, fig_height))

    subset_matrix = data_matrix[indices]
    subset_labels = [system_labels[system_key_map[ordered_systems[i]]] for i in indices]

    # Determine which lipids are present (non-zero anywhere in the subset)
    lipids_present = [
        lipid for i, lipid in enumerate(lipid_order)
        if np.any(subset_matrix[:, i] > 0)
    ]

    x = np.arange(n)
    width = 0.8

    bottom = np.zeros(n)

    for i, lipid in enumerate(lipid_order):
        if lipid not in lipids_present:
            continue  # skip lipids not present in this subset

        ax.bar(
            x,
            subset_matrix[:, i],
            bottom=bottom,
            label=legend_name_map[lipid],
            # color=color_map[lipid],
            facecolor="lightgrey",
            alpha=alpha_map[lipid],
            hatch=hatch_map[lipid],
            edgecolor="black",
            linewidth=0.4,
            width=width
        )
        bottom += subset_matrix[:, i]

    ax.set_xticks(x)
    ax.set_xticklabels(subset_labels, rotation=45, ha="right", fontsize=15)

    ax.set_ylabel("Composition (%)", fontsize=16)
    ax.tick_params(axis="both", labelsize=15)

    # Legend only shows lipids present
    ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=15)

    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()


# ---------------------------------------------------------
# Define the three groups (indices in ordered_systems)
# ---------------------------------------------------------
group_100 = list(range(0, 7))      # systems 1–7
group_incell = list(range(7, 11))  # systems 8–11
group_invitro = list(range(11, 15)) # systems 12–15

# ---------------------------------------------------------
# Generate the three figures
# ---------------------------------------------------------
plot_subset(group_100, "100% Systems", "lipid_compositions_100_dark.pdf")
# plot_subset(group_incell, "In Cell (SCL2)", "lipid_compositions_incell_dark.pdf")
plot_subset(group_invitro, "In Vitro (POCL)", "lipid_compositions_POCL.pdf")
