import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

df = sns.load_dataset("tips")

print("--- FIRST 5 ROWS ---")
print(df.head(), "\n")

print("--- DATASET INFO & MISSING VALUES ---")
print(df.info())
print("\nMissing values per column:\n", df.isnull().sum(), "\n")

print("--- SUMMARY STATISTICS ---")
print(df.describe(), "\n")

df["tip_pct"] = (df["tip"] / df["total_bill"]) * 100

grouped_data = (
    df.groupby(["day", "smoker"], observed=False)[["total_bill", "tip_pct"]]
    .mean()
    .reset_index()
)
print("--- GROUPED DATA (MEAN BY DAY & SMOKER) ---")
print(grouped_data, "\n")

bills_array = df["total_bill"].to_numpy()
tips_array = df["tip"].to_numpy()

print("--- NUMPY CALCULATIONS ---")
print(f"Mean Total Bill: ${np.mean(bills_array):.2f}")
print(f"Median Total Bill: ${np.median(bills_array):.2f}")
print(f"Standard Deviation of Bills: ${np.std(bills_array):.2f}")
print(f"90th Percentile Bill: ${np.percentile(bills_array, 90):.2f}")

corr_matrix = np.corrcoef(bills_array, tips_array)
print(f"Correlation between Bill and Tip: {corr_matrix[0, 1]:.2f}\n")

df["bill_category"] = np.where(bills_array > 25, "High", "Normal")

sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Exploratory Data Analysis Dashboard", fontsize=16, fontweight="bold")

sns.histplot(df["total_bill"], kde=True, ax=axes[0, 0], color="skyblue")
axes[0, 0].set_title("Distribution of Total Bill")
axes[0, 0].set_xlabel("Total Bill ($)")

sns.regplot(
    data=df,
    x="total_bill",
    y="tip",
    ax=axes[0, 1],
    scatter_kws={"alpha": 0.6},
    line_kws={"color": "red"},
)
axes[0, 1].set_title("Total Bill vs. Tip Amount")
axes[0, 1].set_xlabel("Total Bill ($)")
axes[0, 1].set_ylabel("Tip ($)")

sns.boxplot(
    data=df, x="day", y="total_bill", hue="sex", ax=axes[1, 0], palette="Set2"
)
axes[1, 0].set_title("Total Bill by Day and Gender")
axes[1, 0].set_xlabel("Day of Week")
axes[1, 0].set_ylabel("Total Bill ($)")

numeric_df = df.select_dtypes(include=[np.number])
sns.heatmap(
    numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f", ax=axes[1, 1]
)
axes[1, 1].set_title("Correlation Heatmap")

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()