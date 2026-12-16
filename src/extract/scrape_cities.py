
import requests
import pandas as pd
from bs4 import BeautifulSoup
from io import StringIO
from pathlib import Path

# ==================================
# 1. Configuration
# ==================================

URL = "https://en.wikipedia.org/wiki/List_of_largest_cities"

OUTPUT_PATH = Path("data/raw/cities_raw.csv")

HEADERS = {
    "User-Agent": "CityPopulationETL/1.0 (educational project)"
}

# ==================================
# 2. Extract HTML
# ==================================

print("Starting Web Scraping...")

response = requests.get(
    URL,
    headers=HEADERS,
    timeout=30
)

response.raise_for_status()

print("HTTP Status:", response.status_code)

# ==================================
# 3. Parse HTML
# ==================================

soup = BeautifulSoup(response.text, "lxml")

tables = soup.find_all(
    "table",
    class_="wikitable"
)

print("Tables Found:", len(tables))

if not tables:
    raise ValueError("No Wikipedia tables found!")

# ==================================
# 4. Select Main Cities Table
# ==================================

cities_table = tables[0]

df = pd.read_html(
    StringIO(str(cities_table))
)[0]

print("Original Shape:", df.shape)

# ==================================
# 5. Save Raw Data
# ==================================

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)

# ==================================
# 6. Results
# ==================================

print("\nScraping Completed Successfully!")

print("Saved File:", OUTPUT_PATH)
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nFirst 5 Rows:")
print(df.head().to_string(index=False))
