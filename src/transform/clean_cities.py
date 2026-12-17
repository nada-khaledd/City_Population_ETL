
import pandas as pd
import logging
from pathlib import Path


# ==========================================
# 1. File Paths
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[2]

INPUT_PATH = ROOT_DIR / "data" / "raw" / "cities_raw.csv"
OUTPUT_PATH = ROOT_DIR / "data" / "processed" / "cities_clean.csv"

logger = logging.getLogger(__name__)


# ==========================================
# 2. Cleaning Function
# ==========================================

def clean_cities():

    try:
        logger.info("Starting Cities Cleaning")

        # Read Raw Data
        df = pd.read_csv(
            INPUT_PATH,
            header=[0, 1],
            encoding="utf-8-sig"
        )

        logger.info(f"Original Shape: {df.shape}")

        # Flatten MultiIndex Columns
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

        # Clean Text Columns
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

        # Remove Empty Rows and Repeated Headers
        df = df[
            df["city"].notna()
            & df["country"].notna()
            & (df["city"].str.lower() != "city")
        ].copy()

        # Clean Numeric Columns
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

        # Remove Duplicates
        before = len(df)

        df = df.drop_duplicates(
            subset=["city", "country"]
        )

        after = len(df)

        logger.info(f"Duplicates Removed: {before - after}")

        # Handle Missing Values
        logger.info("Missing Values:")
        logger.info("\n" + df.isnull().sum().to_string())

        # Validate Data
        population_columns = [
            "un_population_2025",
            "city_proper_population",
            "urban_population",
            "metro_population"
        ]

        for col in population_columns:
            invalid = (df[col] < 0).sum()
            logger.info(f"Invalid {col}: {invalid}")

        # Save Clean Data
        OUTPUT_PATH.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(
            OUTPUT_PATH,
            index=False,
            encoding="utf-8-sig"
        )

        logger.info(f"Final Shape: {df.shape}")
        logger.info("Cities Cleaning Completed Successfully")
        logger.info(f"Saved To: {OUTPUT_PATH}")

        print("Cities Cleaning Completed Successfully!")
        print("Final Shape:", df.shape)
        print("Saved To:", OUTPUT_PATH)

        return OUTPUT_PATH

    except Exception:
        logger.exception("Cities Cleaning Failed")
        raise


# ==========================================
# 3. Run Independently
# ==========================================

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    clean_cities()
