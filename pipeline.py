from pathlib import Path
import sqlite3, pandas as pd
from src.etl import curate, daily_sales
ROOT=Path(__file__).parent; out=ROOT/"output"; out.mkdir(exist_ok=True)
orders=pd.read_csv(ROOT/"data"/"orders.csv"); products=pd.read_csv(ROOT/"data"/"products.csv")
curated=curate(orders,products); sales=daily_sales(curated)
curated.to_csv(out/"curated_orders.csv",index=False); sales.to_csv(out/"daily_sales.csv",index=False)
with sqlite3.connect(out/"shop_analytics.db") as conn:
    curated.to_sql("curated_orders",conn,if_exists="replace",index=False)
    sales.to_sql("daily_sales",conn,if_exists="replace",index=False)
print(f"Processed {len(curated)} valid orders")
