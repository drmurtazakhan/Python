# Run: python pie_chart_budget.py

import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# Budget shares and colors
labels = ["Housing", "Food", "Transport", "Other"]
sizes = [40, 25, 20, 15]
colors = ["#2575d6", "#eb6834", "#15a86c", "#e6a300"]

fig, ax = plt.subplots(figsize=(6.2, 4.4), facecolor="white")
fig.subplots_adjust(left=0.05, right=0.62, top=0.82, bottom=0.16)

# Start at 90 degrees (12 o'clock) and go clockwise so 40% sits on the right
wedges, texts, autotexts = ax.pie(
    sizes,
    colors=colors,
    startangle=90,
    counterclock=False,
    autopct="%1.0f%%",
    pctdistance=0.62,
    wedgeprops={"edgecolor": "white", "linewidth": 2.5},
)

# Style percentage text inside slices (dark text on the light-yellow 15% slice)
for autotext, pct in zip(autotexts, sizes):
    autotext.set_fontsize(13)
    autotext.set_fontweight("medium")
    autotext.set_color("#1f2937" if pct == 15 else "white")

ax.axis("equal")

# Title centered across the figure
fig.suptitle(
    "Pie chart",
    x=0.5,
    y=0.94,
    fontsize=15,
    fontweight="bold",
    color="#111827",
)

# Right-side legend with square swatches and "Label XX%" entries
legend_handles = [
    Patch(facecolor=col, edgecolor="none", label=f"{lbl} {val}%")
    for lbl, val, col in zip(labels, sizes, colors)
]
ax.legend(
    handles=legend_handles,
    loc="center left",
    bbox_to_anchor=(1.02, 0.5),
    frameon=False,
    fontsize=12,
    labelspacing=1.0,
    handlelength=1.2,
    handleheight=1.2,
)

# Caption below the chart
fig.text(
    0.52,
    0.05,
    "Monthly budget (slice = share of total)",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#4b5563",
)

plt.show()