
from pathlib import Path
import sqlite3
import pandas as pd
from etl import curate, daily_sales

ROOT = Path(__file__).parent
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

orders = pd.read_csv(ROOT / "orders.csv")
products = pd.read_csv(ROOT / "products.csv")

curated = curate(orders, products)
sales = daily_sales(curated)

curated.to_csv(OUT / "curated_orders.csv", index=False)
sales.to_csv(OUT / "daily_sales.csv", index=False)

with sqlite3.connect(OUT / "shop_analytics.db") as conn:
    curated.to_sql("curated_orders", conn, if_exists="replace", index=False)
    sales.to_sql("daily_sales", conn, if_exists="replace", index=False)

print(f"Processed {len(curated)} valid orders")
print("ETL pipeline completed successfully!")
print(f"Output files saved in: {OUT}")
