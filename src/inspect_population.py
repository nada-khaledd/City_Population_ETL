
import pandas as pd

# =====================================
# 1. Read Population Dataset
# =====================================

file_path = "data/raw/population_raw.csv"

df = pd.read_csv(file_path)

# =====================================
# 2. Basic Information
# =====================================

print("=" * 60)
print("POPULATION DATA PROFILING")
print("=" * 60)

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# =====================================
# 3. Preview
# =====================================

print("\nFirst 10 Rows:")
print(df.head(10).to_string(index=False))

# =====================================
# 4. Data Types
# =====================================

print("\nData Types:")
print(df.dtypes)

# =====================================
# 5. Missing Values
# =====================================

print("\nMissing Values:")
print(df.isnull().sum())

# =====================================
# 6. Duplicates
# =====================================

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# =====================================
# 7. Entity Analysis
# =====================================

print("\nUnique Entities:")
print(df["Entity"].nunique())

print("\nSample Entities:")
print(df["Entity"].unique()[:20])

# =====================================
# 8. Year Analysis
# =====================================

print("\nYear Range:")
print(df["Year"].min(), "to", df["Year"].max())

# =====================================
# 9. Population Statistics
# =====================================

print("\nPopulation Statistics:")
print(df["Population"].describe())

print("\nProfiling Completed!")
