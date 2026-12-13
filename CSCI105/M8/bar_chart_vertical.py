# Run: python bar_chart_vertical.py

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

categories = ["Apples", "Bananas", "Cherries", "Dates"]
values = [24, 18, 9, 28]
x_pos = np.arange(len(categories))

fig, ax = plt.subplots(figsize=(5.6, 4.6), facecolor="white")
fig.subplots_adjust(left=0.16, right=0.94, top=0.76, bottom=0.20)

bar_width = 0.56
bar_color = "#2274d6"

# Draw slightly rounded vertical bars using FancyBboxPatch
for x, val in zip(x_pos, values):
    # Slightly clip rounding at y=0 so the base sits cleanly on the x-axis
    bar = FancyBboxPatch(
        (x - bar_width / 2, 0.0),
        bar_width,
        val,
        boxstyle="round,pad=0.0,rounding_size=0.04",
        facecolor=bar_color,
        edgecolor="none",
        zorder=3,
    )
    ax.add_patch(bar)

    # Value label above each bar
    ax.text(
        x,
        val + 0.8,
        f"{val}",
        ha="center",
        va="bottom",
        fontsize=12.5,
        color="#1f2937",
        zorder=4,
    )

# Axes limits, ticks, and grid for easy alignment
ax.set_xlim(-0.55, len(categories) - 0.45)
ax.set_ylim(0, 33)
ax.set_yticks([0, 10, 20, 30])
ax.set_xticks(x_pos)
ax.set_xticklabels(categories, fontsize=12.5, color="#4b5563")
ax.tick_params(axis="y", labelsize=12, colors="#4b5563", length=0, pad=10)
ax.tick_params(axis="x", length=0, pad=10)

# Light grid across y (and subtle vertical gridlines) for visual alignment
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

# Spines matching the clean chart style
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#888888")
ax.spines["left"].set_linewidth(1.2)
ax.spines["bottom"].set_color("#888888")
ax.spines["bottom"].set_linewidth(1.2)

# Title and axis labels
fig.suptitle(
    "Bar chart (vertical)",
    x=0.52,
    y=0.93,
    fontsize=15.5,
    fontweight="bold",
    color="#111827",
)
ax.text(
    -0.02,
    1.05,
    "Units sold",
    transform=ax.transAxes,
    fontsize=12.5,
    color="#4b5563",
    ha="left",
    va="bottom",
)
ax.text(
    0.5,
    -0.24,
    "Fruit (category)",
    transform=ax.transAxes,
    fontsize=13,
    color="#4b5563",
    ha="center",
    va="top",
)

plt.show()