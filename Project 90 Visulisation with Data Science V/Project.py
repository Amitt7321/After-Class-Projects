import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load a sample dataset
df = sns.load_dataset("penguins").dropna()

# Set a clean visual style
sns.set_theme(style="whitegrid")

# 1. Scatter Plot: Two numerical variables (+ categorical color grouping)
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df, x="flipper_length_mm", y="body_mass_g", hue="species", s=80
)
plt.title("Flipper Length vs. Body Mass by Species")
plt.show()

# 2. Regression Plot: Numerical relationship with a trendline
plt.figure(figsize=(8, 5))
sns.regplot(
    data=df,
    x="bill_length_mm",
    y="bill_depth_mm",
    scatter_kws={"alpha": 0.5},
    line_kws={"color": "red"},
)
plt.title("Bill Length vs. Bill Depth (with Linear Trend)")
plt.show()

# 3. Correlation Heatmap: All numerical variables at once
plt.figure(figsize=(7, 5))
corr_matrix = df.select_dtypes(include="number").corr()
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Matrix of Numerical Features")
plt.show()

# 4. Box Plot: Categorical vs. Numerical variable
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="species", y="body_mass_g", hue="sex")
plt.title("Body Mass Distribution across Species and Sex")
plt.show()

# 5. Pair Plot: All pairwise relationships across the entire dataset
sns.pairplot(df, hue="species", diag_kind="kde")
plt.suptitle("Pairwise Relationships Across All Variables", y=1.02)
plt.show()
