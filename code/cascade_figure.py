"""The hero diagram: the whole cascade, with the colours it really makes.

Every swatch below is rendered, not picked. Each species' model absorbance
spectrum is converted to transmittance, integrated against the CIE 1931
2-degree observer under an equal-energy illuminant, and written out as sRGB.
So the colour on the page is the colour the published extinction coefficients
imply for a 1 cm cell at a stated concentration.

Run:  python cascade_figure.py
"""

from __future__ import annotations

import json

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

from common import (
    ACCENT, C_ADRENALINE, C_ADRENOCHROME, C_ADRENOLUTIN, C_DARK, C_QUINONE,
    INK, MUTED, PAPER, RESULTS, RULE, hexcolour, save, style,
    transmittance_to_srgb,
)
import colour as CL

LAM = CL.LAM


def rendered(species, conc_M, path_cm=1.0):
    A = CL.SPEC[species] * conc_M * path_cm
    return hexcolour(transmittance_to_srgb(LAM, np.power(10.0, -A)))


def box(ax, x, y, w, h, face, label, sub, textcol=None, lw=1.1):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.02",
        facecolor=face, edgecolor=RULE, linewidth=lw, zorder=3))
    tc = textcol or INK
    ax.text(x + w / 2, y + h * 0.60, label, ha="center", va="center",
            fontsize=11.5, fontweight="bold", color=tc, zorder=4)
    ax.text(x + w / 2, y + h * 0.26, sub, ha="center", va="center",
            fontsize=8.6, color=tc, alpha=0.85, zorder=4)


def arrow(ax, x0, x1, y, label, sub=None, col=None):
    col = col or MUTED
    ax.add_patch(FancyArrowPatch(
        (x0, y), (x1, y), arrowstyle="-|>", mutation_scale=15,
        color=col, linewidth=1.5, zorder=2,
        shrinkA=0, shrinkB=0))
    xm = (x0 + x1) / 2
    ax.text(xm, y + 0.040, label, ha="center", va="bottom", fontsize=8.8,
            color=INK, fontweight="bold")
    if sub:
        ax.text(xm, y - 0.040, sub, ha="center", va="top", fontsize=8.0,
                color=MUTED)


def main():
    style()
    conc = 1.0e-3          # 1 mM: a preparative concentration, where red is red

    swatches = {k: rendered(k, conc) for k in
                ("adrenaline", "adrenochrome", "adrenolutin", "dark")}

    fig = plt.figure(figsize=(12.4, 6.5))
    ax = fig.add_axes([0.0, 0.0, 1.0, 0.80])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # ---------------------------------------------------------------- title
    fig.text(0.0, 0.975, "ADRENALINE, LEFT IN THE AIR", fontsize=10,
             color=ACCENT, fontweight="bold", va="bottom")
    fig.text(0.0, 0.905, "Clear, pink, red, then dark", fontsize=23,
             color=INK, family="serif", fontweight="bold", va="bottom")
    fig.text(0.0, 0.885,
             "Every swatch is rendered from the published extinction "
             "coefficients through the CIE 1931 observer — not chosen. "
             "1 mM, 1 cm path.",
             fontsize=10.5, color=MUTED, va="top")

    # ---------------------------------------------------------------- chain
    y, h, w, gap = 0.58, 0.22, 0.135, 0.12
    xs = [0.05 + i * (w + gap) for i in range(4)]
    species = [
        ("adrenaline", "Adrenaline", "colourless", C_ADRENALINE),
        ("adrenochrome", "Adrenochrome", "the red, $\\lambda_{max}$ 480 nm",
         C_ADRENOCHROME),
        ("adrenolutin", "Adrenolutin", "the gold, 347 nm", C_ADRENOLUTIN),
        ("dark", "Dark products", "melanin-like, uncharacterised", C_DARK),
    ]
    for x, (key, name, sub, accent) in zip(xs, species):
        face = swatches[key]
        # a thin colour rule above each box, in the species' signature colour
        ax.add_patch(Rectangle((x, y + h + 0.012), w, 0.016, facecolor=accent,
                               edgecolor="none", zorder=4))
        box(ax, x, y, w, h, face, name, sub)
        ax.text(x + w / 2, y - 0.045, face, ha="center", va="top",
                fontsize=8.2, color=MUTED, family="monospace")

    ymid = y + h / 2
    steps = [
        ("+ O$_2$, base, metals", "steeply pH-dependent"),
        ("rearranges", "$t_{1/2}$ disputed"),
        ("polymerises", "products unknown"),
    ]
    for i, (lab, sub) in enumerate(steps):
        x0 = xs[i] + w + 0.012
        x1 = xs[i + 1] - 0.012
        arrow(ax, x0, x1, ymid, lab, sub)

    # the transient nobody sees, marked on the first step
    xq = (xs[0] + w + xs[1]) / 2
    ax.add_patch(Rectangle((xq - 0.016, ymid - 0.013), 0.032, 0.026,
                           facecolor=C_QUINONE, edgecolor=PAPER, lw=1.4,
                           zorder=5))
    ax.text(xq, ymid - 0.100, "via the\nsemiquinone", ha="center", va="top",
            fontsize=7.8, color=C_QUINONE, fontweight="bold", linespacing=1.4)

    # ------------------------------------------------- the three findings
    fig.text(0.0, 0.30, "WHAT THE NUMBERS SAY WHEN YOU RUN THEM FORWARD",
             fontsize=9.5, color=ACCENT, fontweight="bold", va="bottom")

    # These three replaced an earlier set that advertised 40x, 2 850x and 8x.
    # All three of those were withdrawn: the 40x extinction-coefficient
    # conflict dissolved once the 2022 source was read in full, the 2 850x
    # detection-limit shortfall came from a 1963 C&EN remark rather than a
    # primary source and was wrong by 100x, and the 8x figure was framed
    # against a "patent" that turned out to be Green and Richter 1937. The
    # three below are the current, sourced numbers.
    findings = [
        ("73×",
         "Green and Richter's 35 minutes\nagainst Heacock and Mattok's\nrate "
         "law, same conditions.",
         ACCENT),
        ("28×",
         "How far the era's best assay sat\nbelow the level this chemistry\n"
         "predicts. Range 6x to 121x.",
         C_ADRENOCHROME),
        ("235×",
         "How much less active the famous\nprotective enzyme is on\n"
         "adrenochrome than aminochrome.",
         C_ADRENOLUTIN),
    ]
    fy, fh, fw = 0.03, 0.235, 0.30
    for i, (big, text, col) in enumerate(findings):
        fx = 0.012 + i * 0.329
        ax.add_patch(FancyBboxPatch(
            (fx, fy), fw, fh, boxstyle="round,pad=0.012,rounding_size=0.02",
            facecolor="#f3ede3", edgecolor=RULE, linewidth=1.0, zorder=3))
        ax.add_patch(Rectangle((fx, fy), 0.006, fh, facecolor=col,
                               edgecolor="none", zorder=4))
        ax.text(fx + 0.028, fy + fh * 0.70, big, ha="left", va="center",
                fontsize=21, fontweight="bold", color=col, family="serif",
                zorder=4)
        ax.text(fx + 0.028, fy + fh * 0.28, text, ha="left", va="center",
                fontsize=9.2, color=INK, linespacing=1.5, zorder=4)

    fig.text(0.0, -0.035,
             "Model bands at the literature centres; widths assumed "
             "(60–110 nm FWHM), so hue is indicative and depth is not. "
             "Sources in data/literature_constants.json.",
             fontsize=8.4, color=MUTED, va="top")

    save(fig, "fig0_cascade")
    plt.close(fig)

    with open(RESULTS / "cascade_swatches.json", "w", encoding="utf-8") as fh:
        json.dump({"concentration_M": conc, "path_cm": 1.0,
                   "swatches": swatches}, fh, indent=2)
    print("  swatches at 1 mM, 1 cm:")
    for k, v in swatches.items():
        print(f"    {k:13s} {v}")


if __name__ == "__main__":
    main()
