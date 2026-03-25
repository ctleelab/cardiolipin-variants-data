import numpy as np
import matplotlib.pyplot as plt
plt.style.use("white_background_ctl.mplstyle")

# ---------------------------------------------------------
# Labels
# ---------------------------------------------------------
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

# ---------------------------------------------------------
# c0 values
# ---------------------------------------------------------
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
# Colors, hatches, alpha (MATCHING Kc SCRIPT)
# ---------------------------------------------------------
color_map = {
    7:  "#949494",
    5:  "#0173b2",
    6:  "white",
    9:  "#81a6ff",
    8:  "#dcd16fff",
    10: "#d55e00",
    11: "#de8f05",
    1:  "#cc78bc",
    2:  "#cc78bc",
    3:  "#cc78bc",
    4:  "#cc78bc",
    12: "lightgrey",
    13: "lightgrey",
    14: "lightgrey",
    15: "lightgrey"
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

# ---------------------------------------------------------
# Biological order
# ---------------------------------------------------------
ordered_systems = [
    7, 5, 6, 9, 8, 10, 11,
    1, 2, 3, 4,
    12, 13, 14, 15
]

# ---------------------------------------------------------
# REMOVE SCL2 CLEANLY (system 6)
# ---------------------------------------------------------
filtered_systems = [s for s in ordered_systems if s != 6]

means = [c0_mean_std[s][0] for s in filtered_systems]
stds  = [c0_mean_std[s][1] for s in filtered_systems]
labels = [system_labels[s] for s in filtered_systems]

# ---------------------------------------------------------
# Plotting function (MATCHING Kc STYLE)
# ---------------------------------------------------------
def plot_c0_subset(indices, title, filename):

    subset_systems = [filtered_systems[i] for i in indices]
    subset_means = [c0_mean_std[s][0] for s in subset_systems]
    subset_stds  = [c0_mean_std[s][1] for s in subset_systems]
    subset_labels = [system_labels[s] for s in subset_systems]

    fig, ax = plt.subplots(figsize=(12, 6))

    for j, sim in enumerate(subset_systems):

        bar_color = color_map.get(sim, "none")
        hatch_option = hatch_map.get(sim, "")
        alpha_value = alpha_map.get(sim, 1.0)

        ax.bar(
            j,
            subset_means[j],
            yerr=subset_stds[j],
            facecolor=bar_color,
            edgecolor="black",
            ecolor="black",
            # linewidth=1.2,
            alpha=alpha_value,
            linewidth=1.2,        # thicker bar edges
            error_kw=dict(elinewidth=2.0),   # thicker error bars       
            capsize=8,
        )

    ax.set_xticks(range(len(subset_systems)))
    ax.set_xticklabels(subset_labels, rotation=45, ha="right", fontsize=25)
    ax.tick_params(axis="both", labelsize=25)

    # y‑axis formatting (c0 range)
    ax.set_ylim(-0.06, 0)
    ax.set_yticks([-0.06, -0.05, -0.04, -0.03, -0.02, -0.01, 0])
    ax.set_yticklabels([-0.06, -0.05, -0.04, -0.03, -0.02, -0.01, 0], fontsize=25)

    ax.set_ylabel(r"Spontaneous Curvature $c_0$ (Å$^{-1}$)", fontsize=18)

    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()

# ---------------------------------------------------------
# Groups (MATCHING Kc SCRIPT)
# ---------------------------------------------------------
group_100 = list(range(0, 6))
group_invitro = list(range(10, 14))
group_all = list(range(0, 6)) + list(range(10, 14))

# ---------------------------------------------------------
# Plot
# ---------------------------------------------------------
plot_c0_subset(group_all, "All Systems (SCL2 removed)", "c0_all.pdf")
