import pandas as pd

# Read number of records
n = int(input())
records = []

for _ in range(n):
    category, value = input().split()
    records.append({
        "category": category,
        "value": value
    })

# Create DataFrame
df = pd.DataFrame(records)

# 1. Convert the value column into numeric data ('NA' becomes NaN)
df["value"] = pd.to_numeric(df["value"], errors="coerce")

# 2. Count missing values before filling
missing_count = int(df["value"].isna().sum())

# 3. Replace each missing value with the mean of available values in its category
df["value"] = df["value"].fillna(df.groupby("category")["value"].transform("mean"))

# 4. Display the number of missing values filled
print("Missing values filled:", missing_count)

# 5. Display final average for each category in alphabetical order (2 decimal places)
print("Category averages:")
category_means = df.groupby("category")["value"].mean().sort_index()
for cat, avg in category_means.items():
    print(f"{cat}: {avg:.2f}")

# 6. Save the cleaned records as cleaned_data.csv
df.to_csv("cleaned_data.csv", index=False)