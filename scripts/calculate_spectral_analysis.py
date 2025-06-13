import pickle
import warnings

import MDAnalysis
import numpy as np
from membrane_spectral_analysis.base import MembraneSpectralAnalysis
from tqdm.contrib.concurrent import process_map

import CS_util as util

warnings.filterwarnings("ignore")
warnings.simplefilter("ignore")

step = 2  # nm


def _calculate_spectrum(args):
    gro, traj, selection, path = args
    u = MDAnalysis.Universe(gro, str(traj), continuous=True)

    #takes the x dimensions for each box in each trajectory
    #[0]index for x in the dimensions
    dims = [u.dimensions[0] for ts in u.trajectory]
    #take the min x dimension
    min_dimension = np.min(dims)
    # mean_dimension = np.mean(dims)
    # max_dimension = np.max(dims)
    
    #tells how many bins you get when each is 2nm 
    #/10 to convert Angstrom to nm? 
    #step in the bin size in nm, in this case its set to 2 
    n_bins = int(min_dimension / 10.0 / step)  # nanometer bin spacing
    mc = MembraneSpectralAnalysis(
        u,
        select=selection,
        n_x_bins=n_bins,
        n_y_bins=n_bins,
        #first number min, second number max (n_bins * 2 * 10)
        x_range=(0, n_bins * step * 10),
        y_range=(0, n_bins * step * 10),
        #wrap = false because already centered membrane so periodic boundaries don't matter
        wrap=False,
        #interpolate so that no blank spaces 
        interpolate=True,
    ).run(verbose=True)

    with open(path / "membrane_curvature_2nm.pickle", "wb") as handle:
        pickle.dump(mc, handle, protocol=pickle.HIGHEST_PROTOCOL)


jobs = []

# Iterate over simulations to process
# for sim in util.simulations:
for sim in ['system10-CL22']:
    # print(f"Processing: {sim}")
    gro = util.analysis_path / f"{sim}/po4_only.gro"
    traj = util.analysis_path / f"{sim}/po4_all.xtc"
    # traj = [util.analysis_path / sim / f"po4_{i}.xtc" for i in range(1, 6)]

    t = (gro, traj, "name PO4 GLC", util.analysis_path / f"{sim}")
    # print(t)
    jobs.append(t)

r = process_map(_calculate_spectrum, jobs, max_workers=24)
