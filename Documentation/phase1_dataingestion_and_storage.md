

# Phase 1 Documentation

## Data Ingestion and Processing Pipeline

## 1. Objective

The objective of Phase 1 is to build a **reliable data pipeline** that collects, validates, processes, and stores financial market data.

This pipeline serves as the **data foundation** for the future machine learning and analytics system.

By the end of this phase, the system should be able to:

* Automatically fetch daily market data
* Clean and validate incoming data
* Compute financial indicators
* Store structured datasets
* Run automatically before market hours

Machine learning models and user-facing APIs are **not included in this phase**.

---

# 2. System Overview

The system is designed as a **daily automated pipeline**.

Pipeline flow:

```
Scheduler
   ↓
Data Fetching
   ↓
Data Validation & Cleaning
   ↓
Raw Data Storage
   ↓
Feature Engineering
   ↓
Feature Storage
```

The pipeline runs **once daily before market open**.

---

# 3. Market Universe

The system collects data for a predefined set of financial assets.

## 3.1 Stocks

Top NIFTY constituents (fixed ticker list)

Example tickers:

```
RELIANCE.NS
HDFCBANK.NS
ICICIBANK.NS
TCS.NS
INFY.NS
HINDUNILVR.NS
ITC.NS
SBIN.NS
BHARTIARTL.NS
LT.NS
```

---

## 3.2 Indian Market Indices

```
^NSEI        → NIFTY50
BANKNIFTY
FINNIFTY
NIFTY IT
NIFTY AUTO
NIFTY PHARMA
```

---

## 3.3 Global Indicators

```
^GSPC        → S&P500
^IXIC        → NASDAQ
^VIX         → VIX
US10Y yield
```

---

## 3.4 Commodities

```
GC=F         → Gold
SI=F         → Silver
CL=F         → Crude Oil
```

---

## 3.5 News Data

News sources include:

* Financial news APIs
* Market news feeds
* Company-specific news

This data will later support **sentiment analysis**.

---

# 4. Technology Stack

The pipeline uses the following stack.

Programming:

```
Python
```

Libraries:

```
pandas
numpy
yfinance
requests
```

Scheduling:

```
cron (daily job)
```

Database:

```
PostgreSQL
```

Optional upgrade:

```
TimescaleDB for time-series optimization
```

---

# 5. System Architecture

The architecture follows a **layered data pipeline structure**.

## 5.1 Data Sources Layer

External data providers.

Sources include:

```
Yahoo Finance API
NSE market data
Global market indices
Financial news APIs
```

Yahoo Finance acts as the **primary data source**.

NSE data is used as a **fallback for Indian assets**.

---

## 5.2 Data Ingestion Layer

This layer is responsible for fetching market data.

Components:

```
Python data fetcher scripts
API requests
Ticker mapping system
```

Example modules:

```
data_ingestion/
    yahoo_fetcher.py
    nse_fetcher.py
    global_fetcher.py
    news_fetcher.py
```

Each module:

1. Sends API requests
2. Converts response to DataFrame
3. Passes data to validation layer

---

# 6. Data Validation and Cleaning

Incoming data must be validated before storage.

Validation tasks:

```
Check missing values
Remove duplicate rows
Validate trading calendar
Verify numeric formats
Standardize column names
```

Example module:

```
data_processing/validation.py
```

Cleaning steps include:

```
fill missing data
align trading dates
standardize ticker formats
```

---

# 7. Database Design

The system uses a **normalized relational structure**.

Only a few tables are required.

---

## 7.1 Market Prices Table

Stores raw time-series market data.

Table name:

```
market_prices
```

Schema:

```
date
ticker
asset_type
open
high
low
close
volume
source
```

Example rows:

```
2026-03-10 | RELIANCE.NS | stock | ...
2026-03-10 | ^NSEI       | index | ...
2026-03-10 | GC=F        | commodity | ...
```

---

## 7.2 Market Features Table

Stores computed financial indicators.

Table name:

```
market_features
```

Schema:

```
date
ticker
return_1d
ma20
ma50
volatility_30
```

These features will later be used for:

* ML model training
* dashboard analytics
* market reports

---

## 7.3 News Table

Stores news articles for sentiment analysis.

Table name:

```
news_data
```

Schema:

```
date
source
ticker
headline
url
sentiment_score
```

---

## 7.4 Asset Metadata Table

Stores asset classification information.

Table name:

```
asset_metadata
```

Example fields:

```
ticker
asset_type
sector
exchange
```

---

# 8. Feature Engineering

The pipeline computes financial indicators from raw price data.

Indicators include:

Daily Return

```
return = (close_today - close_yesterday) / close_yesterday
```

Moving Averages

```
MA20
MA50
```

Volatility

```
30-day rolling standard deviation of returns
```

These features are stored in the **market_features** table.

---

# 9. Pipeline Scheduling

The pipeline runs automatically every day.

Scheduler:

```
cron job
```

Execution time:

```
07:30 AM IST
```

Market opens:

```
09:15 AM IST
```

This ensures the system has **fresh data before market analysis begins**.

---

# 10. Pipeline Execution Flow

Full execution process:

```
Start Scheduler
      ↓
Fetch market data
      ↓
Validate incoming data
      ↓
Clean and standardize
      ↓
Insert raw prices into database
      ↓
Compute financial features
      ↓
Store feature dataset
```

Expected runtime:

```
< 2 minutes
```

---

# 11. Project Folder Structure

Example repository structure:

```
project_root/

data_ingestion/
    yahoo_fetcher.py
    nse_fetcher.py
    news_fetcher.py

data_processing/
    validation.py
    feature_engineering.py

database/
    db_connection.py
    insert_data.py

pipeline/
    run_pipeline.py

config/
    universe.yaml
    asset_mapping.json
```

---

# 12. Expected Outcome of Phase 1

After Phase 1 completion the system will:

1. Automatically fetch daily market data
2. Validate and clean data
3. Compute financial indicators
4. Store structured datasets
5. Run automatically every morning

This prepares the system for **Phase 2: machine learning and predictive modeling**.

---

If you want, I can also show you the **three things that separate amateur pipelines from professional quant pipelines**.

Right now your architecture is good — but it is **still missing those three critical pieces**.
