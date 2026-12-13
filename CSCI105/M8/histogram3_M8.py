# Run: python histogram_discrete_bins.py

import matplotlib.pyplot as plt
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Generate mock integer exam scores clustered around 72, clipped between 51 and 90
scores = np.random.normal(loc=72, scale=10, size=66)
scores = np.round(np.clip(scores, 51, 90)).astype(int)

# Define inclusive integer bins: 51-55, 56-60, ..., 86-90
bin_starts = np.arange(51, 91, 5)
bin_ends = bin_starts + 4
bin_labels = [f"{start}-{end}" for start, end in zip(bin_starts, bin_ends)]

# Count how many scores fall into each inclusive [start, end] bin
counts = np.array([
    np.sum((scores >= start) & (scores <= end))
    for start, end in zip(bin_starts, bin_ends)
])

# Space bar centers slightly apart so labels have breathing room without crowding
x_positions = np.arange(len(bin_labels)) * 1.25

plt.figure(figsize=(7.5, 5))

plt.bar(
    x_positions,
    counts,
    width=0.85,  # Leaves a clean gap between bars
    edgecolor="white",
    color="#3182ce",
)

plt.xticks(x_positions, bin_labels)

# Titles and labels matching the style
plt.title(
    "1. Histogram\nDistribution of discrete integer scores in inclusive bins",
    loc="left",
    fontsize=11,
    fontweight="bold",
)
plt.xlabel("Exam score bin (inclusive start–end)")
plt.ylabel("Frequency (students)")
plt.ylim(0, 20)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()