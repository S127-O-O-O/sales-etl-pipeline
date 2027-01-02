# Automated Sales ETL & Reporting Pipeline

A Python and MySQL ETL (Extract, Transform, Load) pipeline that ingests raw CSV sales data, enforces data quality and deduplication rules, loads clean records into a normalized MySQL table using idempotent upserts, and generates category-level revenue summaries.

## Key Features
- **Automated Data Cleansing:** Filters out duplicate order IDs, missing customer records, malformed rows, and non-positive quantities or prices.
- **Database Integrity & Performance:** Enforces `CHECK` constraints, `NOT NULL` rules, and a composite index (`idx_category_date`) for fast analytical queries.
- **Idempotent Loading:** Uses `INSERT ... ON DUPLICATE KEY UPDATE` so re-running the pipeline updates existing records safely without duplicating data.
- **Automated SQL Reporting:** Aggregates total orders, units sold, and revenue by product category directly from MySQL.

## Tech Stack
- **Language:** Python 3 (`csv`, `PyMySQL`)
- **Database:** MySQL 8+ (MySQL Workbench)

## Project Structure
```text
sales-etl-pipeline/
├── raw_sales.csv       # Sample raw sales input containing dirty/duplicate records
├── schema.sql          # MySQL database, table constraints, and composite index setup
├── etl_pipeline.py     # Core Python Extract, Transform, Load, and reporting script
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## How to Run Locally

1. **Set up the MySQL Database:**
   Open **MySQL Workbench**, run `schema.sql` to create the `retail_etl` database and `clean_sales` table.

2. **Install Python Dependencies:**
   ```bash
   python -m pip install -r requirements.txt
   ```

3. **Configure Credentials & Run:**
   Update `DB_CONFIG` in `etl_pipeline.py` with your MySQL password, then execute:
   ```bash
   python etl_pipeline.py
   ```

## Sample Output
```text
[TRANSFORM] 4 valid rows ready | 3 invalid/duplicate rows dropped.
[LOAD] Upserted 4 rows into MySQL table 'clean_sales'.

--- Category Revenue Summary ---
Electronics     | Orders: 4 | Units: 8 | Revenue: INR 19,200.00
```
## Execution & Database Output

### 1. Python ETL Terminal Output
![ETL Terminal Output](screenshots/terminal_output.png)

### 2. Cleaned Records in MySQL Workbench
![MySQL Clean Sales Table](screenshots/result_grid.png)
