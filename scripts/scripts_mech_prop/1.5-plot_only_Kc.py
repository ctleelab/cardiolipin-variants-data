import pickle
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import util

# ---------------------------------------------------------
# System labels (your preferred names)
# ---------------------------------------------------------
system_labels = {
    1:  "OA",
    2:  "PA",
    3:  "TAZ-KO OA",
    4:  "TAZ-KO PA",
    5:  "CL",
    6:  "SCL1",
    7:  "SCL2",
    8:  "POCL",
    9:  "MLCL",
    10: "MLC1",
    11: "MLC2",
    12: "OA",
    13: "PA",
    14: "TAZ-KO OA",
    15: "TAZ-KO PA",
}

pure_system_ids = [5, 6, 7, 8, 9, 10, 11]

# ---------------------------------------------------------
# Colors for pure systems (same as your composition plot)
# ---------------------------------------------------------
color_map = {
    "CL":   "#1f8f1f",
    "SCL1": "#1f77b4",
    "SCL2": "#2ca02c",
    "POCL": "#17becf",
    "MLCL": "#d62728",
    "MLC1": "#8c564b",
    "MLC2": "#e377c2",
}

# ---------------------------------------------------------
# Minimal radial averaging
# ---------------------------------------------------------
def radial_averaging(power2D, mc, min_bin=0.001, max_bin=1, bin_width=0.001):
    qx, qy = np.meshgrid(mc["qx"], mc["qy"])
    r = np.sqrt(qx**2 + qy**2)

    bins = np.arange(min_bin, max_bin, bin_width)
    digitized = np.digitize(r, bins)

    bc = np.array([
        r[digitized == i].mean() if np.any(digitized == i) else np.nan
        for i in range(1, len(bins))
    ])
    bm = np.array([
        power2D[digitized == i].mean() if np.any(digitized == i) else np.nan
        for i in range(1, len(bins))
    ])

    mask = np.isfinite(bm)
    return bc[mask], bm[mask], (bc[mask]**4) * bm[mask]

# ---------------------------------------------------------
# Fit bending modulus Kc
# ---------------------------------------------------------
def fit_kc_from_power(power2D, mc, threshold=0.03):
    bc, bm, bc4bm = radial_averaging(power2D, mc)
    mask = bc < threshold
    return 1.0 / bc4bm[mask].mean()

# ---------------------------------------------------------
# Load spectra from correct location
# ---------------------------------------------------------
suffix = "_2nm"
spectra_fd = util.analysis_path / ("spectra" + suffix + ".pickle")

if spectra_fd.exists():
    with open(spectra_fd, "rb") as f:
        spectra = pickle.load(f)
    print("Loaded spectra from:", spectra_fd)
else:
    raise FileNotFoundError(f"SPECTRA PICKLE NOT FOUND at {spectra_fd}")

# ---------------------------------------------------------
# Load mc metadata
# ---------------------------------------------------------
mc_file = util.analysis_path / ("mc_noobject" + suffix + ".pickle")
with open(mc_file, "rb") as f:
    mc = pickle.load(f)

# ---------------------------------------------------------
# Compute Kc for each system
# ---------------------------------------------------------
systems = list(system_labels.keys())
kc_values = []

for sim in systems:
    qvals, series = spectra[sim]      # (q-bins, frames)
    mean_power = series.mean(axis=0)  # average over frames
    Kc = fit_kc_from_power(mean_power, mc[sim])
    kc_values.append(Kc)

# ---------------------------------------------------------
# Plot bending modulus
# ---------------------------------------------------------
plt.figure(figsize=(10,5))

for i, sim in enumerate(systems):
    name = system_labels[sim]

    if sim in pure_system_ids:
        plt.bar(
            i,
            kc_values[i],
            color=color_map[name],
            edgecolor="black",
            linewidth=1.2
        )
    else:
        plt.bar(
            i,
            kc_values[i],
            color="white",
            edgecolor="black",
            linewidth=1.2
        )

plt.xticks(range(len(systems)), [system_labels[s] for s in systems],
           rotation=45, ha="right")

plt.ylabel("Bending modulus $K_c$ ($k_BT$)")
plt.title("Vertical bending modulus")

plt.tight_layout()
plt.savefig("bending_modulus_Kc.pdf", dpi=300)
