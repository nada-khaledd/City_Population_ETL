
import logging
from pathlib import Path

import pandas as pd


# ============================================================
# PATHS
# ============================================================

ROOT_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = ROOT_DIR / "data" / "raw" / "population_raw.csv"
OUTPUT_FILE = ROOT_DIR / "data" / "processed" / "population_clean.csv"

logger = logging.getLogger(__name__)


# ============================================================
# POPULATION DATA CLEANING
# ============================================================

def clean_population():

    try:
        logger.info("Starting Population Cleaning")

        # 1. Load Data
        df = pd.read_csv(INPUT_FILE)

        logger.info("Original Shape: %s", df.shape)

        # 2. Standardize Column Names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        # 3. Validate Required Columns
        required_columns = ["entity", "code", "year", "population"]

        missing_columns = [
            col for col in required_columns if col not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        # 4. Clean Text Columns
        df["entity"] = df["entity"].astype("string").str.strip()
        df["code"] = df["code"].astype("string").str.strip()

        # Convert empty strings to missing values
        df["entity"] = df["entity"].replace("", pd.NA)
        df["code"] = df["code"].replace("", pd.NA)

        # 5. Convert Numeric Columns
        df["year"] = pd.to_numeric(df["year"], errors="coerce")
        df["population"] = pd.to_numeric(
            df["population"], errors="coerce"
        )

        # 6. Handle Missing Codes
        # Missing codes are expected for regional aggregations.
        missing_codes = df["code"].isna().sum()

        logger.info("Missing Codes Preserved: %s", missing_codes)

        # 7. Validate Required Values
        initial_rows = len(df)

        df = df.dropna(
            subset=["entity", "year", "population"]
        ).copy()

        dropped_rows = initial_rows - len(df)

        logger.info("Rows Removed Due to Missing Required Values: %s",
                    dropped_rows)

        # 8. Validate Population
        invalid_population = (df["population"] < 0).sum()

        logger.info(
            "Negative Population Records: %s",
            invalid_population
        )

        df = df[df["population"] >= 0].copy()

        # 9. Remove Duplicates
        duplicates = df.duplicated(
            subset=["entity", "year"]
        ).sum()

        logger.info("Duplicate Entity-Year Records: %s", duplicates)

        df = df.drop_duplicates(
            subset=["entity", "year"],
            keep="first"
        )

        # 10. Convert Data Types
        df["year"] = df["year"].astype("int64")
        df["population"] = df["population"].astype("int64")

        # 11. Sort Data
        df = df.sort_values(
            by=["entity", "year"]
        ).reset_index(drop=True)

        # 12. Save Clean Data
        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        df.to_csv(OUTPUT_FILE, index=False)

        # 13. Final Report
        logger.info("Final Shape: %s", df.shape)
        logger.info("Total Entities: %s", df["entity"].nunique())
        logger.info(
            "Year Range: %s to %s",
            df["year"].min(),
            df["year"].max()
        )
        logger.info("Missing Values:\n%s", df.isna().sum())

        logger.info("Population Cleaning Completed Successfully")
        logger.info("Saved To: %s", OUTPUT_FILE)

        return OUTPUT_FILE

    except Exception:
        logger.exception("Population Cleaning Failed")
        raise


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s:%(name)s:%(message)s"
    )

    clean_population()

import logging
from pathlib import Path

import pandas as pd


# ============================================================
# PATHS
# ============================================================

ROOT_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = ROOT_DIR / "data" / "raw" / "population_raw.csv"
OUTPUT_FILE = ROOT_DIR / "data" / "processed" / "population_clean.csv"

logger = logging.getLogger(__name__)


# ============================================================
# POPULATION DATA CLEANING
# ============================================================

def clean_population():

    try:
        logger.info("Starting Population Cleaning")

        # 1. Load Data
        df = pd.read_csv(INPUT_FILE)

        logger.info("Original Shape: %s", df.shape)

        # 2. Standardize Column Names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        # 3. Validate Required Columns
        required_columns = ["entity", "code", "year", "population"]

        missing_columns = [
            col for col in required_columns if col not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        # 4. Clean Text Columns
        df["entity"] = df["entity"].astype("string").str.strip()
        df["code"] = df["code"].astype("string").str.strip()

        # Convert empty strings to missing values
        df["entity"] = df["entity"].replace("", pd.NA)
        df["code"] = df["code"].replace("", pd.NA)

        # 5. Convert Numeric Columns
        df["year"] = pd.to_numeric(df["year"], errors="coerce")
        df["population"] = pd.to_numeric(
            df["population"], errors="coerce"
        )

        # 6. Handle Missing Codes
        # Missing codes are expected for regional aggregations.
        missing_codes = df["code"].isna().sum()

        logger.info("Missing Codes Preserved: %s", missing_codes)

        # 7. Validate Required Values
        initial_rows = len(df)

        df = df.dropna(
            subset=["entity", "year", "population"]
        ).copy()

        dropped_rows = initial_rows - len(df)

        logger.info("Rows Removed Due to Missing Required Values: %s",
                    dropped_rows)

        # 8. Validate Population
        invalid_population = (df["population"] < 0).sum()

        logger.info(
            "Negative Population Records: %s",
            invalid_population
        )

        df = df[df["population"] >= 0].copy()

        # 9. Remove Duplicates
        duplicates = df.duplicated(
            subset=["entity", "year"]
        ).sum()

        logger.info("Duplicate Entity-Year Records: %s", duplicates)

        df = df.drop_duplicates(
            subset=["entity", "year"],
            keep="first"
        )

        # 10. Convert Data Types
        df["year"] = df["year"].astype("int64")
        df["population"] = df["population"].astype("int64")

        # 11. Sort Data
        df = df.sort_values(
            by=["entity", "year"]
        ).reset_index(drop=True)

        # 12. Save Clean Data
        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        df.to_csv(OUTPUT_FILE, index=False)

        # 13. Final Report
        logger.info("Final Shape: %s", df.shape)
        logger.info("Total Entities: %s", df["entity"].nunique())
        logger.info(
            "Year Range: %s to %s",
            df["year"].min(),
            df["year"].max()
        )
        logger.info("Missing Values:\n%s", df.isna().sum())

        logger.info("Population Cleaning Completed Successfully")
        logger.info("Saved To: %s", OUTPUT_FILE)

        return OUTPUT_FILE

    except Exception:
        logger.exception("Population Cleaning Failed")
        raise


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s:%(name)s:%(message)s"
    )

    clean_population()
