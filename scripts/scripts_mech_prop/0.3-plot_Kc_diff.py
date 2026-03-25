import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
plt.style.use("dark_background_ctl.mplstyle")

# -----------------------------
# INPUT DATA
# -----------------------------

Kc_values = {
    1:  [16.577268803429305, 0.17840355628163165],
    2:  [18.167133102650816, 0.18847455123238782],
    3:  [16.6681998131242,   0.19597525890327394],
    4:  [21.132944110285035, 0.2007352403525697],
    5:  [18.365351163807187, 0.18837978803850133],
    6:  [24.770268801412502, 0.19519806767236736],
    7:  [15.997707179699592, 0.18146840938848657],
    8:  [23.924444021068833, 0.23890355001893115],
    9:  [27.605273511866088, 0.21487595222227246],
    10: [24.952994177774517, 0.2013281409145373],
    11: [26.580409203242365, 0.23745697388611484],
    12: [16.654348148828888, 0.17865782296578314],
    13: [18.415219008151166, 0.20721712177186258],
    14: [16.674955937989083, 0.1842869071150571],
    15: [21.964804549332232, 0.23228373005457198],
}

system_compositions = {
    1:  {"CL10": 18, "CL11": 2,  "TOCL": 79, "MLCL": 1},
    2:  {"CL10": 23, "CL11": 20, "TOCL": 56, "MLCL": 1},
    3:  {"CL10": 25, "CL11": 4,  "TOCL": 51, "MLCL": 15, "MLC1": 5},
    4:  {"CL10": 13, "CL11": 53, "TOCL": 4,  "MLCL": 1, "MLC1": 20, "MLC2": 9},
    5:  {"CL10": 100},
    6:  {"CL11": 100},
    7:  {"TOCL": 100},
    8:  {"MLCL": 100},
    9:  {"POCL": 100},
    10: {"MLC1": 100},
    11: {"MLC2": 100},
    12: {"CL10": 18, "POCL": 2,  "TOCL": 79, "MLCL": 1},
    13: {"CL10": 23, "POCL": 20, "TOCL": 56, "MLCL": 1},
    14: {"CL10": 25, "POCL": 4,  "TOCL": 51, "MLCL": 15, "MLC1": 5},
    15: {"CL10": 13, "POCL": 53, "TOCL": 4,  "MLCL": 1, "MLC1": 20, "MLC2": 9},
}

system_labels = {
    1:  "OA",
    2:  "PA",
    3:  "TAZ-KO OA",
    4:  "TAZ-KO PA",
    12: "OA",
    13: "PA",
    14: "TAZ-KO OA",
    15: "TAZ-KO PA",
}

color_map = {
    1: "#cc78bc", 2: "#cc78bc", 3: "#cc78bc", 4: "#cc78bc",
    12: "#949494", 13: "#949494", 14: "#949494", 15: "#949494"
}

hatch_map = {
    1: "---", 2: "-", 3: "||", 4: "|",
    12: "---", 13: "-", 14: "||", 15: "|"
}

# 100% reference systems
pure_map = {
    "CL10": 5,
    "CL11": 6,
    "TOCL": 7,
    "MLCL": 8,
    "POCL": 9,
    "MLC1": 10,
    "MLC2": 11,
}

# Systems to compute
target_systems = [1, 2, 3, 4, 12, 13, 14, 15]

# -----------------------------
# CALCULATIONS
# -----------------------------

Kc_calc = {}
Kc_calc_err = {}
Kc_diff = {}
Kc_diff_err = {}

for sys_id in target_systems:
    comp = system_compositions[sys_id]

    # Linear combination
    kc_val = 0
    kc_err_sq = 0

    for lipid, pct in comp.items():
        pure_sys = pure_map[lipid]
        kc100, err100 = Kc_values[pure_sys]

        weight = pct / 100.0
        kc_val += weight * kc100

        # propagate error: sqrt( (%^2 * err100^2) )
        kc_err_sq += (weight**2) * (err100**2)

    Kc_calc[sys_id] = kc_val
    Kc_calc_err[sys_id] = np.sqrt(kc_err_sq)

    # difference
    kc_meas, kc_meas_err = Kc_values[sys_id]
    diff = kc_meas - kc_val
    diff_err = np.sqrt(kc_meas_err**2 + Kc_calc_err[sys_id]**2)

    Kc_diff[sys_id] = diff
    Kc_diff_err[sys_id] = diff_err

# -----------------------------
# PLOT
# -----------------------------

x = np.arange(len(target_systems))
vals = [Kc_diff[s] for s in target_systems]
errs = [Kc_diff_err[s] for s in target_systems]
labels = [system_labels[s] for s in target_systems]
colors = [color_map[s] for s in target_systems]
hatches = [hatch_map[s] for s in target_systems]

fig, ax = plt.subplots(figsize=(10, 5))

bars = ax.bar(x, vals, yerr=errs, capsize=5, error_kw=dict(linewidth=2), ecolor="white")

for bar, color, hatch in zip(bars, colors, hatches):
    bar.set_color(color)
    bar.set_edgecolor("white")
    bar.set_hatch(hatch)
    

ax.axhline(0, color="white", linewidth=1)
ax.set_xticks(x)
ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=16)
ax.set_ylabel("Kc - Kc calc", fontsize=16)
ax.tick_params(axis="both", labelsize=15)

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

plt.tight_layout()
plt.savefig("kc_diff_barplot_dark.pdf", dpi=300)
