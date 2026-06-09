# Crypto Market ETL Pipeline

[![Python](https://img.shields.io/badge/Python-3.x-blue)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791)](https://www.postgresql.org/)
[![CoinGecko](https://img.shields.io/badge/API-CoinGecko-8DC647)](https://www.coingecko.com/)

Crypto market ETL pipeline that extracts market data from the CoinGecko API, transforms it with Python, and prepares it for CSV/PostgreSQL-based analytics.

## Overview

This project demonstrates a practical data engineering workflow: collect raw market data from an external API, normalize it into a clean tabular format, and store it for further dashboarding or analysis.

It is useful as a lightweight ETL example for analytics portfolios, scheduled data jobs, and market monitoring prototypes.

## Pipeline Flow

```txt
CoinGecko API → Python extraction → Data cleaning/transformation → CSV/PostgreSQL-ready output
```

## Features

- Fetches cryptocurrency market data from CoinGecko
- Transforms JSON API responses into structured tabular data
- Saves output into local data files
- Includes SQLAlchemy dependency for PostgreSQL integration
- Environment-variable friendly setup via `python-dotenv`
- Simple project structure for scheduling with cron, GitHub Actions, or Airflow-style orchestration later

## Tech Stack

- Python
- Requests
- Pandas
- SQLAlchemy
- PostgreSQL
- CoinGecko API

## Project Structure

```txt
etl_coingecko.py    Main ETL script
data/               Output/data directory
requirements.txt    Python dependencies
```

## Getting Started

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python etl_coingecko.py
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python etl_coingecko.py
```

## Possible Extensions

- Add scheduled runs with cron or GitHub Actions
- Load transformed data into PostgreSQL automatically
- Add data quality checks
- Build a dashboard with Streamlit, Power BI, or Metabase
- Add Docker support for reproducible deployment

## Author

Built by [Dirga Halim Susilo](https://github.com/8shagrid).  
Portfolio: [dirgahalimsusilo.site](https://dirgahalimsusilo.site/)
