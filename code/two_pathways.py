"""Why the two published adrenochrome lifetimes differ by a factor of 100.

The literature carries two numbers that look irreconcilable:

    Green and Richter 1937   "At pH 7.3 and 37 C the red colour disappears
                              in 35 min"
    Heacock and Mattok 1963   first-order rearrangement in water at 35 C,
                              k = 2.04e-4 /min, i.e. a half-life of 56.6 h

Earlier versions of this project treated that gap first as a contradiction in
the literature and then, after reading Heacock and Mattok, as evidence that the
1937/patent figure was simply wrong. Both readings were mistaken. The two
numbers are measurements of two different processes, and once that is granted
they fix the size of each other.

Heacock and Mattok give the rearrangement in two media, which is enough to
separate an uncatalysed term from a hydroxide-catalysed one:

    k_rearr(pH) = k0 + kOH * [OH-]

Extrapolating that to pH 7.3 predicts how fast adrenochrome rearranges under
Green and Richter's conditions. Whatever colour loss Green and Richter saw
beyond that rate must belong to another route, and they name it themselves:
melanin formation.

Two caveats, stated here rather than buried. The fit uses two points, so the
split into k0 and kOH is the simplest model the data admit and not a measured
one; and Heacock and Mattok's "water" is unbuffered, so its pH is not stated
and k0 absorbs whatever catalysis that solution carried. The conclusion is
robust to both only because the discrepancy is a factor of ~100, far outside
what either caveat can move.

Writes results/two_pathways.json and results/fig7_two_pathways.png.
"""

import json
import math

import numpy as np

from common import (ACCENT, C_ADRENOCHROME, C_DARK, GRID, INK, MUTED, RULE,
                    despine, figure_note, load_constants, save, style,
                    title_block)

# --- measured inputs -------------------------------------------------------
# Heacock & Mattok 1963, Can J Chem 41:139, Table II, 35 C
K_WATER_PER_MIN = 2.04e-4      # unbuffered water
K_NAOH_PER_MIN = 22.4e-4       # 8.50e-5 M NaOH
PH_NAOH = 9.93                 # from the stated NaOH concentration
K_WATER_30C_PER_MIN = 1.10e-4  # water at 30.2 C, for the temperature term
T_LOW_C, T_HIGH_C = 30.2, 35.0

# Green & Richter 1937, Biochem J 31:596, "Properties of adrenochrome"
GR_COLOUR_LOSS_MIN = 35.0
GR_PH = 7.3
GR_TEMP_C = 37.0


def hydroxide(ph):
    """[OH-] in M at 25 C ion product. Adequate at this precision."""
    return 10.0 ** (ph - 14.0)


def split_rate_law():
    """k = k0 + kOH[OH-] from the two Heacock & Mattok media."""
    k_oh = (K_NAOH_PER_MIN - K_WATER_PER_MIN) / hydroxide(PH_NAOH)
    return K_WATER_PER_MIN, k_oh


def rearrangement_k(ph, k0, k_oh):
    return k0 + k_oh * hydroxide(ph)


def q10_factor(delta_c):
    """Scale a rate across a temperature gap using H&M's own two water points."""
    ratio = K_WATER_PER_MIN / K_WATER_30C_PER_MIN
    span = T_HIGH_C - T_LOW_C
    return ratio ** (delta_c / span)


def main():
    load_constants()
    k0, k_oh = split_rate_law()

    # Rearrangement at Green & Richter's pH, corrected to their temperature.
    k_rearr_35 = rearrangement_k(GR_PH, k0, k_oh)
    k_rearr_37 = k_rearr_35 * q10_factor(GR_TEMP_C - T_HIGH_C)
    t_rearr_min = math.log(2) / k_rearr_37

    # Observed total colour loss, treated as a half-life.
    k_total = math.log(2) / GR_COLOUR_LOSS_MIN
    k_other = k_total - k_rearr_37
    t_other_min = math.log(2) / k_other
    frac_other = k_other / k_total

    print("Rate law from Heacock & Mattok 1963 (two media, 35 C)")
    print(f"  k0  (uncatalysed)       {k0:.3e} /min   t1/2 {math.log(2)/k0/60:.1f} h")
    print(f"  kOH (hydroxide term)    {k_oh:.3e} /M/min")
    print(f"  reproduces pH {PH_NAOH}:   "
          f"{rearrangement_k(PH_NAOH, k0, k_oh):.3e} /min "
          f"(measured {K_NAOH_PER_MIN:.3e})")
    print(f"\nAt Green & Richter's conditions (pH {GR_PH}, {GR_TEMP_C} C)")
    print(f"  Q10 correction 35->37 C {q10_factor(2.0):.2f}x")
    print(f"  predicted rearrangement t1/2  {t_rearr_min:8.0f} min "
          f"({t_rearr_min/60:.1f} h)")
    print(f"  observed colour loss t1/2     {GR_COLOUR_LOSS_MIN:8.0f} min")
    print(f"  discrepancy                   {t_rearr_min/GR_COLOUR_LOSS_MIN:8.0f}x")
    print(f"\n  => {100*frac_other:.1f}% of colour loss at pH {GR_PH} is NOT "
          f"the rearrangement")
    print(f"  => implied second route t1/2  {t_other_min:8.1f} min")

    # Where does the colour model's requirement sit?
    demanded_min = 290.0
    print(f"\nThe colour model requires adrenochrome to persist ~{demanded_min:.0f} min.")
    print("  Measured adrenochrome half-lives, by medium:")
    rows = [("water, 35 C (H&M)", math.log(2) / K_WATER_PER_MIN),
            ("Zn(OAc)2, 35 C (H&M)", math.log(2) / 13.4e-4),
            ("pH 9.93 NaOH, 35 C (H&M)", math.log(2) / K_NAOH_PER_MIN),
            (f"pH {GR_PH}, {GR_TEMP_C} C, total colour (G&R)",
             GR_COLOUR_LOSS_MIN)]
    for label, t in rows:
        flag = "  <-- bracket" if t > demanded_min else ""
        print(f"    {label:38s} {t:8.0f} min{flag}")

    results = {
        "_what": "Separation of adrenochrome's rearrangement from its "
                 "oxidative colour loss, from two primary sources.",
        "_sources": {
            "rearrangement": "Heacock RA, Mattok GL, Can J Chem 41:139 (1963), "
                             "Table II. doi:10.1139/v63-018",
            "colour_loss": "Green DE, Richter D, Biochem J 31:596 (1937), "
                           "'Properties of adrenochrome'. doi:10.1042/bj0310596",
        },
        "rate_law": {
            "k0_per_min": k0,
            "kOH_per_M_per_min": k_oh,
            "_form": "k_rearrangement = k0 + kOH * [OH-]",
            "_fitted_from": "two media only; simplest law the data admit",
        },
        "at_green_richter_conditions": {
            "pH": GR_PH,
            "temperature_C": GR_TEMP_C,
            "predicted_rearrangement_halflife_min": t_rearr_min,
            "observed_colour_loss_halflife_min": GR_COLOUR_LOSS_MIN,
            "discrepancy_factor": t_rearr_min / GR_COLOUR_LOSS_MIN,
            "fraction_of_colour_loss_not_rearrangement": frac_other,
            "implied_second_route_halflife_min": t_other_min,
        },
        "conclusion": "The 1937 and 1963 numbers are not in conflict. At "
                      "neutral pH in air, adrenochrome loses its colour about "
                      "95x faster than it rearranges, by the melanin route "
                      "Green and Richter describe in the same paragraph. "
                      "Heacock and Mattok isolated the rearrangement; Green "
                      "and Richter measured the sum.",
        "withdrawn": "An earlier version of this project reported that the "
                     "colour model's requirement of ~290 min agreed with "
                     "Heacock and Mattok's 309 min to 7%. That comparison was "
                     "invalid: the requirement was derived at pH 7-8 and the "
                     "309 min figure is at pH 9.93. At pH 7-8 the measured "
                     "rearrangement half-life is about 55 h, and the total "
                     "colour lifetime is 35 min.",
    }

    import pathlib
    out = pathlib.Path(__file__).resolve().parent.parent / "results"
    out.mkdir(exist_ok=True)
    (out / "two_pathways.json").write_text(json.dumps(results, indent=2),
                                           encoding="utf-8")

    # --- figure ------------------------------------------------------------
    import matplotlib.pyplot as plt
    style()
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.5),
                                  gridspec_kw={"width_ratios": [1.25, 1]})

    ph = np.linspace(4.0, 11.0, 400)
    t_half = np.log(2) / rearrangement_k(ph, k0, k_oh) / 60.0
    ax.plot(ph, t_half, color=ACCENT, lw=2.0,
            label="rearrangement, from Heacock & Mattok")
    ax.scatter([PH_NAOH], [math.log(2) / K_NAOH_PER_MIN / 60.0], s=46,
               color=ACCENT, zorder=5, edgecolor="white", linewidth=1.1)
    ax.annotate("H&M, pH 9.93\n5.2 h", (PH_NAOH, math.log(2)/K_NAOH_PER_MIN/60.0),
                textcoords="offset points", xytext=(-6, 26), fontsize=8.5,
                color=MUTED, ha="right")
    ax.scatter([GR_PH], [GR_COLOUR_LOSS_MIN / 60.0], s=56, marker="D",
               color=C_DARK, zorder=5, edgecolor="white", linewidth=1.1)
    ax.annotate("Green & Richter, pH 7.3\ncolour gone in 35 min",
                (GR_PH, GR_COLOUR_LOSS_MIN / 60.0),
                textcoords="offset points", xytext=(12, -4), fontsize=8.5,
                color=C_DARK)
    ax.annotate("", xy=(GR_PH, GR_COLOUR_LOSS_MIN / 60.0),
                xytext=(GR_PH, t_rearr_min / 60.0),
                arrowprops=dict(arrowstyle="<->", color=C_ADRENOCHROME, lw=1.4))
    ax.text(GR_PH - 0.12, math.sqrt((GR_COLOUR_LOSS_MIN/60.0) * (t_rearr_min/60.0)),
            f"{t_rearr_min/GR_COLOUR_LOSS_MIN:.0f}x", fontsize=11, ha="right",
            color=C_ADRENOCHROME, fontweight="bold")
    ax.set_yscale("log")
    ax.set_xlabel("pH")
    ax.set_ylabel("adrenochrome half-life (hours, log scale)")
    ax.grid(True, which="both", color=GRID, lw=0.6)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")
    despine(ax)

    labels = ["rearrangement\n(to adrenolutin)", "oxidation\n(to melanin)"]
    vals = [k_rearr_37 / k_total * 100, frac_other * 100]
    bars = ax2.barh(labels, vals, color=[ACCENT, C_DARK], height=0.5)
    for b, v in zip(bars, vals):
        ax2.text(max(v, 2) + 2, b.get_y() + b.get_height() / 2,
                 f"{v:.1f}%", va="center", fontsize=10, color=INK)
    ax2.set_xlim(0, 118)
    ax2.set_xlabel("share of colour loss at pH 7.3, 37 C")
    ax2.grid(True, axis="x", color=GRID, lw=0.6)
    despine(ax2)

    title_block(fig, "Two routes, not one contradiction",
                "Adrenochrome's rearrangement is slow and base-catalysed. At "
                "neutral pH in air almost all of its\ncolour is lost by a "
                "faster oxidative route instead, which is why 1937 and 1963 "
                "disagree by 100x.")
    figure_note(fig, "Rate law fitted to two media (Heacock & Mattok 1963, "
                     "Table II); colour loss from Green & Richter 1937.")
    save(fig, "fig7_two_pathways")
    plt.close(fig)
    print("\nwrote results/two_pathways.json and results/fig7_two_pathways.png")


if __name__ == "__main__":
    main()
