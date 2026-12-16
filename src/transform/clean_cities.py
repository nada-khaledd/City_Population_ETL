
import pandas as pd
import re
from pathlib import Path

# ==========================================
# 1. File Paths
# ==========================================

INPUT_PATH = Path("data/raw/cities_raw.csv")
OUTPUT_PATH = Path("data/processed/cities_clean.csv")


# ==========================================
# 2. Read Raw Data
# ==========================================

print("=" * 60)
print("CITY DATA CLEANING")
print("=" * 60)

df = pd.read_csv(
    INPUT_PATH,
    header=[0, 1],
    encoding="utf-8-sig"
)

print("\nOriginal Shape:", df.shape)


# ==========================================
# 3. Flatten MultiIndex Columns
# ==========================================

new_columns = [
    "city",
    "country",
    "un_population_2025",
    "city_proper_definition",
    "city_proper_population",
    "city_proper_area",
    "city_proper_density",
    "urban_population",
    "urban_area",
    "urban_density",
    "metro_population",
    "metro_area",
    "metro_density"
]

if len(df.columns) != len(new_columns):
    raise ValueError(
        f"Expected 13 columns, found {len(df.columns)}"
    )

df.columns = new_columns

print("\nColumns after flattening:")
print(df.columns.tolist())


# ==========================================
# 4. Clean Text Columns
# ==========================================

text_columns = [
    "city",
    "country",
    "city_proper_definition"
]

for col in text_columns:
    df[col] = (
        df[col]
        .astype("string")
        .str.strip()
        .str.replace(r"\[[^\]]*\]", "", regex=True)
        .str.strip()
    )

# Remove empty rows and repeated headers
df = df[
    df["city"].notna()
    & df["country"].notna()
    & (df["city"].str.lower() != "city")
].copy()


# ==========================================
# 5. Clean Numeric Columns
# ==========================================

numeric_columns = [
    "un_population_2025",
    "city_proper_population",
    "city_proper_area",
    "city_proper_density",
    "urban_population",
    "urban_area",
    "urban_density",
    "metro_population",
    "metro_area",
    "metro_density"
]

for col in numeric_columns:

    df[col] = (
        df[col]
        .astype("string")
        .str.replace(r"\[[^\]]*\]", "", regex=True)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )


# ==========================================
# 6. Remove Duplicates
# ==========================================

before = len(df)

df = df.drop_duplicates(
    subset=["city", "country"]
)

after = len(df)

print("\nDuplicates Removed:", before - after)


# ==========================================
# 7. Handle Missing Values
# ==========================================

print("\nMissing Values Before Handling:")
print(df.isnull().sum())

# Keep missing population values as NaN.
# Do not replace them with zero because
# missing data does not mean zero population.


# ==========================================
# 8. Validate Data
# ==========================================

print("\nInvalid Population Values:")

for col in [
    "un_population_2025",
    "city_proper_population",
    "urban_population",
    "metro_population"
]:
    invalid = (df[col] < 0).sum()
    print(f"{col}: {invalid}")


# ==========================================
# 9. Save Clean Data
# ==========================================

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 10. Final Report
# ==========================================

print("\n" + "=" * 60)
print("CLEANING COMPLETED")
print("=" * 60)

print("Final Shape:", df.shape)

print("\nFinal Columns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head().to_string(index=False))

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nSaved To:", OUTPUT_PATH)
