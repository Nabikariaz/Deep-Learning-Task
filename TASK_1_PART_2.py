
# part 2
# Create and visualize 3 distributions using histograms:

# ✅ Exponential distribution

# ✅ Uniform distribution

# ✅ Normal distribution
# (Each with 100,000 random values)

# 🔹 Step 1: Import required libraries

import numpy as np
import matplotlib.pyplot as plt

# # 🔹 Step 2: Generate 100,000 random numbers for each distribution

exp_data = np.random.exponential(scale=1.0, size=100000)   # Exponential
uni_data = np.random.rand(100000)  #generate random float numb b/w 0 and 1 including 0 but excluding 1                        # Uniform [0,1)
norm_data = np.random.normal(loc=0.0, scale=1.0, size=100000)  # Normal (mean=0, std=1)



# # 🔹 Step 3: Plot histograms using plt.hist()
plt.hist(exp_data, density=True, bins=100, histtype="step", color="red", label="Exponential")
plt.hist(uni_data, density=True, bins=100, histtype="step", color="blue", label="Uniform")
plt.hist(norm_data, density=True, bins=100, histtype="step", color="green", label="Normal")

# # density=True: Normalizes the histogram (total area = 1)
# # bins=100: The number of intervals (more bins = smoother curves)
# # histtype="step": Line-style histogram (not filled)
# # color: Line color
# # label: Used to show legend



# # 🔹 Step 4: Set axis range

plt.axis([-2.5, 10, 0, 1.1])

# # This sets the x and y axis limits:
# # x-axis: from -2.5 to 10 (to include negative normal values and exponential tail)
# # y-axis: from 0 to 1.1 (to fit histogram height)



# # 🔹 Step 5: Add labels and show plot
plt.legend(loc="upper right")
plt.title("Random Distributions")
plt.xlabel("Value")
plt.ylabel("Density")


# # show the plot
plt.show()


