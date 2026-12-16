
from pathlib import Path
import pandas as pd


# ============================================================
# PATHS
# ============================================================

ROOT_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = ROOT_DIR / "data" / "raw" / "population_raw.csv"
OUTPUT_FILE = ROOT_DIR / "data" / "processed" / "population_clean.csv"


# ============================================================
# POPULATION DATA CLEANING
# ============================================================

def clean_population():

    print("=" * 60)
    print("POPULATION DATA CLEANING")
    print("=" * 60)

    # 1. Load Data
    df = pd.read_csv(INPUT_FILE)

    print(f"\nOriginal Shape: {df.shape}")

    # 2. Standardize Column Names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # 3. Clean Text Columns
    df["entity"] = df["entity"].astype("string").str.strip()
    df["code"] = df["code"].astype("string").str.strip()

    # 4. Convert Numeric Columns
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["population"] = pd.to_numeric(
        df["population"], errors="coerce"
    )

    # 5. Handle Missing Values
    # Missing codes are expected for regional aggregations.
    missing_codes = df["code"].isna().sum()

    print(f"\nMissing Codes Preserved: {missing_codes}")

    # 6. Validate Required Columns
    df = df.dropna(subset=["entity", "year", "population"])

    # 7. Validate Population
    invalid_population = (df["population"] < 0).sum()

    print(f"Negative Population Records: {invalid_population}")

    df = df[df["population"] >= 0].copy()

    # 8. Remove Duplicates
    duplicates = df.duplicated(
        subset=["entity", "year"]
    ).sum()

    print(f"Duplicate Entity-Year Records: {duplicates}")

    df = df.drop_duplicates(
        subset=["entity", "year"],
        keep="first"
    )

    # 9. Convert Data Types
    df["year"] = df["year"].astype("int64")
    df["population"] = df["population"].astype("int64")

    # 10. Sort Data
    df = df.sort_values(
        by=["entity", "year"]
    ).reset_index(drop=True)

    # 11. Save Clean Data
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    # 12. Final Report
    print("\n" + "=" * 60)
    print("CLEANING COMPLETED")
    print("=" * 60)

    print(f"\nFinal Shape: {df.shape}")
    print(f"Total Entities: {df['entity'].nunique()}")
    print(f"Year Range: {df['year'].min()} to {df['year'].max()}")
    print(f"Missing Values:\n{df.isna().sum()}")
    print(f"\nSaved To: {OUTPUT_FILE}")


if __name__ == "__main__":
    clean_population()
