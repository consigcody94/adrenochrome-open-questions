"""Shared constants, loaders and plot styling for the adrenochrome models.

Nothing in here measures anything. Every physical number is read from
../data/literature_constants.json, which names the paper it came from.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)


def load_constants() -> dict:
    with open(DATA / "literature_constants.json", "r", encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------- plot style

INK = "#14110f"
MUTED = "#6b625a"
PAPER = "#faf7f2"
GRID = "#e3dcd1"
RULE = "#cfc6b8"

# The palette is the compound's own story: clear -> pink -> red -> gold -> dark.
C_ADRENALINE = "#8a9bab"   # colourless / slate
C_QUINONE = "#c2708a"      # transient pink
C_ADRENOCHROME = "#b2182b" # the red
C_ADRENOLUTIN = "#d9a441"  # the gold
C_DARK = "#2b2118"         # melanin-like
ACCENT = "#1f6f78"

# Typography. Humanist sans for everything that is read as data, a serif for
# the figure titles so a figure looks like a page rather than a plot dump.
SANS = ["Segoe UI", "Corbel", "DejaVu Sans"]
SERIF = ["Constantia", "Georgia", "DejaVu Serif"]
MONO = ["Consolas", "DejaVu Sans Mono"]


def style():
    import matplotlib as mpl

    mpl.rcParams.update(
        {
            "figure.facecolor": PAPER,
            "axes.facecolor": PAPER,
            "savefig.facecolor": PAPER,
            "axes.edgecolor": RULE,
            "axes.labelcolor": INK,
            "axes.linewidth": 1.0,
            "axes.grid": True,
            "axes.axisbelow": True,
            "grid.color": GRID,
            "grid.linewidth": 0.7,
            "grid.alpha": 1.0,
            "text.color": INK,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "xtick.labelcolor": INK,
            "ytick.labelcolor": INK,
            "xtick.direction": "out",
            "ytick.direction": "out",
            "xtick.major.size": 4,
            "ytick.major.size": 4,
            "xtick.major.width": 1.0,
            "ytick.major.width": 1.0,
            "font.family": "sans-serif",
            "font.sans-serif": SANS,
            "font.serif": SERIF,
            "font.monospace": MONO,
            "font.size": 10.5,
            "axes.titlesize": 12,
            "axes.titleweight": "bold",
            "axes.titlepad": 10,
            "axes.labelpad": 6,
            "legend.frameon": False,
            "legend.fontsize": 9.5,
            "lines.solid_capstyle": "round",
            "figure.dpi": 140,
            "savefig.dpi": 200,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.3,
        }
    )


def despine(ax, keep=("left", "bottom")):
    for side, spine in ax.spines.items():
        spine.set_visible(side in keep)


# ------------------------------------------------------------ editorial bits


def title_block(fig, kicker, title, subtitle=None, x=0.0, y=1.0):
    """A kicker line, a serif title and an optional standfirst, flush left."""
    fig.text(x, y + 0.055, kicker.upper(), fontsize=9, color=ACCENT,
             fontweight="bold", family="sans-serif", va="bottom")
    fig.text(x, y, title, fontsize=17, color=INK, family="serif",
             fontweight="bold", va="bottom")
    if subtitle:
        fig.text(x, y - 0.05, subtitle, fontsize=10.5, color=MUTED,
                 family="sans-serif", va="top")


def callout(ax, xy, text, xytext, color=None, fontsize=9.5, ha="left",
            arrow=True):
    """A quiet annotation with a hairline leader, for carrying the argument."""
    color = color or INK
    kw = dict(fontsize=fontsize, color=color, ha=ha, va="center",
              family="sans-serif", zorder=6,
              bbox=dict(boxstyle="round,pad=0.42", fc=PAPER, ec=RULE, lw=0.8))
    if arrow:
        kw["arrowprops"] = dict(arrowstyle="-", color=color, lw=1.0,
                                shrinkA=2, shrinkB=4,
                                connectionstyle="arc3,rad=0.12")
    ax.annotate(text, xy=xy, xytext=xytext, textcoords="data", **kw)


def figure_note(fig, text, y=-0.02):
    """A small-print source/caveat line under a figure."""
    fig.text(0.0, y, text, fontsize=8.4, color=MUTED, family="sans-serif",
             va="top", wrap=True)


def save(fig, stem: str):
    for ext in ("png", "svg"):
        fig.savefig(RESULTS / f"{stem}.{ext}")
    print(f"  wrote results/{stem}.png and .svg")


# ------------------------------------------------- CIE colour matching (fit)
# Wyman, Sloan & Shirley 2013, JCGT 2(2):1-11 -- piecewise-Gaussian analytic
# approximation to the CIE 1931 2-degree observer. https://jcgt.org/published/0002/02/01/


def _piecewise_gauss(x, mu, sigma1, sigma2):
    t = (x - mu) * np.where(x < mu, 1.0 / sigma1, 1.0 / sigma2)
    return np.exp(-0.5 * t * t)


def cie_xyz_bar(lam_nm: np.ndarray):
    g = _piecewise_gauss
    x = (
        1.056 * g(lam_nm, 599.8, 37.9, 31.0)
        + 0.362 * g(lam_nm, 442.0, 16.0, 26.7)
        - 0.065 * g(lam_nm, 501.1, 20.4, 26.2)
    )
    y = 0.821 * g(lam_nm, 568.8, 46.9, 40.5) + 0.286 * g(lam_nm, 530.9, 16.3, 31.1)
    z = 1.217 * g(lam_nm, 437.0, 11.8, 36.0) + 0.681 * g(lam_nm, 459.0, 26.0, 13.8)
    return x, y, z


_XYZ_TO_SRGB = np.array(
    [
        [3.2406, -1.5372, -0.4986],
        [-0.9689, 1.8758, 0.0415],
        [0.0557, -0.2040, 1.0570],
    ]
)


def transmittance_to_xyz(lam_nm: np.ndarray, transmittance: np.ndarray) -> np.ndarray:
    """Equal-energy illuminant (E), CIE 1931 2-degree observer.

    Illuminant E rather than D65 so the white point is the solvent itself: a
    cuvette of plain buffer reads as pure white by construction.
    """
    xb, yb, zb = cie_xyz_bar(lam_nm)
    norm = np.trapezoid(yb, lam_nm)
    X = np.trapezoid(transmittance * xb, lam_nm) / norm
    Y = np.trapezoid(transmittance * yb, lam_nm) / norm
    Z = np.trapezoid(transmittance * zb, lam_nm) / norm
    return np.array([X, Y, Z])


def xyz_to_lab(xyz: np.ndarray) -> np.ndarray:
    """CIELAB against the illuminant-E white point (1, 1, 1)."""
    def f(t):
        d = 6.0 / 29.0
        return np.where(t > d**3, np.cbrt(t), t / (3 * d * d) + 4.0 / 29.0)

    fx, fy, fz = f(np.clip(xyz, 0.0, None))
    return np.array([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)])


def transmittance_to_srgb(lam_nm: np.ndarray, transmittance: np.ndarray) -> np.ndarray:
    """sRGB, with the usual transfer curve, from a transmittance spectrum."""
    rgb_lin = _XYZ_TO_SRGB @ transmittance_to_xyz(lam_nm, transmittance)
    rgb_lin = np.clip(rgb_lin, 0.0, 1.0)
    rgb = np.where(
        rgb_lin <= 0.0031308,
        12.92 * rgb_lin,
        1.055 * np.power(rgb_lin, 1 / 2.4) - 0.055,
    )
    return np.clip(rgb, 0.0, 1.0)


def hexcolour(rgb: np.ndarray) -> str:
    return "#%02x%02x%02x" % tuple(int(round(255 * c)) for c in rgb)
