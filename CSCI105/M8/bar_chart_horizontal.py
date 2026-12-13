# Run: python bar_chart_horizontal.py

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

# Order from bottom to top so Python is at the top and C++ is at the bottom
languages = ["C++", "Java", "JavaScript", "Python"]
percentages = [22, 35, 62, 68]
y_pos = np.arange(len(languages))

fig, ax = plt.subplots(figsize=(6.2, 4.8), facecolor="white")
fig.subplots_adjust(left=0.28, right=0.95, top=0.78, bottom=0.18)

bar_height = 0.56
bar_color = "#16a86c"

# Draw slightly rounded horizontal bars using FancyBboxPatch
for y, pct in zip(y_pos, percentages):
    bar = FancyBboxPatch(
        (0.0, y - bar_height / 2),
        pct,
        bar_height,
        boxstyle="round,pad=0.0,rounding_size=0.08",
        facecolor=bar_color,
        edgecolor="none",
        zorder=3,
    )
    ax.add_patch(bar)

    # White percentage label inside the right end of each bar with clean padding
    ax.text(
        pct - 1.5,
        y,
        f"{pct}",
        ha="right",
        va="center",
        fontsize=12.5,
        fontweight="medium",
        color="white",
        zorder=4,
    )

# Axes limits, ticks, and grid for easy alignment
ax.set_xlim(0, 75)
ax.set_ylim(-0.55, len(languages) - 0.45)
ax.set_xticks([0, 20, 40, 60])
ax.set_yticks(y_pos)
ax.set_yticklabels(languages, fontsize=12.5, color="#4b5563")
ax.tick_params(axis="x", labelsize=12, colors="#4b5563", length=0, pad=10)
ax.tick_params(axis="y", length=0, pad=10)

# Light dashed grid across both axes for visual alignment
ax.grid(
    True,
    which="major",
    axis="both",
    linestyle="--",
    linewidth=0.75,
    color="#d1d5db",
    alpha=0.85,
    zorder=0,
)
ax.set_axisbelow(True)

# Keep left and bottom spines visible
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#888888")
ax.spines["left"].set_linewidth(1.2)
ax.spines["bottom"].set_color("#888888")
ax.spines["bottom"].set_linewidth(1.2)

# Title and axis labels
fig.suptitle(
    "Bar graph (horizontal)",
    x=0.56,
    y=0.93,
    fontsize=15.5,
    fontweight="bold",
    color="#111827",
)
ax.text(
    -0.34,
    0.5,
    "Language",
    transform=ax.transAxes,
    fontsize=13,
    color="#4b5563",
    ha="center",
    va="center",
    rotation=90,
)
ax.text(
    0.5,
    -0.22,
    "Developers using it (%)",
    transform=ax.transAxes,
    fontsize=13,
    color="#4b5563",
    ha="center",
    va="top",
)

plt.show()