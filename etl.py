import requests
import json
import os
import pandas as pd
from datetime import datetime, timezone
import sqlite3

def extract() -> list:
    # CoinGecko API
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 50,
        "page": 1,
        "sparkline": "false"
    }

    try:
        # Make request for Coin Gecko API
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        # Creates directory if doesn't exist
        os.makedirs("data/raw", exist_ok=True)

        # Save file with timestamp
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        filepath = f"C:\\Users\\GustavoAraujo\\Documents\\projects\\de-project\\data\\raw\\crypto_{timestamp}.json"

        with open (filepath, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

        print(f"Data successfully saved to {filepath}")
        return data

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from CoinGecko: {e}")

def transform (data: list) -> pd.DataFrame:
    # Creating DataFrame
    df = pd.DataFrame(data)

    # Selecting relevant columns
    df = df [[
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "price_change_percentage_24h",
        "last_updated"
    ]]

    # Add metadata - timestamp
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    df['timestamp'] = timestamp

    # Handling missing values
    df = df.fillna(0)

    # Save transformed data
    os.makedirs("data/processed", exist_ok=True)
    output_filepath = f"data/processed/crypto_transformed_{timestamp}.csv"
    df.to_csv(output_filepath, index=False, encoding="utf-8")

    print(f"Transformed data saved to {output_filepath}")
    return df


def load (df: pd.DataFrame) -> None:

    # Connect to SQLite database (or create it)
    conn = sqlite3.connect("data/crypto_data.db")

    # Load DataFrame into SQL table
    df.to_sql("crypto_data", conn, if_exists="append", index=False)

    conn.commit()
    conn.close()

    print(f"Most recent data loaded into database.")

if __name__ == "__main__":
    try:
        extracted_data = extract()
        transformed_df = transform(extracted_data)
        load(transformed_df)
        print("ETL process completed successfully.")
    except Exception as e:
        print(f"ETL process failed: {e}")
