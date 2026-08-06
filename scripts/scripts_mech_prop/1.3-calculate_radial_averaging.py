import pickle
import numpy as np
from functools import partial
import MDAnalysis
from pathlib import Path
import matplotlib.pyplot as plt
import numpy.typing as npt
import pandas as pd
from scipy import integrate, interpolate, stats
from scipy.optimize import curve_fit
from tqdm.auto import tqdm
from tqdm.contrib.concurrent import process_map
import util

# ---- OUTPUT PATHS — one per simulation ----
sim_paths = {
    1: Path("/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/1"),  # TLCL
    2: Path("/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/2"),  # TCL1
    3: Path("/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/scripts/3"),  # TCL2
}

def radial_averaging_series(power2D, mc, min_bin=0.001, max_bin=1, bin_width=0.001):
    """
    Perform radial averaging over multiple frames in a time series.
    """
    if not len(power2D.shape) == 3:
        raise RuntimeError("Expected time series of 2D power")

    x, y = np.meshgrid(mc["qx"], mc["qy"])
    r = np.sqrt(x**2 + y**2)
    bins = np.arange(min_bin, max_bin, bin_width)

    digitized = np.digitize(r, bins)
    bc = np.array(
        [
            r[digitized == i].mean() if np.count_nonzero(digitized == i) else np.nan
            for i in range(1, len(bins))
        ]
    )

    spectra = None

    for i, frame in tqdm(enumerate(power2D), total=len(power2D)):
        bm = np.array(
            [
                frame[digitized == i].mean()
                if np.count_nonzero(digitized == i)
                else np.nan
                for i in range(1, len(bins))
            ]
        )

        if i == 0:
            bin_centers = bc[np.isfinite(bm)]
            bin_means = bm[np.isfinite(bm)]
            spectra = np.zeros((power2D.shape[0], len(bin_means)))
            spectra[i] = bin_means
        else:
            spectra[i] = bm[np.isfinite(bm)]
    return (bin_centers, spectra)


# ---- Load membrane curvature pickles ----
mc = {}
for sim in util.simulations:
    with open(util.analysis_path / f"{sim}/membrane_curvature_2nm.pickle", "rb") as handle:
        mc[sim] = pickle.load(handle)

# ---- Strip out MDAnalysis objects ----
without_mdanalysis_objects = {}
skip = ["ag", "results", "run"]

for sim in util.simulations:
    without_mdanalysis_objects[sim] = {}
    for item in dir(mc[sim]):
        if not item.startswith("_") and item not in skip:
            without_mdanalysis_objects[sim][item] = getattr(mc[sim], item)
        elif item == "results":
            for key in mc[sim].results.keys():
                without_mdanalysis_objects[sim][key] = getattr(mc[sim], item)[key]

# ---- Save mc_noobject pickle to EACH simulation folder ----
for sim in util.simulations:
    output_path = sim_paths[sim] / "mc_noobject_2nm.pickle"
    print(f"Saving mc_noobject for sim {sim} → {output_path}")
    with open(output_path, "wb") as handle:
        pickle.dump({sim: without_mdanalysis_objects[sim]}, handle, protocol=pickle.HIGHEST_PROTOCOL)

# ---- Also save combined mc_noobject to analysis folder ----
combined_mc_path = util.analysis_path / "mc_noobject_2nm.pickle"
with open(combined_mc_path, "wb") as handle:
    pickle.dump(without_mdanalysis_objects, handle, protocol=pickle.HIGHEST_PROTOCOL)
print(f"Saved combined mc_noobject → {combined_mc_path}")

# ---- Reload combined ----
with open(combined_mc_path, "rb") as handle:
    mc = pickle.load(handle)

# ---- Compute spectra ----
spectra_compute_override = True

spectra_fd = util.analysis_path / "spectra_2nm.pickle"
if spectra_fd.exists() and not spectra_compute_override:
    with open(spectra_fd, "rb") as handle:
        spectra = pickle.load(handle)
    print("Loaded spectra from cache!")
else:
    def compute_spectra(sim):
        return sim, radial_averaging_series(
            mc[sim]["height_power_spectrum"],
            mc[sim],
            min_bin=0.001,
            max_bin=1,
            bin_width=0.001,
        )

    spectra = dict(map(compute_spectra, util.simulations))

    # ---- Save spectra to EACH simulation folder ----
    for sim in util.simulations:
        sim_spectra_path = sim_paths[sim] / "spectra_2nm.pickle"
        print(f"Saving spectra for sim {sim} → {sim_spectra_path}")
        with open(sim_spectra_path, "wb") as handle:
            pickle.dump({sim: spectra[sim]}, handle, protocol=pickle.HIGHEST_PROTOCOL)

    # ---- Save combined spectra to analysis folder ----
    with open(spectra_fd, "wb") as handle:
        pickle.dump(spectra, handle, protocol=pickle.HIGHEST_PROTOCOL)
    print(f"Saved combined spectra → {spectra_fd}")