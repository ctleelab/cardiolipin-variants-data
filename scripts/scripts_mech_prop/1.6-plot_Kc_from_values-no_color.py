import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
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

# Colors, hatches, alpha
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

# Biological order
ordered_systems = [
    7, 5, 6, 9, 8, 10, 11,
    1, 2, 3, 4,
    12, 13, 14, 15
]

# ---------------------------------------------------------
# REMOVE SCL2 CLEANLY (system 6)
# ---------------------------------------------------------
filtered_systems = [s for s in ordered_systems if s != 6]

means = [kc_mean_std[s][0] for s in filtered_systems]
stds  = [kc_mean_std[s][1] for s in filtered_systems]
labels = [system_labels[s] for s in filtered_systems]

# ---------------------------------------------------------
# Plotting function
# ---------------------------------------------------------
def plot_kc_subset(indices, title, filename):

    subset_systems = [filtered_systems[i] for i in indices]
    subset_means = [kc_mean_std[s][0] for s in subset_systems]
    subset_stds  = [kc_mean_std[s][1] for s in subset_systems]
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
            linewidth=1.2,
            alpha=alpha_value,
            # hatch=hatch_option,
            capsize=8,
        )

    ax.set_xticks(range(len(subset_systems)))
    ax.set_xticklabels(subset_labels, rotation=45, ha="right", fontsize=25)
    ax.tick_params(axis="both", labelsize=25)
    ax.set_ylim(0,30)
    ax.set_ylabel(r"$K_c$ ($k_BT$)", fontsize=25)
    ax.set_yticks([0, 5, 10, 15, 20, 25, 30])
    ax.set_yticklabels([0, 5, 10, 15, 20, 25, 30], fontsize=25)
    # ax.set_title(title, fontsize=18)

    plt.tight_layout()
    output_dir = "/scratch/local/csarto/kai_CLv/analysis/plots/"
    plt.savefig(os.path.join(output_dir, "kc_all.pdf"), dpi=300)
    plt.close()

# ---------------------------------------------------------
# Updated groups (SCL2 removed)
# ---------------------------------------------------------
group_100 = list(range(0, 6))   # now 6 pure systems
group_invitro = list(range(10, 14))
group_all = list(range(0, 6)) + list(range(10, 14))



# plot_kc_subset(group_100, "", "kc_100.pdf")
# plot_kc_subset(group_invitro, "In Vitro (POCL)", "kc_POCL.pdf")
plot_kc_subset(group_all, "All Systems (SCL2 removed)", "kc_all.pdf")
