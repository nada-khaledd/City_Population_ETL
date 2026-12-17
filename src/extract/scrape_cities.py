
import requests
import pandas as pd
import logging

from bs4 import BeautifulSoup
from io import StringIO
from pathlib import Path


# ==================================
# 1. Configuration
# ==================================

ROOT_DIR = Path(__file__).resolve().parents[2]

URL = "https://en.wikipedia.org/wiki/List_of_largest_cities"

OUTPUT_PATH = ROOT_DIR / "data" / "raw" / "cities_raw.csv"

HEADERS = {
    "User-Agent": "CityPopulationETL/1.0 (educational project)"
}

logger = logging.getLogger(__name__)


# ==================================
# 2. Extract Function
# ==================================

def scrape_cities():

    try:
        logger.info("Starting Web Scraping")

        # Extract HTML
        response = requests.get(
            URL,
            headers=HEADERS,
            timeout=30
        )

        response.raise_for_status()

        logger.info(f"HTTP Status: {response.status_code}")

        # Parse HTML
        soup = BeautifulSoup(response.text, "lxml")

        tables = soup.find_all(
            "table",
            class_="wikitable"
        )

        logger.info(f"Tables Found: {len(tables)}")

        if not tables:
            raise ValueError("No Wikipedia tables found!")

        # Select Main Cities Table
        cities_table = tables[0]

        df = pd.read_html(
            StringIO(str(cities_table))
        )[0]

        logger.info(f"Original Shape: {df.shape}")

        # Save Raw Data
        OUTPUT_PATH.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(
            OUTPUT_PATH,
            index=False,
            encoding="utf-8-sig"
        )

        logger.info("Extraction completed successfully")
        logger.info(f"Saved File: {OUTPUT_PATH}")
        logger.info(f"Rows: {len(df)}")
        logger.info(f"Columns: {len(df.columns)}")

        print("Extraction completed successfully!")
        print("Saved File:", OUTPUT_PATH)
        print("Rows:", len(df))
        print("Columns:", len(df.columns))

        return OUTPUT_PATH

    except Exception:
        logger.exception("Extraction failed")
        raise


# ==================================
# 3. Run Independently
# ==================================

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    scrape_cities()
