# -*- coding: utf-8 -*-
"""
Created on Tue Oct 29 13:55:16 2024

@author: MUKhan
"""

import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import numpy as np

# make figure and assign axis objects
fig = plt.figure(figsize=(9, 5.0625))
ax1 = fig.add_subplot(121)
ax2 = fig.add_subplot(122)
fig.subplots_adjust(wspace=0)

# large pie chart parameters (Age>65 exploded on the right)
ratios = [0.1743, 0.8257]
labels = ['Age>65', 'Age<=65']
explode = [0.1, 0.0]
# rotate so that first wedge is split by the x-axis
angle = -180 * ratios[0]
ax1.pie(ratios, autopct='%1.1f%%', startangle=angle,
        colors=['yellow', 'olive'],
        labels=labels, explode=explode)

# small pie chart parameters (Diabetes vs No Diabetes for Age>65)
ratios = [0.7956, 0.2044]
labels = ['No Diabetes', 'Diabetes']
width = .2

angle = 45 * ratios[0]
ax2.pie(ratios, autopct='%1.1f%%', startangle=angle,
        labels=labels, radius=0.5, textprops={'size': 'smaller'},
        colors=['deepskyblue', 'violet'])

ax1.set_title('Age of Participants')
ax2.set_title('Diabetes (Age>65)')

# use ConnectionPatch to draw lines between the two plots
# get the wedge data
theta1, theta2 = ax1.patches[0].theta1, ax1.patches[0].theta2
center, r = ax1.patches[0].center, ax1.patches[0].r

# draw top connecting line
x = r * np.cos(np.pi / 180 * theta2) + center[0]
y = np.sin(np.pi / 180 * theta2) + center[1]
con = ConnectionPatch(xyA=(- width / 2, .5), xyB=(x, y),
                      coordsA="data", coordsB="data", axesA=ax2, axesB=ax1)
con.set_color([0, 0, 0])
con.set_linewidth(2)
ax2.add_artist(con)

# draw bottom connecting line
x = r * np.cos(np.pi / 180 * theta1) + center[0]
y = np.sin(np.pi / 180 * theta1) + center[1]
con = ConnectionPatch(xyA=(- width / 2, -.5), xyB=(x, y), coordsA="data",
                      coordsB="data", axesA=ax2, axesB=ax1)
con.set_color([0, 0, 0])
ax2.add_artist(con)
con.set_linewidth(2)

plt.savefig('PieOfPieAgeGT65.png', dpi=300, bbox_inches='tight')
plt.show()