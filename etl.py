import pandas as pd
def curate(orders,products):
    o=orders.copy(); p=products.copy()
    o["order_date"]=pd.to_datetime(o["order_date"],errors="coerce")
    o["quantity"]=pd.to_numeric(o["quantity"],errors="coerce")
    o=o.dropna(subset=["order_id","product_id","order_date","quantity"])
    o=o[o["quantity"]>0].drop_duplicates("order_id")
    p["unit_price"]=pd.to_numeric(p["unit_price"],errors="coerce")
    r=o.merge(p[["product_id","product_name","category","unit_price"]],on="product_id",how="inner")
    r["revenue"]=(r["quantity"]*r["unit_price"]).round(2)
    r["order_date"]=r["order_date"].dt.strftime("%Y-%m-%d")
    return r
def daily_sales(df):
    if df.empty: return pd.DataFrame(columns=["order_date","orders","revenue"])
    return df.groupby("order_date",as_index=False).agg(orders=("order_id","nunique"),revenue=("revenue","sum")).round({"revenue":2})
