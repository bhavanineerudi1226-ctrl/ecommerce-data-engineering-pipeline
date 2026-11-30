# E-Commerce Data Engineering Pipeline

An independent Data Engineering portfolio project that demonstrates batch ETL processing using Python, Pandas, SQL, and SQLite.

## Project Overview

This project processes sample e-commerce customer, product, and order data through an ETL pipeline.

### Key Features
- Reads customer, product, and order CSV files.
- Validates order records and removes invalid or duplicate orders.
- Joins order and product information.
- Calculates order revenue.
- Generates daily sales summaries.
- Loads transformed data into SQLite analytics tables.

## Technologies Used
- Python
- Pandas
- SQL
- SQLite
- Git and GitHub

## Project Structure

```text
ecommerce-data-engineering-pipeline/
├── etl.py
├── pipeline.py
├── customers.csv
├── orders.csv
├── products.csv
├── requirements.txt
├── test_etl.py
└── output/
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the pipeline:

```bash
python pipeline.py
```

Run automated tests:

```bash
python -m pytest -v
```

## Output Files

The pipeline generates:

- `curated_orders.csv` – cleaned and transformed order data.
- `daily_sales.csv` – daily sales summaries.
- `shop_analytics.db` – SQLite database containing analytics tables.

## Execution Result

Successfully processed 4 valid sample orders.

The pipeline generated the curated order data, daily sales summaries, and SQLite analytics database.

## Note

This is an independent portfolio project using sample data. It is not an Amazon project and does not represent production business data.
