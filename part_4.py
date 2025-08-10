# You're reading a dataset of Pokémon and visualizing how 
# different attributes (like HP, Attack, Defense, etc.) 
# are correlated using Pearson and Spearman methods.

# 🔹 Step 1: Import necessary libraries

import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# seaborn is for making beautiful statistical plots (like heatmaps).

# pandas helps read and manage tabular data (like a CSV file).

# matplotlib.pyplot is for plotting.


# 🔹 Step 2: Load the dataset
df = pd.read_csv("Pokemon.csv", encoding="ISO-8859-1")
# Reads the Pokemon.csv file.
# encoding="ISO-8859-1" handles any special characters in the file (like accented letters).
# df becomes a DataFrame (a table).





# 🔹 Step 3: Select numerical features
features = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']
subset = df[features]
# You choose only the columns related to Pokémon stats.
# subset is now a table with just these 6 columns.


# 🔹 Step 4: Calculate correlation matrices
pearson_corr = subset.corr(method="pearson")
spearman_corr = subset.corr(method="spearman")

# | Type         | Measures                    | Use                                                   |
# | ------------ | --------------------------- | ----------------------------------------------------- |
# | **Pearson**  | **Linear** relationship     | Use when values are normally distributed              |
# | **Spearman** | **Rank-based** relationship | Use when values are **not normal** or are **ordinal** |

# So you're comparing both types to see how relationships differ.

# 🔹 Step 5: Set up the plot area
plt.subplot(1, 2, 1)
sns.heatmap(pearson_corr, annot=True, cmap="coolwarm", fmt=".f")
plt.title("Pearson Correlations")
# subplot(1, 2, 1) means: 1 row, 2 columns → this is the 1st plot.
# sns.heatmap() draws the correlation matrix as a grid.
# annot=True shows the actual numbers inside cells.
# cmap="coolwarm" gives a red–blue color gradient.
# fmt=".f" tries to format the numbers, but this should actually be .1f or .2f — otherwise it shows fmt warning.


# 🔹 Step 7: Plot Spearman correlation heatmap
plt.subplot(1, 2, 2)
sns.heatmap(spearman_corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Spearman Correlations")
# this is the 2nd plot on the same row.
# Same kind of heatmap, but based on Spearman method.
# fmt=".2f" formats values to show 2 decimal places.

# 🔹 Step 8: Adjust layout and show the plot
plt.tight_layout()
plt.show()

# tight_layout() adjusts spacing so the plots don’t overlap.

# plt.show() displays both plots side-by-side.


