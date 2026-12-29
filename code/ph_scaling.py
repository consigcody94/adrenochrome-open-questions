"""From pH 10.65 to blood: how fast can adrenaline oxidise itself in a person,
and would the 1958-63 blood assays have seen the product if it were there?

The 2023 paper's own conclusion is that the slow step of alkaline adrenaline
autoxidation is one-electron reduction of O2 by the *anionic* form of a
phenolic hydroxyl. If that is the rate law, the rate scales with the
phenolate fraction, and the phenolate fraction is set by pH and pKa. That is
enough to carry the measured rate constant from pH 10.65 down to pH 7.4.

What this is not: a measurement, and not a claim about the enzymatic or
metal-catalysed routes, which are the ones that matter in tissue.

Run:  python ph_scaling.py
"""

from __future__ import annotations

import json

import numpy as np
import matplotlib.pyplot as plt

from common import (
    MUTED, PAPER, RULE,
    ACCENT,
    C_ADRENOCHROME,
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
PHYS = K["physiological_comparators"]
PKA_LO, PKA_HI = K["acidity_constants_adrenaline"]["phenolic_pKa_range_used"]


def phenolate_fraction(pH, pKa):
    return 1.0 / (1.0 + 10.0 ** (pKa - pH))


def k_obs_at(pH, pKa):
    """Second-order constant carried from the measured pH 10.65 value."""
    scale = phenolate_fraction(pH, pKa) / phenolate_fraction(RUN["pH"], pKa)
    return RUN["k_obs_M_per_s_second_order"] * scale


def main():
    style()
    out = {}

    o2_plasma = PHYS["plasma_O2_M"]
    adr_plasma = PHYS["plasma_adrenaline_M"]["value"]
    t_half_enz = PHYS["plasma_adrenaline_half_life_s"]["value"]
    nimh_limit_M = K["nimh_detection_limit_1963"]["value_g_per_L"] / 179.17

    print("\npH extrapolation of the measured autoxidation rate")
    print("-" * 64)
    print(f"  measured at pH {RUN['pH']}:  k_obs = {RUN['k_obs_M_per_s_second_order']} /M/s")
    print(f"  phenolic pKa taken over {PKA_LO}-{PKA_HI} (the assignment is disputed)\n")

    rows = []
    for pKa in (PKA_LO, 9.3, PKA_HI):
        k74 = k_obs_at(7.4, pKa)
        kps = k74 * o2_plasma
        th = np.log(2.0) / kps
        share = (1.0 / th) / (1.0 / th + 1.0 / t_half_enz)
        rows.append(dict(pKa=pKa, k_obs=k74, t_half_s=th, share=share))
        print(f"  pKa {pKa:4.1f}:  k_obs(7.4) = {k74:8.2e} /M/s   "
              f"t1/2 = {th/3600:7.1f} h   "
              f"share of adrenaline turnover = {share*100:.3f} %")

    print(f"\n  enzymatic/uptake clearance half-life is about {t_half_enz} s.")
    print("  Non-enzymatic autoxidation is therefore a rounding error on")
    print("  systemic adrenaline turnover, which is what Giulivi & Cadenas")
    print("  meant in 1998 by 'extremely slow or nonexistent' at physiological pH.")
    out["ph74_scaling"] = [
        {k: (round(v, 4) if k == "pKa" else float(v)) for k, v in r.items()} for r in rows
    ]

    # ---- implied steady state, and whether 1963 could have seen it
    patent_near_phys_s = K["adrenochrome_decomposition_patent_1943"][
        "near_physiological_pH_minutes"
    ] * 60.0
    k_loss = np.log(2.0) / patent_near_phys_s

    print("\nimplied steady-state adrenochrome in plasma")
    print("-" * 64)
    print(f"  loss taken from the 1943 patent: t1/2 = {patent_near_phys_s/60:.0f} min "
          f"near physiological pH  -> k = {k_loss:.2e} /s")
    print("  (an upper bound on the lifetime: it ignores glutathione transferase,")
    print("   ascorbate, and the reduction back to adrenaline)\n")

    ss = {}
    for r in rows:
        prod = r["k_obs"] * o2_plasma * adr_plasma
        ac_ss = prod / k_loss
        ss[r["pKa"]] = ac_ss
        print(f"  pKa {r['pKa']:4.1f}:  production = {prod:.2e} M/s  ->  "
              f"[adrenochrome]ss = {ac_ss:.2e} M  ({ac_ss*1e12:.2f} pM)")

    mid = ss[9.3]
    print(f"\n  1963 NIMH assay could see about {nimh_limit_M:.2e} M "
          f"({nimh_limit_M*1e9:.0f} nM).")
    print(f"  Predicted level is {nimh_limit_M/mid:,.0f}x below that limit.")
    print("  So the 1958-63 'we found none' results are exactly what this")
    print("  chemistry predicts. They are consistent with absence AND with")
    print("  presence at a level nobody could then reach. They settle nothing.")
    # 0.189 ng/mL lower limit of quantification for carbazochrome sodium
    # sulfonate in human plasma (MW ~299), Hu et al. 2014.
    lcms = (0.189e-9 * 1000.0) / 299.0
    print(f"\n  A modern LC-MS/MS method reaches ~{lcms:.2e} M for the stable")
    print(f"  derivative, i.e. about {lcms/mid:,.0f}x the predicted parent level:")
    print(f"  {np.log10(lcms/mid):.1f} orders of magnitude short, not four.")
    print("  Nobody has pointed one at the parent compound.")

    out["steady_state_M"] = {str(k): float(v) for k, v in ss.items()}
    out["nimh_1963_limit_M"] = float(nimh_limit_M)
    out["orders_of_magnitude_1963_short"] = round(float(np.log10(nimh_limit_M / mid)), 2)
    out["modern_lcmsms_yardstick_M"] = float(lcms)
    out["orders_of_magnitude_modern_short"] = round(float(np.log10(lcms / mid)), 2)

    # ------------------------------------------------------------- figure
    fig, axes = plt.subplots(1, 2, figsize=(13.0, 4.6),
                             gridspec_kw={"wspace": 0.46})

    ax = axes[0]
    pHs = np.linspace(6.5, 12.0, 400)
    for pKa, ls in ((PKA_LO, ":"), (9.3, "-"), (PKA_HI, "--")):
        th = np.log(2.0) / (k_obs_at(pHs, pKa) * o2_plasma)
        ax.semilogy(pHs, th / 3600.0, ls, color=C_ADRENOCHROME, lw=2.0,
                    label=f"phenolic p$K_a$ = {pKa}")
    ax.axvline(7.4, color=ACCENT, lw=1.3)
    ax.text(7.42, 0.04, "blood", color=ACCENT, fontsize=9, rotation=90,
            va="bottom", ha="left", fontweight="bold",
            transform=ax.get_xaxis_transform())
    ax.axvline(RUN["pH"], color=INK, lw=1.0, alpha=0.5)
    ax.text(RUN["pH"] + 0.07, 0.04, "the assay", color=MUTED, fontsize=9,
            rotation=90, va="bottom", ha="left",
            transform=ax.get_xaxis_transform())
    ax.axhline(t_half_enz / 3600.0, color=C_DARK, lw=1.3, ls="-.")
    ax.annotate("enzymatic clearance (~2 min)", xy=(9.3, t_half_enz / 3600.0 * 1.35),
                fontsize=8.5, color=C_DARK)
    ax.set_xlabel("pH")
    ax.set_ylabel("half-life of adrenaline to autoxidation (h)")
    ax.set_title("Three pH units is four orders of magnitude")
    leg = ax.legend(fontsize=8.6, loc="upper right", borderpad=0.7,
                    frameon=True, facecolor=PAPER, edgecolor=RULE)
    leg.get_frame().set_linewidth(0.8)
    despine(ax)

    ax = axes[1]
    levels = {
        "predicted steady state\nin plasma": mid,
        "1963 NIMH blood assay\ndetection limit": nimh_limit_M,
        "modern LC-MS/MS\n(stable derivative)": lcms,
        "adrenaline in plasma": adr_plasma,
    }
    cols = [C_ADRENOCHROME, C_DARK, ACCENT, "#8a9bab"]
    ys = np.arange(len(levels))[::-1]
    ax.barh(ys, [np.log10(v) + 15 for v in levels.values()], color=cols, height=0.52)
    for y, (lbl, v) in zip(ys, levels.items()):
        ax.text(np.log10(v) + 15 + 0.12, y, f"{v:.1e} M", va="center", fontsize=9)
    ax.set_yticks(ys)
    ax.set_yticklabels(list(levels.keys()), fontsize=8.8)
    ax.set_xlim(0, 12.2)
    ax.set_xticks(range(0, 11, 2))
    ax.set_xticklabels([f"$10^{{{v-15}}}$" for v in range(0, 11, 2)])
    ax.set_xlabel("concentration (M)")
    ax.set_title("Why 'we found none' was never going to settle it")
    ax.grid(axis="y", visible=False)
    despine(ax, keep=("bottom",))
    ax.spines["bottom"].set_visible(True)

    fig.text(0.0, 1.14, "QUESTION 2  ·  COULD ANYONE HAVE DETECTED IT?",
             fontsize=9, color=ACCENT, fontweight="bold", va="bottom",
             transform=fig.transFigure)
    fig.text(0.0, 1.03,
             "Carrying one rate constant from a carbonate buffer into a vein",
             fontsize=17, color=INK, family="serif", fontweight="bold",
             va="bottom", transform=fig.transFigure)
    fig.text(0.0, -0.09,
             "The era's best assay sat 6x to 121x above the level this "
             "chemistry predicts, about 28x at mid-range (Millar 1959 thesis, "
             "p.44). An earlier version of this figure said 2,850x, which came "
             "from a 1963 C&EN remark and was wrong by 100x.",
             fontsize=8.6, color=MUTED, va="top", transform=fig.transFigure)
    save(fig, "fig3_ph_scaling")
    plt.close(fig)

    with open(RESULTS / "ph_scaling_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print("\n  wrote results/ph_scaling_results.json")


if __name__ == "__main__":
    main()
