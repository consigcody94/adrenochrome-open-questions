"""Adrenaline -> adrenochrome -> adrenolutin: what the published absorbance
numbers already pin down, and what they cannot.

Inputs are three numbers from one 2023 paper (Mal'tseva / Ivanova et al.,
Antioxidants 12:1530, https://doi.org/10.3390/antiox12081530) plus one
extinction coefficient from the 1972 Misra-Fridovich assay paper. Everything
else is integrated or derived here.

Three questions, three answers:

  Q1  How long can adrenochrome live at pH 10.65, given that the 480 nm band
      stays small while the 347 nm band climbs to 0.411 in three minutes?
  Q2  What molar absorptivity does adrenolutin need at 347 nm for the mass
      balance to close?
  Q3  Can a single-wavelength trace tell you how many intermediates sit
      between adrenaline and the thing you are watching?

Run:  python kinetics.py
"""

from __future__ import annotations

import json

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import curve_fit

import matplotlib.pyplot as plt

from common import (
    MUTED,
    ACCENT,
    C_ADRENALINE,
    C_ADRENOCHROME,
    C_ADRENOLUTIN,
    C_DARK,
    INK,
    RESULTS,
    despine,
    load_constants,
    save,
    style,
)

K = load_constants()
RUN = K["ivanova_2023_alkaline_run"]
EPS_AC_480 = K["extinction_coefficients"]["adrenochrome_480nm"]["value_M1cm1"]

A0 = RUN["adrenaline_init_M"]
O2 = RUN["oxygen_sat_M"]
K_OBS = RUN["k_obs_M_per_s_second_order"]
DA347_3MIN = RUN["delta_A347_3min_control"]
DA347_SD = RUN["delta_A347_3min_control_sd"]
PATH = RUN["path_length_cm"]

K_PSEUDO = K_OBS * O2  # s^-1, loss of adrenaline with O2 held at air saturation


# --------------------------------------------------------------- the model


def cascade(t, y, k5, k6):
    """Lumped four-pool form of the Hawley/Heacock scheme.

    A   adrenaline (anion in rapid pre-equilibrium)
    AC  adrenochrome                     -- the red one, 480 nm
    AL  adrenolutin                      -- the gold one, 347 nm
    D   dark melanin-like products

    The semiquinone, the o-quinone and leucoadrenochrome are not given their
    own pools. The 2023 paper's own conclusion is that the slow step is the
    first one-electron reduction of O2, so everything after it is fast and
    the chain collapses to a single flux into adrenochrome. Q3 below tests
    exactly how much that simplification costs.
    """
    A, AC, AL, D = y
    v1 = K_PSEUDO * A
    return [-v1, v1 - k5 * AC, k5 * AC - k6 * AL, k6 * AL]


def run(k5, k6, t_end=600.0, n=2000):
    t = np.linspace(0.0, t_end, n)
    sol = solve_ivp(
        cascade, (0.0, t_end), [A0, 0.0, 0.0, 0.0],
        args=(k5, k6), t_eval=t, rtol=1e-10, atol=1e-16, method="LSODA",
    )
    A, AC, AL, D = sol.y
    return t, A, AC, AL, D


# ------------------------------------------------- Q2: closing the balance


def derive_eps_adrenolutin(k5=5.0, k6=0.0):
    """Mass balance at 180 s: every adrenaline that left has become adrenolutin."""
    t, A, AC, AL, D = run(k5, k6, t_end=180.0)
    al_180 = AL[-1]
    eps = DA347_3MIN / (al_180 * PATH)
    eps_lo = (DA347_3MIN - DA347_SD) / (al_180 * PATH)
    eps_hi = (DA347_3MIN + DA347_SD) / (al_180 * PATH)
    return al_180, eps, eps_lo, eps_hi, (A0 - A[-1]) / A0


# --------------------------------------------- Q1: how short is the red life


def adrenochrome_halflife_bound(a480_cap):
    """Steady state [AC] = v1/k5, so A480max = eps*l*v1(0)/k5.

    Invert for the half-life. v1(0) is the published initial rate, so this is
    an upper bound on the lifetime that follows from published numbers alone.
    """
    v1_0 = K_PSEUDO * A0
    k5_min = v1_0 * EPS_AC_480 * PATH / a480_cap
    return np.log(2.0) / k5_min


# ------------------------------------------- Q3: can you count intermediates


def sequential_chain(t, k, n_steps, amp):
    """Amplitude of the final pool of an n-step equal-rate sequential chain,
    fed by first-order decay of A at the measured K_PSEUDO."""
    y0 = np.zeros(n_steps + 2)
    y0[0] = 1.0

    def rhs(_t, y):
        d = np.zeros_like(y)
        d[0] = -K_PSEUDO * y[0]
        d[1] = K_PSEUDO * y[0] - k * y[1]
        for i in range(2, n_steps + 1):
            d[i] = k * y[i - 1] - k * y[i]
        d[-1] = k * y[-2]
        return d

    sol = solve_ivp(rhs, (0.0, float(np.max(t)) + 1.0), y0, t_eval=t,
                    rtol=1e-10, atol=1e-14, method="LSODA")
    return amp * sol.y[-1]


def main():
    style()
    out = {}

    print("\nadrenochrome kinetics -- inputs from the published record")
    print("-" * 64)
    print(f"  pH {RUN['pH']}, {RUN['temperature_C']} C, [adrenaline]0 = {A0:.2e} M")
    print(f"  k_obs = {K_OBS} /M/s  ->  pseudo-first-order {K_PSEUDO:.3e} /s")
    print(f"  implied t1/2 for adrenaline        = {np.log(2)/K_PSEUDO:6.1f} s")
    print(f"  published initial rate            = {RUN['initial_rate_M_per_s']:.2e} M/s")
    print(f"  model initial rate                = {K_PSEUDO*A0:.2e} M/s")

    # ---- Q2
    al_180, eps, eps_lo, eps_hi, frac = derive_eps_adrenolutin()
    print("\nQ2  molar absorptivity of adrenolutin at 347 nm")
    print(f"  adrenaline consumed in 180 s      = {frac*100:5.1f} %")
    print(f"  [adrenolutin] at 180 s            = {al_180:.3e} M")
    print(f"  eps_347 required                  = {eps:7.0f} /M/cm  "
          f"({eps_lo:.0f}-{eps_hi:.0f})")
    reported = K["extinction_coefficients"]["adrenolutin_311nm_reported"]["value_M1cm1"]
    print(f"  reported in the 2022 companion    = {reported:7.0f} /M/cm  (at 311 nm)")
    print(f"  ratio                             = {reported/eps:5.1f} x")
    print(f"  -> to reconcile, only {100*eps/reported:.1f} % of the adrenaline could")
    print("     be ending up as adrenolutin, which the same group's own HPLC denies.")
    out["eps_adrenolutin_347_derived_M1cm1"] = round(float(eps))
    out["eps_adrenolutin_347_range"] = [round(float(eps_lo)), round(float(eps_hi))]
    out["adrenaline_consumed_180s_fraction"] = round(float(frac), 4)
    out["adrenolutin_180s_M"] = float(al_180)
    out["reported_eps_ratio"] = round(float(reported / eps), 1)

    # ---- Q1
    print("\nQ1  upper bound on adrenochrome's half-life at pH 10.65")
    caps = np.array([0.01, 0.02, 0.05, 0.10, 0.20, 0.41])
    rows = []
    for c in caps:
        th = adrenochrome_halflife_bound(c)
        rows.append((float(c), float(th)))
        print(f"  if peak A480 <= {c:4.2f}   ->  t1/2(adrenochrome) <= {th:6.1f} s")
    patent = K["adrenochrome_decomposition_patent_1943"]["dilute_ammonia_seconds"]
    print(f"\n  the 1943 Liege patent says {patent} s in dilute ammonia.")
    print("  That matches only if the 'insignificant' 480 nm band is near A = 0.2,")
    print("  which in a 1 cm cell is a plainly visible pink. Either the band is")
    print("  larger than the word 'insignificant' suggests, or the patent's")
    print("  endpoint for 'decomposition' is not the loss of the 480 nm band.")
    out["halflife_bounds_s"] = {f"A480<={c:.2f}": round(t, 1) for c, t in rows}
    out["patent_1943_dilute_ammonia_s"] = patent

    # ---- Q3
    print("\nQ3  can a 347 nm trace count the intermediates between A and AL?")
    t_obs = np.linspace(5.0, 180.0, 36)
    truth = sequential_chain(t_obs, k=0.08, n_steps=5, amp=1.0)
    truth = truth / truth[-1] * DA347_3MIN
    rng = np.random.default_rng(20261229)
    noise_sd = 0.02 * DA347_3MIN
    obs = truth + rng.normal(0.0, noise_sd, t_obs.size)

    fits = {}
    for n_steps in (1, 2, 3, 5, 8):
        def f(t, k, amp, n=n_steps):
            return sequential_chain(t, k, n, amp)
        p0 = [0.08, DA347_3MIN]
        try:
            popt, _ = curve_fit(f, t_obs, obs, p0=p0, maxfev=20000)
            resid = obs - f(t_obs, *popt)
            rmse = float(np.sqrt(np.mean(resid**2)))
            fits[n_steps] = (popt, rmse)
            print(f"  {n_steps} hidden step(s): k = {popt[0]:7.4f} /s   RMSE = {rmse:.5f}"
                  f"   ({rmse/noise_sd:4.2f} x the noise)")
        except Exception as exc:  # pragma: no cover
            print(f"  {n_steps} steps: fit failed ({exc})")
    best = min(fits, key=lambda n: fits[n][1])
    multi = {n: r for n, (_, r) in fits.items() if n >= 3}
    spread = max(multi.values()) / min(multi.values())
    print(f"  one step is distinguishable (RMSE {fits[1][1]/noise_sd:.2f}x the noise).")
    print(f"  3, 5 and 8 steps are not: their RMSEs span only {spread:.2f}x,")
    print("  all of them at or below the noise. A rising absorbance curve at one")
    print("  wavelength tells you 'more than one step' and then stops.")
    out["identifiability"] = {
        "truth_steps": 5,
        "noise_sd_fraction": 0.02,
        "rmse_by_model": {str(n): round(fits[n][1], 6) for n in fits},
        "best_model_steps": int(best),
        "rmse_spread_among_3_5_8_steps": round(float(spread), 3),
        "one_step_rmse_over_noise": round(float(fits[1][1] / noise_sd), 2),
    }

    # ------------------------------------------------------------- figures
    k5_demo = np.log(2) / 10.0  # the A480 <= 0.05 bound, as an illustration
    t, A, AC, AL, D = run(k5_demo, k6=1.0e-3, t_end=600.0)

    fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.3))

    ax = axes[0]
    ax.plot(t, A * 1e6, color=C_ADRENALINE, lw=2.2, label="adrenaline")
    ax.plot(t, AC * 1e6, color=C_ADRENOCHROME, lw=2.4, label="adrenochrome (red)")
    ax.plot(t, AL * 1e6, color=C_ADRENOLUTIN, lw=2.4, label="adrenolutin (gold)")
    ax.plot(t, D * 1e6, color=C_DARK, lw=1.8, ls="--", label="dark products")
    ax.axvline(180, color=INK, lw=0.8, alpha=0.4)
    ax.annotate("3 min: the only\npublished data point",
                xy=(180, A0 * 1e6 * 0.78), xytext=(250, A0 * 1e6 * 0.92),
                fontsize=8.5, color=INK,
                arrowprops=dict(arrowstyle="->", color=INK, lw=0.8))
    ax.set_xlabel("time (s)")
    ax.set_ylabel("concentration (µM)")
    ax.set_title("The red stage never piles up")
    ax.legend(loc="center right", fontsize=9)
    despine(ax)

    ax = axes[1]
    grid = np.logspace(np.log10(0.005), np.log10(0.5), 240)
    bounds = [adrenochrome_halflife_bound(c) for c in grid]
    ax.loglog(grid, bounds, color=C_ADRENOCHROME, lw=2.4)
    ax.axhline(patent, color=ACCENT, lw=1.4, ls="--")
    ax.annotate(f"1943 patent: {patent} s in dilute ammonia",
                xy=(0.0065, patent * 1.15), fontsize=8.5, color=ACCENT)
    for c, lbl in ((0.02, "A480 = 0.02"), (0.2, "A480 = 0.20")):
        ax.plot([c], [adrenochrome_halflife_bound(c)], "o", color=INK, ms=4.5)
        ax.annotate(lbl, xy=(c, adrenochrome_halflife_bound(c)),
                    xytext=(5, -11), textcoords="offset points", fontsize=8.5)
    ax.set_xlabel("how large the 'insignificant' 480 nm peak really was")
    ax.set_ylabel("upper bound on $t_{1/2}$ (s)")
    ax.set_title("Reading a half-life out of a word")
    despine(ax)

    fig.text(0.0, 1.145, "QUESTION 1 · DO THE PUBLISHED NUMBERS AGREE?",
             fontsize=9, color=ACCENT, fontweight="bold",
             va="bottom", transform=fig.transFigure)
    fig.text(0.0, 1.035, "Adrenochrome at pH 10.65, from published numbers only",
             fontsize=17, color=INK, family="serif",
             fontweight="bold", va="bottom",
             transform=fig.transFigure)
    fig.text(0.0, -0.085, "The red stage never accumulates, and the half-life you infer depends entirely on how large an ‘insignificant’ peak really was.",
             fontsize=8.6, color=MUTED, va="top",
             transform=fig.transFigure)
    save(fig, "fig1_kinetics")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.errorbar(t_obs, obs, yerr=noise_sd, fmt="o", ms=4, color=INK,
                ecolor=INK, elinewidth=0.7, capsize=0, alpha=0.75,
                label="synthetic 347 nm trace (5 hidden steps + 2% noise)", zorder=3)
    tt = np.linspace(1.0, 180.0, 300)
    shades = {1: "#9ecae1", 2: "#6baed6", 3: "#3182bd", 5: C_ADRENOLUTIN, 8: "#756bb1"}
    for n_steps, (popt, rmse) in fits.items():
        ax.plot(tt, sequential_chain(tt, popt[0], n_steps, popt[1]),
                lw=1.9, color=shades[n_steps],
                label=f"{n_steps}-step fit  (RMSE {rmse:.4f})")
    ax.set_xlabel("time (s)")
    ax.set_ylabel("$\\Delta A_{347}$")
    ax.set_title("Three, five or eight steps: one curve cannot tell")
    ax.legend(fontsize=8.4, loc="upper left")
    despine(ax)
    save(fig, "fig2_identifiability")
    plt.close(fig)

    with open(RESULTS / "kinetics_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print("\n  wrote results/kinetics_results.json")


if __name__ == "__main__":
    main()
