# %% [markdown]
# # Analysis of material properties of mitochondrial membranes

# %% [markdown]
# ## Loading and setup

# %%
# %load_ext autoreload


# %%
# %matplotlib inline
# %autoreload 1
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

# %aimport util
import CS_util as util
#python script 
from plot_helper import *


# %%
plot_styles = [
    ("./white_background_ctl.mplstyle", ""),
    ("./dark_background_ctl.mplstyle", "_dark"),
]

############################
#radial averaging functions#
############################

# %%
def radial_averaging(power2D, mc, min_bin=0.001, max_bin=1, bin_width=0.001):
    """
    Radially average the power spectrum to obtain values. Notably the natural freqeuncy unit
    of this function is A^-1.

    Args:
        power2D (numpy.array((N,N))): Power spectrum
        mc (_type_): Membrane curvature object with metadata
        min_bin (float, optional): Minimum bin value. Defaults to 0.001.
        max_bin (int, optional): Maximum bin value. Defaults to 1.
        bin_width (float, optional): Bin width. Defaults to 0.001.

    Returns:
        tuple: Binned power spectra
    """
    x, y = np.meshgrid(mc["qx"], mc["qy"])  # A^-1
    r = np.sqrt(x**2 + y**2)
    bins = np.arange(min_bin, max_bin, bin_width)

    digitized = np.digitize(r, bins)
    bc = np.array(
        [
            r[digitized == i].mean() if np.count_nonzero(digitized == i) else np.nan
            for i in range(1, len(bins))
        ]
    )
    bm = np.array(
        [
            (
                power2D[digitized == i].mean()
                if np.count_nonzero(digitized == i)
                else np.nan
            )
            for i in range(1, len(bins))
        ]
    )

    bin_centers = bc[np.isfinite(bm)]
    bin_means = bm[np.isfinite(bm)]

    return np.column_stack((bin_centers, bin_means, bin_centers**4 * bin_means))


def radial_averaging_series(power2D, mc, min_bin=0.001, max_bin=1, bin_width=0.001):
    """
    Perform radial averaging over multiple frames in a time series.

    Radially average the power spectrum to obtain values. Notably the natural freqeuncy unit
    of this function is A^-1.

    Args:
        power2D (numpy.array((M,N,N))): Power spectrum
        mc (_type_): Membrane curvature object with metadata
        min_bin (float, optional): Minimum bin value. Defaults to 0.001.
        max_bin (int, optional): Maximum bin value. Defaults to 1.
        bin_width (float, optional): Bin width. Defaults to 0.001.

    Returns:
        tuple: Binned power spectra
    """

    if not len(power2D.shape) == 3:
        raise RuntimeError("Expected time series of 2D power")

    x, y = np.meshgrid(mc["qx"], mc["qy"])  # A^-1
    r = np.sqrt(x**2 + y**2)
    bins = np.arange(min_bin, max_bin, bin_width)

    digitized = np.digitize(r, bins)
    bc = np.array(
        [
            r[digitized == i].mean() if np.count_nonzero(digitized == i) else np.nan
            for i in range(1, len(bins))
        ]
    )

    first_iter = True

    spectra = None

    for i, frame in tqdm(enumerate(power2D), total=len(power2D)):
        bm = np.array(
            [
                (
                    frame[digitized == i].mean()
                    if np.count_nonzero(digitized == i)
                    else np.nan
                )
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


# %% [markdown]
# ## Defining Statistical Inefficiency

# %% [markdown]
# Given a sequence of measurements $A_i$ sampled from a timeseries, we must investigate the degree of correlation to estimate the sampling error. We estimate the error by quantifying the statistical inefficiency.
#
# We start by computing the block averaged values, $\langle A\rangle_b$ over a range of block lengths $t_b$,
# $$\langle A\rangle_b = \frac{1}{t_b} \sum_{i=1}^{t_b} A_i.$$
#
# As the number of steps increases, we expect that the block averages become uncorrelated. The variance of block averages $\sigma^2(\langle A\rangle_b)$,
# $$\sigma^2(\langle A\rangle_b) = \frac{1}{n_b}\sum_{b=1}^{n_b} (\langle A\rangle_b - \langle A_i\rangle)^2,$$
# becomes inversely proportional to $t_b$ as the block averages become uncorrelated.
#
# At the uncorrelated limit, the statistical inefficiency is given by,
# $$ s = \lim_{t_b\rightarrow \infty} \frac{t_b \sigma^2(\langle A\rangle_b)}{\sigma^2(A)}.$$
#
# The 'true' standard deviation of the average value is then related to the traditional standard deviation by,
# $$\sigma_{\langle A\rangle} \approx \sigma \sqrt{\frac{s}{M}}.$$

# %% [markdown]
# ## Setting up parametric error analysis

# %% [markdown]
# Given a sequence of evenly space measurements ${X_1, X_2,\ldots, X_T}$ along a trajectory, the sample mean $m_X$ and sample variance $s^2_X$ is given by
#
# $$m_X = \frac{1}{T} \sum_{i=1}^{T}X_i,$$
# $$s^2_X = \frac{1}{T-1}\sum_{i=1}^{T}(X_i - m_X)^2.$$
#
# The error of the mean can be estimated using $\delta X = s_X / \sqrt{T}$ if the data are uncorrelated. Since the measurements are sampled from a dynamical trajectory, there is no guarantee that there is no correlation.
#

# %% [markdown]
# ## Kc Bending Modulus

# %%
kc_low_q = 0.4 / 10  # A^-1


def fit_kc_from_power(
    power2D, mc=None, threshold=0.03, min_bin=0.001, max_bin=1, bin_width=0.001
):
    spectra = radial_averaging(
        power2D, mc, min_bin=min_bin, max_bin=max_bin, bin_width=bin_width
    )
    mask = spectra[:, 0] < threshold
    spectra_cut = spectra[mask, :]

    return 1.0 / spectra_cut[:, 2].mean()


# %% [markdown]
# ### Block analysis of Fourier modes

# %%
# Override and recompute even if spectra pickle exists
##################################
#creating spectra for each system#
##################################
spectra_compute_override = False

suffix = "_2nm"


spectra_fd = util.analysis_path / 'system10-CL22' /("spectra" + suffix + ".pickle")

if spectra_fd.exists() and not spectra_compute_override:
    # LOAD SPECTRA PICKLE
    with open(spectra_fd, "rb") as handle:
        spectra = pickle.load(handle)
    print("Loaded spectra from cache!")
else:
    # Generate this using non_interactive_radial averaging
    with open("mc_noobject" + suffix + ".pickle", "rb") as handle:
        mc = pickle.load(handle)

    def compute_spectra(sim):
        return sim, radial_averaging_series(
            # mc[sim]["height_power_spectrum"][1000:10000,:,:],
            #this is the power2D
            mc[sim]["height_power_spectrum"],
            mc[sim],
            min_bin=0.001,
            max_bin=1,
            bin_width=0.001,
        )

    spectra = dict(map(compute_spectra, ['system10-CL22']))
    

    # WRITE SPECTRA TO PICKLE
    with open(spectra_fd, "wb") as handle:
        pickle.dump(spectra, handle, protocol=pickle.HIGHEST_PROTOCOL)

# POPULATE q^4*h_q
qfour_spectra = {}
for sim in ['system10-CL22']:
    qfour_spectra[sim] = np.power(spectra[sim][0], 4) * spectra[sim][1]


# %% [markdown]
# #### Timeseries of wavenumbers

# %%
########
#plot1 #
########

show_figs = False
show_figs = False
curr_fig_path = Path("Figures/power_timeseries")
curr_fig_path.mkdir(parents=True, exist_ok=True)

## PLOT HEIGHT POWER TIMESERIES
for sim in ['system10-CL22']:
    for style, style_ext in plot_styles:
        with plt.style.context(style):
            fig, ax = plt.subplots(1, 1, figsize=(3, 3))  # sharex=True,

            for i in range(0, 4):
                ax.plot(
                    range(len(spectra[sim][1][:, i])),
                    spectra[sim][1][:, i],
                    linewidth= 1.5,
                    label=f"q{i}",
                )

                # plot q^4*h_q instead
                # ax.plot(
                #     range(len(spectra[sim][1][:, i])),
                #     np.power(spectra[sim][0][i],4)*spectra[sim][1][:, i],
                #     linewidth=NORMAL_LINE,
                #     label=f"q{i}",
                # )

            ax.set_xlabel(r"Frame")
            ax.set_ylabel(r"Power Spectrum $\langle|h_q|\rangle^2$ (nm$^{4}$)")
            ax.set_title(r"100% system10 CL22")

            ax.legend(loc="upper right")

            fig.tight_layout()
            #save_fig() comes from the python script plot_helper.py
            save_fig(
                fig,
                curr_fig_path
                / f"system10_CL22_100%_power_timeseries{style_ext}",
            )

            if show_figs:
                plt.show()

            fig.clear()
            plt.close(fig)
