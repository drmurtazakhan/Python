# Run: python scatter_plot_points_only.py

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

# Sample data: Hours studied vs. Test score
hours = np.array([
    1.0, 1.6, 2.2, 2.7, 3.2, 3.7, 4.1, 5.0,
    5.6, 6.1, 6.7, 7.2, 8.1, 9.0, 9.5
])
scores = np.array([
    35.5, 42.0, 39.5, 51.5, 48.0, 57.5, 54.5, 65.0,
    60.5, 72.5, 70.5, 78.5, 83.0, 89.5, 86.0
])

fig, ax = plt.subplots(figsize=(5.8, 5.0), facecolor="white")
# Extra bottom margin (0.28) gives breathing room for both the x-axis label and legend
fig.subplots_adjust(left=0.14, right=0.95, top=0.84, bottom=0.28)

# Plot individual (hours, score) pairs without a connecting or trend line
ax.scatter(
    hours,
    scores,
    s=62,
    color="#2575d6",
    zorder=3,
)

# Axes limits, ticks, and grid for easy visual alignment
ax.set_xlim(0, 10)
ax.set_ylim(0, 102)
ax.set_xticks([0, 5, 10])
ax.set_yticks(np.arange(0, 101, 10))
ax.tick_params(axis="x", labelsize=12, colors="#4b5563", length=0, pad=8)
ax.tick_params(axis="y", labelsize=11, colors="#4b5563", length=4, color="#cbd5e1", pad=8)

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

# Spines matching the clean chart style
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#888888")
ax.spines["left"].set_linewidth(1.2)
ax.spines["bottom"].set_color("#888888")
ax.spines["bottom"].set_linewidth(1.2)

# Title and axis labels
fig.suptitle(
    "Scatter plot",
    x=0.53,
    y=0.94,
    fontsize=16,
    fontweight="bold",
    color="#111827",
)
ax.text(
    -0.13,
    0.5,
    "Test score",
    transform=ax.transAxes,
    fontsize=13,
    color="#4b5563",
    ha="center",
    va="center",
    rotation=90,
)
ax.text(
    0.5,
    -0.16,
    "Hours studied",
    transform=ax.transAxes,
    fontsize=13,
    color="#4b5563",
    ha="center",
    va="top",
)

# Legend placed cleanly below "Hours studied" with plenty of bottom margin
legend_handles = [
    Line2D(
        [0],
        [0],
        marker="o",
        color="none",
        markerfacecolor="#2575d6",
        markeredgecolor="none",
        markersize=9,
        label="One student",
    ),
]

ax.legend(
    handles=legend_handles,
    loc="upper center",
    bbox_to_anchor=(0.5, -0.25),
    ncol=1,
    frameon=False,
    fontsize=12.5,
    labelcolor="#111827",
)

plt.show()