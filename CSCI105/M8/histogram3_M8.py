# Run: python histogram_discrete_bins.py

import matplotlib.pyplot as plt
import numpy as np

# Set a fixed random seed so the generated scores are identical every time the script runs
np.random.seed(42)

# Generate 66 simulated scores from a normal distribution (mean = 72, SD = 10),
# clamp values to [51, 90] so none fall outside the range, round to nearest whole number,
# and convert to integer type for discrete score binning
scores = np.random.normal(loc=72, scale=10, size=66)
scores = np.round(np.clip(scores, 51, 90)).astype(int)

# Define inclusive 5-point integer bins: [51, 55], [56, 60], ..., [86, 90]
# np.arange(51, 91, 5) produces start values [51, 56, ..., 86] (stop value 91 is excluded)
bin_starts = np.arange(51, 91, 5)
# Adding 4 makes each bin span 5 inclusive integers (e.g., 51 + 4 = 55)
bin_ends = bin_starts + 4
# Format human-readable tick labels such as "51-55", "56-60", etc.
bin_labels = [f"{start}-{end}" for start, end in zip(bin_starts, bin_ends)]

# Count how many scores fall inside each inclusive [start, end] bin;
# because consecutive bins step by 1 (55 -> 56), no score is double-counted
counts = np.array([
    np.sum((scores >= start) & (scores <= end))
    for start, end in zip(bin_starts, bin_ends)
])

# Multiply bin indices by 1.25 to add extra horizontal spacing between bar centers
# so range labels like "51-55" have breathing room and do not crowd each other
x_positions = np.arange(len(bin_labels)) * 1.25

# Create a figure measuring 7.5 inches wide by 5 inches tall
plt.figure(figsize=(7.5, 5))

# Draw vertical bars for each bin's student count; width=0.85 leaves a visual gap
# between adjacent bars, with white borders and a blue fill (#3182ce)
plt.bar(
    x_positions,
    counts,
    width=0.85,
    edgecolor="white",
    color="#3182ce",
)

# Place the "start-end" bin labels at each bar's horizontal position
plt.xticks(x_positions, bin_labels)

# Add a bold left-aligned two-line title introducing the chart and what it shows
plt.title(
    "1. Histogram\nDistribution of discrete integer scores in inclusive bins",
    loc="left",
    fontsize=11,
    fontweight="bold",
)
# Label the horizontal and vertical axes
plt.xlabel("Exam score bin (inclusive start–end)")
plt.ylabel("Frequency (students)")
# Fix the y-axis upper bound at 20 so the vertical scale stays consistent across runs
plt.ylim(0, 20)
# Add subtle dashed horizontal gridlines behind the bars to help read frequencies
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Automatically adjust subplot padding so titles and axis labels are not clipped
plt.tight_layout()
# Render and display the figure window
plt.show()