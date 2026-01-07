import pickle
import warnings
import MemAnalysis as ma
# from MemAnalysis.analysis import MembraneSpectralAnalysis # To do this I need to add the analysis submodule to MemAnalysis/__init__.py
import MDAnalysis
import numpy as np
# from membrane_spectral_analysis.base import MembraneSpectralAnalysis
from tqdm.contrib.concurrent import process_map

import util

# warnings.filterwarnings("ignore")
# warnings.simplefilter("ignore")

step = 2  # nm


def _calculate_spectrum(args):
    u, selection, path = args

    dims = [u.dimensions[0] for ts in u.trajectory]
    min_dimension = np.min(dims)
    # mean_dimension = np.mean(dims)
    # max_dimension = np.max(dims)

    n_bins = int(min_dimension / 10.0 / step)  # nanometer bin spacing
    mc = ma.MembraneSpectralAnalysis(
        u,
        select=selection,
        n_x_bins=n_bins,
        n_y_bins=n_bins,
        x_range=(0, n_bins * step * 10),
        y_range=(0, n_bins * step * 10),
        wrap=False,
        interpolate=True,
    ).run(verbose=True)

    with open(path / "membrane_curvature_2nm.pickle", "wb") as handle:
        pickle.dump(mc, handle, protocol=pickle.HIGHEST_PROTOCOL)


jobs = []

# Iterate over simulations to process
# for sim in util.simulations:
if __name__ == "__main__":
    for sim in ['2','3','4','5','6','7','8']:
        # print(f"Processing: {sim}")
        
        gro = util.analysis_path / f"{sim}/headgroups.gro"
        print(gro)
        traj = util.analysis_path / f"{sim}/headgroups.xtc"
        print(traj)
        u = MDAnalysis.Universe(gro, traj, continuous=True)

        # traj = [util.analysis_path / sim / f"po4_{i}.xtc" for i in range(1, 6)]
        t = (u, "name PO4 PO41 PO42 GL0", util.analysis_path / f"{sim}")
        # t = (gro, traj, "name PO4 GL0", util.analysis_path / f"{sim}")
        # print(t)
        jobs.append(t)

    # _calculate_spectrum(jobs[0])

    r = process_map(_calculate_spectrum, jobs, max_workers=24)
