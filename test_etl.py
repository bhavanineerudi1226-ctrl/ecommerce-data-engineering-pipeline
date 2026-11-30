import pandas as pd
from src.etl import curate
def test_revenue_and_invalid_date_filter():
    o=pd.DataFrame([{"order_id":"1","customer_id":"C","product_id":"P","order_date":"2026-01-01","quantity":2},{"order_id":"2","customer_id":"C","product_id":"P","order_date":"bad","quantity":1}])
    p=pd.DataFrame([{"product_id":"P","product_name":"Item","category":"Test","unit_price":3.5}])
    result=curate(o,p)
    assert len(result)==1 and result.iloc[0]["revenue"]==7
