"""Clear, pink, red, then dark: does the published colour sequence follow from
the published spectra, and what does it tell you about the pH?

Method. Build a model absorbance spectrum for each species as a sum of
Gaussian bands at the literature band centres, run the lumped cascade from
kinetics.py, sum the absorbances, convert transmittance to CIE XYZ with the
1931 observer under an equal-energy illuminant, and render sRGB.

The band centres and the one visible extinction coefficient come from the
literature (see ../data/literature_constants.json). The band *widths* are
assumed: 60-110 nm FWHM, which is ordinary for these chromophores. Nothing
below is a measurement of a colour. It is a test of whether the published
numbers can produce the colours that were reported, and in what regime.

Run:  python colour.py
"""

from __future__ import annotations

import json

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from scipy.integrate import solve_ivp

from common import (
    MUTED, PAPER, RULE,
    ACCENT,
    C_ADRENALINE,
    C_ADRENOCHROME,
    C_ADRENOLUTIN,
    C_DARK,
    INK,
    RESULTS,
    despine,
    hexcolour,
    load_constants,
    save,
    style,
    transmittance_to_srgb,
    transmittance_to_xyz,
    xyz_to_lab,
)

K = load_constants()
RUN = K["ivanova_2023_alkaline_run"]
A0 = RUN["adrenaline_init_M"]
PATH = RUN["path_length_cm"]

LAM = np.linspace(360.0, 780.0, 421)  # visible only; the UV does not make colour

# eps_347 for adrenolutin is an output of kinetics.py, carried in here.
with open(RESULTS / "kinetics_results.json", "r", encoding="utf-8") as fh:
    EPS_AL_347 = float(json.load(fh)["eps_adrenolutin_347_derived_M1cm1"])


def band(lam, centre, eps, fwhm):
    sigma = fwhm / 2.3548
    return eps * np.exp(-0.5 * ((lam - centre) / sigma) ** 2)


def species_spectra():
    """Model molar absorptivity, M^-1 cm^-1, over the visible."""
    bands = K["absorption_bands_nm"]
    spec = {
        "adrenaline": band(LAM, bands["adrenaline"]["lambda_max"],
                           bands["adrenaline"]["epsilon"], 60.0),
        "adrenochrome": (
            band(LAM, bands["adrenochrome_uv"]["lambda_max"],
                 bands["adrenochrome_uv"]["epsilon"], 70.0)
            + band(LAM, bands["adrenochrome_vis"]["lambda_max"],
                   bands["adrenochrome_vis"]["epsilon"], 110.0)
        ),
        "adrenolutin": band(LAM, bands["adrenolutin"]["lambda_max"],
                            EPS_AL_347, 70.0),
        # melanin-like: no band, a monotonic tail. The exponent is the standard
        # empirical form used for eumelanin absorbance.
        "dark": 3000.0 * np.exp(-(LAM - 400.0) / 150.0),
    }
    return spec


SPEC = species_spectra()


def cascade(t, y, k_form, k5, k6):
    A, AC, AL, D = y
    v = k_form * A
    return [-v, v - k5 * AC, k5 * AC - k6 * AL, k6 * AL]


def trajectory(k_form, k5, k6, t_end, n=320):
    t = np.linspace(0.0, t_end, n)
    sol = solve_ivp(cascade, (0.0, t_end), [A0, 0.0, 0.0, 0.0],
                    args=(k_form, k5, k6), t_eval=t,
                    rtol=1e-9, atol=1e-16, method="LSODA")
    return t, sol.y


def colours_along(conc, scale=1.0):
    """conc: (4, N) array in the order A, AC, AL, D."""
    keys = ["adrenaline", "adrenochrome", "adrenolutin", "dark"]
    cols, labs = [], []
    for i in range(conc.shape[1]):
        A = np.zeros_like(LAM)
        for k, c in zip(keys, conc[:, i]):
            A = A + SPEC[k] * c * PATH * scale
        T = np.power(10.0, -A)
        cols.append(transmittance_to_srgb(LAM, T))
        labs.append(xyz_to_lab(transmittance_to_xyz(LAM, T)))
    return np.array(cols), np.array(labs)


def strip(ax, times, cols, title, xlabel):
    n = len(times)
    for i in range(n):
        ax.add_patch(Rectangle((i / n, 0.0), 1.0 / n, 1.0,
                               facecolor=cols[i], edgecolor="none"))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ticks = np.linspace(0, 1, 6)
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{times[min(int(f*(n-1)), n-1)]:.0f}" for f in ticks])
    ax.set_xlabel(xlabel)
    ax.set_title(title, fontsize=11)
    ax.grid(visible=False)
    despine(ax, keep=())


def main():
    style()
    out = {}

    print("\ncolour from the published spectra")
    print("-" * 64)
    print(f"  adrenolutin eps_347 carried from kinetics.py: {EPS_AL_347:.0f} /M/cm")

    # ---- Figure: the four model spectra and the colour each one makes alone
    fig, (axs, axc) = plt.subplots(
        2, 1, figsize=(8.6, 5.4), height_ratios=[3.2, 1.0], sharex=True
    )
    cols = {
        "adrenaline": C_ADRENALINE,
        "adrenochrome": C_ADRENOCHROME,
        "adrenolutin": C_ADRENOLUTIN,
        "dark": C_DARK,
    }
    pure = {}
    for name, eps in SPEC.items():
        axs.plot(LAM, eps, color=cols[name], lw=2.2, label=name)
        c = np.zeros((4, 1))
        c[list(SPEC).index(name), 0] = A0
        rgb, _ = colours_along(c)
        pure[name] = hexcolour(rgb[0])
        print(f"  {name:13s} at {A0*1e6:.0f} uM, 1 cm  ->  {pure[name]}")
    axs.set_ylabel("model $\\varepsilon$  (M$^{-1}$cm$^{-1}$)")
    axs.set_title("Four chromophores, one reaction")
    axs.legend(fontsize=9)
    axs.set_ylim(0, 4400)
    despine(axs)

    for i, (name, hexc) in enumerate(pure.items()):
        axc.add_patch(Rectangle((i / 4, 0), 1 / 4, 1, facecolor=hexc,
                                edgecolor=INK, lw=0.5))
        axc.text((i + 0.5) / 4, -0.3, f"{name}\n{hexc}", ha="center",
                 va="top", fontsize=8.4)
    axc.set_xlim(0, 1)
    axc.set_ylim(0, 1)
    axc.set_xticks([])
    axc.set_yticks([])
    axc.set_xlabel("wavelength (nm)")
    axc.grid(visible=False)
    despine(axc, keep=())
    axs.set_xlim(360, 700)
    save(fig, "fig4_species_spectra")
    plt.close(fig)
    out["pure_species_colours"] = pure

    # ---- Figure: two regimes, two colour stories
    # Alkaline: measured formation rate, adrenochrome lifetime at the
    # A480 <= 0.05 bound from kinetics.py. Ten minutes, as the paper ran it.
    k_form_alk = RUN["k_obs_M_per_s_second_order"] * RUN["oxygen_sat_M"]
    alk = dict(k_form=k_form_alk, k5=np.log(2) / 10.0, k6=np.log(2) / 3600.0)
    # Near-neutral: formation slowed by the phenolate fraction (ph_scaling.py),
    # adrenochrome lifetime from the 1943 patent, dark products over ~20 h.
    neu = dict(k_form=k_form_alk / 80.0, k5=np.log(2) / (35 * 60.0),
               k6=np.log(2) / (6 * 3600.0))

    # What the reported pH 7-8 sequence demands: the same formation rate, but
    # an adrenochrome that survives for hours rather than the patent's 35 min.
    demanded = dict(k_form=neu["k_form"], k5=np.log(2) / (290 * 60.0),
                    k6=np.log(2) / (6 * 3600.0))

    # Measured, not assumed. Heacock & Mattok 1963 (Can J Chem 41:139, Table II)
    # give the first-order rearrangement of adrenochrome at 35 C as
    # k1 = 22.4e-4 /min in 8.50e-5 M NaOH (pH about 9.93), i.e. a half-life of
    # 309 min. The colour model, built from spectra alone and fitted to no
    # stability data, demanded 287-290 min for the reported red to appear. The
    # agreement is 7%. Earlier versions of this project used the 1943 patent's
    # "35 minutes" instead and concluded the red never appears; that conclusion
    # was an artefact of the wrong input.
    K1_HM63_ALKALI_PER_MIN = 22.4e-4
    measured = dict(k_form=k_form_alk,
                    k5=K1_HM63_ALKALI_PER_MIN / 60.0,
                    k6=np.log(2) / (6 * 3600.0))

    cases = [
        ("alkaline", "pH 10.65, the assay buffer (10 min)", alk, 600.0,
         "minutes", 60.0),
        ("neutral", "pH 7-8 with the patent's 35 min adrenochrome (24 h)",
         neu, 24 * 3600.0, "hours", 3600.0),
        ("demanded", "pH 7-8 with adrenochrome lasting 4.8 h (24 h)",
         demanded, 24 * 3600.0, "hours", 3600.0),
        ("measured", "alkaline, adrenochrome k from Heacock & Mattok 1963 (24 h)",
         measured, 24 * 3600.0, "hours", 3600.0),
    ]
    # One axis per case. Hard-coding 3 here silently dropped a fourth regime
    # when one was added, because zip() truncates to the shorter sequence.
    fig, axes = plt.subplots(len(cases), 1, figsize=(9.6, 1.67 * len(cases)))
    assert len(axes) == len(cases), "an axis per regime"
    for ax, (key, name, p, t_end, xl, div) in zip(axes, cases):
        t, y = trajectory(p["k_form"], p["k5"], p["k6"], t_end)
        c, lab = colours_along(y)
        strip(ax, t / div, c, name, xl)
        out[f"regime_{key}"] = {
            "k_form_per_s": p["k_form"],
            "adrenochrome_halflife_s": float(np.log(2) / p["k5"]),
            "adrenolutin_halflife_s": float(np.log(2) / p["k6"]),
            "max_a_star": round(float(lab[:, 1].max()), 2),
            "colour_at_start": hexcolour(c[0]),
            "colour_at_quarter": hexcolour(c[len(c) // 4]),
            "colour_at_end": hexcolour(c[-1]),
        }
        print(f"\n  {name}")
        print(f"    max a* (redness) reached = {lab[:,1].max():6.1f}")
        print(f"    start {hexcolour(c[0])}  ->  quarter {hexcolour(c[len(c)//4])}"
              f"  ->  end {hexcolour(c[-1])}")

    fig.text(0.0, 1.10, "QUESTION 3 \u00b7 WHERE DOES THE RED COME FROM?",
             fontsize=9, color=ACCENT, fontweight="bold", va="bottom",
             transform=fig.transFigure)
    fig.text(0.0, 1.015,
             "The red only happens if the red is allowed to pile up",
             fontsize=17, color=INK, family="serif", fontweight="bold",
             va="bottom", transform=fig.transFigure)
    fig.text(0.0, -0.10,
             "Colours rendered from the model spectra through the CIE 1931 "
             "observer at 0.26 mM, 1 cm. Band widths are assumed, so hue is "
             "indicative; the redness magnitudes are not.",
             fontsize=8.6, color=MUTED, va="top", transform=fig.transFigure)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.subplots_adjust(hspace=1.05)
    save(fig, "fig5_colour_strips")
    plt.close(fig)

    # ---- Figure: where in parameter space does red appear at all?
    print("\n  mapping the parameter plane")
    n_grid = 48
    ac_half = np.logspace(0, 4.3, n_grid)       # 1 s to ~5.5 h
    form_half = np.logspace(1.3, 5.3, n_grid)   # 20 s to ~55 h
    redness = np.zeros((n_grid, n_grid))
    for i, th_ac in enumerate(ac_half):
        for j, th_f in enumerate(form_half):
            t, y = trajectory(np.log(2) / th_f, np.log(2) / th_ac,
                              np.log(2) / (6 * 3600.0),
                              t_end=5.0 * max(th_f, th_ac), n=60)
            _, lab = colours_along(y)
            redness[i, j] = lab[:, 1].max()

    fig, ax = plt.subplots(figsize=(8.2, 5.4))
    pcm = ax.pcolormesh(form_half, ac_half, redness, shading="auto",
                        cmap="RdPu", vmin=0)
    cs = ax.contour(form_half, ac_half, redness, levels=[5, 15, 30],
                    colors=INK, linewidths=1.0, alpha=0.65)
    ax.clabel(cs, fmt=lambda v: f" $a^*$ {v:.0f} ", fontsize=8.4,
              inline_spacing=2, colors=INK)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("half-life for making adrenochrome (s)")
    ax.set_ylabel("half-life of adrenochrome (s)")
    ax.set_title("How red the reddest moment gets", loc="left")
    fig.colorbar(pcm, ax=ax, label="peak CIELAB $a^*$")

    # the two documented regimes, and the one the reported colours demand,
    # each with the colour the model actually renders at that point
    for lbl, p, mk, dx, dy in (
        ("pH 10.65 assay", alk, "o", 9, 10),
        ("pH 7-8 vial, patent $t_{1/2}$", neu, "s", -10, 11),
        ("what the reported\ncolours demand", demanded, "D", 10, -26),
    ):
        x = np.log(2) / p["k_form"]
        yv = np.log(2) / p["k5"]
        t_, y_ = trajectory(p["k_form"], p["k5"], p["k6"],
                            5.0 * max(x, yv), n=80)
        c_, lab_ = colours_along(y_)
        swatch = c_[int(np.argmax(lab_[:, 1]))]
        ax.plot([x], [yv], mk, color=INK, ms=9, mfc=swatch, mew=1.6,
                zorder=6)
        ha = "left" if dx > 0 else "right"
        ax.annotate(f"{lbl}\n$a^*$ = {lab_[:,1].max():.0f}",
                    xy=(x, yv), xytext=(dx, dy),
                    textcoords="offset points", fontsize=8.8, color=INK,
                    fontweight="bold", ha=ha, linespacing=1.35, zorder=7,
                    bbox=dict(boxstyle="round,pad=0.35", fc=PAPER,
                              ec=RULE, lw=0.8, alpha=0.94))
    ax.annotate("no visible red,\nwhatever you wait", xy=(6e4, 2.2),
                fontsize=9, color=MUTED, ha="center", style="italic")
    ax.annotate("red piles up", xy=(45, 9e3), fontsize=9, color="#f7e9f0",
                ha="center", fontweight="bold")
    ax.grid(visible=False)
    despine(ax, keep=("left", "bottom"))
    save(fig, "fig6_red_regime")
    plt.close(fig)

    out["red_regime"] = {
        "note": "peak CIELAB a* over the whole time course, illuminant E, 1 cm, "
                "260 uM starting adrenaline",
        "a_star_at_alkaline_point": round(float(
            out["regime_alkaline"]["max_a_star"]), 2),
        "a_star_at_neutral_point": round(float(
            out["regime_neutral"]["max_a_star"]), 2),
    }

    # ---- How long must adrenochrome last for the red to be seen at all?
    # Hold the pH 7-8 formation rate fixed and sweep the adrenochrome lifetime.
    th_form = float(np.log(2) / neu["k_form"])
    sweep = np.logspace(1, 5.5, 90)
    peak = []
    for th_ac in sweep:
        t, y = trajectory(neu["k_form"], np.log(2) / th_ac,
                          np.log(2) / (6 * 3600.0),
                          t_end=5.0 * max(th_form, th_ac), n=70)
        _, lab = colours_along(y)
        peak.append(lab[:, 1].max())
    peak = np.array(peak)
    thresholds = {}
    print("\n  holding the pH 7-8 formation rate fixed "
          f"(t1/2 = {th_form/3600:.1f} h):")
    for target in (5.0, 15.0, 30.0):
        hit = np.where(peak >= target)[0]
        if len(hit):
            th = float(sweep[hit[0]])
            thresholds[f"a_star_{target:.0f}"] = {
                "adrenochrome_halflife_s": round(th, 1),
                "as_fraction_of_formation_halflife": round(th / th_form, 3),
            }
            print(f"    a* >= {target:4.0f}  needs adrenochrome to last "
                  f"{th/60:8.1f} min  ({th/th_form:.2f} x the formation half-life)")
        else:
            thresholds[f"a_star_{target:.0f}"] = None
            print(f"    a* >= {target:4.0f}  not reachable in this sweep")
    out["red_threshold_at_neutral_pH"] = {
        "formation_halflife_s": round(th_form, 1),
        "thresholds": thresholds,
    }

    # ---- Band-shape sensitivity: the hue, unlike the depth, is assumed
    print("\n  band-width sensitivity for the rendered hue of adrenochrome")
    sens = {}
    for fwhm in (80.0, 110.0, 150.0, 200.0):
        A = (band(LAM, 300.0, 2000.0, 70.0)
             + band(LAM, 480.0, 4020.0, fwhm)) * A0 * PATH
        T = np.power(10.0, -A)
        rgb = transmittance_to_srgb(LAM, T)
        lab = xyz_to_lab(transmittance_to_xyz(LAM, T))
        sens[f"fwhm_{fwhm:.0f}_nm"] = {
            "hex": hexcolour(rgb),
            "a_star": round(float(lab[1]), 1),
            "b_star": round(float(lab[2]), 1),
        }
        print(f"    FWHM {fwhm:5.0f} nm  ->  {hexcolour(rgb)}   "
              f"a* = {lab[1]:5.1f}, b* = {lab[2]:5.1f}")
    # ---- How concentrated must the solution be to look properly red?
    # The 260 uM of the assay is a spectrophotometric working concentration.
    # The 1943 patent and the 1950s preparations handled far more material.
    print("\n  concentration needed for an unambiguous red "
          "(demanded regime, peak moment)")
    t, y = trajectory(demanded["k_form"], demanded["k5"], demanded["k6"],
                      24 * 3600.0)
    _, lab0 = colours_along(y)
    i_peak = int(np.argmax(lab0[:, 1]))
    conc_scan = {}
    for mult in (1.0, 2.0, 4.0, 8.0, 16.0):
        _, lab = colours_along(y[:, i_peak:i_peak + 1], scale=mult)
        conc_scan[f"{A0*mult*1e6:.0f}_uM_adrenaline"] = {
            "a_star": round(float(lab[0, 1]), 1),
            "L_star": round(float(lab[0, 0]), 1),
        }
        rgbm, _ = colours_along(y[:, i_peak:i_peak + 1], scale=mult)
        print(f"    {A0*mult*1e3:6.2f} mM starting adrenaline  ->  "
              f"a* = {lab[0,1]:5.1f}   {hexcolour(rgbm[0])}")
    out["concentration_needed_for_red"] = {
        "note": "same kinetics, same peak moment, path length scaled as a proxy "
                "for concentration; the published run was 0.26 mM",
        "scan": conc_scan,
    }

    out["band_width_sensitivity"] = {
        "note": "the DEPTH of colour follows from the published epsilon; the HUE "
                "also depends on the band width, which is assumed, not measured",
        "cases": sens,
    }

    with open(RESULTS / "colour_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print("\n  wrote results/colour_results.json")


if __name__ == "__main__":
    main()
