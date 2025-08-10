import numpy as np
import matplotlib.pyplot as plt

# part 3

# You are plotting a 3D surface for the function:

# Z = X² + Y²
# This is a paraboloid — a bowl-shaped 3D curve.\


# 🔹 Step 1: Import required library for 3D plotting

from mpl_toolkits.mplot3d import Axes3D

# This imports the 3D plotting toolkit from matplotlib.
# It allows you to make 3D plots using projection='3d'.



# 🔹 Step 2: Create X and Y values
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
# np.linspace(start, stop, num_points) creates 100 evenly spaced numbers between -5 and 5.

# These will form the x- and y-axis values for your grid.


# 🔹 Step 3: Create a grid of X and Y values

X, Y = np.meshgrid(x, y)
# np.meshgrid() makes a grid of all combinations of x and y.
# Think of it like a table with all possible (x, y) coordinate pairs.
# X and Y are both 2D arrays (100×100).

# 🔹 Step 4: Compute Z = X² + Y²

Z = X**2 + Y**2

# For each point (x, y) on the grid, compute the value of Z.
# This forms the "height" (z-axis) at each (x, y) point.
# This is the formula of a 3D paraboloid.


# 🔹 Step 5: Create a 3D plot figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# plt.figure() creates a new plot window.
# add_subplot(111, projection='3d') means:
# You're making one subplot (1x1 grid, position 1)
# You want it to be a 3D plot


# 🔹 Step 6: Plot the surface
ax.plot_surface(X, Y, Z, cmap="viridis")


# plot_surface() draws a smooth 3D surface.
# cmap="viridis" sets the color map to "viridis":
# A smooth, user-friendly gradient
# Great for visual contrast and colorblind users


# 🔹 Step 7: Add a title and display the plot

ax.set_title("3D plot of Z = X^2 + Y^2")



plt.show()

# Adds a title to the 3D graph.

# plt.show() displays the plot window.

