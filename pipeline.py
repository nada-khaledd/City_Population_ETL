
import argparse
import logging
from pathlib import Path

from src.extract.scrape_cities import scrape_cities
from src.transform.clean_cities import clean_cities
from src.transform.clean_population import clean_population
from src.load.load_to_db import load


# ============================================================
# PATHS
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent

CITIES_RAW = ROOT_DIR / "data" / "raw" / "cities_raw.csv"
POPULATION_RAW = ROOT_DIR / "data" / "raw" / "population_raw.csv"


# ============================================================
# LOGGING
# ============================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger(__name__)


# ============================================================
# ETL PIPELINE
# ============================================================

def run_pipeline(run_extract=False):

    try:
        logger.info("=" * 50)
        logger.info("ETL PIPELINE STARTED")
        logger.info("=" * 50)

        # 1. Extract (Optional)
        if run_extract:
            logger.info("STEP 1: EXTRACT")

            scrape_cities()

        else:
            logger.info("Skipping Extract - Using Existing Raw Files")

        # 2. Check Raw Files
        if not CITIES_RAW.exists():
            raise FileNotFoundError(
                f"Cities raw file not found: {CITIES_RAW}"
            )

        if not POPULATION_RAW.exists():
            raise FileNotFoundError(
                f"Population raw file not found: {POPULATION_RAW}"
            )

        # 3. Transform Cities
        logger.info("STEP 2: CLEAN CITIES")
        clean_cities()

        # 4. Transform Population
        logger.info("STEP 3: CLEAN POPULATION")
        clean_population()

        # 5. Load
        logger.info("STEP 4: LOAD TO DATABASE")
        load()

        logger.info("=" * 50)
        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("=" * 50)

    except Exception:
        logger.exception("ETL PIPELINE FAILED")
        raise


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="City Population ETL Pipeline"
    )

    parser.add_argument(
        "--extract",
        action="store_true",
        help="Run web scraping before transformation"
    )

    args = parser.parse_args()

    run_pipeline(run_extract=args.extract)
