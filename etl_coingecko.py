import os
import requests
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

# ======================================================
# 0. SETUP & CONFIG
# ======================================================
# PENTING: Jalankan ini agar file .env terbaca
load_dotenv() 

# ======================================================
# 1. EXTRACT FROM COINGECKO API
# ======================================================
def extract_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 50,
        "page": 1,
        "sparkline": "false"
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status() # Cara lebih pro untuk cek error 200
        
        data = response.json()
        df = pd.DataFrame(data)
        return df
    except Exception as e:
        print(f"Error saat Extract: {e}")
        return pd.DataFrame() # Return dataframe kosong biar gak crash total

# ======================================================
# 2. TRANSFORM DATA
# ======================================================
def transform_data(df):
    if df.empty:
        return df

    selected_columns = [
        "id", "symbol", "name", "current_price",
        "market_cap", "total_volume", 
        "price_change_percentage_24h", "last_updated"
    ]

    df = df[selected_columns].copy() # .copy() agar tidak muncul warning Pandas

    # Rename columns
    df.rename(columns={
        "price_change_percentage_24h": "price_change_24h"
    }, inplace=True)

    # Convert last_updated ke datetime
    df["last_updated"] = pd.to_datetime(df["last_updated"])

    return df

# ======================================================
# 3. LOAD → CSV
# ======================================================
def load_to_csv(df, filepath="data/crypto_market.csv"):
    if df.empty:
        print("Data kosong, skip CSV.")
        return

    # Buat folder 'data' otomatis jika belum ada
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    df.to_csv(filepath, index=False)
    print(f"CSV saved to {filepath}")

# ======================================================
# 4. LOAD → PostgreSQL
# ======================================================
def load_to_postgres(df):
    if df.empty:
        print("Data kosong, skip Database.")
        return

    # Ambil semua variabel dari .env
    user = os.getenv('DB_USER')
    password = os.getenv('DB_PASS')
    host = os.getenv('DB_HOST', 'localhost') # Default ke localhost jika kosong
    port = os.getenv('DB_PORT', '5432')
    dbname = os.getenv('DB_NAME', 'crypto_db')

    # Cek safety
    if not password:
        print("Error: Password tidak terbaca. Cek file .env kamu!")
        return

    try:
        # Buat koneksi dinamis berdasarkan .env
        connection_str = f"postgresql://{user}:{password}@{host}:{port}/{dbname}"
        engine = create_engine(connection_str)

        df.to_sql(
            "crypto_market",
            engine,
            if_exists="replace",
            index=False
        )
        print("Data loaded into PostgreSQL table: crypto_market")
        
    except Exception as e:
        print(f"Gagal upload ke Database: {e}")

# ======================================================
# MAIN PIPELINE
# ======================================================
def run_pipeline():
    print("Memulai ETL Pipeline...")
    
    print("Extracting data...")
    df_raw = extract_data()

    print("Transforming data...")
    df_clean = transform_data(df_raw)

    print("Loading CSV...")
    load_to_csv(df_clean)

    print("Loading PostgreSQL...")
    load_to_postgres(df_clean)

    print("\nETL Pipeline Completed Selesai!")

if __name__ == "__main__":
    run_pipeline()