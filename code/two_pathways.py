"""How long does adrenochrome actually last? The literature does not agree, and
this script works out how far apart the two answers really are.

Two numbers are in circulation:

    Green and Richter 1937    "At pH 7.3 and 37 C the red colour disappears
                               in 35 min"
    Heacock and Mattok 1963    first-order rearrangement in water at 35 C,
                               k = 2.04e-4 /min, a half-life of 56.6 h

The first of those is the source of the "35 minutes" that this project, and a
1943 Belgian patent, had both been quoting without attribution. Green and
Richter supply what the patent omits: the pH and the temperature. They do not
supply the buffer, and their sentence sits in a qualitative "Properties of
adrenochrome" paragraph, not in a kinetics section. It is an observation by eye
of when the red was gone, and treating it as a half-life is already a stretch.

Heacock and Mattok measured the rearrangement in two media, water and dilute
NaOH. That is enough to fit a hydroxide-catalysed rate law and extrapolate it
to pH 7.3, which is done below. The extrapolation says the rearrangement should
take tens of hours there, against Green and Richter's 35 minutes.

WHAT THIS DOES AND DOES NOT ESTABLISH.

The gap is real and it is large, around two orders of magnitude. What causes it
is NOT established here, and at least three explanations survive:

 1. A second, faster route destroys the colour at neutral pH, most likely the
    oxidative melanin formation Green and Richter describe in the same
    paragraph. They note the red is "much more stable" at pH 5 and that at
    pH 7.3 with catechol oxidase it "rapidly decomposed to give a black
    melanin-like substance".

 2. The rearrangement itself is faster at pH 7.3 than a hydroxide-only law
    predicts, because of general base catalysis by whatever buffer was used.
    Heacock and Mattok's series cannot see this: they used NaOH only. They
    themselves note that "the catalyst does not play a single role in the
    reaction", and the earlier polarographic work they cite (Zambotti and
    Moret) was done in PHOSPHATE buffer, where general base catalysis is
    exactly what one would expect.

 3. Green and Richter's visual endpoint is not a half-life at all.

An earlier version of this file assigned 98.6% of the colour loss to route 1
and reported it as a result. That was wrong: it assumed explanation 2 away
rather than testing it. The number below is therefore reported as an upper
bound on how much of the colour loss COULD belong to a non-rearrangement route,
conditional on the hydroxide-only law holding, and not as a measurement.

A caution against extrapolating between aminochromes: Ito et al. 2020 give
dopachrome a half-life of about 30 min at neutral pH (k = 4.0e-4 /s), roughly a
hundred times faster than adrenochrome's rearrangement in water. Dopachrome has
a decarboxylation route that adrenochrome lacks, so the comparison is not
like-for-like, but it shows that rearrangement rates across this family span two
orders of magnitude on structure alone.

Writes results/two_pathways.json and results/fig7_two_pathways.png.
"""

import json
import math
import pathlib

import numpy as np

from common import (ACCENT, C_ADRENOCHROME, C_DARK, GRID, INK, MUTED,
                    despine, figure_note, load_constants, save, style,
                    title_block)

# Heacock & Mattok 1963, Can J Chem 41:139, Table II, 35 C
K_WATER_PER_MIN = 2.04e-4
K_NAOH_PER_MIN = 22.4e-4
PH_NAOH = 9.93
K_WATER_30C_PER_MIN = 1.10e-4
T_LOW_C, T_HIGH_C = 30.2, 35.0

# Green & Richter 1937, Biochem J 31:596, "Properties of adrenochrome".
# A visual observation, medium unstated.
GR_COLOUR_LOSS_MIN = 35.0
GR_PH = 7.3
GR_TEMP_C = 37.0

# Ito et al. 2020, Int J Mol Sci 21:6080, section 6.2
DOPACHROME_K_PER_S = 4.0e-4
DOPACHROME_T_HALF_MIN = math.log(2) / (DOPACHROME_K_PER_S * 60.0)


def hydroxide(ph):
    return 10.0 ** (ph - 14.0)


def split_rate_law():
    k_oh = (K_NAOH_PER_MIN - K_WATER_PER_MIN) / hydroxide(PH_NAOH)
    return K_WATER_PER_MIN, k_oh


def rearrangement_k(ph, k0, k_oh):
    return k0 + k_oh * hydroxide(ph)


def q10_factor(delta_c):
    ratio = K_WATER_PER_MIN / K_WATER_30C_PER_MIN
    return ratio ** (delta_c / (T_HIGH_C - T_LOW_C))


def main():
    load_constants()
    k0, k_oh = split_rate_law()

    k_rearr = rearrangement_k(GR_PH, k0, k_oh) * q10_factor(GR_TEMP_C - T_HIGH_C)
    t_rearr = math.log(2) / k_rearr
    k_total = math.log(2) / GR_COLOUR_LOSS_MIN
    k_excess = k_total - k_rearr
    frac_excess = k_excess / k_total

    print("Hydroxide-only rate law from Heacock & Mattok 1963 (two media)")
    print(f"  k0   {k0:.3e} /min  (t1/2 {math.log(2)/k0/60:.1f} h)")
    print(f"  kOH  {k_oh:.3e} /M/min")
    print(f"\nExtrapolated to Green & Richter's pH {GR_PH}, {GR_TEMP_C} C")
    print(f"  predicted rearrangement t1/2   {t_rearr:8.0f} min ({t_rearr/60:.1f} h)")
    print(f"  Green & Richter saw the red go {GR_COLOUR_LOSS_MIN:8.0f} min  (by eye)")
    print(f"  gap                            {t_rearr/GR_COLOUR_LOSS_MIN:8.0f}x")
    print(f"\n  UPPER BOUND on the share of colour loss that is not the")
    print(f"  rearrangement, IF hydroxide is the only catalyst: {100*frac_excess:.1f}%")
    print(f"  (that condition is not established; phosphate buffer could")
    print(f"   catalyse the rearrangement and close some of the gap)")
    print(f"\nFor scale, Ito et al. 2020 give dopachrome t1/2 "
          f"{DOPACHROME_T_HALF_MIN:.0f} min at neutral pH,")
    print(f"  {math.log(2)/K_WATER_PER_MIN/DOPACHROME_T_HALF_MIN:.0f}x faster than "
          f"adrenochrome in water. Aminochromes are not interchangeable.")

    results = {
        "_what": "How far apart the two published adrenochrome lifetimes are, "
                 "and what that gap can and cannot be attributed to.",
        "_status": "OPEN QUESTION, better characterised. Not a resolved result.",
        "_sources": {
            "rearrangement": "Heacock RA, Mattok GL, Can J Chem 41:139 (1963), "
                             "Table II. doi:10.1139/v63-018",
            "colour_loss": "Green DE, Richter D, Biochem J 31:596 (1937), "
                           "'Properties of adrenochrome'. doi:10.1042/bj0310596. "
                           "A visual observation; buffer not stated.",
            "dopachrome": "Ito S et al, Int J Mol Sci 21:6080 (2020), s6.2.",
        },
        "sourcing_correction": "The decomposition figures (35 min, 4 min in 1% "
                               "HCl, 40 s in 1% ammonia) that this project and "
                               "US Patent 2,506,294 both carried are verbatim "
                               "Green and Richter 1937. The patent is not an "
                               "independent measurement. The primary source "
                               "supplies the conditions the patent omits.",
        "rate_law": {
            "k0_per_min": k0,
            "kOH_per_M_per_min": k_oh,
            "_form": "k = k0 + kOH[OH-]",
            "_caveat": "Fitted to two media, both hydroxide. Cannot represent "
                       "general base catalysis by buffer.",
        },
        "gap_at_green_richter_conditions": {
            "pH": GR_PH,
            "temperature_C": GR_TEMP_C,
            "predicted_rearrangement_halflife_min": t_rearr,
            "observed_colour_loss_min": GR_COLOUR_LOSS_MIN,
            "gap_factor": t_rearr / GR_COLOUR_LOSS_MIN,
            "upper_bound_fraction_not_rearrangement": frac_excess,
            "_upper_bound_condition": "Holds only if hydroxide is the sole "
                                      "catalyst at pH 7.3. Not established.",
        },
        "candidate_explanations": [
            "A parallel oxidative route to melanin, which Green and Richter "
            "describe qualitatively in the same paragraph.",
            "General base catalysis of the rearrangement by buffer, invisible "
            "to Heacock and Mattok's NaOH-only series. Zambotti and Moret's "
            "earlier polarographic work was in phosphate buffer.",
            "Green and Richter's visual endpoint not corresponding to a "
            "half-life.",
        ],
        "cross_check": {
            "dopachrome_halflife_min_neutral_pH": DOPACHROME_T_HALF_MIN,
            "_note": "About 100x faster than adrenochrome's rearrangement in "
                     "water, via a decarboxylation route adrenochrome lacks. "
                     "Rearrangement rates in this family span two orders of "
                     "magnitude on structure, so do not extrapolate between "
                     "aminochromes.",
        },
        "experiment_that_settles_it": "Follow the 480 nm band at pH 7.3 and "
                                      "37 C under nitrogen and under air, in a "
                                      "non-catalytic buffer and in phosphate. "
                                      "Under nitrogen the oxidative route is "
                                      "shut off, so what remains is the "
                                      "rearrangement; the phosphate/non-phosphate "
                                      "pair separates general base catalysis "
                                      "from it. Four runs on a stopped-flow "
                                      "instrument, one afternoon.",
        "withdrawn": "An earlier version reported 98.6% of the colour loss as "
                     "oxidative. That assumed hydroxide is the only catalyst "
                     "rather than testing it, and is withdrawn in favour of the "
                     "upper bound above.",
    }

    out = pathlib.Path(__file__).resolve().parent.parent / "results"
    out.mkdir(exist_ok=True)
    (out / "two_pathways.json").write_text(json.dumps(results, indent=2),
                                           encoding="utf-8")

    import matplotlib.pyplot as plt
    style()
    fig, ax = plt.subplots(figsize=(9.6, 5.0))
    ph = np.linspace(4.0, 11.0, 400)
    ax.plot(ph, np.log(2) / rearrangement_k(ph, k0, k_oh) / 60.0, color=ACCENT,
            lw=2.0, label="rearrangement, hydroxide-only law (H&M 1963)")
    ax.fill_between(ph, np.log(2) / rearrangement_k(ph, k0, k_oh) / 60.0,
                    0.05, color=ACCENT, alpha=0.06)
    ax.scatter([PH_NAOH], [math.log(2) / K_NAOH_PER_MIN / 60.0], s=50,
               color=ACCENT, zorder=5, edgecolor="white", linewidth=1.1,
               label="H&M measured point")
    ax.scatter([GR_PH], [GR_COLOUR_LOSS_MIN / 60.0], s=62, marker="D",
               color=C_DARK, zorder=5, edgecolor="white", linewidth=1.1,
               label="Green & Richter 1937, colour gone (by eye)")
    ax.scatter([7.0], [DOPACHROME_T_HALF_MIN / 60.0], s=52, marker="^",
               color=C_ADRENOCHROME, zorder=5, edgecolor="white", linewidth=1.1,
               label="dopachrome for scale (Ito 2020)")
    ax.annotate("", xy=(GR_PH, GR_COLOUR_LOSS_MIN / 60.0),
                xytext=(GR_PH, t_rearr / 60.0),
                arrowprops=dict(arrowstyle="<->", color=C_ADRENOCHROME, lw=1.5))
    ax.text(GR_PH - 0.1, math.sqrt((GR_COLOUR_LOSS_MIN / 60.0) * (t_rearr / 60.0)),
            f"{t_rearr/GR_COLOUR_LOSS_MIN:.0f}x\nunexplained", fontsize=10.5,
            ha="right", color=C_ADRENOCHROME, fontweight="bold")
    ax.set_yscale("log")
    ax.set_xlabel("pH")
    ax.set_ylabel("half-life (hours, log scale)")
    ax.grid(True, which="both", color=GRID, lw=0.6)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")
    despine(ax)
    title_block(fig, "A two-order-of-magnitude gap nobody has closed",
                "Adrenochrome's measured rearrangement is far too slow to "
                "account for how fast Green and Richter\nwatched the red go. "
                "Oxidation, buffer catalysis, or a loose endpoint: the "
                "experiment to tell them apart is cheap.")
    figure_note(fig, "Rate law fitted to two hydroxide media only, so it cannot "
                     "represent general base catalysis. The gap is real; its "
                     "cause is not established here.")
    save(fig, "fig7_two_pathways")
    plt.close(fig)
    print("\nwrote results/two_pathways.json and results/fig7_two_pathways.png")


if __name__ == "__main__":
    main()
