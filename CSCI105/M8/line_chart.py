# Run: python line_chart_visits.py

import matplotlib.pyplot as plt
import numpy as np

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"]
x_pos = np.arange(len(months))

# Monthly visits (in thousands)
visits_2026 = np.array([31.0, 38.0, 35.0, 50.0, 62.0, 70.0, 85.0])
visits_2025 = np.array([21.0, 26.0, 39.5, 37.5, 45.0, 54.0, 57.5])

fig, ax = plt.subplots(figsize=(6.0, 5.0), facecolor="white")
fig.subplots_adjust(left=0.14, right=0.95, top=0.76, bottom=0.18)

# 2026 line with circular markers and thin white border
ax.plot(
    x_pos,
    visits_2026,
    color="#2575d6",
    linewidth=2.6,
    marker="o",
    markersize=8.5,
    markerfacecolor="#2575d6",
    markeredgecolor="white",
    markeredgewidth=1.5,
    label="2026",
    zorder=3,
)

# 2025 dashed comparison line
ax.plot(
    x_pos,
    visits_2025,
    color="#f05a24",
    linewidth=2.4,
    linestyle=(0, (3.5, 2.0)),
    label="2025",
    zorder=2,
)

# Axes limits, ticks, and grid for easy visual alignment
ax.set_xlim(-0.2, len(months) - 0.8)
ax.set_ylim(0, 102)
ax.set_xticks(x_pos)
ax.set_xticklabels(months, fontsize=12, color="#4b5563")
ax.set_yticks(np.arange(0, 101, 10))
ax.tick_params(axis="x", labelsize=12, colors="#4b5563", length=0, pad=10)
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
    "Line chart",
    x=0.45,
    y=0.94,
    fontsize=16,
    fontweight="bold",
    color="#111827",
)
ax.text(
    -0.13,
    0.5,
    "Visits (thousands)",
    transform=ax.transAxes,
    fontsize=12.5,
    color="#4b5563",
    ha="center",
    va="center",
    rotation=90,
)
ax.text(
    0.5,
    -0.21,
    "Month",
    transform=ax.transAxes,
    fontsize=12.5,
    color="#4b5563",
    ha="center",
    va="top",
)

# Legend positioned above the plot area
ax.legend(
    loc="lower right",
    bbox_to_anchor=(1.0, 1.03),
    ncol=2,
    frameon=False,
    fontsize=12,
    handlelength=1.8,
    columnspacing=1.6,
    labelcolor="#4b5563",
)

plt.show()