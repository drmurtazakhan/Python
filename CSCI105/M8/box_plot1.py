# Run: python boxplot_annotated.py

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

stats_A = {
    "med": 50.0,
    "q1": 35.0,
    "q3": 63.0,
    "whislo": 20.0,
    "whishi": 80.0,
    "fliers": [],
}

stats_B = {
    "med": 62.0,
    "q1": 50.0,
    "q3": 74.0,
    "whislo": 30.0,
    "whishi": 92.0,
    "fliers": [],
}

stats_C = {
    "med": 52.0,
    "q1": 39.0,
    "q3": 65.0,
    "whislo": 25.0,
    "whishi": 86.0,
    "fliers": [97.0],
}

box_data = [stats_A, stats_B, stats_C]
positions = [1.0, 2.0, 3.0]

fig = plt.figure(figsize=(6.4, 5.6), facecolor="white")

# Outer rounded card border
card = FancyBboxPatch(
    (0.015, 0.015),
    0.97,
    0.97,
    boxstyle="round,pad=0.01,rounding_size=0.04",
    transform=fig.transFigure,
    facecolor="white",
    edgecolor="#e5e7eb",
    linewidth=1.5,
    zorder=1,
)
fig.patches.append(card)

# Title and subtitle
fig.text(
    0.055,
    0.91,
    "Box plot",
    fontsize=15,
    fontweight="bold",
    color="#111827",
    zorder=10,
)
fig.text(
    0.055,
    0.855,
    "Median, quartiles, spread and outliers per group",
    fontsize=11.5,
    color="#4b5563",
    zorder=10,
)

# Main plot axes placed above the card patch
ax = fig.add_axes([0.17, 0.21, 0.46, 0.55], zorder=10)
ax.patch.set_alpha(0.0)

bp = ax.bxp(
    box_data,
    positions=positions,
    widths=0.46,
    showfliers=True,
    patch_artist=True,
)

blue_stroke = "#2575d6"
blue_fill = "#cfe0f5"

for box in bp["boxes"]:
    box.set_facecolor(blue_fill)
    box.set_edgecolor(blue_stroke)
    box.set_linewidth(2.0)

for median in bp["medians"]:
    median.set_color(blue_stroke)
    median.set_linewidth(3.5)

for whisker in bp["whiskers"]:
    whisker.set_color(blue_stroke)
    whisker.set_linewidth(2.0)

for cap in bp["caps"]:
    cap.set_color(blue_stroke)
    cap.set_linewidth(2.0)

for flier in bp["fliers"]:
    flier.set_marker("o")
    flier.set_markersize(6.5)
    flier.set_markerfacecolor("white")
    flier.set_markeredgecolor(blue_stroke)
    flier.set_markeredgewidth(2.0)

# Y-axis ticks every 10 units from 0 to 100
ax.set_ylim(0, 100)
ax.set_xlim(0.45, 3.55)
ax.set_yticks(np.arange(0, 101, 10))
ax.set_xticks(positions)
ax.set_xticklabels(["A", "B", "C"], fontsize=12, color="#4b5563")
ax.tick_params(axis="y", labelsize=10.5, colors="#4b5563", length=4, color="#cbd5e1", pad=6)
ax.tick_params(axis="x", length=0, pad=10)

# Light grid across y (and subtle vertical alignment lines)
ax.grid(True, which="major", axis="both", linestyle="--", linewidth=0.7, color="#e5e7eb", zorder=0)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#888888")
ax.spines["left"].set_linewidth(1.2)
ax.spines["bottom"].set_color("#888888")
ax.spines["bottom"].set_linewidth(1.2)

ax.text(
    -0.02,
    1.05,
    "Value",
    transform=ax.transAxes,
    fontsize=11.5,
    color="#4b5563",
    ha="left",
    va="bottom",
)
ax.text(
    0.5,
    -0.23,
    "Group",
    transform=ax.transAxes,
    fontsize=12,
    color="#4b5563",
    ha="center",
    va="top",
)

callout_x_start = 3.26
callout_tick_end = 3.36
callout_text_x = 3.45

annotations = [
    (97.0, "Outlier"),
    (86.0, "Max (whisker)"),
    (65.0, "Q3 (75%)"),
    (52.0, "Median"),
    (39.0, "Q1 (25%)"),
    (25.0, "Min (whisker)"),
]

for y_val, label in annotations:
    start_x = 3.23 if y_val == 97.0 else callout_x_start
    ax.plot(
        [start_x, callout_tick_end],
        [y_val, y_val],
        color="#888888",
        linewidth=1.1,
        clip_on=False,
    )
    ax.text(
        callout_text_x,
        y_val,
        label,
        fontsize=11.5,
        color="#1f2937",
        va="center",
        ha="left",
        clip_on=False,
    )

plt.show()