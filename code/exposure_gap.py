"""Figure 8: the concentration gap, and the enzymes that do or do not act.

Two panels, both answering the question "if adrenochrome got into a body, what
would happen?" from different directions.

Left: every concentration in the record on one logarithmic ladder, from the
modelled plasma steady state to the concentrations at which anything has ever
been observed. The gap is the finding. Nothing here is a dose or a
recommendation: these are the concentrations at which published experiments
were run, plotted so the distance between them is visible.

Right: specific activity of five glutathione transferase isoforms on
adrenochrome against aminochrome, from Baez et al. 1997 Table 1. The point is
that GST M2-2, the isoform the protective story is built on, is 235x less
active on adrenochrome, so the aminochrome rescue mechanism does not carry
over. The enzyme that does act on adrenochrome is NQO2, which is not a GST and
so is not on this chart; it is noted in the figure's own annotation.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

from common import (ACCENT, C_ADRENOCHROME, C_ADRENOLUTIN, C_DARK, GRID, INK,
                    MUTED, PAPER, RULE, despine, figure_note, save, style,
                    title_block)

style()

# -- Left panel: concentrations, all in molar ------------------------------
# Each entry: label, concentration (M), source tag, colour
LADDER = [
    ("Modelled plasma steady state\n9 to 181 pM (this work, Q2)",
     9.0e-12, 1.81e-10, C_ADRENOLUTIN),
    ("Most sensitive effect reported\nEC50 3.6 uM",
     3.6e-6, None, C_ADRENOCHROME),
    ("Mitochondrial ATP down ~70%\n75 uM (Huenchuguala 2017)",
     7.5e-5, None, C_ADRENOCHROME),
    ("No LDH leakage up to 100 uM\n(Wheatley, Thandroyen & Opie 1985)",
     1.0e-4, None, ACCENT),
    ("Rat heart necrosis claimed\n140 to 279 uM (Yates 1980)",
     1.4e-4, 2.79e-4, C_DARK),
]

fig = plt.figure(figsize=(13.6, 4.9))
gs = fig.add_gridspec(1, 2, width_ratios=[1.5, 1.0], wspace=0.62)
axL = fig.add_subplot(gs[0, 0])

labels = []
for i, (label, lo, hi, col) in enumerate(LADDER):
    y = len(LADDER) - 1 - i
    labels.append(label)
    if hi is None:
        axL.plot([lo], [y], "o", color=col, ms=10, zorder=5)
    else:
        axL.plot([lo, hi], [y, y], "-", color=col, lw=6, zorder=5,
                 solid_capstyle="round")
        axL.plot([lo, hi], [y, y], "o", color=col, ms=8, zorder=6)

# the gap itself
gap_lo, gap_hi = 1.81e-10, 3.6e-6
axL.axvspan(gap_lo, gap_hi, color=GRID, alpha=0.6, zorder=0)
axL.annotate("", xy=(gap_lo, -0.62), xytext=(gap_hi, -0.62),
             arrowprops=dict(arrowstyle="<->", color=MUTED, lw=1.1))
axL.text(np.sqrt(gap_lo * gap_hi), -0.95,
         f"nothing observed in this band, {gap_hi/gap_lo:,.0f}x wide",
         fontsize=9.4, color=MUTED, family="sans-serif",
         ha="center", va="top", style="italic")

axL.set_xscale("log")
axL.set_xlim(3e-12, 1e-3)
axL.set_ylim(-1.5, len(LADDER) - 0.4)
axL.set_yticks(range(len(LADDER)))
axL.set_yticklabels(labels[::-1], fontsize=9.1)
axL.tick_params(axis="y", length=0, pad=6)
axL.set_xlabel("concentration (mol/L), logarithmic")
axL.grid(axis="x", color=GRID, lw=0.7)
axL.set_axisbelow(True)
despine(axL, keep=("bottom",))

# -- Right panel: GST isoform selectivity ----------------------------------
axR = fig.add_subplot(gs[0, 1])
ISO = ["M2-2", "M1-1", "M3-3", "P1-1", "A1-1"]
AMINO = [148000, 763, 143, 81, 37]
ADREN = [630, 975, np.nan, 21, 4]

yy = np.arange(len(ISO))[::-1]
h = 0.34
axR.barh(yy + h / 2, AMINO, height=h, color=C_ADRENOLUTIN,
         label="aminochrome", zorder=3)
axR.barh(yy - h / 2, [0 if np.isnan(v) else v for v in ADREN], height=h,
         color=C_ADRENOCHROME, label="adrenochrome", zorder=3)

for k, v in enumerate(ADREN):
    if np.isnan(v):
        axR.text(1.6, yy[k] - h / 2, "not determined", fontsize=8.2,
                 color=MUTED, family="sans-serif", va="center")

axR.set_xscale("log")
axR.set_xlim(1, 4e5)
axR.set_yticks(yy)
axR.set_yticklabels([f"GST {i}" for i in ISO])
axR.set_xlabel("specific activity (nmol/min per mg protein), logarithmic")
axR.grid(axis="x", color=GRID, lw=0.7)
axR.set_axisbelow(True)
axR.legend(frameon=False, loc="lower right", fontsize=9.5)
despine(axR, keep=("left", "bottom"))

axR.annotate("235x", xy=(2.2e4, yy[0] + h * 1.6),
             xytext=(2.2e4, yy[0] + h * 1.6),
             fontsize=11, color=INK, family="sans-serif", fontweight="bold",
             ha="center", va="center",
             bbox=dict(boxstyle="round,pad=0.34", fc=PAPER, ec=RULE, lw=0.9))

title_block(
    fig, "question 10 and question 6",
    "The gap, and the defence that does not transfer",
    "Left: every concentration in the published record, on one logarithmic "
    "scale. Right: the enzyme the protective story rests on, measured against "
    "both molecules.",
    x=0.012, y=1.085,
)
figure_note(
    fig,
    "Left: plasma figure is this project's kinetic model (Q2); all others are "
    "the concentrations at which published experiments were run, not doses. "
    "Right: Baez et al., Biochem J 324:25 (1997), Table 1, at 300 uM quinone "
    "and 1 mM glutathione, pH 6.5, 30 C. GST M2-2 is 235x less active on "
    "adrenochrome than on aminochrome, and GST M1-1, the best isoform for "
    "adrenochrome, is itself ~150x weaker than M2-2 is on aminochrome. The "
    "enzyme that does act on adrenochrome, quinone reductase 2, is not a "
    "glutathione transferase and so does not appear here: Fu et al., J Biol "
    "Chem 283:23829 (2008), Km 34 uM, kcat/Km near the diffusion limit.",
    y=-0.035,
)
fig.subplots_adjust(left=0.205, right=0.988, top=0.805, bottom=0.225)
save(fig, "fig8_exposure_gap")
print(f"  gap width: {gap_hi/gap_lo:,.0f}x "
      f"({np.log10(gap_hi/gap_lo):.1f} orders of magnitude)")
