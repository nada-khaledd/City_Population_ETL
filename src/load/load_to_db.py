
import os
import logging
from pathlib import Path

import pandas as pd
from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    BigInteger,
    Float,
    String,
    Text,
    UniqueConstraint,
    text,
)

from dotenv import load_dotenv


# ==========================================
# 1. Paths and Configuration
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[2]
PROCESSED = ROOT_DIR / "data" / "processed"
LOG_DIR = ROOT_DIR / "logs"

LOG_DIR.mkdir(parents=True, exist_ok=True)

load_dotenv(ROOT_DIR / ".env")

DEFAULT_URL = f"sqlite:///{(ROOT_DIR / 'city_population.db').as_posix()}"
DATABASE_URL = os.getenv("DATABASE_URL", DEFAULT_URL)


# ==========================================
# 2. Logging Configuration
# ==========================================

logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

logger = logging.getLogger(__name__)


# ==========================================
# 3. Database Schema
# ==========================================

metadata = MetaData()

cities_table = Table(
    "cities",
    metadata,

    Column("city_id", Integer, primary_key=True, autoincrement=True),
    Column("city", String(150), nullable=False),
    Column("country", String(150), nullable=False),
    Column("un_population_2025", BigInteger),
    Column("city_proper_definition", Text),
    Column("city_proper_population", BigInteger),
    Column("city_proper_area", Float),
    Column("city_proper_density", Float),
    Column("urban_population", BigInteger),
    Column("urban_area", Float),
    Column("urban_density", Float),
    Column("metro_population", BigInteger),
    Column("metro_area", Float),
    Column("metro_density", Float),

    UniqueConstraint("city", "country", name="uq_city_country"),
)


population_table = Table(
    "population",
    metadata,

    Column("entity", String(150), primary_key=True),
    Column("code", String(10), nullable=True),
    Column("year", Integer, primary_key=True),
    Column("population", BigInteger, nullable=False),
)


# ==========================================
# 4. Load Function
# ==========================================

def load():

    engine = None

    try:
        logger.info("Starting Load process")

        # Read processed CSV files
        cities_path = PROCESSED / "cities_clean.csv"
        population_path = PROCESSED / "population_clean.csv"

        cities = pd.read_csv(cities_path, encoding="utf-8-sig")
        population = pd.read_csv(population_path)

        logger.info(f"Cities rows read: {len(cities)}")
        logger.info(f"Population rows read: {len(population)}")

        # Create database engine
        engine = create_engine(DATABASE_URL)

        # Full refresh inside one transaction
        with engine.begin() as conn:

            # Recreate tables with defined constraints
            conn.execute(text("DROP TABLE IF EXISTS population"))
            conn.execute(text("DROP TABLE IF EXISTS cities"))

            metadata.create_all(conn)

            # Insert cities
            cities.to_sql(
                "cities",
                conn,
                if_exists="append",
                index=False,
            )

            # Insert population
            population.to_sql(
                "population",
                conn,
                if_exists="append",
                index=False,
                chunksize=1000,
            )

            # Verify inserted rows
            for table in ("cities", "population"):

                count = conn.execute(
                    text(f"SELECT COUNT(*) FROM {table}")
                ).scalar()

                logger.info(f"{table}: {count} rows loaded")
                print(f"{table}: {count} rows loaded")

        logger.info("Load process completed successfully")

    except Exception:
        logger.exception("Load process failed")
        raise

    finally:
        if engine is not None:
            engine.dispose()


if __name__ == "__main__":
    load()
