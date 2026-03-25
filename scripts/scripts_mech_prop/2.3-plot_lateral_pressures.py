# %% [markdown]
# # Analysis of material properties of mitochondrial membranes

# %%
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
from plot_helper import *


# %%
# # Plot styles

# %%
plot_styles = [
    ("./white_background_ctl.mplstyle", ""),
    ("./dark_background_ctl.mplstyle", "_dark"),
]


# %% [markdown]
# # Lateral Pressures

# %%
def first_cubic_np(z, lp, minz=None, maxz=None, maxiter=5000, sym: bool = True):
    """
    Compute the first moment using a cubic piecewise interpolant and Gaussian quadrature
    """
    lp = lp / 1e3  # to convert to piconewtons / nm^2

    if sym:
        if len(lp) % 2 == 1:
            s = int(np.floor(len(lp) / 2))
            bot, mid, top = np.split(lp, [s, s + 1])
            sym_top = (np.flip(bot) + top) / 2
            sym_bot = np.flip(sym_top)
            lp = np.hstack((sym_bot, mid, sym_top))
        else:
            bot, top = np.split(lp, 2)
            sym_top = (np.flip(bot) + top) / 2
            sym_bot = np.flip(sym_top)
            lp = np.hstack((sym_bot, sym_top))

    y = lp * z

    if minz is None:
        minz = min(z)
    if maxz is None:
        maxz = max(z)

    approx = interpolate.interp1d(z, y, kind="cubic")  # interpolating a function
    intg = integrate.quad(
        approx, minz, maxz, limit=maxiter
    )  # finding the integral over bounds
    return intg


def zero_cubic_np(z, lp, minz=None, maxz=None, maxiter=5000, sym: bool = True):
    """
    Compute the zeroeth moment using a cubic piecewise interpolant and Gaussian quadrature
    """
    # p = data['LP_(kPA)']/1e15 # to convert to newtons / nm^2
    lp = lp / 1e3  # to convert to piconewtons / nm^2

    if sym:
        if len(lp) % 2 == 1:
            s = int(np.floor(len(lp) / 2))
            bot, mid, top = np.split(lp, [s, s + 1])
            sym_top = (np.flip(bot) + top) / 2
            sym_bot = np.flip(sym_top)
            lp = np.hstack((sym_bot, mid, sym_top))
        else:
            bot, top = np.split(lp, 2)
            sym_top = (np.flip(bot) + top) / 2
            sym_bot = np.flip(sym_top)
            lp = np.hstack((sym_bot, sym_top))

    if minz is None:
        minz = min(z)
    if maxz is None:
        maxz = max(z)

    approx = interpolate.interp1d(z, lp, kind="cubic")  # interpolating a function
    intg = integrate.quad(
        approx, minz, maxz, limit=maxiter
    )  # finding the integral over bounds
    return intg


def mean_squared_deviation_np(data: npt.ArrayLike) -> float:
    """
    Compute the mean squared deviation of the data
    """
    return sum(data**2) / (data.size - 1)


def max_difference(a: npt.ArrayLike, b: npt.ArrayLike):
    """
    Get the max difference between two equal sized arrays
    """
    if a.size != b.size:
        raise RuntimeError("a and b must be same sized arrays")
    diff = np.abs(a - b)
    return np.amax(diff)


def reject_outliers(data, m=4.5):
    d = np.abs(data - np.median(data))
    mdev = np.median(d)
    s = d / mdev if mdev else np.zeros(len(d))
    return data[s < m]

# %%
# # Compute lateral pressures

# %%
from LStensor import LStensor
frames = 80000

# Override and recompute even if spectra pickle exists
lp_compute_override = False

lp_fd = util.analysis_path / "lp.pickle"

if lp_fd.exists() and not lp_compute_override:
    # LOAD LP pickle
    with open(lp_fd, "rb") as handle:
        lateral_pressure = pickle.load(handle)
    print("Loaded LP from cache")

else:
    lateral_pressure = {}

    for sim in util.simulations:
        fd = Path(util.analysis_path / f"{sim}_small/stress_calc/frames/frame0.dat0")
        field = LStensor(2)
        field.g_loaddata(files=[fd], bAvg="avg")

        # stress_tensor = np.empty((20000, field.nz, 9))            # Sxx Sxy Sxz Syx Syy Syz Szx Szy Szz  9 components of the stress tensor
        lateral_pressure[sim] = np.empty((frames, field.nz, 3))      # pN, lp, z 3 components of the lateral pressure

        # 0-80000 frames in each trajectory
        
        for i, j in enumerate(range(1, frames+1)):
            fd = Path(
                util.analysis_path / f"{sim}_small/stress_calc/frames/frame{j}.dat0"
            )
            field = LStensor(2)
            field.g_loaddata(files=[fd], bAvg="avg")
            stress_tensor = field.data_grid * 100  # Convert to kPa from 10^5 Pa
            # Sxx Sxy Sxz Syx Syy Syz Szx Szy Szz
            # 0               4               8

            pXY = -0.5 * (stress_tensor[:, 0] + stress_tensor[:, 4]).reshape(-1, 1)
            pN = (-stress_tensor[:, 8]).reshape(-1, 1)
            lp = pXY - pN
            z = (
                np.arange(field.nz) * field.dz - (field.nz - 1) * field.dz / 2
            ).reshape(-1, 1)
            lateral_pressure[sim][i] = np.hstack((pN, lp, z))

    # WRITE LP TO PICKLE
    with open(lp_fd, "wb") as handle:
        pickle.dump(lateral_pressure, handle, protocol=pickle.HIGHEST_PROTOCOL)

        # 0-20000 frames in each trajectory
        for i, j in enumerate(range(1, frames+1)):
            fd = Path(util.analysis_path / f"{sim}/stress_calc/frames/frame{j}.dat0")
            field = LStensor(2)
            field.g_loaddata(files=[fd], bAvg="avg")
            stress_tensor = field.data_grid * 100  # Convert to kPa from 10^5 Pa
            # Sxx Sxy Sxz Syx Syy Syz Szx Szy Szz
            # 0               4               8

            pXY = -0.5 * (stress_tensor[:, 0] + stress_tensor[:, 4]).reshape(-1, 1)
            pN = (-stress_tensor[:, 8]).reshape(-1, 1)
            lp = pXY - pN
            z = (
                np.arange(field.nz) * field.dz - (field.nz - 1) * field.dz / 2
            ).reshape(-1, 1)

    # WRITE LP TO PICKLE
            

# # %%
# # # Plot lateral pressures for only one simulation

# # %%
# show_figs = False
# curr_fig_path = Path("Figures")
# curr_fig_path.mkdir(parents=True, exist_ok=True)

# sim = "6"         # util.simulations[5]  # Choose which simulation to plot

# k = 1 # Number of sections to split data into

# for style, style_ext in plot_styles:
#     with plt.style.context(style):
#         if style_ext:
#             ecolor = "white"
#         else:
#             ecolor = "black"

#         fig, ax = plt.subplots(
#             1,
#             1,
#             figsize=(3, 3),
#         )
    
#         ax.axhline(0, linestyle="--", color=ecolor)
#         data = np.mean(lateral_pressure[sim], axis=0)

#         # for data in split_data:
#         z = data[:, 2]

#         ax.plot(
#             data[:, 0] * 0.01,
#             z,
#             label="Normal pressure",
#             linewidth=NORMAL_LINE,
#             linestyle="-",
#             color="k",
#         )

#         lateral = data[:, 1] * 0.01  # bar

#         # Symmetrizing
#         if len(lateral) % 2 == 1:
#             s = int(np.floor(len(lateral) / 2))
#             bot, mid, top = np.split(lateral, [s, s + 1])
#             sym_top = (np.flip(bot) + top) / 2
#             sym_bot = np.flip(sym_top)
#             sym_lp = np.hstack((sym_bot, mid, sym_top))
#         else:
#             bot, top = np.split(lateral, 2)
#             sym_top = (np.flip(bot) + top) / 2
#             sym_bot = np.flip(sym_top)
#             sym_lp = np.hstack((sym_bot, sym_top))

#         ax.fill_betweenx(z, sym_lp, 0, label="Lateral Pressure", alpha=0.4)

#         ax.set_ylim(-4, 4)
#         ax.set_xlabel("LP (bar)")
#         ax.set_ylabel("Z (nm)")

#         plt.tight_layout()

#         save_fig(fig, curr_fig_path / f"stress{sim}_{style_ext}")

#         if show_figs:
#             plt.show()
#         fig.clear()
#         plt.close(fig)


# %%
# # Plot lateral pressures for all simulations in sims

# %%
show_figs = False
curr_fig_path = Path("Figures")
curr_fig_path.mkdir(parents=True, exist_ok=True)
sims = util.simulations       # util.simulations  

name_map = {
    "1": "1",
    "2": "2",
    "3": "3",
    "4": "4",
    "5": "CL10",
    "6": "CL11",
    "7": "TOCL",
    "8": "MLCL",
    "9": "POCL",
    "10": "MLC1",
    "11": "MLC2",
    "12": "12",
    "13": "13",
    "14": "14",
    "15": "15"
}

k = len(sims) # Number of sections to split data into

for style, style_ext in plot_styles:
    with plt.style.context(style):
        if style_ext:
            ecolor = "white"
        else:
            ecolor = "black"


        fig, ax = plt.subplots(
            1, len(sims), figsize=(24, 8), sharex=True, sharey=True
        )
        for ax_index, sim in enumerate(sims):

            ax[ax_index].axhline(0, linestyle="--", color=ecolor)
            data = np.mean(lateral_pressure[sim], axis=0)

            # for data in split_data:
            z = data[:, 2]

            ax[ax_index].plot(
                data[:, 0] * 0.01,
                z,
                label="Normal Stress",
                linewidth=NORMAL_LINE,
                linestyle="-",
                color="k",
            )

            lateral = data[:, 1] * 0.01  # bar

            # Symmetrizing
            if len(lateral) % 2 == 1:
                s = int(np.floor(len(lateral) / 2))
                bot, mid, top = np.split(lateral, [s, s + 1])
                sym_top = (np.flip(bot) + top) / 2
                sym_bot = np.flip(sym_top)
                sym_lp = np.hstack((sym_bot, mid, sym_top))
            else:
                bot, top = np.split(lateral, 2)
                sym_top = (np.flip(bot) + top) / 2
                sym_bot = np.flip(sym_top)
                sym_lp = np.hstack((sym_bot, sym_top))

            ax[ax_index].fill_betweenx(z, sym_lp, 0, label="Lateral Pressure", alpha=0.4)

            ax[ax_index].set_ylim(-4, 4)
            ax[ax_index].set_xlabel("LP (bar)")
            ax[ax_index].set_title(name_map[str(sim)])
            if ax_index == 0:
                ax[ax_index].set_ylabel("Z (nm)")

        plt.legend()    
        plt.tight_layout()

        save_fig(fig, curr_fig_path / f"stress{style_ext}")
        
        if show_figs:
            plt.show()
        fig.clear()
        plt.close(fig)


# %%
# # Plot first moment integrands for all simulations in sims

# %%
show_figs = False
curr_fig_path = Path("Figures")
curr_fig_path.mkdir(parents=True, exist_ok=True)
sims = util.simulations  

name_map = {
    "1": "1",
    "2": "2",
    "3": "3",
    "4": "4",
    "5": "CL10",
    "6": "CL11",
    "7": "TOCL",
    "8": "MLCL",
    "9": "POCL",
    "10": "MLC1",
    "11": "MLC2",
    "12": "12",
    "13": "13",
    "14": "14",
    "15": "15"
}

for style, style_ext in plot_styles:
    with plt.style.context(style):
        if style_ext:
            ecolor = "white"
        else:
            ecolor = "black"

        fig, ax = plt.subplots(1, len(sims), figsize=(24, 8), sharex=True, sharey=True)
        for ax_index, sim in enumerate(sims):
            
            ax[ax_index].axhline(0, linestyle="--", color=ecolor)
            data = np.mean(lateral_pressure[sim], axis=0)
            z = data[:, 2]

            lateral = data[:, 1] / 1e3  # pN/nm^2
            # Symmetrizing
            if len(lateral) % 2 == 1:
                s = int(np.floor(len(lateral) / 2))
                bot, mid, top = np.split(lateral, [s, s + 1])
                sym_top = (np.flip(bot) + top) / 2
                sym_bot = np.flip(sym_top)
                sym_lp = np.hstack((sym_bot, mid, sym_top))
            else:
                bot, top = np.split(lateral, 2)
                sym_top = (np.flip(bot) + top) / 2
                sym_bot = np.flip(sym_top)
                sym_lp = np.hstack((sym_bot, sym_top))

            ax[ax_index].fill_betweenx(z, z * sym_lp, 0, label="Lateral Stress", alpha=0.4)

            ax[ax_index].set_ylim(-4, 4)
            ax[ax_index].set_xlabel("z L_p (pN/nm)")
            ax[ax_index].set_title(name_map[str(sim)], rotation=45) 
            # ax[ax_index].set_title(f"{util.simulations[sim]}", rotation=45)
            if ax_index == 0:
                ax[ax_index].set_ylabel("Z (nm)")

        plt.tight_layout()

        save_fig(fig, curr_fig_path / f"first_mom_integrand{style_ext}")

        if show_figs:
            plt.show()
        fig.clear()
        plt.close(fig)

# %%
# # Compute first moment cubic fits for all simulations in sims

# %%
show_figs = False

sims = util.simulations  

name_map = {
    "1": "1",
    "2": "2",
    "3": "3",
    "4": "4",
    "5": "CL10",
    "6": "CL11",
    "7": "TOCL",
    "8": "MLCL",
    "9": "POCL",
    "10": "MLC1",
    "11": "MLC2",
    "12": "12",
    "13": "13",
    "14": "14",
    "15": "15"
}

k = len(sims) # Number of sections to split data into

f_cubic_dat = {}

for sim in sims:
    sim_key = f"{sim}"
    k_fold_data = np.array_split(lateral_pressure[int(sim_key)], k, axis=0)

    data = []
    for split in k_fold_data:

        data.append(np.mean(split, axis=0))

    fcd = np.zeros(k)
    for i, d in enumerate(data):
        z = d[:, 2]
        lateral = d[:, 1]

        # Symmetrizing
        if len(lateral) % 2 == 1:
            s = int(np.floor(len(lateral) / 2))
            bot, mid, top = np.split(lateral, [s, s + 1])
            sym_top = (np.flip(bot) + top) / 2
            sym_bot = np.flip(sym_top)
            sym_lp = np.hstack((sym_bot, mid, sym_top))
        else:
            bot, top = np.split(lateral, 2)
            sym_top = (np.flip(bot) + top) / 2
            sym_bot = np.flip(sym_top)
            sym_lp = np.hstack((sym_bot, sym_top))

        fcd[i] = (
            first_cubic_np(z, sym_lp, maxz=0)[0] - first_cubic_np(z, sym_lp, minz=0)[0]
        ) / 2
    f_cubic_dat[int(sim_key)] = (np.mean(fcd), np.std(fcd))
    print(sim, fcd, f_cubic_dat[sim])


# %%
# # Helper functions
def lighten_color(color, amount=0.5):
    """
    Lightens the given color by multiplying (1-luminosity) by the given amount.
    Input can be matplotlib color string, hex string, or RGB tuple.

    Examples:
    >> lighten_color('g', 0.3)
    >> lighten_color('#F034A3', 0.6)
    >> lighten_color((.3,.55,.1), 0.5)
    """
    import matplotlib.colors as mc
    import colorsys

    try:
        c = mc.cnames[color]
    except:
        c = color
    c = colorsys.rgb_to_hls(*mc.to_rgb(c))
    return colorsys.hls_to_rgb(c[0], 1 - amount * (1 - c[1]), c[2])


pal = sns.color_palette("colorblind")
bar_props = [
    (1, 1, None),
    (3, 1, None),
    (2, 1.1, None),
    (2, 0.95, "///"),
]

# %%
# # Print first moment cubic fit results and bending rigidities

# %%
sims = util.simulations  

name_map = {
    1: "1",
    2: "2",
    3: "3",
    4: "4",
    5: "CL10",
    6: "CL11",
    7: "TOCL",
    8: "MLCL",
    9: "POCL",
    10: "MLC1",
    11: "MLC2",
    12: "12",
    13: "13",
    14: "14",
    15: "15"
}

for sim in range(len(sims)):
    print(
        f"{sim}	{f_cubic_dat[sims[sim]][0]}	{f_cubic_dat[sims[sim]][1]}"
    )

kc_mean_std = np.load("kc_mean_std.npy", allow_pickle=True).item()
print(kc_mean_std)



# %%
# # Compute spontaneous curvatures for all simulations in sims

# %%

c0 = {}
one_over_c0 = {}

sims = util.simulations


for sim in range(1, 16):

    value = f_cubic_dat[sim][0] / (kc_mean_std[sim][0] * 4.18336647 / 2)
    error = (
        np.sqrt(
            (f_cubic_dat[sim][1] / f_cubic_dat[sim][0]) ** 2
            + ((kc_mean_std[sim][1] / 2) / (kc_mean_std[sim][0] / 2)) ** 2
        )
        * value
    )

    c0[sim] = (value, error)

    one_over_c0[sim] = (1 / value, error / value / value)

    print(
        f"System {sim} c0: {value: 0.3f} +/- {error:0.3f} nm^-1; {1 / value} +/- {error/value/value} nm"
    )


# %%
# # Plot spontaneous curvatures

# %%
show_figs = False
curr_fig_path = Path("Figures")
curr_fig_path.mkdir(parents=True, exist_ok=True)
sims = util.simulations  

name_map = {
    1: "1",
    2: "2",
    3: "3",
    4: "4",
    5: "CL10",
    6: "CL11",
    7: "TOCL",
    8: "MLCL",
    9: "POCL",
    10: "MLC1",
    11: "MLC2",
    12: "12",
    13: "13",
    14: "14",
    15: "15"
}

for style, style_ext in plot_styles:
    with plt.style.context(style):
        if style_ext:
            ecolor = "white"
        else:
            ecolor = "black"

    systems = list(c0.keys())

    values_A = [-c0[s][0] * 0.1 for s in systems]   # negative so bars go downward
    errors_A = [c0[s][1] * 0.1 for s in systems]    # convert nm⁻¹ → Å⁻¹


    fig, ax = plt.subplots(figsize=(10, 6))

    ax.bar(
        systems,
        values_A,
        yerr=errors_A,
        color="gray",
        ecolor="black",
    )

    # Zero line
    ax.axhline(0, color="black", linewidth=1.5)

    # Labels
    ax.set_ylabel(r"-c$_0$ (Å$^{-1}$)")
    ax.set_xlabel("System")

    # Make x‑axis ticks the system names
    ax.set_xticks(systems)
    ax.set_xticklabels([str(s) for s in systems], rotation=45)

    # Clean look
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()
    save_fig(fig, curr_fig_path / "spontaneous_curvature_Angstrom")
    plt.close(fig)
   

        # fig, ax = plt.subplots(1, len(sims), figsize=(10, 5))

        # for i, sim_key in enumerate(sims):
        #     ax[i].barh(
        #     sim_key,
        #     one_over_c0[sim_key][0],
        #     xerr=one_over_c0[sim_key][1],
        #     color="gray",
        #     ecolor=ecolor,
        #     # height=0.8,
        #     )

        # # ax[7].barh(
        # #     "7", one_over_c0[7][0], xerr=one_over_c0[7][1], color=pal[1], ecolor=ecolor,height=0.8
        # # )

        # # ax[8].barh(
        # #     "8", one_over_c0[8][0], xerr=one_over_c0[8][1], color=pal[3], ecolor=ecolor,height=0.8
        # # )

        #     # ax[0].set_xlabel(r"-1/c0 (nm)")
        #     # ax[i].set_ylabel(f"System{sim}")

        #     # ax[i].spines["top"].set_visible(False)
        #     # ax[i].spines["right"].set_visible(False)
        #     # ax[i].spines["left"].set_visible(False)

        # # fig.xlabel(r"-1/c0 (nm)")
        # fig.tight_layout()

        # save_fig(fig, curr_fig_path / f"spontaneous_curvature{style_ext}")
        # if show_figs:
        #     plt.show()

        # fig.clear()
        # plt.close(fig)
