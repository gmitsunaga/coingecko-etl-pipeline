# CoinGecko ETL Pipeline

This project implements a simple ETL (Extract, Transform, Load) pipeline using the CoinGecko public API.
The goal is to collect cryptocurrency market data and store it locally for analysis.

---

## 🧱 Architecture

1. **Extract**  
   Fetches market data from the CoinGecko REST API using HTTP requests.

2. **Transform**  
   Cleans and restructures the raw JSON response using Pandas.

3. **Load**  
   Persists the transformed data into a SQLite database.

All stages are implemented as separate functions in a single Python script for simplicity and clarity.

---

## 🛠️ Technologies

- Python
- Pandas
- Requests
- SQLite

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python etl.py
```

## 💡 Possible Improvements

- Externalize configuration (e.g. environment variables)
- Schedule execution (cron, Airflow, etc.)
- Add logging and monitoring
- Support incremental loads