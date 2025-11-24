# Crypto Market ETL Pipeline (API → CSV → PostgreSQL)
Pipeline ini mengambil data cryptocurrency dari **CoinGecko Free API**, melakukan transformasi menggunakan **Pandas**, lalu menyimpannya ke **CSV** dan **PostgreSQL**.

---

# 1. Fitur Utama

### ✔ Extract
Mengambil data pasar crypto top 50 dari CoinGecko API.

### ✔ Transform
- Memilih kolom penting  
- Rename kolom  
- Konversi datetime  
- Menghapus warning Pandas

### ✔ Load
- Menyimpan ke CSV (`/data/crypto_market.csv`)
- Mengirim ke PostgreSQL dengan koneksi dari `.env`

### ✔ Safety & Error Handling
- Menangani error HTTP & koneksi
- Menangani data kosong
- `.env` wajib untuk keamanan

---

# 2. Struktur Project
```
etl_coingecko/
│
├── etl_coingecko.py
├── requirements.txt
├── .env # Kamu buat sendiri
├── data/
│ └── crypto_market.csv
└── README.md
```

---

# 3. File .env (WAJIB)

Buat file `.env` di root folder:

```
DB_USER=postgres
DB_PASS=yourpassword
DB_HOST=localhost
DB_PORT=5432
DB_NAME=crypto_db
```

> **Penting:** Jangan upload file `.env` ke GitHub.

---

# 4. Instalasi

### a. Install Dependencies
```
pip install -r requirements.txt
```

### b. Buat PostgreSQL Database
Masuk ke terminal PostgreSQL:
```
psql -U postgres
```

Buat database:
```sql
CREATE DATABASE crypto_db;
```

---

# 5. Menjalankan Pipeline

## Jalankan:
```
python etl_coingecko.py
```
## Output:

### a. File CSV
```
data/crypto_market.csv
```
### b. PostgreSQL
Nama database:
```
crypto_db
```

Nama tabel:
```
crypto_market
```
---

# 6. Schema Tabel PostgreSQL

```sql
CREATE TABLE crypto_market (
    id TEXT,
    symbol TEXT,
    name TEXT,
    current_price NUMERIC,
    market_cap BIGINT,
    total_volume BIGINT,
    price_change_24h NUMERIC,
    last_updated TIMESTAMP
);
```
---

# 7. Penjelasan Setiap Bagian Kode

**Extract**
- Menggunakan requests
- response.raise_for_status() untuk cek error
- Selalu return DataFrame (meskipun kosong)

**Transform**
- Pemilihan kolom
- Rename kolom
- Konversi datetime
- .copy() untuk menghindari warning

**Load (CSV)**
- Folder otomatis (os.makedirs)
- Skip jika data kosong

**Load (PostgreSQL)**
- Credential dari .env
- Skip jika password hilang
- .to_sql() dengan if_exists="replace"

**Main Pipeline**
- Urutan lengkap Extract → Transform → Load
- Print progress ke terminal

---
# 8. Contoh Data (Preview)

| id | symbol | current_price | market_cap | total_volume | price_change_24h | last_updated |
|----|--------|---------------|------------|--------------|------------------|--------------|
| bitcoin | btc | 67800.12 | 1340000000000 | 38920342 | -2.34 | 2025-11-24T… |
| ethereum | eth | 3580.55 | 410000000000 | 1803940 | -1.12 | 2025-11-24T… |

---

# 9. Tantangan Lanjutan (Next Steps)

Jika ingin naik ke Intermediate Level:
- Tambahkan logging
- Tambahkan validasi data (missing, outlier)
- Simpan raw data dalam format JSON
- Tambah pytest untuk unit testing

---

# Selesai!

Pipeline ini cocok untuk pemula yang ingin memahami ETL sesungguhnya 
mulai dari API → CSV → Database — dengan struktur yang sudah menyerupai real project profesional.