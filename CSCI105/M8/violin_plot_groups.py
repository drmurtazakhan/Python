# Run: python violin_plot_groups.py

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np
from scipy.stats import gaussian_kde

# Reproducible sample data: Group A unimodal around ~50, Group B bimodal around ~33 and ~72
rng = np.random.default_rng(42)
group_a = np.clip(rng.normal(loc=50, scale=14, size=400), 12, 88)
group_b = np.clip(
    np.concatenate([
        rng.normal(loc=33, scale=7, size=200),
        rng.normal(loc=72, scale=7.5, size=200),
    ]),
    10,
    95,
)

fig, ax = plt.subplots(figsize=(5.8, 5.0), facecolor="white")
fig.subplots_adjust(left=0.14, right=0.95, top=0.82, bottom=0.25)

y_grid = np.linspace(0, 100, 300)
max_half_width = 0.36
purple_stroke = "#5c4ae4"
purple_fill = "#cbc3f7"
purple_iqr = "#6552e8"

datasets = [group_a, group_b]
positions = [1.0, 2.0]

for x_center, data in zip(positions, datasets):
    # Compute smooth density curve and scale half-width symmetrically
    kde = gaussian_kde(data, bw_method=0.35)
    density = kde(y_grid)
    # Taper smoothly to 0 at the min/max range of the data for clean endpoints
    mask = (y_grid >= np.min(data)) & (y_grid <= np.max(data))
    y_vals = y_grid[mask]
    w_vals = density[mask]
    w_vals = (w_vals / np.max(w_vals)) * max_half_width
    w_vals[0] = 0.0
    w_vals[-1] = 0.0

    # Left and right contours of the violin
    left_x = x_center - w_vals
    right_x = x_center + w_vals
    poly_x = np.concatenate([left_x, right_x[::-1]])
    poly_y = np.concatenate([y_vals, y_vals[::-1]])

    ax.fill(
        poly_x,
        poly_y,
        facecolor=purple_fill,
        edgecolor=purple_stroke,
        linewidth=2.0,
        alpha=0.85,
        zorder=2,
    )

    # Compute Q1, Median, and Q3
    q1, median, q3 = np.percentile(data, [25, 50, 75])

    # Inner Q1-to-Q3 bar
    iqr_width = 0.075
    ax.plot(
        [x_center, x_center],
        [q1, q3],
        color=purple_iqr,
        linewidth=9.5,
        solid_capstyle="round",
        zorder=3,
    )

    # Median marker (white circle with purple outline)
    ax.scatter(
        [x_center],
        [median],
        s=55,
        facecolor="white",
        edgecolor=purple_stroke,
        linewidth=2.2,
        zorder=4,
    )

# Axes limits, ticks, and grid for visual alignment
ax.set_xlim(0.45, 2.55)
ax.set_ylim(0, 102)
ax.set_yticks([0, 50, 100])
ax.set_xticks(positions)
ax.set_xticklabels(["Group A", "Group B"], fontsize=12.5, color="#4b5563")
ax.tick_params(axis="y", labelsize=12.5, colors="#4b5563", length=0, pad=10)
ax.tick_params(axis="x", length=0, pad=10)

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

# Title
fig.suptitle(
    "Violin plot",
    x=0.52,
    y=0.94,
    fontsize=16,
    fontweight="bold",
    color="#111827",
)

# Legend row: Q1 to Q3 square, Median circle, and "Width = how common" note
legend_handles = [
    Patch(facecolor=purple_iqr, edgecolor="none", label="Q1 to Q3"),
    Line2D(
        [0],
        [0],
        marker="o",
        color="none",
        markerfacecolor="white",
        markeredgecolor=purple_stroke,
        markeredgewidth=2.0,
        markersize=8,
        label="Median",
    ),
    Line2D([0], [0], color="none", label="Width = how common"),
]

ax.legend(
    handles=legend_handles,
    loc="upper center",
    bbox_to_anchor=(0.5, -0.14),
    ncol=3,
    frameon=False,
    fontsize=11.5,
    handlelength=1.1,
    handleheight=1.1,
    columnspacing=1.3,
    labelcolor="#4b5563",
)

# Explanatory caption below the legend
fig.text(
    0.54,
    0.035,
    "Group B is bimodal: two humps, two peaks",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#4b5563",
)

plt.show()