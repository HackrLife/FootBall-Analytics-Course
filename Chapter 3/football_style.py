"""Chapter 3 - the pastel-on-white house style for the football analytics course.

Data credit lines are built in: StatsBomb asks for its logo on anything published from its data,
and the Wyscout public dataset asks for citation (CC BY 4.0).
"""
from __future__ import annotations

from collections import namedtuple
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# ------------------------------------------------------------------ colours
Colour = namedtuple("Colour", ["fill", "edge"])

SKY = Colour("#A9CBEC", "#5B8DB8")
ROSE = Colour("#F6B8C6", "#D0708A")
MINT = Colour("#B0E0CE", "#4FA98A")
PEACH = Colour("#FAD0B0", "#D98B57")
LILAC = Colour("#D0C2EB", "#8F78C4")
BUTTER = Colour("#F8E6A6", "#C9A93E")

CATEGORICAL = [SKY, ROSE, MINT, PEACH, LILAC, BUTTER]  # use in this order

INK = "#2F3A56"        # titles and labels
MUTED = "#6B7488"      # subtitles, captions, tick labels
RULE = "#C9CED8"       # axis lines
GRID = "#EEF1F6"       # gridlines
WHITE = "#FFFFFF"

TEAM_A, TEAM_B = SKY, ROSE
PIZZA_GROUPS = {"Attacking": ROSE, "Possession": SKY, "Defending": MINT}

SEQUENTIAL = LinearSegmentedColormap.from_list("pastel_sequential", ["#FFFFFF", "#DDEBFA", "#A9CBEC", "#6FA0D0", "#3F6FA3"])
DIVERGING = LinearSegmentedColormap.from_list("pastel_diverging", ["#D0708A", "#F6B8C6", "#FFFFFF", "#A9CBEC", "#5B8DB8"])

# ------------------------------------------------------------------ data credits
STATSBOMB_CREDIT = "Data: StatsBomb"
WYSCOUT_CREDIT = "Data: Wyscout public dataset, Pappalardo et al. (2019), CC BY 4.0"


def apply_theme() -> None:
    """Set matplotlib's defaults to the house style. Call once at the top of a notebook."""
    plt.rcParams.update({
        "figure.facecolor": WHITE, "axes.facecolor": WHITE, "savefig.facecolor": WHITE, "savefig.dpi": 200,
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "Helvetica Neue", "Arial", "Roboto", "DejaVu Sans"],
        "font.size": 10, "text.color": INK,
        "axes.edgecolor": RULE, "axes.labelcolor": INK, "axes.labelsize": 10, "axes.labelpad": 8,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "axes.axisbelow": True, "grid.color": GRID, "grid.linewidth": 0.8,
        "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelsize": 9, "ytick.labelsize": 9,
        "xtick.major.size": 0, "ytick.major.size": 0,
        "legend.frameon": False, "legend.fontsize": 9,
    })


def new_figure(title: str, subtitle: str | None = None, figsize=(9, 6.5), **subplot_kw):
    """A figure with a left-aligned bold title and an optional grey subtitle. Returns (fig, ax)."""
    fig, ax = plt.subplots(figsize=figsize, **subplot_kw)
    fig.subplots_adjust(top=0.83 if subtitle else 0.9, bottom=0.11, left=0.1, right=0.96)
    fig.text(0.04, 0.965, title, fontsize=15, fontweight="bold", color=INK, ha="left", va="top")
    if subtitle:
        fig.text(0.04, 0.91, subtitle, fontsize=10, color=MUTED, ha="left", va="top")
    return fig, ax


def credit(fig, source: str = STATSBOMB_CREDIT, note: str | None = None, logo_path: str | None = None) -> None:
    """Add the data credit line (and, for StatsBomb, their logo) along the bottom of a figure.

    Get the StatsBomb logo from the StatsBomb Media Pack and pass its file path as logo_path.
    """
    text = source if not note else f"{source}  |  {note}"
    fig.text(0.04, 0.02, text, fontsize=7.5, color=MUTED, ha="left", va="bottom")
    if logo_path:
        logo_ax = fig.add_axes([0.84, 0.006, 0.12, 0.05])
        logo_ax.imshow(plt.imread(logo_path))
        logo_ax.axis("off")


def style_marks(colour: Colour = SKY) -> dict:
    """Keyword arguments that give scatter points and bars the pastel fill with a darker edge."""
    return {"facecolor": colour.fill, "edgecolor": colour.edge, "linewidth": 0.9}


def label_points(ax, frame, x: str, y: str, label: str = "label", size: float = 8) -> None:
    """Name points. Labels alternate above and below so neighbours do not collide,
    and points near the right-hand edge are labelled on their left so the name is not cut off."""
    low, high = ax.get_xlim()
    for i, (_, row) in enumerate(frame.sort_values(x).iterrows()):
        dy = 4 if i % 2 == 0 else -11
        near_edge = row[x] > low + 0.88 * (high - low)
        ax.annotate(row[label], (row[x], row[y]), xytext=(-5 if near_edge else 5, dy), textcoords="offset points",
                    fontsize=size, color=INK, ha="right" if near_edge else "left")


def save(fig, name: str, folder: str = "outputs") -> Path:
    """Save a figure as a PNG in the outputs folder."""
    path = Path(folder)
    path.mkdir(exist_ok=True)
    target = path / f"{name}.png"
    fig.savefig(target)
    return target
