
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

from scipy.stats import shapiro
from matplotlib.patches import Patch


# ==========================================
# CREATE OUTPUT FOLDER
# ==========================================

os.makedirs("analysis_output", exist_ok=True)


# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("country_population_data.csv")

# Convert Population column into numeric format
df["Population"] = pd.to_numeric(
    df["Population"], errors="coerce"
)

# Remove rows with missing population values
df = df.dropna(subset=["Population"])

print("\n========== DATASET OVERVIEW ==========")

print("\nTotal Countries:", len(df))

print("\nDataset Columns:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nFirst 10 Countries:")
print(df.head(10).to_string(index=False))

print("\n========== STEP 1 COMPLETED ==========")


# ==========================================
# 2. MISSING VALUE ANALYSIS
# ==========================================

print("\n========== MISSING VALUE ANALYSIS ==========")

print("\nMissing Values in Each Column:")
print(df.isnull().sum())

total_missing = df.isnull().sum().sum()

print("\nTotal Missing Values:", total_missing)


# ==========================================
# 3. DUPLICATE VALUE ANALYSIS
# ==========================================

print("\n========== DUPLICATE VALUE ANALYSIS ==========")

duplicates = df.duplicated().sum()

print("\nTotal Duplicate Records:", duplicates)

if duplicates > 0:
    print("\nDuplicate Records:")
    print(df[df.duplicated()].to_string(index=False))
else:
    print("\nNo Duplicate Records Found.")


# ==========================================
# 4. POPULATION STATISTICAL ANALYSIS
# ==========================================

print("\n========== POPULATION STATISTICAL ANALYSIS ==========")

total_population = df["Population"].sum()
average_population = df["Population"].mean()
maximum_population = df["Population"].max()
minimum_population = df["Population"].min()
median_population = df["Population"].median()

print("\nTotal Countries:", len(df))
print("Total Population:", f"{total_population:,}")
print("Average Population:", f"{average_population:,.2f}")
print("Maximum Population:", f"{maximum_population:,}")
print("Minimum Population:", f"{minimum_population:,}")
print("Median Population:", f"{median_population:,.2f}")


# Country with highest population
highest = df.loc[df["Population"].idxmax()]

print("\nCountry with Highest Population:")
print(highest.to_string())


# Country with lowest population
lowest = df.loc[df["Population"].idxmin()]

print("\nCountry with Lowest Population:")
print(lowest.to_string())


# ==========================================
# 5. POPULATION PATTERN ANALYSIS
# ==========================================

print("\n========== POPULATION PATTERN ANALYSIS ==========")

# Countries above average
above_average = df[
    df["Population"] > average_population
]

print("\nCountries Above Average Population:")
print(above_average.to_string(index=False))

print("\nTotal Countries Above Average:", len(above_average))


# Countries below average
below_average = df[
    df["Population"] < average_population
]

print("\nCountries Below Average Population:")
print(below_average.to_string(index=False))

print("\nTotal Countries Below Average:", len(below_average))


# ==========================================
# 6. HYPOTHESIS TESTING
# ==========================================

print("\n========== HYPOTHESIS TESTING ==========")

# Shapiro-Wilk Normality Test

statistic, p_value = shapiro(df["Population"])

alpha = 0.05

print("\nTest: Shapiro-Wilk Normality Test")

print("\nNull Hypothesis (H0):")
print("Country population data follows a normal distribution.")

print("\nAlternative Hypothesis (H1):")
print("Country population data does not follow a normal distribution.")

print("\nSignificance Level:", alpha)

print("\nTest Statistic:", statistic)
print("P-value:", p_value)

if p_value < alpha:

    hypothesis_result = "Reject the Null Hypothesis"

    hypothesis_conclusion = (
        "Country population data does not follow "
        "a normal distribution."
    )

else:

    hypothesis_result = "Fail to Reject the Null Hypothesis"

    hypothesis_conclusion = (
        "There is insufficient evidence to conclude "
        "that population data differs from a normal distribution."
    )

print("\nHypothesis Testing Result:")
print(hypothesis_result)

print("\nConclusion:")
print(hypothesis_conclusion)


# ==========================================
# 7. TOP 10 MOST POPULATED COUNTRIES
# ==========================================

print("\n========== TOP 10 MOST POPULATED COUNTRIES ==========")

top_10 = df.nlargest(10, "Population").copy()

print(top_10.to_string(index=False))


# ==========================================
# 8. BOTTOM 10 LEAST POPULATED COUNTRIES
# ==========================================

print("\n========== BOTTOM 10 LEAST POPULATED COUNTRIES ==========")

bottom_10 = df.nsmallest(10, "Population").copy()

print(bottom_10.to_string(index=False))


# ==========================================
# 9. DATA VISUALIZATION
# ==========================================

sns.set_theme(style="whitegrid")


# ------------------------------------------
# GRAPH 1: TOP 10 MOST POPULATED COUNTRIES
# ------------------------------------------

plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_10,
    x="Population",
    y="Country"
)

plt.title(
    "Top 10 Most Populated Countries",
    fontsize=15
)

plt.xlabel("Population")
plt.ylabel("Country")

plt.ticklabel_format(
    style="plain",
    axis="x"
)

plt.tight_layout()

plt.savefig(
    "analysis_output/top_10_populated_countries.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ------------------------------------------
# GRAPH 2: POPULATION DISTRIBUTION
# ------------------------------------------

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="Population",
    bins=20,
    kde=True
)

plt.title(
    "Population Distribution Across Countries",
    fontsize=15
)

plt.xlabel("Population")
plt.ylabel("Number of Countries")

plt.ticklabel_format(
    style="plain",
    axis="x"
)

plt.tight_layout()

plt.savefig(
    "analysis_output/population_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ------------------------------------------
# GRAPH 3: TOP 10 VS BOTTOM 10 COMPARISON
# ------------------------------------------

top_10["Category"] = "Top 10"
bottom_10["Category"] = "Bottom 10"

comparison = pd.concat(
    [top_10, bottom_10]
)

colors = comparison["Category"].map({
    "Top 10": "steelblue",
    "Bottom 10": "darkorange"
})

plt.figure(figsize=(14, 10))

plt.barh(
    comparison["Country"],
    comparison["Population"],
    left=1,
    color=colors
)

# Logarithmic scale
plt.xscale("log")

plt.title(
    "Top 10 vs Bottom 10 Countries by Population",
    fontsize=16
)

plt.xlabel("Population (Logarithmic Scale)")
plt.ylabel("Country")

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.6
)

legend_items = [
    Patch(facecolor="steelblue", label="Top 10"),
    Patch(facecolor="darkorange", label="Bottom 10")
]

plt.legend(
    handles=legend_items,
    title="Category"
)

plt.tight_layout()

plt.savefig(
    "analysis_output/top_vs_bottom_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==========================================
# 10. COMPLETION MESSAGE
# ==========================================

print("\n========== EDA ANALYSIS COMPLETED ==========")

print("\nAll graphs have been saved successfully.")

print("\nOutput Folder: analysis_output")

print("\nGenerated Graphs:")

print("1. top_10_populated_countries.png")
print("2. population_distribution.png")
print("3. top_vs_bottom_comparison.png")

print("\n========== TASK COMPLETED SUCCESSFULLY ==========")


# ==========================================
# 11. SAVE EDA ANALYSIS REPORT
# ==========================================

with open(
    "analysis_output/analysis_summary.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("COUNTRY POPULATION DATA - EDA REPORT\n")
    file.write("=" * 55 + "\n\n")


    # --------------------------------------
    # 1. DATASET OVERVIEW
    # --------------------------------------

    file.write("1. DATASET OVERVIEW\n")
    file.write("-" * 35 + "\n")

    file.write(f"Total Countries: {len(df)}\n")

    file.write(
        f"Dataset Columns: {', '.join(df.columns)}\n\n"
    )


    # --------------------------------------
    # 2. DATA QUALITY ANALYSIS
    # --------------------------------------

    file.write("2. DATA QUALITY ANALYSIS\n")
    file.write("-" * 35 + "\n")

    file.write(
        f"Total Missing Values: {df.isnull().sum().sum()}\n"
    )

    file.write(
        f"Total Duplicate Records: {df.duplicated().sum()}\n\n"
    )


    # --------------------------------------
    # 3. POPULATION STATISTICS
    # --------------------------------------

    file.write("3. POPULATION STATISTICS\n")
    file.write("-" * 35 + "\n")

    file.write(
        f"Total Population: {total_population:,.0f}\n"
    )

    file.write(
        f"Average Population: {average_population:,.2f}\n"
    )

    file.write(
        f"Maximum Population: {maximum_population:,}\n"
    )

    file.write(
        f"Minimum Population: {minimum_population:,}\n"
    )

    file.write(
        f"Median Population: {median_population:,.2f}\n\n"
    )


    # --------------------------------------
    # 4. POPULATION PATTERNS
    # --------------------------------------

    file.write("4. POPULATION PATTERNS\n")
    file.write("-" * 35 + "\n")

    file.write(
        f"Countries Above Average: {len(above_average)}\n"
    )

    file.write(
        f"Countries Below Average: {len(below_average)}\n\n"
    )


    # --------------------------------------
    # 5. TOP 10 COUNTRIES
    # --------------------------------------

    file.write("5. TOP 10 MOST POPULATED COUNTRIES\n")
    file.write("-" * 35 + "\n")

    file.write(
        top_10.drop(columns=["Category"]).to_string(index=False)
    )

    file.write("\n\n")


    # --------------------------------------
    # 6. BOTTOM 10 COUNTRIES
    # --------------------------------------

    file.write("6. BOTTOM 10 LEAST POPULATED COUNTRIES\n")
    file.write("-" * 35 + "\n")

    file.write(
        bottom_10.drop(columns=["Category"]).to_string(index=False)
    )

    file.write("\n\n")


       # --------------------------------------
    # 7. MEANINGFUL ANALYSIS QUESTIONS
    # --------------------------------------

    file.write("7. MEANINGFUL ANALYSIS QUESTIONS\n")
    file.write("-" * 35 + "\n")

    # Question 1
    file.write("\n1. Which country has the highest population?\n")
    file.write(
        f"Answer: {highest['Country']} "
        f"({highest['Population']:,})\n"
    )

    # Question 2
    file.write("\n2. Which country has the lowest population?\n")
    file.write(
        f"Answer: {lowest['Country']} "
        f"({lowest['Population']:,})\n"
    )

    # Question 3
    file.write("\n3. How many countries are above the average?\n")
    file.write(
        f"Answer: {len(above_average)} countries\n"
    )

    # Question 4
    file.write("\n4. How is population distributed?\n")
    file.write(
        "Answer: Population is highly concentrated in a "
        "small number of countries, while most countries "
        "have comparatively smaller populations.\n"
    )

    # Question 5
    file.write("\n5. Which countries have the largest world population share?\n")

    largest_world_share = df.nlargest(5, "World Share")

    file.write(
        largest_world_share[
            ["Country", "World Share"]
        ].to_string(index=False)
    )

    file.write("\n")

    # Question 6
    file.write("\n6. Are population values evenly distributed?\n")
    file.write(
        "Answer: No. Population values vary greatly "
        "between countries and are not evenly distributed.\n"
    )

    file.write("\n")


    # --------------------------------------
    # 8. HYPOTHESIS TESTING RESULTS
    # --------------------------------------

    file.write("8. HYPOTHESIS TESTING\n")
    file.write("-" * 35 + "\n")

    file.write("Test: Shapiro-Wilk Normality Test\n\n")

    file.write(
        "Null Hypothesis (H0): Population data follows a normal distribution.\n"
    )

    file.write(
        "Alternative Hypothesis (H1): Population data does not follow a normal distribution.\n\n"
    )

    file.write(
        f"Significance Level: {alpha}\n"
    )

    file.write(
        f"Test Statistic: {statistic:.6f}\n"
    )

    file.write(
        f"P-value: {p_value:.6g}\n\n"
    )

    file.write(
        f"Result: {hypothesis_result}\n"
    )

    file.write(
        f"Conclusion: {hypothesis_conclusion}\n\n"
    )


    # --------------------------------------
    # 9. CONCLUSION
    # --------------------------------------

    file.write("9. CONCLUSION\n")
    file.write("-" * 35 + "\n")

    file.write(
        "The analysis explored country population data using Python.\n"
        "Statistical analysis identified population patterns, "
        "the most and least populated countries, and data quality issues.\n"
        "Hypothesis testing was performed using the Shapiro-Wilk test.\n"
        "Three visualizations were created to present the findings clearly.\n"
    )


print("\nEDA REPORT SAVED SUCCESSFULLY!")

print("\nAll EDA tasks have been executed.")
