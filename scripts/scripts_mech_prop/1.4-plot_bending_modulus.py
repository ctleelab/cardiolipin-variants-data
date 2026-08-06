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

# ============================================================
# OUTPUT BASE PATH — ALL files will be saved here
# ============================================================
OUTPUT_BASE = Path("/scratch/local/montsecampa/cardiolipin-variants-data/.pixi/analysis-ENLACE")
OUTPUT_BASE.mkdir(parents=True, exist_ok=True)

# %%
plot_styles = [
    ("./white_background_ctl.mplstyle", ""),
]

topology_files = {
    1: "TLCL.top",
    2: "TCL1.top",
    3: "TCL2.top",
}

# %%
def radial_averaging(power2D, mc, min_bin=0.001, max_bin=1, bin_width=0.001):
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


def count_residues(u):
    count_dict = {}
    for residue in u.residues:
        if residue.resname not in count_dict:
            count_dict[residue.resname] = 1
        else:
            count_dict[residue.resname] += 1
    return count_dict


# %% [markdown]
# ### System information

def get_compositions(sim):
    top = util.sim_path / str(sim) / topology_files[sim]
    raw_composition = {}
    with open(top, "r") as fd:
        molecules_flag = False
        for line in fd:
            if molecules_flag:
                line = line.split(";")[0]
                if line:
                    r, n = line.split()
                    if r in raw_composition:
                        raw_composition[r] += int(n)
                    else:
                        raw_composition[r] = int(n)
            else:
                if "[ molecules ]" in line:
                    molecules_flag = True
    total_lipids = 0
    for lipid in util.lipid_names:
        if lipid in raw_composition:
            total_lipids += raw_composition[lipid]
    normed_composition = {}
    s = ""
    for lipid in util.lipid_names:
        if lipid in raw_composition:
            s += f"{lipid}: {raw_composition[lipid]/total_lipids:0.2f}; "
            normed_composition[lipid] = raw_composition[lipid] / total_lipids
        else:
            s += f"{lipid}: {0:0.2f}; "
            normed_composition[lipid] = 0
    return sim, raw_composition, normed_composition, s

result = map(get_compositions, util.simulations)

compositions = {}
for sim, raw, normed, s in result:
    print(f"    {raw}")
    compositions[sim, "raw_composition"] = raw
    compositions[sim, "normed_composition"] = normed

order = ["TLCL", "TCL1", "TCL2", "W", "NA", "CL"]

for sim in util.simulations:
    composition = compositions[sim, "raw_composition"]
    temp_str = f"System {util.simulations} & "
    for moltype in order:
        if moltype in composition:
            temp_str += f"& {composition[moltype]} "
        else:
            temp_str += "& 0 "
    temp_str += "\\\\"
    print(temp_str)


# %% [markdown]
# ## Kc Bending Modulus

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


# %%
spectra_compute_override = True
suffix = "_2nm"

# ---- SPECTRA PICKLE → OUTPUT_BASE ----
spectra_fd = OUTPUT_BASE / ("spectra" + suffix + ".pickle")
if spectra_fd.exists() and not spectra_compute_override:
    with open(spectra_fd, "rb") as handle:
        spectra = pickle.load(handle)
    print("Loaded spectra from cache!")
else:
    with open(OUTPUT_BASE / ("mc_noobject" + suffix + ".pickle"), "rb") as handle:
        mc = pickle.load(handle)

    def compute_spectra(sim):
        return sim, radial_averaging_series(
            mc[sim]["height_power_spectrum"],
            mc[sim],
            min_bin=0.001,
            max_bin=1,
            bin_width=0.001,
        )

    spectra = dict(map(compute_spectra, util.simulations))

    # ---- SAVE SPECTRA PICKLE → OUTPUT_BASE ----
    with open(spectra_fd, "wb") as handle:
        pickle.dump(spectra, handle, protocol=pickle.HIGHEST_PROTOCOL)
    print(f"Saved: {spectra_fd}")

qfour_spectra = {}
for sim in util.simulations:
    qfour_spectra[sim] = np.power(spectra[sim][0], 4) * spectra[sim][1]


# ---- FIGURES: power_timeseries → OUTPUT_BASE/Figures/power_timeseries ----
show_figs = False
curr_fig_path = OUTPUT_BASE / "Figures/power_timeseries"
curr_fig_path.mkdir(parents=True, exist_ok=True)

for sim in util.simulations:
    for style, style_ext in plot_styles:
        with plt.style.context(style):
            fig, ax = plt.subplots(1, 1, figsize=(3, 3))
            for i in range(0, 4):
                ax.plot(
                    range(len(spectra[sim][1][:, i])),
                    spectra[sim][1][:, i],
                    linewidth=NORMAL_LINE,
                    label=f"q{i}",
                )
            ax.set_xlabel(r"Frame")
            ax.set_ylabel(r"Power Spectrum $\langle|h_q|\rangle^2$ (nm$^{4}$)")
            ax.set_title(f"{sim}")
            ax.legend(loc="upper right")
            fig.tight_layout()
            save_fig(fig, curr_fig_path / f"{sim}_power_timeseries{style_ext}")
            if show_figs:
                plt.show()
            fig.clear()
            plt.close(fig)


# ---- FIGURES: amplitude_si → OUTPUT_BASE/Figures/amplitude_si ----
show_figs = False
curr_fig_path = OUTPUT_BASE / "Figures/amplitude_si"
curr_fig_path.mkdir(parents=True, exist_ok=True)

discarded = 10
max_q = 4
discards = np.arange(0, 60, discarded)
blocks = np.arange(1, 2**8 + 1, 1)
cmap = mpl.cm.get_cmap("viridis")

for sim in util.simulations:
    for q in range(0, max_q):
        for style, style_ext in plot_styles:
            with plt.style.context(style):
                fig, ax = plt.subplots(1, 1, figsize=(3, 3))
                c = cmap(np.linspace(0, 1, len(discards)))
                _, _, si = util.statistical_inefficiency(
                    qfour_spectra[sim][:, q], blocks, discards
                )
                for d, discard in enumerate(discards):
                    ax.plot(blocks, si[d], color=c[d], linewidth=NORMAL_LINE, label=f"{100-discard}%")
                ax.set_xlabel(r"Blocks")
                ax.set_ylabel(r"Statistical inefficiency")
                ax.set_title(f"{sim}")
                ax.legend(loc="upper left")
                fig.tight_layout()
                save_fig(fig, curr_fig_path / f"{sim}_q4Hq{q}{style_ext}")
                if show_figs:
                    plt.show()
                fig.clear()
                plt.close(fig)

discarded = 10


def correlation_time_sqrt(b, tau):
    ct = np.exp(-1 / tau)
    cb = np.exp(-b / tau)
    return np.sqrt((1 + ct) / (1 - ct) - (2 * ct) / b * (1 - cb) / np.power(1 - ct, 2))


def correlation_time(b, tau):
    ct = np.exp(-1 / tau)
    cb = np.exp(-b / tau)
    return (1 + ct) / (1 - ct) - (2 * ct) / b * (1 - cb) / np.power(1 - ct, 2)


max_q_dict = {}
blocks = np.arange(1, 2**9 + 1, 1)
block_var = {}
lp_block_sem = {}
block_mean = {}

for sim in util.simulations:
    max_q = sum(spectra[sim][0] < kc_low_q)
    max_q_dict[sim] = max_q
    block_mean[sim] = np.zeros((max_q, len(blocks)))
    block_var[sim] = np.zeros((max_q, len(blocks)))
    lp_block_sem[sim] = np.zeros((max_q, len(blocks)))
    low_q_data = qfour_spectra[sim][:, 0:max_q]
    _, remainder = np.split(low_q_data, [int(discarded / 100 * len(low_q_data))])
    block_mean[sim] = util.nd_block_average(remainder, axis=0, func=np.mean, blocks=blocks)
    block_var[sim] = util.nd_block_average(remainder, axis=0, func=partial(np.var, ddof=1), blocks=blocks)
    lp_block_sem[sim] = util.nd_block_average(remainder, axis=0, func=partial(stats.sem, ddof=1), blocks=blocks)


# ---- FIGURES: kc_block_error → OUTPUT_BASE/Figures/kc_block_error ----
show_figs = False
curr_fig_path = OUTPUT_BASE / "Figures/kc_block_error"
curr_fig_path.mkdir(parents=True, exist_ok=True)

corrected_mean_sem = {}

for sim in util.simulations:
    for style, style_ext in plot_styles:
        with plt.style.context(style):
            fig, ax = plt.subplots(1, 1, figsize=(3, 3))
            corrected_mean_sem[sim] = np.empty((2, max_q_dict[sim]))
            for q in range(0, max_q_dict[sim]):
                corrected_mean_sem[sim][0, q] = block_mean[sim][q][0]
                blocked_sem = lp_block_sem[sim][q]
                popt, pcov = curve_fit(correlation_time_sqrt, blocks, blocked_sem / blocked_sem[0])
                corrected_mean_sem[sim][1, q] = blocked_sem[0] * np.sqrt(2 * popt[0])
                ax.plot(np.log2(blocks), blocked_sem / blocked_sem[0], linewidth=NORMAL_LINE, label=f"q{q}", color=sns.color_palette("colorblind")[q], linestyle=":")
                ax.plot(np.log2(blocks), [correlation_time_sqrt(block, popt) for block in blocks], linewidth=NORMAL_LINE, color=sns.color_palette("colorblind")[q])
            ax.set_xlabel(r"$log_2$(block)")
            ax.set_ylabel(r"$\delta X_b/\delta X_1$")
            ax.set_title(f"{sim}")
            ax.legend(loc="upper left")
            fig.tight_layout()
            save_fig(fig, curr_fig_path / f"{sim}_block_error{style_ext}")
            if show_figs:
                plt.show()
            fig.clear()
            plt.close(fig)

# ---- NUMPY → OUTPUT_BASE ----
np.save(OUTPUT_BASE / "corrected_mean_sem.npy", corrected_mean_sem)
print(f"Saved: {OUTPUT_BASE}/corrected_mean_sem.npy")


# ---- FIGURES: kc_distributions → OUTPUT_BASE/Figures ----
show_figs = False
curr_fig_path = OUTPUT_BASE / "Figures"
curr_fig_path.mkdir(parents=True, exist_ok=True)

cmap = mpl.cm.get_cmap("viridis")
c = cmap(np.linspace(0, 1, 21))

kc_mean_std = {}
unscaled_kc_mean_std = {}

for style, style_ext in plot_styles:
    with plt.style.context(style):
        fig, ax = plt.subplots(1, 1, figsize=(5, 4))
        for i, sim in enumerate(util.simulations):
            f_rvs = []
            for q in range(corrected_mean_sem[sim].shape[1]):
                r = stats.norm(loc=corrected_mean_sem[sim][0, q], scale=corrected_mean_sem[sim][1][q])
                f_rvs.append(r.rvs)
            boot = util.parametric_bootstrap(f_rvs, n_samples=50000)
            unscaled_kcs = 1.0 / np.mean(boot, axis=0)
            kcs = unscaled_kcs
            kc_mean_std[sim] = [np.mean(kcs), np.std(kcs)]
            unscaled_kc_mean_std[sim] = [np.mean(unscaled_kcs), np.std(unscaled_kcs)]
            print(f"sim {i+1} (old {sim}): {kc_mean_std[sim]}")
            if sim < 0:
                continue
            ax.hist(kcs, bins=50, density=True, color=c[i], label=f"{sim}")
        ax.set_xlabel(r"$K_c$ ($k_BT$)")
        ax.set_ylabel("Density")
        ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
        save_fig(fig, curr_fig_path / f"kc_distributions{style_ext}")
        if show_figs:
            plt.show()
        fig.clear()
        plt.close(fig)

# ---- NUMPY → OUTPUT_BASE ----
np.save(OUTPUT_BASE / "kc_mean_std.npy", kc_mean_std)
np.save(OUTPUT_BASE / "unscaled_kc_mean_std.npy", unscaled_kc_mean_std)
print(f"Saved: {OUTPUT_BASE}/kc_mean_std.npy")
print(f"Saved: {OUTPUT_BASE}/unscaled_kc_mean_std.npy")

kc_mean_std = np.load(OUTPUT_BASE / "kc_mean_std.npy", allow_pickle=True).item()


# ---- FIGURES: height_spectra_kc → OUTPUT_BASE/Figures/height_spectra_kc ----
show_figs = False
curr_fig_path = OUTPUT_BASE / "Figures/height_spectra_kc"
curr_fig_path.mkdir(parents=True, exist_ok=True)

max_q = 100

for _, sim in enumerate(util.simulations):
    if sim not in kc_mean_std:
        continue
    low_q_data = qfour_spectra[sim][:, 0:max_q]
    _, remainder = np.split(low_q_data, [int(discarded / 100 * len(low_q_data))])
    q = spectra[sim][0][0:max_q] * 10
    mask = q < kc_low_q * 10
    hq_mean = np.mean(remainder, axis=0)
    hq_std = np.std(remainder, axis=0)
    for style, style_ext in plot_styles:
        with plt.style.context(style):
            ecolor = "white" if style_ext else "black"
            fig, ax = plt.subplots(1, 1, figsize=(5, 4))
            ax.errorbar(q[mask], hq_mean[mask], yerr=hq_std[mask], fmt=".", markersize=3, elinewidth=THIN_LINE, ecolor="lightgray")
            ax.errorbar(q[~mask], hq_mean[~mask], yerr=hq_std[~mask], color="dimgray", fmt=".", markersize=3, elinewidth=THIN_LINE, ecolor="lightgray")
            ax.axhline(1 / kc_mean_std[sim][0], color="r")
            ax.text(0.05, 0.7, f"$K_c$ = {kc_mean_std[sim][0]:.1f} $\\pm$ {kc_mean_std[sim][1]:.1f} $k_BT$", color="r", transform=ax.transAxes)
            ax.set_ylim(0.0, 0.45)
            ax.set_xscale("log")
            ax.set_ylabel(r"$q^4 \times \mathrm{intensity}$ ($k_BT$)")
            ax.set_xlabel(r"$q$ (nm$^{-1}$)")
            fig.set_tight_layout(True)
            save_fig(fig, curr_fig_path / f"{sim}_height_spectra_kc{style_ext}")
            if show_figs:
                plt.show()
            fig.clear()
            plt.close(fig)


def lighten_color(color, amount=0.5):
    import matplotlib.colors as mc
    import colorsys
    try:
        c = mc.cnames[color]
    except:
        c = color
    c = colorsys.rgb_to_hls(*mc.to_rgb(c))
    return colorsys.hls_to_rgb(c[0], 1 - amount * (1 - c[1]), c[2])


pal = sns.color_palette("colorblind")

# ---- FIGURES: estimated_kcs → OUTPUT_BASE/Figures ----
show_figs = True
curr_fig_path = OUTPUT_BASE / "Figures"
curr_fig_path.mkdir(parents=True, exist_ok=True)

for style, style_ext in plot_styles:
    with plt.style.context(style):
        ecolor = "white" if style_ext else "black"
        fig, ax = plt.subplots(1, 1, figsize=(8, 5))
        for i in range(len(util.simulations)):
            ax.barh(str(i), kc_mean_std[util.simulations[i]][0], xerr=kc_mean_std[util.simulations[i]][1], color=pal[1], ecolor=ecolor, height=0.8)
        ax.set_xlabel(r"$K_c$ ($k_BT$)")
        ax.set_ylabel(r"System")
        ax.set_xlim(0, 25)
        ax.set_xticks(np.arange(0, 25, 5))
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_visible(False)
        fig.tight_layout()
        save_fig(fig, curr_fig_path / f"estimated_kcs{style_ext}")
        if show_figs:
            plt.show()
        fig.clear()
        plt.close(fig)

# ---- FIGURES: estimated_kcs_vertical → OUTPUT_BASE/Figures ----
for style, style_ext in plot_styles:
    with plt.style.context(style):
        ecolor = "white" if style_ext else "black"
        fig, ax = plt.subplots(1, 1, figsize=(8, 5))
        for i in range(len(util.simulations)):
            ax.bar(str(i), kc_mean_std[util.simulations[i]][0], yerr=kc_mean_std[util.simulations[i]][1], color=pal[1], ecolor=ecolor, label="mix+CL11")
        ax.set_ylabel(r"$K_c$ ($k_BT$)")
        ax.set_xlabel(r"System")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        plt.legend(loc="lower right", fontsize="small")
        fig.tight_layout()
        save_fig(fig, curr_fig_path / f"estimated_kcs_vertical{style_ext}")
        if show_figs:
            plt.show()
        fig.clear()
        plt.close(fig)