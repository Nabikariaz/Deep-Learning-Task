import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# 1. Create a new dataframe by filtering all the columns [i.e., features] except N_total, N_bulk,
# N_surface and R_avg columns



df = pd.read_csv("Au_nanoparticle_dataset.csv")
# df now holds all rows and columns from the dataset.


# 🔹 Step 2: Select Specific Columns

new_df = df[["N_total", "N_bulk", "N_surface", "R_avg"]]

# This line selects only 4 columns from the full dataset:

# N_total – Total number of atoms

# N_bulk – Number of atoms inside the bulk

# N_surface – Number of surface atoms

# R_avg – Average radius

# These columns are extracted into a new DataFrame called new_df


# 🔹 Step 3: Print the Result
print(new_df)



# part 2
print("First 20 samples: \n",new_df.head(20))



# part 3
# 🔹 Line 1: Print a label for output
print("\nSummary Statistics (Mean, Standard Deviation, and Quartiles)")
# This is just a text label to show before the statistics.
# \n adds a new line before the label.

# 🔹 Line 2: Generate summary statistics
summary_stats = new_df.describe().T[["mean","std","25%","50%","75%"]]
print(summary_stats)
# This line does 3 things:
#  Step 1: new_df.describe()
# This gives a table of summary statistics for all numeric columns:
# matlab
# Copy
# Edit
#        count       mean       std       min       25%       50%       75%       max
# N_total    ...
# N_bulk     ...
# N_surface  ...
# R_avg      ...
# ✅ Step 2: .T
# This transposes the table — flips rows and columns.
# So each row becomes a variable (like N_total), and the columns are mean, std, 25%, etc.
# ✅ Step 3: [["mean","std","25%","50%","75%"]]
# Selects only these important statistics:
# mean: average value
# std: standard deviation (how spread out the data is)
# 25%: 1st quartile (25% of values are below this)
# 50%: medin
# 75%: 3rd quartile (75% of values are below this)






# part 4
# 🔹 Step 1: Create a large figure
plt.figure(figsize=(20, 5))
# Creates a wide figure of size 20 inches wide × 5 inches tall
# This gives space to draw 4 histograms side by side


# 🔹 Step 2: Loop through each column using enumerate
for idx,column in enumerate(new_df.columns): #enumerate creates numbers against each columns and these numbers are called indexes.
# numerate() gives both:
# idx → index (0, 1, 2, 3)
# column → column name ("N_total", "N_bulk", etc.)
# ✅ You’re looping over each of the 4 columns in new_df.


#  🔹 Step 3: Create a subplot for each histogram
  plt.subplot(1,4,idx+1)
# Divides the figure into 1 row and 4 columns
# Selects the (idx+1)th position:
# idx = 0 → subplot 1
# idx = 1 → subplot 2, and so on

# 🔹 Step 4: Plot histogram for that column
plt.hist(new_df[column],bins = 20 , color = "skyblue", edgecolor= "black") #column is defined within new_df to access all data defined in that column. #bin is count of bars.
#  Plots a histogram of the values in the current column
# bins=20: Divides data into 20 bars
# color="skyblue": Fill color of bars
# edgecolor="black": Adds borders around each bar for clarity


# 🔹 Step 5: Add title, x-label, and y-label
#   Sets the title above the plot
# Labels x-axis as the column name
# Labels y-axis as “Frequency” (how many times values appear in each bin)
plt.title(str(column)+" Histrogram")
plt.xlabel(column)
plt.ylabel('Frequency')

plt.show()




# part 5
# 🔹 Step 1: sns.pairplot(new_df)
sns.pairplot(new_df)

# 🔹 Step 2: plt.suptitle("Seaborn Pairplot", y=1.02)
plt.suptitle("Seaborn Pairplot", y=1.02)

# 🔹 Step 3: plt.show()
plt.show()


# part 6

#  Step 1: g = sns.PairGrid(new_df)
# Creates a grid of subplots (like pairplot) but gives full manual control over each section.
# Works with numerical columns in new_df.
g = sns.PairGrid(new_df)


# 🔹 Step 2: g.map_upper(sns.histplot)
# This fills the upper triangle of the grid with 2D histograms (bar-based heatmaps).
# For example, cell (0, 1) → histogram between N_total and N_bulk.
g.map_upper(sns.histplot)


# 🔹 Step 3: g.map_diag(sns.histplot, kde=True)
# The diagonal is filled with histograms for each single variable.
# kde=True adds a smooth density line (KDE) over the bars, which helps visualize the shape of the data.

# 📌 KDE (Kernel Density Estimation) is a smooth curve representing the data distribution.
g.map_diag(sns.histplot,kde=True) #kde is the diagonal line in between the histogram overall diagram is called kdeplot.



# 🔹 Step 4: g.map_lower(sns.kdeplot)
# The lower triangle is filled with 2D KDE plots — they are like smooth contour maps.
# These are useful to understand data density in pairwise plots.
g.map_lower(sns.kdeplot)

# 🔹 Step 5: plt.suptitle("Customized PairGrid", y=1.02)
# Adds a main title above the full grid
# y=1.02 slightly raises it above the plot
plt.suptitle("Customized PairGrid", y=1.02)
plt.show()


